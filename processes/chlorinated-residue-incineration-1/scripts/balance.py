"""What core cannot calculate in the chlorinated-residue incinerator (DESIGN.md D-004 to D-010).

`cheme process propagate --fill` solves the material balance of process/flowsheet.yaml through
the conversion steps (furnace R101, furnace exit R102, caustic scrubber R201) and the component
separators (HCl absorber C101, scrubber sump V201) of process/reactions.yaml. Core has no model
of an adiabatic furnace, a waste-heat boiler, a quench to saturation or an HCl absorber's energy
balance, so this script gives:

- the combustion air (S4), solved so that the furnace gas leaves at the design temperature after
  the wall loss (D-004);
- the HCl/Cl2 split at the furnace exit from the Deacon equilibrium at that temperature (D-005);
- the conversions of the minor reactions and the scrubber that put the stack gas at the medians
  of the LVOC BREF's EDC/VCM end-of-pipe data (CO, TVOC, NOx, HCl, Cl2), iterated with the
  flue-gas volume (D-007);
- the quench water (S9) from the adiabatic saturation of the gas (D-006), the absorber water
  (S12) for 30 wt% acid and the absorber's split of water to the acid (D-006), the scrubber's
  caustic and water (S16, S17) and its sump split (D-008);
- every energy stream: the furnace wall loss, the boiler duty to MP steam, the absorber's
  cooling water, the fans' power (D-004, D-006, D-009).

Enthalpies: ideal gases relative to the elements at 298.15 K (formation enthalpies Hfg of
chemicals 1.5.2, heat capacities HeatCapacityGas of thermo 0.6.1); the liquid residue from the
liquid formation enthalpies (Hfl) and HeatCapacityLiquid; liquid water and steam IAPWS-95 via
CoolProp 8.0.0; the heat of solution of HCl at infinite dilution (Parker 1965, NSRDS-NBS 2,
-74.84 kJ/mol, an upper bound for 30 wt% acid, D-006); the Deacon equilibrium from Hfg, S0g
and the heat capacities (D-005). Single facts with the method named (library ADR 0037).

Run: cheme run scripts/balance.py (prints the table; writes the balance-output JSON of the
library's ADR 0027 when BALANCE_OUTPUT names a file).
"""

from __future__ import annotations

import json
import math
import os
from pathlib import Path

from chemicals import Hfg, Hfl, S0g
from CoolProp.CoolProp import PropsSI
from scipy.integrate import quad
from scipy.optimize import brentq
from thermo import HeatCapacityGas, HeatCapacityLiquid

T0 = 298.15
R = 8.314462618
P0 = 101.325  # kPa

# ---------------------------------------------------------------- components
AW = {"C": 12.011, "H": 1.008, "O": 15.999, "N": 14.007, "Cl": 35.45, "Ar": 39.948, "Na": 22.990}
FORMULA = {
    "TCE": {"C": 2, "H": 3, "Cl": 3}, "EDC": {"C": 2, "H": 4, "Cl": 2}, "EC": {"C": 2, "H": 5, "Cl": 1},
    "MECL": {"C": 1, "H": 3, "Cl": 1}, "TECM": {"C": 1, "Cl": 4}, "VCM": {"C": 2, "H": 3, "Cl": 1},
    "CH4": {"C": 1, "H": 4}, "N2": {"N": 2}, "O2": {"O": 2}, "AR": {"Ar": 1}, "H2O": {"H": 2, "O": 1},
    "CO2": {"C": 1, "O": 2}, "HCL": {"H": 1, "Cl": 1}, "CL2": {"Cl": 2}, "CO": {"C": 1, "O": 1},
    "NO2": {"N": 1, "O": 2}, "NMVOC": {"C": 3, "H": 6}, "NAOH": {"Na": 1, "O": 1, "H": 1},
    "NACL": {"Na": 1, "Cl": 1}, "NACLO": {"Na": 1, "Cl": 1, "O": 1},
}
MM = {k: sum(AW[e] * n for e, n in f.items()) for k, f in FORMULA.items()}
CAS = {"TCE": "79-00-5", "EDC": "107-06-2", "EC": "75-00-3", "MECL": "74-87-3", "TECM": "56-23-5",
       "VCM": "75-01-4", "CH4": "74-82-8", "N2": "7727-37-9", "O2": "7782-44-7", "AR": "7440-37-1",
       "H2O": "7732-18-5", "CO2": "124-38-9", "HCL": "7647-01-0", "CL2": "7782-50-5",
       "CO": "630-08-0", "NO2": "10102-44-0", "NMVOC": "115-07-1"}
