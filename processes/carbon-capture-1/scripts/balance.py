"""What core cannot calculate in the MEA post-combustion capture plant (DESIGN.md D-005 to D-009).

`cheme process propagate --fill` solves the material balance from process/flowsheet.yaml: the
direct-contact cooler C101, the absorber (mixer M201, the degradation step R201, the component
separator S201), the stripper C301 with its condenser and reflux drum, the reflux splitter X301,
the reclaimer S302, the compressor knock-out V401 and the TEG dryer D401 (component separators
and a splitter), the solvent loop (tear S22) and three design specifications: the MEA make-up for
the rich loading, the water bleed for 30 wt% MEA in the lean solvent and the reclaimer's NaOH
per tonne of CO2. It also writes R201's duty (Q2), the heat of the oxidative degradation, as
core's conversion-step duty.

This script has two parts.

1. `design()`: the split fractions and the conversion that the flowsheet's separators and R201
   carry (printed with --design), from the sourced design point (DESIGN.md D-003 to D-006):
   90 % of the flue gas's CO2 captured; lean and rich loadings 0.20 and 0.48 mol CO2/mol MEA
   (SRC-2, TCM baseline, Table 7); 30 wt% MEA in the lean solvent including its CO2 (SRC-2,
   Table 12); 1.6 kg MEA lost per t of CO2 (SRC-3, section 4.5), 67 % of it by oxidative
   degradation to ammonia (SRC-3) and the rest to the reclaimer waste (ASSUMED, D-006); the
   ammonia split between the depleted gas and the CO2 product as SRC-2 measured it (Table 11);
   MEA in the depleted gas at SRC-2's 0.0059 mg/Sm3 (dry, Table 10); water-saturated gases at the
   stated temperatures (IAPWS-95 vapour pressure, chemicals 1.5.2); the stripper's overhead
   water from the reboiler duty (below).
2. `main()`: with the propagated flowsheet, the temperatures core does not derive (blower and
   compressor discharges, the lean solvent after the lean/rich exchanger and the mixers) and the
   duties: DCC cooling (Q1), blower (P1), absorber and water-wash cooling (Q3), the lean/rich
   exchanger (Q4), the reboiler (Q5 = SRD x CO2 product, SRD 3.62 GJ/t from SRC-2 Table 7), the
   stripper condenser (Q6), the lean cooler (Q7), the CO2 compressor's six stages and coolers
   (P2, P3, Q8 to Q11) and the pumps (P4). It prints the plant's energy closure.

Enthalpy model (D-008): each component from its state at 298.15 K, liquids at the constant
liquid heat capacities of process/materials.yaml (core's basis), gases on the ideal-gas heat
capacities of thermo 0.6.1, water vapour with water's heat of vaporization at 298.15 K, CO2 in the
compression train on CoolProp's reference equation (Span-Wagner). CO2 dissolved in the solvent
carries the heat of absorption H_ABS (ASSUMED -85 kJ/mol, D-008); the reactions' formation
enthalpies are left out (R201's heat is core's Q2, added to the closure). Heats of mixing and the
pumps' heating of the liquids are left out.

Run: cheme run scripts/balance.py [--design] (prints the table; writes the balance-output JSON
of the library's ADR 0027 when BALANCE_OUTPUT names a file).
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
T0 = 298.15
P_REF = 101.325
MW = {"N2": 28.013, "O2": 31.999, "AR": 39.948, "CO2": 44.010, "H2O": 18.015, "MEA": 61.083,
      "NH3": 17.031, "HCOOH": 46.025, "NAOH": 39.997}
CAS = {"N2": "7727-37-9", "O2": "7782-44-7", "AR": "7440-37-1", "CO2": "124-38-9",
       "H2O": "7732-18-5", "MEA": "141-43-5", "NH3": "7664-41-7", "HCOOH": "64-18-6",
       "NAOH": "1310-73-2"}
GASES = ("N2", "O2", "AR", "CO2", "NH3")

# design point (DESIGN.md), sourced or ASSUMED
CAPTURE = 0.90  # D-003: share of the flue gas's CO2 captured, ASSUMED (NETL Case B31B.90, EBTF 90.46 %)
LEAN, RICH = 0.20, 0.48  # SRC-2 Table 7: lean / rich loading, mol CO2 per mol MEA
W_MEA = 0.30  # SRC-2 Table 12: MEA 30 wt% including CO2
SRD = 3.62  # SRC-2 Table 7: specific reboiler duty, MJ/kg CO2 (GJ/t)
MEA_LOSS = 1.6  # SRC-3 section 4.5: kg MEA per t CO2 captured
NH3_SHARE = 0.67  # SRC-3 section 4.5: share of the MEA loss emitted as NH3 ("approximately 67%")
NH3_GAS_G_H, NH3_PROD_G_H = 720.0, 24.9  # SRC-2 Tables 10, 11: NH3 in depleted gas / product, g/h
MEA_EMIS = 0.0059  # SRC-2 Table 10: MEA in the depleted gas, mg/Sm3 dry
V_SM3 = 8.314462618 * 288.15 / 101.325  # m3 per kmol at 15 degC and 101.325 kPa (SRC-2's Sm3)
NAOH_MOL, CAMPAIGN_T = 4299.0, 4941.0  # SRC-4 section 4.3 / 2.1: mol Na+ dosed, t CO2 captured
WASTE_WATER_RATIO = 1.0  # D-006: kg water per kg of solids in the reclaimer waste, ASSUMED
H_ABS = -85000.0  # D-008: heat of absorption of CO2 in 30 wt% MEA, kJ/kmol, ASSUMED
T_DCC = 313.15  # D-004: DCC gas outlet, ASSUMED
P_DCC, P_ABS_IN, P_STACK = 101.0, 108.3, 101.3  # kPa(a), D-004, ASSUMED
T_WASH = 313.15  # D-005: depleted gas after the water wash, ASSUMED
T_LEAN = 310.15  # SRC-2 Table 12: lean amine to the absorber, 37.0 degC
T_RICH = 321.15  # D-005: rich solvent at the absorber bottom, ASSUMED
APPROACH = 10.0  # D-005: lean/rich exchanger hot-end approach, K, ASSUMED
T_BOT = 394.15  # SRC-2 Table 7: stripper bottom 121.0 degC
T_TOP = 373.15  # D-005: stripper overhead vapour, ASSUMED
P_DRUM = 192.3  # SRC-2 Table 12: stripper overhead 0.91 barg
P_PRODUCT, T_PRODUCT = 15300.0, 303.15  # registry grade carbon-dioxide/dense-153bara-99.95 (NETL)
STAGES = 6  # D-007: six-stage compressor, as NETL Rev 2a Case 14 (SRC-6)
T_IC = 313.15  # D-007: intercooler outlet, ASSUMED
ETA_K, ETA_BLOWER, ETA_PUMP = 0.80, 0.85, 0.75  # D-007, ASSUMED
H2O_PRODUCT_PPM = 400.0  # D-007: dryer outlet, ASSUMED below the grade's 500 ppm(mol)
RHO_SOLVENT = 1010.0  # kg/m3, D-007, ASSUMED for the pump powers
DP_LEAN, DP_RICH, DP_CIRC = 400.0, 400.0, 300.0  # kPa, D-007, ASSUMED
DT_CIRC = 10.0  # K, rise of the DCC and wash circulation water, ASSUMED


def psat(t: float) -> float:
    from chemicals.iapws import iapws95_Psat

    return iapws95_Psat(t) / 1000.0


def load():
    fs = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))
    mat = yaml.safe_load((ROOT / "process/materials.yaml").read_text(encoding="utf-8"))
    return fs, {c["id"]: c for c in mat["components"]}


def kmol(stream: dict) -> dict[str, float]:
    st = stream["state"]["design"]
    comp, flow = st["composition"], st["flow"]["value"]
    x = {c: v for c, v in comp["values"].items() if v > 0}
    if comp["basis"] == "mole_fraction":
        total = flow / sum(v * MW[c] for c, v in x.items())
        return {c: total * v for c, v in x.items()}
    return {c: flow * v / MW[c] for c, v in x.items()}


# ------------------------------------------------------------------------------- design point
def design(flue: dict[str, float]) -> dict:
    """The flowsheet's split fractions and conversion from the sourced design point (D-003 to D-006)."""
    co2_fg = flue["CO2"]
    # direct-contact cooler: the gas leaves saturated at T_DCC, P_DCC
    y = psat(T_DCC) / P_DCC
    dry = sum(v for c, v in flue.items() if c != "H2O")
    w_dcc = dry * y / (1 - y)
    f_dcc = 1 - w_dcc / flue["H2O"]
    captured = CAPTURE * co2_fg
    rich_co2 = captured * RICH / (RICH - LEAN)
    lean_co2 = rich_co2 - captured
    x_co2 = (co2_fg - captured) / (co2_fg + lean_co2)
    t_cap = captured * MW["CO2"] / 1000.0  # t/h
    loss = MEA_LOSS * t_cap / MW["MEA"]  # kmol/h of MEA lost
    deg = NH3_SHARE * loss
    dry_out = dry - captured - 1.5 * deg + deg * NH3_GAS_G_H / (NH3_GAS_G_H + NH3_PROD_G_H)
    emis = MEA_EMIS * 1e-6 * dry_out * V_SM3 / MW["MEA"]  # kmol/h
    waste_mea = loss - deg - emis
    mea_rich = rich_co2 / RICH
    mea_lean = mea_rich + deg + emis
    lean_mass = (mea_lean * MW["MEA"]) / W_MEA
    lean_w = (lean_mass - mea_lean * MW["MEA"] - lean_co2 * MW["CO2"]) / MW["H2O"]
    y_w = psat(T_WASH) / P_STACK
    w_gas = dry_out * y_w / (1 - y_w)
    y_h2o = w_gas / (w_dcc + lean_w)
    rich_w = w_dcc + lean_w - w_gas
    nh3_gas = NH3_GAS_G_H / (NH3_GAS_G_H + NH3_PROD_G_H)
    # stripper: overhead water from the reboiler duty less the desorption heat and the rich
    # solvent's heating from the exchanger outlet to the bottom (D-005)
    cp = {c: comps_cp[c] for c in comps_cp}
    rich_cp = mea_rich * cp["MEA"] + rich_w * cp["H2O"] + rich_co2 * cp["CO2"] + 2 * deg * cp["HCOOH"]
    q_reb = SRD * t_cap * 1000.0  # MJ/h -> kJ/h below
    q_reb_kj = q_reb * 1000.0
    q_sens = rich_cp * APPROACH
    from thermo import Chemical

    dhv = Chemical(CAS["H2O"]).EnthalpyVaporization(T_TOP)
    w_top = (q_reb_kj - captured * -H_ABS - q_sens) / dhv
    y_d = psat(T_IC) / P_DRUM
    nh3_prod = deg * (1 - nh3_gas)
    w_prod_gas = (captured + nh3_prod) * y_d / (1 - y_d)
    cond = w_top - w_prod_gas
    # reclaimer: formic acid and the NaOH to the waste, MEA as above, water by WASTE_WATER_RATIO
    naoh = NAOH_MOL / 1000.0 * MW["NAOH"] / CAMPAIGN_T  # kg NaOH per t CO2
    naoh_kmol = naoh * t_cap / MW["NAOH"]
    solids = (2 * deg * MW["HCOOH"] + waste_mea * MW["MEA"] + naoh_kmol * MW["NAOH"])
    waste_w = WASTE_WATER_RATIO * solids / MW["H2O"]
    r_w = waste_w / (lean_w + waste_w)
    # water bleed: the loop's surplus
    naoh_w = naoh_kmol * MW["NAOH"] / MW["H2O"]  # 50 wt% solution
    surplus = (w_dcc - w_gas) - w_prod_gas - waste_w + naoh_w
    # compressor knock-out at stage 4 and dryer
    ratio = (P_PRODUCT / P_DRUM) ** (1.0 / STAGES)
    p4 = P_DRUM * ratio ** 4
    y4 = psat(T_IC) / p4
    w4 = (captured + nh3_prod) * y4 / (1 - y4)
    w_dry = (captured + nh3_prod) * H2O_PRODUCT_PPM * 1e-6 / (1 - H2O_PRODUCT_PPM * 1e-6)
    return {
        "C101 condensate H2O": f_dcc,
        "S201 gas CO2": x_co2, "S201 gas H2O": y_h2o, "S201 gas NH3": nh3_gas,
        "S201 gas MEA": emis / (mea_lean - deg),
        "R201 conversion MEA": deg / mea_lean,
        "C301 gas CO2": captured / rich_co2, "C301 gas H2O": w_prod_gas / rich_w,
        "C301 cond H2O": cond / rich_w,
        "X301 bleed (expected)": surplus / cond,
        "S302 waste MEA": waste_mea / mea_rich, "S302 waste H2O": r_w,
        "V401 liq H2O": 1 - w4 / w_prod_gas, "D401 water H2O": 1 - w_dry / w4,
        "NaOH kg per t CO2": naoh, "stage pressure ratio": ratio, "stage-4 pressure kPa": p4,
        "captured t/h": t_cap, "MEA lean kmol/h": mea_lean, "lean kg/h": lean_mass,
        "overhead H2O/CO2 mol": w_top / captured, "MEA make-up kg/t (expected)": MEA_LOSS,
        "reclaimer waste kg/t (expected)": 2 * solids / t_cap,
    }


