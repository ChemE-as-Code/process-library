"""Mass, element and energy balance of the DAP plant (DESIGN.md D-003 to D-010).

What core cannot do for this plant, and this script does: the pre-neutraliser R-101, the
ammoniator-granulator R-201, the dryer D-201 and the scrubbers hold dissolved and solid salts
(ammonium phosphates, ammonium sulfate, ammonium fluorosilicate) in water. No property package of
core covers them, so neither `cheme process propagate` (its reactor duties need ideal-gas data of
every component) nor DWSIM (no electrolytes, no solids) can solve the loop. This script solves it
as specified conversions with energy balances:

- the chemistry fixes the solids: all of the acid's H3PO4 to ammonium phosphate at a mole ratio
  NH4/P of 1.45 in the slurry and 1.92 in the granules, the H2SO4 to ammonium sulfate, the H2SiF6
  to ammonium fluorosilicate except the share that hydrolyses and leaves as HF with the vapour
  (D-004, D-005);
- the energy balance of R-101 (adiabatic, slurry at 389 K with 20 wt% water) gives the water it
  boils off, that of R-201 the water the granulator boils off, that of the dryer the hot gas and
  the natural gas; the scrubbers are one adiabatic saturator whose energy balance gives the stack
  temperature, and the make-up water is what keeps the scrubber liquor as wet as R-101 needs
  (D-006 to D-008);
- the stack carries the controlled emissions of a sourced ammonium phosphate plant (AP-42 Table
  8.5.3-1); the scrubbers return the rest to R-101 (D-009);
- electricity: the fan from its gas flow and pressure rise, the drives the remainder of a sourced
  specific consumption (D-010).

Enthalpy reference: the elements' compounds at 298.15 K with water as liquid and ammonia, HF and
the air and fuel gases as gas; dissolved and solid salts by their heat capacities, heats of
dilution left out (ASSUMED zero, D-008). Heats of reaction: the sourced patent for MAP and DAP
formation (to concentrated solutions), formation enthalpies of the `chemicals` 1.5.2 package for the
others and for the step from the patent's DAP solution to solid DAP, which is credited where the
granules solidify, in R-201 (D-004, D-008); heat capacities, heats of vaporization and the vapour
pressure of water from `thermo` 0.6.1 (MIT packages, single values with the package and method
named, library ADR 0037; DESIGN.md SRC-9).

The ammonia is fed as refrigerated liquid to both reactors (D-003): its cold (vaporising and
warming to the reactor temperature) is taken from their heats of reaction. In R-101 that only
changes the water boiled off and the scrubber make-up, because the slurry's water is fixed; in
R-201 it lowers the water the granulator boils off and so raises the dryer's fuel (D-008).

Run: cheme run scripts/balance.py (prints the tables; writes the balance-output JSON of the
library's ADR 0027 when BALANCE_OUTPUT names a file).
"""

from __future__ import annotations

import json
import os
from pathlib import Path

from scipy.optimize import brentq
from thermo import EnthalpyVaporization, HeatCapacityGas, HeatCapacityLiquid, HeatCapacitySolid, VaporPressure

T0 = 298.15
# ---- molar masses, kg/kmol (IUPAC 2021 abridged atomic weights applied to the formulas) -------
MW = {
    "H3PO4": 97.994, "H2SO4": 98.072, "H2SIF6": 144.089, "H2O": 18.015, "NH3": 17.031,
    "MAP": 115.025, "DAP": 132.056, "AS": 132.134, "ASF": 178.151, "NH4F": 37.037,
    "HF": 20.006, "SIO2": 60.083, "N2": 28.014, "O2": 31.998, "CO2": 44.009, "CH4": 16.043,
}
F_MASS = 18.998
SALTS = ("MAP", "DAP", "AS", "ASF", "NH4F", "SIO2")
GASES = ("N2", "O2", "CO2", "H2O", "NH3", "HF", "CH4")

