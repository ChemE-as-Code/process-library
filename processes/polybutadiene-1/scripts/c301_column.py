"""Independent C-301 check (D-017), adapted from propylene-pdh-1/scripts/c402_column.py.

Run with cheme run scripts/c301_column.py. Binary PR with thermo's ChemSep PR
fallback for this missing pair (ASSUMED kij=0). Interpolate bubble properties
between pressures, solve BD balances by Newton and update flows from energy
balances around the condenser through each successive tray. No files written.
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import yaml
from scipy.interpolate import CubicSpline
from scipy.linalg import solve_banded
from scipy.optimize import brentq

from thermo import ChemicalConstantsPackage, CEOSGas, CEOSLiquid, PRMIX, FlashVL
from thermo.interaction_parameters import IPDB

ROOT = Path(__file__).resolve().parent.parent


P_TOP, P_BOT = 450e3, 470e3
consts, props = ChemicalConstantsPackage.from_IDs(["106-99-0", "110-54-3"])  # butadiene, hexane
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
    """Saturated property at the liquid's butadiene fraction x and pressure p (Pa)."""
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


fs = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text())
feed = next(s for s in fs["streams"] if s["id"] == "S20")["state"]["design"]
Z = feed["composition"]["values"]["BD"]
# Recover the simulator's molar basis from the recorded split (different
# molecular weights and rounded mass flows matter for this small difference).
column = yaml.safe_load((ROOT / "process/simulation.yaml").read_text())["specs"]["C301"]
B = column["reboiler_spec"]["flow"]["value"]
run = json.loads((ROOT / "process/simulation-run.json").read_text())
bd = {s["id"]: s["values"]["composition"]["values"]["BD"]
      for s in run["cases"]["design"]["streams"] if s["id"] in {"S3", "S21"}}
D = B * (Z - bd["S21"]) / (bd["S3"] - Z)
F = B + D
XD_SPEC = max(0.90, (F * Z - B * 0.0002) / D, 0.96445 * F * Z / D)
zs = [Z, 1 - Z]
HF = FL.flash(zs=zs, P=feed["pressure"]["value"] * 1000, T=feed["temperature"]["value"]).H()


def feed_q(p: float) -> float:
    bub = FL.flash(zs=[Z, 1 - Z], P=p, VF=0)
    dew = FL.flash(zs=[Z, 1 - Z], P=p, VF=1)
    return (dew.H() - HF) / (dew.H() - bub.H())


def solve(n: int, nf: int, r: float, x0=None, tol=1e-11):
    """Column of n stages, feed on stage nf (1 = condenser), reflux ratio r. Flows kmol/h."""
    p = np.linspace(P_TOP, P_BOT, n)
    b = F - D
    fv = np.zeros(n)
    fv[nf - 1] = F
    fcum = np.cumsum(fv)
    x = np.full(n, Z) if x0 is None else x0.copy()
    v = np.full(n, (r + 1) * D)
    v[0] = 0.0
    for _outer in range(250):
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
        for _ in range(80):  # Newton on the butadiene balances with a line search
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
        v = 0.5 * (v + vn)
        if dv < 1e-8:
            break
    else:
        raise RuntimeError("energy iteration failed")
    if np.max(np.abs(g)) > 1e-8:
        raise RuntimeError("BD balances failed")
    if np.any(np.diff(x) > 1e-3):  # a pinch below the minimum reflux may wobble by 1e-5, no more
        raise RuntimeError(f"no monotone profile for {n} stages, feed {nf}, reflux {r}")
    t = prop("T", x, p)
    hl = prop("hL", x, p)
    qc = (r + 1) * D * (prop("HV", x, p)[1] - hl[0]) / 3.6e6  # MW
    qr = (b * hl[-1] + D * hl[0] - F * HF) / 3.6e6 + qc
    return {"x": x, "t": t, "v": v, "qc": qc, "qr": qr, "xd": x[0], "xb": x[-1]}


def r_needed(n: int, nf: int, lo=10.0, hi=60.0) -> float:
    memo = {}

    def f(r):
        res = solve(n, nf, r, memo.get("x"))
        memo["x"] = res["x"]
        return res["xd"] - XD_SPEC

    f(hi)  # the high reflux first: its profile starts the lower ones
    return brentq(f, lo, hi, xtol=1e-3)


if __name__ == "__main__":
    n, nf = column["stages"], column["feed_stage"]
    p = np.linspace(P_TOP, P_BOT, n)[nf - 1]
    flash = FL.flash(zs=zs, P=float(p), H=HF)
    print("F D cap at D/F=.004", F, D, 0.004 / Z)
    print("kij P T VF bubble q", KIJ, p, flash.T, flash.VF, FL.flash(zs=zs, P=p, VF=0).T, feed_q(p))
    for stages, tray, r in ((n, nf, 5.6), (n, nf, column["condenser_spec"]["reflux_ratio"]),
                            (48, 24, 21.0)):
        result = solve(stages, tray, r)
        print(stages, tray, r, {k: float(result[k]) for k in ("xd", "xb", "qc", "qr")})
        recovery = D * result["xd"] / (F * Z)
        meets_spec = result["xd"] >= 0.90 and result["xb"] <= 0.0002 and recovery >= 0.96445
        print("BD recovery", recovery)
        if meets_spec != (r != 5.6):
            raise RuntimeError(f"Unexpected separation at {stages} stages and R={r}")
    for count in (n, 48, 96, 144, 192, 288):
        print(count, count // 2, r_needed(count, count // 2, hi=33 if count == n else (22 if count == 48 else 17)))
