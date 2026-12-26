"""Mass and energy balance of the phosphorus pentasulfide plant (design case).

Core has no property package for liquid phosphorus, sulfur and their sulfides (DESIGN.md D-006),
so this script supplies every flow, composition, duty and power of process/flowsheet.yaml:

- the stoichiometry P4 + 10 S -> P4S10 and three explicit losses: the reactor residue, the
  off-spec product and the vapour that leaves the condenser with the nitrogen (D-005);
- the reactor's heat balance, which sets how much condensate must return to it to take up the
  reaction heat that the distillation of the product alone does not need (D-004, D-006);
- the duties of the condenser, the chill roll and the flake cooler;
- the nitrogen circulated through the mill, sized on the heat of milling and of the solids (D-006);
- the electricity, built up by equipment group (D-008);
- the caustic scrubbing of the vent (D-007).

Run: cheme run scripts/balance.py (prints the tables; writes the balance-output JSON of the
library's ADR 0027 when BALANCE_OUTPUT names a file). Plain Python, no property package.

Sources of the thermochemical data (single values, D-006):
- P4S10(c,l): Pankratz, Mah, Watson (1987), US Bureau of Mines Bulletin 689, p. 237-238 (enthalpy of formation at
  298.15 K from white phosphorus and orthorhombic sulfur, the enthalpy equations of crystal and
  liquid; the heat of fusion is their difference at 561 K);
- P4S10(g): Kroeger and Karton (2019), Struct. Chem. 30, 1665 (enthalpy of formation, computed);
- S, P and the heat capacity of P4S3(g): NIST-JANAF tables S-001, P-004 and P-017.
Other physical properties (D-006): the heat capacity of nitrogen from NIST-JANAF table N-023, the
density of liquid sulfur from the US Coast Guard's CHRIS manual, that of liquid phosphorus ASSUMED.
"""

from __future__ import annotations

import json
import math
import os
from pathlib import Path

# ---- molar masses, kg/kmol (IUPAC 2021 abridged standard atomic weights) -----------------------
A = {"P": 30.974, "S": 32.06, "H": 1.008, "O": 15.999, "N": 14.007, "Na": 22.990}
MW = {
    "P4": 4 * A["P"],
    "S8": 8 * A["S"],
    "P4S10": 4 * A["P"] + 10 * A["S"],
    "N2": 2 * A["N"],
    "H2O": 2 * A["H"] + A["O"],
    "NaOH": A["Na"] + A["O"] + A["H"],
    "Na2HPO4": 2 * A["Na"] + A["H"] + A["P"] + 4 * A["O"],
    "NaHS": A["Na"] + A["H"] + A["S"],
    "H2S": 2 * A["H"] + A["S"],
}
CAL = 4.184           # kJ/kcal
R = 8.314462618e-3    # kJ/(mol K)
T0 = 298.15

# ---- design basis and design choices (DESIGN.md) ----------------------------------------------
HOURS = 8000.0        # h/a (D-002, ASSUMED)
PRODUCT = 2250.0      # kg/h packed product: 18 kt/a (D-002)

# losses, from the US EPA's listing background document (August 2000), tables and appendix A
# (D-005). The document gives t/a per plant and capacities, not each plant's production: every
# plant is ASSUMED to have run at the sector's 1998 demand over capacity, 55 000 of 85 000 short t.
SHORT_TON = 0.90718474
PLANT_1998 = 20000 * SHORT_TON * 55000 / 85000           # t/a, each of the two 20 000 short t/a plants
RESIDUE = 2.7 / PLANT_1998                               # kg/kg, the still residue of the Morrisville plant
SCRAP = (6.55 + 61.2) / (2 * PLANT_1998)                 # kg/kg, scrap product of both plants
EFFLUENT = (1550.0 + 627.0) / (2 * PLANT_1998)           # kg/kg, caustic scrubber water of both plants

N2_SWEEP = 0.010      # kg/kg product, nitrogen through the reactor to the vent (ASSUMED, D-007)
N2_INERT = 0.050      # kg/kg product, make-up of the inerted solids loop (ASSUMED, D-007)

