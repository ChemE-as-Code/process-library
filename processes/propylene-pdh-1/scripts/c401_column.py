"""The deethaniser C-401 stage by stage (DESIGN.md D-015).

The flowsheet keeps C401 a component separator (its split is the specification, D-009); this
script checks that the split can be reached and fixes the reflux, the boil-up and the stages
the balance script's condenser and reboiler are sized on (scripts/balance.py calls solve() at
N_DESIGN, FEED_DESIGN, R_DESIGN). It reads the feed S16 and the overhead S21 from
process/flowsheet.yaml and writes nothing.

Model (our own, ADR 0118's stage-by-stage column, the sibling of scripts/c402_column.py):
- Peng-Robinson for both phases (thermo 0.6.1, MIT) with the binary parameters of thermo's
  ChemSep PR table; the pairs it lacks (ethylene with propylene and with propane) are zero;
- the six components of the flowsheet's C3 liquid: hydrogen, methane, ethylene, ethane,
  propylene, propane; the K-values from the fugacity coefficients of each phase at the stage's
  temperature, pressure and compositions (so the dissolved hydrogen and methane are handled by
  the equation of state, not as non-condensables);
- N equilibrium stages at 2700 kPa(a) (D-009; the pressure drop is left out): stage 1 is the
  partial condenser, whose vapour is the distillate S21 (hydrogen and methane included) and
  whose liquid is the reflux; stage N the partial reboiler;
- the feed S16 as it leaves the cold box, 288.15 K and 2700 kPa(a), 48 K below its bubble
  point (q about 1.6);
- specifications: the distillate flow (all of S21) and the reflux ratio, **reflux per mol of
  the vapour distillate** (the library screen's definition; D-009's "1.5 on the condensables"
  is 1.11 on this basis); the bubble-point method (component balances by the Thomas
  algorithm, stage temperatures from the bubble point, vapour flows from the stage energy
  balances).

The split met is S21's ethane recovery (99.9 % of the feed's ethane overhead, so 0.1 % in the
bottoms): with the distillate flow fixed it also fixes the C3 slip overhead, whose propylene and
propane the flowsheet's C401 recoveries take from this script's design (D-015).

Run: cheme run scripts/c401_column.py   (`--quick` skips the stage scan)
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np
import yaml
from scipy.optimize import brentq

from thermo import ChemicalConstantsPackage, CEOSGas, CEOSLiquid, PRMIX
from thermo.interaction_parameters import IPDB

ROOT = Path(__file__).resolve().parent.parent

# the design (D-015), ASSUMED: stages, feed stage and reflux chosen with this script
N_DESIGN = 100          # equilibrium stages, the partial condenser and the reboiler included
FEED_DESIGN = 11        # feed stage counted from the condenser, the best for 100 stages
R_DESIGN = 19.0         # reflux ratio, mol reflux per mol of vapour distillate, 1.3 x the minimum

P = 2700e3  # Pa, D-009
COMPS = ["H2", "CH4", "C2H4", "C2H6", "C3H6", "C3H8"]
CAS = ["1333-74-0", "74-82-8", "74-85-1", "74-84-0", "115-07-1", "74-98-6"]
consts, props = ChemicalConstantsPackage.from_IDs(CAS)
KIJ = IPDB.get_ip_asymmetric_matrix("ChemSep PR", consts.CASs, "kij")
_EOS = dict(Tcs=consts.Tcs, Pcs=consts.Pcs, omegas=consts.omegas, kijs=KIJ)
_Z0 = [1.0 / 6] * 6
LIQ = CEOSLiquid(PRMIX, _EOS, HeatCapacityGases=props.HeatCapacityGases, T=300.0, P=P, zs=_Z0)
GAS = CEOSGas(PRMIX, _EOS, HeatCapacityGases=props.HeatCapacityGases, T=300.0, P=P, zs=_Z0)
NC = len(COMPS)
IE = COMPS.index("C2H6")
IP = COMPS.index("C3H6")


def load():
    fs = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))
    mat = yaml.safe_load((ROOT / "process/materials.yaml").read_text(encoding="utf-8"))
    mw = {c["id"]: c["molar_mass"] for c in mat["components"]}
    st = {s["id"]: s["state"]["design"] for s in fs["streams"] if "state" in s}

    def kmol(sid):
        comp = st[sid]["composition"]["values"]
        tot = st[sid]["flow"]["value"] / sum(v * mw[c] for c, v in comp.items())
        return np.array([tot * comp.get(c, 0.0) for c in COMPS])

    return kmol("S16"), kmol("S21"), st["S16"]["temperature"]["value"]


NF_I, ND_I, T_FEED = load()
F = NF_I.sum()
ZF = NF_I / F
D = ND_I.sum()
REC_E = ND_I[IE] / NF_I[IE]            # ethane recovered overhead, the split (0.999)
SLIP_P = ND_I[IP] / NF_I[IP]           # propylene overhead (0.004)
HF = LIQ.to(T=T_FEED, P=P, zs=list(ZF)).H()


def k_values(t, x, y):
    lq = LIQ.to(T=t, P=P, zs=list(x))
    gs = GAS.to(T=t, P=P, zs=list(y))
    return np.array(lq.phis()) / np.array(gs.phis())


TCS, PCS, OMS = np.array(consts.Tcs), np.array(consts.Pcs), np.array(consts.omegas)


def wilson_bubble(x):
    """Starting point: the bubble point with Wilson's K-values."""
    kw = lambda t: PCS / P * np.exp(5.373 * (1 + OMS) * (1 - TCS / t))
    t = brentq(lambda t: float(np.dot(kw(t), x)) - 1.0, 10.0, 3000.0)
    y = kw(t) * x
    return t, y / y.sum()