# ---- design choices (DESIGN.md), ASSUMED unless a source is named -----------------------------
PRODUCT = 50000.0  # kg/h of granular DAP: 400 kt/a in 8000 h (D-002, ASSUMED capacity)
W_PROD_H2O = 0.010  # product moisture, wt (US 4,619,684 A Table III 0.95 %, US 6,241,796 B1 Table 12 0.99 %; D-002)
# Merchant acid of phosphoric-acid-1 (its stream S33): the mole fractions of its flowsheet (D-003)
ACID_X = {"H3PO4": 0.392974, "H2SO4": 0.0203128, "H2O": 0.582133, "H2SIF6": 0.00457944}
T_ACID = 318.15  # K, phosphoric-acid-1 stores its acid at 45 C (its S33)
T_NH3 = 240.15  # K, refrigerated liquid ammonia of ammonia-1 (its S60)
R_PN = 1.45  # NH4/P mole ratio of the pre-neutraliser slurry (US 6,241,796 B1: about 1.45, Table 12 average 1.45; D-005)
R_GR = 1.92  # NH4/P mole ratio of the granules (US 4,619,684 A Table I, granulator 1.92; D-005)
W_SLURRY_H2O = 0.20  # water in the slurry, wt (US 3,954,942 A: about 20 percent; AP-42 8.5.3: 22 %; D-006)
T_PN = 389.15  # K, slurry and vapour leaving R-101 (US 6,241,796 B1 Example B: about 240 F; D-006)
SLIP_PN = 0.03  # share of R-101's ammonia that leaves with its vapour (ASSUMED, D-005)
NH3_EVOLVED = 0.20  # share of all ammonia fed that leaves R-101 and R-201 with the gases (ASSUMED within
#                     13-30 % of US 4,758,261 A Tables II/III, near the 19 % of US 4,619,684 A Table III; D-005)
SCRUB_RATIO = 0.80  # NH3 absorbed per H3PO4 fed to the scrubbers (US 4,619,684 A Table I, scrubber liquor 0.80; D-009)
RECYCLE = 5.0  # recycle per product, kg/kg (US 4,619,684 A: 5 to 6 for a tank pre-neutraliser; D-007)
OVERSIZE = 0.10  # share of the screen feed that is oversize and crushed (ASSUMED, D-007)
T_GR = 373.15  # K, granules and off-gas leaving R-201 (US 4,619,684 A Table I: discharge 212 F; D-007)
VENT_AIR = 0.40  # kg of ventilation air through R-201 per kg of product (ASSUMED, D-007)
T_HOT = 593.15  # K, hot gas to the dryer (LVIC-AAF BREF 7.2.6: about 320 C for NPK, ASSUMED to apply; D-008)
T_DRY_S = 363.15  # K, granules leaving the dryer (ASSUMED, D-008)
T_DRY_G = 368.15  # K, dryer exhaust (ASSUMED, D-008)
T_PROD = 323.15  # K, product leaving the cooler (ASSUMED, D-008)
T_COOL_AIR = 343.15  # K, cooling air leaving the cooler (ASSUMED, D-008)
AIR_W = {"N2": 0.767, "O2": 0.233}  # dry air by mass, argon counted as nitrogen, humidity left out (ASSUMED, D-008)
# Emissions after the scrubbers, kg per t of product (US EPA AP-42 Table 8.5.3-1, ammonium phosphates,
# total plant, controlled; D-009). STACK_F is all the fluorine of the stack, gaseous (HF) and in the dust
# (fluorosilicate, NH4F): the HF is what is left of it after the dust's fluorine (D-009).
STACK_F = 0.02
STACK_DUST = 0.34
STACK_NH3 = 0.07
EFF_F = 0.90  # fluoride removal of the scrubbers (ASSUMED within AP-42 8.5.3's 74-94 %; D-009)
EFF_DUST = 0.99  # dust removal of the scrubbers (ASSUMED within AP-42 8.5.3's 75-99.8 %; D-009)
DUST_SHARE = {"R201": 0.15, "D201": 0.60, "E301": 0.25}  # where the dust comes from (ASSUMED, D-009)
# Pressures, kPa(a) (ASSUMED, D-008)
P_ATM = 101.325
P_NH3 = 600.0  # liquid ammonia at the battery limit, pumped by the storage outside the boundary
P_PN_V = 101.0
P_GR_G = 100.5
P_DRY_G = 100.0
P_COOL_G = 100.5
P_A401 = 95.5  # after the venturi and packed acid scrubber
P_A402 = 94.5  # after the tail-gas scrubber: the fan's suction
P_STACK = 102.0  # fan discharge
FAN_EFF = 0.70  # (ASSUMED, D-010)
ELEC_TOTAL = 33.0  # kWh/t (EFMA BAT booklet No. 8, 4.3.1: drum ammoniation route, ASSUMED to apply to DAP; D-010)
DRIVE_SHARE = {"P2": 0.30, "P3": 0.30, "P4": 0.15, "P5": 0.25}  # R-201, D-201, E-301, crusher/screens/elevators (ASSUMED, D-010)

