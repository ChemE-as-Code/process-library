"""Mass and energy balance of refined sodium bicarbonate from soda ash (DESIGN.md).

What core cannot do for this plant, and this script does:

- the liquor is a concentrated Na2CO3-NaHCO3-NaCl brine that no property route of the toolchain
  covers: the crystallisation in R-201 follows from a published saturated liquor composition
  (D-004), and the purge from a chloride limit (D-005);
- the mother-liquor recycle is a tear: five unknowns (liquor to the centrifuge, purge share, soda
  ash, make-up water, carbonation extent) are solved by Newton's method and the converged recycle is
  checked by going once more round the loop;
- the heat of dissolution, carbonation and drying, and the drives (D-006, D-007).

Run: cheme run scripts/balance.py (prints the tables; writes the balance-output JSON of the
library's ADR 0027 when BALANCE_OUTPUT names a file). A failed check exits non-zero.
"""

from __future__ import annotations

import json
import math
import os
import sys
from pathlib import Path

import numpy as np

MW = {"Na2CO3": 105.988, "NaHCO3": 84.006, "NaCl": 58.440, "CO2": 44.009, "H2O": 18.015,
      "O2": 31.998, "N2": 28.014}
ATOMS = {"Na2CO3": {"Na": 2, "C": 1, "O": 3}, "NaHCO3": {"Na": 1, "H": 1, "C": 1, "O": 3},
         "NaCl": {"Na": 1, "Cl": 1}, "CO2": {"C": 1, "O": 2}, "H2O": {"H": 2, "O": 1},
         "O2": {"O": 2}, "N2": {"N": 2}}

# ---- design choices (DESIGN.md); ASSUMED unless a source is named ------------------------------
PRODUCT = 50.0e6 / 8000.0  # kg/h: 50 kt/a in 8000 h (D-002)
ASH = {"Na2CO3": 0.995, "NaCl": 0.005}  # soda-ash-1's product (D-003)
CO2_GAS = {"CO2": 0.978875, "H2O": 0.021125}  # ammonia-1's regenerator gas product:CO2V, traces left out (D-003)
LIQUOR = {"Na2CO3": 0.08, "NaHCO3": 0.12, "NaCl": 0.02}  # rest water; EP 0 005 981 A1, Example, 75 C; NaCl limit ASSUMED (D-004, D-005)
W_CARB_FEED = 0.12  # mass fraction of Na2CO3 in the solution to R-201 (EP 0 005 981 A1, Example) (D-004)
T_DISS, T_CRYST = 358.15, 348.15  # 85 and 75 C (the same example) (D-004)
P_CRYST = 156.5  # kPa(a) = 8 psig (the same example) (D-004)
CO2_USE = 0.95  # share of the CO2 fed that reacts (ASSUMED; the source claims nearly all) (D-004)
MOISTURE = 0.04  # kg water per kg wet cake (ASSUMED; US 3,870,784 A Example III: 3.1 %) (D-005)
WASH = 0.10  # kg wash water per kg of crystals (ASSUMED) (D-005)
WASH_EFFICIENCY = 0.80  # share of the liquor's salts washed from the cake liquid (ASSUMED) (D-005)
DECOMPOSED = 0.002  # share of the NaHCO3 that decomposes in D-301 (ASSUMED) (D-006)
W_PRODUCT_WATER = 0.001  # kg/kg water in the product (ASSUMED, below the 0.25 % loss on drying of E 500(ii)) (D-006)
T_CAKE, T_SOLID, T_EXH = 338.15, 333.15, 338.15  # K, cake; crystals and air leaving D-301 (ASSUMED) (D-006)
T_AIR = 403.15  # K, drying air after H-301 (ASSUMED; US 3,870,784 A blows 232 C) (D-006)
T_AMB, T_WATER, RH = 298.15, 288.15, 0.60  # ambient air, process water, relative humidity (ASSUMED)
T_CO2, P_CO2, P_BLOWER = 313.15, 110.0, 180.0  # K, kPa(a) at the limit and behind K-101 (ASSUMED) (D-007)
HEAT_LOSS = 0.05  # share of each steam duty (ASSUMED) (D-007)
CP_LIQUOR, CP_WATER = 3.5, 4.18  # kJ/(kg K); CP_LIQUOR ASSUMED
CP_ASH, CP_BICARB, CP_AIR, CP_CO2 = 1.05, 1.04, 1.01, 0.88  # kJ/(kg K), thermo 0.6.1 values, rounded
STEAM_LATENT = 2120.0  # kJ/kg at 450 kPa(a), thermo 0.6.1
# drives (D-007), all ASSUMED
CO2_RATE = 1.06  # kmol CO2 taken up per m3 of slurry and h: EP 0 005 981 A1, Example, 0.27 m3/min on 681.5 l (D-004)
LIQUOR_DENSITY = 1180.0  # kg/m3 (ASSUMED)
STIRRING = 2.0  # kW per m3 of slurry, gas-dispersing agitator
PUMP_EFF, FAN_EFF, BLOWER_EFF = 0.70, 0.65, 0.70
FEED_DP, FAN_DP = 400.0, 6.0  # kPa: P-101 through filter and lines; K-301 through heater, dryer, bag filter
LOOP_DT, LOOP_HEAD = 3.0, 10.0  # K and m in the external cooling loop of R-201
CENTRIFUGE, FINISHING = 0.010, 0.010  # kWh per kg of crystals; per kg of product
T101_DRIVE = 15.0  # kW agitator of T-101

