# check-script: DESIGN.md D-007 and D-008 (the columns' splits, minimum refluxes, property model)
"""The three columns of the morpholine plant, checked independently of the flowsheet's splits.

process/flowsheet.yaml gives C-101, C-102 and C-103 as component separators whose splits are
ASSUMED. This script calculates what those splits rest on and prints it; it supplies no
flowsheet value.

1. Property model of C-102: NRTL for water/morpholine (one binary pair of the ChemSep tables that
   the open-source package thermo ships) and for water/2-methoxyethanol (two parameters fitted
   here to the atmospheric azeotrope of US 5,151,160 A: 99.9 C, 78 wt% water); 2-methoxyethanol
   with morpholine, and the heavies with everything, ideal (ASSUMED); vapour ideal, thermo's
   vapour pressures. Compared with the published vapour/liquid distribution of morpholine in
   boiling water and with a Henry's-law compilation.
2. A stage-by-stage column (constant molar overflow, total condenser, equilibrium stages) for
   Example 1 of CN 102002019 A, a plant crude distilled with direct steam: calculated bottoms
   against the reported ones.
3. The same column for C-102 at the flowsheet's feed S23 and the water content of S25: the split against
   the flowsheet's, and the minimum reflux (the reflux below which a column of 200 stages
   no longer makes the split).
4. C-103: Underwood's minimum reflux and Fenske's minimum stages for morpholine over
   aminodiglycol (Raoult's law).
5. C-101: the water in the ammonia vapour at the partial condenser and the pinch reflux at the
   feed (Peng-Robinson with one ammonia/water interaction parameter from the same tables; the
   crude's organics taken as water, ASSUMED).

Run: cheme run scripts/columns.py
"""

from __future__ import annotations

import math
import os
import warnings
from pathlib import Path

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")  # small matrices: threads only slow them down

import numpy as np
import yaml
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq, fsolve
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
from thermo import PRMIX, CEOSGas, CEOSLiquid, Chemical, ChemicalConstantsPackage, FlashVL
from thermo.interaction_parameters import IPDB

warnings.filterwarnings("ignore")
ROOT = Path(__file__).resolve().parent.parent
CAS = {"H2O": "7732-18-5", "MOE": "109-86-4", "MOR": "110-91-8", "ADG": "929-06-6",
       "DEG": "111-46-6"}
IDS = list(CAS)
MW = np.array([18.015, 76.095, 87.122, 105.137, 106.121])
CHEM = {c: Chemical(cas) for c, cas in CAS.items()}
GRID = np.linspace(280.0, 520.0, 49)
LNP = CubicSpline(GRID, [[math.log(CHEM[c].VaporPressure(t)) for c in IDS] for t in GRID])
ATM = 101325.0

# C-102 (D-007)
STAGES, FEED, REFLUX = 56, 14, 4.0  # theoretical stages with condenser and reboiler
DP_STAGE = 350.0  # Pa per theoretical stage, ASSUMED

BIJ = np.zeros((5, 5))
ALPHA = np.full((5, 5), 0.3)


def psat(t):
    """Pa, one row per temperature (a cubic spline of the logarithm on a 5 K grid)."""
    return np.exp(LNP(np.atleast_1d(t)))


def gamma(t, x):
    """NRTL activity coefficients, one row per stage."""
    t = np.atleast_1d(t)
    x = np.atleast_2d(x)
    tau = BIJ[None] / t[:, None, None]
    g = np.exp(-ALPHA[None] * tau)
    s = np.einsum("nj,nji->ni", x, g)
    r = np.einsum("nj,nji->ni", x, tau * g) / s
    return np.exp(r + np.einsum("nij,nj->ni", g * (tau - r[:, None, :]), x / s))


def set_parameters():
    pair = [CAS["H2O"], CAS["MOR"]]
    b = IPDB.get_ip_asymmetric_matrix("ChemSep NRTL", pair, "bij")
    a = IPDB.get_ip_asymmetric_matrix("ChemSep NRTL", pair, "alphaij")
    BIJ[0, 2], BIJ[2, 0] = b[0][1], b[1][0]
    ALPHA[0, 2] = ALPHA[2, 0] = a[0][1]
    t_az, w = 273.15 + 99.9, 0.78
    x_moe = (1 - w) / MW[1] / ((1 - w) / MW[1] + w / MW[0])

    def f(p):
        BIJ[0, 1], BIJ[1, 0] = p
        x = np.array([1 - x_moe, x_moe, 0, 0, 0])
        k = gamma(t_az, x)[0] * psat(t_az)[0] / ATM
        return k[:2] - 1.0

    BIJ[0, 1], BIJ[1, 0] = fsolve(f, [100.0, 300.0])
    return x_moe


