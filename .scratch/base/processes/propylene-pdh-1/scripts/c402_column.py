"""The propane-propylene splitter C-402 stage by stage (DESIGN.md D-014).

The flowsheet keeps C402 a component separator (its split is the specification, D-009); this
script checks that the split can be reached and fixes the reflux and the stages the balance
script's heat pump (scripts/balance.py, C402_REFLUX) is sized on. It reads the feed S22 and the
distillate S23 from process/flowsheet.yaml and writes nothing.

Model (our own, ADR 0118's stage-by-stage column):
- Peng-Robinson for both phases (thermo 0.6.1, MIT; the propylene-propane kij 0.0078 of thermo's
  ChemSep PR table), the bubble temperature, the relative volatility and the saturated liquid and
  vapour enthalpies tabulated against the liquid's propylene fraction at five pressures from
  1000 to 1100 kPa(a) and interpolated (cubic in composition, linear in pressure);
- binary propylene-propane: the feed's 15 ppm(mol) of C2s go overhead in the flowsheet and are
  left out here;
- N equilibrium stages with the total condenser as stage 1 and the partial reboiler as stage N,
  the pressure linear from 1000 kPa(a) at the top to 1100 kPa(a) at the bottom (D-009);
- the feed S22, the deethaniser's bottoms at their bubble point at 2700 kPa(a) (PR), let down
  onto the feed stage, where it flashes (its liquid fraction q is about 0.59);
- specifications: the distillate flow (S23's C3s) and the reflux ratio; the component balances
  with the equilibrium solved by Newton's method on all stages at once, the vapour and liquid
  flows from the stage energy balances (outer loop).

The specification met is S23's propylene fraction on a C3 basis (0.99614): with the distillate
flow fixed, it fixes the propane slip (0.16 % of the feed's propane) and the propylene recovery
(98.5 %) too.

Run: cheme run scripts/c402_column.py   (a few minutes; `--quick` skips the stage scan)
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np
import yaml
from scipy.interpolate import CubicSpline
from scipy.linalg import solve_banded
from scipy.optimize import brentq

from thermo import ChemicalConstantsPackage, CEOSGas, CEOSLiquid, PRMIX, FlashVL
from thermo.interaction_parameters import IPDB

ROOT = Path(__file__).resolve().parent.parent

# the design (D-014), ASSUMED: stages and reflux chosen with this script
N_DESIGN = 175          # equilibrium stages, the total condenser and the reboiler included
FEED_DESIGN = 113       # feed stage counted from the condenser (the best for N_DESIGN)
R_DESIGN = 20.5         # reflux ratio, mol reflux per mol distillate: 1.1 x the stage-by-stage minimum (about 18.7)

P_TOP, P_BOT = 1000e3, 1100e3  # Pa, D-009
P_FEED_SRC = 2700e3            # Pa, the deethaniser (D-009)

consts, props = ChemicalConstantsPackage.from_IDs(["115-07-1", "74-98-6"])  # propylene, propane
KIJ = IPDB.get_ip_asymmetric_matrix("ChemSep PR", consts.CASs, "kij")
_EOS = dict(Tcs=consts.Tcs, Pcs=consts.Pcs, omegas=consts.omegas, kijs=KIJ)
FL = FlashVL(consts, props,
             liquid=CEOSLiquid(PRMIX, _EOS, HeatCapacityGases=props.HeatCapacityGases),
             gas=CEOSGas(PRMIX, _EOS, HeatCapacityGases=props.HeatCapacityGases))

P_GRID = np.linspace(P_TOP, P_BOT, 5)
X_GRID = np.concatenate([np.linspace(1e-6, 0.02, 41)[:-1], np.linspace(0.02, 0.98, 97)[:-1],
                         np.linspace(0.98, 1 - 1e-6, 41)])


def _table():
    tab = {"T": [], "alpha": [], "hL": [], "HV": []}
    for p in P_GRID:
        row = {k: [] for k in tab}
        for x in X_GRID:
            r = FL.flash(zs=[x, 1 - x], P=float(p), VF=0)
            y, xl = r.gas.zs[0], r.liquid0.zs[0]
            row["T"].append(r.T)
            row["alpha"].append((y / xl) / ((1 - y) / (1 - xl)))
            row["hL"].append(r.liquid0.H())
            row["HV"].append(r.gas.H())
        for k in tab:
            tab[k].append(row[k])
    return {k: [CubicSpline(X_GRID, np.array(v)) for v in rows] for k, rows in tab.items()}


SPL = _table()


def prop(k: str, x: np.ndarray, p: np.ndarray) -> np.ndarray:
    """Saturated property at the liquid's propylene fraction x and pressure p (Pa)."""
    x = np.clip(x, X_GRID[0], X_GRID[-1])
    vals = np.array([s(x) for s in SPL[k]])
    s = (p - P_GRID[0]) / (P_GRID[1] - P_GRID[0])
    i = np.clip(np.floor(s).astype(int), 0, len(P_GRID) - 2)
    w = s - i
    cols = np.arange(len(x))
    return (1 - w) * vals[i, cols] + w * vals[i + 1, cols]