# kJ/mol at 298.15 K: solids, water and gases from chemicals 1.5.2 (CRC, ATcT); dissolved salts from
# the CODATA ion values (Na+ -240.34, HCO3- -689.93, CO3-- -675.23), infinite dilution (D-007)
HF = {"Na2CO3": -1130.7, "NaHCO3": -950.8, "CO2g": -393.474, "H2O": -285.825, "H2Og": -241.822,
      "Na2CO3aq": 2 * -240.34 - 675.23, "NaHCO3aq": -240.34 - 689.93}
S0 = {"Na2CO3": 135.0, "NaHCO3": 101.7, "CO2g": 213.8, "H2Og": 188.8}  # J/(mol K), chemicals 1.5.2 (CRC)
R = 8.314462


def total(s: dict[str, float]) -> float:
    return sum(s.values())


def add(*streams: dict[str, float]) -> dict[str, float]:
    out: dict[str, float] = {}
    for s in streams:
        for c, v in s.items():
            out[c] = out.get(c, 0.0) + v
    return out


def scale(s: dict[str, float], f: float) -> dict[str, float]:
    return {c: v * f for c, v in s.items()}


def frac(s: dict[str, float]) -> dict[str, float]:
    t = total(s)
    return {c: v / t for c, v in s.items() if v > 1e-12 * t}


def atoms(s: dict[str, float]) -> dict[str, float]:
    out: dict[str, float] = {}
    for c, v in s.items():
        for a, k in ATOMS[c].items():
            out[a] = out.get(a, 0.0) + k * v / MW[c]
    return out


def psat_water(t: float) -> float:
    """kPa, Buck's equation."""
    c = t - 273.15
    return 0.61121 * math.exp((18.678 - c / 234.5) * c / (257.14 + c))


def hvap(t: float) -> float:
    """kJ/kg of water, linear between 2442 at 298 K and 2258 at 373 K."""
    return 2442.0 - (t - 298.15) * 184.0 / 75.0


def nahco3_limit(w_carb: float, t: float) -> float:
    """Saturation NaHCO3 mass fraction at w_carb Na2CO3, linear in both between the four end points
    EP 0 005 981 A1 states for 60 and 80 C; extrapolated to 85 C."""
    at60 = 0.08 + (0.15 - w_carb) * 0.05 / 0.13
    at80 = 0.10 + (0.15 - w_carb) * 0.06 / 0.13
    return at60 + (t - 333.15) / 20.0 * (at80 - at60)