def bubble(x, p, t):
    for _ in range(60):
        f = (x * gamma(t, x) * psat(t)).sum(1)
        f2 = (x * gamma(t + 0.2, x) * psat(t + 0.2)).sum(1)
        d = np.clip(np.log(p / f) / (np.log(f2 / f) / 0.2), -10, 10)
        t = np.clip(t + d, 285.0, 515.0)
        if abs(d).max() < 1e-6:
            break
    return t


def column(z, water, reflux, n, nf, p, steam=0.0, ns=None, flash=0.0):
    """Bottoms, distillate (kmol per time) and end temperatures; constant molar overflow. Stage 0
    is the total condenser, n - 1 the reboiler; the feed z enters stage nf (a
    fraction *flash* of it as vapour), steam ns.
    *water* is the bottoms' mole fraction of water: the distillate rate follows from it."""
    ns = n - 2 if ns is None else ns
    c, v, feed, idx = len(z), len(z) + 1, z.sum(), np.arange(n)
    src = np.zeros((n, c))
    src[nf] += z
    src[ns, 0] += steam

    def flows(dist):
        vap = (reflux + 1) * dist - np.where(idx > ns, steam, 0.0)
        vap = vap - np.where(idx > nf, flash * feed, 0.0)
        vap[0] = 0.0
        liq = reflux * dist + np.where(idx >= nf, (1 - flash) * feed, 0.0)
        liq[-1] = feed + steam - dist
        out = liq.copy()
        out[0] += dist
        return vap, liq, out

    # implicit relaxation from the feed's composition, some water left in the bottoms
    dist = 0.9 * (z[0] + steam)
    vap, liq, out = flows(dist)
    x, t, dt = np.tile(z / feed, (n, 1)), np.full(n, 385.0), 0.2
    for _ in range(80):
        t = bubble(x, p, t)
        k = gamma(t, x) * psat(t) / p[:, None]
        m = np.zeros((c, n, n))
        m[:, idx, idx] = -(out[None] + vap[None] * k.T) - feed / dt / 5
        m[:, idx[1:], idx[:-1]] = liq[:-1]
        m[:, idx[:-1], idx[1:]] = vap[1:] * k.T[:, 1:]
        rhs = -(x * feed / dt / 5 + src)
        x = np.maximum(np.linalg.solve(m, rhs.T[..., None])[..., 0].T, 1e-30)
        x /= x.sum(1, keepdims=True)
        dt = min(dt * 1.2, 50.0)
    u = np.concatenate([np.log(x), bubble(x, p, t)[:, None]], axis=1)

    def residual(u, dist, target, dx=0.0):  # u: ln x and T; dx: a step in x (differences)
        vap, liq, out = flows(dist)
        x, t = np.exp(u[:, :c]) + dx, u[:, c]
        y = x * gamma(t, x) * psat(t) / p[:, None]
        r = src - out[:, None] * x - vap[:, None] * y
        r[1:] += liq[:-1, None] * x[:-1]
        r[:-1] += vap[1:, None] * y[1:]
        r = np.concatenate([r / feed, (y.sum(1) - 1.0)[:, None]], axis=1)
        return np.append(r.ravel(), u[-1, 0] - target)

    def newton(u, dist, target):
        r = residual(u, dist, target)
        for _ in range(40):  # block-tridiagonal by differences in three colours, one border
            if abs(r).max() < 1e-9:
                return u, dist
            rows, cols, vals = [], [], []
            for colour in range(3):
                js = np.arange(colour, n, 3)
                for q in range(v):
                    w, dx, h = u.copy(), np.zeros((n, c)), 1e-3 if q == c else 1e-7
                    if q == c:
                        w[js, q] += h
                    else:
                        dx[js, q] = h
                    d = ((residual(w, dist, target, dx) - r) / h)[:-1].reshape(n, v)
                    for off in (-1, 0, 1):
                        ok = js[(js + off >= 0) & (js + off < n)]
                        scale = 1.0 if q == c else np.exp(u[ok, q])  # d/d ln x = x d/dx
                        for e in range(v):
                            rows.append((ok + off) * v + e)
                            cols.append(ok * v + q)
                            vals.append(d[ok + off, e] * scale)
            h = 1e-6 * dist
            rows += [np.arange(n * v), np.array([n * v])]
            cols += [np.full(n * v, n * v), np.array([(n - 1) * v])]
            vals += [((residual(u, dist + h, target) - r) / h)[:-1], np.array([1.0])]
            jac = coo_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))))
            step = spsolve(jac.tocsc(), -r)
            du = step[:-1].reshape(n, v)
            lam = min(1.0, 15.0 / max(abs(du[:, c]).max(), 1e-9), 4.0 / abs(du[:, :c]).max())
            while True:
                w = u + lam * du
                w[:, :c] = np.clip(w[:, :c], -80.0, 0.5)
                rn = residual(w, dist + lam * step[-1], target)
                if np.linalg.norm(rn) < np.linalg.norm(r) or lam < 1e-3:
                    break
                lam /= 2
            u, dist, r = w, dist + lam * step[-1], rn
        return None

    u, dist = newton(u, dist, u[-1, 0]) or (u, dist)
    goal, at, step = math.log(water), u[-1, 0], 1.0
    while True:  # towards the wanted water content, each solution the next one's start
        target = goal if abs(goal - at) <= step else at + math.copysign(step, goal - at)
        found = newton(u, dist, target)
        if found is None:
            step /= 3
            if step < 1e-3:
                raise SystemExit(f"column of {n} stages at reflux {reflux}: not converged")
            continue
        (u, dist), at, step = found, target, 1.5 * step
        if target == goal:
            break
    x, t = np.exp(u[:, :c]), u[:, c]
    return {"btm": x[-1] * (feed + steam - dist), "dist": x[0] * dist, "top": t[0],
            "bottom": t[-1]}


