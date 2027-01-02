# check-script: DESIGN.md D-013 (C-402 and C-403 stage by stage: minimum reflux, design reflux and stages)
"""The lights column C-402 and the superfractionator C-403 stage by stage (DESIGN.md D-013).

The flowsheet keeps both columns component separators (D-008); this script finds the minimum
reflux of each split and shows that the design's reflux and stages (REFLUX and STAGES of
scripts/balance.py, which gives the duties) reach it. It reads the feeds and the cuts from
process/flowsheet.yaml and writes nothing.

Model (our own, library ADR 0118's stage-by-stage column):
- all components of the feed; N equilibrium stages, the total condenser stage 1 and the partial
  reboiler stage N; the component balances, the equilibria and the energy balances of all stages
  solved together by Newton's method with the analytic Jacobian (Naphtali and Sandholm's
  arrangement); given: the reflux ratio (reflux at its bubble point) and the distillate flow;
- ideal liquid and ideal gas: K = Psat / P. No property package of core covers the chlorosilanes
  (L-4). For MeSiCl3/Me2SiCl2 the basis is supported by SRC-3's measured volatilities (D-013);
  for the others it is ASSUMED;
- vapour pressures: thermo 0.6.1's default methods, as scripts/balance.py (Antoine fits of the
  NIST WebBook for Me2SiCl2, 300.9 to 345.3 K, MeSiCl3, 286.9 to 337.5 K, and Me3SiCl, 274.3 to
  326.0 K; DIPPR/Perry for MeHSiCl2, to 483 K; HEOS_FIT for methyl chloride, 230 to 416 K). The
  stages run at 344 to 367 K, so the three Antoine fits are extrapolated: the sensitivities use
  the Landolt-Boernstein Antoine fits (valid to 337 to 346 K, extrapolated too) and the
  Ambrose-Walton corresponding-states correlation (up to the critical point);
- enthalpies: scripts/balance.py's (ideal gas, and liquid as gas less heat of vaporisation);
- 200 kPa(a) on every stage, as D-008 gives it; the pressure drop is a sensitivity.

Specifications. The distillate flow is the flowsheet's cut. C-402: 2 % of the Me3SiCl to the
bottoms; how much of the cut's heavy end is MeSiCl3 is then a result. C-403: the MeSiCl3 left in
the bottoms; with the distillate flow it fixes the purity of both cuts.

Run: cheme run scripts/silane_columns.py   (about half a minute)
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.linalg import solve_banded
from scipy.optimize import brentq

sys.path.insert(0, str(Path(__file__).resolve().parent))
import balance as bal  # noqa: E402  (the flowsheet reader and the enthalpies)

# the design (D-013): scripts/balance.py's reflux and stages
DESIGN = {tag: dict(n=bal.STAGES[c][0], nf=bal.STAGES[c][1], r=bal.REFLUX[c])
          for tag, c in (("C-402", "C402"), ("C-403", "C403"))}
FORMER_R = {"C-402": 15.0, "C-403": 93.6}  # D-008 as of 2026-11-19
CASES = {"C-402": dict(feed="S14", dist="S15", key="TMCS"),
         "C-403": dict(feed="S16", dist="S17", key="MTCS")}
HEAVY = {"C-402": "MTCS", "C-403": "DMDCS"}
# stage counts scanned (the last one gives the minimum), reflux bracket, feed stage / stages to start
SCAN = {"C-402": dict(ns=(60, 70, 80, 90, 300), lo=20.0, hi=60.0, guess=0.33),
        "C-403": dict(ns=(140, 160, 180, 200, 600), lo=85.0, hi=400.0, guess=0.38)}
DP_STAGE = 0.25  # kPa per stage, ASSUMED (packing), the pressure-drop sensitivity
P_ATM = 101.325

P_TOP = bal.P_DIST  # kPa(a)
TG = np.linspace(290.0, 400.0, 56)  # K, the property tables
T_LO, T_HI = 295.0, 395.0
ALT = {"MTCS", "DMDCS", "TMCS"}  # the components whose default fit is extrapolated


class Props:
    """ln Psat (kPa) and enthalpies (J/mol) of the components as splines of temperature."""

    def __init__(self, comps: list[str], method: str | None = None):
        def ps(c: str, t: float) -> float:
            if method and c in ALT:
                return bal._CHEM[c].VaporPressure.calculate(t, method) / 1000.0
            return bal.psat_kpa(c, t)

        self.lnp = [CubicSpline(TG, [math.log(ps(c, t)) for t in TG]) for c in comps]
        self.hv = [CubicSpline(TG, [bal.h_gas(c, t) for t in TG]) for c in comps]
        self.hl = [CubicSpline(TG, [bal.h_liq(c, t) for t in TG]) for c in comps]

    @staticmethod
    def ev(f: list, t: np.ndarray, d: int = 0) -> np.ndarray:
        return np.array([s(t, d) for s in f]).T  # stage by component


class Column:
    def __init__(self, tag: str, feed: str, dist: str, key: str, method: str | None = None,
                 dp: float = 0.0, p: float = P_TOP):
        self.tag, self.dp, self.p = tag, dp, p
        sheet = bal.load("flowsheet.yaml")
        nf, nd = (bal.mol_s(bal.component_flows(sheet, s)) for s in (feed, dist))
        self.comps = [c for c in ("MECL", "MDCS", "TMCS", "MTCS", "DMDCS") if nf.get(c, 0.0) > 0]
        self.f = np.array([nf[c] * 3.6 for c in self.comps])  # kmol/h
        self.d = np.array([nd.get(c, 0.0) * 3.6 for c in self.comps])
        self.F, self.D = self.f.sum(), self.d.sum()
        self.B = self.F - self.D
        self.k = self.comps.index(key)
        self.b_spec = self.f[self.k] - self.d[self.k]  # kmol/h of the key in the bottoms
        self.pr = Props(self.comps, method)
        st = next(s for s in sheet["streams"] if s["id"] == feed)["state"]["design"]
        self.t_state, self.p_state = st["temperature"]["value"], st["pressure"]["value"]
        # the feed enters as the liquid the flowsheet states, at its bubble point at 200 kPa(a)
        self.t_feed = self.bubble(self.f / self.F, P_TOP)
        self.hf = float(self.f @ self.pr.ev(self.pr.hl, np.array([self.t_feed]))[0])

    def psat(self, t: float) -> np.ndarray:
        return np.exp(self.pr.ev(self.pr.lnp, np.array([t]))[0])

    def bubble(self, x: np.ndarray, p: float) -> float:
        return brentq(lambda t: float(x @ self.psat(t)) - p, T_LO, T_HI)

    def dew(self, y: np.ndarray, p: float) -> float:
        return brentq(lambda t: float(y @ (1.0 / self.psat(t))) * p - 1.0, T_LO, T_HI)

    def q(self, t: float) -> float:
        """Liquid fraction of a liquid feed at temperature t, at the column's pressure."""
        z = self.f / self.F
        td, tb = self.dew(z, self.p), self.bubble(z, self.p)
        hv = z @ self.pr.ev(self.pr.hv, np.array([td]))[0]
        hl = z @ self.pr.ev(self.pr.hl, np.array([tb]))[0]
        return float((hv - z @ self.pr.ev(self.pr.hl, np.array([t]))[0]) / (hv - hl))

    def start(self, n: int, nf: int, r: float) -> np.ndarray:
        """A first profile: compositions linear between the two cuts, constant molar overflow."""
        s = np.linspace(0, 1, n)[:, None]
        x = np.maximum((1 - s) * self.d / self.D + s * (self.f - self.d) / self.B, 1e-9)
        x /= x.sum(1, keepdims=True)
        lq = np.full(n, r * self.D)
        lq[nf - 1:] += self.F
        lq[-1] = self.B
        v = np.full(n, (r + 1) * self.D)
        v[0] = 0.0
        t = np.array([self.bubble(xx, self.p) for xx in x])
        y = np.exp(self.pr.ev(self.pr.lnp, t)) * x
        return np.hstack([lq[:, None] * x, v[:, None] * y / y.sum(1, keepdims=True), t[:, None]])

    @staticmethod
    def stretch(u: np.ndarray, nf0: int, n: int, nf: int) -> np.ndarray:
        """A profile put on n stages, feed stage on feed stage, the flows interpolated in their logs."""
        c = (u.shape[1] - 1) // 2
        at = np.interp(np.arange(n), [0, nf - 1, n - 1], [0, nf0 - 1, len(u) - 1])
        logs = np.hstack([np.log(np.maximum(u[:, :-1], 1e-200)), u[:, -1:]])
        logs[0, c:2 * c] = logs[1, c:2 * c]  # the condenser has no vapour
        out = np.array([np.interp(at, np.arange(len(u)), col) for col in logs.T]).T
        out[:, :-1] = np.exp(out[:, :-1])
        out[0, c:2 * c] = 0.0
        return out

    def solve(self, n: int, nf: int, r: float, u0: np.ndarray | None = None) -> np.ndarray | None:
        """Unknowns per stage: liquid flows, vapour flows, temperature. None if not converged."""
        c = len(self.comps)
        m = 2 * c + 1
        p = self.p + self.dp * np.arange(n)
        if u0 is None and n > 40:  # a long column starts from one of half the stages, stretched
            half = self.solve(n // 2, max(2, nf // 2), r)
            u0 = None if half is None else self.stretch(half, max(2, nf // 2), n, nf)
        u = (self.start(n, nf, r) if u0 is None else u0).copy()
        fs = np.zeros((n, c))
        fs[nf - 1] = self.f
        i = np.arange(c)
        scale = 3.0e4 * (r + 1) * self.D
        for _ in range(150):
            lq, v, t = u[:, :c], u[:, c:2 * c], u[:, -1]
            sl, sv = lq.sum(1), v.sum(1)
            k = np.exp(self.pr.ev(self.pr.lnp, t)) / p[:, None]
            dk = k * self.pr.ev(self.pr.lnp, t, 1)
            hl, hv = self.pr.ev(self.pr.hl, t), self.pr.ev(self.pr.hv, t)
            dhl, dhv = self.pr.ev(self.pr.hl, t, 1), self.pr.ev(self.pr.hv, t, 1)
            g = np.zeros((n, m))
            lo, di, up = (np.zeros((n, m, m)) for _ in range(3))
            # component balances
            g[:, :c] = lq + v - fs
            g[0, :c] += lq[0] / r  # the distillate has the reflux's composition
            g[1:, :c] -= lq[:-1]
            g[:-1, :c] -= v[1:]
            di[:, i, i] = 1.0
            di[0, i, i] += 1.0 / r
            di[:, i, c + i] = 1.0
            lo[1:, i, i] = -1.0
            up[:-1, i, c + i] = -1.0
            # equilibria v = K l V / L
            x = lq / sl[:, None]
            g[:, c:2 * c] = k * x * sv[:, None] - v
            di[:, c:2 * c, :c] = -(k * x * (sv / sl)[:, None])[:, :, None]
            di[:, c + i, i] += k * (sv / sl)[:, None]
            di[:, c:2 * c, c:2 * c] = (k * x)[:, :, None]
            di[:, c + i, c + i] -= 1.0
            di[:, c:2 * c, -1] = dk * x * sv[:, None]
            # energy balances of the stages between condenser and reboiler
            g[:, -1] = (lq * hl).sum(1) + (v * hv).sum(1)
            g[1:, -1] -= (lq[:-1] * hl[:-1]).sum(1)
            g[:-1, -1] -= (v[1:] * hv[1:]).sum(1)
            g[nf - 1, -1] -= self.hf
            di[:, -1, :c], di[:, -1, c:2 * c] = hl, hv
            di[:, -1, -1] = (lq * dhl).sum(1) + (v * dhv).sum(1)
            lo[1:, -1, :c], lo[1:, -1, -1] = -hl[:-1], -(lq[:-1] * dhl[:-1]).sum(1)
            up[:-1, -1, c:2 * c], up[:-1, -1, -1] = -hv[1:], -(v[1:] * dhv[1:]).sum(1)
            g[:, -1] /= scale
            for a in (lo, di, up):
                a[:, -1] /= scale
            # condenser: no vapour, the liquid at its bubble point; reboiler: the bottoms flow
            g[0, c:2 * c] = v[0]
            di[0, c:2 * c] = 0.0
            di[0, c + i, c + i] = 1.0
            g[0, -1] = (k[0] * x[0]).sum() - 1.0
            up[0, -1] = 0.0
            di[0, -1] = 0.0
            di[0, -1, :c] = (k[0] - (k[0] * x[0]).sum()) / sl[0]
            di[0, -1, -1] = (dk[0] * x[0]).sum()
            g[-1, -1] = sl[-1] / self.B - 1.0
            lo[-1, -1] = 0.0
            di[-1, -1] = 0.0
            di[-1, -1, :c] = 1.0 / self.B
            # the block-tridiagonal system as a banded one
            w = 2 * m - 1
            ab = np.zeros((2 * w + 1, n * m))
            row = np.arange(n * m).reshape(n, m)
            for a, s in ((lo, -1), (di, 0), (up, 1)):
                js = np.arange(max(0, -s), n - max(0, s))
                rr = np.broadcast_to(row[js][:, :, None], (len(js), m, m))
                cc = np.broadcast_to(row[js + s][:, None, :], (len(js), m, m))
                ab[w + rr - cc, cc] = a[js]
            du = solve_banded((w, w), ab, -g.ravel(), overwrite_ab=True, check_finite=False).reshape(n, m)
            if not np.all(np.isfinite(du)):
                return None
            lam = min(1.0, 15.0 / max(1e-12, np.abs(du[:, -1]).max()))  # at most 15 K per step
            new = u + lam * du
            new[:, :2 * c] = np.where(new[:, :2 * c] > 0, new[:, :2 * c], 0.1 * u[:, :2 * c])
            new[:, -1] = np.clip(new[:, -1], T_LO, T_HI)
            new[0, c:2 * c] = 0.0
            step = np.abs(new - u)
            u = new
            if step[:, :2 * c].max() < 1e-8 * sv.max() and step[:, -1].max() < 1e-7:
                return u
        return None

    def bottoms(self, u: np.ndarray) -> np.ndarray:
        return u[-1, :len(self.comps)]

    def reflux_for(self, n: int, nf: int, lo: float, hi: float) -> float:
        """The reflux at which the key reaches its specification (inf: not below hi)."""
        memo = {"u": None}

        def f(r: float) -> float:
            u = self.solve(n, nf, r, memo["u"])
            if u is None:
                u = self.solve(n, nf, r)
            if u is None:
                raise RuntimeError(f"{self.tag}: {n} stages, feed {nf}, reflux {r} did not converge")
            memo["u"] = u
            return math.log(self.bottoms(u)[self.k] / self.b_spec)

        if f(hi) > 0:
            return math.inf
        return brentq(f, lo, hi, xtol=1e-3, rtol=1e-6)

    def best_feed(self, n: int, lo: float, hi: float, guess: float) -> tuple[float, int]:
        """The smallest reflux over the feed stage: a descent from n * guess."""
        memo: dict[int, float] = {}

        def r_of(nf: int) -> float:
            if nf not in memo:
                memo[nf] = self.reflux_for(n, nf, lo, hi) if 2 < nf < n - 1 else math.inf
            return memo[nf]

        nf, step = round(guess * n), max(1, n // 12)
        while True:
            best = min((nf - step, nf, nf + step), key=r_of)
            if best != nf:
                nf = best
            elif step == 1:
                return r_of(nf), nf
            else:
                step = max(1, step // 3)

    def report(self, n: int, nf: int, r: float) -> None:
        u = self.solve(n, nf, r)
        if u is None:
            raise RuntimeError(f"{self.tag}: {n} stages, feed {nf}, reflux {r} did not converge")
        b = self.bottoms(u)
        d = self.f - b
        c = len(self.comps)
        t = u[:, -1]
        hl1 = float((u[0, :c] / u[0, :c].sum()) @ self.pr.ev(self.pr.hl, t[:1])[0])
        hv2 = float((u[1, c:2 * c] * self.pr.ev(self.pr.hv, t[1:2])[0]).sum())
        qc = (hv2 - (r + 1) * self.D * hl1) / 3600.0
        qr = qc + (self.D * hl1 + float((b * self.pr.ev(self.pr.hl, t[-1:])[0]).sum()) - self.hf) / 3600.0
        print(f"  {n} stages, feed {nf}, reflux {r}: overhead recovery "
              + ", ".join(f"{k} {100 * v / f:.3f} %" for k, v, f in zip(self.comps, d, self.f)))
        print(f"    distillate {self.wt(d)}; bottoms {self.wt(b)}")
        print(f"    condenser {t[0]:.1f} K, top stage {t[1]:.1f} K, reboiler {t[-1]:.1f} K; overhead vapour "
              f"{(r + 1) * self.D:.0f} kmol/h; condenser {qc:.0f} kW, reboiler {qr:.0f} kW (product cooling apart)")

    def wt(self, n: np.ndarray) -> str:
        m = n * np.array([bal.MATERIALS[c]["molar_mass"] for c in self.comps])
        return ", ".join(f"{c} {100 * v / m.sum():.2f} wt%" for c, v in zip(self.comps, m))

    def underwood(self, t: float, hk: str, q: float) -> float:
        """Underwood's minimum reflux of the flowsheet's split, the volatilities at temperature t."""
        ps = self.psat(t)
        a = ps / ps[self.comps.index(hk)]
        z, xd = self.f / self.F, self.d / self.D
        s = np.sort(a)
        best = -math.inf
        for lo, hi in zip(s[:-1], s[1:]):  # a root between each pair of volatilities
            th = brentq(lambda v: float((a * z / (a - v)).sum()) - (1 - q), lo + 1e-10, hi - 1e-10)
            best = max(best, float((a * xd / (a - th)).sum()) - 1)
        return best


def alpha_table() -> None:
    ts = (298.15, 341.5, 363.0, 366.5)
    print("MeSiCl3/Me2SiCl2 relative volatility of an ideal liquid (vapour-pressure ratio):")
    for name, m in (("NIST WebBook Antoine", "ANTOINE_WEBBOOK"), ("Landolt-Boernstein Antoine", "LANDOLT"),
                    ("Ambrose-Walton", "AMBROSE_WALTON")):
        pm, pd = (bal._CHEM[c].VaporPressure for c in ("MTCS", "DMDCS"))
        print(f"  {name}: " + ", ".join(f"{pm.calculate(t, m) / pd.calculate(t, m):.3f} at {t} K" for t in ts))


def measured_column() -> None:
    """SRC-12's run without solvent: 100 bubble-cap stages, reflux 80, 1 atm at the condenser, 7.23 wt%
    MeSiCl3 fed at 300 K on stage 50, overhead at 340.95 +- 0.1 K; 9500 ppm MeSiCl3 and 97.38 %
    Me2SiCl2 in the bottoms. No distillate rate is stated: here the one that gives that overhead
    temperature."""
    col = Column("SRC-12", **CASES["C-403"], p=P_ATM)
    m, h = col.comps.index("MTCS"), col.comps.index("DMDCS")
    mw = {c: bal.MATERIALS[c]["molar_mass"] for c in col.comps}
    f = np.full(len(col.comps), 1e-9)  # the trace silanes left out
    f[m], f[h] = 7.23 / mw["MTCS"], 92.77 / mw["DMDCS"]
    col.f, col.F = 100.0 * f / f.sum(), 100.0
    col.hf = float(col.f @ col.pr.ev(col.pr.hl, np.array([300.15]))[0])
    print("\nSRC-12's measured column (0.97 wt% MeSiCl3 of the two silanes in its bottoms), this model:")
    for eff in (1.0, 0.9, 0.8):
        n = round(98 * eff) + 2
        last = {}

        def gap(d: float) -> float:
            col.D, col.B = d, 100.0 - d
            col.d = np.full(len(col.comps), 1e-9)
            col.d[m], col.d[h] = 0.6 * d, 0.4 * d
            u = col.solve(n, n // 2, 80.0)
            if u is None:
                raise RuntimeError("SRC-12's column did not converge")
            last["b"] = col.bottoms(u)
            return float(u[0, -1]) - 340.95

        brentq(gap, 5.0, 20.0, xtol=1e-3)
        bm, bh = last["b"][m] * mw["MTCS"], last["b"][h] * mw["DMDCS"]
        print(f"  {eff:.0%} stage efficiency: {100 * bm / (bm + bh):.2f} wt%", flush=True)


def main() -> None:
    alpha_table()
    for tag, case in CASES.items():
        col = Column(tag, **case)
        s, d = SCAN[tag], DESIGN[tag]
        q = col.q(min(col.t_state, col.t_feed))  # a stated value above the bubble point is its rounding
        print(f"\n{tag}: feed {col.F:.2f} kmol/h, distillate {col.D:.3f} kmol/h; feed bubble point at "
              f"{P_TOP:.0f} kPa(a) {col.t_feed:.2f} K, stated liquid at {col.t_state} K and {col.p_state} kPa(a): q {q:.3f}")
        t1, t2 = col.dew(col.d / col.D, P_TOP), col.bubble((col.f - col.d) / col.B, P_TOP)
        print("  Underwood, volatilities at the top dew point, the feed and the bottom: "
              + ", ".join(f"{col.underwood(t, HEAVY[tag], q):.1f} ({t:.1f} K)" for t in (t1, col.t_feed, t2)))
        for n in s["ns"]:
            r, nf = col.best_feed(n, s["lo"], s["hi"], s["guess"])
            print(f"  {n} stages need reflux {r:.2f} (best feed stage {nf})", flush=True)
        print(f"  minimum reflux (that of {n} stages) {r:.1f}; the design's {d['r']} is {d['r'] / r:.2f} times it")
        print("  the former reflux (D-008) on these stages:")
        col.report(n, nf, FORMER_R[tag])
        print("  the design:")
        col.report(d["n"], d["nf"], d["r"])
        cases = [("Landolt-Boernstein Antoine", dict(method="LANDOLT")),
                 ("Ambrose-Walton", dict(method="AMBROSE_WALTON")),
                 (f"{DP_STAGE} kPa per stage", dict(dp=DP_STAGE))]
        if tag == "C-403":  # C-402's overhead holds methyl chloride and needs 200 kPa(a) on cooling water
            cases.append((f"{P_ATM} kPa(a) instead of 200", dict(p=P_ATM)))
        for name, kw in cases:
            need = Column(tag, **case, **kw).reflux_for(d["n"], d["nf"], s["lo"], s["hi"])
            print(f"  sensitivity, {name}: the design's stages need reflux {need:.1f}", flush=True)
    measured_column()


if __name__ == "__main__":
    main()
