"""What core cannot calculate in the waste incinerator (DESIGN.md D-005 to D-009).

`cheme process propagate --fill` solves the material balance of process/flowsheet.yaml: the
feeds, the combustion air (a design specification for the O2 at the boiler inlet), the
conversion steps of the furnace, the SNCR zone, the lime slaker and the spray absorber, and
the component separators (bottom ash, boiler ash, bag filter). Core has no property data for the
lumped waste (L-1) and no model of a steam boiler, a steam turbine or a district-heating
condenser (L-2), so this script gives:

- the conversions of the minor reactions in process/reactions.yaml that put the cleaned flue
  gas at the BAT-AEL midpoints of the WI BREF (CO, TVOC, NOx, NH3, HCl, SO2, HF) and the IPCC
  defaults (CH4, N2O), and the separators' ash splits (dust at its BAT-AEL, the FGC residue at
  the BREF midpoint): they depend on the flue-gas volume, so they are iterated here with a copy
  of the flowsheet's material balance (D-005, D-006, D-007);
- the spray absorber's water (S21), from the absorber's energy balance (D-007);
- the gas-side temperatures (adiabatic furnace, SNCR zone), the boiler duty and its loss, the
  water-steam cycle (steam S30, turbine, district-heating condenser, feed pump) and the
  electrical bus (D-008, D-009).

Enthalpies: ideal gases relative to 298.15 K (water as vapour, the basis of the lower heating
value), thermo 0.6.1 HeatCapacityGas; solids thermo 0.6.1 HeatCapacitySolid (the lumped ash as
quartz); heats of reaction from the ideal-gas formation enthalpies of chemicals 1.5.2 (Hfg);
water and steam IAPWS-95 via CoolProp 8.0.0. Single facts with the method named (library ADR
0037), DESIGN.md SRC-7.

Run: cheme run scripts/balance.py (prints the table; writes the balance-output JSON of the
library's ADR 0027 when BALANCE_OUTPUT names a file).
"""

from __future__ import annotations

import json
import os
from pathlib import Path

from chemicals import Hfg
from CoolProp.CoolProp import PropsSI
from thermo import HeatCapacityGas, HeatCapacitySolid

T0 = 298.15

# ---------------------------------------------------------------- atomic and molar masses
# IUPAC 2021 abridged standard atomic weights, as core's chemistry/formulas.py
AW = {"C": 12.011, "H": 1.008, "O": 15.999, "N": 14.007, "S": 32.06, "Cl": 35.45, "F": 18.998,
      "Ar": 39.948, "Ca": 40.078, "Si": 28.085}
# the lumped combustible matter of the waste (fossil and biogenic alike), D-003: the dry
# waste's C, H, O, N, S, Cl and F of the WI BREF midpoints (carbon closed on the LHV) per 10000 C
ORG = {"C": 10000, "H": 9462, "O": 3676, "N": 193, "S": 30, "Cl": 49, "F": 4}
FORMULA = {
    "H2O": {"H": 2, "O": 1}, "ORGF": ORG, "ORGB": ORG, "ASH": {"Si": 1, "O": 2},
    "N2": {"N": 2}, "O2": {"O": 2}, "AR": {"Ar": 1}, "CO2": {"C": 1, "O": 2},
    "CO2B": {"C": 1, "O": 2}, "CO": {"C": 1, "O": 1}, "CH4": {"C": 1, "H": 4},
    "NMVOC": {"C": 3, "H": 6}, "NO2": {"N": 1, "O": 2}, "N2O": {"N": 2, "O": 1},
    "NH3": {"N": 1, "H": 3}, "HCL": {"H": 1, "Cl": 1}, "SO2": {"S": 1, "O": 2},
    "HF": {"H": 1, "F": 1}, "CAO": {"Ca": 1, "O": 1}, "CAOH2": {"Ca": 1, "O": 2, "H": 2},
    "CACL2": {"Ca": 1, "Cl": 2}, "CASO4": {"Ca": 1, "S": 1, "O": 4}, "CAF2": {"Ca": 1, "F": 2},
    "AC": {"C": 1},
}
MM = {k: sum(AW[e] * n for e, n in f.items()) for k, f in FORMULA.items()}

