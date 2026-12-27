"""Mass, element and energy balance of the furnace carbon black plant (DESIGN.md D-003 to D-012).

What core cannot do for this plant, and this script does:

- the furnace reactor R-101 is not a kinetic model. Its outlet is fixed by element balances
  (C, H, O, S, N) on a sourced tail-gas composition: the carbon in the black (the Rotterdam
  node CB1's black per oil), the ratios CO2, CH4, C2H2 and H2 to CO of the midpoints of the
  typical tail-gas ranges of the LVIC-S BREF (Table 4.8), the sulphur kept in the black
  (D-006) and a residual O2 of 0.1 vol% (ASSUMED). The air that closes the oxygen balance
  follows (D-005); the extents of the reactions of process/reactions.yaml follow from it, and
  core's conversion reactor reproduces the outlet from those extents;
- the reactor is adiabatic: its outlet temperature is found on an energy balance on ideal-gas
  enthalpies (the `thermo` and `chemicals` packages), graphite for the black (JANAF in `thermo`)
  and the oil's formation enthalpy from its lower heating value (D-004). The primary quench water
  (to 800 C), the air preheater, the oil preheater and the secondary quench (to 250 C) follow;
- the dryer's heat and the share of tail gas its furnace burns, and the tail-gas boiler's MP
  steam (D-009, D-010).

Run: cheme run scripts/balance.py (prints the tables; writes the balance-output JSON of the
library's ADR 0027 when BALANCE_OUTPUT names a file).

Left out (ASSUMED zero, D-012): the enthalpy of the potassium acetate (1.13 kg/h) and of the
sulphur kept in the black; reactor wall heat losses (the reactor is taken as adiabatic); the
water-gas shift in the quench (the composition is frozen at the primary quench); HCN, NH3, COS,
CS2 and the C2+ hydrocarbons of the tail gas (BREF Table 4.8 lists them in ppm): their carbon,
sulphur and nitrogen are carried as CO, H2S and N2.
"""

from __future__ import annotations

import json
import os
from pathlib import Path

from scipy.optimize import brentq

HOURS = 8000.0  # h/a, ASSUMED (D-002)

# ---- molar masses (kg/kmol), as process/materials.yaml
MW = {
    "OIL": 524 * 12.011 + 528 * 1.008 + 5 * 32.06 + 14.007,  # pseudo-component C524H528S5N (D-004)
    "CH4": 16.043, "C2H6": 30.069, "C3H8": 44.096, "NC4": 58.122, "CO2": 44.009, "N2": 28.014,
    "O2": 31.998, "H2O": 18.015, "CO": 28.010, "H2": 2.016, "C2H2": 26.037, "H2S": 34.081,
    "SO2": 64.064, "C": 12.011, "S": 32.06, "KAC": 98.142,
}
CAS = {"N2": "7727-37-9", "O2": "7782-44-7", "CO": "630-08-0", "CO2": "124-38-9", "H2": "1333-74-0",
       "H2O": "7732-18-5", "CH4": "74-82-8", "C2H2": "74-86-2", "C2H6": "74-84-0", "C3H8": "74-98-6",
       "NC4": "106-97-8", "H2S": "7783-06-4", "SO2": "7446-09-5"}

# ---- design basis (D-002 to D-008)
OIL_KG = 146.4e6 / HOURS        # Tan et al. 2024, node CB1, FS-CCOIL 146.4 kt/a
NG_KG = 16.8e6 / HOURS          # node CB1, FS-NG-1 16.8 kt/a
# node CB1 FS-NG-1 mass fractions; the C4 and C5 (0.0203) lumped as n-butane, N2 rounded to
# close at 1 (D-004)
NG_W = {"CH4": 0.8002, "C2H6": 0.0883, "C3H8": 0.0418, "NC4": 0.0203, "CO2": 0.0411, "N2": 0.0083}
BLACK_C_KG = 0.9121 * 90.168e6 / HOURS  # node CB1, PS-CB: carbon black (CABB) 0.9121 of 90.168 kt/a
S_KEPT = 0.35                   # share of the feed sulphur kept in the black: low end of the 35-50 % of BREF LVIC-S 4.4.2 (its high-emission case), D-006
# BREF LVIC-S Table 4.8, midpoints of the typical tail-gas ranges, vol% wet
TG_MID = {"H2": (6.6 + 14) / 2, "CO": (6.1 + 11.7) / 2, "CO2": (1.5 + 3.9) / 2,
          "CH4": (0.07 + 0.78) / 2, "C2H2": (0.03 + 0.7) / 2}