# ---- heats of reaction, kJ/kmol of extent as written, 298.15 K, NH3 and HF as gas, water liquid --
BTU_LB = 2.326  # kJ/kg per Btu/lb
DH = {
    # US 4,758,261 A, Table II footnote: 2731 Btu/lb NH3 to MAP solution, 2083 Btu/lb NH3 MAP to DAP (D-004)
    "R_MAP": -2731 * BTU_LB * MW["NH3"],
    "R_DAP": -2083 * BTU_LB * MW["NH3"],
    # chemicals 1.5.2 (CRC): (NH4)2SO4(s) -1180.9, H2SO4(l) -814.0, NH3(g) -45.9 kJ/mol
    "R_AS": (-1180.9 - (-814.0) - 2 * (-45.9)) * 1000,
    # no open formation enthalpy of H2SiF6 was read: ASSUMED as the MAP reaction per NH3 (D-004)
    "R_ASF": 2 * (-2731 * BTU_LB * MW["NH3"]),
    # chemicals 1.5.2 (CRC): NH4F(s) -464.0, HF(g) -273.3, NH3(g) -45.9 kJ/mol
    "R_NH4F": (-464.0 - (-273.3) - (-45.9)) * 1000,
    "R_FVOL": 0.0,  # ASSUMED zero: the hydrolysis that releases the HF of R-101's vapour (D-004)
    # chemicals 1.5.2 (ATcT): CO2(g) -393.474, H2O(l) -285.825, CH4(g) -74.534 kJ/mol (water liquid: the reference)
    "R_COMB": (-393.474 + 2 * -285.825 - (-74.534)) * 1000,
}
# Solidification of DAP, kJ/kmol of DAP: chemicals 1.5.2 (CRC) DAP(s) -1566.9, H3PO4(l) -1271.7,
# NH3(g) -45.9 kJ/mol give H3PO4(l) + 2 NH3(g) -> DAP(s) at -203.4 kJ/mol; the patent's two steps
# to a concentrated DAP solution give -190.7; the difference (-12.7) is the step from that solution
# to the solid. Credited in R-201 for all the DAP of the granules (the slurry is taken to solidify
# there). ASSUMED: the patent's heats start from liquid H3PO4 (the acid's heat of dilution to 75 wt%,
# which would lower the credit, is left out) and MAP's solidification is zero (no open formation
# enthalpy of solid MAP in the package) (D-004, D-008).
DH_CRYST_DAP = (-1566.9 - (-1271.7) - 2 * (-45.9)) * 1000 - (DH["R_MAP"] + DH["R_DAP"])

CAS = {"H2O": "7732-18-5", "NH3": "7664-41-7", "N2": "7727-37-9", "O2": "7782-44-7", "CO2": "124-38-9",
       "HF": "7664-39-3", "CH4": "74-82-8", "H3PO4": "7664-38-2", "H2SO4": "7664-93-9",
       "DAP": "7783-28-0", "AS": "7783-20-2", "ASF": "16919-19-0", "NH4F": "12125-01-8", "SIO2": "14808-60-7"}
_GAS = {c: HeatCapacityGas(CASRN=CAS[c]) for c in GASES}
_LIQ = {c: HeatCapacityLiquid(CASRN=CAS[c]) for c in ("H2O", "H3PO4", "H2SO4")}
_SOL = {c: HeatCapacitySolid(CASRN=CAS[c]) for c in ("DAP", "AS", "ASF", "NH4F", "SIO2")}
HVAP = {c: EnthalpyVaporization(CASRN=CAS[c]) for c in ("H2O", "NH3")}
PSAT_W = VaporPressure(CASRN=CAS["H2O"])
HVAP_W0 = HVAP["H2O"](T0) / MW["H2O"]  # kJ/kg


def _cp_cond(c: str) -> float:
    """Mean heat capacity of a condensed component, kJ/(kg K), 298.15 to 400 K."""
    alias = {"MAP": "DAP", "H2SIF6": "H2SO4", "HF": "H2O"}  # no open value read: ASSUMED per kg (D-008)
    k = alias.get(c, c)
    src = _SOL.get(k) or _LIQ.get(k)
    return src.T_dependent_property_integral(T0, 400.0) / (400.0 - T0) / MW[k]


CP = {c: _cp_cond(c) for c in ("H3PO4", "H2SO4", "H2SIF6", "H2O", "HF") + SALTS}


def h_cond(m: dict[str, float], t: float) -> float:
    """Liquid or solid mixture, kJ/h, sensible heat from 298.15 K (no heats of mixing)."""
    return sum(v * CP[c] * (t - T0) for c, v in m.items())


def h_gas(m: dict[str, float], t: float) -> float:
    """Gas with dust, kJ/h: gases from 298.15 K, water vapour from liquid water, dust as condensed."""
    h = 0.0
    for c, v in m.items():
        if c in _GAS:
            h += v / MW[c] * _GAS[c].T_dependent_property_integral(T0, t)
            if c == "H2O":
                h += v * HVAP_W0
        else:
            h += v * CP[c] * (t - T0)
    return h


H_NH3_FEED = -(HVAP["NH3"](T_NH3) + _GAS["NH3"].T_dependent_property_integral(T_NH3, T0)) / MW["NH3"]  # kJ/kg


