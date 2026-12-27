"""Steady-state balance of the ammonia terminal's refrigeration loop (ammonia-terminal-1), concept.

Run with `cheme run scripts/ammonia_terminal_balance.py` from the process folder (needs the
CoolProp package in cheme's interpreter). It prints, and with BALANCE_OUTPUT set writes as JSON
(balance-output contract, library ADR 0027); the numbers of the flowsheet were produced with CoolProp 8.0.0, the stream values and duties that
process/flowsheet.yaml gives as `assumed` with the source "scripts/ammonia_terminal_balance.py"
(DESIGN.md D-006, D-009, D-011, D-012).

What it does (every input is a design-basis value, ASSUMED, DESIGN.md; the ammonia properties
are the CoolProp reference equation of state, Tillner-Roth and Baehr 1993, treated as pure
ammonia: the inerts are at ppm level and carry no enthalpy):
- tank at the saturation temperature of the tank pressure; the product keeps 50 mL inerts per kg
  (Ullmann's Encyclopedia of Industrial Chemistry, Ammonia, 1. Introduction, DOI 10.1002/14356007.a02_143.pub3, Sec. 5, p. 121), the loop liquid 200 mL/kg (ASSUMED), the boil-off is pure ammonia, so every
  other inert leaves with the flash vapour and the condenser vent;
- the condenser vent carries the saturation ammonia of the condensing gas (Psat of the outlet
  temperature over the condensing pressure, ideal-gas mixing);
- the feed rate is the product plus the vent (steady state, D-006); the adiabatic flash of the
  loop liquid and the recycle condensate to the tank pressure fixes the recycle (energy balance);
- compressor: two stages of equal pressure ratio, isentropic efficiency 0.75 each, gas cooled to
  313.15 K between the stages (intercooler); condenser to the liquid at its outlet temperature
  (the vent leaves as saturated vapour); vent let down at constant enthalpy; loading pump at
  isentropic efficiency 0.7; wash by rule (99.9 % absorbed to 25 wt%, 34 kJ/mol).
Accuracy: a concept estimate.
"""

import json
import os
from pathlib import Path

from CoolProp.CoolProp import PropsSI

FLUID = "Ammonia"
# design basis, ASSUMED unless noted (DESIGN.md)
CAPACITY_KG_H = 350e6 / 8000.0  # D-002: 350 kt/a at 8000 h/a
P_TANK = 110e3  # Pa, D-007 (Ullmann's Encyclopedia of Industrial Chemistry, Ammonia, 1. Introduction, DOI 10.1002/14356007.a02_143.pub3, Table 9, p. 117: 1.1-1.2 bar)
T_FEED, P_FEED = 303.15, 1800e3  # D-003
BOIL_OFF = 417.0  # kg/h, D-004: 0.05 % per day of 20 000 t (416.7), rounded
P_COND, T_COND = 1450e3, 308.15  # D-006
T_INTER = 313.15  # D-006
ETA_K, ETA_P = 0.75, 0.7  # D-006
P_SHIP, P_WASH = 500e3, 120e3  # D-006, D-007
ML_PRODUCT, ML_FEED = 50.0, 200.0  # inerts, mL per kg (gas at 0 C, 101.325 kPa): Ullmann's Encyclopedia of Industrial Chemistry, Ammonia, 1. Introduction, DOI 10.1002/14356007.a02_143.pub3, Sec. 5, p. 121; D-005
INERT_MOLE = {"H2": 0.30, "N2": 0.45, "CH4": 0.15, "AR": 0.10}  # D-005
MW = {"NH3": 17.031, "H2": 2.016, "N2": 28.013, "CH4": 16.043, "AR": 39.948}  # g/mol
ABSORBED, AQ_WT, DH_ABS = 0.999, 0.25, 34.0  # D-009 (kJ/mol)
T_WATER, T_WASH_OUT = 298.15, 313.15
MOL_VOLUME_L = 22.414


def h(**kw):
    """Enthalpy, J/kg, of pure ammonia; kw as in PropsSI('H', ...)."""
    keys = list(kw)
    return PropsSI("H", keys[0], kw[keys[0]], keys[1], kw[keys[1]], FLUID)