GASES = list(CAS)
_CPG = {k: HeatCapacityGas(CASRN=c) for k, c in CAS.items()}
HFG = {k: Hfg(c) for k, c in CAS.items()}  # J/mol = kJ/kmol
S0G = {k: S0g(c) for k, c in CAS.items()}
_CPL = {k: HeatCapacityLiquid(CASRN=CAS[k]) for k in ("TCE", "EDC")}
HFL = {k: Hfl(CAS[k]) for k in ("TCE", "EDC")}
ORGANICS = ["TCE", "EDC", "EC", "MECL", "TECM", "VCM"]

# ---------------------------------------------------------------- design basis (DESIGN.md)
HOURS = 8000.0  # h/a, Tan et al. 2024 dataset basis (D-002)
# Feeds: Tan et al. (2024) 4TU dataset DOI 10.4121/2103f9fb-2030-44a9-96f3-93a46ba2d545, node CL8,
# inputs from CL5 (D-002); the mass fractions normalised to 1.
HE_KTA = 6.961
HE_W = {"TCE": 0.7842, "EDC": 0.2157}
HE_T = 313.15
LE_KTA = 18.832
LE_W = {"EDC": 0.6688, "N2": 0.1531, "EC": 0.0935, "MECL": 0.0438, "TECM": 0.0176, "VCM": 0.0149, "AR": 0.0064}
LE_T = 335.84  # 62.69 C
# combustion air, node CL8 auxiliary FS-AIR-1 (mass fractions as the node data give them)
AIR_W = {"N2": 0.752690922, "O2": 0.231264289, "AR": 0.0128471438, "H2O": 0.00274108365, "CO2": 0.000456561458}
AIR_T = 288.15
NG = 25.0  # kg/h natural gas as methane, pilot and support burner year average, ASSUMED (D-004)
T_FURNACE = 1473.15  # K, 1200 C at the furnace exit, ASSUMED 100 K above the 1100 C of IED Chapter IV / LVOC BAT 76 (D-004)
O2_STACK_DRY = 6.93  # sensitivity only: mol% O2 in the dry stack gas: node CL8 WS-OFFG (N2 0.5844, H2O 0.1957, CO2 0.1512, O2 0.0585, AR 0.0102 by mass), D-004
F_WALL = 0.02  # furnace wall loss, fraction of the heat release (LHV), ASSUMED (D-004)
P_FURNACE = 100.8  # kPa(a), slight draught, ASSUMED (D-009)
T_BOILER_OUT = 773.15  # K, gas leaving the waste-heat boiler, ASSUMED above the de novo window (D-006)
P_STEAM = 1500.0  # kPa(a) MP steam, ASSUMED (D-006)
T_BFW = 378.15  # K boiler feed water from the deaerator, ASSUMED (D-006)
T_WATER = 298.15  # K process water
P_QUENCH = 97.0  # kPa(a) at the quench outlet, ASSUMED (D-009)
T_ABS = 313.15  # K gas and acid leaving the cooled absorber, ASSUMED (D-006)
P_ABS = 93.0  # kPa(a) at the absorber top, ASSUMED (D-009)
W_ACID = 0.30  # mass fraction HCl in the product acid, ASSUMED from the node's PS-HCL (0.2989) and LVOC 25-35 % (D-006)
X_ABS = 0.999  # fraction of the HCl absorbed to the acid, ASSUMED (D-006)
DH_SOL_HCL = -74840.0  # kJ/kmol, HCl(g) to infinite dilution, Parker 1965 NSRDS-NBS 2 (D-006)
CP_ACID = 2.8  # kJ/kg K, heat capacity of the 30 wt% acid, ASSUMED (D-006, A-14)
NAOH_EXCESS = 1.10  # caustic over the stoichiometric need of the scrubber, ASSUMED (D-008)
W_SALT = 0.10  # dissolved NaCl + NaOCl + NaOH in the scrubber bleed, ASSUMED (D-008)
# stack targets, LVOC BREF (2017) Table 11.4 medians, mg/Nm3 dry at 11 % O2 (D-007)
C_STACK = {"HCL": 3.0, "CL2": 1.2, "NO2": 36.0, "CO": 1.7, "NMVOC": 0.2}  # NMVOC: TVOC as mg C
DP_FD, DP_ID, ETA_FAN = 6.0, 10.0, 0.70  # kPa, kPa, -, ASSUMED (D-009)
P_SCR = 92.0  # kPa(a) at the ID fan inlet, ASSUMED (D-009)


