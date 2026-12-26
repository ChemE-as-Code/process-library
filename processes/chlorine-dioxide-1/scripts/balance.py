"""Mass, energy and partial-pressure balance of the methanol-based ClO2 generator (DESIGN.md).

What core cannot do for this plant, and this script does:

- the generator R-201 is a reactor, an evaporator and a crystalliser in one vessel, with about
  9 N sulfuric acid, sodium chlorate and dissolved sodium sesquisulfate: an electrolyte that no
  property route of this toolchain covers. Its flows follow here from the chlorate and methanol
  consumptions of the BREF, the measured CO2/formic acid ratio of a patent run and the
  stoichiometry (D-004, D-005); the mother-liquor recycle of the salt filter F-201 is a tear,
  solved by direct substitution and printed with its closure;
- the energy of the generator and of the coolers (D-007);
- the ClO2 partial pressure along the gas line against the screening value for decomposition and
  against the equilibrium over the 10 g/kg product (D-006), with the stages of the absorber;
- what happens to it when the gas is cooled too far and loses its water vapour (D-011);
- the water that condenses in the vacuum pump K-301, and the saturation of every gas stream (D-012).

Run: cheme run scripts/balance.py (prints the tables; writes the balance-output JSON of the
library's ADR 0027 when BALANCE_OUTPUT names a file). A failed check exits non-zero.
"""

from __future__ import annotations

import json
import math
import os
import sys
from pathlib import Path

MW = {"NaClO3": 106.437, "NaCl": 58.440, "CH3OH": 32.042, "H2SO4": 98.072, "ClO2": 67.448,
      "Cl2": 70.900, "HCOOH": 46.025, "CO2": 44.009, "H2O": 18.015, "SESQ": 262.090,
      "O2": 31.998, "N2": 28.014}
ATOMS = {"NaClO3": {"Na": 1, "Cl": 1, "O": 3}, "NaCl": {"Na": 1, "Cl": 1}, "CH3OH": {"C": 1, "H": 4, "O": 1},
         "H2SO4": {"H": 2, "S": 1, "O": 4}, "ClO2": {"Cl": 1, "O": 2}, "Cl2": {"Cl": 2},
         "HCOOH": {"C": 1, "H": 2, "O": 2}, "CO2": {"C": 1, "O": 2}, "H2O": {"H": 2, "O": 1},
         "SESQ": {"Na": 3, "H": 1, "S": 2, "O": 8}, "O2": {"O": 2}, "N2": {"N": 2}}
R1 = {"NaClO3": -12, "CH3OH": -3, "H2SO4": -8, "ClO2": 12, "SESQ": 4, "HCOOH": 3, "H2O": 9}
R2 = {"NaClO3": -6, "CH3OH": -1, "H2SO4": -4, "ClO2": 6, "SESQ": 2, "CO2": 1, "H2O": 5}
R3 = {"NaClO3": -12, "CH3OH": -15, "H2SO4": -8, "Cl2": 6, "SESQ": 4, "HCOOH": 15, "H2O": 21}
R4 = {"NaClO3": -1, "NaCl": -5, "H2SO4": -4, "Cl2": 3, "SESQ": 2, "H2O": 3}