GAS_CAS = {"N2": "7727-37-9", "O2": "7782-44-7", "AR": "7440-37-1", "CO2": "124-38-9",
           "CO2B": "124-38-9", "H2O": "7732-18-5", "CO": "630-08-0", "CH4": "74-82-8",
           "NMVOC": "115-07-1", "NO2": "10102-44-0", "N2O": "10024-97-2", "NH3": "7664-41-7",
           "HCL": "7647-01-0", "SO2": "7446-09-5", "HF": "7664-39-3"}
SOLID_CAS = {"ASH": "14808-60-7", "CAO": "1305-78-8", "CAOH2": "1305-62-0", "CACL2": "10043-52-4",
             "CASO4": "7778-18-9", "CAF2": "7789-75-5", "AC": "7440-44-0"}
_CP = {k: HeatCapacityGas(CASRN=c) for k, c in GAS_CAS.items()}
_CP.update({k: HeatCapacitySolid(CASRN=c) for k, c in SOLID_CAS.items()})
HF_GAS = {k: Hfg(c) for k, c in GAS_CAS.items()}  # J/mol = kJ/kmol

# ---------------------------------------------------------------- design basis (DESIGN.md)
WASTE = 20000.0  # kg/h, D-002 (ASSUMED capacity, 160 kt/a in 8000 h)
T_WASTE = WASTE / 1000.0  # t/h
W_WATER = 0.275  # kg/kg, WI BREF Table 1.6 midpoint (D-003)
C_DS = 0.3778  # kg C/kg dry, closed on the LHV (D-003)
F_FOS = 0.415  # fossil share of the carbon, WI BREF 3.2.1 midpoint (D-003)
LHV = 9.0e6  # kJ/t, WI BREF Table 2.10 average (D-003)
NG_NM3 = 12.25  # Nm3/t, WI BREF 3.7.2.3 midpoint (D-004)
RHO_CH4 = 0.7175  # kg/Nm3 (chemicals/chemicals.yaml methane)
NH3W = 2.25  # kg/t of 25 wt% ammonia water, WI BREF 3.7.2.2 midpoint (D-006)
X_NH3 = 0.25
CAO = 8.5  # kg/t quicklime, WI BREF Table 4.23 midpoint (D-007)
AC = 1.75  # kg/t activated carbon, WI BREF 4.5.5.5 midpoint (D-007)
BOILER_ASH = 30.0  # kg/t, WI BREF Table 3.13 midpoint (D-007)
FGC_RESIDUE = 37.5  # kg/t, WI BREF Table 4.23 midpoint (D-007)
AIR = {"N2": 0.78084, "O2": 0.209476, "AR": 0.009684}  # mole fractions, dry air (D-004)
O2_BOILER = 0.07  # mole fraction, wet gas at the boiler inlet S8 (ASSUMED, D-004)
O2_REF = 0.11  # reference O2 of the BAT-AELs, dry gas
V_M = 22.414  # Nm3/kmol at 273.15 K, 101.325 kPa
# cleaned flue gas, mg/Nm3 dry at 11 % O2 (BAT-AEL midpoints, D-005, D-006, D-007)
BAT = {"CO": 30.0, "NO2": 100.0, "NH3": 8.5, "HCL": 5.0, "SO2": 22.5, "HF": 1.0, "ASH": 3.5}
TVOC_C = 6.5  # mg C/Nm3
EF_CH4 = 30.0  # kg/TJ of the waste's LHV, IPCC 2006 Vol. 2 Table 2.2 (D-005)
EF_N2O = 0.05  # kg/t, IPCC 2006 Vol. 5 Table 5.6 (D-005)
SNCR_REDUCING = 0.5  # share of the converted NH3 that reduces NOx (ASSUMED, D-006)
T_BOTTOM_ASH = 773.15  # K, bottom ash leaving the grate into the quench (ASSUMED, D-008)
T_BOILER_EXIT = 473.15  # K (ASSUMED, D-008)
T_ABSORBER = 413.15  # K, spray absorber outlet (ASSUMED, D-007)
RADIATION = 0.01  # boiler and furnace wall loss, share of the heat input (ASSUMED, D-008)
P_STEAM = 4000.0  # kPa(a) at the turbine (ASSUMED, D-009)
T_STEAM = 673.15  # K
P_FEED = 4500.0  # kPa(a), feed pump discharge (ASSUMED)
P_DH = 170.0  # kPa(a), back pressure to the district-heating condenser (WI BREF Table 8.4)
ETA_TURBINE = 0.78  # isentropic (ASSUMED, D-009)
ETA_GENERATOR = 0.975  # (ASSUMED)
ETA_PUMP = 0.70  # pump and motor (ASSUMED)
ETA_FAN = 0.75  # fan and motor (ASSUMED)
DP_FAN = 5.5  # kPa, ID fan (ASSUMED, D-008)
E_OWN = 107.0  # kWh/t own electricity, WI BREF Table 3.37 average (D-009)
Q_OWN = 163.0  # kWh/t own heat, CEWEP Energy Report III Annex A (D-009)
HVAP_298 = 43987.0  # kJ/kmol water at 298.15 K (thermo 0.6.1, HEOS_FIT)


