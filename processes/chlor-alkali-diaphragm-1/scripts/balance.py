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

# Stream ids of the flowsheet, in the order of `flows`.
IDS = [f"S{i}" for i in range(1, len(flows) + 1)]
# ASSUMED conditions (D1-D3): 363 K at the cell outlets, 308 K elsewhere, 105 kPa(a); liquid
# chlorine 263 K and 400 kPa(a), its noncondensables 400 kPa(a), hydrogen delivered at 140 kPa(a).
TEMPERATURE = {"Cell liquor": 363, "Wet chlorine": 363, "Wet hydrogen": 363, "Liquid chlorine": 263}
PRESSURE = {"Liquid chlorine": 400, "Noncondensables": 400, "Hydrogen": 140}


def balance_output():
    out = {}
    for sid, (title, value) in zip(IDS, flows.items()):
        if isinstance(value, dict):
            total = sum(value.values())
            out[sid] = {
                "flow": total,
                "composition": {k: v / total for k, v in value.items()},
                "temperature": TEMPERATURE.get(title, 308),
                "pressure": PRESSURE.get(title, 105),
            }
        else:
            out[sid] = {"duty": value}
    return out


if __name__ == "__main__":
    print(json.dumps(flows, indent=2))
    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": {"design": balance_output()}}
        Path(target).write_text(json.dumps(doc, indent=1), encoding="utf-8")