# ---- design choices (DESIGN.md); ASSUMED unless a source is named ------------------------------
CLO2 = 1000.0 / 24.0 * 10.0  # kg/h ClO2 in the product: kraft-pulp-1, 1000 ADt/d at 10 kg/ADt (D-002)
W_PRODUCT = 0.010  # kg ClO2 per kg of solution (kraft-pulp-1 S14; US 4,473,540 A, about 10 g/L) (D-002)
CHLORATE = 1.65  # kg NaClO3 (100 %) per kg ClO2 (BREF 2015 Table 3.2, methanol vacuum process) (D-004)
METHANOL = 0.17  # kg CH3OH per kg ClO2 (the same) (D-005)
CO2_PER_HCOOH = 0.32  # mol/mol; US 4,770,868 A Example 1 gives 0.32, its basis read as molar (D-005)
CRYSTAL = {"NaClO3": 0.996, "NaCl": 0.0028, "H2O": 0.0012}  # sodium-chlorate-1's dried product (D-003)
ACID = {"H2SO4": 0.985, "H2O": 0.015}  # sulfuric-acid-1's product (D-003)
W_CHLORATE_SOL = 0.42  # wt fraction NaClO3 of the feed solution, about 5.2 M (US 4,473,540 A: 5 to 7 M) (D-003)
W_METHANOL_SOL = 0.50  # wt fraction, methanol fed diluted (US 4,473,540 A: 50 % w/w) (D-003)
LIQUOR_DENSITY = 1550.0  # kg/m3 of the generator liquor (ASSUMED, no source read)
N_ACID, M_CHLORATE = 9.3, 1.1  # total acid normality, chlorate molarity (US 4,081,520 A run 3) (D-004)
W_SESQ_LIQUOR = 0.10  # dissolved sesquisulfate, wt fraction (ASSUMED)
SOLIDS = 0.20  # crystals in the slurry to F-201, wt fraction (ASSUMED)
CAKE_LIQUID = 0.10  # kg liquid per kg dry cake (ASSUMED)
WASH = 0.50  # kg wash water per kg dry cake (ASSUMED)
WASH_EFFICIENCY = 0.90  # share of the liquor's solutes displaced from the cake's liquid (ASSUMED)
T_GEN, P_GEN = 347.15, 18.0  # 74 C at 135 mmHg (US 4,081,520 A run 3) (D-004)
T_COND, P_COND = 303.15, 16.5  # E-301 outlet 30 C (US 4,473,540 A); pressure ASSUMED (D-006)
P_CLO2_COND = 8.5  # kPa, target ClO2 partial pressure behind E-301, set by the air bleed (D-006)
P_LIMIT = 10.13  # kPa = 76 mmHg (US 6,436,345 B1: explosively unstable above it); a screening value (D-011)
Y_LIMIT_AIR = 0.10  # volume fraction in air (the same sentence); applied near atmospheric pressure only (D-011)
T_CW = 298.15  # K, cooling water supply of the design basis (ASSUMED, D-007)
P_LIMIT_2 = 12.0  # kPa = 90 mmHg (US 4,465,658 A: kept below) (D-006)
T_ABS_WATER = 278.15  # K, chilled absorption water (US 4,473,540 A: preferably 3 to 10 C) (D-006)
T_FRESH = 288.15  # K, process water (kraft-pulp-1 S19)
T_AMB = 298.15
T_SOLUTION = 313.15  # K, chlorate solution leaving T-101 (ASSUMED)
T_CAKE = 333.15  # K, cake and filtrate (ASSUMED)
P_TAIL, P_DISCH = 14.5, 105.0  # kPa(a), C-301 overhead and K-301 discharge (ASSUMED)
P_PRODUCT = 300.0  # kPa(a), kraft-pulp-1 S14
ABS_CLO2, ABS_CL2 = 0.995, 0.90  # recovery in C-301 of what its gas feed holds (ASSUMED)
SCR_CLO2, SCR_CL2 = 0.98, 0.90  # recovery in the tail-gas scrubber C-302 (ASSUMED)
SCRUB_SHARE = 0.10  # share of the chilled water that passes C-302 first (ASSUMED)
HEAT_LOSS = 0.03  # share of the generator's duty (ASSUMED)
PUMP_EFF, VAC_EFF = 0.65, 0.35  # pump; liquid-ring vacuum pump, isothermal (ASSUMED)
CIRC_DT, CIRC_HEAD = 8.0, 5.0  # K temperature rise in E-201, m head of the circulation pump (ASSUMED)
DRIVES = 20.0  # kW, filter drum and its vacuum, agitators, dosing pumps, vent fan (ASSUMED)
H298 = 1.0e-2  # mol/(m3 Pa), Henry solubility of ClO2 at 298.15 K (Burkholder et al. 2019 in Sander 2023)
H_SLOPE = 3500.0  # K, its temperature dependence d ln H / d(1/T) (the same)

# kJ/mol at 298.15 K, chemicals 1.5.2 (CRC, ATcT); SESQ as NaHSO4(s) + Na2SO4(s), the heat of
# forming the double salt left out (ASSUMED)
HF = {"NaClO3": -365.8, "NaCl": -411.2, "CH3OH": -238.4, "H2SO4": -814.0, "H2O": -285.825,
      "SESQ": -1125.5 - 1387.1, "ClO2g": 102.5, "Cl2g": 0.0, "HCOOHg": -378.7, "CO2g": -393.474,
      "H2Og": -241.822, "CH3OHg": -200.7, "O2g": 0.0, "N2g": 0.0}