def elements(comp: dict[str, float]) -> dict[str, float]:
    """kmol of each element in *comp* (kmol/h)."""
    out: dict[str, float] = {}
    for k, n in comp.items():
        for e, a in FORMULA[k].items():
            out[e] = out.get(e, 0.0) + a * n
    return out


def mass(comp: dict[str, float]) -> float:
    return sum(MM[k] * n for k, n in comp.items())


def enthalpy(comp: dict[str, float], t: float) -> float:
    """kW above 298.15 K (gases ideal, water as vapour; solids; the waste lumps carry none)."""
    if abs(t - T0) < 1e-9:
        return 0.0
    h = 0.0
    for k, n in comp.items():
        if n and k in _CP:
            h += n * _CP[k].T_dependent_property_integral(T0, t)  # kmol/h x kJ/kmol
    return h / 3600.0  # kW


def solve_t(comp: dict[str, float], h: float, lo: float = 300.0, hi: float = 2500.0) -> float:
    for _ in range(100):
        mid = 0.5 * (lo + hi)
        if enthalpy(comp, mid) > h:
            hi = mid
        else:
            lo = mid
    return 0.5 * (lo + hi)


def add(a: dict[str, float], b: dict[str, float], f: float = 1.0) -> dict[str, float]:
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, 0.0) + f * v
    return out


def react(comp: dict[str, float], stoich: dict[str, float], extent: float) -> dict[str, float]:
    return add(comp, stoich, extent)


def heat(stoich: dict[str, float], extent: float) -> float:
    """kW released by *extent* kmol/h of a reaction of gases (ideal-gas formation enthalpies)."""
    return -sum(v * HF_GAS[k] for k, v in stoich.items()) * extent / 3600.0


def v_ref(gas: dict[str, float]) -> float:
    """Nm3/h of the dry gas brought to 11 % O2 with air of the plant's composition (D-005)."""
    dry = sum(n for k, n in gas.items() if k != "H2O" and k in GAS_CAS)
    x_o2 = gas["O2"] / dry
    return dry * V_M * (AIR["O2"] - x_o2) / (AIR["O2"] - O2_REF)


# reactions (process/reactions.yaml), kmol per kmol of reaction
H_ORG = (ORG["H"] - ORG["Cl"] - ORG["F"]) / 2.0
O2_ORG = (2 * ORG["C"] + H_ORG + 2 * ORG["S"] - ORG["O"]) / 2.0
R = {
    "COMB_ORGF": {"ORGF": -1, "O2": -O2_ORG, "CO2": ORG["C"], "H2O": H_ORG, "N2": ORG["N"] / 2,
                  "SO2": ORG["S"], "HCL": ORG["Cl"], "HF": ORG["F"]},
    "COMB_ORGB": {"ORGB": -1, "O2": -O2_ORG, "CO2B": ORG["C"], "H2O": H_ORG, "N2": ORG["N"] / 2,
                  "SO2": ORG["S"], "HCL": ORG["Cl"], "HF": ORG["F"]},
    "COMB_CH4": {"CH4": -1, "O2": -2, "CO2": 1, "H2O": 2},
    "PIC_CO": {"CH4": -1, "O2": -1.5, "CO": 1, "H2O": 2},
    "PIC_VOC": {"CH4": -3, "O2": -1.5, "NMVOC": 1, "H2O": 3},
    "NOX": {"N2": -1, "O2": -2, "NO2": 2},
    "N2O": {"N2": -1, "O2": -0.5, "N2O": 1},
    "SNCR": {"NH3": -4, "NO2": -4, "N2": 4, "H2O": 6, "O2": 1},
    "NH3_OX": {"NH3": -4, "O2": -3, "N2": 2, "H2O": 6},
    "SLAKE": {"CAO": -1, "H2O": -1, "CAOH2": 1},
    "NEUT_HCL": {"CAOH2": -1, "HCL": -2, "CACL2": 1, "H2O": 2},
    "NEUT_SO2": {"CAOH2": -1, "SO2": -1, "O2": -0.5, "CASO4": 1, "H2O": 1},
    "NEUT_HF": {"CAOH2": -1, "HF": -2, "CAF2": 1, "H2O": 2},
}


