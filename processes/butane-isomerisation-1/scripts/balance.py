"""What core cannot calculate in the n-butane isomerisation plant (DESIGN.md D-008).

`cheme process propagate --fill` solves the material balance from process/flowsheet.yaml: the
conversion steps R201 and R301, the component separators C101, C201 and V301, the two design
specifications (the tetrachloroethylene and the caustic) and the recycle (tear S18); it also
writes the inter-cooler duty Q6 from its conversion model. This script reads the propagated
streams and gives what core has no model for:

- the temperatures of the deisobutaniser feed after the adiabatic let-down and mixing (S2), the
  side draw (S4) and the bottoms (S5) at their bubble points, the compressed hydrogen (S8), the
  combined reactor feed (S12), the two sides of the feed-effluent exchanger at its outlets (S13,
  S24, both two-phase), the stabiliser feed after the trim cooler and its let-down (S16), the
  stabiliser net gas at its dew point (S17) and the stabiliser bottoms at their bubble point
  (S18);
- the duties of the deisobutaniser (Q1 reboiler, Q2 condenser) from the Underwood minimum
  reflux at an ASSUMED multiple, the C5 drag cooler (Q3), the feed-effluent exchanger (Q4, the
  largest duty whose hot and cold curves stay an ASSUMED 10 K apart everywhere inside it, found
  by walking both sides through the exchanger), the steam heater (Q5), the stabiliser (Q7
  reboiler; its overhead cooled on cooling water, Q10, and condensed to the net gas's dew point
  on chilled water, Q8) from a stage-by-stage model of C-201 at its design stages and reflux
  (D-012), the stabiliser feed's trim cooler (Q9), the pumps (P1, P3, P4) and the hydrogen
  compressor (P2).

It also prints, as cross-checks that no flowsheet value depends on: the reactor outlet against
the n-butane/isobutane equilibrium of Chen, Wilhoit and Zwolinski (1975, Table 15), the reactor
heat on Peng-Robinson against core's ideal-gas duty, the Fenske and Gilliland stage counts and
the reflux-to-feed ratio of the deisobutaniser, and the plant's utilities against node P11 of the
Port of Rotterdam model (Tan et al. 2024). The REF BREF 2015 example of an isomerisation unit
(Table 3.71) is printed for information only, not as a check (DESIGN.md D-008).

Property basis: Peng-Robinson (thermo 0.6.1, PRMIX) with thermo's TRC ideal-gas heat capacities and
the ChemSep PR binary interaction parameters that thermo ships (IPDB 'ChemSep PR'), read at run
time and written into no file (DESIGN.md L-2, SRC-8). NaOH, NaCl and water stay out of the
equation of state: the scrubber's few kilowatts are not calculated (D-007).

Run: cheme run scripts/balance.py (prints the table; writes the balance-output JSON of the
library's ADR 0027 when BALANCE_OUTPUT names a file).
"""

from __future__ import annotations

import json
import math
import os
import warnings
from pathlib import Path

import yaml

warnings.filterwarnings("ignore")
ROOT = Path(__file__).resolve().parent.parent
HOURS = 8000.0

EOS_IDS = ["H2", "N2", "CH4", "C2", "C3", "IC4", "NC4", "IC5", "HCL", "PCE"]
CAS = {"H2": "1333-74-0", "N2": "7727-37-9", "CH4": "74-82-8", "C2": "74-84-0", "C3": "74-98-6",
       "IC4": "75-28-5", "NC4": "106-97-8", "IC5": "78-78-4", "HCL": "7647-01-0", "PCE": "127-18-4"}

# design choices (DESIGN.md D-005, D-006, D-008), each ASSUMED unless marked
C101_TOP_KPA = 700.0  # deisobutaniser top: isobutane condenses at about 324 K on cooling water
# pressure rises down the column, top to feed tray to side draw to bottom: 80 kPa over about 93
# theoretical stages (roughly 0.6 kPa per real tray)
C101_FEED_KPA = 740.0
C101_SIDE_KPA = 770.0
C101_BOT_KPA = 780.0
C101_R_FACTOR = 1.15  # operating reflux / Underwood minimum reflux
C201_KPA = 2000.0  # stabiliser top (node P11's fuel gas leaves at 20 bar)
C201_BOT_KPA = 2030.0
# stabiliser stage by stage (D-012): equilibrium stages counted from the partial condenser (stage
# 1) to the reboiler (stage C201_STAGES), the feed on C201_FEED_STAGE; the reflux ratio (mol of
# reflux per mol of net gas) and the bottoms flow of the flowsheet are the two specifications
C201_STAGES = 60
C201_FEED_STAGE = 12
C201_REFLUX = 27.0
C201_C3_RECOVERY = 0.995  # ASSUMED: the least share of the propane that must reach the net gas
C201_CW_OUT_K = 313.15  # the top vapour on cooling water down to here, the rest on chilled water
E201_DT_MIN = 10.0  # feed-effluent exchanger: minimum approach anywhere inside it, K
E201_HOT_OUT_KPA = 3050.0  # the effluent leaving E-201 (S24)
E203_OUT_K = 360.15  # trim cooler E-203: the effluent cooled on cooling water before the let-down
K201_IN_KPA, K201_OUT_KPA = 1500.0, 3300.0
K201_EFF = 0.75  # isentropic efficiency of the hydrogen compressor
DRIVE_EFF = 0.95  # motor
PUMP_EFF = 0.65  # pump and motor
DP = {"c101_reflux": 300.0, "side": 3300.0 - C101_SIDE_KPA, "c201_reflux": 250.0, "caustic": 300.0}
CAUSTIC_CIRC_M3H = 20.0  # scrubber circulation, ASSUMED
# Node P11 of the Port of Rotterdam model (Tan et al. 2024, CC BY 4.0), its utilities per year;
# for the cross-check only
P11 = {"LLPS_TJ": 2008.51, "MPS_TJ": 249.27, "EL_TJ": 7.45, "CW_TJ": 597.48, "CHW_TJ": 1519.75,
       "product_kt": 549.0, "feed_kt": 576.039}