H_SOLUTION = 21.7  # kJ/mol, heat of solution of NaClO3 (ASSUMED, from memory of tabulated ion enthalpies, no source read)
CPG = {"ClO2": 43.4, "Cl2": 34.4, "HCOOH": 49.0, "CO2": 38.5, "H2O": 33.8, "CH3OH": 46.0, "O2": 29.5, "N2": 29.1}  # J/(mol K), rounded thermo 0.6.1 values near 320 K; HCOOH and CH3OH ASSUMED
CP_WATER, CP_SALT, CP_ACID, CP_MEOH, CP_LIQUOR = 4.18, 0.95, 1.42, 2.55, 2.9  # kJ/(kg K), rounded; CP_LIQUOR ASSUMED


def total(s: dict[str, float]) -> float:
    return sum(s.values())


def add(*streams: dict[str, float]) -> dict[str, float]:
    out: dict[str, float] = {}
    for s in streams:
        for c, v in s.items():
            out[c] = out.get(c, 0.0) + v
    return out


def frac(s: dict[str, float]) -> dict[str, float]:
    t = total(s)
    return {c: v / t for c, v in s.items() if v > 1e-12 * t}


def kmol(s: dict[str, float]) -> dict[str, float]:
    return {c: v / MW[c] for c, v in s.items()}


def atoms(s: dict[str, float]) -> dict[str, float]:
    out: dict[str, float] = {}
    for c, n in kmol(s).items():
        for a, k in ATOMS[c].items():
            out[a] = out.get(a, 0.0) + k * n
    return out


def liquor_composition() -> dict[str, float]:
    """The generator's mother liquor, mass fractions. Total acidity by titration: two per H2SO4,
    one per dissolved sesquisulfate."""
    chl = M_CHLORATE * MW["NaClO3"] / LIQUOR_DENSITY
    c_sesq = W_SESQ_LIQUOR * LIQUOR_DENSITY / MW["SESQ"]  # mol/L
    acid = (N_ACID - c_sesq) / 2 * MW["H2SO4"] / LIQUOR_DENSITY
    return {"NaClO3": chl, "H2SO4": acid, "SESQ": W_SESQ_LIQUOR, "H2O": 1 - chl - acid - W_SESQ_LIQUOR}


def react(clo2_made: float, cake_chlorate: float) -> dict[str, float]:
    """Extents (kmol/h) from the chlorate fed, the ClO2 made and the CO2/HCOOH ratio."""
    n_chl = CHLORATE * CLO2 / MW["NaClO3"] - cake_chlorate / MW["NaClO3"]
    crystal = CHLORATE * CLO2 / CRYSTAL["NaClO3"]
    x4 = crystal * CRYSTAL["NaCl"] / MW["NaCl"] / 5
    n_clo2 = clo2_made / MW["ClO2"]
    x3 = (n_chl - n_clo2 - x4) / 12
    # 12 x1 + 6 x2 = n_clo2; x2 = r (3 x1 + 15 x3)
    r = CO2_PER_HCOOH
    x1 = (n_clo2 - 90 * r * x3) / (12 + 18 * r)
    x2 = r * (3 * x1 + 15 * x3)
    return {"x1": x1, "x2": x2, "x3": x3, "x4": x4}


def net(x: dict[str, float]) -> dict[str, float]:
    """kg/h made (+) or used (-) by the four reactions."""
    out: dict[str, float] = {}
    for e, r in ((x["x1"], R1), (x["x2"], R2), (x["x3"], R3), (x["x4"], R4)):
        for c, nu in r.items():
            out[c] = out.get(c, 0.0) + e * nu * MW[c]
    return out


def psat_water(t: float) -> float:
    """kPa, water vapour pressure of thermo 0.6.1 (0.873 at 278.15 K, 4.247 at 303.15 K)."""
    from thermo import VaporPressure

    return VaporPressure(CASRN="7732-18-5")(t) / 1000.0


def cooled_gas(y_dry: float, t: float, p: float = P_COND) -> float:
    """kPa, ClO2 partial pressure of the gas at t and total pressure p: y_dry is its mole fraction in
    the water-free gas, which stays saturated with water. Total pressure is held; ClO2 dissolved in
    the condensate is ignored, which makes the value high (D-011)."""
    return y_dry * (p - psat_water(t))


def crossing_temperature(y_dry: float, limit: float) -> float | None:
    """K, where cooling at P_COND brings the ClO2 to the limit; None if even the dry gas is below it."""
    if y_dry * P_COND <= limit:
        return None
    lo, hi = 273.16, 340.0
    if cooled_gas(y_dry, lo) <= limit:
        return lo
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if cooled_gas(y_dry, mid) > limit else (lo, mid)
    return hi


def hvap_water(t: float) -> float:
    from thermo import Chemical

    return Chemical("7732-18-5").EnthalpyVaporization(t) / 1000.0  # kJ/mol


