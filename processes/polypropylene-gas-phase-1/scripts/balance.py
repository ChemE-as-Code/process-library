"""Steady gas loop, kg/h and kW. ASSUMED inputs and simplifications in DESIGN.md."""
import json
import os
from pathlib import Path


def balance():
    pellets = 300_000_000 / 8000
    repeat = pellets / (1 + 2.016 / (1500 * 42.081))
    bound = pellets - repeat
    propane, hydrogen = 0.05, 0.00004
    propylene = 1 - propane - hydrogen
    # Fresh propane = vent propane, fresh propylene = repeat + vent propylene.
    fresh = repeat / (0.999 - 0.001 * propylene / propane)
    loss = fresh * 0.001 / propane
    recycle = 40 * pellets
    sweep = 0.02 * pellets
    result = {}

    def stream(name, **mass):
        total = sum(mass.values())
        result[name] = dict(flow=total, composition={k: v / total for k, v in mass.items()})

    gas = dict(PROP=propylene, PRPN=propane, H2=hydrogen)
    trapped = {k: v * loss for k, v in gas.items()}
    solid = dict(PP=repeat, HEND=bound)
    for name in ("S1", "S11"):
        stream(name, PROP=fresh * 0.999, PRPN=fresh * 0.001)
    stream("S2", H2=bound + trapped["H2"])
    for name in ("S3", "S4", "S5"):
        stream(name, **{k: v * recycle for k, v in gas.items()})
    stream("S6", **solid, **trapped)
    stream("S7", N2=sweep)
    stream("S8", N2=sweep, **trapped)
    stream("S9", **solid)
    stream("S10", **solid)
    volume = recycle / 42.1 * 8.314 * 348 / 1500
    power = volume * 70 / (3600 * 0.75)
    for name, duty in dict(P1=power, Q1=power + repeat * 2400 / 3600,
                           Q2=40 * pellets / 1000, P2=190 * pellets / 1000,
                           Q3=160 * pellets / 1000, Q4=fresh * 400 / 3600).items():
        result[name] = dict(duty=duty)
    return result


if __name__ == "__main__":
    data = balance()
    print(json.dumps(data, indent=2))
    if path := os.environ.get("BALANCE_OUTPUT"):
        Path(path).write_text(json.dumps({"contract": "balance-output/1",
            "script": "scripts/balance.py", "cases": {"design": data}}))