def add(*ms: dict[str, float]) -> dict[str, float]:
    out: dict[str, float] = {}
    for m in ms:
        for c, v in m.items():
            out[c] = out.get(c, 0.0) + v
    return {c: v for c, v in out.items() if abs(v) > 1e-12}


def scale(m: dict[str, float], f: float) -> dict[str, float]:
    return {c: v * f for c, v in m.items()}


def mass(m: dict[str, float]) -> float:
    return sum(m.values())


def n(m: dict[str, float], c: str) -> float:
    return m.get(c, 0.0) / MW[c]


def acid_w() -> dict[str, float]:
    tot = sum(x * MW[c] for c, x in ACID_X.items())
    return {c: x * MW[c] / tot for c, x in ACID_X.items()}


def air(kg: float) -> dict[str, float]:
    return scale(AIR_W, kg)


def flue(n_ch4: float, air_kg: float) -> dict[str, float]:
    a = air(air_kg)
    return {"N2": a["N2"], "O2": a["O2"] - 2 * n_ch4 * MW["O2"], "CO2": n_ch4 * MW["CO2"], "H2O": 2 * n_ch4 * MW["H2O"]}


def sat_water(dry: dict[str, float], t: float, p_kpa: float) -> float:
    """kg/h of water vapour that saturates the gas `dry` (kg/h) at t and p."""
    nd = sum(v / MW[c] for c, v in dry.items() if c in _GAS)
    y = PSAT_W(t) / (p_kpa * 1000.0)
    return nd * y / (1 - y) * MW["H2O"]


def f_in_dust(dust_w: dict[str, float]) -> float:
    """kg of fluorine per kg of the dry dust (its fluorosilicate and NH4F)."""
    return dust_w.get("ASF", 0.0) * 6 * F_MASS / MW["ASF"] + dust_w.get("NH4F", 0.0) * F_MASS / MW["NH4F"]