def inert_mass(ml_per_kg):
    """kg of each inert per kg of liquid at ml_per_kg of gas per kg."""
    mol = ml_per_kg / 1000.0 / MOL_VOLUME_L
    return {k: mol * x * MW[k] / 1000.0 for k, x in INERT_MOLE.items()}


def comp(mass):
    total = sum(mass.values())
    return {k: v / total for k, v in mass.items()}


def main():
    t_tank = PropsSI("T", "P", P_TANK, "Q", 0, FLUID)
    h_vap = h(P=P_TANK, Q=1)
    h_liq = h(P=P_TANK, Q=0)

    # --- inerts (kg/h)
    prod = CAPACITY_KG_H
    i_prod = {k: v * prod for k, v in inert_mass(ML_PRODUCT).items()}
    # the vent: inerts of the feed that are not in the product, plus the saturation ammonia
    y_nh3 = PropsSI("P", "T", T_COND, "Q", 1, FLUID) / P_COND
    # feed = product + vent (steady state); inerts: 200 mL/kg of the feed
    f_inert_per_kg = sum(inert_mass(ML_FEED).values())
    i_prod_tot = sum(i_prod.values())
    # F * f_inert_per_kg = product inerts + vent inerts; vent = vent inerts * (1 + NH3 per kg of inerts)
    mw_inert = sum(INERT_MOLE[k] * MW[k] for k in INERT_MOLE)
    nh3_per_inert = y_nh3 / (1 - y_nh3) * MW["NH3"] / mw_inert  # kg NH3 per kg vent inerts
    # F = prod + v_in * (1 + nh3_per_inert) and v_in = F*f_inert_per_kg - i_prod_tot
    f = (prod - i_prod_tot * (1 + nh3_per_inert)) / (1 - f_inert_per_kg * (1 + nh3_per_inert))
    v_in = f * f_inert_per_kg - i_prod_tot
    vent = v_in * (1 + nh3_per_inert)
    vent_nh3 = v_in * nh3_per_inert
    ratio = {k: inert_mass(ML_FEED)[k] / f_inert_per_kg for k in INERT_MOLE}  # split of the feed inerts
    i_vent = {k: v_in * ratio[k] for k in INERT_MOLE}  # the same split as the feed, by construction of D-005

    # --- flash, recycle (energy balance of the adiabatic flash at the tank pressure)
    tank_liquid = prod + BOIL_OFF  # S3 = product + boil-off (the tank is steady)
    hf = h(T=T_FEED, P=P_FEED)
    hr = h(T=T_COND, P=P_COND)
    r = (tank_liquid * (h_liq - h_vap) + f * (h_vap - hf)) / (hr - h_vap)
    v_flash = f + r - tank_liquid
    suction = v_flash + BOIL_OFF
    condensate = suction - vent
    # consistency: the condensate is the recycle
    assert abs(condensate - r) < 0.05 * max(1.0, r) * 1e-2 + 20, (condensate, r)

    # --- compressor, condenser, vent letdown, pump
    m = suction / 3600.0
    s1 = PropsSI("S", "P", P_TANK, "Q", 1, FLUID)
    p_mid = (P_TANK * P_COND) ** 0.5
    h2 = h_vap + (h(P=p_mid, S=s1) - h_vap) / ETA_K
    h2c = h(T=T_INTER, P=p_mid)
    s2 = PropsSI("S", "T", T_INTER, "P", p_mid, FLUID)
    h3 = h2c + (h(P=P_COND, S=s2) - h2c) / ETA_K
    shaft = m * ((h2 - h_vap) + (h3 - h2c)) / 1000.0
    q_inter = m * (h2 - h2c) / 1000.0
    t7 = PropsSI("T", "P", P_COND, "H", h3, FLUID)
    h_cond_liq = h(T=T_COND, P=P_COND)
    h_cond_vap = h(T=T_COND, Q=1)
    q_cond = (suction * h3 - condensate * h_cond_liq - vent * h_cond_vap) / 3600.0 / 1000.0
    t9 = PropsSI("T", "P", P_WASH, "H", h_cond_vap, FLUID)
    s_l = PropsSI("S", "P", P_TANK, "Q", 0, FLUID)
    pump = prod / 3600.0 * (h(P=P_SHIP, S=s_l) - h_liq) / ETA_P / 1000.0

    # --- wash
    absorbed = ABSORBED * vent_nh3
    aq = absorbed / AQ_WT
    water = aq - absorbed
    vent_washed = vent - absorbed
    q_wash = DH_ABS * absorbed / MW["NH3"] / 3.6  # kmol/h * kJ/mol -> kW

    # --- streams (flowsheet ids, kg/h, K, mass fractions)
    def mf(nh3, inerts):
        return comp({"NH3": nh3, **inerts})

    s = {}
    s["S1"] = {"flow": f, "composition": mf(f - sum(inert_mass(ML_FEED).values()) * f, {k: v * f for k, v in inert_mass(ML_FEED).items()})}
    s["S2"] = {"flow": v_flash, "temperature": t_tank, "composition": mf(v_flash - i_vent_sum(i_vent), i_vent)}
    s["S3"] = {"flow": tank_liquid, "temperature": t_tank, "composition": mf(tank_liquid - i_prod_tot, i_prod)}
    s["S4"] = {"flow": BOIL_OFF, "temperature": t_tank, "composition": {"NH3": 1.0}}
    s["S5"] = {"flow": prod, "temperature": t_tank, "composition": mf(prod - i_prod_tot, i_prod)}
    s["S6"] = {"flow": suction, "temperature": t_tank, "composition": mf(suction - i_vent_sum(i_vent), i_vent)}
    s["S7"] = {"flow": suction, "temperature": t7, "composition": s["S6"]["composition"]}
    s["S8"] = {"flow": condensate, "composition": {"NH3": 1.0}}
    s["S9"] = {"flow": vent, "temperature": t9, "composition": mf(vent_nh3, i_vent)}
    s["S10"] = {"flow": water, "composition": {"H2O": 1.0}}
    s["S11"] = {"flow": aq, "composition": {"NH3": AQ_WT, "H2O": 1 - AQ_WT}}
    s["S12"] = {"flow": vent_washed, "composition": mf(vent_nh3 - absorbed, i_vent)}
    s["S13"] = {"flow": prod, "temperature": t_tank, "composition": s["S5"]["composition"]}
    s["S14"] = {"flow": f, "temperature": t_tank, "composition": s["S1"]["composition"], "phase": "two-phase"}
    s["S15"] = {"flow": condensate, "temperature": t_tank, "composition": {"NH3": 1.0}, "phase": "two-phase"}
    s["S16"] = {"flow": vent, "composition": s["S9"]["composition"]}
    s["Q1"] = {"duty": shaft}
    s["Q2"] = {"duty": pump}
    s["Q3"] = {"duty": q_inter}
    s["Q4"] = {"duty": q_cond}
    s["Q5"] = {"duty": q_wash}

    print(f"tank {t_tank:.2f} K at {P_TANK / 1000:.0f} kPa(a); feed {f:.2f} kg/h; recycle {r:.2f}; flash vapour {v_flash:.2f}")
    print(f"vent {vent:.2f} kg/h (NH3 fraction in the gas {y_nh3:.4f}); compressor {shaft:.2f} kW, T7 {t7:.2f} K")
    print(f"intercooler {q_inter:.2f} kW, condenser {q_cond:.2f} kW, pump {pump:.2f} kW, wash {q_wash:.2f} kW, T9 {t9:.2f} K")
    x14 = (hf - h_liq) / (h_vap - h_liq)  # isenthalpic letdown of the loop liquid: vapour fraction by mass
    x15 = (hr - h_liq) / (h_vap - h_liq)  # the same for the condensate return
    print(f"letdown vapour fractions: loop liquid S14 {x14:.3f}, condensate S15 {x15:.3f}")
    print(f"condensate {condensate:.2f} against recycle {r:.2f} kg/h (closure of the loop)")
    write_balance_output({"design": s})


def i_vent_sum(i):
    return sum(i.values())


def write_balance_output(cases):
    """With BALANCE_OUTPUT set, write the values the flowsheet cites from this script as JSON.

    The process library's balance-output contract (docs/adr/0027 of the library): case ->
    stream id -> quantity, in the flowsheet's units and basis. The library's
    scripts/check_balance_scripts.py re-runs this script and compares them with
    process/flowsheet.yaml.
    """
    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}", "cases": cases}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