Y_O2_RESID = 0.001              # residual O2 in the reactor gas, ASSUMED (BREF Table 4.8: 0 to 1.85 vol%)
K_G_PER_M3 = 26.93              # g of potassium (K+) per m3 of oil, US 5,190,739 A Examples 20-25 (table row "gK+/m3 oil")
M_K = 39.098                    # g/mol, potassium
# dosed as potassium acetate: 26.93 g K+/m3 x 98.142/39.098 = 67.6 g KAc per m3 of oil
KAC_G_PER_M3 = K_G_PER_M3 * MW["KAC"] / M_K
OIL_RHO = 1095.0                # kg/m3 at 288.6 K, US 5,190,739 A Table 2 (Examples 41-45 oil)
KAC_SOLN_W = 0.05               # potassium acetate solution, 5 wt%, ASSUMED
OIL_LHV = 38.90e3               # kJ/kg, Channiwala-Parikh correlation on the oil's analysis (D-004)
OIL_CP = 2.0                    # kJ/(kg K), liquid oil, ASSUMED
T_AMB, T_OIL_IN, T_OIL = 288.15, 363.15, 473.15  # node CB1 FS-CCOIL 90 C; preheat to 200 C (BREF 150-250 C)
T_AIR = 923.15                  # process air preheat 650 C, ASSUMED (BREF: 500-700 C common)
P_AIR = 150.0                   # kPa(a), blower discharge, ASSUMED
ETA_BLOWER = 0.75               # ASSUMED
T_Q1 = 1073.15                  # primary quench to 800 C (BREF 500-800 C)
T_Q2 = 523.15                   # secondary quench and filter at 250 C (BREF 250-350 C; filters above 200 C)
PELLET_WATER = 0.50             # water in the wet pellets, BREF 4.2.3.1 (about 50 wt%)
T_DRY = 473.15                  # dryer product and vapour 200 C (BREF 150-250 C; node CB1 PS-CB 200 C)
W_MOIST = 0.005                 # moisture left in the product, ASSUMED
DRYER_LOSS = 0.10               # dryer shell losses, fraction of its net heat, ASSUMED
DRYER_EXCESS_AIR = 0.15         # dryer furnace, ASSUMED
T_DRYER_FLUE = 673.15           # indirect dryer: flue leaves the drum jacket at 400 C, ASSUMED
BOILER_O2 = 0.03                # boiler flue O2, mole fraction wet, ASSUMED
T_BOILER_FLUE = 448.15          # node U8-PL WS-FLUEG 175.7 C, rounded
BOILER_LOSS = 0.0               # radiation and blowdown left out (about 1 % of the fired LHV): the conversion duty of B401 is the steam export (D-010, ASSUMED)
ETA = {"CO": 0.998, "CH4": 0.998, "C2H2": 0.998, "H2": 1.0, "H2S": 0.996}  # BREF 4.3.2.3 / AP-42 6.1.2.1 (D-010)
ELEC_KWH_PER_T = 430.0          # BREF Table 4.10, plants above 75 kt/a
H_STEAM, H_BFW = 2798.4, 440.2  # kJ/kg, saturated steam at 2000 kPa(a) and water at 378.15 K (IAPWS-IF97, D-009)


def _cp_integral(c: str, t: float) -> float:
    from thermo import HeatCapacityGas
    return HeatCapacityGas(CASRN=CAS[c]).T_dependent_property_integral(298.15, t)  # J/mol


def h_gas(n: dict[str, float], t: float) -> float:
    """Ideal-gas enthalpy (formation at 298.15 K + sensible), kW for kmol/h."""
    import chemicals
    tot = 0.0
    for c, v in n.items():
        if v == 0.0:
            continue
        tot += v * (chemicals.Hfg(CAS[c]) + _cp_integral(c, t))  # kJ/h
    return tot / 3600.0


def h_graphite(kmol: float, t: float) -> float:
    from thermo import HeatCapacitySolid
    return kmol * HeatCapacitySolid(CASRN="7782-42-5").T_dependent_property_integral(298.15, t) / 3600.0


