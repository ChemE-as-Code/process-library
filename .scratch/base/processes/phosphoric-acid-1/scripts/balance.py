"""What core cannot calculate in the phosphoric acid plant (DESIGN.md D-008).

`cheme process propagate --fill` solves the material balance from process/flowsheet.yaml: the
attack (A1, A1C, A2), the fluorine reactions (F1, F2), the evaporator's SiF4 release (DEC) and the
fluorine scrubber (FSA) as conversion reactors, the three filter sections as specified cake filters
with displacement washes, the separators by their recoveries, two recycles and six design
specifications. No property package covers a concentrated acid slurry with solids (L-2), so
propagate writes no duty. This script reads the streams propagate wrote and gives:

- the water the vacuum flash cooler V-202 must evaporate to hold the attack slurry at 348.15 K
  (the adiabatic energy balance of the attack tanks and the flash cooler), as the share of the
  water in S9 that V-202's recovery must send to the vapour. That share is an input of propagate:
  run propagate and this script in turn until they agree (L-3); the script fails when they differ
  by more than 0.5 % of the vapour;
- the duties (kW): Q1 the flash cooler condenser, Q2 the evaporator's steam, Q3 the evaporator
  condenser, Q4 the product acid cooler; the power P1 of the ball mill and P2 of the rest of the
  plant.

One enthalpy basis: every species at 298.15 K in the state the heats of reaction use (the acids as
pure liquids, the minerals as solids, water liquid, CO2 and the fluorine gases as gases), with
constant heat capacities; water vapour from the liquid through IAPWS-95's heat of vaporisation at
its temperature. Left out (L-2): the heats of solution and dilution of the acids in the liquor and
the heat of concentration in the evaporator, the reaction heats of F1, DEC and FSA (no open
formation enthalpy of H2SiF6 read) and the boiling point elevation's effect on the vapour's
enthalpy beyond its temperature.

Data (DESIGN.md SRC-6 to SRC-8, single facts, library ADR 0037):
- heat capacities at 298.15 K, J/(mol K): fluorapatite 375.94, fluorite 67.68, calcite 83.47,
  quartz 44.59 (Robie and Hemingway 1995, SRC-7); gypsum 195.8 (46.8 cal/(mol K), Perry's table in
  chemicals 1.5.2, SRC-6), dicalcium phosphate dihydrate taken equal to gypsum (ASSUMED);
  H3PO4(l) 145.0, H2SO4(l) 138.9, H2O(l) 75.3, CO2(g) 37.1, SiF4(g) 73.6 (CRC in chemicals 1.5.2);
  HF and H2SiF6 dissolved taken as water per mole (ASSUMED, small flows);
- water (IAPWS-95 via CoolProp 8.0.0, SRC-8): heat of vaporisation 2320.57 kJ/kg at 348.15 K and
  2295.31 kJ/kg at 358.15 K; LP steam at 300 kPa(a) condenses at 406.67 K giving 2163.46 kJ/kg.

Run: cheme run scripts/balance.py (prints the table; writes the balance-output JSON of the
library's ADR 0027 when BALANCE_OUTPUT names a file).
"""

from __future__ import annotations

import json
import math
import os
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
T0 = 298.15

# kJ/(kmol K), see the docstring
CP = {"FAP": 375.94, "CAF2": 67.68, "CACO3": 83.47, "SIO2": 44.59, "GANG": 44.59, "GYP": 195.8,
      "DCPD": 195.8, "H3PO4": 145.0, "H2SO4": 138.9, "H2O": 75.3, "H2SIF6": 75.3, "HF": 75.3,
      "CO2": 37.1, "SIF4": 73.6}
HVAP_348 = 2320.57 * 18.015  # kJ/kmol water at 348.15 K
HVAP_358 = 2295.31 * 18.015  # kJ/kmol water at 358.15 K
STEAM_LATENT = 2163.46  # kJ/kg, LP steam at 300 kPa(a)

# design choices (DESIGN.md D-008)
T_SLURRY = 348.15  # given: 75 C, the middle of the DH's 70-80 C
GRIND_KWH_PER_T_ROCK = 16.5  # the middle of the BREF's 15-18 kWh/t rock (SRC-1, 5.2.2.2)
PLANT_KWH_PER_T_P2O5 = 180.0  # EFMA's upper end, the end with grinding (SRC-2, 4.1)
P2O5_PER_H3PO4 = 141.943 / (2 * 97.994)


def load():
    flowsheet = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))
    materials = yaml.safe_load((ROOT / "process/materials.yaml").read_text(encoding="utf-8"))
    reactions = yaml.safe_load((ROOT / "process/reactions.yaml").read_text(encoding="utf-8"))
    comps = {c["id"]: c for c in materials["components"]}
    streams = {s["id"]: s for s in flowsheet["streams"] if s.get("kind") != "energy"}
    steps = {s["id"]: s for s in flowsheet["steps"]}
    rx = {r["id"]: r for r in reactions["reactions"]}
    return comps, streams, steps, rx


def kmol(stream, comps):
    """Component flows, kmol/h, of a stream as propagate wrote it."""
    st = stream["state"]["design"]
    flow = st["flow"]["value"]
    comp = st["composition"]
    x = comp["values"]
    if comp["basis"] == "mole_fraction":
        mw = sum(x[c] * comps[c]["molar_mass"] for c in x)
        total = flow / mw
        return {c: total * x[c] for c in x if x[c] > 0}
    return {c: flow * x[c] / comps[c]["molar_mass"] for c in x if x[c] > 0}


def temp(stream):
    return stream["state"]["design"]["temperature"]["value"]