# ---------------------------------------------------------------- helpers
def mass(comp: dict[str, float]) -> float:
    return sum(n * MM[k] for k, n in comp.items())


def add(a: dict[str, float], b: dict[str, float], f: float = 1.0) -> dict[str, float]:
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, 0.0) + f * v
    return out


def kmol(kg_h: float, w: dict[str, float]) -> dict[str, float]:
    s = sum(w.values())
    return {k: kg_h * v / s / MM[k] for k, v in w.items()}


def elements(comp: dict[str, float]) -> dict[str, float]:
    out: dict[str, float] = {}
    for k, n in comp.items():
        for e, m in FORMULA[k].items():
            out[e] = out.get(e, 0.0) + n * m
    return out


def h_gas(comp: dict[str, float], t: float) -> float:
    """kJ/h, ideal gas, formation basis."""
    return sum(n * (HFG[k] + _CPG[k].T_dependent_property_integral(T0, t)) for k, n in comp.items() if n)


def s_gas_std(k: str, t: float) -> float:
    return S0G[k] + _CPG[k].T_dependent_property_integral_over_T(T0, t)


def h_liq_water(t: float, p_kpa: float = 101.325) -> float:
    """kJ/kmol, liquid water on the formation basis (IAPWS-95 for the sensible part)."""
    hf_l = -285830.0  # kJ/kmol, CODATA key value (Cox et al. 1989)
    dh = PropsSI("H", "T", t, "P", p_kpa * 1e3, "Water") - PropsSI("H", "T", T0, "P", p_kpa * 1e3, "Water")
    return hf_l + dh * MM["H2O"] / 1000.0


def psat_water(t: float) -> float:
    return PropsSI("P", "T", t, "Q", 0, "Water") / 1e3  # kPa


def solve_t(comp: dict[str, float], h: float, lo: float = 280.0, hi: float = 2600.0) -> float:
    return brentq(lambda t: h_gas(comp, t) - h, lo, hi, xtol=1e-6)


def react(comp: dict[str, float], stoich: dict[str, float], extent: float) -> dict[str, float]:
    return add(comp, stoich, extent)


# reactions (process/reactions.yaml)
RX = {
    "COMB_TCE": {"TCE": -1, "O2": -2, "CO2": 2, "HCL": 3},
    "COMB_EDC": {"EDC": -1, "O2": -2.5, "CO2": 2, "H2O": 1, "HCL": 2},
    "COMB_EC": {"EC": -1, "O2": -3, "CO2": 2, "H2O": 2, "HCL": 1},
    "COMB_MECL": {"MECL": -1, "O2": -1.5, "CO2": 1, "H2O": 1, "HCL": 1},
    "HYD_TECM": {"TECM": -1, "H2O": -2, "CO2": 1, "HCL": 4},
    "COMB_VCM": {"VCM": -1, "O2": -2.5, "CO2": 2, "H2O": 1, "HCL": 1},
    "COMB_CH4": {"CH4": -1, "O2": -2, "CO2": 1, "H2O": 2},
    "PIC_CO": {"CH4": -1, "O2": -1.5, "CO": 1, "H2O": 2},
    "PIC_VOC": {"CH4": -3, "O2": -1.5, "NMVOC": 1, "H2O": 3},
    "NOX": {"N2": -1, "O2": -2, "NO2": 2},
    "DEACON": {"HCL": -4, "O2": -1, "CL2": 2, "H2O": 2},
    "NEUT_HCL": {"HCL": -1, "NAOH": -1, "NACL": 1, "H2O": 1},
    "NEUT_CL2": {"CL2": -1, "NAOH": -2, "NACL": 1, "NACLO": 1, "H2O": 1},
}
for _id, _st in RX.items():  # every reaction balances its elements
    _e = elements({k: v for k, v in _st.items()})
    assert all(abs(v) < 1e-9 for v in _e.values()), (_id, _e)