def h_water_liq(kg: float, t: float) -> float:
    return kg / MW["H2O"] * (-285830.0 + 75.3 * (t - 298.15)) / 3600.0


def h_oil(kg: float, t: float) -> float:
    n = kg / MW["OIL"]
    # formation enthalpy of the liquid oil from its LHV: OIL + 661 O2 -> 524 CO2 + 264 H2O(g) + 5 SO2 + 0.5 N2
    hf = 524 * -393474.0 + 264 * -241822.0 + 5 * -296800.0 + OIL_LHV * MW["OIL"]
    return (n * hf + kg * OIL_CP * (t - 298.15)) / 3600.0  # kJ/h -> kW


def kmol(mass: dict[str, float]) -> dict[str, float]:
    return {c: m / MW[c] for c, m in mass.items()}


def kg(n: dict[str, float]) -> dict[str, float]:
    return {c: v * MW[c] for c, v in n.items()}


def frac(m: dict[str, float]) -> dict[str, float]:
    tot = sum(m.values())
    return {c: round(v / tot, 7) for c, v in m.items() if v > 0}


def combust(gas: dict[str, float], excess: float | None = None, o2_wet: float | None = None) -> tuple[dict, dict]:
    """Burn a tail gas in air (kmol/h). Returns (air kmol, flue kmol)."""
    burnt = {c: gas.get(c, 0.0) * ETA.get(c, 1.0) for c in ("CO", "CH4", "C2H2", "H2", "H2S")}
    o2_need = 0.5 * burnt["CO"] + 2 * burnt["CH4"] + 2.5 * burnt["C2H2"] + 0.5 * burnt["H2"] + 1.5 * burnt["H2S"] - gas.get("O2", 0.0)
    flue = dict(gas)
    for c in burnt:
        flue[c] = gas.get(c, 0.0) - burnt[c]
    flue["CO2"] = gas.get("CO2", 0.0) + burnt["CO"] + burnt["CH4"] + 2 * burnt["C2H2"]
    flue["H2O"] = gas.get("H2O", 0.0) + 2 * burnt["CH4"] + burnt["C2H2"] + burnt["H2"] + burnt["H2S"]
    flue["SO2"] = gas.get("SO2", 0.0) + burnt["H2S"]
    if excess is not None:
        o2_air = o2_need * (1 + excess)
    else:
        # flue O2 / total = o2_wet; flue moles without excess = sum(flue) - O2 term
        base = sum(v for c, v in flue.items() if c != "O2") + o2_need * 0.79 / 0.21
        # (o2_air - o2_need) = o2_wet * (base + (o2_air - o2_need) + (o2_air - o2_need) * 0.79/0.21)
        x = o2_wet * base / (1 - o2_wet / 0.21)
        o2_air = o2_need + x
    air = {"O2": o2_air, "N2": o2_air * 0.79 / 0.21}
    flue["O2"] = o2_air - o2_need
    flue["N2"] = gas.get("N2", 0.0) + air["N2"]
    return air, {c: v for c, v in flue.items() if v > 1e-12}


