"""Continuous equivalent per D-002. Stream masses in kg/h, duties in kW."""
import json
import os
from pathlib import Path

import yaml


def balance():
    materials = Path(__file__).resolve().parents[1] / "process/materials.yaml"
    mw = {c["id"]: c["molar_mass"] for c in yaml.safe_load(materials.read_text())["components"]}
    n = 12500 / mw["TIO2"]
    streams = {}

    def add(key, **kmol):
        mass = {k: v * n * mw[k] for k, v in kmol.items()}
        flow = sum(mass.values())
        streams[key] = dict(flow=flow, composition={k: v / flow for k, v in mass.items()})

    # Per kmol of pigment, D-002. Seven waters leave in the crystals.
    acid = 2.5
    carrier = acid * mw["ACID"] * (1 / 0.985 - 1) / mw["H2O"]
    spent_water = (acid - 1) * mw["ACID"] * (1 / 0.22 - 1) / mw["H2O"]
    add("S1", ORE=1)
    add("S2", ACID=acid, H2O=carrier)
    add("S3", H2O=spent_water + 7 - carrier)
    add("S4", TIT=1, FER=1, ACID=acid - 2, H2O=spent_water + 9)
    add("S5", COP=1)
    add("S6", TIT=1, ACID=acid - 2, H2O=spent_water + 2)
    add("S7", HYD=1)
    add("S8", ACID=acid - 1, H2O=spent_water)
    add("S9", H2O=1)
    add("S10", TIO2=1)
    add("S11", TIO2=1)
    add("S12", CAO=acid - 1)
    add("S13", GYP=acid - 1)
    add("S14", H2O=spent_water - (acid - 1))
    for key, gj_t in dict(P1=1.9, P2=1.3, P3=1.0, Q1=5.5, Q2=8.5, Q3=9.7).items():
        streams[key] = {"duty": gj_t * 12500 / 3.6}
    return streams


if __name__ == "__main__":
    data = balance()
    for key, values in data.items():
        print(key, values)
    if output := os.getenv("BALANCE_OUTPUT"):
        Path(output).write_text(json.dumps({"contract": "balance-output/1",
            "script": "scripts/balance.py", "cases": {"design": data}}))