def deacon_k(t: float) -> float:
    st = RX["DEACON"]
    dh = sum(n * (HFG[k] + _CPG[k].T_dependent_property_integral(T0, t)) for k, n in st.items())
    ds = sum(n * s_gas_std(k, t) for k, n in st.items())
    return math.exp(-(dh - t * ds) / (R * t))


def deacon_extent(gas: dict[str, float], t: float, p_kpa: float) -> float:
    """Extent (kmol/h) of 4 HCl + O2 = 2 Cl2 + 2 H2O at equilibrium (ideal gas)."""
    k = deacon_k(t)

    def f(x: float) -> float:
        g = react(gas, RX["DEACON"], x)
        n = sum(g.values())
        y = {c: g[c] / n for c in ("HCL", "O2", "CL2", "H2O")}
        return math.log(y["CL2"] ** 2 * y["H2O"] ** 2) - math.log(y["HCL"] ** 4 * y["O2"] * k * p_kpa / P0)

    return brentq(f, 1e-12, 0.5 * min(gas["HCL"] / 4, gas["O2"]), xtol=1e-14)


def fd_power(air: dict[str, float]) -> float:
    """kW of the forced-draught fan: volume at the intake (AIR_T, 102 kPa) x pressure rise / efficiency."""
    v_air = sum(air.values()) * 8.314462618 * AIR_T / 102.0 / 3600.0  # m3/s
    return v_air * DP_FD / ETA_FAN


def v_ref(gas: dict[str, float]) -> float:
    """Nm3/h of the gas, dry, at 11 % O2 (273.15 K, 101.325 kPa)."""
    dry = {k: v for k, v in gas.items() if k != "H2O"}
    n_dry = sum(dry.values())
    o2 = 100.0 * gas.get("O2", 0.0) / n_dry
    return n_dry * 22.414 * (21.0 - o2) / (21.0 - 11.0)


