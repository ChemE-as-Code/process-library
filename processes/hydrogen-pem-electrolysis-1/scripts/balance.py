"""What core cannot calculate in the PEM water electrolysis plant (DESIGN.md D-002 to D-010).

The plant is a differential-pressure PEM electrolyser of 100 stacks (112 MW DC) with the system
configuration of Wang, Star and Ahluwalia (2023, Energies 16, 4964, CC BY 4.0; SRC-1): cathode
at about 3 MPa so the hydrogen leaves at 30 bar without a compressor, anode near ambient
pressure, 80 C, 2 A/cm2, a transformer-rectifier, an anode water loop with an air-cooled
radiator, a high-pressure water separator, a chiller, a low-pressure hydrogen separator for the
recovered water and a two-bed TSA dryer with a closed regeneration loop; a catalytic deoxo bed
ahead of the dryer (D-006). The cell voltage is the lifetime average of the US DOE's 2022 status
stack (DOE Hydrogen Program Record 24005, 2024, public domain; SRC-2): 1.9 V at the beginning of
life plus 4.8 mV per 1000 h over half of a 40 000 h stack life (D-004).

`cheme process cell` gives the Faraday balance of the stacks (process/cells.yaml, the DC power
on W0); `cheme process propagate` computes the mixers, the separators with this script's
recoveries and the deoxo bed (conversion reactor). This script gives what core has no model for:

- the stacks' outlets: hydrogen and oxygen by Faraday's law, the hydrogen that crosses the
  membrane (1.3 % of the hydrogen the current makes at 2 A/cm2 and 3.10 MPa, SRC-1 section 4.6),
  of which an ASSUMED quarter reaches the anode gas and the rest is oxidised back to water by the
  membrane's recombination layer (SRC-1 section 4.1; the share from SRC-1's 2 % H2 in O2 at
  350 mA/cm2, section 4.6, D-004), an ASSUMED oxygen crossover to the cathode (0.1 % of the
  oxygen formed) that the deoxo bed removes, the water
  vapour that saturates both gases (IAPWS-95 vapour pressure, Raoult/Dalton), and the liquid
  water dragged to the cathode, sized so that the hydrogen dissolved in it at the cathode's
  pressure is SRC-1's 0.3 % (Henry's law with SRC-1's constant, 1.56 mg H2 per kg water and bar);
- the separators' splits: the high-pressure water separator at the stack temperature, the chiller
  and knock-out at 30 C (SRC-1 section 4.3), the oxygen cooler and knock-out at 40 C (ASSUMED),
  the low-pressure hydrogen separator, an adiabatic flash at 120 kPa(a) that vents the dissolved
  hydrogen (SRC-1 section 4.3), and the make-up of demineralised water that closes the tank;
- the stack's heat to the anode water loop from its energy balance (the DC power less the
  enthalpy the streams carry away, liquid water at a constant heat capacity), the coolers' and
  the chiller's duties (ideal gas, process/materials.yaml, with the condensing water);
- the electricity, part by part: the transformer-rectifier at 95 % (SRC-1 Eq. 15 at rated
  power), the anode loop's pump (water stoichiometry 183, SRC-1 Table 1), the fans of the air
  coolers, the chiller and the TSA's heater, blower and regeneration chiller (SRC-1 section 4.3:
  20 % of the dry hydrogen heated to 200 C, a 6 psi blower), with ASSUMED efficiencies;
- cross-checks against the sources: stack and system kWh per kg against SRC-1 Table 1 and SRC-2
  (beginning of life and lifetime average), the loop's temperature rise against SRC-1's 5-10 C.

Run: `cheme run scripts/balance.py`. With BALANCE_OUTPUT set it writes the values the flowsheet
cites (library ADR 0027). Every parameter below is ASSUMED unless its comment names a source.
"""

from __future__ import annotations

import json
import os
from pathlib import Path

import yaml
from chemicals.iapws import iapws95_Psat, iapws95_rhol_sat

ROOT = Path(__file__).resolve().parent.parent
R = 8.314462618        # J/(mol K)
F = 96485.33212        # C/mol, CODATA 2018
T0 = 298.15