def bubble(x, t0, y0=None, _retry=True):
    """Bubble temperature (K) and vapour of a liquid x at P, PR (never the trivial y = x)."""
    if y0 is None or np.max(np.abs(y0 - x)) < 1e-6:
        t, y = wilson_bubble(x)
    else:
        t, y = t0, y0.copy()
    for _ in range(100):
        k = k_values(t, x, y)
        s = float(np.dot(k, x))
        y = k * x / s
        if abs(s - 1.0) < 1e-10:
            break
        k2 = k_values(t * 1.001, x, y)
        s2 = float(np.dot(k2, x))
        dlns = (math.log(s2) - math.log(s)) / (1.0 / (t * 1.001) - 1.0 / t)
        tn = 1.0 / (1.0 / t - math.log(s) / dlns) if dlns < 0 else t * (0.97 if s > 1 else 1.03)
        t = min(max(tn, t - 10.0, 150.0), t + 10.0, 420.0)  # at most 10 K a step
    if np.max(np.abs(k - 1.0)) < 1e-4 or abs(s - 1.0) > 1e-6:
        if not _retry:
            raise RuntimeError("bubble point: no vapour root distinct from the liquid")
        return bubble(x, t0, None, _retry=False)
    return t, y, k


def h_liq(t, x):
    return LIQ.to(T=t, P=P, zs=list(x)).H()


def h_gas(t, y):
    return GAS.to(T=t, P=P, zs=list(y)).H()


def thomas(a, b, c, d):
    n = len(d)
    cp, dp = np.zeros(n), np.zeros(n)
    cp[0], dp[0] = c[0] / b[0], d[0] / b[0]
    for i in range(1, n):
        m = b[i] - a[i] * cp[i - 1]
        cp[i] = c[i] / m if i < n - 1 else 0.0
        dp[i] = (d[i] - a[i] * dp[i - 1]) / m
    x = np.zeros(n)
    x[-1] = dp[-1]
    for i in range(n - 2, -1, -1):
        x[i] = dp[i] - cp[i] * x[i + 1]
    return x