# ---------------------------------------------------------------- the balance
def balance(mode: str = "T") -> dict:
    he = kmol(HE_KTA * 1e6 / HOURS, HE_W)
    le = kmol(LE_KTA * 1e6 / HOURS, LE_W)
    ng = {"CH4": NG / MM["CH4"]}
    m_he, m_le = mass(he), mass(le)
    h_he = sum(n * (HFL[k] + quad(lambda t, k=k: _CPL[k].T_dependent_property(t), T0, HE_T)[0]) for k, n in he.items())
    h_le = h_gas(le, LE_T)
    h_ng = h_gas(ng, T0)
    fuel = add(add(he, le), ng)
    # heat release (LHV) of the residues and the gas: all C to CO2, H to HCl first, the rest to H2O(g)
    burnt = dict(fuel)
    for rid, key in (("COMB_TCE", "TCE"), ("COMB_EDC", "EDC"), ("COMB_EC", "EC"), ("COMB_MECL", "MECL"),
                     ("HYD_TECM", "TECM"), ("COMB_VCM", "VCM"), ("COMB_CH4", "CH4")):
        burnt = react(burnt, RX[rid], fuel.get(key, 0.0))
    lhv = h_he + h_le + h_ng - h_gas({k: v for k, v in burnt.items() if k not in ("N2", "AR")}, T0) \
        - h_gas({k: burnt[k] for k in ("N2", "AR") if k in burnt}, T0)  # kJ/h
    lhv_res = lhv - NG / MM["CH4"] * 802300.0  # informative split (CH4 LHV 802.3 MJ/kmol)
    air_n = {k: v / MM[k] for k, v in AIR_W.items()}  # kmol per kg of air
    s_air = sum(AIR_W.values())
    air_unit = {k: v / s_air for k, v in air_n.items()}

    conv = {"PIC_CO": 0.0, "PIC_VOC": 0.0, "NOX": 0.0}
    x_hcl = x_cl2 = 0.9
    for _ in range(30):
        def burn(m_air: float) -> tuple[dict, dict]:
            air = {k: v * m_air for k, v in air_unit.items()}
            g = add(fuel, air)
            ch4 = g["CH4"]
            for rid, key in (("COMB_TCE", "TCE"), ("COMB_EDC", "EDC"), ("COMB_EC", "EC"),
                             ("COMB_MECL", "MECL"), ("HYD_TECM", "TECM"), ("COMB_VCM", "VCM")):
                g = react(g, RX[rid], g[key])
            x_ch4 = 1.0 - conv["PIC_CO"] - conv["PIC_VOC"]
            g = react(g, RX["COMB_CH4"], ch4 * x_ch4)
            g = react(g, RX["PIC_CO"], ch4 * conv["PIC_CO"])
            g = react(g, RX["PIC_VOC"], ch4 * conv["PIC_VOC"] / 3.0)
            g = react(g, RX["NOX"], g["N2"] * conv["NOX"])
            return air, g

        def o2_dry(m_air: float) -> float:
            # O2 in the dry gas without HCl and Cl2 (the stack's basis), before the Deacon reaction;
            # the Deacon O2 is added back below by the outer iteration
            air, g = burn(m_air)
            g = react(g, RX["DEACON"], xi_guess)
            dry = sum(v for k, v in g.items() if k not in ("H2O", "HCL", "CL2"))
            return 100.0 * g["O2"] / dry - O2_STACK_DRY

        if mode == "T":
            def t_res(m_air: float) -> float:
                air, g101 = burn(m_air)
                xi = deacon_extent(g101, T_FURNACE, P_FURNACE)
                g102 = react(g101, RX["DEACON"], xi)
                h_in = h_he + h_le + h_ng + h_gas(air, AIR_T) + 3600.0 * fd_power(air)
                return h_gas(g102, T_FURNACE) - (h_in - F_WALL * lhv)

            m_air = brentq(t_res, 11000.0, 80000.0, xtol=1e-7)
            air, g101 = burn(m_air)
            t_f = T_FURNACE
            xi = deacon_extent(g101, t_f, P_FURNACE)
            g102 = react(g101, RX["DEACON"], xi)
        else:  # sensitivity: the air set by the node's stack O2, the temperature calculated
            xi_guess = 0.0
            for _j in range(50):
                m_air = brentq(o2_dry, 11000.0, 80000.0, xtol=1e-7)
                air, g101 = burn(m_air)
                h_in = h_he + h_le + h_ng + h_gas(air, AIR_T) + 3600.0 * fd_power(air)
                t_f = 1400.0
                for _i in range(50):
                    xi = deacon_extent(g101, t_f, P_FURNACE)
                    g102 = react(g101, RX["DEACON"], xi)
                    t_new = solve_t(g102, h_in - F_WALL * lhv, 800.0, 2600.0)
                    if abs(t_new - t_f) < 1e-7:
                        break
                    t_f = t_new
                if abs(xi - xi_guess) < 1e-12:
                    break
                xi_guess = xi
        p_fd = fd_power(air)
        h_air = h_gas(air, AIR_T) + 3600.0 * p_fd  # the air after the FD fan
        t5 = solve_t(air, h_air, 250.0, 400.0)
        h_in = h_he + h_le + h_ng + h_air
        t6 = solve_t(g101, h_in - F_WALL * lhv, 800.0, 2600.0)  # before the Deacon reaction
        # NOX written against N2 at the furnace inlet (fraction of its N2)
        n2_in = air["N2"] + le["N2"]
        # boiler, quench, absorber, scrubber
        q_wall = F_WALL * lhv
        h102 = h_gas(g102, t_f)
        h_boil = h_gas(g102, T_BOILER_OUT)
        q_boiler = (h102 - h_boil) / 3600.0  # kW to MP steam
        # quench: adiabatic saturation with water at T_WATER
        hw = h_liq_water(T_WATER)

        def q_res(t: float) -> float:
            dry = sum(v for k, v in g102.items() if k != "H2O")
            n_w = dry * psat_water(t) / (P_QUENCH - psat_water(t))  # water vapour at saturation
            w = n_w - g102["H2O"]
            return h_gas(add(g102, {"H2O": w}), t) - (h_boil + w * hw)

        t_q = brentq(q_res, 320.0, 365.0, xtol=1e-6)
        dry = sum(v for k, v in g102.items() if k != "H2O")
        w_q = dry * psat_water(t_q) / (P_QUENCH - psat_water(t_q)) - g102["H2O"]
        g_q = add(g102, {"H2O": w_q})
        # absorber
        hcl_abs = X_ABS * g_q["HCL"]
        m_acid_hcl = hcl_abs * MM["HCL"]
        m_acid = m_acid_hcl / W_ACID
        n_w_acid = (m_acid - m_acid_hcl) / MM["H2O"]
        gas_out = {k: v for k, v in g_q.items()}
        gas_out["HCL"] = g_q["HCL"] - hcl_abs
        dry_out = sum(v for k, v in gas_out.items() if k != "H2O")
        n_w_gas = dry_out * psat_water(T_ABS) / (P_ABS - psat_water(T_ABS))
        gas_out["H2O"] = n_w_gas
        w_abs = n_w_acid + n_w_gas - g_q["H2O"]  # kmol/h of water fed to the absorber
        split_w = n_w_acid / (g_q["H2O"] + w_abs)
        # absorber cooling duty: gas in + water in = gas out + acid (HCl dissolved, water liquid)
        # the acid at T0 (HCl dissolved, water liquid), then one sensible term for the whole acid
        # (HCl and water) from T0 to T_ABS with the acid's cp; the water is taken at T0 so that its
        # sensible heat is not counted twice (review of #1486)
        h_acid = hcl_abs * (HFG["HCL"] + DH_SOL_HCL) + n_w_acid * h_liq_water(T0)
        h_acid += m_acid * CP_ACID * (T_ABS - T0)
        q_abs = (h_gas(g_q, t_q) + w_abs * hw - h_gas(gas_out, T_ABS) - h_acid) / 3600.0
        # scrubber (isothermal at T_ABS; the gas's water unchanged)
        v11 = v_ref(gas_out)
        hcl_stack = C_STACK["HCL"] * v11 * 1e-6 / MM["HCL"]
        cl2_stack = C_STACK["CL2"] * v11 * 1e-6 / MM["CL2"]
        x_hcl_new = 1.0 - hcl_stack / gas_out["HCL"]
        x_cl2_new = 1.0 - cl2_stack / gas_out["CL2"]
        # minor furnace conversions to the stack targets (mass at the stack = mass at the furnace)
        no2 = C_STACK["NO2"] * v11 * 1e-6 / MM["NO2"]
        co = C_STACK["CO"] * v11 * 1e-6 / MM["CO"]
        voc = C_STACK["NMVOC"] * v11 * 1e-6 / (3 * AW["C"])  # kmol C3H6 from mg C
        new = {"NOX": no2 / 2.0 / n2_in, "PIC_CO": co / ng["CH4"], "PIC_VOC": 3 * voc / ng["CH4"]}
        delta = max(abs(new[k] - conv[k]) for k in new) + abs(x_hcl_new - x_hcl) + abs(x_cl2_new - x_cl2)
        conv, x_hcl, x_cl2 = new, x_hcl_new, x_cl2_new
        if delta < 1e-13:
            break
    # scrubber
    e_hcl = x_hcl * gas_out["HCL"]
    e_cl2 = x_cl2 * gas_out["CL2"]
    naoh = NAOH_EXCESS * (e_hcl + 2 * e_cl2)
    caustic_kg = naoh * MM["NAOH"] / 0.5  # 50 wt% solution
    caustic_w = caustic_kg * 0.5 / MM["H2O"]
    liq = {"NAOH": naoh, "H2O": caustic_w}
    liq = react(liq, RX["NEUT_HCL"], 0.0)
    g_s = add(gas_out, liq)
    g_s = react(g_s, RX["NEUT_HCL"], e_hcl)
    g_s = react(g_s, RX["NEUT_CL2"], e_cl2)
    salts = g_s["NACL"] * MM["NACL"] + g_s["NACLO"] * MM["NACLO"] + g_s["NAOH"] * MM["NAOH"]
    bleed_kg = salts / W_SALT
    n_w_bleed = (bleed_kg - salts) / MM["H2O"]
    w_scr = n_w_bleed - (g_s["H2O"] - gas_out["H2O"])  # make-up water, kmol/h
    g_s = add(g_s, {"H2O": w_scr})
    split_bleed = n_w_bleed / g_s["H2O"]
    stack = {k: v for k, v in g_s.items() if k not in ("NAOH", "NACL", "NACLO")}
    stack["H2O"] = g_s["H2O"] - n_w_bleed
    # ID fan
    n_st = sum(stack.values())
    v_id = n_st * 8.314462618 * T_ABS / P_SCR / 3600.0  # m3/s at the fan inlet
    p_id = v_id * DP_ID / ETA_FAN
    # steam raised
    h_v = PropsSI("H", "P", P_STEAM * 1e3, "Q", 1, "Water")
    h_f = PropsSI("H", "T", T_BFW, "P", P_STEAM * 1e3, "Water")
    m_steam = q_boiler * 1000.0 / (h_v - h_f) * 3600.0  # kg/h
    t_sat = PropsSI("T", "P", P_STEAM * 1e3, "Q", 1, "Water")
    return dict(he=he, le=le, ng=ng, air=air, m_air=m_air, g102=g102, xi=xi, lhv=lhv, lhv_res=lhv_res,
                q_wall=q_wall / 3600.0, q_boiler=q_boiler, t_q=t_q, w_q=w_q, g_q=g_q, m_acid=m_acid,
                hcl_abs=hcl_abs, w_abs=w_abs, split_w=split_w, q_abs=q_abs, gas_out=gas_out,
                conv=conv, x_hcl=x_hcl, x_cl2=x_cl2, caustic_kg=caustic_kg, w_scr=w_scr,
                split_bleed=split_bleed, bleed_kg=bleed_kg, g_s=g_s, stack=stack, p_fd=p_fd, p_id=p_id,
                m_steam=m_steam, t_sat=t_sat, t5=t5, t6=t6, g101=g101, v_ref=v_ref(stack), k_deacon=deacon_k(t_f), t_f=t_f,
                h_in=h_in / 3600.0, m_he=m_he, m_le=m_le, n2_in=n2_in)