def y_eq(x: np.ndarray, p: np.ndarray) -> np.ndarray:
    a = prop("alpha", x, p)
    return a * x / (1 + (a - 1) * x)


def load():
    fs = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))
    mat = yaml.safe_load((ROOT / "process/materials.yaml").read_text(encoding="utf-8"))
    mw = {c["id"]: c["molar_mass"] for c in mat["components"]}
    st = {s["id"]: s["state"]["design"] for s in fs["streams"] if "state" in s}

    def kmol(sid):
        comp = st[sid]["composition"]["values"]
        tot = st[sid]["flow"]["value"] / sum(v * mw[c] for c, v in comp.items())
        return {c: tot * v for c, v in comp.items()}

    return kmol("S22"), kmol("S23")


N22, N23 = load()
F = N22["C3H6"] + N22["C3H8"]             # kmol/h of C3s fed
Z = N22["C3H6"] / F
D = N23["C3H6"] + N23["C3H8"]             # kmol/h of C3s in the distillate
XD_SPEC = N23["C3H6"] / D
_feed = FL.flash(zs=[Z, 1 - Z], P=P_FEED_SRC, VF=0)
HF, TF = _feed.liquid0.H(), _feed.T       # J/mol, K


def feed_q(p: float) -> float:
    bub = FL.flash(zs=[Z, 1 - Z], P=p, VF=0)
    dew = FL.flash(zs=[Z, 1 - Z], P=p, VF=1)
    return (dew.H() - HF) / (dew.H() - bub.H())


def solve(n: int, nf: int, r: float, x0=None, tol=1e-11):
    """Column of n stages, feed on stage nf (1 = condenser), reflux ratio r. Flows kmol/h."""
    if x0 is None and r < 59.0:  # continuation from a high reflux, which converges from a straight line
        for rr in np.linspace(60.0, r, 6)[:-1]:
            x0 = solve(n, nf, rr, x0)["x"]
    p = np.linspace(P_TOP, P_BOT, n)
    b = F - D
    fv = np.zeros(n)
    fv[nf - 1] = F
    fcum = np.cumsum(fv)
    x = np.linspace(XD_SPEC, 0.006, n) if x0 is None else x0.copy()
    v = np.full(n, (r + 1) * D)
    v[0] = 0.0
    for _outer in range(100):
        lq = np.empty(n)
        lq[:-1] = v[1:] + fcum[:-1] - D
        lq[0], lq[-1] = r * D, b
        out = lq.copy()
        out[0] += D
        def resid(xx):
            yy = y_eq(xx, p)
            g = -out * xx - v * yy + fv * Z
            g[1:] += lq[:-1] * xx[:-1]
            g[:-1] += v[1:] * yy[1:]
            return g

        g = resid(x)
        for _ in range(2000):  # Newton on the propylene balances of all stages, with a line search
            h = 1e-7
            dy = (y_eq(np.clip(x + h, 0, 1), p) - y_eq(np.clip(x - h, 0, 1), p)) / (2 * h)
            ab = np.zeros((3, n))
            ab[0, 1:] = v[1:] * dy[1:]
            ab[1, :] = -out - v * dy
            ab[2, :-1] = lq[:-1]
            step = solve_banded((1, 1), ab, -g)
            norm, lam = np.linalg.norm(g), 1.0
            while True:
                xt = np.clip(x + lam * step, 1e-10, 1 - 1e-10)
                gt = resid(xt)
                if np.linalg.norm(gt) <= (1 - 1e-4 * lam) * norm or lam < 1e-6:
                    break
                lam *= 0.5
            x, g = xt, gt
            if np.max(np.abs(lam * step)) < tol:
                break
        hl, hv = prop("hL", x, p), prop("HV", x, p)
        qc = (r + 1) * D * (hv[1] - hl[0])
        vn = np.zeros(n)
        j = np.arange(1, n - 1)
        vn[j + 1] = (D * hl[0] + qc + fcum[j] * (hl[j] - HF) - D * hl[j]) / (hv[j + 1] - hl[j])
        vn[1] = (r + 1) * D
        dv = np.max(np.abs(vn - v)) / ((r + 1) * D)
        v = vn
        if dv < 1e-10:
            break
    if np.any(np.diff(x) > 1e-3):  # a pinch below the minimum reflux may wobble by 1e-5, no more
        raise RuntimeError(f"no monotone profile for {n} stages, feed {nf}, reflux {r}")
    t = prop("T", x, p)
    hl = prop("hL", x, p)
    qc = (r + 1) * D * (prop("HV", x, p)[1] - hl[0]) / 3.6e6  # MW
    qr = (b * hl[-1] + D * hl[0] - F * HF) / 3.6e6 + qc
    return {"x": x, "t": t, "v": v, "qc": qc, "qr": qr, "xd": x[0], "xb": x[-1]}