def plant(acid: float, liquor: dict[str, float], acid_frac: float, t_liq: float, f_dust: float) -> dict:
    """One pass through the plant for a given acid feed and a guess of the scrubber liquor."""
    s01 = scale(acid_w(), acid)
    s03 = scale(s01, acid_frac)
    s02 = scale(s01, 1 - acid_frac)
    dust_stack = STACK_DUST * PRODUCT / 1000
    # the stack's fluorine is AP-42's total; the dust carries part of it, HF the rest (D-009)
    hf_stack = (STACK_F * PRODUCT / 1000 - f_dust * dust_stack) * MW["HF"] / F_MASS
    hf_raw = hf_stack / (1 - EFF_F)
    dust_raw = dust_stack / (1 - EFF_DUST)
    nh3_stack = STACK_NH3 * PRODUCT / 1000

    # ---- R-101 pre-neutraliser
    feed = add(s02, liquor)
    n_p = n(feed, "H3PO4") + n(feed, "MAP") + n(feed, "DAP")
    n_dap = (R_PN - 1.0) * n_p
    x = {
        "R_MAP": n(feed, "H3PO4"),  # all of the free acid to MAP
        "R_DAP": n_dap - n(feed, "DAP"),  # MAP to DAP up to 1.45
        "R_AS": n(feed, "H2SO4"),
        "R_FVOL": hf_raw / MW["HF"] / 6.0,  # H2SiF6 + 2 H2O -> SiO2 + 6 HF, the HF that leaves with the vapour
        "R_NH4F": n(feed, "HF"),  # the HF the liquor brings back
    }
    x["R_ASF"] = n(feed, "H2SIF6") - x["R_FVOL"]
    nh3_need = x["R_MAP"] + x["R_DAP"] + 2 * x["R_AS"] + 2 * x["R_ASF"] + x["R_NH4F"]
    nh3_pn = nh3_need / (1 - SLIP_PN)
    slip = nh3_pn - nh3_need
    dry = {
        "MAP": (n_p - n_dap) * MW["MAP"], "DAP": n_dap * MW["DAP"],
        "AS": feed.get("AS", 0.0) + x["R_AS"] * MW["AS"],
        "ASF": feed.get("ASF", 0.0) + x["R_ASF"] * MW["ASF"],
        "NH4F": feed.get("NH4F", 0.0) + x["R_NH4F"] * MW["NH4F"],
        "SIO2": feed.get("SIO2", 0.0) + x["R_FVOL"] * MW["SIO2"],
    }
    s08 = add(dry, {"H2O": W_SLURRY_H2O / (1 - W_SLURRY_H2O) * mass(dry)})
    q_pn = -sum(x[r] * DH[r] for r in x)
    s05 = {"NH3": nh3_pn * MW["NH3"]}
    gas_pn = {"NH3": slip * MW["NH3"], "HF": hf_raw}
    h_in = h_cond(s02, T_ACID) + h_cond(liquor, t_liq) + s05["NH3"] * H_NH3_FEED
    w_pn = (h_in + q_pn - h_cond(s08, T_PN) - h_gas(gas_pn, T_PN)) / (h_gas({"H2O": 1.0}, T_PN))
    s09 = add(gas_pn, {"H2O": w_pn})
    water_liquor = s08["H2O"] + w_pn + 2 * x["R_FVOL"] * MW["H2O"] - s02["H2O"]

    # ---- product: the slurry's salts ammoniated to 1.92, 1 wt% water; dust = the dry salts
    x_gr = (R_GR - R_PN) * (n(s08, "MAP") + n(s08, "DAP"))
    gran = add({c: v for c, v in s08.items() if c != "H2O"}, {"MAP": -x_gr * MW["MAP"], "DAP": x_gr * MW["DAP"]})
    dust_w = scale(gran, 1 / mass(gran))
    prod_w = add(scale(dust_w, 1 - W_PROD_H2O), {"H2O": W_PROD_H2O})

    # ---- R-201 ammoniator-granulator
    e_g = (NH3_EVOLVED * (nh3_pn + x_gr) - slip) / (1 - NH3_EVOLVED)
    s06 = {"NH3": (x_gr + e_g) * MW["NH3"]}
    s22 = scale(prod_w, RECYCLE * PRODUCT)
    s10 = air(VENT_AIR * PRODUCT)
    d_g, d_d = (scale(dust_w, DUST_SHARE[k] * dust_raw) for k in ("R201", "D201"))
    d_c = scale(prod_w, DUST_SHARE["E301"] * dust_raw)  # the cooler's dust is dried product, with its moisture
    gran0 = add(s08, {"MAP": -x_gr * MW["MAP"], "DAP": x_gr * MW["DAP"]}, s22, scale(d_g, -1))
    gas0 = add(s10, {"NH3": e_g * MW["NH3"]}, d_g)
    q_gr = -x_gr * DH["R_DAP"] - n(gran, "DAP") * DH_CRYST_DAP
    h_in = h_cond(s08, T_PN) + h_cond(s22, T_DRY_S) + s06["NH3"] * H_NH3_FEED + h_gas(s10, T0)
    w_gr = (h_in + q_gr - h_cond(gran0, T_GR) - h_gas(gas0, T_GR)) / (h_gas({"H2O": 1.0}, T_GR) - CP["H2O"] * (T_GR - T0))
    s12 = add(gran0, {"H2O": -w_gr})
    s11 = add(gas0, {"H2O": w_gr})

    # ---- screens, crusher, recycle, cooler
    s25 = scale(prod_w, PRODUCT)
    s18 = add(s25, d_c)
    s17 = add(s18, s22)
    s19 = scale(s17, OVERSIZE)  # oversize to the crusher
    s20 = s19
    s21 = add(s22, scale(s19, -1))  # undersize and on-size recycle
    # cooler: air from its energy balance
    a_c = brentq(lambda a: h_gas(add(air(a), d_c), T_COOL_AIR) + h_cond(s25, T_PROD) - h_cond(s18, T_DRY_S) - h_gas(air(a), T0), 1.0, 1e8)
    s23 = air(a_c)
    s24 = add(s23, d_c)

    # ---- D-201 dryer and H-201 air heater (adiabatic, dilution air to T_HOT)
    w_dry = s12["H2O"] - s17["H2O"]
    air_per = brentq(lambda a: h_gas(flue(1.0, a), T_HOT) + DH["R_COMB"], 1.0, 1e6)  # kg of air per kmol CH4
    h_out = h_cond(s17, T_DRY_S) + h_gas(add(d_d, {"H2O": w_dry}), T_DRY_G)
    dh = h_gas(flue(1.0, air_per), T_HOT) - h_gas(flue(1.0, air_per), T_DRY_G)
    n_ch4 = (h_out - h_cond(s12, T_GR)) / dh
    s13 = {"CH4": n_ch4 * MW["CH4"]}
    s14 = air(n_ch4 * air_per)
    s15 = flue(n_ch4, n_ch4 * air_per)
    s16 = add(s15, {"H2O": w_dry}, d_d)

    # ---- A-401 acid scrubber, A-402 tail-gas scrubber: one adiabatic saturator
    gas_in = add(s09, s11, s16, s24)
    nh3_abs = gas_in["NH3"] - nh3_stack
    hf_abs = gas_in["HF"] - hf_stack
    d_stack = scale(dust_w, dust_stack)
    # the dust taken by the liquor (its salts; the cooler dust's moisture is counted with the gas water)
    d_abs = {c: v for c, v in add(d_g, d_d, d_c, scale(d_stack, -1)).items() if c != "H2O"}
    new_frac = nh3_abs / MW["NH3"] / SCRUB_RATIO * MW["H3PO4"] / s01["H3PO4"]
    x_s = nh3_abs / MW["NH3"]
    dry_out = add({c: v for c, v in gas_in.items() if c in ("N2", "O2", "CO2")}, {"NH3": nh3_stack, "HF": hf_stack}, d_stack)
    liq_dry = add({c: v for c, v in s03.items() if c != "H2O"}, {"H3PO4": -x_s * MW["H3PO4"], "MAP": x_s * MW["MAP"], "HF": hf_abs}, d_abs)
    h_in_s = h_gas(s09, T_PN) + h_gas(s11, T_GR) + h_gas(s16, T_DRY_G) + h_gas(s24, T_COOL_AIR) + h_cond(s03, T_ACID)
    q_s = -x_s * DH["R_MAP"]

    def resid(t: float) -> float:
        out = h_gas(add(dry_out, {"H2O": sat_water(dry_out, t, P_A401)}), t) + h_cond(add(liq_dry, {"H2O": water_liquor}), t)
        return h_in_s + q_s - out  # the make-up water enters at 298.15 K: zero enthalpy

    t_top = brentq(lambda t: PSAT_W(t) - 0.95 * P_A401 * 1000.0, 300.0, 400.0)  # below the boiling point
    t_as = brentq(resid, 300.0, t_top)
    w_sat = sat_water(dry_out, t_as, P_A401)
    makeup = water_liquor + w_sat - gas_in["H2O"] - s03["H2O"]
    s07 = add(liq_dry, {"H2O": water_liquor})
    s26 = add(dry_out, {"HF": hf_abs, "H2O": w_sat})  # A-401 to A-402: all of the HF still in it
    s27 = {"H2O": makeup}
    s28 = {"H2O": makeup, "HF": hf_abs}  # tail-gas liquor to A-401
    s29 = add(dry_out, {"H2O": w_sat})
    # ---- K-401 fan and the stack
    n_gas = sum(v / MW[c] for c, v in s29.items() if c in _GAS)
    vol = n_gas * 8.314462618 * t_as / P_A402 / 3600.0  # m3/s at the fan's suction (kmol/h * kJ/kmol/K * K / kPa)
    w_fan = vol * (P_STACK - P_A402) / FAN_EFF  # kW
    t_stack = brentq(lambda t: h_gas(s29, t) - h_gas(s29, t_as) - w_fan * 3600.0, t_as, t_as + 50)
    drives = ELEC_TOTAL * PRODUCT / 1000.0 - w_fan
    power = {"P1": w_fan, **{k: drives * f for k, f in DRIVE_SHARE.items()}}

    s01_ = s01
    streams = {
        "S01": (s01_, T_ACID, P_ATM), "S02": (s02, T_ACID, P_ATM), "S03": (s03, T_ACID, P_ATM),
        "S04": (add(s05, s06), T_NH3, P_NH3), "S05": (s05, T_NH3, P_NH3), "S06": (s06, T_NH3, P_NH3),
        "S07": (s07, t_as, P_ATM), "S08": (s08, T_PN, P_ATM), "S09": (s09, T_PN, P_PN_V),
        "S10": (s10, T0, P_ATM), "S11": (s11, T_GR, P_GR_G), "S12": (s12, T_GR, P_ATM),
        "S13": (s13, T0, 300.0), "S14": (s14, T0, P_ATM), "S15": (s15, T_HOT, P_ATM),
        "S16": (s16, T_DRY_G, P_DRY_G), "S17": (s17, T_DRY_S, P_ATM), "S18": (s18, T_DRY_S, P_ATM),
        "S19": (s19, T_DRY_S, P_ATM), "S20": (s20, T_DRY_S, P_ATM), "S21": (s21, T_DRY_S, P_ATM),
        "S22": (s22, T_DRY_S, P_ATM), "S23": (s23, T0, P_ATM), "S24": (s24, T_COOL_AIR, P_COOL_G),
        "S25": (s25, T_PROD, P_ATM), "S26": (s26, t_as, P_A401), "S27": (s27, T0, 300.0),
        "S28": (s28, t_as, P_A401), "S29": (s29, t_as, P_A402), "S30": (s29, t_stack, P_STACK),
    }
    return {
        "streams": streams, "power": power, "liquor": s07, "acid_frac": new_frac, "t_liq": t_as,
        "gran_salts": gran, "dust_raw": dust_raw, "f_dust": f_in_dust(dust_w), "q_cryst": -n(gran, "DAP") * DH_CRYST_DAP, "salts_out": sum(v for c, v in add(s25, d_g, d_d, d_c).items() if c in SALTS), "dust_stack": dust_stack, "makeup": makeup,
        "x_pn": x, "x_gr": x_gr, "x_s": x_s, "n_ch4": n_ch4, "q": {"pn": q_pn, "gr": q_gr, "scr": q_s},
        "w": {"pn": w_pn, "gr": w_gr, "dry": w_dry}, "air_per": air_per, "w_fan": w_fan,
        "drives": drives, "t_stack": t_stack, "vol": vol,
    }