def dissociation_product(t: float) -> float:
    """pCO2 x pH2O in kPa2 over NaHCO3 and Na2CO3: 2 NaHCO3 = Na2CO3 + CO2 + H2O, constant dH and dS."""
    dh = (HF["Na2CO3"] + HF["CO2g"] + HF["H2Og"] - 2 * HF["NaHCO3"]) * 1000.0
    ds = S0["Na2CO3"] + S0["CO2g"] + S0["H2Og"] - 2 * S0["NaHCO3"]
    return math.exp(-dh / (R * t) + ds / R) * 100.0**2


def solve() -> dict:
    w = {**LIQUOR, "H2O": 1 - sum(LIQUOR.values())}

    # ---- dryer and cake, backwards from the product
    # cake liquid: water is MOISTURE of the wet cake; its salts are the liquor's, WASH_EFFICIENCY removed
    salt = {c: (1 - WASH_EFFICIENCY) * w[c] for c in LIQUOR}
    cake_unit = {c: MOISTURE / (1 - sum(salt.values())) * v for c, v in salt.items()}
    cake_unit["H2O"] = MOISTURE
    crystals_unit = 1 - sum(cake_unit.values())
    dry_unit = {**cake_unit, "NaHCO3": cake_unit["NaHCO3"] + crystals_unit}
    lost = DECOMPOSED * dry_unit["NaHCO3"]
    n = lost / MW["NaHCO3"] / 2
    solids = {"NaHCO3": dry_unit["NaHCO3"] - lost, "Na2CO3": dry_unit["Na2CO3"] + n * MW["Na2CO3"], "NaCl": dry_unit["NaCl"]}
    prod_unit = {**solids, "H2O": W_PRODUCT_WATER / (1 - W_PRODUCT_WATER) * total(solids)}
    k = PRODUCT / total(prod_unit)
    product, cake, crystals = scale(prod_unit, k), scale(dry_unit, k), crystals_unit * k
    dryer = {"NaHCO3": -lost * k, "Na2CO3": n * k * MW["Na2CO3"], "CO2": n * k * MW["CO2"], "H2O": n * k * MW["H2O"]}
    evaporated = cake["H2O"] + dryer["H2O"] - product["H2O"]
    wash = {"H2O": WASH * crystals}

    # ---- the loop
    def loop(x: np.ndarray) -> dict:
        liquor, purge_share, ash_flow, makeup, extent = x
        ash = scale(ASH, ash_flow)
        co2_in = extent * MW["CO2"] / CO2_USE
        gas = {c: co2_in * v / CO2_GAS["CO2"] for c, v in CO2_GAS.items()}
        co2_vent = co2_in * (1 - CO2_USE)
        ps = psat_water(T_CRYST)  # the brine's lower vapour pressure is ignored
        vent = {"CO2": co2_vent, "H2O": co2_vent / MW["CO2"] * ps / (P_CRYST - ps) * MW["H2O"]}
        slurry = scale(w, liquor)
        slurry["NaHCO3"] += crystals
        filtrate = add(slurry, wash, scale(cake, -1))
        recycle, purge = scale(filtrate, 1 - purge_share), scale(filtrate, purge_share)
        feed = add(ash, recycle, {"H2O": makeup})
        made = {"Na2CO3": -extent * MW["Na2CO3"], "CO2": -extent * MW["CO2"], "H2O": -extent * MW["H2O"], "NaHCO3": 2 * extent * MW["NaHCO3"]}
        out = add(feed, gas, made, scale(vent, -1))
        return dict(ash=ash, gas=gas, vent=vent, slurry=slurry, filtrate=filtrate, recycle=recycle, purge=purge,
                    feed=feed, makeup={"H2O": makeup}, out=out, extent=extent)

    def errors(x: np.ndarray) -> np.ndarray:
        s = loop(x)
        e = [s["out"][c] - s["slurry"][c] for c in ("Na2CO3", "NaHCO3", "NaCl", "H2O")]
        return np.array([*e, s["feed"]["Na2CO3"] - W_CARB_FEED * total(s["feed"])])

    x = np.array([15.0 * PRODUCT, 0.01, 0.66 * PRODUCT, 0.2 * PRODUCT, PRODUCT / 168.0])
    iterations = 0
    while np.abs(errors(x)).max() > 1e-7 and iterations < 50:
        iterations += 1
        e0, jac = errors(x), np.zeros((5, 5))
        for j in range(5):
            d = np.zeros(5)
            d[j] = max(abs(x[j]), 1e-3) * 1e-6
            jac[:, j] = (errors(x + d) - e0) / d[j]
        x = x - np.linalg.solve(jac, e0)
    s = loop(x)
    s.update(residual=float(np.abs(errors(x)).max()), iterations=iterations, purge_share=float(x[1]), liquor=float(x[0]))
    # the tear once more round: the recycle the converged slurry gives against the recycle that made it
    again = scale(add(add(s["feed"], s["gas"], {"Na2CO3": -s["extent"] * MW["Na2CO3"], "CO2": -s["extent"] * MW["CO2"], "H2O": -s["extent"] * MW["H2O"], "NaHCO3": 2 * s["extent"] * MW["NaHCO3"]}, scale(s["vent"], -1)), wash, scale(cake, -1)), 1 - s["purge_share"])
    s["tear"] = max(abs(again[c] - s["recycle"][c]) for c in s["recycle"])
    s.update(product=product, cake=cake, crystals=crystals, wash=wash, dryer=dryer, evaporated=evaporated)
    return s