def load():
    fs = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))
    mat = yaml.safe_load((ROOT / "process/materials.yaml").read_text(encoding="utf-8"))
    rx = yaml.safe_load((ROOT / "process/reactions.yaml").read_text(encoding="utf-8"))
    return fs, {c["id"]: c for c in mat["components"]}, rx


def kmol(stream: dict, comps: dict) -> dict[str, float]:
    """Component flows in kmol/h of a propagated stream (flow in kg/h)."""
    st = stream["state"]["design"]
    comp = st["composition"]
    x = {c: v for c, v in comp["values"].items() if v > 0}
    flow = st["flow"]["value"]
    if comp["basis"] == "mole_fraction":
        total = flow / sum(v * comps[c]["molar_mass"] for c, v in x.items())
        return {c: total * v for c, v in x.items()}
    return {c: flow * v / comps[c]["molar_mass"] for c, v in x.items()}


_FLASH = None


def flasher():
    """Peng-Robinson VL flash over the hydrocarbon, hydrogen and HCl components."""
    global _FLASH
    if _FLASH is None:
        from thermo import CEOSGas, CEOSLiquid, ChemicalConstantsPackage, FlashVL, PRMIX
        from thermo.interaction_parameters import IPDB

        consts, props = ChemicalConstantsPackage.from_IDs([CAS[c] for c in EOS_IDS])
        kijs = IPDB.get_ip_asymmetric_matrix("ChemSep PR", consts.CASs, "kij")
        kw = {"eos_kwargs": {"Tcs": consts.Tcs, "Pcs": consts.Pcs, "omegas": consts.omegas, "kijs": kijs},
              "HeatCapacityGases": props.HeatCapacityGases}
        _FLASH = FlashVL(consts, props, liquid=CEOSLiquid(PRMIX, **kw), gas=CEOSGas(PRMIX, **kw))
    return _FLASH


def zs(n: dict[str, float]) -> tuple[list[float], float]:
    tot = sum(n.get(c, 0.0) for c in EOS_IDS)
    return [n.get(c, 0.0) / tot for c in EOS_IDS], tot


def h(n: dict[str, float], t: float, p_kpa: float) -> float:
    """Enthalpy flow, kW, Peng-Robinson relative to the ideal gas at 298.15 K."""
    z, tot = zs(n)
    return flasher().flash(T=t, P=p_kpa * 1e3, zs=z).H() * tot / 3600.0


def t_ph(n: dict[str, float], h_kw: float, p_kpa: float):
    z, tot = zs(n)
    r = flasher().flash(H=h_kw * 3600.0 / tot, P=p_kpa * 1e3, zs=z)
    return r.T, r.VF


def bubble(n: dict[str, float], p_kpa: float) -> float:
    z, _ = zs(n)
    return flasher().flash(P=p_kpa * 1e3, VF=0, zs=z).T


def dew(n: dict[str, float], p_kpa: float) -> float:
    z, _ = zs(n)
    return flasher().flash(P=p_kpa * 1e3, VF=1, zs=z).T


def k_values(n: dict[str, float], t: float, p_kpa: float) -> dict[str, float]:
    """K = phi_liquid / phi_vapour of each component at t, p, both phases at the mixture's composition."""
    z, _ = zs(n)
    f = flasher()
    liq = f.liquid.to(T=t, P=p_kpa * 1e3, zs=z)
    gas = f.gas.to(T=t, P=p_kpa * 1e3, zs=z)
    return {c: lp / gp for c, lp, gp in zip(EOS_IDS, liq.phis(), gas.phis())}


def rho_liq(n: dict[str, float], t: float, p_kpa: float) -> float:
    z, _ = zs(n)
    f = flasher()
    mw_mix = sum(zi * m for zi, m in zip(z, f.constants.MWs))  # g/mol
    return mw_mix / 1000.0 / f.liquid.to(T=t, P=p_kpa * 1e3, zs=z).V()


def add(*ns: dict[str, float]) -> dict[str, float]:
    out: dict[str, float] = {}
    for n in ns:
        for c, v in n.items():
            out[c] = out.get(c, 0.0) + v
    return out


def scale(n: dict[str, float], f: float) -> dict[str, float]:
    return {c: v * f for c, v in n.items()}