def solve() -> dict:
    acid = 46000.0
    liquor: dict[str, float] = {"H2O": 10000.0}
    frac, t_liq, f_dust = 0.4, 340.0, 0.0
    for _ in range(400):
        r = plant(acid, liquor, frac, t_liq, f_dust)
        # acid: the granulator's salts (the scrubbed acid and the returned dust included) must be the
        # product's plus all the dust the loop makes
        acid_new = acid * r["salts_out"] / mass(r["gran_salts"])
        diff = abs(acid_new - acid) + sum(abs(r["liquor"].get(c, 0) - liquor.get(c, 0)) for c in set(r["liquor"]) | set(liquor))
        diff += abs(r["acid_frac"] - frac) * 1e4 + abs(r["t_liq"] - t_liq) + abs(r["f_dust"] - f_dust) * 1e4
        d = 0.5  # damped substitution: the liquor and the acid share oscillate otherwise
        acid = acid + d * (acid_new - acid)
        liquor = add(scale(liquor, 1 - d), scale(r["liquor"], d))
        frac = frac + d * (r["acid_frac"] - frac)
        t_liq = t_liq + d * (r["t_liq"] - t_liq)
        f_dust = r["f_dust"]
        if diff < 1e-7:
            break
    else:
        raise SystemExit("the loop did not converge")
    return plant(acid, liquor, frac, t_liq, f_dust)


