"""ASSUMED coal assay and extents in kg/h, rounded atomic weights (DESIGN.md)."""
import json
import os
from pathlib import Path


def balance():
    # Volatiles represented by methane, CO and sulfur equivalents.
    coal = dict(C=650, CH4=150, CO=110, S=5, H2O=45, ASH=40)
    char = dict(C=coal["C"], ASH=coal["ASH"])
    vapour = {k: v for k, v in coal.items() if k not in char}
    water = 600
    extent = char["C"] * 0.4 / 12
    product = dict(C=char["C"] - 12 * extent, ASH=char["ASH"] - 0.01)
    gas = dict(CO=28 * extent, H2=2 * extent, H2O=water - 18 * extent, ASH=0.01)
    methane = vapour["CH4"] / 16
    co = (vapour["CO"] + gas["CO"]) / 28
    sulfur = vapour["S"] / 32
    no2 = 1 / 46
    oxygen = 2 * methane + (co + extent) / 2 + sulfur + no2
    air = dict(O2=32 * oxygen * 1.2, N2=28 * oxygen * 1.2 * 3.76)
    stack = dict(CO2=44 * (methane + co), SO2=64 * sulfur, NO2=46 * no2,
                 H2O=gas["H2O"] + vapour["H2O"] + 18 * (2 * methane + extent),
                 N2=air["N2"] - 14 * no2, O2=air["O2"] - 32 * oxygen, ASH=gas["ASH"])
    streams = {}
    for i, mix in enumerate([coal, char, vapour, dict(H2O=water), gas, product, air, stack], 1):
        mass = sum(mix.values())
        streams[f"S{i}"] = dict(flow=mass, composition={k: v / mass for k, v in mix.items()})
    streams["P1"] = dict(duty=55)
    streams["P2"] = dict(duty=80)
    streams["P3"] = dict(duty=80)
    # MJ/h, lower heating values and useful heat fraction (ASSUMED).
    recovered = 0.55 * (802 * methane + 283 * co + 242 * extent + 297 * sulfur)
    surplus = recovered - 131 * extent - 4.2 * water - 2000
    return streams, surplus


if __name__ == "__main__":
    streams, surplus = balance()
    print(f"Heat surplus {surplus:.2f} MJ/h")
    if path := os.getenv("BALANCE_OUTPUT"):
        Path(path).write_text(json.dumps({"contract": "balance-output/1",
                                          "script": "scripts/balance.py",
                                          "cases": {"design": streams}}))