comps_cp: dict[str, float] = {}


# ---------------------------------------------------------------------------- enthalpy model
_GAS: dict = {}


def cpg_int(c: str, t: float) -> float:
    if c not in _GAS:
        from thermo import HeatCapacityGas

        _GAS[c] = HeatCapacityGas(CASRN=CAS[c])
    return _GAS[c].T_dependent_property_integral(T0, t)


def h_gas(n: dict[str, float], t: float) -> float:
    """kW: an ideal-gas stream; water as vapour from the liquid at 298.15 K."""
    from thermo import Chemical

    dhv0 = Chemical(CAS["H2O"]).EnthalpyVaporization(T0)
    h = 0.0
    for c, v in n.items():
        h += v * cpg_int(c, t)
        if c == "H2O":
            h += v * dhv0
    return h / 3600.0


def h_liq(n: dict[str, float], t: float, dissolved: bool = True) -> float:
    """kW: a liquid at the materials' heat capacities; dissolved CO2 carries H_ABS."""
    h = sum(v * comps_cp[c] * (t - T0) for c, v in n.items())
    if dissolved:
        h += n.get("CO2", 0.0) * H_ABS
    return h / 3600.0


def co2_h(t: float, p: float) -> float:
    """kJ/kmol of CO2 at (t, p) above the ideal gas at 298.15 K (CoolProp, Span-Wagner)."""
    from CoolProp.CoolProp import PropsSI

    return (PropsSI("H", "T", t, "P", p * 1000.0, "CO2") - PropsSI("H", "T", T0, "P", 1000.0, "CO2")) * MW["CO2"] / 1000.0