# ---- checks -----------------------------------------------------------------------------------
ELEMENTS = {
    "H3PO4": {"H": 3, "P": 1, "O": 4}, "H2SO4": {"H": 2, "S": 1, "O": 4}, "H2SIF6": {"H": 2, "Si": 1, "F": 6},
    "H2O": {"H": 2, "O": 1}, "NH3": {"N": 1, "H": 3}, "MAP": {"N": 1, "H": 6, "P": 1, "O": 4},
    "DAP": {"N": 2, "H": 9, "P": 1, "O": 4}, "AS": {"N": 2, "H": 8, "S": 1, "O": 4},
    "ASF": {"N": 2, "H": 8, "Si": 1, "F": 6}, "NH4F": {"N": 1, "H": 4, "F": 1}, "HF": {"H": 1, "F": 1},
    "SIO2": {"Si": 1, "O": 2}, "N2": {"N": 2}, "O2": {"O": 2}, "CO2": {"C": 1, "O": 2}, "CH4": {"C": 1, "H": 4},
}


def elements(m: dict[str, float]) -> dict[str, float]:
    out: dict[str, float] = {}
    for c, v in m.items():
        for e, k in ELEMENTS[c].items():
            out[e] = out.get(e, 0.0) + v / MW[c] * k
    return out