# --- stacks (D-003, D-004) --------------------------------------------------------------------
N_STACKS = 100         # D-003: 100 stacks of about 1 MW, SRC-1 section 4.1's stack size
CELLS_PER_STACK = 280  # D-003: 280 x 1.996 V = 559 V, in SRC-1's 500-600 V (section 4.1)
CURRENT = 2000.0       # A per cell: 2 A/cm2 (SRC-1 Table 1, SRC-2) on 1000 cm2 (SRC-1 section 4.1)
V_BOL = 1.9            # V per cell at 2 A/cm2, beginning of life (SRC-1 Table 1, SRC-2)
DEGRADATION = 4.8e-3   # V per 1000 h (SRC-2: 4.8 mV/kh, the DOE 2022 status)
LIFE_H = 40000.0       # h of stack operation (SRC-2: the replacement interval)
V_CELL = V_BOL + DEGRADATION * LIFE_H / 2 / 1000   # 1.996 V: the lifetime average (D-004)
T_STACK = 353.15       # K, 80 C (SRC-1 Table 1)
P_CATH = 3100.0        # kPa(a): SRC-1 section 4.6's 3.10 MPa cathode; 30 bar outlet (Table 1)
P_AN = 110.0           # kPa(a): SRC-1 section 4.2, the anode near ambient pressure
X_H2 = 0.013           # SRC-1 section 4.6: H2 lost by crossover at 2 A/cm2, N117, 3.10 MPa
# ASSUMED share of the crossover H2 that reaches the anode gas; the rest is oxidised with oxygen
# in the membrane's recombination layer (SRC-1 sections 4.1, 4.6). From SRC-1 section 4.6: 2 %
# H2 in O2 (dry) at 350 mA/cm2, where the crossover loss is about 4.0 % (between its 4.8 % at
# 250 and 2.9 % at 500 mA/cm2): 0.25 of it; taken as constant with current density (D-004)
ANODE_SHARE = 0.25
X_O2 = 0.001           # ASSUMED: share of the O2 formed that reaches the cathode gas (D-006)
DISSOLVED = 0.003      # SRC-1 section 4.6: H2 lost dissolved in the recovered water
HENRY_MG = 1.56        # mg H2 per kg water and bar (SRC-1 section 4.6)

# --- balance of plant (D-005 to D-008) --------------------------------------------------------
ETA_RECT = 0.95        # SRC-1 Eq. 15: transformer-rectifier at rated power
WATER_STOICH = 183.0   # SRC-1 Table 1: anode water circulated per water consumed (status)
PUMP_HEAD = 300.0      # kPa across the stacks, radiator and piping (ASSUMED)
ETA_PUMP = 0.75        # ASSUMED
FAN = 0.01             # kW of fan power per kW rejected to air (ASSUMED)
COP = 4.0              # chillers at 30 C (ASSUMED)
P_HPWS = 3080.0        # kPa(a) (ASSUMED pressure drops)
T_KO = 303.15          # K: the chiller cools below 30 C (SRC-1 section 4.3)
P_KO = 3050.0
T_O2KO = 313.15        # K: oxygen cooler (air) and knock-out (ASSUMED)
P_O2KO = 105.0
P_LPHS = 120.0         # kPa(a): low-pressure hydrogen separator (ASSUMED)
DEOXO_CONV = 0.99      # ASSUMED share of the O2 the deoxo bed converts
P_DEOXO = 3030.0
P_PRODUCT = 3000.0     # kPa(a): 30 bar (SRC-1 Table 1; SRC-2 footnote f)
TSA_REGEN = 0.20       # SRC-1 section 4.3: 20 % of the dry hydrogen regenerates the beds
T_REGEN = 473.15       # K: heated to 200 C (SRC-1 section 4.3)
TSA_HEAT_SHARE = 0.5   # ASSUMED: the regeneration gas is heated half of the time (heating, then cooling)
BLOWER_DP = 41.4       # kPa: about 6 psi (SRC-1 section 4.3)
ETA_BLOWER = 0.6       # ASSUMED
T_MAKEUP = 298.15      # K: demineralised water from demineralised-water-1 (D-009)
P_MAKEUP = 500.0       # kPa(a): demineralised-water-1 delivers at 5 bar(a)
CP_LIQ = 75.3          # J/(mol K), liquid water, constant (ASSUMED; 75.3 at 25 C, CRC in `chemicals`)
DHF_LIQ = -285830.0    # J/mol, H2O(l) (CODATA Key Values 1989)

MAT = {c["id"]: c for c in yaml.safe_load((ROOT / "process" / "materials.yaml").read_text())["components"]}
MW = {c: MAT[c]["molar_mass"] for c in ("H2", "O2", "H2O")}


def h_gas(c: str, t: float) -> float:
    """Ideal-gas molar enthalpy, J/mol, formation basis at 298.15 K (process/materials.yaml)."""
    ig = MAT[c]["ideal_gas"]
    a = ig["cp_R"]
    return ig["dHf_298"] + R * sum(ai / (i + 1) * (t ** (i + 1) - T0 ** (i + 1)) for i, ai in enumerate(a))