# ---- the stabiliser stage by stage (D-012) ------------------------------------------------------
# Equilibrium stages with the MESH equations (component balances, phase equilibrium, energy
# balances) on Peng-Robinson, solved inside-out: an outer loop fits, at each stage's temperature
# and phase compositions, ln K = a + b / T and liquid and vapour enthalpies linear in T to the
# Peng-Robinson values; an inner Newton solves the MESH equations on those models; the outer loop
# repeats until the models stop moving the temperatures. Stage 0 here is the partial condenser
# (its vapour the net gas, its liquid the reflux), the last stage the reboiler; the specifications
# replace their energy balances: the reflux ratio and the bottoms flow.

def _pr_stage(comps: list[str], t: float, p_kpa: float, x, y):
    """K-values and molar enthalpies (kJ/kmol) of a liquid x and a vapour y on Peng-Robinson."""
    import numpy as np

    f = flasher()
    idx = [EOS_IDS.index(c) for c in comps]

    def full(z):
        out = [0.0] * len(EOS_IDS)
        for k, i in enumerate(idx):
            out[i] = float(z[k])
        return out

    liq = f.liquid.to(T=t, P=p_kpa * 1e3, zs=full(x))
    gas = f.gas.to(T=t, P=p_kpa * 1e3, zs=full(y))
    pl, pg = liq.phis(), gas.phis()
    return np.array([pl[i] / pg[i] for i in idx]), liq.H(), gas.H()


def _wilson_vapour(comps: list[str], t: float, p_kpa: float, x):
    """A vapour in equilibrium with x by Wilson's K-values: only to start the first outer loop."""
    import numpy as np

    c = flasher().constants
    idx = [EOS_IDS.index(k) for k in comps]
    tc = np.array([c.Tcs[i] for i in idx])
    pc = np.array([c.Pcs[i] for i in idx])
    w = np.array([c.omegas[i] for i in idx])
    y = pc / (p_kpa * 1e3) * np.exp(5.373 * (1 + w) * (1 - tc / t)) * x
    return y / y.sum()


