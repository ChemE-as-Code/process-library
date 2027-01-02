"""Design flows in kg/h and duties in kW. See DESIGN.md D1–D3.

Prints the component flows by stream title. With BALANCE_OUTPUT set, it also writes the
values the flowsheet cites (balance-output/1, library ADR 0027): total flow, mass fractions,
the ASSUMED temperatures and pressures of D1-D3, and the duties, by stream id.
"""
import json
import os
from pathlib import Path

chlorine = 12500
extent = chlorine / 70.906
base = 2 * extent * 39.997
converted = 2 * extent * 58.443
liquor = base / 0.105
salt = liquor * 0.15
water = liquor - base - salt
residual = 0.02 * base
evaporated = water - 0.98 * base
# Remaining current splits water. Oxygen leaves at the condenser.
efficiency = 0.97
oxygen = extent * (1 / efficiency - 1) / 2
hydrogen = (extent + 2 * oxygen) * 2.016
brine_water = water + (2 * extent + 2 * oxygen) * 18.015 + 7000
calcium = (converted + residual) * 0.003 / 136.14
acid = 200
flows = {
    "Fresh salt": dict(NaCl=converted + residual, CaSO4=calcium * 136.14),
    "Makeup": dict(H2O=brine_water - evaporated - 3800 - 3000),
    "Soda ash": dict(Na2CO3=calcium * 105.99),
    "Cake": dict(CaCO3=calcium * 100.09),
    "Sulfate bleed": dict(Na2SO4=calcium * 142.04),
    "Brine": dict(NaCl=converted + salt, H2O=brine_water, Na2SO4=calcium * 142.04),
    "Cell liquor": dict(NaCl=salt, NaOH=base, H2O=water, Na2SO4=calcium * 142.04),
    "Recovered crystals": dict(NaCl=salt - residual),
    "Condensate": dict(H2O=evaporated),
    "Caustic": dict(NaOH=base, NaCl=residual, H2O=0.98 * base),
    "Wet chlorine": dict(Cl2=chlorine, O2=oxygen * 31.998, H2O=4000),
    "Cooler return": dict(H2O=3800),
    "Dry gas": dict(Cl2=chlorine, O2=oxygen * 31.998),
    "Drying acid": dict(H2SO4=acid * 0.98, H2O=acid * 0.02),
    "Spent acid": dict(H2SO4=acid * 0.98, H2O=acid * 0.02 + 200),
    "Liquid chlorine": dict(Cl2=chlorine),
    "Noncondensables": dict(O2=oxygen * 31.998),
    "Wet hydrogen": dict(H2=hydrogen, H2O=3000),
    "Hydrogen return": dict(H2O=3000),
    "Hydrogen": dict(H2=hydrogen),
    "Rectifier AC": 2770 * chlorine / 1000,
    "Auxiliary power": 167 * chlorine / 1000,
    "Refrigeration": 60 * chlorine / 1000,
    "Steam heat": base * 2.627 * 2000 / 3600,
    "Hydrogen blower": 10 * chlorine / 1000,
}

# Design temperature (K) and absolute pressure (kPa) at non-ambient conditions.
conditions = {
    "Cell liquor": (363, 105),
    "Wet chlorine": (363, 105),
    "Liquid chlorine": (263, 400),
    "Noncondensables": (308, 400),
    "Wet hydrogen": (363, 105),
    "Hydrogen": (308, 140),
}


def design_state(name, value):
    if not isinstance(value, dict):
        return {"duty": value}
    temperature, pressure = conditions.get(name, (308, 105))
    total = sum(value.values())
    return {
        "temperature": temperature,
        "pressure": pressure,
        "flow": total,
        "composition": {species: mass / total for species, mass in value.items()},
    }


def balance_output():
    design = {
        "S1": "Fresh salt",
        "S2": "Makeup",
        "S3": "Soda ash",
        "S4": "Cake",
        "S5": "Sulfate bleed",
        "S6": "Brine",
        "S7": "Cell liquor",
        "S8": "Recovered crystals",
        "S9": "Condensate",
        "S10": "Caustic",
        "S11": "Wet chlorine",
        "S12": "Cooler return",
        "S13": "Dry gas",
        "S14": "Drying acid",
        "S15": "Spent acid",
        "S16": "Liquid chlorine",
        "S17": "Noncondensables",
        "S18": "Wet hydrogen",
        "S19": "Hydrogen return",
        "S20": "Hydrogen",
        "S21": "Rectifier AC",
        "S22": "Auxiliary power",
        "S23": "Refrigeration",
        "S24": "Steam heat",
        "S25": "Hydrogen blower",
    }
    return {sid: design_state(name, flows[name]) for sid, name in design.items()}


if __name__ == "__main__":
    print(json.dumps(flows, indent=2))
    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": {"design": balance_output()}}
        Path(target).write_text(json.dumps(doc, indent=1), encoding="utf-8")
