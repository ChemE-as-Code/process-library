"""What core cannot calculate in the ethanolamines plant (DESIGN.md D-004, D-008).

`cheme process propagate --fill` solves the material balance of process/flowsheet.yaml: the
fresh ammonia and the make-up water (design specifications for the reactor feed of
US 5 545 757 A), the conversion step R101 with its selectivities, the component separators,
the vent splitter and the three recycles (tears S9, S12, S14), and writes R101's duty Q1 on
Hess's path for a liquid step (core ADR 0059). This script reads the streams propagate wrote
and gives what core has no model for:

- the temperatures of the streams core does not derive (DESIGN.md L-4): the outlets of the
  adiabatic mixers M101 (S4, with the work of the feed pumps P-101) and M102 (S5, with P-102's)
  and the ammonia vapour at the compressor's discharge (S12);
- every other duty and power (kW): the energy streams Q2 to Q12 and P1 to P4, on one enthalpy
  basis: liquids from 298.15 K at the constant heat capacities of process/materials.yaml;
  a vapour as the liquid brought to its condensation temperature, the heat of vaporization
  there and the ideal-gas heat capacity above it; the column condensers as the reflux plus
  distillate condensed at the top temperature (and subcooled to the product's temperature), the
  reboilers from each column's balance. No property package of core covers ammonia, water and
  the ethanolamines (DESIGN.md L-2), and core has no column model (L-1).

It also prints two checks that are not flowsheet values:
- the arithmetic from BASF's split (52.6/33.9/13.5 wt% at 7.6 mol/mol) to R101's selectivities;
- a consecutive-reaction model (three competing second-order reactions of ethylene oxide with
  ammonia, MEA and DEA in a plug flow), its two relative rate constants fitted to that split,
  predicting the MEA share at 9.6 mol/mol, where US 5 545 757 A states 58.7 wt% (D-004);
- R101's duty on the same basis as core's, as a cross-check of Q1.

Run: cheme run scripts/balance.py (prints the tables; writes the balance-output JSON of the
library's ADR 0027 when BALANCE_OUTPUT names a file).
"""

from __future__ import annotations

import json
import math
import os
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
T0 = 298.15
R = 8.314462618  # kJ/(kmol K)

# Heats of vaporization, kJ/kmol, at the temperatures the columns condense at: thermo 0.6.1's
# EnthalpyVaporization (HEOS fits for ammonia, water, MEA and DEA, Morgan-Kobayashi for TEA),
# single values (DESIGN.md SRC-4, D-008)
HVAP = {
    318.5: {"NH3": 18293.0, "H2O": 43113.0},  # C-101's condenser and the vent
    334.0: {"H2O": 42436.0, "MEA": 58548.0},  # C-103's condenser
    358.0: {"NH3": 14301.0, "H2O": 41358.0},  # C-102's overhead vapour (its dew point)
    366.0: {"MEA": 55974.0, "H2O": 40987.0, "DEA": 78582.0},  # C-201's top
    395.0: {"MEA": 53681.0, "DEA": 76361.0, "TEA": 97810.0},  # C-202's top
    433.0: {"DEA": 73494.0, "TEA": 91437.0},  # C-203's top
}
# ideal-gas heat capacities of the vapour between 358 and 520 K, kJ/(kmol K): thermo 0.6.1's
# HEOS fits, the mean over that range (DESIGN.md SRC-4)
CP_GAS = {"NH3": 39.5, "H2O": 34.6}

# design choices (DESIGN.md D-005 to D-008), ASSUMED
REFLUX = {"C101": 0.5, "C103": 0.3, "C201": 0.5, "C202": 0.8, "C203": 0.5}
TOP_T = {"C101": 318.5, "C103": 334.0, "C201": 366.0, "C202": 395.0, "C203": 433.0}
ETA_PUMP = 0.65  # P-101 and P-102, hydraulic
ETA_COMPRESSOR = 0.75  # K-101, isentropic
ETA_DRIVE = 0.95  # motors
RHO_SOLUTION = 640.0  # kg/m3, 87 wt% aqueous ammonia near 320 K
RHO_EO = 880.0  # kg/m3, liquid ethylene oxide at 293 K
P_SUCTION_SOLUTION = 1800.0  # kPa(a), the ammonia solution tank T-101 (the recycle's pressure)
P_SUCTION_EO = 500.0  # kPa(a), ethylene oxide from storage under nitrogen
VACUUM_KW = {"C103": 40.0, "C201": 40.0, "C202": 50.0, "C203": 50.0}  # vacuum pumps
OTHER_PUMPS_KW = 60.0  # reflux, bottoms, recycle water and rundown pumps