def fmt(comp: dict[str, float]) -> str:
    m = mass(comp)
    return ", ".join(f"{k} {v * MM[k] / m:.6g}" for k, v in comp.items() if v > 0)


def main() -> None:
    b = balance()
    res = b["m_he"] + b["m_le"]
    print(f"residue {res:.2f} kg/h (heavy ends {b['m_he']:.2f}, light ends {b['m_le']:.2f}); LHV in {b['lhv'] / 3600:.1f} kW "
          f"(residues {b['lhv_res'] / 3600:.1f} kW, {b['lhv_res'] / res / 1000:.3f} MJ/kg)")
    print(f"furnace exit {b['t_f']:.2f} K ({b['t_f'] - 273.15:.1f} C)")
    print(f"air {b['m_air']:.2f} kg/h ({b['m_air'] / res:.3f} kg/kg); Deacon K {b['k_deacon']:.5g}, extent {b['xi']:.5f} kmol/h")
    g = b["g102"]
    ng = sum(g.values())
    dry = ng - g["H2O"]
    print(f"furnace gas {mass(g):.2f} kg/h, O2 {100 * g['O2'] / ng:.3f} mol% wet, {100 * g['O2'] / dry:.3f} % dry; "
          f"HCl {100 * g['HCL'] / ng:.3f} mol%, Cl2 {100 * g['CL2'] / ng:.4f} mol% ({2 * g['CL2'] / (g['HCL'] + 2 * g['CL2']) * 100:.3f} % of the Cl)")
    print(f"wall loss {b['q_wall']:.1f} kW; boiler {b['q_boiler']:.1f} kW, steam {b['m_steam']:.1f} kg/h "
          f"({b['m_steam'] / res:.3f} kg/kg) at {P_STEAM} kPa(a), {b['t_sat']:.2f} K")
    print(f"quench: water {b['w_q'] * MM['H2O']:.2f} kg/h, outlet {b['t_q']:.2f} K")
    print(f"absorber: water {b['w_abs'] * MM['H2O']:.2f} kg/h, acid {b['m_acid']:.2f} kg/h ({b['m_acid'] / res:.4f} kg/kg), "
          f"split of H2O to acid {b['split_w']:.9f}, cooling {b['q_abs']:.1f} kW")
    print(f"scrubber: caustic 50 wt% {b['caustic_kg']:.3f} kg/h, water {b['w_scr'] * MM['H2O']:.3f} kg/h, bleed {b['bleed_kg']:.3f} kg/h, "
          f"x_HCl {b['x_hcl']:.9f}, x_Cl2 {b['x_cl2']:.9f}, sump H2O split {b['split_bleed']:.9f}")
    print(f"conversions: " + ", ".join(f"{k} {v:.9g}" for k, v in b["conv"].items())
          + f", COMB_CH4 {1 - b['conv']['PIC_CO'] - b['conv']['PIC_VOC']:.9f}, DEACON {4 * b['xi'] / b['g101']['HCL']:.9f}")
    print(f"temperatures: S5 {b['t5']:.2f} K, S6 {b['t6']:.2f} K, S10 {b['t_q']:.2f} K")
    print(f"stack {mass(b['stack']):.2f} kg/h, {b['v_ref']:.1f} Nm3/h dry at 11 % O2; " + fmt(b["stack"]))
    print(f"fans: FD {b['p_fd']:.2f} kW, ID {b['p_id']:.2f} kW")
    s_ = balance("O2")
    print(f"sensitivity (D-004): air at the node's stack O2 {O2_STACK_DRY} % dry: {s_['m_air']:.0f} kg/h, furnace exit "
          f"{s_['t_f']:.1f} K, steam {s_['m_steam']:.0f} kg/h, acid {s_['m_acid']:.0f} kg/h, Cl2 at the furnace exit "
          f"{2 * s_['g102']['CL2'] / (s_['g102']['HCL'] + 2 * s_['g102']['CL2']) * 100:.2f} % of the Cl")
    # element closure of the plant
    feeds = add(add(add(b["he"], b["le"]), b["ng"]), b["air"])
    feeds = add(feeds, {"H2O": b["w_q"] + b["w_abs"] + b["w_scr"] + b["caustic_kg"] * 0.5 / MM["H2O"],
                        "NAOH": b["caustic_kg"] * 0.5 / MM["NAOH"]})
    acid = {"HCL": b["hcl_abs"], "H2O": (b["m_acid"] - b["hcl_abs"] * MM["HCL"]) / MM["H2O"]}
    bleed = {k: b["g_s"][k] for k in ("NAOH", "NACL", "NACLO")}
    bleed["H2O"] = b["g_s"]["H2O"] * b["split_bleed"]
    outs = add(add(b["stack"], acid), bleed)
    ei, eo = elements(feeds), elements(outs)
    print("element closure (kg/h in - out): " + ", ".join(f"{e} {(ei[e] - eo.get(e, 0)) * AW[e]:.2e}" for e in ei))
    print(f"mass: in {mass(feeds):.3f}, out {mass(outs):.3f} kg/h")

    result = {
        "S4": {"flow": round(b["m_air"], 2)},
        "S5": {"temperature": round(b["t5"], 2)},
        "S6": {"temperature": round(b["t6"], 2)},
        "S10": {"temperature": round(b["t_q"], 2)},
        "S9": {"flow": round(b["w_q"] * MM["H2O"], 2)},
        "S12": {"flow": round(b["w_abs"] * MM["H2O"], 2)},
        "S16": {"flow": round(b["caustic_kg"], 3)},
        "S17": {"flow": round(b["w_scr"] * MM["H2O"], 3)},
        "Q1": {"duty": round(b["q_wall"], 1)},
        "Q2": {"duty": round(b["q_boiler"], 1)},
        "Q3": {"duty": round(b["q_abs"], 1)},
        "Q4": {"duty": round(b["p_fd"], 2)},
        "Q5": {"duty": round(b["p_id"], 2)},
    }
    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}", "cases": {"design": result}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