def stabiliser(feed: dict[str, float], h_feed_kw: float, bottoms_kmol: float, n_stages: int, feed_stage: int,
               reflux: float, p_top: float, p_bot: float) -> dict:
    """C-201 stage by stage; feed_stage counts from 1 at the condenser. Returns profiles and duties."""
    import numpy as np

    comps = [c for c in EOS_IDS if feed.get(c, 0.0) > 0.0]
    nc, n = len(comps), n_stages
    nv = 2 * nc + 1
    nf = feed_stage - 1
    fv = np.array([feed[c] for c in comps])
    d_kmol = fv.sum() - bottoms_kmol
    p = np.linspace(p_top, p_bot, n)
    spec = {"reflux": reflux}

    def residuals(x, m):
        s = x.reshape(n, nv)
        l, v, t = s[:, :nc], s[:, nc:2 * nc], s[:, 2 * nc]
        ll, vv = l.sum(1), v.sum(1)
        k = np.exp(m["a"] + m["b"] / t[:, None])
        hl = m["hl0"] + m["hl1"] * (t - m["t0"])
        hv = m["hv0"] + m["hv1"] * (t - m["t0"])
        r = np.zeros((n, nv))
        fj = np.zeros((n, nc))
        fj[nf] = fv
        r[:, :nc] = (np.vstack([np.zeros(nc), l[:-1]]) + np.vstack([v[1:], np.zeros(nc)]) + fj - l - v) / 100.0
        r[:, nc:2 * nc] = (k * l * (vv / ll)[:, None] - v) / 100.0
        hf = np.zeros(n)
        hf[nf] = h_feed_kw * 3600.0
        e_in = np.concatenate([[0.0], ll[:-1] * hl[:-1]]) + np.concatenate([vv[1:] * hv[1:], [0.0]]) + hf
        r[:, 2 * nc] = (e_in - ll * hl - vv * hv) / 3.6e6  # MW
        r[0, 2 * nc] = (ll[0] - spec["reflux"] * vv[0]) / 100.0
        r[-1, 2 * nc] = (ll[-1] - bottoms_kmol) / 100.0
        return r.ravel()

    def jacobian(x, m):
        """Finite differences; a stage's equations see only its own and its neighbours' variables,
        so every third stage is perturbed at once."""
        r0 = residuals(x, m)
        jac = np.zeros((x.size, x.size))
        for color in range(3):
            for k in range(nv):
                dx = np.zeros(x.size)
                cols = [j * nv + k for j in range(color, n, 3)]
                for i in cols:
                    dx[i] = max(abs(x[i]) * 1e-6, 1e-9) if k < 2 * nc else 1e-5
                dr = residuals(x + dx, m) - r0
                for i in cols:
                    j = i // nv
                    rows = slice(max(0, j - 1) * nv, min(n, j + 2) * nv)
                    jac[rows, i] = dr[rows] / dx[i]
        return r0, jac

    def models(x, start: bool, prev):
        s = x.reshape(n, nv)
        l, v, t = s[:, :nc], s[:, nc:2 * nc], s[:, 2 * nc]
        m = {k: np.zeros((n, nc)) for k in ("a", "b")}
        m.update({k: np.zeros(n) for k in ("hl0", "hl1", "hv0", "hv1")})
        m["t0"] = t.copy()
        for j in range(n):
            xj = fv / fv.sum() if start else l[j] / l[j].sum()
            yj = _wilson_vapour(comps, t[j], p[j], xj) if start else v[j] / v[j].sum()
            k1, hla, hva = _pr_stage(comps, t[j], p[j], xj, yj)
            k2, hlb, hvb = _pr_stage(comps, t[j] + 1.0, p[j], xj, yj)
            if prev is not None and (abs(hva - hla) < 100.0 or np.abs(np.log(k1)).max() < 1e-3):
                # one root only (the phases coincide): keep this stage's previous model
                for key in ("a", "b", "hl1", "hv1"):
                    m[key][j] = prev[key][j]
                m["hl0"][j] = prev["hl0"][j] + prev["hl1"][j] * (t[j] - prev["t0"][j])
                m["hv0"][j] = prev["hv0"][j] + prev["hv1"][j] * (t[j] - prev["t0"][j])
                continue
            m["b"][j] = (np.log(k2) - np.log(k1)) / (1.0 / (t[j] + 1.0) - 1.0 / t[j])
            m["a"][j] = np.log(k1) - m["b"][j] / t[j]
            m["hl0"][j], m["hl1"][j], m["hv0"][j], m["hv1"][j] = hla, hlb - hla, hva, hvb - hva
        return m

    def start(r0: float):
        """Constant molar overflow at reflux r0; temperatures from the net gas's region at the
        condenser to near the bottoms' bubble point at the feed stage and flat below it; component
        flows from the tridiagonal balances on K-values of the feed's composition."""
        q = 0.976
        t = np.array([299.0 + (373.0 - 299.0) * j / max(nf, 1) if j <= nf else 373.0 + 6.0 * (j - nf) / (n - 1 - nf)
                      for j in range(n)])
        ll = np.array([r0 * d_kmol if j < nf else r0 * d_kmol + q * fv.sum() for j in range(n)])
        ll[-1] = bottoms_kmol
        vv = np.array([d_kmol] + [(r0 + 1) * d_kmol if j <= nf else r0 * d_kmol + q * fv.sum() - bottoms_kmol
                                  for j in range(1, n)])
        zf = fv / fv.sum()
        kk = np.array([_pr_stage(comps, t[j], p[j], zf, _wilson_vapour(comps, t[j], p[j], zf))[0] for j in range(n)])
        l0 = np.zeros((n, nc))
        for k in range(nc):
            sk = kk[:, k] * vv / ll
            a = np.diag(-(1 + sk)) + np.diag(np.ones(n - 1), -1) + np.diag(sk[1:], 1)
            rhs = np.zeros(n)
            rhs[nf] = -fv[k]
            l0[:, k] = np.linalg.solve(a, rhs)
        l0 = np.clip(l0, 1e-12, None)
        return np.concatenate([l0, kk * l0 * (vv / ll)[:, None], t[:, None]], axis=1).ravel()

    def converge(x, m):
        """Outer loop of the inside-out method from x; returns (x, models, outer loops) or None."""
        for outer in range(30):
            m = models(x, m is None, m)
            t_old = x.reshape(n, nv)[:, 2 * nc].copy()
            for _ in range(60):
                r, jac = jacobian(x, m)
                norm = np.linalg.norm(r)
                if not np.isfinite(norm):
                    return None
                if norm < 1e-9:
                    break
                try:
                    step = np.linalg.solve(jac, -r).reshape(n, nv)
                except np.linalg.LinAlgError:  # an exactly zero pivot: the least-squares step instead
                    step = np.linalg.lstsq(jac, -r, rcond=None)[0].reshape(n, nv)
                # each flow changes by a factor 0.1 to 10 at most, each temperature by 20 K at
                # most; the step is halved until the residual falls
                lam = 1.0
                for _ in range(9):
                    s = x.reshape(n, nv).copy()
                    s[:, :2 * nc] = np.maximum(s[:, :2 * nc] * np.clip(1.0 + lam * step[:, :2 * nc] / s[:, :2 * nc], 0.1, 10.0), 1e-20)
                    s[:, 2 * nc] = np.clip(s[:, 2 * nc] + np.clip(lam * step[:, 2 * nc], -20.0, 20.0), 250.0, 420.0)
                    if np.linalg.norm(residuals(s.ravel(), m)) < norm:
                        break
                    lam *= 0.5
                x = s.ravel()
            if np.abs(x.reshape(n, nv)[:, 2 * nc] - t_old).max() < 1e-3 and norm < 1e-8:
                return x, m, outer
        return None

    # directly at the design reflux; if that start fails, continuation in the reflux ratio from a
    # low reflux, each step started from the last solution (a step that fails is halved)
    spec["reflux"] = reflux
    sol = converge(start(reflux), None)
    r_done = reflux
    if sol is None:
        r_done = min(2.0, reflux)
        spec["reflux"] = r_done
        sol = converge(start(r_done), None)
        if sol is None:
            raise RuntimeError("C-201: the stage-by-stage model did not converge at the start")
    x, m, outer = sol
    step_r = 3.0
    while r_done < reflux:
        r_try = min(reflux, r_done + step_r)
        spec["reflux"] = r_try
        sol = converge(x, m)
        if sol is None:
            step_r /= 2.0
            if step_r < 0.1:
                raise RuntimeError(f"C-201: the stage-by-stage model did not converge above reflux {r_done:g}")
            continue
        x, m, outer = sol
        r_done = r_try

    s = x.reshape(n, nv)
    l, v, t = s[:, :nc], s[:, nc:2 * nc], s[:, 2 * nc]
    hl, hv, eq_err = np.zeros(n), np.zeros(n), 0.0
    for j in range(n):  # the converged stages checked on Peng-Robinson itself
        xj, yj = l[j] / l[j].sum(), v[j] / v[j].sum()
        k, hl[j], hv[j] = _pr_stage(comps, t[j], p[j], xj, yj)
        eq_err = max(eq_err, float(np.abs(k * xj - yj).max()))
    ll, vv = l.sum(1), v.sum(1)
    q_cond = float(vv[1] * hv[1] - vv[0] * hv[0] - ll[0] * hl[0]) / 3600.0
    q_reb = q_cond + float(vv[0] * hv[0] + ll[-1] * hl[-1]) / 3600.0 - h_feed_kw
    return {"comps": comps, "t": t, "l": l, "v": v, "p": p, "q_cond": q_cond, "q_reb": q_reb, "eq_err": eq_err,
            "outer": outer,
            "net_gas": {c: float(v[0][k]) for k, c in enumerate(comps)},
            "reflux": {c: float(l[0][k]) for k, c in enumerate(comps)},
            "top_vapour": {c: float(v[1][k]) for k, c in enumerate(comps)},
            "bottoms": {c: float(l[-1][k]) for k, c in enumerate(comps)}}


