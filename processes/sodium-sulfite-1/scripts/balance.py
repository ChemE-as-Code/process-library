"""Steady design, kg/h and kW. ASSUMED splits and thermal basis in DESIGN.md."""

import json
import os
from pathlib import Path

# Rounded atomic weights. One mole of carbonate per mole of either salt.
mw = dict(
    S=32.06,
    O2=32,
    N2=28.02,
    SO2=64.06,
    CO2=44.01,
    ASH=105.99,
    SULFITE=126.04,
    SULFATE=142.04,
    H2O=18.016,
)
product = dict(SULFITE=982, SULFATE=18)
purge = dict(SULFITE=24, SULFATE=2, H2O=74)
recycle = {k: 10 * v for k, v in purge.items()}
oxidized = (product["SULFATE"] + purge["SULFATE"]) / mw["SULFATE"]
converted = (product["SULFITE"] + purge["SULFITE"]) / mw["SULFITE"] + oxidized
burn = converted / 0.999
polish = converted - 0.99 * burn
oxygen = burn * 1.25
air = dict(O2=oxygen * 32, N2=oxygen * 79 / 21 * 28.02)
gas = dict(O2=(oxygen - burn) * 32, N2=air["N2"], SO2=burn * 64.06)
tail = dict(
    gas,
    SO2=gas["SO2"] * 0.01,
    CO2=(converted - polish) * 44.01,
    O2=gas["O2"] - oxidized * 16,
)
vent = dict(tail, SO2=(burn - converted) * 64.06, CO2=converted * 44.01)
water = 1600
cake_water = 50
evap = water - purge["H2O"] - cake_water
slurry = {k: recycle[k] + purge[k] + product.get(k, cake_water) for k in recycle}
recovered = burn * 297000 * 0.65 / 3600
heat = (
    evap * 2260 / 3600 + sum(slurry.values()) * 3 * 43 / 3600 + evap * 4.2 * 43 / 3600
)
assert heat > recovered
streams = {}


def add(tag, start, end, title, masses, temp=25):
    if isinstance(masses, dict):
        flow = sum(masses.values())
        data = dict(
            flow=flow,
            temperature=temp + 273.15,
            pressure=101.325,
            composition={k: v / flow for k, v in masses.items()},
        )
    else:
        data = dict(duty=masses)
    streams[tag] = start, end, title, data


add("S1", "SULF", "B101", "Liquid sulfur", dict(S=burn * 32.06), 150)
add("S2", "AIR", "B101", "Dry air", air)
add("S3", "B101", "E101", "Boiler exit", gas, 350)
add("S4", "E101", "R101", "Cooled gas", gas, 80)
add("S5", "ASH", "R101", "Soda ash", dict(ASH=converted * 105.99))
add("S6", "WATER", "R101", "Makeup", dict(H2O=water))
add("S7", "R101", "T101", "Tail gas", tail, 60)
add("S8", "R101", "T101", "Alkaline slipstream", dict(ASH=polish * 105.99, H2O=50), 60)
add("S9", "T101", "R101", "Scrubber return", dict(SULFITE=polish * 126.04, H2O=50), 60)
add("S10", "T101", "STACK", "Scrubbed gas", vent, 60)
add(
    "S11",
    "R101",
    "C101",
    "Neutralised liquor",
    dict(slurry, H2O=slurry["H2O"] + evap),
    60,
)
add("S12", "C101", "F101", "Crystal slurry", slurry, 103)
add("S13", "C101", "VAP", "Evaporated water", dict(H2O=evap), 103)
add("S14", "F101", "R101", "Mother liquor", recycle, 60)
add("S15", "F101", "WW", "Purge", purge, 60)
add("S16", "F101", "D101", "Wet cake", dict(product, H2O=cake_water), 60)
add("S17", "D101", "SALT", "Anhydrous salt", product, 80)
add("S18", "D101", "VAP", "Cake moisture", dict(H2O=cake_water), 100)
add("Q1", "B101", "C101", "Recovered heat", recovered)
add("Q2", "LPS", "C101", "Trim steam", heat - recovered)
add("Q3", "LPS", "D101", "Drying heat", cake_water * 2260 / 3600 / 0.75)
add("P1", "POWER", "R101", "Site drives", 100)

add("Q4", "E101", "CW", "Gas cooling", sum(gas.values()) * 1.05 * 270 / 3600)
add("Q5", "T101", "CW", "Scrubber heat removal", polish * 100000 / 3600)

atoms = dict(
    S=[0, 1, 0, 0],
    O2=[0, 0, 0, 2],
    N2=[0] * 4,
    SO2=[0, 1, 0, 2],
    CO2=[0, 0, 1, 2],
    ASH=[2, 0, 1, 3],
    SULFITE=[2, 1, 0, 3],
    SULFATE=[2, 1, 0, 4],
    H2O=[0, 0, 0, 1],
)
for node in ["B101", "E101", "R101", "T101", "C101", "F101", "D101"]:
    residual = [0.0] * 5
    for start, end, _, data in streams.values():
        signed = data.get("flow", 0) * ((end == node) - (start == node))
        residual[0] += signed
        for key, fraction in data.get("composition", {}).items():
            for i, count in enumerate(atoms[key], 1):
                residual[i] += signed * fraction * count / mw[key]
    assert max(map(abs, residual)) < 1e-8, (node, residual)

if __name__ == "__main__":
    case = {k: v[3] for k, v in streams.items()}
    print(json.dumps(case, indent=2))
    if path := os.getenv("BALANCE_OUTPUT"):
        Path(path).write_text(
            json.dumps(
                dict(
                    contract="balance-output/1",
                    script="scripts/balance.py",
                    cases=dict(design=case),
                )
            )
        )