def balance() -> dict:
    t = T_WASTE
    c_mass = WASTE * (1 - W_WATER) * C_DS
    org = c_mass / (ORG["C"] * AW["C"] / MM["ORGF"])  # kg/h of combustible matter
    waste_kg = {"H2O": WASTE * W_WATER, "ORGF": org * F_FOS, "ORGB": org * (1 - F_FOS)}
    waste_kg["ASH"] = WASTE - sum(waste_kg.values())
    waste = {k: v / MM[k] for k, v in waste_kg.items()}
    ng = {"CH4": NG_NM3 * t * RHO_CH4 / MM["CH4"]}
    nh3w_kg = NH3W * t
    nh3w = {"NH3": nh3w_kg * X_NH3 / MM["NH3"], "H2O": nh3w_kg * (1 - X_NH3) / MM["H2O"]}
    lime = {"CAO": CAO * t / MM["CAO"]}
    carbon = {"AC": AC * t / MM["AC"]}

    # first guesses
    air_kmol = 1000.0
    vref = 5600.0 * t
    spray = 150.0  # kmol/h water
    ash_up = 1000.0  # kg/h of ash carried past the grate (boiler ash, fly ash, dust)
    for _ in range(80):
        air = {k: x * air_kmol for k, x in AIR.items()}
        # furnace F101: conversions on the inlet (core's conversion step)
        n_ch4 = ng["CH4"]
        x_co = BAT["CO"] * vref * 1e-6 / MM["CO"] / n_ch4
        x_voc = 3 * (TVOC_C * vref * 1e-6 / (3 * AW["C"])) / n_ch4
        x_slip = EF_CH4 * LHV * t / 1e9 / MM["CH4"] / n_ch4
        x_comb = 1 - x_co - x_voc - x_slip
        n_n2 = air["N2"]
        x_n2o = EF_N2O * t / MM["N2O"] / n_n2
        stack_no2 = BAT["NO2"] * vref * 1e-6 / MM["NO2"]
        slip = BAT["NH3"] * vref * 1e-6 / MM["NH3"]
        x_nh3 = 1 - slip / nh3w["NH3"]
        x_sncr = SNCR_REDUCING * x_nh3
        x_nh3ox = x_nh3 - x_sncr
        raw_no2 = stack_no2 + x_sncr * nh3w["NH3"]
        x_nox = raw_no2 / 2 / n_n2
        conv = {"COMB_ORGF": 1.0, "COMB_ORGB": 1.0, "COMB_CH4": x_comb, "PIC_CO": x_co,
                "PIC_VOC": x_voc, "NOX": x_nox, "N2O": x_n2o}
        key = {"COMB_ORGF": ("ORGF", 1), "COMB_ORGB": ("ORGB", 1), "COMB_CH4": ("CH4", 1),
               "PIC_CO": ("CH4", 1), "PIC_VOC": ("CH4", 3), "NOX": ("N2", 1), "N2O": ("N2", 1)}
        feed = add(add(waste, air), ng)
        s5 = dict(feed)
        extents = {}
        for r, x in conv.items():
            k, nu = key[r]
            extents[r] = feed[k] * x / nu
            s5 = react(s5, R[r], extents[r])
        # SNCR R102
        s8 = add({k: v for k, v in s5.items() if k != "ASH"}, nh3w)
        ext_sncr = nh3w["NH3"] * x_sncr / 4
        ext_ox = nh3w["NH3"] * x_nh3ox / 4
        s8 = react(react(s8, R["SNCR"], ext_sncr), R["NH3_OX"], ext_ox)
        # the spec's mole fraction counts every component of S8, its fly and boiler ash too
        x_o2 = s8["O2"] / (sum(s8.values()) + ash_up / MM["ASH"])
        air_kmol *= 1 + 1.3 * (O2_BOILER - x_o2)
        # absorber R301 and the stack
        s11 = dict(s8)
        slurry = {"CAOH2": lime["CAO"], "H2O": spray}
        stack = {k: s11.get(k, 0.0) for k in s11}
        stack["H2O"] += spray
        vref_new = v_ref(stack)
        x_hcl = 1 - BAT["HCL"] * vref_new * 1e-6 / MM["HCL"] / s11["HCL"]
        x_so2 = 1 - BAT["SO2"] * vref_new * 1e-6 / MM["SO2"] / s11["SO2"]
        x_hf = 1 - BAT["HF"] * vref_new * 1e-6 / MM["HF"] / s11["HF"]
        s23 = add(add(s11, slurry), carbon)
        s23 = react(s23, R["NEUT_HCL"], s11["HCL"] * x_hcl / 2)
        s23 = react(s23, R["NEUT_SO2"], s11["SO2"] * x_so2)
        s23 = react(s23, R["NEUT_HF"], s11["HF"] * x_hf / 2)

        # ash: dust at its BAT-AEL, the FGC residue at the BREF midpoint, boiler ash midpoint
        dust = BAT["ASH"] * vref_new * 1e-6  # kg/h
        salts = sum(MM[k] * s23[k] for k in ("CACL2", "CASO4", "CAF2", "CAOH2", "AC"))
        fly = FGC_RESIDUE * t - salts  # kg/h of fly ash into the residue
        boiler_ash = BOILER_ASH * t
        ash_total = waste_kg["ASH"]
        bottom = ash_total - boiler_ash - fly - dust
        ash_up = ash_total - bottom

        # energy: the furnace (adiabatic), the SNCR zone, the boiler
        fuel_in = LHV * t / 3600.0  # kW
        q_ng = sum(heat(R[r], extents[r]) for r in ("COMB_CH4", "PIC_CO", "PIC_VOC"))
        q_n = heat(R["NOX"], extents["NOX"]) + heat(R["N2O"], extents["N2O"])
        q_in = fuel_in + q_ng + q_n  # kW above 298.15 K, water as vapour
        gas5 = {k: v for k, v in s5.items() if k != "ASH"}
        ash_mol = waste["ASH"]
        t5 = solve_t(add(gas5, {"ASH": ash_mol}), q_in)
        h_bottom = enthalpy({"ASH": bottom / MM["ASH"]}, T_BOTTOM_ASH)
        gas7 = add(gas5, {"ASH": (ash_total - bottom) / MM["ASH"]})
        t7 = solve_t(gas7, q_in - h_bottom)
        q_sncr = heat(R["SNCR"], ext_sncr) + heat(R["NH3_OX"], ext_ox)
        # ammonia water enters as liquid at 298.15 K: its water is evaporated, its NH3 desorbed
        # (heat of solution left out, D-006)
        q_evap = nh3w["H2O"] * HVAP_298 / 3600.0
        gas8 = add({k: v for k, v in s8.items()}, {"ASH": (ash_total - bottom) / MM["ASH"]})
        h8 = q_in - h_bottom + q_sncr - q_evap
        t8 = solve_t(gas8, h8)
        gas9 = gas8
        h9 = enthalpy(gas9, T_BOILER_EXIT)
        q_rad = RADIATION * (fuel_in + q_ng)
        q_boiler = h8 - h9 - q_rad
        # spray absorber: the gas from T_BOILER_EXIT to T_ABSORBER, the water evaporated
        gas11 = add(s11, {"ASH": (ash_total - bottom - boiler_ash) / MM["ASH"]})
        h11 = enthalpy(gas11, T_BOILER_EXIT)
        h23_dry = enthalpy(gas11, T_ABSORBER)
        per_kmol = (HVAP_298 + _CP["H2O"].T_dependent_property_integral(T0, T_ABSORBER)) / 3600.0
        spray_new = (h11 - h23_dry) / per_kmol
        done = (abs(vref_new - vref) < 1e-6 * vref and abs(spray_new - spray) < 1e-7 * spray
                and abs(O2_BOILER - x_o2) < 1e-10)
        vref, spray = vref_new, spray_new
        if done:
            break

    # water-steam cycle (IAPWS-95)
    def h_w(p_kpa: float, t_k: float) -> float:
        return PropsSI("H", "P", p_kpa * 1e3, "T", t_k, "Water") / 1000.0

    t_sat = PropsSI("T", "P", P_DH * 1e3, "Q", 0, "Water")
    h32 = PropsSI("H", "P", P_DH * 1e3, "Q", 0, "Water") / 1000.0
    s32 = PropsSI("S", "P", P_DH * 1e3, "Q", 0, "Water")
    v32 = 1.0 / PropsSI("D", "P", P_DH * 1e3, "Q", 0, "Water")
    h33s = PropsSI("H", "P", P_FEED * 1e3, "S", s32, "Water") / 1000.0
    h33 = h32 + (h33s - h32) / 0.80  # hydraulic efficiency of the pump 0.80 (ASSUMED)
    t33 = PropsSI("T", "P", P_FEED * 1e3, "H", h33 * 1e3, "Water")
    h30 = h_w(P_STEAM, T_STEAM)
    s30 = PropsSI("S", "P", P_STEAM * 1e3, "T", T_STEAM, "Water")
    h31s = PropsSI("H", "P", P_DH * 1e3, "S", s30, "Water") / 1000.0
    h31 = h30 - ETA_TURBINE * (h30 - h31s)
    t31 = PropsSI("T", "P", P_DH * 1e3, "H", h31 * 1e3, "Water")
    q31 = PropsSI("Q", "P", P_DH * 1e3, "H", h31 * 1e3, "Water")
    m_steam = q_boiler * 3600.0 / (h30 - h33)  # kg/h
    w_shaft = m_steam * (h30 - h31) / 3600.0
    p_gen = w_shaft * ETA_GENERATOR
    p_genloss = w_shaft - p_gen
    q_cond = m_steam * (h31 - h32) / 3600.0
    q_own = Q_OWN * t
    q_dh = q_cond - q_own
    p_pump = m_steam * v32 * (P_FEED - P_DH) / 3600.0 / ETA_PUMP
    # the ID fan moves the cleaned gas at the absorber's temperature
    stack_gas = {k: s23[k] for k in GAS_CAS if s23.get(k)}
    stack_gas["H2O"] = s23["H2O"]
    v_actual = sum(stack_gas.values()) * 8.314462618 * T_ABSORBER / 97.5 / 3600.0  # m3/s at 97.5 kPa
    p_fan = v_actual * DP_FAN / ETA_FAN
    e_own = E_OWN * t
    p_other = e_own - p_pump - p_fan
    p_net = p_gen - e_own
    stack_dust = {"ASH": dust / MM["ASH"]}
    t27 = solve_t(add(stack_gas, stack_dust),
                  enthalpy(add(stack_gas, stack_dust), T_ABSORBER) + p_fan * ETA_FAN)

    flue_mass = mass(stack_gas) + dust
    out = {
        "air_kmol": air_kmol, "vref": vref, "spray_kmol": spray, "conv": conv,
        "x_sncr": x_sncr, "x_nh3ox": x_nh3ox, "x_hcl": x_hcl, "x_so2": x_so2, "x_hf": x_hf,
        "bottom": bottom, "boiler_ash": boiler_ash, "fly": fly, "dust": dust, "ash_total": ash_total,
        "t5": t5, "t7": t7, "t8": t8, "t27": t27, "t31": t31, "q31": q31, "t33": t33, "t_sat": t_sat,
        "q_boiler": q_boiler, "q_rad": q_rad, "m_steam": m_steam, "p_gen": p_gen,
        "p_genloss": p_genloss, "q_cond": q_cond, "q_own": q_own, "q_dh": q_dh, "p_pump": p_pump,
        "p_fan": p_fan, "p_other": p_other, "p_net": p_net, "fuel_in": fuel_in, "q_ng": q_ng,
        "q_in": q_in, "h_bottom": h_bottom, "raw_no2": raw_no2, "s8": s8, "s11": s11, "s23": s23,
        "waste_kg": waste_kg, "flue_mass": flue_mass, "stack_gas": stack_gas, "salts": salts,
        "h9": h9, "q_evap": q_evap, "q_sncr": q_sncr, "q_n": q_n, "x_o2": x_o2,
        "h32": h32, "h33": h33,
    }
    return out


