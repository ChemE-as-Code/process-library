"""Independent design balance in kg/h and kW. ASSUMED inputs in DESIGN.md."""
import json
import os
from pathlib import Path

import yaml


def balance():
    materials = yaml.safe_load((Path(__file__).parents[1] / "process/materials.yaml").read_text())
    mw = {c["id"]: c["molar_mass"] for c in materials["components"]}
    hf = {c["id"]: c["ideal_gas"]["dHf_298"] for c in materials["components"]}
    fresh, conversion, selectivity = 5000, 0.80, 0.93  # US20210206890A1, see DESIGN.md
    slip = 0.1
    reacted = fresh - slip
    inlet = reacted / conversion
    recycle = inlet - reacted - slip
    assert abs(inlet - fresh - recycle) < 1e-8
    butene = reacted * selectivity
    heavy = reacted - butene
    # C and H both scale with ethylene equivalents.
    equivalents = 2 * butene / mw["C4"] + 3 * heavy / mw["C6"]
    assert abs(equivalents - reacted / mw["ETY"]) < 1e-6
    heat = (reacted / mw["ETY"] * hf["ETY"] - butene / mw["C4"] * hf["C4"]
            - heavy / mw["C6"] * hf["C6"]) / 3600
    product = butene + slip
    steam = product * 3 * 330 / 3600
    power = recycle * 0.04
    print("kg/h product, C6+, recycle", product, heavy, recycle)
    print("per kg ethylene, C6+, steam, power, cooling", fresh/product, heavy/product,
          steam/product, power/product, (steam+power+heat)/product)
    flows = [fresh, inlet, inlet, inlet, recycle, fresh, product, heavy]
    out = {f"S{i}": {"flow": round(v, 6)} for i, v in enumerate(flows, 1)}
    pure = {"ETY": 1.0}
    mixed = {"ETY": recycle / inlet + slip / inlet, "C4": butene / inlet, "C6": heavy / inlet}
    compositions = [pure, pure, mixed, mixed, pure,
                    {"ETY": slip/fresh, "C4": butene/fresh, "C6": heavy/fresh},
                    {"ETY": slip/product, "C4": butene/product}, {"C6": 1.0}]
    for i, composition in enumerate(compositions, 1):
        out[f"S{i}"]["composition"] = composition
    for key, value in zip(["Q1", "P1", "Q2", "Q3", "Q4"], [heat, power, power, steam, steam]):
        out[key] = {"duty": round(value, 4)}
    return out


if __name__ == "__main__":
    result = balance()
    print(result)
    if path := os.getenv("BALANCE_OUTPUT"):
        Path(path).write_text(json.dumps({"contract": "balance-output/1",
            "script": "scripts/balance.py", "cases": {"design": result}}))