def h_co2_stream(n: dict[str, float], t: float, p: float) -> float:
    rest = {c: v for c, v in n.items() if c != "CO2"}
    return (n.get("CO2", 0.0) * co2_h(t, p)) / 3600.0 + h_gas(rest, t)


def stage(n: dict[str, float], t1: float, p1: float, p2: float) -> tuple[float, float]:
    """One adiabatic stage: (discharge K, power kW); CO2 on CoolProp, the rest ideal gas."""
    from CoolProp.CoolProp import PropsSI
    from scipy.optimize import brentq

    s1 = PropsSI("S", "T", t1, "P", p1 * 1000.0, "CO2")
    h1 = PropsSI("H", "T", t1, "P", p1 * 1000.0, "CO2")
    h2s = PropsSI("H", "S", s1, "P", p2 * 1000.0, "CO2")
    h2 = h1 + (h2s - h1) / ETA_K
    t2 = PropsSI("T", "H", h2, "P", p2 * 1000.0, "CO2")
    w = n["CO2"] * (h2 - h1) * MW["CO2"] / 1000.0
    rest = {c: v for c, v in n.items() if c != "CO2"}
    w += (h_gas(rest, t2) - h_gas(rest, t1)) * 3600.0
    del brentq
    return t2, w / 3600.0