def main() -> None:
    q: dict[str, dict] = {}
    # ---- feeds
    ng = kmol({c: w * NG_KG for c, w in NG_W.items()})
    n_oil = OIL_KG / MW["OIL"]
    kac = KAC_G_PER_M3 * OIL_KG / OIL_RHO / 1000.0  # kg/h
    kac_water = kac * (1 - KAC_SOLN_W) / KAC_SOLN_W

    # ---- reactor outlet by element balances (D-005, D-006)
    c_black = BLACK_C_KG / MW["C"]
    s_feed = 5 * n_oil
    s_kept = S_KEPT * s_feed
    c_in = 524 * n_oil + ng["CH4"] + 2 * ng["C2H6"] + 3 * ng["C3H8"] + 4 * ng["NC4"] + ng["CO2"]
    c_gas = c_in - c_black
    r = {k: TG_MID[k] / TG_MID["CO"] for k in TG_MID}
    co = c_gas / (1 + r["CO2"] + r["CH4"] + 2 * r["C2H2"])
    out = {"CO": co, "CO2": r["CO2"] * co, "CH4": r["CH4"] * co, "C2H2": r["C2H2"] * co, "H2": r["H"
           "2"] * co, "H2S": s_feed - s_kept}
    h_in = 528 * n_oil + 4 * ng["CH4"] + 6 * ng["C2H6"] + 8 * ng["C3H8"] + 10 * ng["NC4"]
    h2o_formed = (h_in - 2 * out["H2"] - 4 * out["CH4"] - 2 * out["C2H2"] - 2 * out["H2S"]) / 2
    # oxygen: 2 O2 consumed + 2 CO2(NG) = CO + 2 CO2 + H2O formed; residual O2 a share of the wet gas
    o2_used = (out["CO"] + 2 * out["CO2"] + h2o_formed - 2 * ng["CO2"]) / 2
    n2_fuel = 0.5 * n_oil + ng["N2"]

    def wet_total(o2_in: float) -> float:
        return (sum(out.values()) + h2o_formed + kac_water / MW["H2O"] + n2_fuel + o2_in * 0.79 / 0.21
                + (o2_in - o2_used))

    o2_in = brentq(lambda o: (o - o2_used) - Y_O2_RESID * wet_total(o), o2_used, 2 * o2_used)
    air = {"O2": o2_in, "N2": o2_in * 0.79 / 0.21}
    air_kg = sum(kg(air).values())
    rgas = dict(out)
    rgas["H2O"] = h2o_formed + kac_water / MW["H2O"]
    rgas["N2"] = air["N2"] + n2_fuel
    rgas["O2"] = o2_in - o2_used
    solids = {"C": c_black, "S": s_kept}

    # reaction extents for process/reactions.yaml (kmol/h)
    a = s_kept / 5
    b = c_black / 524 - a
    c = out["CO"] / 524
    d = (out["CO2"] - ng["CO2"] - ng["CH4"] - 2 * ng["C2H6"] - 3 * ng["C3H8"] - 4 * ng["NC4"]) / 524
    e = out["CH4"] / 524
    f = out["C2H2"] / 262
    o2_ng = 2 * ng["CH4"] + 3.5 * ng["C2H6"] + 5 * ng["C3H8"] + 6.5 * ng["NC4"]
    g = o2_in - rgas["O2"] - o2_ng - 262 * c - 524 * d
    conv = {"BLACK_S": a / n_oil, "BLACK": b / n_oil, "OIL_CO": c / n_oil, "OIL_CO2": d / n_oil,
            "OIL_CH4": e / n_oil, "OIL_C2H2": f / n_oil, "H2_COMB": g / o2_in}
    # closure checks: oil fully converted, hydrogen and oxygen consistent
    h2_chk = 264 * a + 259 * (b + c + d) - 789 * e - 3 * f + 0 - 2 * g + 2 * 0
    h2_chk += 0.0
    assert abs(a + b + c + d + e + f - n_oil) < 1e-9 * n_oil, "oil not fully converted"
    assert abs(h2_chk - out["H2"]) < 1e-6 * out["H2"], (h2_chk, out["H2"])
    assert abs((2 * g + 2 * ng["CH4"] + 3 * ng["C2H6"] + 4 * ng["C3H8"] + 5 * ng["NC4"]) - h2o_formed) < 1e-6 * h2o_formed

    # ---- energies
    def h_air(t: float) -> float:
        return h_gas(air, t)

    t_blow = T_AMB * (1 + ((P_AIR / 101.325) ** (0.2857) - 1) / ETA_BLOWER)
    w_blower = h_air(t_blow) - h_air(T_AMB)
    h_r_in = (h_air(T_AIR) + h_oil(OIL_KG, T_OIL) + h_gas(ng, T_AMB) + h_water_liq(kac_water, 298.15))

    def h_r_out(t: float) -> float:
        return h_gas(rgas, t) + h_graphite(c_black, t)

    t_reactor = brentq(lambda t: h_r_out(t) - h_r_in, 1000.0, 3500.0)
    # primary quench to T_Q1
    q1 = (h_r_out(T_Q1) - h_r_in) / ((h_water_liq(1.0, T_AMB)) - h_gas({"H2O": 1 / MW["H2O"]}, T_Q1))
    gas1 = dict(rgas)
    gas1["H2O"] += q1 / MW["H2O"]

    def h_g1(t: float) -> float:
        return h_gas(gas1, t) + h_graphite(c_black, t)

    q_air = h_air(T_AIR) - h_air(t_blow)
    t_after_air = brentq(lambda t: h_g1(T_Q1) - q_air - h_g1(t), 400.0, T_Q1)
    q_oil = h_oil(OIL_KG, T_OIL) - h_oil(OIL_KG, T_OIL_IN)
    t_after_oil = brentq(lambda t: h_g1(t_after_air) - q_oil - h_g1(t), 300.0, t_after_air)
    q2 = (h_g1(T_Q2) - h_g1(t_after_oil)) / (h_water_liq(1.0, T_AMB) - h_gas({"H2O": 1 / MW["H2O"]}, T_Q2))
    tg = dict(gas1)
    tg["H2O"] += q2 / MW["H2O"]
    tg_kg = kg(tg)

    # ---- pelletiser and dryer (D-008, D-009)
    black_kg = BLACK_C_KG + s_kept * MW["S"] + kac
    pel_water = black_kg * PELLET_WATER / (1 - PELLET_WATER)
    t_pel = brentq(lambda t: h_graphite(c_black, t) - h_graphite(c_black, T_Q2)
                   + h_water_liq(pel_water, t) - h_water_liq(pel_water, T_AMB), T_AMB, T_Q2)
    prod_water = black_kg * W_MOIST / (1 - W_MOIST)
    vap = pel_water - prod_water
    q_dry_net = (h_graphite(c_black, T_DRY) - h_graphite(c_black, t_pel) + h_water_liq(prod_water, T_DRY)
                 - h_water_liq(prod_water, t_pel) + h_gas({"H2O": vap / MW["H2O"]}, T_DRY) - h_water_liq(vap, t_pel))
    q_dryer = q_dry_net * (1 + DRYER_LOSS)

    def dryer_heat(phi: float) -> tuple[float, dict, dict]:
        part = {c: v * phi for c, v in tg.items()}
        air_d, flue_d = combust(part, excess=DRYER_EXCESS_AIR)
        heat = h_gas(part, T_Q2) + h_gas(air_d, T_AMB) - h_gas(flue_d, T_DRYER_FLUE)
        return heat, air_d, flue_d

    phi = brentq(lambda p: dryer_heat(p)[0] - q_dryer, 1e-4, 0.99)
    _, air_d, flue_d = dryer_heat(phi)
    tg_d = {c: v * phi for c, v in tg.items()}
    tg_b = {c: v * (1 - phi) for c, v in tg.items()}
    air_b, flue_b = combust(tg_b, o2_wet=BOILER_O2)

    def lhv(n: dict[str, float]) -> float:  # kW
        return (n.get("CO", 0) * 282.98e3 + n.get("H2", 0) * 241.83e3 + n.get("CH4", 0) * 802.6e3
                + n.get("C2H2", 0) * 1255.6e3 + n.get("H2S", 0) * 518.0e3) / 3600.0

    fired_b = lhv(tg_b)
    q_steam = h_gas(tg_b, T_Q2) + h_gas(air_b, T_AMB) - h_gas(flue_b, T_BOILER_FLUE) - BOILER_LOSS * fired_b
    steam_kg = q_steam * 3600 / (H_STEAM - H_BFW)
    stack = {c: flue_d.get(c, 0.0) + flue_b.get(c, 0.0) for c in set(flue_d) | set(flue_b)}
    stack["H2O"] += vap / MW["H2O"]
    prod_kg = black_kg + prod_water
    p_total = ELEC_KWH_PER_T * prod_kg / 1000.0
    p_other = p_total - w_blower

    t_stack = brentq(lambda t: h_gas(stack, t) - (h_gas(flue_d, T_DRYER_FLUE) + h_gas(flue_b, T_BOILER_FLUE)
                                                   + h_gas({"H2O": vap / MW["H2O"]}, T_DRY)), 300.0, 800.0)

    # ---- the values the flowsheet cites from this script (kg/h, K, kW; air as mass fractions)
    oilfeed = {"OIL": OIL_KG}
    air_w = {"N2": 0.767083, "O2": 0.232917}
    q["S4"] = {"flow": round(air_kg, 1)}
    q["S5"] = {"temperature": round(t_blow, 2)}
    q["S6"] = {"flow": round(kac + kac_water, 3)}
    q["S8"] = {"temperature": round(t_reactor, 1)}
    q["S9"] = {"flow": round(q1, 1)}
    q["S11"] = {"temperature": round(t_after_air, 2)}
    q["S12"] = {"flow": round(q2, 1)}
    q["S13"] = {"temperature": round(t_after_oil, 2)}
    q["S16"] = {"flow": round(pel_water, 1)}
    pel_kg = black_kg + pel_water
    q["S21"] = {"temperature": round(t_pel, 2), "flow": round(pel_kg, 1),
                "composition": {"C": round(BLACK_C_KG / pel_kg, 6), "S": round(s_kept * MW["S"] / pel_kg, 6),
                                "KAC": round(kac / pel_kg, 8), "H2O": round(pel_water / pel_kg, 6)}}
    q["S22"] = {"flow": round(sum(kg(air_d).values()), 1), "composition": air_w}
    q["S25"] = {"flow": round(sum(kg(air_b).values()), 1), "composition": air_w}
    q["S27"] = {"temperature": round(t_stack, 2)}
    q["Q1"] = {"duty": round(q_air, 1)}
    q["Q2"] = {"duty": round(q_oil, 1)}
    q["E1"] = {"duty": round(w_blower, 1)}
    q["E2"] = {"duty": round(p_other, 1)}
    # cross-checks, not cited: core's conversion duties of F-301 and B-401 are written by propagate
    xcheck = {"dryer_heat_kW": q_dryer, "boiler_steam_kW": q_steam, "split_to_dryer": phi,
              "dryer_vapour_share_of_pellet_water": vap / pel_water}

    # ---- report
    cb_t = prod_kg / 1000.0
    nm3 = 22.414
    tg_tot = sum(tg.values())
    print("Furnace carbon black plant, design case (DESIGN.md D-002 to D-012)")
    print(f"oil {OIL_KG:.1f} kg/h, natural gas {NG_KG:.1f} kg/h, KAc {kac:.3f} kg/h in {kac + kac_water:.2f} kg/h of solution")
    print(f"process air {air_kg:.1f} kg/h ({air_kg * HOURS / 1e6:.1f} kt/a; node CB1 FS-AIR-1 400 kt/a)")
    stoich = OIL_KG * 661 / MW["OIL"] + o2_ng
    print(f"  overall combustion {o2_in / stoich * 100:.1f} % of the stoichiometric air for oil and gas (US 5,190,739 A: 21 to 35 %)")
    print(f"black C {BLACK_C_KG:.1f} kg/h, S kept {s_kept * MW['S']:.2f} kg/h ({s_kept * MW['S'] / black_kg * 100:.2f} wt%), product {prod_kg:.1f} kg/h = {prod_kg * HOURS / 1e6:.2f} kt/a")
    print(f"  yield {BLACK_C_KG / OIL_KG:.4f} kg black C per kg oil; oil {OIL_KG / prod_kg:.3f} t/t (BREF Table 4.11: 1.55-1.80)")
    print(f"  natural gas {NG_KG / prod_kg * 1000:.1f} kg/t = {ng_nm3(ng) / cb_t:.0f} Nm3/t (BREF: 300-400 Nm3/t)")
    print(f"reactor adiabatic outlet {t_reactor:.1f} K = {t_reactor - 273.15:.0f} C (BREF: 1200-1900 C)")
    print(f"primary quench {q1:.1f} kg/h to {T_Q1} K; air preheater {q_air:.1f} kW, gas to {t_after_air:.1f} K; oil preheater {q_oil:.1f} kW, gas to {t_after_oil:.1f} K")
    print(f"secondary quench {q2:.1f} kg/h to {T_Q2} K; quench water total {q1 + q2:.1f} kg/h ({(q1 + q2) * HOURS / 1e6:.1f} kt/a; node CB1 FS-WATQ 128.2 kt/a)")
    print(f"tail gas {sum(tg_kg.values()):.1f} kg/h, {tg_tot * nm3:.0f} Nm3/h = {tg_tot * nm3 / cb_t:.0f} Nm3/t (BREF: about 10 000)")
    print("  vol% wet: " + ", ".join(f"{c} {v / tg_tot * 100:.2f}" for c, v in sorted(tg.items(), key=lambda x: -x[1])))
    print(f"  LHV {lhv(tg) * 3.6 / (tg_tot * nm3):.2f} MJ/Nm3 (BREF 1.7-3.8), {lhv(tg) * 3.6 / 1000 / cb_t:.1f} GJ/t (BREF Table 4.11: 17-38)")
    print(f"pelletiser water {pel_water:.1f} kg/h (node CB1 FS-WAT2 82.11 kt/a = {82.11e6 / HOURS:.1f}); pellets {t_pel:.1f} K")
    print(f"dryer net {q_dry_net:.1f} kW, with losses {q_dryer:.1f} kW; tail gas to the dryer furnace {phi * 100:.1f} % (BREF: 15-35 %)")
    print(f"boiler: fired {fired_b:.0f} kW LHV, steam {q_steam:.1f} kW = {steam_kg:.0f} kg/h MP steam = {steam_kg * HOURS / 1e6:.0f} kt/a (node U8-PL 550 kt/a)")
    print(f"  {q_steam * 3.6 / 1000 / cb_t:.2f} GJ steam per t of black")
    print(f"electricity {p_total:.0f} kW (blower {w_blower:.0f}, other drives {p_other:.0f})")
    so2 = stack.get("SO2", 0) * MW["SO2"]
    print(f"stack: SO2 {so2:.1f} kg/h = {so2 / cb_t:.1f} kg/t (BAT 10-50 for 0.5-1.5 % S feed); CO {stack.get('CO', 0) * MW['CO'] / cb_t:.2f} kg/t; "
          f"H2S {stack.get('H2S', 0) * MW['H2S'] / cb_t:.3f} kg/t; CO2 {stack.get('CO2', 0) * MW['CO2'] / cb_t:.0f} kg/t")
    print("conversions: " + ", ".join(f"{k} {v:.7f}" for k, v in conv.items()))
    print(f"stack {t_stack:.2f} K; cross-checks: " + ", ".join(f"{k} {v:.6f}" for k, v in xcheck.items()))
    print("cited: " + json.dumps(q))
    # element closure over the plant
    def elem(m: dict[str, float]) -> dict[str, float]:
        comp = {"OIL": {"C": 524, "H": 528, "S": 5, "N": 1}, "CH4": {"C": 1, "H": 4}, "C2H6": {"C": 2, "H": 6},
                "C3H8": {"C": 3, "H": 8}, "NC4": {"C": 4, "H": 10}, "CO2": {"C": 1, "O": 2}, "N2": {"N": 2},
                "O2": {"O": 2}, "H2O": {"H": 2, "O": 1}, "CO": {"C": 1, "O": 1}, "H2": {"H": 2},
                "C2H2": {"C": 2, "H": 2}, "H2S": {"H": 2, "S": 1}, "SO2": {"S": 1, "O": 2}, "C": {"C": 1},
                "S": {"S": 1}, "KAC": {"C": 2, "H": 3, "K": 1, "O": 2}}
        e: dict[str, float] = {}
        for c, v in m.items():
            for el, k in comp[c].items():
                e[el] = e.get(el, 0.0) + v / MW[c] * k
        return e
    ins = [oilfeed, {c: w * NG_KG for c, w in NG_W.items()}, kg(air), {"KAC": kac, "H2O": kac_water},
           {"H2O": q1 + q2 + pel_water}, kg(air_d), kg(air_b)]
    outs = [{"C": BLACK_C_KG, "S": s_kept * MW["S"], "KAC": kac, "H2O": prod_water}, kg(stack)]
    tin: dict[str, float] = {}
    tout: dict[str, float] = {}
    for m in ins:
        for k, v in elem(m).items():
            tin[k] = tin.get(k, 0) + v
    for m in outs:
        for k, v in elem(m).items():
            tout[k] = tout.get(k, 0) + v
    print("element closure (kmol/h in, out): " + ", ".join(f"{k} {tin[k]:.3f}/{tout.get(k, 0):.3f}" for k in sorted(tin)))
    print(f"mass in {sum(sum(m.values()) for m in ins):.2f}, out {sum(sum(m.values()) for m in outs):.2f} kg/h")
    out_file = os.environ.get("BALANCE_OUTPUT")
    if out_file:
        cases = {"design": q}
        Path(out_file).write_text(json.dumps({"contract": "balance-output/1", "script": "scripts/balance.py", "cases": cases}, indent=1), encoding="utf-8")


def ng_nm3(ng: dict[str, float]) -> float:
    return sum(ng.values()) * 22.414


if __name__ == "__main__":
    main()