def main() -> None:
    from scipy.optimize import brentq

    fs, comps, reactions = load()
    streams = {s["id"]: s for s in fs["streams"] if s.get("kind") != "energy"}
    n = {sid: {c: v for c, v in kmol(s, comps).items() if c in EOS_IDS} for sid, s in streams.items()
         if sid not in ("S19", "S20", "S21", "S23")}
    st = {sid: s["state"]["design"] for sid, s in streams.items()}
    temp = {sid: s["temperature"]["value"] for sid, s in st.items()}
    pres = {sid: s["pressure"]["value"] for sid, s in st.items()}
    mass = {sid: s["flow"]["value"] for sid, s in st.items()}
    mw = {c: comps[c]["molar_mass"] for c in comps}
    out: dict[str, dict] = {}

    # ---- stabiliser bottoms, side draw and C5 drag at their bubble points (D-005, D-006)
    t18 = bubble(n["S18"], C201_BOT_KPA)
    t4b = bubble(n["S4"], C101_SIDE_KPA)
    t5 = bubble(n["S5"], C101_BOT_KPA)
    out["S18"] = {"temperature": round(t18, 2)}
    out["S5"] = {"temperature": round(t5, 2)}

    # ---- deisobutaniser feed: S1 and S18 let down to the feed tray and mixed adiabatically
    h1 = h(n["S1"], temp["S1"], pres["S1"])
    h18 = h(n["S18"], t18, C201_BOT_KPA)
    n2 = n["S2"]
    t2, vf2 = t_ph(n2, h1 + h18, C101_FEED_KPA)
    out["S2"] = {"temperature": round(t2, 2),
                 "phase": "two-phase" if 0.0 < vf2 < 1.0 else ("vapor" if vf2 >= 1.0 else "liquid")}

    # ---- deisobutaniser C-101: Underwood minimum reflux on the iso/normal butane keys, the
    # relative volatilities from Peng-Robinson K-values at the feed tray (D-005, D-008)
    kv = k_values(n2, t2, C101_FEED_KPA)
    alpha = {c: kv[c] / kv["NC4"] for c in ("IC4", "NC4", "IC5")}
    z2, tot2 = zs(n2)
    xf = {c: n2.get(c, 0.0) / tot2 for c in ("IC4", "NC4", "IC5")}
    # feed quality q from the enthalpies of the feed's saturated liquid and vapour at the tray
    hl = h(n2, bubble(n2, C101_FEED_KPA), C101_FEED_KPA)
    hv = h(n2, dew(n2, C101_FEED_KPA), C101_FEED_KPA)
    q = (hv - (h1 + h18)) / (hv - hl)
    theta = brentq(lambda th: sum(alpha[c] * xf[c] / (alpha[c] - th) for c in xf) - (1.0 - q), 1.0 + 1e-6, alpha["IC4"] - 1e-6)
    n3 = n["S3"]
    d_tot = sum(n3.values())
    xd = {c: n3.get(c, 0.0) / d_tot for c in ("IC4", "NC4", "IC5")}
    r_min = sum(alpha[c] * xd[c] / (alpha[c] - theta) for c in xd) - 1.0
    r_op = C101_R_FACTOR * r_min
    t_top_dew = dew(n3, C101_TOP_KPA)
    t_top_bub = bubble(n3, C101_TOP_KPA)
    v_top = scale(n3, r_op + 1.0)
    reflux = scale(n3, r_op)
    # total condenser: the top vapour at its dew point to the distillate and reflux subcooled to the
    # product's 314.25 K (node P11)
    q2 = h(v_top, t_top_dew, C101_TOP_KPA) - h(v_top, temp["S3"], C101_TOP_KPA)
    # side draw leaves at its bubble point and is pumped to 3300 kPa(a)
    h4 = h(n["S4"], t4b, C101_SIDE_KPA)
    w_side = mass["S4"] / 3600.0 / rho_liq(n["S4"], t4b, C101_SIDE_KPA) * DP["side"] / PUMP_EFF
    t4, _ = t_ph(n["S4"], h4 + w_side * PUMP_EFF, pres["S4"])
    out["S4"] = {"temperature": round(t4, 2)}
    h3 = h(n3, temp["S3"], C101_TOP_KPA)
    h5 = h(n["S5"], t5, C101_BOT_KPA)
    q1 = q2 + h3 + h4 + h5 - (h1 + h18)
    q3 = h5 - h(n["S6"], temp["S6"], pres["S6"])
    # Fenske and Gilliland (Molokanov) for the stage count, printed only
    xs = {c: n["S4"].get(c, 0.0) / sum(n["S4"].values()) for c in ("IC4", "NC4")}
    n_min = math.log((xd["IC4"] / xd["NC4"]) * (xs["NC4"] / xs["IC4"])) / math.log(alpha["IC4"])
    xg = (r_op - r_min) / (r_op + 1.0)
    yg = 1.0 - math.exp((1.0 + 54.4 * xg) / (11.0 + 117.2 * xg) * (xg - 1.0) / math.sqrt(xg))
    n_th = (n_min + yg) / (1.0 - yg)

    # ---- hydrogen compressor K-201: one stage, isentropic efficiency K201_EFF (D-008)
    z7, tot7 = zs(n["S7"])
    f = flasher()
    s_in = f.flash(T=temp["S7"], P=K201_IN_KPA * 1e3, zs=z7)
    s_is = f.flash(S=s_in.S(), P=K201_OUT_KPA * 1e3, zs=z7)
    dh_act = (s_is.H() - s_in.H()) / K201_EFF
    t8 = f.flash(H=s_in.H() + dh_act, P=K201_OUT_KPA * 1e3, zs=z7).T
    p2 = dh_act * tot7 / 3600.0 / DRIVE_EFF
    out["S8"] = {"temperature": round(t8, 2)}

    # ---- combined reactor feed S12 (S4 pumped, S8, S11)
    h8 = h(n["S8"], t8, K201_OUT_KPA)
    h11 = h(n["S11"], temp["S11"], pres["S11"])
    h12 = h4 + w_side * PUMP_EFF + h8 + h11
    t12, _ = t_ph(n["S12"], h12, pres["S12"])
    out["S12"] = {"temperature": round(t12, 2)}

    # ---- feed-effluent exchanger E-201 and heater E-202 (D-004, D-008). Counter-current: the
    # cold reactor feed (S12, 3300 to 3250 kPa(a)) boils at about 399-412 K, the effluent (S15,
    # 3100 to 3050 kPa(a)) condenses at about 388-400 K, so the curves can cross inside the
    # exchanger although both ends look wide. The profile is walked along the duty, both sides
    # flashed at each point; Q4 is the largest duty with E201_DT_MIN everywhere
    h15 = h(n["S15"], temp["S15"], pres["S15"])
    p12, p13 = pres["S12"], pres["S13"]

    def e201_profile(q4: float, steps: int = 40) -> tuple[float, float, float, float]:
        """Smallest hot-minus-cold temperature inside E-201 at duty q4, with where it occurs."""
        worst = (math.inf, 0.0, 0.0, 0.0)
        for i in range(steps + 1):
            q = q4 * i / steps  # heat given up by the effluent from its inlet (the hot end)
            th, _ = t_ph(n["S15"], h15 - q, pres["S15"] + (E201_HOT_OUT_KPA - pres["S15"]) * i / steps)
            tc, _ = t_ph(n["S12"], h12 + q4 - q, p13 + (p12 - p13) * i / steps)
            if th - tc < worst[0]:
                worst = (th - tc, q, th, tc)
        return worst

    q4 = brentq(lambda q: e201_profile(q)[0] - E201_DT_MIN, 2000.0, 12000.0, xtol=0.5)
    dt_min, q_pinch, th_pinch, tc_pinch = e201_profile(q4)
    h13 = h12 + q4
    t13, vf13 = t_ph(n["S13"], h13, p13)
    out["S13"] = {"temperature": round(t13, 2), "phase": "two-phase" if 0.0 < vf13 < 1.0 else ("vapor" if vf13 >= 1.0 else "liquid")}
    h14 = h(n["S14"], temp["S14"], pres["S14"])
    q5 = h14 - h13
    h24 = h15 - q4  # the effluent leaving E-201
    t24, vf24 = t_ph(n["S15"], h24, E201_HOT_OUT_KPA)
    out["S24"] = {"temperature": round(t24, 2), "phase": "two-phase" if 0.0 < vf24 < 1.0 else ("vapor" if vf24 >= 1.0 else "liquid")}
    # ---- trim cooler E-203 on cooling water, then the let-down to the stabiliser's feed tray (D-006)
    h16 = h(n["S15"], E203_OUT_K, E201_HOT_OUT_KPA)
    q9 = h24 - h16
    t16, vf16 = t_ph(n["S16"], h16, pres["S16"])
    out["S16"] = {"temperature": round(t16, 2)}

    # ---- stabiliser C-201 stage by stage (D-006, D-012): feed S16 with its enthalpy after the
    # let-down, the flowsheet's bottoms flow and C201_REFLUX mol of reflux per mol of net gas. The
    # net gas leaves the partial condenser in equilibrium with the reflux, so at its own dew point
    # (S17 keeps the dew point of the flowsheet's net gas; the column's condenser temperature is
    # printed against it). The top vapour is cooled on cooling water to C201_CW_OUT_K and on
    # chilled water to the condenser temperature
    n17 = n["S17"]
    z17, tot17 = zs(n17)
    dew17 = flasher().flash(P=C201_KPA * 1e3, VF=1, zs=z17)
    t17 = dew17.T
    out["S17"] = {"temperature": round(t17, 2)}
    c201_split = next(s for s in fs["steps"] if s["id"] == "C201")["recovery"]["outlets"]["top"]
    col = stabiliser(n["S16"], h16, sum(n["S18"].values()), C201_STAGES, C201_FEED_STAGE, C201_REFLUX,
                     C201_KPA, C201_BOT_KPA)
    q7 = col["q_reb"]
    t_top1 = float(col["t"][1])
    h_top1 = h(col["top_vapour"], t_top1, C201_KPA)
    q8_cw = h_top1 - h(col["top_vapour"], C201_CW_OUT_K, C201_KPA)
    q8 = col["q_cond"] - q8_cw
    rec201 = {c: col["net_gas"].get(c, 0.0) / n["S16"][c] for c in col["comps"]}
    n_reflux = col["reflux"]
    m_reflux201 = sum(v * mw[c] for c, v in n_reflux.items())

    # ---- pumps (D-008)
    m_reflux101 = r_op * mass["S3"]
    p1 = (m_reflux101 / 3600.0 / rho_liq(n3, temp["S3"], C101_TOP_KPA) * DP["c101_reflux"] / PUMP_EFF + w_side)
    p4 = m_reflux201 / 3600.0 / rho_liq(n_reflux, t17 - 0.5, C201_KPA) * DP["c201_reflux"] / PUMP_EFF
    p3 = (CAUSTIC_CIRC_M3H / 3600.0 * DP["caustic"] + mass["S19"] / 3600.0 / 1110.0 * 2000.0) / PUMP_EFF

    for key, value in (("Q1", q1), ("Q2", q2), ("Q3", q3), ("Q4", q4), ("Q5", q5), ("Q7", q7), ("Q8", q8),
                       ("Q9", q9), ("Q10", q8_cw), ("P1", p1), ("P2", p2), ("P3", p3), ("P4", p4)):
        out[key] = {"duty": round(value, 1)}
    for k, v in out.items():
        print(k, v)

    # ---- cross-checks (printed only)
    product = mass["S3"]
    print(f"C-101: alpha iC4/nC4 {alpha['IC4']:.3f}, iC5/nC4 {alpha['IC5']:.3f} at the feed tray ({t2:.1f} K, "
          f"vapour fraction {vf2:.3f}, q {q:.3f}); Rmin {r_min:.2f}, R {r_op:.2f} (mol/mol distillate); "
          f"Nmin {n_min:.1f}, N {n_th:.0f} theoretical stages (Gilliland-Molokanov); top {t_top_bub:.1f}-{t_top_dew:.1f} K at "
          f"{C101_TOP_KPA:.0f} kPa(a); side draw {t4b:.1f} K, bottoms {t5:.1f} K")
    print(f"C-101 reflux {m_reflux101 / 1000:.0f} t/h, {m_reflux101 / mass['S2']:.2f} kg per kg of feed (US 7 638 675 B2: "
          f"2.5-4 reflux to feed for conventional deisobutanisers); reboiler {q1 / 1000:.2f} MW, condenser {q2 / 1000:.2f} MW")
    print(f"E-201: {q4:.0f} kW, minimum approach {dt_min:.1f} K inside (at {q_pinch:.0f} kW from the hot end: effluent "
          f"{th_pinch:.1f} K, feed {tc_pinch:.1f} K); feed leaves at {t13:.1f} K vapour fraction {vf13:.3f}, effluent at "
          f"{t24:.1f} K vapour fraction {vf24:.3f} (end approaches {temp['S15'] - t13:.1f} and {t24 - t12:.1f} K)")
    print(f"E-203: {q9:.0f} kW to cooling water, effluent to {E203_OUT_K:.2f} K; S16 {t16:.1f} K vapour fraction {vf16:.3f} "
          f"at {pres['S16']:.0f} kPa(a)")
    t_col = col["t"]
    print(f"C-201: {C201_STAGES} stages (condenser and reboiler included), feed on stage {C201_FEED_STAGE}, reflux "
          f"{C201_REFLUX:g} mol per mol of net gas ({m_reflux201 / 1000:.1f} t/h); converged in {col['outer'] + 1} outer "
          f"loops, largest |K x - y| on Peng-Robinson {col['eq_err']:.1e}; condenser {t_col[0]:.2f} K (net gas S17 at its "
          f"dew point {t17:.2f} K, {t17 - 298.15:.2f} K above cooling water's supply), top stage {t_top1:.1f} K, feed "
          f"stage {t_col[C201_FEED_STAGE - 1]:.1f} K, bottoms {t_col[-1]:.2f} K (S18 bubble point {t18:.2f} K); reboiler "
          f"{q7:.0f} kW, condenser {col['q_cond']:.0f} kW: {q8_cw:.0f} kW on cooling water to {C201_CW_OUT_K:.2f} K, "
          f"{q8:.0f} kW on chilled water")
    print("C-201 share of each component to the net gas (the flowsheet's split in brackets): " + ", ".join(
        f"{c} {rec201[c]:.5f} ({c201_split.get(c, 0.0):g})" for c in col["comps"]))
    if rec201["C3"] < C201_C3_RECOVERY:
        raise SystemExit(f"C-201 sends only {rec201['C3']:.4f} of the propane to the net gas, below {C201_C3_RECOVERY}")
    print(f"C-201 propane left in the bottoms {col['bottoms']['C3']:.4f} kmol/h ({col['bottoms']['C3'] * mw['C3']:.2f} kg/h, "
          f"{col['bottoms']['C3'] * mw['C3'] / mass['S3'] * 1e6:.0f} ppm(wt) of the product if all of it goes overhead in C-101)")
    # equilibrium of the isomerisation at the lag reactor's outlet: Chen et al. 1975 Table 15,
    # log10 K at 400 and 500 K interpolated linearly in 1/T
    t_r = temp["S15"]
    log_k = 0.51 + (0.29 - 0.51) * (1 / 400.0 - 1 / t_r) / (1 / 400.0 - 1 / 500.0)
    k_eq = 10.0 ** log_k
    x_eq = k_eq / (1.0 + k_eq)
    n14, n15 = kmol(streams["S14"], comps), kmol(streams["S15"], comps)
    x_in = n14["IC4"] / (n14["IC4"] + n14["NC4"])
    x_out = n15["IC4"] / (n15["IC4"] + n15["NC4"])
    print(f"isomerisation at {t_r:.2f} K: K {k_eq:.2f}, equilibrium isobutane {x_eq * 100:.1f} mol% of the butanes "
          f"(Chen et al. 1975); feed {x_in * 100:.1f}, outlet {x_out * 100:.1f} mol%, approach "
          f"{(x_out - x_in) / (x_eq - x_in) * 100:.0f} % of the way; effluent iC4/nC4 mass ratio "
          f"{n15['IC4'] / n15['NC4']:.2f}")
    dhr = {r["id"]: r["heat_of_reaction"]["value"] / 1000.0 for r in reactions["reactions"] if "heat_of_reaction" in r}
    ext = {"ISO": None}
    nc4_in = n14["NC4"]
    conv = {r["id"]: r["conversion"]["value"] for r in reactions["reactions"]}
    ext = {"ISO": conv["ISO"] * nc4_in, "HC1": conv["HC1"] * nc4_in, "HC2": conv["HC2"] * nc4_in,
           "CLX": n14.get("PCE", 0.0)}
    q_rx = -sum(ext[k] * dhr[k] for k in ext) / 3.6
    q_pr = q_rx - (h15 - h14)
    print(f"R-201 heat released {q_rx:.0f} kW; inter-cooler on Peng-Robinson {q_pr:.0f} kW (core's ideal-gas duty is "
          f"the flowsheet's Q6)")
    steam_llp = q1
    steam_mp = q5 + q7
    power = p1 + p2 + p3 + p4
    q6 = next(e["state"]["design"]["duty"]["value"] for e in fs["streams"] if e["id"] == "Q6")
    cooling = q2 + q3 + q6 + q9 + q8_cw
    tj = 3600.0 * HOURS / 1e9  # kW -> TJ/a
    print(f"per kg of isobutane: LLP steam {steam_llp / product:.4f} kWh/kg ({steam_llp * tj:.0f} TJ/a; node P11 "
          f"{P11['LLPS_TJ']:.0f}), MP steam {steam_mp / product:.4f} kWh/kg ({steam_mp * tj:.0f} TJ/a; P11 {P11['MPS_TJ']:.0f}), "
          f"power {power / product:.5f} kWh/kg ({power * tj:.1f} TJ/a; P11 {P11['EL_TJ']:.1f}), cooling water "
          f"{cooling / product:.4f} kWh/kg with core's Q6 ({cooling * tj:.0f} TJ/a; {(cooling - q6 + q_pr) / product:.4f} with "
          f"the Peng-Robinson inter-cooler), chilled water {q8 / product:.4f} kWh/kg ({q8 * tj:.1f} TJ/a); together "
          f"{(cooling + q8) * tj:.0f} TJ/a against node P11's cooling and chilled water {P11['CW_TJ'] + P11['CHW_TJ']:.0f}")
    feed = mass["S1"]
    print(f"per t of fresh feed (for information, not a check, D-008: REF BREF 2015 Table 3.71, an unspecified example "
          f"of an isomerisation unit, 20-30 kWh electricity, 300-600 kg steam): power "
          f"{power / feed * 1000:.1f} kWh/t; steam as condensing heat {(steam_llp + steam_mp) / feed * 1000:.0f} kWh/t, "
          f"about {(steam_llp / 2135.0 * 3600 + steam_mp / 1878.0 * 3600) / feed * 1000:.0f} kg/t at node P11's "
          f"condensing heats; node P11 {(940.59 + 132.74) / P11['feed_kt'] * 1000:.0f} kg/t")
    w3 = {c: v * mw[c] for c, v in n3.items()}
    print("product S3 wt%: " + ", ".join(f"{c} {v / product * 100:.3f}" for c, v in sorted(w3.items(), key=lambda kv: -kv[1])))
    print(f"isobutane product {product * HOURS / 1e6:.1f} kt/a (node P11 {P11['product_kt']}), yield "
          f"{product / feed:.4f} kg/kg fresh butane (P11 {P11['product_kt'] / P11['feed_kt']:.4f})")

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": {"design": out}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