def solve(n: int, nf: int, r: float, init=None, tol=1e-7, maxit=3000):
    """n stages (1 the partial condenser, n the reboiler), feed on stage nf, reflux ratio r."""
    b_flow = F - D
    fv = np.zeros(n)
    fv[nf - 1] = F
    fcum = np.cumsum(fv)
    if init is not None and len(init["t"]) == n:
        t, xs, ys, v = init["t"].copy(), init["x"].copy(), init["y"].copy(), init["v"].copy()
    else:
        x_top = ND_I * np.array([0.02, 0.1, 1, 1, 1, 1])  # the reflux: the distillate's condensables
        x_top /= x_top.sum()
        x_bot = (NF_I - ND_I) / (F - D)
        w = np.linspace(0.0, 1.0, n)[:, None]
        xs = (1 - w) * x_top + w * x_bot
        t, ys = np.empty(n), np.empty((n, NC))
        for j in range(n):
            t[j], ys[j], _ = bubble(xs[j], 300.0)
        v = np.full(n, (r + 1) * D)
        v[nf:] += 0.6 * F
        v[0] = D
    for it in range(maxit):
        lq = np.empty(n)
        lq[:-1] = v[1:] + fcum[:-1] - D
        lq[-1] = b_flow
        lq[0] = r * D
        kk = np.array([k_values(t[j], xs[j], ys[j]) for j in range(n)])
        xn = np.zeros((n, NC))
        for i in range(NC):
            a = np.zeros(n); bb = np.zeros(n); c = np.zeros(n); d = np.zeros(n)
            for j in range(n):
                a[j] = lq[j - 1] if j > 0 else 0.0
                bb[j] = -(lq[j] + v[j] * kk[j, i])
                c[j] = v[j + 1] * kk[j + 1, i] if j < n - 1 else 0.0
                d[j] = -fv[j] * ZF[i]
            xn[:, i] = np.maximum(thomas(a, bb, c, d), 0.0)
        xn /= xn.sum(axis=1, keepdims=True)
        tn = np.empty(n)
        for j in range(n):
            try:
                tn[j], ys[j], _ = bubble(xn[j], t[j], ys[j])
            except RuntimeError:  # an intermediate liquid with no bubble point: keep the stage's last state
                if it > maxit - 50:
                    raise
                tn[j], xn[j] = t[j], xs[j]
        dt = float(np.max(np.abs(tn - t)))
        dx = float(np.max(np.abs(xn - xs)))
        t, xs = tn, xn
        hl = np.array([h_liq(t[j], xs[j]) for j in range(n)])
        hv = np.array([h_gas(t[j], ys[j]) for j in range(n)])
        vn = np.zeros(n)
        vn[0], vn[1] = D, (r + 1) * D
        for j in range(1, n - 1):
            # stage j balance: L(j-1) h(j-1) + V(j+1) H(j+1) + F(j) HF = L(j) h(j) + V(j) H(j),
            # with L(j) = V(j+1) + Fcum(j) - D
            l_prev = r * D if j == 1 else vn[j] + fcum[j - 1] - D
            vn[j + 1] = (vn[j] * hv[j] + (fcum[j] - D) * hl[j] - l_prev * hl[j - 1] - fv[j] * HF) / (hv[j + 1] - hl[j])
        dv = float(np.max(np.abs(vn - v)) / ((r + 1) * D))
        v = 0.5 * v + 0.5 * vn if it < 20 else vn
        if dt < tol and dx < tol and dv < 1e-6:
            break
    lq = np.empty(n)
    lq[:-1] = v[1:] + fcum[:-1] - D
    lq[-1] = b_flow
    lq[0] = r * D
    hl = np.array([h_liq(t[j], xs[j]) for j in range(n)])
    hv = np.array([h_gas(t[j], ys[j]) for j in range(n)])
    qc = (v[1] * hv[1] - D * hv[0] - lq[0] * hl[0]) / 3.6e6                    # MW removed
    qr = (D * hv[0] + b_flow * hl[-1] - F * HF) / 3.6e6 + qc                  # MW added
    dist = ys[0] * D
    bot = xs[-1] * b_flow
    return {"t": t, "x": xs, "y": ys, "v": v, "l": lq, "qc": qc, "qr": qr, "it": it,
            "ethane_bottoms": bot[IE] / NF_I[IE], "propylene_over": dist[IP] / NF_I[IP],
            "dist": dist, "bot": bot, "boilup": v[-1]}