def h_liq(t: float) -> float:
    return DHF_LIQ + CP_LIQ * (t - T0)


def enthalpy(gas: dict, liq: float, t: float) -> float:
    """kW of a stream: gas species (kmol/h, ideal gas) and liquid water (kmol/h) at T."""
    return (sum(n * h_gas(c, t) for c, n in gas.items()) + liq * h_liq(t)) / 3600.0


def saturated(noncond: float, t: float, p: float) -> float:
    """kmol/h of water vapour saturating `noncond` kmol/h of gas at T, P (Raoult/Dalton)."""
    y = iapws95_Psat(t) / 1000.0 / p
    return noncond * y / (1 - y)


def mass(gas: dict, liq: float = 0.0) -> float:
    return sum(n * MW[c] for c, n in gas.items()) + liq * MW["H2O"]


def fractions(gas: dict, liq: float = 0.0) -> dict:
    total = {c: gas.get(c, 0.0) for c in ("H2", "O2", "H2O")}
    total["H2O"] += liq
    s = sum(total.values())
    return {c: v / s for c, v in total.items()}


def lphs(liquids: list[tuple[dict, float, float]]) -> tuple[float, dict, float]:
    """Adiabatic flash at P_LPHS of liquid streams (dissolved gas, water kmol/h, T): T, vent, water."""
    h_in = sum(enthalpy(g, w, t) for g, w, t in liquids)
    gas = {"H2": sum(g.get("H2", 0.0) for g, _, _ in liquids), "O2": sum(g.get("O2", 0.0) for g, _, _ in liquids)}
    water = sum(w for _, w, _ in liquids)
    lo, hi = 300.0, 380.0
    for _ in range(100):
        t = 0.5 * (lo + hi)
        v = saturated(gas["H2"] + gas["O2"], t, P_LPHS)
        h_out = enthalpy({**gas, "H2O": v}, water - v, t)
        lo, hi = (t, hi) if h_out < h_in else (lo, t)
    return t, {**gas, "H2O": v}, water - v