def main() -> None:
    b = balance()
    t = T_WASTE
    air_kg = b["air_kmol"] * sum(AIR[k] * MM[k] for k in AIR)
    pw = b["spray_kmol"] * MM["H2O"] + CAO * t / MM["CAO"] * MM["H2O"]  # spray water + slaking
    print(f"waste {WASTE:.0f} kg/h: " + ", ".join(f"{k} {v:.2f}" for k, v in b["waste_kg"].items()))
    print(f"air {air_kg:.1f} kg/h ({b['air_kmol']:.3f} kmol/h); O2 at the boiler inlet {b['x_o2']:.5f}")
    print(f"flue gas at 11 % O2 dry: {b['vref']:.1f} Nm3/h = {b['vref'] / t:.1f} Nm3/t")
    print(f"process water {pw:.1f} kg/h ({pw / t:.1f} kg/t), of which spray {b['spray_kmol'] * MM['H2O']:.1f}")
    print("furnace conversions: " + ", ".join(f"{k} {v:.6g}" for k, v in b["conv"].items()))
    print(f"SNCR: reducing {b['x_sncr']:.6f}, oxidised {b['x_nh3ox']:.6f}; raw NOx "
          f"{b['raw_no2'] * MM['NO2'] / b['vref'] * 1e6:.1f} mg/Nm3 (as NO2, 11 % O2)")
    for k in ("HCL", "SO2", "HF"):
        print(f"raw {k}: {b['s11'][k] * MM[k] / b['vref'] * 1e6:.1f} mg/Nm3")
    print(f"absorber conversions: HCl {b['x_hcl']:.6f}, SO2 {b['x_so2']:.6f}, HF {b['x_hf']:.6f}")
    ca_need = b["s11"]["HCL"] / 2 + b["s11"]["SO2"] + b["s11"]["HF"] / 2
    print(f"lime stoichiometric ratio (Ca per acid gases in): {CAO * t / MM['CAO'] / ca_need:.3f}")
    print(f"ash: total {b['ash_total']:.1f}, bottom {b['bottom']:.1f} ({b['bottom'] / t:.1f} kg/t), "
          f"boiler {b['boiler_ash']:.1f}, fly ash to filter {b['fly']:.2f} ({b['fly'] / t:.2f} kg/t), "
          f"stack dust {b['dust']:.4f}; salts+lime+carbon {b['salts']:.2f} kg/h")
    print(f"T5 {b['t5']:.1f} K, T7 {b['t7']:.1f} K, T8 {b['t8']:.1f} K, T27 {b['t27']:.2f} K")
    print(f"heat in {b['q_in']:.1f} kW (waste {b['fuel_in']:.1f}, gas {b['q_ng']:.1f}, N {b['q_n']:.1f}); "
          f"bottom ash {b['h_bottom']:.1f}; SNCR {b['q_sncr']:.2f}; evap {b['q_evap']:.2f}; "
          f"boiler exit gas {b['h9']:.1f}; radiation {b['q_rad']:.1f}; boiler {b['q_boiler']:.1f} kW")
    print(f"steam {b['m_steam']:.1f} kg/h ({b['m_steam'] / WASTE:.3f} kg/kg); exhaust {b['t31']:.2f} K, "
          f"quality {b['q31']:.4f}; feed water {b['t33']:.2f} K")
    print(f"generator {b['p_gen']:.1f} kW ({b['p_gen'] / t:.1f} kWh/t), loss {b['p_genloss']:.1f}; "
          f"condenser {b['q_cond']:.1f} kW ({b['q_cond'] / t:.1f} kWh/t)")
    print(f"own: heat {b['q_own']:.1f}, pump {b['p_pump']:.1f}, fan {b['p_fan']:.1f}, other {b['p_other']:.1f} kW")
    print(f"net: electricity {b['p_net']:.1f} kW ({b['p_net'] / t:.1f} kWh/t), heat {b['q_dh']:.1f} kW "
          f"({b['q_dh'] / t:.1f} kWh/t)")
    gross = (b["p_gen"] + b["q_cond"]) / b["fuel_in"]
    gross_all = (b["p_gen"] + b["q_cond"]) / (b["fuel_in"] + b["q_ng"])
    print(f"gross energy efficiency {gross:.4f} on the waste's LHV, {gross_all:.4f} with the support gas; "
          f"electricity share {b['p_gen'] / (b['p_gen'] + b['q_cond']):.4f}")
    # energy closure of the plant (kW): heat in = products + own use + losses; the feed pump's
    # hydraulic work goes into the water and leaves again with the steam
    w_hyd = b["m_steam"] * (b["h33"] - b["h32"]) / 3600.0
    e_in = b["q_in"] + b["q_sncr"] - b["q_evap"]
    out_e = (b["q_dh"] + b["q_own"] + b["p_net"] + b["p_pump"] + b["p_fan"] + b["p_other"]
             + b["p_genloss"] + b["q_rad"] + b["h_bottom"] + b["h9"] - w_hyd)
    print(f"energy closure: in {e_in:.1f} kW, out {out_e:.1f} kW, difference {e_in - out_e:.3f} kW")
    print("conversions (process/reactions.yaml): " + ", ".join(
        f"{k} {v:.9f}" for k, v in {**b["conv"], "SNCR": b["x_sncr"], "NH3_OX": b["x_nh3ox"],
                                    "NEUT_HCL": b["x_hcl"], "NEUT_SO2": b["x_so2"],
                                    "NEUT_HF": b["x_hf"]}.items()))
    ash_up = b["ash_total"] - b["bottom"]
    print(f"splits: V101 bottom ASH {b['bottom'] / b['ash_total']:.9f}; V102 boiler ASH "
          f"{b['boiler_ash'] / ash_up:.9f}; F301 residue ASH {b['fly'] / (b['fly'] + b['dust']):.9f}")
    print(f"flue gas to stack {b['flue_mass']:.1f} kg/h ({b['flue_mass'] / t:.1f} kg/t)")
    print("stack (kg/t): " + ", ".join(f"{k} {v * MM[k] / t:.6g}" for k, v in b["stack_gas"].items()))

    result: dict[str, dict] = {
        "S21": {"flow": round(pw, 2)},
        "S5": {"temperature": round(b["t5"], 2)},
        "S7": {"temperature": round(b["t7"], 2)},
        "S8": {"temperature": round(b["t8"], 2)},
        "S25": {"temperature": T_ABSORBER},
        "S27": {"temperature": round(b["t27"], 2)},
        "S30": {"flow": round(b["m_steam"], 1)},
        "S31": {"flow": round(b["m_steam"], 1), "temperature": round(b["t31"], 2)},
        "S32": {"flow": round(b["m_steam"], 1), "temperature": round(b["t_sat"], 2)},
        "S33": {"flow": round(b["m_steam"], 1), "temperature": round(b["t33"], 2)},
        "Q1": {"duty": round(b["q_boiler"], 1)},
        "Q2": {"duty": round(b["q_rad"], 1)},
        "Q3": {"duty": round(b["p_gen"], 1)},
        "Q4": {"duty": round(b["p_genloss"], 1)},
        "Q5": {"duty": round(b["q_dh"], 1)},
        "Q6": {"duty": round(b["q_own"], 1)},
        "Q7": {"duty": round(b["p_pump"], 1)},
        "Q8": {"duty": round(b["p_fan"], 1)},
        "Q9": {"duty": round(b["p_other"], 1)},
        "Q10": {"duty": round(b["p_net"], 1)},
    }
    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": {"design": result}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")
    if b["p_other"] < 0:
        raise SystemExit("the pump and the fan exceed the plant's own electricity: check D-009")


if __name__ == "__main__":
    main()