def blower(n: dict[str, float], t1: float, p1: float, p2: float) -> tuple[float, float]:
    from scipy.optimize import brentq

    total = sum(n.values())
    def s_change(t):
        import math
        return sum(v * (cpg_int(c, t) - cpg_int(c, t1)) for c, v in n.items()) / total  # placeholder
    # ideal gas, cp at the mean of inlet and a first guess
    cp = sum(v * (cpg_int(c, t1 + 10.0) - cpg_int(c, t1)) / 10.0 for c, v in n.items()) / total
    k = cp / (cp - 8.314462618)
    t2s = t1 * (p2 / p1) ** ((k - 1) / k)
    t2 = t1 + (t2s - t1) / ETA_BLOWER
    del brentq, s_change
    return t2, h_gas(n, t2) - h_gas(n, t1)


def mix_t(h_target: float, n: dict[str, float]) -> float:
    from scipy.optimize import brentq

    return brentq(lambda t: h_liq(n, t) - h_target, 270.0, 420.0)


def main() -> None:
    fs, comps = load()
    comps_cp.update({c: v["liquid_heat_capacity"] for c, v in comps.items()})
    streams = {s["id"]: s for s in fs["streams"] if s.get("kind") != "energy"}
    if "--design" in sys.argv:
        for key, value in design(kmol(streams["S1"])).items():
            print(f"{key:32s} {value:.10g}")
        return
    n = {sid: kmol(s) for sid, s in streams.items()}
    duty = {s["id"]: s["state"]["design"]["duty"]["value"] for s in fs["streams"] if s.get("kind") == "energy"}
    out: dict[str, dict] = {}
    co2_prod_t = n["S30"]["CO2"] * MW["CO2"] / 1000.0

    # DCC and blower
    q1 = h_gas(n["S1"], 356.15) - h_gas(n["S2"], T_DCC) - h_liq(n["S3"], T_DCC)
    t4, p1 = blower(n["S2"], T_DCC, P_DCC, P_ABS_IN)
    out["S4"] = {"temperature": round(t4, 2)}
    # absorber and water wash (R201's heat is core's Q2)
    q3 = h_gas(n["S4"], t4) + h_liq(n["S22"], T_LEAN) - h_gas(n["S7"], T_WASH) - h_liq(n["S8"], T_RICH)
    # lean/rich exchanger, stripper, condenser
    t9 = T_BOT - APPROACH
    q4 = h_liq(n["S9"], t9) - h_liq(n["S8"], T_RICH)
    t13 = mix_t(h_liq(n["S12"], T_BOT) - q4 * 1.0, n["S13"])
    out["S13"] = {"temperature": round(t13, 2)}
    q5 = SRD * co2_prod_t * 1e6 / 3600.0  # kW
    q6 = (q5 + h_liq(n["S9"], t9) - h_gas(n["S10"], T_IC) - h_liq(n["S11"], T_IC) - h_liq(n["S12"], T_BOT))
    t16 = mix_t(h_liq(n["S13"], t13) + h_liq(n["S14"], T_IC), n["S16"])
    out["S16"] = {"temperature": round(t16, 2)}
    out["S18"] = {"temperature": round(t16, 2)}
    out["S19"] = {"temperature": round(t16, 2)}
    t21 = mix_t(h_liq(n["S19"], t16) + h_liq(n["S20"], T0), n["S21"])
    out["S21"] = {"temperature": round(t21, 2)}
    q7 = h_liq(n["S21"], t21) - h_liq(n["S22"], T_LEAN)
    # CO2 compression: stages 1-4 (K401, intercoolers after 1-3 in its CW port), E401 after
    # stage 4 with the knock-out, dryer, stages 5-6 (K402, intercooler after 5), E402
    ratio = (P_PRODUCT / P_DRUM) ** (1.0 / STAGES)
    p, t, p2 = P_DRUM, T_IC, 0.0
    q8 = 0.0
    gas = dict(n["S10"])
    for i in range(4):
        p_next = p * ratio
        t, w = stage(gas, T_IC if i else T_IC, p, p_next)
        p2 += w
        if i < 3:
            q8 += h_co2_stream(gas, t, p_next) - h_co2_stream(gas, T_IC, p_next)
        p = p_next
    t23, p_k4 = t, p
    out["S23"] = {"temperature": round(t23, 2), "pressure": round(p_k4, 1)}
    q9 = (h_co2_stream(n["S23"], t23, p_k4) - h_co2_stream(n["S26"], T_IC, p_k4) - h_liq(n["S25"], T_IC))
    gas = dict(n["S28"])
    p3, q10 = 0.0, 0.0
    for i in range(2):
        p_next = p * ratio
        t, w = stage(gas, T_IC, p, p_next)
        p3 += w
        if i == 0:
            q10 += h_co2_stream(gas, t, p_next) - h_co2_stream(gas, T_IC, p_next)
        p = p_next
    t29 = t
    out["S29"] = {"temperature": round(t29, 2)}
    q11 = h_co2_stream(n["S29"], t29, P_PRODUCT) - h_co2_stream(n["S30"], T_PRODUCT, P_PRODUCT)
    for sid, pr in (("S24", p_k4), ("S25", p_k4), ("S26", p_k4), ("S27", p_k4), ("S28", p_k4)):
        out[sid] = {"pressure": round(pr, 1)}
    # pumps: lean and rich solvent, DCC and wash circulation water
    lean_m3 = streams["S22"]["state"]["design"]["flow"]["value"] / RHO_SOLVENT
    rich_m3 = streams["S8"]["state"]["design"]["flow"]["value"] / RHO_SOLVENT
    circ_m3 = (q1 + q3) / (4.18 * DT_CIRC) * 3600.0 / 1000.0
    p4 = (lean_m3 * DP_LEAN + rich_m3 * DP_RICH + circ_m3 * DP_CIRC) / 3600.0 / ETA_PUMP
    t31 = mix_t(h_liq(n["S15"], T_IC) + h_liq(n["S25"], T_IC) + h_liq(n["S27"], T_IC), n["S31"])
    out["S31"] = {"temperature": round(t31, 2)}
    for key, value in (("Q1", q1), ("P1", p1), ("Q3", q3), ("Q4", q4), ("Q5", q5), ("Q6", q6),
                       ("Q7", q7), ("P2", p2), ("Q8", q8), ("Q9", q9), ("P3", p3), ("Q10", q10),
                       ("Q11", q11), ("P4", p4)):
        out[key] = {"duty": round(float(value), 1)}
    for key, value in out.items():
        print(key, value)

    q2 = duty.get("Q2", 0.0)
    power = p1 + p2 + p3 + p4
    cw = q1 + q2 + q3 + q6 + q7 + q8 + q9 + q10 + q11
    print(f"CO2 product {co2_prod_t:.3f} t/h; per t: reboiler {q5 / co2_prod_t:.1f} kWh "
          f"({q5 * 3.6 / co2_prod_t / 1000:.3f} GJ), power {power / co2_prod_t:.2f} kWh (blower {p1 / co2_prod_t:.2f}, "
          f"compressor {(p2 + p3) / co2_prod_t:.2f}, pumps {p4 / co2_prod_t:.2f}), cooling water {cw / co2_prod_t:.1f} kWh")
    # cross-check: the energy closure (feeds and products on the same basis; R201's heat of
    # reaction released and core's Q2 removed)
    rx = yaml.safe_load((ROOT / "process/reactions.yaml").read_text(encoding="utf-8"))["reactions"][0]
    released = n["S6"].get("NH3", 0.0) * -rx["heat_of_reaction"]["value"] / 3600.0
    h_in = (h_gas(n["S1"], 356.15) + h_liq(n["S17"], T0) + h_liq(n["S20"], T0))
    h_out = (h_liq(n["S3"], T_DCC) + h_gas(n["S7"], T_WASH) + h_liq(n["S18"], t16)
             + h_co2_stream(n["S30"], T_PRODUCT, P_PRODUCT) + h_liq(n["S31"], t31))
    e_in = h_in + q5 + released + power
    e_out = h_out + cw
    print(f"energy closure: in {e_in:.1f} kW, out {e_out:.1f} kW, difference {(e_in - e_out) / e_in * 100:.2f} % "
          f"(pump work {p4:.0f} kW not followed into the liquids)")

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": {"design": out}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