T_P_FEED = 333.15     # K (US 5,198,202 A example: phosphorus at 60 C)
T_S_FEED = 413.15     # K (the same: sulfur at 140 C)
T_REACTOR = 793.15    # K (the same: 520 C)
T_COND = 608.15       # K (the same: condensate at 335 C)
T_FLAKE = 481.15      # K (US 4,419,104 A example 1: scale off the cooling cylinder at 208 C)
T_COOLED = 353.15     # K (the same: cooled to about 80 C before grinding)
T_PACK = 323.15       # K, powder to packing (ASSUMED)
T_SCRUB = 308.15      # K, scrubber (ASSUMED)
P_ATM = 101.325       # kPa(a)
PSAT_W = 5.63         # kPa, water at 35 C (IAPWS-95)

# vapour pressure of the condensate, two points: 1 mmHg at 572 F (300 C) and the boiling point
# 957 F (514 C), both NOAA CAMEO Chemicals 7444 (the first from NIOSH)
VP = ((573.15, 1.0), (787.15, 760.0))

# mean heat capacity of nitrogen (ideal gas), kJ/(kg K), over the range of each use (D-006): enthalpy
# differences of NIST-JANAF table N-023, interpolated between its rows, over 28.014 kg/kmol
CP_N2_REACTOR = 1.07  # 25 to 520 C, the sweep heated in the reactor: 29.96 J/(mol K)
CP_N2_COND = 1.10     # 520 to 335 C, the sweep cooled in the condenser: 30.77 J/(mol K)
CP_N2_LOOP = 1.08     # 320 to 400 C, the condenser's nitrogen loop: 30.32 J/(mol K)
CP_N2_MILL = 1.04     # 25 to 65 C, the mill's nitrogen loop and make-up: 29.12 J/(mol K) at 25 C

# liquid densities, kg/m3, for the feed pumps' power only (D-006)
RHO_P = 1740.0        # phosphorus at 60 C: ASSUMED, just below the 1745 at 44.4 C of KnowledgeDoor's
#                       Elements Handbook; no open value at 60 C was found
RHO_S = 1788.0        # sulfur at 140 C (284 F): US Coast Guard CHRIS manual, sheet SXX (June 1999),
#                       table 9.20, interpolated between 280 and 285 F, 111.62 lb/ft3

# electricity (D-008)
HEAT_TRACE = 0.025    # kWh/kg: 20 + 5 kW on the two reactor legs at 1000 kg/h (US 5,198,202 A example)
E_MILL = 0.015        # kWh/kg (ASSUMED, a mechanical impact mill on a brittle solid)
E_FLAKER = 0.003      # kWh/kg, drives of roll and scraper (ASSUMED)
E_COOLER = 0.001      # kWh/kg, conveying in the flake cooler (ASSUMED)
LOOP = {"t_in": 593.15, "t_out": 673.15, "p": 400.0, "dp": 10.0, "eta": 0.65, "cp": CP_N2_LOOP}
# nitrogen loop of the mill: enters the mill 10 K above the cooling water supply (25 C), leaves with
# the powder at T_PACK; its flow follows from the heat it must carry (D-006)
GAS = {"t_in": 308.15, "dp": 10.0, "eta": 0.60, "cp": CP_N2_MILL}
SCRUB = {"circ": 10.0, "dp": 300.0, "eta": 0.5, "fan": 0.5}  # m3/h, kPa, -, kW
PUMPS = {"W1": ("P4", RHO_P), "W2": ("S8", RHO_S)}           # component, density kg/m3
PUMP_DP, PUMP_ETA = 500.0, 0.4

NAOH_FEED = 0.50      # mass fraction (chlor-alkali-1's caustic soda)
NAOH_EXCESS = 1.20    # ASSUMED (D-007)
SLIP = 0.01           # share of the vent's sulfur that leaves the scrubber as H2S (ASSUMED, D-007)

# ---- thermochemistry, kJ/mol ------------------------------------------------------------------
HF_S = -90.700 * CAL          # P4S10(c), 298.15 K
HF_G = -215.4                 # P4S10(g), 298.15 K
# P4S10(g): 40 R is the classical limit of a 14-atom cage; P4S3(g) in JANAF P-017 stands at
# 154.808 of its limit's 19 R, the same share is ASSUMED here
CP_G = 40 * R * (0.154808 / (19 * R))