def r_needed(n: int, nf: int, spec=1.0 - REC_E, lo=0.3, hi=12.0) -> float:
    memo = {}

    def f(r):
        res = solve(n, nf, r, memo.get("s"))
        memo["s"] = res
        return math.log(res["ethane_bottoms"]) - math.log(spec)

    f(hi)
    if f(hi) > 0:
        return float("inf")
    return brentq(f, lo, hi, xtol=2e-3)


def main() -> None:
    quick = "--quick" in sys.argv
    t_bub, _, _ = bubble(ZF, 330.0)
    print(f"feed S16 {F:.1f} kmol/h at {T_FEED:.2f} K, bubble point {t_bub:.2f} K at {P / 1e3:.0f} kPa(a); "
          f"distillate S21 {D:.1f} kmol/h (H2 + CH4 {ND_I[:2].sum():.1f}); split: ethane overhead {REC_E:.4f}, "
          f"propylene overhead {SLIP_P:.4f}; D-009's reflux 1.5 on the condensables = {1.5 * ND_I[2:].sum() / D:.3f} per mol of distillate")
    if not quick:
        # each with about its best feed stage (D-015's scan); the reflux falls towards the minimum
        for n, nf in ((40, 10), (60, 7), (80, 10), (100, 11), (120, 14), (200, 24)):
            print(f"stage by stage: {n} stages, feed stage {nf}: reflux {r_needed(n, nf, lo=12.0, hi=60.0):.3f} "
                  f"for 0.1 % of the ethane in the bottoms", flush=True)
    for r in (1.11, R_DESIGN):
        res = solve(N_DESIGN, FEED_DESIGN, r)
        y = res["y"][0]
        print(f"{N_DESIGN} stages, feed stage {FEED_DESIGN}, reflux {r}: ethane in the bottoms {res['ethane_bottoms']:.5f} of the feed's "
              f"(split {1.0 - REC_E:.4f}), propylene overhead {res['propylene_over']:.5f} ({SLIP_P:.4f}), propane overhead "
              f"{res['dist'][5] / NF_I[5]:.5f} ({ND_I[5] / NF_I[5]:.4f}); condenser {res['t'][0]:.2f} K, bottom {res['t'][-1]:.2f} K; "
              f"boil-up {res['boilup']:.0f} kmol/h; condenser {res['qc']:.2f} MW, reboiler {res['qr']:.2f} MW; "
              f"distillate x(H2, CH4, C2H4, C2H6, C3H6, C3H8) {np.round(y, 4).tolist()}")
    # the stripping limit: ethane's stripping factor K V / L at the reboiler must reach 1, with
    # L = V + B, so the boil-up must exceed B / (K - 1) whatever the stages
    k_bot = k_values(res["t"][-1], res["x"][-1], res["y"][-1])
    b_flow = F - D
    print(f"stripping limit: K(ethane) {k_bot[IE]:.3f} at the reboiler ({res['t'][-1]:.2f} K), minimum boil-up "
          f"B / (K - 1) = {b_flow / (k_bot[IE] - 1.0):.0f} kmol/h; design boil-up {res['boilup']:.0f} kmol/h, "
          f"stripping factor {k_bot[IE] * res['boilup'] / (res['boilup'] + b_flow):.3f}")


if __name__ == "__main__":
    main()