# BASF's split at 7.6 mol/mol, one ethylene oxide feed point (US 5 545 757 A, SRC-1)
SPLIT_WT = {"MEA": 52.6, "DEA": 33.9, "TEA": 13.5}
RATIO = 7.6
MEA_AT_9_6 = 58.7  # wt%, the same patent's statement at 9.6 mol/mol


def load():
    flowsheet = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))
    materials = yaml.safe_load((ROOT / "process/materials.yaml").read_text(encoding="utf-8"))
    reactions = yaml.safe_load((ROOT / "process/reactions.yaml").read_text(encoding="utf-8"))
    comps = {c["id"]: c for c in materials["components"]}
    streams = {s["id"]: s for s in flowsheet["streams"] if s.get("kind") != "energy"}
    return flowsheet, comps, reactions, streams


def kmol(stream, comps):
    """Component flows, kmol/h, of a stream as propagate wrote it."""
    st = stream["state"]["design"]
    flow = st["flow"]["value"]
    comp = st["composition"]
    x = comp["values"]
    if comp["basis"] == "mole_fraction":
        mw = sum(x[c] * comps[c]["molar_mass"] for c in x)
        total = flow / mw
        return {c: total * x[c] for c in x if x[c] > 0}
    return {c: flow * x[c] / comps[c]["molar_mass"] for c in x if x[c] > 0}


def state(stream, key):
    return stream["state"]["design"][key]["value"]


def h_liq(flows, t, comps):
    """kW of a liquid at t from the liquids at 298.15 K."""
    return sum(n * comps[c]["liquid_heat_capacity"] * (t - T0) for c, n in flows.items()) / 3600.0


def h_vap(flows, t, t_sat, comps):
    """kW of a vapour at t: the liquid to t_sat, its heat of vaporization there, the gas above."""
    total = 0.0
    for c, n in flows.items():
        total += n * (comps[c]["liquid_heat_capacity"] * (t_sat - T0) + HVAP[t_sat][c]
                      + CP_GAS.get(c, 0.0) * (t - t_sat))
    return total / 3600.0


def latent(flows, t_top):
    return sum(n * HVAP[t_top][c] for c, n in flows.items()) / 3600.0


def solve_t(target_kw, flows, comps, lo=250.0, hi=600.0):
    for _ in range(200):
        mid = (lo + hi) / 2
        if h_liq(flows, mid, comps) > target_kw:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


# ------------------------------------------------------------------ the split and its check
MW = {"MEA": 61.084, "DEA": 105.137, "TEA": 149.190}


def selectivities():
    n = {c: SPLIT_WT[c] / MW[c] for c in SPLIT_WT}
    eo = n["MEA"] + 2 * n["DEA"] + 3 * n["TEA"]
    return {c: n[c] / eo for c in n}, eo


def consecutive_split(ratio, a, b):
    """wt% MEA, DEA, TEA after all the ethylene oxide has reacted, kmol per kmol EO fed.

    Plug flow (or batch) with competing second-order reactions EO + A -> B: dN/dxi for the
    ethylene oxide consumed xi, with the rate constants of MEA and DEA relative to ammonia's
    (a = k2/k1, b = k3/k1). RK4 in xi from 0 to 1."""
    y = [ratio, 0.0, 0.0, 0.0]  # NH3, MEA, DEA, TEA

    def f(v):
        nh3, mea, dea, _ = v
        s = nh3 + a * mea + b * dea
        return [-nh3 / s, (nh3 - a * mea) / s, (a * mea - b * dea) / s, b * dea / s]

    steps = 2000
    h = 1.0 / steps
    for _ in range(steps):
        k1 = f(y)
        k2 = f([y[i] + h / 2 * k1[i] for i in range(4)])
        k3 = f([y[i] + h / 2 * k2[i] for i in range(4)])
        k4 = f([y[i] + h * k3[i] for i in range(4)])
        y = [y[i] + h / 6 * (k1[i] + 2 * k2[i] + 2 * k3[i] + k4[i]) for i in range(4)]
    w = [y[1] * MW["MEA"], y[2] * MW["DEA"], y[3] * MW["TEA"]]
    return [100 * x / sum(w) for x in w]