def h_solid(t: float) -> float:
    return HF_S + (58.974e-3 * t + 25.588e-6 * t * t + 310.5 / t - 20.899) * CAL


def h_liquid(t: float) -> float:
    return HF_S + (141.457e-3 * t - 48.745) * CAL


def h_vapour(t: float) -> float:
    return HF_G + CP_G * (t - T0)


def h_sulfur(t: float) -> float:
    """Per mol S, liquid between 400 and 432.02 K: linear between the two table points."""
    return 4.639 + (t - 400.0) / 32.02 * (5.737 - 4.639)


def h_phosphorus(t: float) -> float:
    """Per mol P, liquid (JANAF P-004)."""
    return 1.119 + 0.026326 * (t - 317.3)


def vapour_pressure(t: float) -> float:
    (t1, p1), (t2, p2) = VP
    b = math.log(p2 / p1) / (1 / t1 - 1 / t2)
    return p1 * math.exp(b * (1 / t1 - 1 / t)) * 0.1333224  # kPa


def solve() -> dict:
    m: dict[str, dict[str, float]] = {}
    f = PRODUCT
    scrap, residue = SCRAP * f, RESIDUE * f
    n2_s, n2_i = N2_SWEEP * f, N2_INERT * f
    y = vapour_pressure(T_COND) / P_ATM
    vent = n2_s / MW["N2"] * y / (1 - y) * MW["P4S10"]
    distillate = f + scrap                       # to the chill roll
    made = distillate + vent + residue
    n = made / MW["P4S10"]                       # kmol/h of P4 + 10 S -> P4S10
    m["S1"] = m["S2"] = {"P4": n * MW["P4"]}
    m["S3"] = m["S4"] = {"S8": n * 1.25 * MW["S8"]}
    m["S5"] = {"N2": n2_s}

    # reactor and packed column, heat balance on the elements basis: the electric heating covers
    # the wall losses (ASSUMED), so the surplus must leave as extra vapour that comes back liquid
    kw = 1.0 / 3.6                               # kmol/h x kJ/mol -> kW
    h_feed = 4 * h_phosphorus(T_P_FEED) + 10 * h_sulfur(T_S_FEED)
    q_n2 = n2_s / 3600 * CP_N2_REACTOR * (T_REACTOR - T0)
    surplus = n * (h_feed - h_vapour(T_REACTOR)) * kw - q_n2
    dh_cond = h_vapour(T_REACTOR) - h_liquid(T_COND)
    n_reflux = surplus / (dh_cond * kw)
    reflux = n_reflux * MW["P4S10"]
    m["S6"] = {"P4S10": residue}
    m["S7"] = {"P4S10": distillate + vent + reflux, "N2": n2_s}
    m["S8"] = dict(m["S7"])
    m["S9"] = {"N2": n2_s, "P4S10": vent}
    m["S10"] = {"P4S10": distillate + reflux}
    m["S11"] = {"P4S10": reflux}
    m["S12"] = {"P4S10": distillate}
    m["S13"] = {"P4S10": distillate}
    m["S14"] = {"P4S10": distillate}
    m["S15"] = {"N2": n2_i}
    # the mill's nitrogen loop: circulation and make-up together take up the mill's power and the
    # solids' heat between their entry and T_PACK
    q_mill = distillate / MW["P4S10"] * (h_solid(T_COOLED) - h_solid(T_PACK)) * kw + E_MILL * f
    q_makeup = n2_i / 3600 * GAS["cp"] * (T_PACK - T0)
    mass_gas = (q_mill - q_makeup) / (GAS["cp"] * (T_PACK - GAS["t_in"]))       # kg/s
    m["S16"] = {"P4S10": distillate, "N2": n2_i + mass_gas * 3600}
    m["S24"] = m["S25"] = {"N2": mass_gas * 3600}
    m["S17"] = {"P4S10": f}
    m["S18"] = {"P4S10": scrap}
    m["S19"] = {"N2": n2_i}

    # caustic scrubber
    nv = vent / MW["P4S10"]
    a, b = nv * (1 - SLIP), nv * SLIP            # P4S10 + 18 NaOH -> ..; P4S10 + 8 NaOH + 8 H2O -> ..
    used = 18 * a + 8 * b
    naoh = used * NAOH_EXCESS
    gas = {"N2": n2_s + n2_i, "H2S": 10 * b * MW["H2S"]}
    n_gas = gas["N2"] / MW["N2"] + gas["H2S"] / MW["H2S"]
    gas["H2O"] = n_gas * PSAT_W / (P_ATM - PSAT_W) * MW["H2O"]
    salts = {"NaOH": (naoh - used) * MW["NaOH"], "Na2HPO4": 4 * nv * MW["Na2HPO4"], "NaHS": 10 * a * MW["NaHS"]}
    effluent = EFFLUENT * f
    eff = {"H2O": effluent - sum(salts.values()), **salts}
    caustic = naoh * MW["NaOH"] / NAOH_FEED
    water = eff["H2O"] + gas["H2O"] - caustic * (1 - NAOH_FEED) - (2 * a - 8 * b) * MW["H2O"]
    m["S20"] = {"NaOH": caustic * NAOH_FEED, "H2O": caustic * (1 - NAOH_FEED)}
    m["S21"] = {"H2O": water}
    m["S22"] = gas
    m["S23"] = eff

    # ---- duties, kW
    nd = distillate / MW["P4S10"]
    q_cond = (n_reflux + nd) * dh_cond * kw + nv * (h_vapour(T_REACTOR) - h_vapour(T_COND)) * kw \
        + n2_s / 3600 * CP_N2_COND * (T_REACTOR - T_COND)
    mass_loop = q_cond / (LOOP["cp"] * (LOOP["t_out"] - LOOP["t_in"]))          # kg/s
    rho_loop = LOOP["p"] * MW["N2"] / (R * 1000 * LOOP["t_in"])
    w: dict[str, float] = {}
    for k, (c, rho) in PUMPS.items():
        w[k] = sum(m["S1" if c == "P4" else "S3"].values()) / rho / 3600 * PUMP_DP / PUMP_ETA
    w["W3"] = HEAT_TRACE * f
    w["W4"] = mass_loop / rho_loop * LOOP["dp"] / LOOP["eta"]
    w["W5"] = E_FLAKER * f
    w["W6"] = E_COOLER * f
    w["W7"] = E_MILL * f
    rho_gas = P_ATM * MW["N2"] / (R * 1000 * T_PACK)                            # at the fan's suction
    w["W8"] = mass_gas / rho_gas * GAS["dp"] / GAS["eta"]
    w["W9"] = SCRUB["circ"] / 3600 * SCRUB["dp"] / SCRUB["eta"] + SCRUB["fan"]
    q = {
        "Q1": q_cond + w["W4"],
        "Q2": nd * (h_liquid(T_COND) - h_solid(T_FLAKE)) * kw + w["W5"],
        "Q3": nd * (h_solid(T_FLAKE) - h_solid(T_COOLED)) * kw + w["W6"],
        "Q4": q_mill - q_makeup + w["W8"],
    }
    info = {
        "n": n, "made": made, "vent": vent, "reflux": reflux, "reflux_ratio": reflux / distillate,
        "surplus_kW": surplus, "q_cond_kW": q_cond, "y_vent": y, "dh_cond": dh_cond,
        "dh_vap": h_vapour(T_REACTOR) - h_liquid(T_REACTOR), "h_feed": h_feed,
        "dh_rxn_298": HF_S, "dh_feed_to_liquid": h_liquid(T_COND) - h_feed,
        "dh_fusion": h_liquid(561.0) - h_solid(561.0), "loop_kg_s": mass_loop,
        "heat_above_320C_kWh_kg": q_cond / f,
        "gas_kg_h": mass_gas * 3600, "gas_t_cooler": T_PACK + w["W8"] / (mass_gas * GAS["cp"]),
    }
    return {"streams": m, "duties": {**q, **w}, "info": info}