def sensible(flows, t):
    """kW above 298.15 K at constant heat capacity."""
    return sum(n * CP[c] * (t - T0) for c, n in flows.items()) / 3600.0


def main() -> None:
    comps, streams, steps, rx = load()

    def f(sid):
        return kmol(streams[sid], comps)

    def kg(sid):
        return streams[sid]["state"]["design"]["flow"]["value"]

    # --- attack tanks and flash cooler (adiabatic): extents from the converted keys
    s5, s6 = f("S5"), f("S6")
    xi = {
        "A1": rx["A1"]["conversion"]["value"] * s5["FAP"],
        "A1C": rx["A1C"]["conversion"]["value"] * s5["FAP"],
        "A2": rx["A2"]["conversion"]["value"] * s5.get("CACO3", 0.0),
        "F2": rx["F2"]["conversion"]["value"] * s6["HF"] / 2.0,
    }
    dh = {k: rx[k]["heat_of_reaction"]["value"] for k in ("A1", "A2", "F2")}
    dh["A1C"] = dh["A1"]  # ASSUMED: per mol of apatite as A1 (no open enthalpy of brushite read)
    q_reaction = -sum(xi[k] * dh[k] for k in xi) / 3600.0  # kW released

    h_in = sensible(f("S2"), temp(streams["S2"])) + sensible(f("S3"), temp(streams["S3"])) \
        + sensible(f("S4"), temp(streams["S4"]))
    # out: the off-gas S8 and everything of S9 at the slurry temperature, all water liquid
    h_out_liquid = sensible(f("S8"), T_SLURRY) + sensible(f("S9"), T_SLURRY)
    n_vap = (h_in + q_reaction - h_out_liquid) * 3600.0 / HVAP_348  # kmol/h of water
    water_s9 = f("S9")["H2O"]
    share = n_vap / water_s9
    v202 = steps["V202"]["recovery"]["outlets"]["vap"]["H2O"]
    vap_now = f("S10")["H2O"]

    # --- condensers, evaporator, product cooler
    s10, s14, s29, s31, s32, s33 = f("S10"), f("S14"), f("S29"), f("S31"), f("S32"), f("S33")
    t_cond = temp(streams["S25"])
    q1 = s10["H2O"] * (HVAP_348 + CP["H2O"] * (T_SLURRY - t_cond)) / 3600.0 \
        + sum(n * CP[c] * (T_SLURRY - t_cond) for c, n in s10.items() if c != "H2O") / 3600.0
    t_ev = temp(streams["S32"])
    h14 = sensible(s14, temp(streams["S14"]))
    q2 = sensible(s32, t_ev) + sensible(s29, t_ev) + sensible(s31, t_ev) \
        + s31["H2O"] * HVAP_358 / 3600.0 - h14
    steam = q2 * 3600.0 / STEAM_LATENT  # kg/h
    s39 = f("S39")
    q3 = s39["H2O"] * (HVAP_358 + CP["H2O"] * (t_ev - t_cond)) / 3600.0 \
        + sum(n * CP[c] * (t_ev - t_cond) for c, n in s39.items() if c != "H2O") / 3600.0
    q4 = sensible(s32, t_ev) - sensible(s33, temp(streams["S33"]))

    # --- power
    rock_t = kg("S1") / 1000.0
    p2o5_t = s33["H3PO4"] * comps["H3PO4"]["molar_mass"] * P2O5_PER_H3PO4 / 1000.0
    p1 = GRIND_KWH_PER_T_ROCK * rock_t
    # rounded down to 0.1 kW, so that the plant's total stays at (not above) 180 kWh/t
    p2 = math.floor((PLANT_KWH_PER_T_P2O5 * p2o5_t - p1) * 10.0) / 10.0

    out = {"Q1": q1, "Q2": q2, "Q3": q3, "Q4": q4, "P1": p1, "P2": p2}
    result = {k: {"duty": round(v, 1)} for k, v in out.items()}

    print(f"P2O5 in the product {p2o5_t * 1000:.1f} kg/h; rock {rock_t:.3f} t/h")
    print(f"attack: extents A1 {xi['A1']:.3f}, A1C {xi['A1C']:.3f}, A2 {xi['A2']:.3f}, "
          f"F2 {xi['F2']:.3f} kmol/h; heat released {q_reaction:.1f} kW "
          f"({q_reaction * 3.6 / p2o5_t:.0f} MJ/t P2O5)")
    print(f"feeds' sensible heat {h_in:.1f} kW, products' at {T_SLURRY} K {h_out_liquid:.1f} kW")
    print(f"flash cooler: water to evaporate {n_vap * 18.015:.0f} kg/h = {share:.5f} of S9's water "
          f"(V-202 recovery now {v202}, giving {vap_now * 18.015:.0f} kg/h)")
    print(f"evaporator: water {s31['H2O'] * 18.015:.0f} kg/h, duty {q2:.1f} kW, LP steam "
          f"{steam:.0f} kg/h = {steam / 1000 / p2o5_t:.3f} t/t P2O5")
    print(f"cooling water: Q1 {q1:.1f} + Q3 {q3:.1f} + Q4 {q4:.1f} kW = "
          f"{(q1 + q3 + q4) / p2o5_t:.0f} kWh/t P2O5")
    print(f"power: mill {p1:.1f} kW, rest {p2:.1f} kW")
    for k in sorted(result):
        print(k, result[k])
    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": {"design": result}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")
    if abs(n_vap - vap_now) > 0.005 * n_vap:
        raise SystemExit(f"V-202's water recovery must be {share:.4f} (now {v202}): set it in "
                         "process/flowsheet.yaml and rerun propagate (L-3)")


if __name__ == "__main__":
    main()