def fit_rate_ratios():
    """Newton on (k2/k1, k3/k1) so that the model gives BASF's MEA and DEA shares at 7.6."""
    p = [5.0, 4.0]
    for _ in range(30):
        base = consecutive_split(RATIO, *p)
        r = [base[0] - SPLIT_WT["MEA"], base[1] - SPLIT_WT["DEA"]]
        if max(abs(x) for x in r) < 1e-6:
            break
        jac = []
        for i in range(2):
            q = list(p)
            q[i] *= 1.001
            s = consecutive_split(RATIO, *q)
            jac.append([(s[0] - base[0]) / (q[i] - p[i]), (s[1] - base[1]) / (q[i] - p[i])])
        det = jac[0][0] * jac[1][1] - jac[1][0] * jac[0][1]
        d0 = (r[0] * jac[1][1] - r[1] * jac[1][0]) / det
        d1 = (jac[0][0] * r[1] - jac[0][1] * r[0]) / det
        p = [p[0] - d0, p[1] - d1]
    return p


def main() -> None:
    fs, comps, reactions, streams = load()
    n = {sid: kmol(s, comps) for sid, s in streams.items()}
    t = {sid: state(s, "temperature") for sid, s in streams.items()}
    mass = {sid: state(s, "flow") for sid, s in streams.items()}
    out: dict[str, dict] = {}

    # ---- the split (D-004)
    sel, eo_per_100 = selectivities()
    print("R101 selectivities from BASF's split at 7.6 mol/mol (kmol per kmol EO converted):")
    print(f"  ethylene oxide per 100 kg of amines {eo_per_100:.4f} kmol; "
          + ", ".join(f"{c} {v:.8f}" for c, v in sel.items()))
    a, b = fit_rate_ratios()
    print(f"Consecutive model fitted at 7.6: k2/k1 = {a:.2f}, k3/k1 = {b:.2f}")
    for ratio in (3.0, 5.0, 7.6, 9.6, 12.0, 20.0):
        s = consecutive_split(ratio, a, b)
        print(f"  NH3:EO {ratio:5.1f} -> MEA {s[0]:5.1f}, DEA {s[1]:5.1f}, TEA {s[2]:5.1f} wt%")
    s96 = consecutive_split(9.6, a, b)[0]
    print(f"  at 9.6 the model gives {s96:.1f} wt% MEA; US 5 545 757 A states {MEA_AT_9_6} wt%")

    # ---- pumps and the mixers (D-004, D-008)
    v_sol = mass["S4"] / RHO_SOLUTION / 3600.0  # m3/s
    p1_shaft = v_sol * (state(streams["S4"], "pressure") - P_SUCTION_SOLUTION) / ETA_PUMP
    v_eo = mass["S2"] / RHO_EO / 3600.0
    p2_shaft = v_eo * (state(streams["S2"], "pressure") - P_SUCTION_EO) / ETA_PUMP
    out["P1"] = {"duty": round(p1_shaft / ETA_DRIVE, 1)}
    out["P2"] = {"duty": round(p2_shaft / ETA_DRIVE, 1)}
    h_in = sum(h_liq(n[s], t[s], comps) for s in ("S1", "S3", "S9", "S14")) + p1_shaft
    t["S4"] = round(solve_t(h_in, n["S4"], comps), 2)
    out["S4"] = {"temperature": t["S4"]}
    h_in = h_liq(n["S2"], t["S2"], comps) + h_liq(n["S4"], t["S4"], comps) + p2_shaft
    t["S5"] = round(solve_t(h_in, n["S5"], comps), 2)
    out["S5"] = {"temperature": t["S5"]}

    # ---- K-101 (D-005): ideal gas, mean heat capacity, isentropic efficiency
    gas = n["S11"]
    ntot = sum(gas.values())
    cp = sum(v * CP_GAS[c] for c, v in gas.items()) / ntot
    gamma = cp / (cp - R)
    p_in, p_out = state(streams["S11"], "pressure"), state(streams["S12"], "pressure")
    t2s = t["S11"] * (p_out / p_in) ** ((gamma - 1) / gamma)
    t["S12"] = round(t["S11"] + (t2s - t["S11"]) / ETA_COMPRESSOR, 1)
    out["S12"] = {"temperature": t["S12"]}
    w_k101 = ntot * cp * (t["S12"] - t["S11"]) / 3600.0
    out["P3"] = {"duty": round(w_k101 / ETA_DRIVE, 1)}

    # ---- R101 cross-check of core's Q1 (not in the output: propagate writes it)
    heats = {r["id"]: r["heat_of_reaction"]["value"] / 1000.0 * 1000.0 for r in reactions["reactions"]}
    d = {c: n["S6"].get(c, 0.0) - n["S5"].get(c, 0.0) for c in comps}
    xi3 = d["TEA"]
    xi2 = d["DEA"] + xi3
    xi1 = d["MEA"] + xi2
    q_rx = -(xi1 * heats["R1"] + xi2 * heats["R2"] + xi3 * heats["R3"]) / 3600.0
    sens = h_liq(n["S6"], t["S6"], comps) - h_liq(n["S5"], t["S5"], comps)
    print(f"R101: extents {xi1:.2f}, {xi2:.2f}, {xi3:.2f} kmol/h; heat released {q_rx:.1f} kW, "
          f"feed heated to the outlet {sens:.1f} kW, to cooling water {q_rx - sens:.1f} kW "
          "(cross-check of core's Q1)")

    # ---- C-101 (D-005): liquid ammonia overhead, total condenser at 318.5 K
    q3 = (1 + REFLUX["C101"]) * latent(n["S7"], TOP_T["C101"])
    h_s12 = h_vap(n["S12"], t["S12"], 358.0, comps)
    q2 = q3 + h_liq(n["S7"], t["S7"], comps) + h_liq(n["S10"], t["S10"], comps) \
        - h_liq(n["S6"], t["S6"], comps) - h_s12
    out["Q2"] = {"duty": round(q2, 1)}
    out["Q3"] = {"duty": round(q3, 1)}
    # the vent leaves the reflux drum as vapour: counted in the condenser's reflux drum balance
    # (its 13 kg/h are not condensed; their latent heat is within the rounding of Q3)

    # ---- C-102 (D-005): vapour overhead, reboiler only
    q4 = h_vap(n["S11"], t["S11"], 358.0, comps) + h_liq(n["S13"], t["S13"], comps) \
        - h_liq(n["S10"], t["S10"], comps)
    out["Q4"] = {"duty": round(q4, 1)}

    # ---- C-103 (D-006): water overhead, condensed at 334 K
    q6 = (1 + REFLUX["C103"]) * latent(n["S14"], TOP_T["C103"])
    q5 = q6 + h_liq(n["S14"], t["S14"], comps) + h_liq(n["S15"], t["S15"], comps) \
        - h_liq(n["S13"], t["S13"], comps)
    out["Q5"] = {"duty": round(q5, 1)}
    out["Q6"] = {"duty": round(q6, 1)}

    # ---- the amine columns (D-007): condensers subcool the products to their storage
    for col, feed, top, bot, qreb, qcond in (("C201", "S15", "S16", "S17", "Q7", "Q8"),
                                              ("C202", "S17", "S18", "S19", "Q9", "Q10"),
                                              ("C203", "S19", "S20", "S21", "Q11", "Q12")):
        tt = TOP_T[col]
        qc = (1 + REFLUX[col]) * latent(n[top], tt) + h_liq(n[top], tt, comps) \
            - h_liq(n[top], t[top], comps)
        qr = qc + h_liq(n[top], t[top], comps) + h_liq(n[bot], t[bot], comps) \
            - h_liq(n[feed], t[feed], comps)
        out[qreb] = {"duty": round(qr, 1)}
        out[qcond] = {"duty": round(qc, 1)}

    out["P4"] = {"duty": round(sum(VACUUM_KW.values()) + OTHER_PUMPS_KW, 1)}

    # ---- summary per kg of ethanolamines
    product = mass["S16"] + mass["S18"] + mass["S20"]
    mps = sum(out[q]["duty"] for q in ("Q2", "Q4", "Q5"))
    hps = sum(out[q]["duty"] for q in ("Q7", "Q9", "Q11"))
    q1 = next(s for s in fs["streams"] if s["id"] == "Q1")["state"]["design"]["duty"]["value"]
    cw = q1 + sum(out[q]["duty"] for q in ("Q3", "Q6", "Q8", "Q10", "Q12"))
    power = sum(out[p]["duty"] for p in ("P1", "P2", "P3", "P4"))
    print("\n| item | value | unit |\n|---|---|---|")
    for k, v in out.items():
        q = "temperature" if "temperature" in v else "duty"
        print(f"| {k} | {v[q]} | {'K' if q == 'temperature' else 'kW'} |")
    print(f"\nproducts {product:.1f} kg/h: MP steam {mps:.0f} kW ({mps / product:.3f} kWh/kg), "
          f"HP steam {hps:.0f} kW ({hps / product:.3f} kWh/kg), cooling water {cw:.0f} kW "
          f"({cw / product:.3f} kWh/kg), power {power:.0f} kW ({power / product:.4f} kWh/kg)")
    if any(out[q]["duty"] < 0 for q in out if q.startswith(("Q", "P"))):
        raise SystemExit("a duty came out negative: check the temperatures and the splits")
    if not math.isclose(s96, MEA_AT_9_6, abs_tol=1.0):
        print("warning: the consecutive model misses the patent's MEA share at 9.6 by more than 1 wt%")

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": {"design": out}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