def main() -> None:
    r = solve()
    s = r["streams"]
    feeds = ("S01", "S04", "S10", "S13", "S14", "S23", "S27")
    outs = ("S25", "S30")
    m_in = sum(mass(s[k][0]) for k in feeds)
    m_out = sum(mass(s[k][0]) for k in outs)
    e_in = elements(add(*(s[k][0] for k in feeds)))
    e_out = elements(add(*(s[k][0] for k in outs)))
    prod = s["S25"][0]
    n_pct = sum(elements(prod).get("N", 0) for _ in [0]) * 14.007 / PRODUCT * 100
    p2o5 = elements(prod)["P"] / 2 * 141.943 / PRODUCT * 100
    nh3 = mass(s["S04"][0])
    print("DAP plant, design case (DESIGN.md D-003 to D-010)")
    print(f"product {PRODUCT:.0f} kg/h = {PRODUCT * 8 / 1000:.0f} kt/a; analysis {n_pct:.2f} % N, {p2o5:.2f} % P2O5, {W_PROD_H2O * 100:.1f} % water")
    print("product, wt:", {c: round(v / PRODUCT, 5) for c, v in prod.items()})
    print(f"acid {mass(s['S01'][0]):.1f} kg/h ({mass(s['S01'][0]) / PRODUCT:.4f} kg/kg), to the scrubbers {r['acid_frac'] * 100:.1f} %")
    print(f"ammonia {nh3:.1f} kg/h ({nh3 / PRODUCT:.4f} kg/kg): R-101 {mass(s['S05'][0]):.1f}, R-201 {mass(s['S06'][0]):.1f}")
    print(f"natural gas {mass(s['S13'][0]):.1f} kg/h ({r['n_ch4'] * 890.59e3 / PRODUCT:.1f} MJ/t HHV, {r['n_ch4'] * 802.58e3 / PRODUCT:.1f} MJ/t LHV)")
    print(f"make-up water {r['makeup']:.1f} kg/h ({r['makeup'] / PRODUCT:.4f} kg/kg)")
    print(f"water boiled off: R-101 {r['w']['pn']:.1f}, R-201 {r['w']['gr']:.1f}, D-201 {r['w']['dry']:.1f} kg/h")
    print(f"heat of reaction: R-101 {r['q']['pn'] / 3600:.1f} kW, R-201 {r['q']['gr'] / 3600:.1f} kW (of it DAP's solidification {r['q_cryst'] / 3600:.1f} kW), scrubbers {r['q']['scr'] / 3600:.1f} kW")
    cold_gr = mass(s['S06'][0]) * (h_gas({"NH3": 1.0}, T_GR) - H_NH3_FEED)
    print(f"liquid ammonia's cold in R-201 (vaporised and warmed to {T_GR:.2f} K): {cold_gr / 3600:.1f} kW")
    print(f"hot gas {mass(s['S15'][0]):.0f} kg/h ({r['air_per'] / MW['CH4']:.1f} kg air per kg CH4); cooling air {mass(s['S23'][0]):.0f} kg/h")
    print(f"scrubber outlet {r['t_liq']:.2f} K, stack {r['t_stack']:.2f} K, {r['vol']:.1f} m3/s at the fan suction")
    print(f"electricity {ELEC_TOTAL:.1f} kWh/t: fan {r['w_fan']:.1f} kW ({r['w_fan'] / PRODUCT * 1000:.1f} kWh/t), drives {r['drives']:.1f} kW")
    st = s['S30'][0]
    f_st = st.get('HF', 0) * F_MASS / MW['HF'] + st.get('ASF', 0) * 6 * F_MASS / MW['ASF'] + st.get('NH4F', 0) * F_MASS / MW['NH4F']
    print(f"stack: NH3 {st.get('NH3', 0):.2f}, HF {st.get('HF', 0):.3f}, dust {sum(st.get(c, 0) for c in SALTS):.2f} kg/h, CO2 {st.get('CO2', 0):.1f} kg/h; fluorine {f_st:.3f} kg/h ({f_st / PRODUCT * 1000:.4f} kg/t, of it in the dust {(f_st - st.get('HF', 0) * F_MASS / MW['HF']) / PRODUCT * 1000:.4f})")
    print(f"mass: in {m_in:.2f}, out {m_out:.2f}, difference {m_in - m_out:.4f} kg/h")
    print("elements (kmol/h, in - out):", {e: round(e_in.get(e, 0) - e_out.get(e, 0), 8) for e in sorted(set(e_in) | set(e_out))})
    n_nh3 = elements(s["S04"][0])["N"]
    print(f"N recovery {elements(prod)['N'] / n_nh3 * 100:.3f} % of the ammonia's N; P2O5 recovery {elements(prod)['P'] / e_in['P'] * 100:.3f} %")
    for k in sorted(s, key=lambda v: int(v[1:])):
        m, t, p = s[k]
        print(f"  {k}: {mass(m):12.2f} kg/h  {t:7.2f} K  {p:6.1f} kPa  " + ", ".join(f"{c} {v / mass(m):.5f}" for c, v in sorted(m.items())))
    for k, v in r["power"].items():
        print(f"  {k}: {v:.2f} kW")

    out = os.environ.get("BALANCE_OUTPUT")
    if out:
        design = {}
        for k, (m, t, p) in s.items():
            tot = mass(m)
            comp = {c: float(f"{v / tot:.6g}") for c, v in sorted(m.items())}
            big = max(comp, key=comp.get)  # the largest fraction takes the rounding remainder: the fractions sum to 1
            comp[big] = float(f"{1.0 - sum(v for c, v in comp.items() if c != big):.6g}")
            design[k] = {"flow": round(tot, 2), "temperature": round(t, 2), "pressure": round(p, 3), "composition": comp}
        for k, v in r["power"].items():
            design[k] = {"duty": round(v, 2)}
        # the last drive takes the rounding remainder, so the rounded duties add up to the sourced total
        others = sum(design[k]["duty"] for k in r["power"] if k != "P5")
        design["P5"] = {"duty": round(ELEC_TOTAL * PRODUCT / 1000.0 - others, 2)}
        Path(out).write_text(json.dumps({"contract": "balance-output/1", "script": "scripts/balance.py",
                                         "cases": {"design": design}}, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