def r_needed(n: int, nf: int, lo=17.0, hi=60.0) -> float:
    memo = {}

    def f(r):
        res = solve(n, nf, r, memo.get("x"))
        memo["x"] = res["x"]
        return res["xd"] - XD_SPEC

    f(hi)  # the high reflux first: its profile starts the lower ones
    return brentq(f, lo, hi, xtol=1e-3)


def best_feed(n: int) -> tuple[float, int]:
    cands = {}
    for fr in (0.5, 0.55, 0.6, 0.65, 0.7):
        nf = round(fr * n)
        cands[nf] = r_needed(n, nf)
    nf0 = min(cands, key=cands.get)
    step = max(1, round(0.025 * n))
    while step >= 1:
        for nf in (nf0 - step, nf0 + step):
            if 2 <= nf <= n - 1 and nf not in cands:
                cands[nf] = r_needed(n, nf)
        best = min(cands, key=cands.get)
        if best == nf0:
            step //= 2
        nf0 = best
    return cands[nf0], nf0


def underwood(alpha: float, q: float) -> float:
    """Binary Underwood minimum reflux (propylene light key, propane heavy key)."""
    theta = brentq(lambda th: alpha * Z / (alpha - th) + (1 - Z) / (1 - th) - (1 - q), 1 + 1e-12, alpha - 1e-12)
    return alpha * XD_SPEC / (alpha - theta) + (1 - XD_SPEC) / (1 - theta) - 1


def main() -> None:
    quick = "--quick" in sys.argv
    print(f"kij propylene-propane {KIJ[0][1]}; feed C3s {F:.1f} kmol/h, z(C3H6) {Z:.5f}; "
          f"distillate C3s {D:.1f} kmol/h, x(C3H6) {XD_SPEC:.5f}; feed saturated at {P_FEED_SRC / 1e3:.0f} kPa(a), {TF:.2f} K")
    p_feed = P_TOP + (P_BOT - P_TOP) * (FEED_DESIGN - 1) / (N_DESIGN - 1)
    q = feed_q(p_feed)
    one = lambda k, x, p: float(prop(k, np.array([x]), np.array([p]))[0])
    a_top = one("alpha", XD_SPEC, P_TOP)
    a_feed = one("alpha", Z, p_feed)
    xb = (N22["C3H6"] - N23["C3H6"]) / (F - D)
    a_bot = one("alpha", xb, P_BOT)
    print(f"relative volatility (PR, at the bubble point): top {a_top:.4f}, feed {a_feed:.4f} at {p_feed / 1e3:.0f} kPa(a), "
          f"bottom {a_bot:.4f}; feed q {q:.3f} on the feed stage")
    print(f"Underwood minimum reflux, q {q:.3f}: alpha top {underwood(a_top, q):.1f}, feed {underwood(a_feed, q):.1f}, "
          f"bottom {underwood(a_bot, q):.1f}, geometric mean top/bottom {underwood(math.sqrt(a_top * a_bot), q):.1f}")
    # the pinch on the PR equilibrium curve at the feed stage's pressure (constant molar overflow)
    xs = np.linspace(0.05, 0.995, 20000)
    ys = y_eq(xs, np.full_like(xs, p_feed))
    yq = q / (q - 1) * xs - Z / (q - 1)
    xf = xs[np.argmin(np.abs(ys - yq))]
    m = xs >= xf
    lv = np.max((XD_SPEC - ys[m]) / (XD_SPEC - xs[m]))
    print(f"pinch on the PR equilibrium curve (constant molar overflow): feed pinch at x {xf:.4f}, minimum reflux {lv / (1 - lv):.2f}")
    if not quick:
        for n in (150, 175, 200, 300):
            r, nf = best_feed(n)
            print(f"stage by stage: {n} stages need reflux {r:.2f} (best feed stage {nf})")
    for n, nf in ((N_DESIGN, FEED_DESIGN), (300, 160)):
        old = solve(n, nf, 15.0)
        print(f"the former reflux 15 (D-009) on {n} stages, feed stage {nf}: distillate x(C3H6) {old['xd']:.4f}, "
              f"propylene recovery {D * old['xd'] / (F * Z):.4f} (specification {XD_SPEC:.5f}, 0.985)")
    res = solve(N_DESIGN, FEED_DESIGN, R_DESIGN)
    slip = D * (1 - res["xd"]) / (F * (1 - Z))
    rec = D * res["xd"] / (F * Z)
    print(f"design: {N_DESIGN} stages, feed stage {FEED_DESIGN}, reflux {R_DESIGN}: distillate x(C3H6) {res['xd']:.5f} "
          f"(specification {XD_SPEC:.5f}), bottoms x(C3H6) {res['xb']:.5f}; propylene recovery {rec:.4f}, propane slip {slip:.5f}; "
          f"top {res['t'][0]:.2f} K, bottom {res['t'][-1]:.2f} K; overhead vapour {(R_DESIGN + 1) * D:.0f} kmol/h; "
          f"condenser {res['qc']:.1f} MW, reboiler {res['qr']:.1f} MW")


if __name__ == "__main__":
    main()