def henry(t: float) -> float:
    return H298 * math.exp(H_SLOPE * (1 / t - 1 / 298.15))


def gas_h(s: dict[str, float], t: float) -> float:
    """kW: gas from the elements at 298.15 K."""
    return sum(n * (HF[c + "g"] + CPG[c] * (t - 298.15) / 1000.0) for c, n in kmol(s).items()) * 1000.0 / 3600.0


def main() -> int:
    w = liquor_composition()
    liq = {k: (1 - WASH_EFFICIENCY) * v for k, v in w.items() if k != "H2O"}
    liq["H2O"] = 1 - sum(liq.values())

    # ---- outer loop: ClO2 lost in the vent, chlorate and acid lost with the cake
    vent_clo2, cake_chl = 0.0, 0.0
    for _ in range(200):
        x = react(CLO2 + vent_clo2, cake_chl)
        made = net(x)
        # the cake's sesquisulfate, crystals and the little in its liquid, is what the reactions make
        dry = made["SESQ"] / (1 + CAKE_LIQUID * liq["SESQ"])
        cake = {"SESQ": made["SESQ"], **{c: dry * CAKE_LIQUID * liq[c] for c in ("NaClO3", "H2SO4", "H2O")}}
        gas_clo2, gas_cl2 = made["ClO2"], made["Cl2"]
        # C-301 and C-302: the scrubber's liquid returns what it takes to C-301
        a, b = 1 - ABS_CLO2, SCR_CLO2
        tail_clo2 = a * gas_clo2 / (1 - a * b)
        a2, b2 = 1 - ABS_CL2, SCR_CL2
        tail_cl2 = a2 * gas_cl2 / (1 - a2 * b2)
        new_vent = tail_clo2 * (1 - SCR_CLO2)
        done = abs(new_vent - vent_clo2) + abs(cake["NaClO3"] - cake_chl) < 1e-10
        vent_clo2, cake_chl = new_vent, cake["NaClO3"]
        if done:
            break

    # ---- feeds
    chl = CHLORATE * CLO2
    s1 = {c: chl / CRYSTAL["NaClO3"] * f for c, f in CRYSTAL.items()}
    s3_total = chl / W_CHLORATE_SOL
    s2 = {"H2O": s3_total - total(s1)}
    s3 = add(s1, s2)
    s4 = {"CH3OH": METHANOL * CLO2}
    s5 = {"H2O": METHANOL * CLO2 * (1 / W_METHANOL_SOL - 1)}
    s6 = add(s4, s5)
    acid = -made["H2SO4"] + cake["H2SO4"]
    s7 = {c: acid / ACID["H2SO4"] * f for c, f in ACID.items()}
    s11 = {"H2O": WASH * dry}

    # ---- the mother-liquor recycle, a tear solved by direct substitution: slurry out of R-201
    # = crystals at SOLIDS plus liquor; filtrate = slurry + wash - cake; the generator's gas takes
    # the water that closes its balance
    slurry_total = dry / SOLIDS
    tear, iterations, residual = {"H2O": 0.0}, 0, 1.0
    evap = 0.0
    while residual > 1e-9 and iterations < 100:
        iterations += 1
        feed = add(s3, s6, s7, tear)
        after = add(feed, {c: v for c, v in made.items()})
        slurry = {c: (slurry_total - dry) * f for c, f in w.items()}
        slurry["SESQ"] += dry
        evap = after["H2O"] - slurry["H2O"]
        filtrate = add(slurry, s11, {c: -v for c, v in cake.items()})
        residual = max(abs(filtrate.get(c, 0.0) - tear.get(c, 0.0)) for c in filtrate)
        tear = filtrate
    s10, s12, s13 = slurry, filtrate, cake
    liquor_err = {c: add(s3, s6, s7, s12, made).get(c, 0.0) - s10[c] for c in ("NaClO3", "H2SO4", "SESQ")}

    # ---- gas line; the air bleed sets the ClO2 partial pressure behind E-301
    co2, meoh_left = made["CO2"], s4["CH3OH"] + made["CH3OH"]
    n_clo2, n_other = made["ClO2"] / MW["ClO2"], co2 / MW["CO2"] + made["Cl2"] / MW["Cl2"]
    n_dry = n_clo2 * (P_COND - psat_water(T_COND)) / P_CLO2_COND
    n_air = n_dry - n_clo2 - n_other
    s8 = {"O2": 0.21 * n_air * MW["O2"], "N2": 0.79 * n_air * MW["N2"]}
    s9 = {"ClO2": made["ClO2"], "Cl2": made["Cl2"], "CO2": co2, "CH3OH": meoh_left, "HCOOH": made["HCOOH"],
          "H2O": evap, **s8}
    n9 = kmol(s9)
    p_gen = P_GEN * n9["ClO2"] / total(n9)
    vap_w = n_dry * psat_water(T_COND) / (P_COND - psat_water(T_COND)) * MW["H2O"]  # water vapour left at E-301's outlet
    s14 = dict(s9)

    # ---- absorption: tail gas, vacuum pump, tail scrubber
    n_inert = co2 / MW["CO2"] + n_air
    n19_dry = n_inert + tail_clo2 / MW["ClO2"] + tail_cl2 / MW["Cl2"]
    w19 = n19_dry * psat_water(T_ABS_WATER) / (P_TAIL - psat_water(T_ABS_WATER)) * MW["H2O"]
    s19 = {"ClO2": tail_clo2, "Cl2": tail_cl2, "CO2": co2, **s8, "H2O": w19}
    # K-301: compressed to P_DISCH the gas holds less water; the rest condenses and goes to effluent (D-012)
    w20 = min(w19, n19_dry * psat_water(T_FRESH) / (P_DISCH - psat_water(T_FRESH)) * MW["H2O"])
    s20 = {**s19, "H2O": w20}
    s25 = {"H2O": w19 - w20}
    n22_dry = n_inert + tail_clo2 * (1 - SCR_CLO2) / MW["ClO2"] + tail_cl2 * (1 - SCR_CL2) / MW["Cl2"]
    p_vent = 102.0
    w22 = n22_dry * psat_water(T_ABS_WATER) / (p_vent - psat_water(T_ABS_WATER)) * MW["H2O"]
    s22 = {"ClO2": tail_clo2 * (1 - SCR_CLO2), "Cl2": tail_cl2 * (1 - SCR_CL2), "CO2": co2, **s8, "H2O": w22}
    product = CLO2 / W_PRODUCT
    s24 = {"ClO2": CLO2, "Cl2": gas_cl2 - s22["Cl2"], "CH3OH": meoh_left, "HCOOH": made["HCOOH"]}
    s24["H2O"] = product - total(s24)
    water = s24["H2O"] + w22 + s25["H2O"] - evap  # chilled water: product, vent and effluent water less what comes with the gas
    s16 = {"H2O": water}
    s18 = {"H2O": SCRUB_SHARE * water}
    s17 = {"H2O": (1 - SCRUB_SHARE) * water}
    s21 = add(s18, s20, {c: -v for c, v in s22.items()})
    s21 = {c: v for c, v in s21.items() if abs(v) > 1e-9}

    # ---- energies, kW
    k = 1000.0 / 3600.0  # kmol/h * kJ/mol -> kW
    kg = 1.0 / 3600.0
    q_t101 = chl / MW["NaClO3"] * H_SOLUTION * k + (
        (s2["H2O"] * (T_SOLUTION - T_FRESH) + s1["H2O"] * 15) * CP_WATER + (chl + s1["NaCl"]) * CP_SALT * (T_SOLUTION - T_AMB)) * kg

    def solids_h(s: dict[str, float], dissolved: bool) -> float:
        n = kmol(s)
        return sum(v * (HF[c] + (H_SOLUTION if c == "NaClO3" and dissolved else 0.0)) for c, v in n.items()) * k

    h_in = solids_h(s3, True) + (s3["H2O"] * CP_WATER + (total(s3) - s3["H2O"]) * CP_SALT) * (T_SOLUTION - 298.15) * kg
    h_in += solids_h(s6, False) + solids_h(s7, False)
    h_in += solids_h(s11, False) + s11["H2O"] * CP_WATER * (T_FRESH - 298.15) * kg
    h_out = gas_h(s9, T_GEN) + solids_h(s13, True)
    h_out += (s13["H2O"] * CP_WATER + (total(s13) - s13["H2O"]) * CP_SALT) * (T_CAKE - 298.15) * kg
    q_net = h_out - h_in
    q_gen = q_net * (1 + HEAT_LOSS)
    hv = hvap_water(T_GEN)
    q_evap = evap / MW["H2O"] * hv * k
    # E-301: cool all, condense the water but vap_w, the methanol and the formic acid
    q_e301 = sum(n * CPG[c] for c, n in n9.items()) * (T_GEN - T_COND) / 1000.0 * k
    q_e301 += (evap - vap_w) / MW["H2O"] * hvap_water(T_COND) * k
    q_e301 += (n9["CH3OH"] * 37.5 + n9["HCOOH"] * 46.3) * k  # kJ/mol, HCOOH and CH3OH: the Hf differences above
    q_e302 = water * CP_WATER * (T_FRESH - T_ABS_WATER) * kg
    # adiabatic temperature of the product
    heat = (evap - vap_w + meoh_left + made["HCOOH"]) * CP_WATER * (T_COND - T_ABS_WATER) * kg
    heat += vap_w / MW["H2O"] * hvap_water(T_COND) * k + CLO2 / MW["ClO2"] * H_SLOPE * 8.314 / 1000.0 * k
    t_prod = T_ABS_WATER + heat / (product * CP_WATER * kg)
    circ = q_gen / (CP_LIQUOR * CIRC_DT)  # kg/s
    p_circ = circ * 9.81 * CIRC_HEAD / PUMP_EFF / 1000.0
    n19 = total(kmol(s19))
    p_vac = n19 / 3.6 * 8.314 * T_ABS_WATER * math.log(P_DISCH / P_TAIL) / VAC_EFF / 1000.0
    p_prod = product / 1000.0 / 3600.0 * (P_PRODUCT - P_COND) / PUMP_EFF
    t_steam = 421.05
    latent_steam = hvap_water(t_steam) / MW["H2O"] * 1000.0  # kJ/kg
    steam = (q_t101 + q_gen) * 3600.0 / latent_steam

    # ---- partial pressures and the absorber's stages (bottom up, isothermal at the product temperature)
    p_star = CLO2 / product * 1000.0 / MW["ClO2"] * 1000.0 / henry(t_prod) / 1000.0  # kPa over 10 g/kg
    n_l = product / 1000.0  # m3/h
    inert = n_dry - n_clo2  # kmol/h, the non-condensables but ClO2
    x_b, stages, p_b = CLO2 / MW["ClO2"], 0, P_CLO2_COND  # kmol/h of ClO2 in the liquid leaving, gas entering
    top_l = tail_clo2 * SCR_CLO2 / MW["ClO2"]
    p_dry = P_TAIL - psat_water(t_prod)
    while stages < 50:
        stages += 1
        p_out = x_b / n_l * 1000.0 / henry(t_prod) / 1000.0  # kPa, the gas leaves this stage in equilibrium with its liquid
        g_out = inert * p_out / (p_dry - p_out)  # kmol/h ClO2 in the gas leaving the stage
        if g_out <= tail_clo2 / MW["ClO2"]:
            break
        x_b = top_l + g_out - tail_clo2 / MW["ClO2"]  # liquid entering the stage
        if x_b <= 0:
            break
    p_disch = P_DISCH * (tail_clo2 / MW["ClO2"]) / total(kmol(s20))
    clo2_s25 = p_disch * 1000.0 * henry(T_FRESH) * MW["ClO2"]  # g/m3, about mg/kg, at equilibrium in the condensate; not in S25 (D-012)

    # ---- loss of dilution (D-011)
    y_dry = n_clo2 / n_dry
    t_cross = crossing_temperature(y_dry, P_LIMIT)
    p_max = P_LIMIT / y_dry + psat_water(T_COND)  # kPa(a), total pressure that reaches the limit at 30 C
    p_no_air = n_clo2 / (n_clo2 + n_other) * (P_COND - psat_water(T_COND))
    air_dry_safe = (n_clo2 * P_COND / P_LIMIT - n_clo2 - n_other) * total(s8) / n_air  # kg/h, dry gas at the limit
    y_vent = kmol(s22)["ClO2"] / total(kmol(s22))

    streams = {"S1": (s1, T_AMB, 101.325), "S2": (s2, T_FRESH, P_PRODUCT), "S3": (s3, T_SOLUTION, 101.325),
               "S4": (s4, T_AMB, P_PRODUCT), "S5": (s5, T_FRESH, P_PRODUCT), "S6": (s6, T_AMB, P_PRODUCT),
               "S7": (s7, T_AMB, P_PRODUCT), "S8": (s8, T_AMB, 101.325), "S9": (s9, T_GEN, P_GEN),
               "S10": (s10, T_GEN, 101.325), "S11": (s11, T_FRESH, P_PRODUCT), "S12": (s12, T_CAKE, 101.325),
               "S13": (s13, T_CAKE, 101.325), "S14": (s14, T_COND, P_COND), "S15": (s16, T_FRESH, P_PRODUCT),
               "S16": (s16, T_ABS_WATER, 250.0), "S17": (s17, T_ABS_WATER, 250.0), "S18": (s18, T_ABS_WATER, 250.0),
               "S19": (s19, T_ABS_WATER, P_TAIL), "S20": (s20, T_FRESH, P_DISCH), "S21": (s21, T_ABS_WATER, p_vent),
               "S22": (s22, T_ABS_WATER, p_vent), "S23": (s24, t_prod, P_COND), "S24": (s24, t_prod, P_PRODUCT),
               "S25": (s25, T_FRESH, P_DISCH)}
    # water partial pressure over saturation in every gas stream; S14 holds gas and condensate, so its
    # gas phase alone counts: the non-condensables with the vapour left
    gases = {i: v for i, v in streams.items() if "N2" in v[0]}
    gases["S14"] = ({**{c: v for c, v in s14.items() if c not in ("CH3OH", "HCOOH")}, "H2O": vap_w}, T_COND, P_COND)
    saturation = {i: p * kmol(s).get("H2O", 0.0) / total(kmol(s)) / psat_water(t) for i, (s, t, p) in gases.items()}
    duties = {"Q1": q_t101, "Q2": q_gen, "Q3": q_e301, "Q4": q_e302, "P1": p_circ, "P2": DRIVES, "P3": p_vac, "P4": p_prod}

    # ---- report
    def per(v: float) -> float:
        return v / CLO2

    fails: list[str] = []

    def check(name: str, ok: bool) -> None:
        print(f"  [{'ok' if ok else 'FAIL'}] {name}")
        if not ok:
            fails.append(name)

    gross_in = total(s1) + total(s2) + total(s4) + total(s5) + total(s7) + total(s8) + total(s11) + total(s16)
    gross_out = total(s13) + total(s22) + total(s24) + total(s25)
    print(f"ClO2 {CLO2:.2f} kg/h ({CLO2 * 24 / 1000:.1f} t/d) as {product:.0f} kg/h of 10 g/kg water")
    print("per kg ClO2 in the product:")
    print(f"  NaClO3 {per(chl):.4f} (stoichiometric {MW['NaClO3'] / MW['ClO2']:.4f}), chlorate efficiency {CLO2 / MW['ClO2'] / (chl / MW['NaClO3']):.4f}; crystal {per(total(s1)):.4f}")
    print(f"  CH3OH fed {per(s4['CH3OH']):.4f}, oxidised {per(-made['CH3OH']):.4f}, unreacted {per(meoh_left):.4f} ({meoh_left / s4['CH3OH']:.1%}); measured 0.047 (US 4,770,868 A Ex. 1)")
    print(f"  HCOOH {per(made['HCOOH']):.4f}, CO2 {per(co2):.4f}, Cl2 {per(made['Cl2']):.4f} (0.025 measured, the same example)")
    print(f"  H2SO4 {per(acid):.4f} (100 %), {per(total(s7)):.4f} as 98.5 wt%; BREF 1")
    print(f"  salt cake wet {per(total(s13)):.4f}, sesquisulfate {per(cake['SESQ']):.4f} (BREF 1.35); chlorate in it {cake['NaClO3'] / total(cake):.3%}, free acid {cake['H2SO4'] / total(cake):.3%}")
    print(f"  water evaporated in R-201 {per(evap):.3f}; chilled water {per(water):.2f}; process water {per(total(s2) + total(s5) + total(s11)):.3f}")
    print(f"  steam {per(steam):.3f} kg ({(q_t101 + q_gen) / CLO2:.3f} kWh, latent {latent_steam:.0f} kJ/kg); BREF 4.2")
    print(f"  power {sum(duties[p] for p in ('P1', 'P2', 'P3', 'P4')) / CLO2 * 1000:.0f} kWh/t; BREF 130; cold {q_e302 / CLO2:.3f} kWh, cooling water {q_e301 / CLO2:.3f} kWh")
    print(f"  air bleed {per(total(s8)):.4f}; vent ClO2 {per(s22['ClO2']) * 1000:.3f} g, Cl2 {per(s22['Cl2']) * 1000:.3f} g")
    print(f"  K-301 condensate to effluent {s25['H2O']:.3f} kg/h ({per(s25['H2O']) * 1000:.2f} g/kg); at equilibrium it would hold {clo2_s25 / 1000:.2f} g/kg of ClO2, {clo2_s25 * s25['H2O'] / 1000:.1f} g/h, not in the balance (D-012)")
    print("extents kmol/h: " + ", ".join(f"{a} {v:.6f}" for a, v in x.items()))
    print("liquor, mass fractions: " + ", ".join(f"{c} {v:.4f}" for c, v in w.items()))
    print(f"mother-liquor tear: {iterations} substitutions, residual {residual:.1e} kg/h; recycle {total(s12):.1f} kg/h ({per(total(s12)):.2f} kg/kg)")
    print(f"generator duty {q_gen:.1f} kW (net {q_net:.1f}), of which evaporation {q_evap:.1f}; T-101 {q_t101:.1f} kW; circulation {circ * 3600 / LIQUOR_DENSITY:.0f} m3/h")
    print("duties kW: " + ", ".join(f"{a} {v:.2f}" for a, v in duties.items()))
    print("ClO2 partial pressure, kPa:")
    print(f"  generator {p_gen:.2f}; behind E-301 {P_CLO2_COND:.2f}; K-301 discharge {p_disch:.2f}; screening values {P_LIMIT:.2f} (76 mmHg) and {P_LIMIT_2:.1f} (90 mmHg)")
    print(f"  equilibrium over the product at {t_prod - 273.15:.1f} C: {p_star:.2f}, driving force at the absorber's foot {P_CLO2_COND - p_star:.2f}; {stages} equilibrium stages")
    print("loss of dilution behind E-301 (total pressure held, D-011):")
    print("  " + "; ".join(f"{t - 273.15:.1f} C {cooled_gas(y_dry, t):.2f} kPa ({cooled_gas(y_dry, t) / P_COND:.1%} by volume)" for t in (T_COND, T_CW, 288.15, t_prod, T_ABS_WATER)) + f"; dry {y_dry * P_COND:.2f} kPa ({y_dry:.1%})")
    print(f"  {P_LIMIT:.2f} kPa is reached " + (f"on cooling to {t_cross - 273.15:.1f} C" if t_cross else "at no temperature") + f", or at 30 C at {p_max:.2f} kPa(a) total; without the air bleed {p_no_air:.2f} kPa at 30 C")
    print(f"  an air bleed of {per(air_dry_safe):.3f} kg/kg would keep even the dry gas at the limit, with {P_LIMIT * (1 - psat_water(T_COND) / P_COND):.2f} kPa at 30 C")
    print("checks:")
    check(f"overall mass balance ({gross_in:.4f} in, {gross_out:.4f} out)", abs(gross_in - gross_out) < 1e-6 * gross_in)
    ein, eout = atoms(add(s3, s6, s7, s8, s12)), atoms(add(s9, s10))
    for e in ("Na", "Cl", "S", "C", "H", "O"):
        check(f"{e} over R-201: {ein[e]:.5f} in, {eout[e]:.5f} out kmol/h", abs(ein[e] - eout[e]) < 1e-3 * max(1.0, ein[e]))
    check("liquor closes over R-201: " + ", ".join(f"{c} {v:.1e}" for c, v in liquor_err.items()), max(abs(v) for v in liquor_err.values()) < 1e-6)
    check("no gas stream above water saturation: " + ", ".join(f"{i} {v:.3f}" for i, v in sorted(saturation.items(), key=lambda x: int(x[0][1:]))), max(saturation.values()) <= 1 + 1e-9)
    check("chlorate use at or above stoichiometric", chl / CLO2 >= MW["NaClO3"] / MW["ClO2"])
    check("no negative extent, air bleed or unreacted methanol", min(*x.values(), n_air, meoh_left) > 0)
    check("ClO2 partial pressure below 76 mmHg at the design points (no safety margin, D-011)", max(p_gen, P_CLO2_COND, p_disch) < P_LIMIT)
    check("ClO2 below 10 % by volume where the gas is near atmospheric pressure (K-301 discharge, vent)", max(p_disch / P_DISCH, y_vent) < Y_LIMIT_AIR)
    check("E-301 cannot cool the gas to 76 mmHg of ClO2 with cooling water at its design supply temperature", cooled_gas(y_dry, T_CW) < P_LIMIT)
    check("ClO2 partial pressure at the absorber's foot above equilibrium", p_star < P_CLO2_COND)

    out = os.environ.get("BALANCE_OUTPUT")
    if out:
        design = {i: {"flow": total(s), "temperature": t, "pressure": p, "composition": frac(s)} for i, (s, t, p) in streams.items()}
        design.update({i: {"duty": v} for i, v in duties.items()})
        Path(out).write_text(json.dumps({"contract": "balance-output/1", "script": "scripts/balance.py", "cases": {"design": design}}, indent=1), encoding="utf-8")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