def main() -> int:
    s = solve()
    kw = 1.0 / 3600.0  # kJ/h -> kW
    mol = 1000.0 / 3600.0  # kmol/h x kJ/mol -> kW
    x = s["extent"]
    feed, slurry, recycle, product, cake = s["feed"], s["slurry"], s["recycle"], s["product"], s["cake"]

    # ---- heat, kW
    dh_diss = HF["Na2CO3aq"] - HF["Na2CO3"]
    n_ash = s["ash"]["Na2CO3"] / MW["Na2CO3"]
    q_t101 = (total(recycle) * CP_LIQUOR * (T_DISS - T_CRYST) + total(s["ash"]) * CP_ASH * (T_DISS - T_AMB)
              + total(s["makeup"]) * CP_WATER * (T_DISS - T_WATER)) * kw + n_ash * dh_diss * mol
    q_t101 *= 1 + HEAT_LOSS
    # R-201: Na2CO3(aq) + CO2(g) + H2O(l) -> 2 NaHCO3; the crystals leave solid, the rest dissolved
    n_cryst = s["crystals"] / MW["NaHCO3"]
    dh_carb = 2 * HF["NaHCO3aq"] - HF["Na2CO3aq"] - HF["CO2g"] - HF["H2O"]
    dh_cryst = HF["NaHCO3"] - HF["NaHCO3aq"]
    dh_solid = 2 * HF["NaHCO3"] - HF["Na2CO3"] - HF["CO2g"] - HF["H2O"]
    q_react = -(x * dh_carb + n_cryst * dh_cryst) * mol
    q_sens = total(feed) * CP_LIQUOR * (T_DISS - T_CRYST) * kw
    q_gas = (s["vent"]["H2O"] - s["gas"]["H2O"]) * hvap(T_CRYST) * kw
    volume = x / CO2_RATE
    p_stir = STIRRING * volume
    q_r201_wo_pump = q_react + q_sens - q_gas + p_stir
    # the loop pump's own power ends in the cooler as well
    loop_flow = q_r201_wo_pump / (CP_LIQUOR * LOOP_DT)  # kg/s
    p_loop = loop_flow * 9.81 * LOOP_HEAD / PUMP_EFF / 1000.0
    q_r201 = q_r201_wo_pump + p_loop
    # D-301: air from the heat balance
    sol = total(product)
    y_in = RH * psat_water(T_AMB) / (101.325 - RH * psat_water(T_AMB)) * MW["H2O"] / 28.965  # kg/kg dry air
    q_dry = s["evaporated"] * (hvap(T_AMB) + 1.88 * (T_EXH - 298.15) - CP_WATER * (T_CAKE - 298.15)) * kw
    q_dry += sol * CP_BICARB * (T_SOLID - T_CAKE) * kw
    dh_dec = HF["Na2CO3"] + HF["CO2g"] + HF["H2O"] - 2 * HF["NaHCO3"]
    q_dry += s["dryer"]["CO2"] / MW["CO2"] * dh_dec * mol
    q_dry *= 1 + HEAT_LOSS
    cp_moist = CP_AIR + y_in * 1.88
    dry_air = q_dry / kw / (cp_moist * (T_AIR - T_EXH))
    o2 = 0.21 * MW["O2"] / (0.21 * MW["O2"] + 0.79 * MW["N2"])
    air = {"O2": dry_air * o2, "N2": dry_air * (1 - o2), "H2O": dry_air * y_in}
    p_fan = total(air) * R * T_AMB / 28.8 / 101.325 * FAN_DP / FAN_EFF * kw
    q_h301 = dry_air * cp_moist * (T_AIR - T_AMB) * kw - p_fan
    exhaust = {**air, "CO2": s["dryer"]["CO2"], "H2O": air["H2O"] + s["evaporated"]}
    n_ex = {c: v / MW[c] for c, v in exhaust.items()}
    p_h2o, p_co2 = (101.325 * n_ex[c] / total(n_ex) for c in ("H2O", "CO2"))

    # ---- drives, kW
    kappa = 1.28
    n_gas = sum(v / MW[c] for c, v in s["gas"].items())
    t_out = T_CO2 * (1 + ((P_BLOWER / P_CO2) ** ((kappa - 1) / kappa) - 1) / BLOWER_EFF)
    p_k101 = n_gas * kappa / (kappa - 1) * R * (t_out - T_CO2) * kw
    p_p101 = total(feed) / LIQUOR_DENSITY * FEED_DP / PUMP_EFF * kw
    p_s201 = CENTRIFUGE * s["crystals"]
    p_sc = FINISHING * PRODUCT

    streams = {
        "S1": (s["ash"], T_AMB, 101.325), "S2": (s["makeup"], T_WATER, 300.0), "S3": (feed, T_DISS, 101.325),
        "S4": (feed, T_DISS, 300.0), "S5": (s["gas"], T_CO2, P_CO2), "S6": (s["gas"], t_out, P_BLOWER),
        "S7": (slurry, T_CRYST, P_CRYST), "S8": (s["vent"], T_CRYST, P_CRYST), "S9": (s["wash"], T_WATER, 300.0),
        "S10": (cake, T_CAKE, 101.325), "S11": (s["filtrate"], T_CRYST, 101.325), "S12": (s["purge"], T_CRYST, 101.325),
        "S13": (recycle, T_CRYST, 101.325), "S14": (air, T_AMB, 101.325), "S15": (air, T_AIR, 104.0),
        "S16": (product, T_SOLID, 101.325), "S17": (exhaust, T_EXH, 101.325), "S18": (product, T_SOLID, 101.325)}
    duties = {"Q1": q_t101, "Q2": q_h301, "Q3": q_r201, "P1": T101_DRIVE, "P2": p_p101, "P3": p_k101,
              "P4": p_stir + p_loop, "P5": p_s201, "P6": p_fan, "P7": p_sc}
    power = sum(v for a, v in duties.items() if a.startswith("P"))

    # ---- report
    def per(v: float) -> float:
        return v / PRODUCT

    fails: list[str] = []

    def check(name: str, ok: bool) -> None:
        print(f"  [{'ok' if ok else 'FAIL'}] {name}")
        if not ok:
            fails.append(name)

    ash, co2 = total(s["ash"]), s["gas"]["CO2"]
    st_ash, st_co2 = MW["Na2CO3"] / 2 / MW["NaHCO3"], MW["CO2"] / 2 / MW["NaHCO3"]
    print(f"product {PRODUCT:.0f} kg/h: " + ", ".join(f"{c} {v:.4%}" for c, v in frac(product).items()))
    dry_assay = product["NaHCO3"] / (total(product) - product["H2O"])
    print(f"  assay {dry_assay:.3%} on the dry basis")
    print("per kg of product:")
    print(f"  soda ash {per(ash):.4f} (Na2CO3 {per(s['ash']['Na2CO3']):.4f}, stoichiometric for pure NaHCO3 {st_ash:.4f})")
    na = {k_: atoms(v)["Na"] - atoms(v).get("Cl", 0.0) for k_, v in (("ash", s["ash"]), ("product", product), ("purge", s["purge"]))}
    print(f"  carbonate sodium: product {na['product'] / na['ash']:.4f}, purge {na['purge'] / na['ash']:.4f} of the ash's")
    print(f"  CO2 fed {per(co2):.4f} (stoichiometric {st_co2:.4f}), reacted {per(x * MW['CO2']):.4f}, vented {per(s['vent']['CO2']):.4f}, from the dryer {per(s['dryer']['CO2']):.5f}")
    print(f"  CO2-bearing gas {per(total(s['gas'])):.4f}; purge {per(total(s['purge'])):.4f}, its carbon as CO2 {per(atoms(s['purge'])['C'] * MW['CO2']):.4f}; process water {per(total(s['makeup']) + total(s['wash'])):.4f} (make-up {per(total(s['makeup'])):.4f}, wash {per(total(s['wash'])):.4f})")
    print(f"loop: {s['iterations']} Newton steps, residual {s['residual']:.1e} kg/h, tear {s['tear']:.1e} kg/h; recycle {total(recycle):.0f} kg/h ({per(total(recycle)):.2f} kg/kg), purge share {s['purge_share']:.4%}")
    print("  solution to R-201: " + ", ".join(f"{c} {v:.4f}" for c, v in frac(feed).items()))
    solids = s["crystals"] / total(slurry)
    print(f"  crystals {s['crystals']:.1f} kg/h, {solids:.2%} of the slurry (EP 0 005 981 A1: 8 parts); per kg of water in the liquor {s['crystals'] / slurry['H2O']:.4f}")
    lim75, lim85 = nahco3_limit(LIQUOR["Na2CO3"], T_CRYST), nahco3_limit(W_CARB_FEED, T_DISS)
    print(f"  NaHCO3 saturation from the patent's ranges: {lim75:.4f} at 75 C with 8 % Na2CO3 (used 0.12), {lim85:.4f} at 85 C with 12 % (fed {frac(feed)['NaHCO3']:.4f})")
    tau = volume * LIQUOR_DENSITY / total(slurry) * 60
    print(f"  R-201 {volume:.1f} m3 of slurry, {tau:.0f} min (example: 30 min)")
    print(f"heat of reaction kJ/mol CO2: solid soda ash to solid bicarbonate {dh_solid:.1f} ({-dh_solid / 2 / MW['NaHCO3'] * 1000:.0f} kJ/kg), in solution {dh_carb:.1f}; crystallisation {dh_cryst:.1f} per mol; dissolution of soda ash {dh_diss:.1f}")
    print(f"R-201 kW: reaction and crystallisation {q_react:.0f}, feed cooling {q_sens:.0f}, water to the vent {-q_gas:.0f}, agitator {p_stir:.0f}, loop pump {p_loop:.0f}; cooling water {q_r201:.0f} ({per(q_r201):.4f} kWh/kg)")
    print(f"steam: T-101 {q_t101:.0f} kW ({per(q_t101):.4f} kWh/kg), H-301 {q_h301:.0f} kW ({per(q_h301):.4f}); together {per(q_t101 + q_h301):.4f} kWh/kg, {per(q_t101 + q_h301) * 3600 / STEAM_LATENT:.3f} kg/kg")
    print(f"electricity {power:.0f} kW, {per(power):.4f} kWh/kg: " + ", ".join(f"{a} {v:.1f}" for a, v in duties.items() if a.startswith("P")) + f" (R-201 agitator {p_stir:.1f}, loop {p_loop:.1f})")
    print(f"  K-101 discharge {t_out - 273.15:.0f} C; cooling loop {loop_flow * 3.6:.0f} t/h")
    print(f"dryer: air {total(air):.0f} kg/h ({per(total(air)):.3f} kg/kg), exhaust {p_h2o / psat_water(T_EXH):.1%} saturated; water evaporated {s['evaporated']:.1f} kg/h")
    kp = dissociation_product(T_SOLID)
    need = kp / p_h2o
    rate = 1.0e5 * math.exp(-64000.0 / (R * T_SOLID))
    print(f"  dissociation at {T_SOLID - 273.15:.0f} C: pCO2 x pH2O {kp:.2f} kPa2, so {need:.3f} kPa CO2 holds the bicarbonate at the exhaust's {p_h2o:.2f} kPa of water; the exhaust has {p_co2:.3f} kPa")
    print(f"  first-order rate at 60 C {rate:.2e} 1/s (dry nitrogen): {1 - math.exp(-rate * 300):.2%} in 5 min, {1 - math.exp(-rate * 1200):.2%} in 20 min; at 70 C {1 - math.exp(-1.0e5 * math.exp(-64000.0 / (R * 343.15)) * 1200):.2%}, at 100 C {1 - math.exp(-1.0e5 * math.exp(-64000.0 / (R * 373.15)) * 1200):.1%} in 20 min; taken {DECOMPOSED:.2%} (D-006)")
    print("duties kW: " + ", ".join(f"{a} {v:.2f}" for a, v in duties.items()))
    print("checks:")
    fin = add(s["ash"], s["makeup"], s["gas"], s["wash"], air)
    fout = add(product, s["purge"], s["vent"], exhaust)
    check(f"overall mass ({total(fin):.4f} in, {total(fout):.4f} out)", abs(total(fin) - total(fout)) < 1e-6 * total(fin))
    ein, eout = atoms(fin), atoms(fout)
    for e in ("Na", "C", "Cl", "H", "O"):
        check(f"{e} overall: {ein[e]:.6f} in, {eout[e]:.6f} out kmol/h", abs(ein[e] - eout[e]) < 1e-6 * ein[e])
    check("recycle and purge converged", s["residual"] < 1e-6 and s["tear"] < 1e-6)
    check("soda ash and CO2 at or above stoichiometric", s["ash"]["Na2CO3"] / product["NaHCO3"] >= st_ash and co2 / product["NaHCO3"] >= st_co2)
    check("assay at least 99 % dry and loss on drying at most 0.25 % (E 500(ii))", dry_assay >= 0.99 and W_PRODUCT_WATER <= 0.0025)
    check("the example's saturated liquor agrees with the patent's ranges within 10 %", abs(lim75 / LIQUOR["NaHCO3"] - 1) < 0.10)
    check("the solution to R-201 is not above saturation at 85 C by more than 2 %", frac(feed)["NaHCO3"] <= 1.02 * lim85)
    check("the exhaust air is not saturated", p_h2o < 0.8 * psat_water(T_EXH))

    out = os.environ.get("BALANCE_OUTPUT")
    if out:
        design = {i: {"flow": total(v), "temperature": t, "pressure": p, "composition": frac(v)} for i, (v, t, p) in streams.items()}
        design.update({i: {"duty": v} for i, v in duties.items()})
        Path(out).write_text(json.dumps({"contract": "balance-output/1", "script": "scripts/balance.py", "cases": {"design": design}}, indent=1), encoding="utf-8")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