def total(c: dict[str, float]) -> float:
    return sum(c.values())


FEEDS = ("S1", "S3", "S5", "S15", "S20", "S21")
OUTLETS = ("S6", "S17", "S18", "S22", "S23")
ATOMS = {
    "P4": {"P": 4}, "S8": {"S": 8}, "P4S10": {"P": 4, "S": 10}, "Na2HPO4": {"P": 1}, "NaHS": {"S": 1},
    "H2S": {"S": 1},
}


def element(c: dict[str, float], el: str) -> float:
    return sum(v / MW[k] * ATOMS.get(k, {}).get(el, 0) * A[el] for k, v in c.items())


def main() -> None:
    r = solve()
    m, d, i = r["streams"], r["duties"], r["info"]
    print("Streams, kg/h")
    for k, c in m.items():
        print(f"  {k:4s} {total(c):10.4f}  " + ", ".join(f"{a} {v:.4f}" for a, v in c.items()))
    for name, fn in (("mass", total), ("P", lambda c: element(c, "P")), ("S", lambda c: element(c, "S"))):
        x, z = sum(fn(m[s]) for s in FEEDS), sum(fn(m[s]) for s in OUTLETS)
        print(f"  plant {name}: in {x:.4f}, out {z:.4f}, difference {100 * (z - x) / x:.2e} %")
    print("Per kg of packed product")
    for lab, s in (("phosphorus", "S1"), ("sulfur", "S3"), ("caustic soda 50 %", "S20"), ("water", "S21"),
                   ("residue", "S6"), ("off-spec product", "S18"), ("scrubber effluent", "S23")):
        print(f"  {lab:20s} {total(m[s]) / PRODUCT:.6f} kg")
    print(f"  nitrogen             {(total(m['S5']) + total(m['S15'])) / PRODUCT:.6f} kg")
    print(f"  H2S to air           {m['S22']['H2S'] / PRODUCT:.3e} kg")
    print(f"  condenser vent loss  {i['vent'] / PRODUCT:.6f} kg (P4S10 {100 * i['y_vent']:.3f} mol% of the vent)")
    q = sum(v for k, v in d.items() if k.startswith("Q"))
    w = sum(v for k, v in d.items() if k.startswith("W"))
    print(f"  cooling {q / PRODUCT:.5f} kWh, electricity {w / PRODUCT:.5f} kWh")
    print("Heat, kJ per mol P4S10")
    print(f"  formation at 298 K {i['dh_rxn_298']:.1f}; molten feeds (60, 140 C) to liquid product at 335 C {i['dh_feed_to_liquid']:.1f}")
    print(f"  fusion {i['dh_fusion']:.1f}; vaporisation at 520 C {i['dh_vap']:.1f}; vapour at 520 C to liquid at 335 C {i['dh_cond']:.1f}")
    print(f"  reactor surplus {i['surplus_kW']:.1f} kW, reflux {i['reflux']:.1f} kg/h ({i['reflux_ratio']:.3f} kg/kg distillate)")
    print(f"  heat rejected at 320 C and above {i['heat_above_320C_kWh_kg']:.4f} kWh/kg; loop nitrogen {i['loop_kg_s']:.2f} kg/s")
    print(f"  mill loop nitrogen {i['gas_kg_h']:.0f} kg/h ({i['gas_kg_h'] / PRODUCT:.2f} kg/kg product), {GAS['t_in'] - 273.15:.0f} C to the mill, "
          f"{T_PACK - 273.15:.0f} C from it, {i['gas_t_cooler'] - 273.15:.0f} C to the cooler")
    print("Duties and powers, kW")
    for k, v in d.items():
        print(f"  {k} {v:.3f}")

    design: dict = {}
    for k, c in m.items():
        t = total(c)
        design[k] = {"flow": sig(t), "composition": {a: sig(v / t) for a, v in c.items()}}
    for k, v in d.items():
        design[k] = {"duty": sig(v)}
    write_balance_output({"design": design})


def sig(v: float, n: int = 7) -> float:
    return float(f"{v:.{n}g}")


def write_balance_output(cases):
    """With BALANCE_OUTPUT set, write the values the flowsheet cites from this script as JSON.

    The process library's balance-output contract (docs/adr/0027 of the library).
    """
    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}", "cases": cases}
        Path(target).write_text(json.dumps(doc, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