def kmol(stream, mw):
    st = stream["state"]["design"]
    v = st["composition"]["values"]
    if st["composition"]["basis"] == "mole_fraction":
        total = st["flow"]["value"] / sum(x * mw[c] for c, x in v.items())
        return {c: total * x for c, x in v.items()}
    return {c: st["flow"]["value"] * w / mw[c] for c, w in v.items()}


def underwood(alpha, z, xd):
    """Minimum reflux of a saturated-liquid feed (q = 1), constant relative volatilities; the
    keys are the first two components."""
    th = brentq(lambda s: sum(a * f / (a - s) for a, f in zip(alpha, z)),
                alpha[1] * (1 + 1e-9), alpha[0] * (1 - 1e-9))
    return sum(a * x / (a - th) for a, x in zip(alpha, xd)) - 1.0


def main() -> None:
    fs = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))
    mat = yaml.safe_load((ROOT / "process/materials.yaml").read_text(encoding="utf-8"))
    mw = {c["id"]: c["molar_mass"] for c in mat["components"]}
    n = {s["id"]: kmol(s, mw) for s in fs["streams"] if s.get("kind") != "energy"}

    x_az = set_parameters()
    print("1. Property model of C-102")
    print(f"  water/morpholine NRTL bij {BIJ[0, 2]:.2f}, {BIJ[2, 0]:.2f} K, alpha {ALPHA[0, 2]:.4f}; "
          f"water/2-methoxyethanol fitted bij {BIJ[0, 1]:.2f}, {BIJ[1, 0]:.2f} K, alpha 0.3 "
          f"(azeotrope at {100 * x_az:.2f} mol% 2-methoxyethanol)")
    e = np.array([1 - 2e-6, 1e-6, 1e-6, 0, 0])
    g = gamma(373.12, e)[0]
    ps = psat(373.12)[0]
    print(f"  dilute in boiling water at 1 atm: K(morpholine)/K(water) {g[2] * ps[2] / ps[0]:.3f}, "
          f"K(2-methoxyethanol)/K(water) {g[1] * ps[1] / ps[0]:.2f}")
    henry = 1.9e2 * math.exp(7800.0 * (1 / 373.12 - 1 / 298.15))  # mol/(m3 Pa), Sander (2023)
    print(f"  the same from Sander's Henry's-law constant extrapolated from 298 K: "
          f"{958.0 / 0.018015 / henry / ps[0]:.2f}")
    xs = np.array([0.02, 0.1, 0.3, 0.5, 0.7, 0.9, 0.98, 0.999])
    x = np.zeros((len(xs), 5))
    x[:, 0], x[:, 2] = xs, 1 - xs
    t = bubble(x, np.full(len(xs), ATM), np.full(len(xs), 380.0))
    k = gamma(t, x) * psat(t) / ATM
    print("  relative volatility water/morpholine at 1 atm (no azeotrope while above 1): "
          + ", ".join(f"x {a:g}: {b:.2f}" for a, b in zip(xs, k[:, 0] / k[:, 2])))

    print("\n2. CN 102002019 A, Example 1: 1.03 g/min of crude, 0.43 g/min of steam, reflux 3")
    # the N-alkylmorpholines (5.4 wt%), which the example takes overhead, left out; the rest heavies
    w = np.array([0.2987, 0.0046, 0.6031, 0.0, 0.0398])
    z = w / MW * 1.03
    steam = 0.43 / 18.015
    b = np.array([0.0368, 0.0006, 0.9029, 0.0, 0.0597]) / MW  # the reported bottoms
    water = b[0] / b.sum()
    for stages, nf, ns in ((12, 5, 10), (18, 8, 15)):
        r = column(z, water, 3.0, stages, nf, np.full(stages, ATM), steam, ns)
        b = 100 * r["btm"] * MW / (r["btm"] @ MW)
        print(f"  {stages} stages: bottoms {b[0]:.2f} wt% water, {b[1]:.3f} wt% 2-methoxyethanol at "
              f"{r['bottom'] - 273.15:.1f} C; {100 * r['dist'][1] / z[1]:.1f} % of it overhead "
              "(reported: 3.68, 0.06, 115 C, 91 %)")

    print("\n3. C-102 at the flowsheet's feed S23 and the water content of S25")
    f = n["S23"]
    z = np.array([f["H2O"], f["MOE"], f["MOR"], f["ADG"], f["DEG"] + f["MDEG"]])
    s25 = n["S25"]
    water = s25["H2O"] / sum(s25.values())  # as the flowsheet's dry crude

    cp = {c["id"]: c.get("liquid_heat_capacity", 0.0) for c in mat["components"]}
    x23 = z[None] / z.sum()
    t_feed = bubble(x23, np.array([ATM + DP_STAGE * FEED]), np.array([385.0]))[0]
    t23 = next(s for s in fs["streams"] if s["id"] == "S23")["state"]["design"]["temperature"]["value"]
    vf = sum(f[c] * cp[c] for c in f) * (t23 - t_feed) / z.sum() / 41000.0  # 41 MJ/kmol
    print(f"  the feed, {t23:.1f} K at C-101's pressure, boils at {t_feed:.1f} K here: "
          f"{100 * vf:.0f} mol% of it flashes")

    def c102(reflux, stages=STAGES, nf=FEED):
        p = ATM + DP_STAGE * STAGES * np.arange(stages) / stages
        return column(z, water, reflux, stages, nf, p, flash=vf)

    base = c102(REFLUX)

    def line(r):
        b = r["btm"] @ MW
        return (f"overhead {100 * r['dist'][1] / z[1]:.1f} % of the 2-methoxyethanol, "
                f"{100 * r['dist'][2] / z[2]:.3f} % of the morpholine; bottoms "
                f"{100 * r['btm'][0] * MW[0] / b:.4f} wt% water, "
                f"{100 * r['btm'][1] * MW[1] / b:.2f} wt% 2-methoxyethanol; "
                f"{r['top']:.1f} K top, {r['bottom']:.1f} K bottom")

    print(f"  {STAGES} stages, feed on {FEED}, reflux {REFLUX}: {line(base)}")
    print(f"  the flowsheet's split: {100 * n['S24']['MOE'] / z[1]:.1f} % and "
          f"{100 * n['S24']['MOR'] / z[2]:.3f} %")
    for reflux in (2.0, 3.0, 6.0):
        print(f"  reflux {reflux}: {line(c102(reflux))}")

    want_moe, want_mor = n["S24"]["MOE"] / z[1], n["S24"]["MOR"] / z[2]

    def lowest(ok, stages, nf):
        lo, hi = 1.0, 6.0
        for _ in range(7):
            mid = (lo + hi) / 2
            lo, hi = (lo, mid) if ok(c102(mid, stages, nf)) else (mid, hi)
        return hi

    def dry(r):  # water overhead with no more morpholine than the flowsheet's
        return r["dist"][2] / z[2] <= want_mor

    def split(r):  # and the flowsheet's 2-methoxyethanol overhead too
        return dry(r) and r["dist"][1] / z[1] >= want_moe

    print(f"  minimum reflux (200 stages, feed on 50): {lowest(dry, 200, 50):.2f} for water over "
          f"morpholine alone, {lowest(split, 200, 50):.2f} with the flowsheet's 2-methoxyethanol "
          f"overhead; lowest on the design's {STAGES} stages {lowest(split, STAGES, FEED):.2f}; "
          f"design {REFLUX}")

    print("\n4. C-103, morpholine over aminodiglycol, Raoult's law")
    f = n["S25"]
    t_mean = 0.5 * (330.0 + 420.0)
    ps = psat(t_mean)[0]
    keys = ["MOR", "ADG", "DEG"]
    feed = np.array([f["MOR"] + f["MOE"] + f["H2O"], f["ADG"], f["DEG"] + f["MDEG"]])
    top = np.array([n["S26"]["MOR"] + n["S26"]["MOE"] + n["S26"]["H2O"], n["S26"]["ADG"],
                    n["S26"]["DEG"]])
    al = np.array([ps[IDS.index(c)] for c in keys]) / ps[IDS.index("ADG")]
    btm = feed - top
    rmin = underwood(al, feed / feed.sum(), top / top.sum())
    nmin = math.log(top[0] / top[1] * btm[1] / btm[0]) / math.log(al[0])
    print(f"  relative volatility {al[0]:.0f} at {t_mean:.0f} K; Underwood minimum reflux {rmin:.4f} "
          f"(design 0.5); Fenske minimum {nmin:.1f} stages (design 8 theoretical, ASSUMED)")
    for p_kpa in (10.0,):
        t_top = brentq(lambda s: psat(s)[0][2] - p_kpa * 1e3, 290, 420)
        print(f"  morpholine boils at {t_top:.1f} K at {p_kpa:.0f} kPa(a)")

    print("\n5. C-101, ammonia over water by Peng-Robinson")
    kij = IPDB.get_ip_symmetric_matrix("ChemSep PR", ["7664-41-7", CAS["H2O"]], "kij")
    const, corr = ChemicalConstantsPackage.from_IDs(["ammonia", "water"])
    kw = {"eos_kwargs": {"Tcs": const.Tcs, "Pcs": const.Pcs, "omegas": const.omegas, "kijs": kij},
          "HeatCapacityGases": corr.HeatCapacityGases}
    flasher = FlashVL(const, corr, liquid=CEOSLiquid(PRMIX, **kw), gas=CEOSGas(PRMIX, **kw))

    def pr_bubble(xa, p):
        """Bubble temperature and ammonia in the vapour over a liquid with xa mol/mol ammonia."""
        r = flasher.flash(P=p, VF=0.0, zs=[xa, 1 - xa])
        return r.T, r.gas.zs[0]

    p_top = 800e3
    xa = brentq(lambda a: pr_bubble(a, p_top)[0] - 318.15, 0.3, 0.98, xtol=1e-4)
    y_top = pr_bubble(xa, p_top)[1]
    s17 = n["S17"]
    print(f"  condenser at 318.15 K and 800 kPa(a): vapour {100 * (1 - y_top):.2f} mol% water over a "
          f"reflux of {100 * xa:.0f} mol% ammonia; flowsheet {100 * s17['H2O'] / sum(s17.values()):.2f} mol%")
    feeds = {c: n["S19"].get(c, 0.0) + n["S22"].get(c, 0.0) for c in mw}
    tot = sum(v for c, v in feeds.items() if c not in ("H2", "CH4"))
    xf = feeds["NH3"] / tot
    tf, yf = pr_bubble(xf, 805e3)
    # rectifying section, partial condenser: (R) x_f + x_D = (R + 1) y_f at the feed pinch
    rpinch = (y_top - yf) / (yf - xf)
    print(f"  feeds together {100 * xf:.1f} mol% ammonia, bubble point {tf:.1f} K, vapour "
          f"{100 * yf:.2f} mol% ammonia: pinch reflux {max(rpinch, 0):.3f} (design 0.2)")


if __name__ == "__main__":
    main()