def main() -> None:
    n_cells = N_STACKS * CELLS_PER_STACK
    n_th = n_cells * CURRENT / (2 * F) * 3.6          # kmol/h the current makes
    # the recombined hydrogen and its oxygen return to water inside the cell: to the cell model
    # (process/cells.yaml) a Faradaic loss; the hydrogen reaching the anode gas is its crossover
    fe = 1 - X_H2 * (1 - ANODE_SHARE)
    n_h2 = n_th * fe                                  # kmol/h formed (net)
    n_o2 = n_h2 / 2
    x_an = X_H2 * ANODE_SHARE * n_th / n_h2           # share of the formed H2 to the anode gas
    w_dc = n_cells * CURRENT * V_CELL / 1000.0        # kW

    # stack outlets (D-004, D-006)
    cath_gas = {"H2": n_th * (1 - X_H2), "O2": n_o2 * X_O2}
    cath_gas["H2O"] = saturated(cath_gas["H2"] + cath_gas["O2"], T_STACK, P_CATH)
    p_h2_bar = (P_CATH - iapws95_Psat(T_STACK) / 1000.0) / 100.0
    drag_kg = DISSOLVED * cath_gas["H2"] * MW["H2"] / (HENRY_MG * 1e-6 * p_h2_bar)  # kg/h liquid
    drag = drag_kg / MW["H2O"]
    an_gas = {"O2": n_o2 * (1 - X_O2), "H2": n_h2 * x_an}
    an_gas["H2O"] = saturated(an_gas["O2"] + an_gas["H2"], T_STACK, P_AN)
    stack_water = n_h2 + cath_gas["H2O"] + an_gas["H2O"] + drag   # consumed + vapour + drag

    # high-pressure water separator (D-007): liquid with the dissolved H2
    dis = {"H2": DISSOLVED * cath_gas["H2"]}
    s9_gas = {"H2": cath_gas["H2"] - dis["H2"], "O2": cath_gas["O2"]}
    s9_gas["H2O"] = saturated(s9_gas["H2"] + s9_gas["O2"], T_STACK, P_HPWS)
    s10_liq = drag + cath_gas["H2O"] - s9_gas["H2O"]
    # chiller and knock-out at 30 C
    s12 = {"H2": s9_gas["H2"], "O2": s9_gas["O2"]}
    s12["H2O"] = saturated(s12["H2"] + s12["O2"], T_KO, P_KO)
    s13_liq = s9_gas["H2O"] - s12["H2O"]
    q_chill = enthalpy(s9_gas, 0, T_STACK) - enthalpy(s12, s13_liq, T_KO)
    w_chill = q_chill / COP
    # low-pressure hydrogen separator: dissolved H2 vented (D-007)
    t_lphs, vent_h2, s16_liq = lphs([(dis, s10_liq, T_STACK), ({}, s13_liq, T_KO)])
    # deoxo bed (adiabatic) and TSA dryer (D-006, D-008)
    xi = DEOXO_CONV * s12["O2"]
    s17 = {"H2": s12["H2"] - 2 * xi, "O2": s12["O2"] - xi, "H2O": s12["H2O"] + 2 * xi}
    h12 = enthalpy(s12, 0, T_KO)
    lo, hi = T_KO, T_KO + 50
    for _ in range(100):
        t = 0.5 * (lo + hi)
        lo, hi = (t, hi) if enthalpy(s17, 0, t) < h12 else (lo, t)
    t_deoxo = t
    product = {"H2": s17["H2"], "O2": s17["O2"]}
    s19_liq = s17["H2O"]                                   # to the tank as condensate (closed loop)
    # TSA regeneration loop: heater, blower, regeneration chiller (SRC-1 section 4.3)
    regen = TSA_REGEN * product["H2"]
    q_heat = regen * (h_gas("H2", T_REGEN) - h_gas("H2", T_KO)) / 3600.0 * TSA_HEAT_SHARE
    # isothermal compression work at the hot end, small pressure ratio: n R T ln(p2/p1) ~ n R T dp/p
    w_blow = regen / 3.6 * R * T_REGEN * ((P_PRODUCT + BLOWER_DP) / P_PRODUCT - 1) / ETA_BLOWER / 1000.0
    w_tsa = q_heat + w_blow + (q_heat + w_blow) / COP

    # oxygen cooler and knock-out (D-005)
    s7 = {"O2": an_gas["O2"], "H2": an_gas["H2"]}
    s7["H2O"] = saturated(s7["O2"] + s7["H2"], T_O2KO, P_O2KO)
    s8_liq = an_gas["H2O"] - s7["H2O"]
    q_o2 = enthalpy(an_gas, 0, T_STACK) - enthalpy(s7, s8_liq, T_O2KO)
    w_o2fan = FAN * q_o2

    # water tank: make-up closes the stacks' water (D-009)
    makeup = stack_water - s8_liq - s16_liq - s19_liq
    h_tank = (enthalpy({}, makeup, T_MAKEUP) + enthalpy({}, s8_liq, T_O2KO) + enthalpy({}, s16_liq, t_lphs)
              + enthalpy({}, s19_liq, T_KO))
    lo, hi = 290.0, 360.0
    for _ in range(100):
        t = 0.5 * (lo + hi)
        lo, hi = (t, hi) if enthalpy({}, stack_water, t) < h_tank else (lo, t)
    t_tank = t

    # stack heat to the anode loop (energy balance of X101), loop pump and radiator (D-005)
    q_stack = w_dc - (enthalpy(cath_gas, drag, T_STACK) + enthalpy(an_gas, 0, T_STACK) - h_tank)
    circ_kg = WATER_STOICH * n_h2 * MW["H2O"]                       # kg/h circulated
    rho = iapws95_rhol_sat(T_STACK)
    w_pump = circ_kg / 3600 / rho * PUMP_HEAD / ETA_PUMP           # kW
    w_rad = FAN * (q_stack + w_pump)
    q_rad = q_stack + w_pump + w_rad
    dt_loop = (q_stack + w_pump) / (circ_kg / 3600 * CP_LIQ / MW["H2O"])

    w_ac = w_dc / ETA_RECT
    q_rect = w_ac - w_dc
    w_bop = w_pump + w_rad + w_o2fan + w_chill + w_tsa
    w_total = w_ac + w_bop
    m_prod = mass(product)
    sec_stack = w_dc / (cath_gas["H2"] * MW["H2"])
    sec_system = w_total / m_prod
    # the same plant at the beginning-of-life voltage, for the comparison with SRC-1 and SRC-2
    ratio = V_BOL / V_CELL
    sec_bol = (w_ac * ratio + w_bop) / m_prod

    checks = {
        "cells": n_cells, "V_cell": round(V_CELL, 4), "DC_MW": round(w_dc / 1000, 3),
        "H2_formed_kmol_h": round(n_h2, 4), "H2_product_kg_h": round(m_prod, 2),
        "cell faradaic_efficiency, crossover H2 (process/cells.yaml)": [round(fe, 6), round(x_an, 6)],
        "H2_product_t_d": round(m_prod * 24 / 1000, 2),
        "stack_kWh_per_kg (cathode H2)": round(sec_stack, 2),
        "stack_kWh_per_kg_BOL (SRC-1 51.1, SRC-2 51)": round(sec_stack * ratio, 2),
        "system_kWh_per_kg (SRC-2 lifetime average 57.5)": round(sec_system, 2),
        "system_kWh_per_kg_BOL (SRC-1 55.3, SRC-2 55.2)": round(sec_bol, 2),
        "BoP_kW": {"rectifier_loss": round(q_rect, 1), "pump": round(w_pump, 1), "radiator_fans": round(w_rad, 1),
                   "o2_cooler_fan": round(w_o2fan, 1), "chiller": round(w_chill, 1), "tsa": round(w_tsa, 1)},
        "loop_dT_K (SRC-1 5-10)": round(dt_loop, 2),
        "drag_kg_h": round(drag_kg, 1), "drag_H2O_per_H+": round(drag / (2 * n_th), 2),
        "makeup_kg_per_kg_H2": round(makeup * MW["H2O"] / m_prod, 4),
        "O2_vent_kg_per_kg_H2": round(s7["O2"] * MW["O2"] / m_prod, 4),
        "H2_vented_kg_per_kg_H2": round((s7["H2"] + vent_h2["H2"]) * MW["H2"] / m_prod, 5),
        "product_O2_ppm": round(product["O2"] / sum(product.values()) * 1e6, 2),
        "t_deoxo_K": round(t_deoxo, 2), "t_lphs_K": round(t_lphs, 2), "t_tank_K": round(t_tank, 2),
        "H2_in_O2_vol_pct_dry": round(100 * an_gas["H2"] / (an_gas["H2"] + an_gas["O2"]), 3),
    }
    # the separators' recoveries to their gas outlets, for process/flowsheet.yaml (core computes
    # the outlets from them with cheme process propagate)
    recoveries = {
        "V102 gas (H2, H2O)": [round(1 - DISSOLVED, 6), round(s9_gas["H2O"] / (cath_gas["H2O"] + drag), 9)],
        "V103 gas (H2O)": round(s12["H2O"] / s9_gas["H2O"], 6),
        "V104 vent (H2O)": round(vent_h2["H2O"] / (s10_liq + s13_liq), 8),
        "V105 gas (H2O)": round(s7["H2O"] / an_gas["H2O"], 6),
    }
    checks["recoveries"] = recoveries
    print(json.dumps(checks, indent=1))

    def st(gas, liq=0.0):
        return {"flow": round(mass(gas, liq), 4),
                "composition": {c: round(v, 9) for c, v in fractions(gas, liq).items()}}

    def vf(gas, liq):
        return round(sum(gas.values()) / (sum(gas.values()) + liq), 6)

    cases = {"design": {
        "S1": {**st({}, makeup), "temperature": T_MAKEUP},
        "S4": {"temperature": round(t_tank, 2)},
        "S5": {**st(cath_gas, drag), "phase": "two-phase"},
        "S6": st(an_gas),
        "S15": {"temperature": round(t_lphs, 2)},
        "S16": {"temperature": round(t_lphs, 2)},
        "S17": {"temperature": round(t_deoxo, 2)},
        "S18": {"temperature": round(t_deoxo, 2)},
        "W0": {"duty": round(w_dc, 2)},
        "W1": {"duty": round(w_ac, 2)},
        "Q1": {"duty": round(q_rect, 2)},
        "Q2": {"duty": round(q_stack, 2)},
        "W2": {"duty": round(w_pump + w_rad, 2)},
        "Q3": {"duty": round(q_rad, 2)},
        "W3": {"duty": round(w_o2fan, 2)},
        "Q4": {"duty": round(q_o2 + w_o2fan, 2)},
        "W4": {"duty": round(w_chill, 2)},
        "Q5": {"duty": round(q_chill + w_chill, 2)},
        "W5": {"duty": round(w_tsa, 2)},
        "Q7": {"duty": round(w_tsa, 2)},
    }}
    write_balance_output(cases)


def write_balance_output(cases):
    """With BALANCE_OUTPUT set, write the values the flowsheet cites from this script as JSON.

    The process library's balance-output contract (docs/adr/0027 of the library): case ->
    stream id -> quantity, in the flowsheet's units and basis. The library's
    scripts/check_balance_scripts.py re-runs this script and compares them with
    process/flowsheet.yaml.
    """
    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": cases}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
