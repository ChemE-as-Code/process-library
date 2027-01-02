"""Steady design case, kmol per kmol ash-free coal before scaling (D-002/003)."""
import json
import math
import os
import re
from pathlib import Path

# Rounded atomic masses as in the library registry, kg/kmol.
ATOMS = dict(C=12.011, H=1.008, O=15.999, N=14.007, S=32.06, Si=28.085)
FORMULAS = dict(FUEL="C100H80O10N2S", ASH="SiO2", MEOH="CH4O")
FORMULAS.update({x: x for x in "H2O O2 N2 CO CO2 H2 H2S".split()})
COUNTS = {k: {a: int(n or 1) for a, n in re.findall(r"([A-Z][a-z]?)(\d*)", f)}
          for k, f in FORMULAS.items()}
MW = {k: sum(ATOMS[a] * n for a, n in counts.items()) for k, counts in COUNTS.items()}


def balance():
    x, recycle = 0.60, 0.96
    shift = (2 * 90 - 60) / 3
    fresh = 90 - shift
    circulating = fresh / (1 - (1 - x) * recycle)
    methanol = circulating * x
    purge = fresh - methanol
    inert = 1 / (1 - recycle)
    scale = 225000 / (methanol * MW["MEOH"])
    air_n = 1.5 * purge * 79 / 21
    streams = {}
    totals = {}

    def stream(key, start, end, **moles):
        mass = {k: n * MW[k] * scale for k, n in moles.items()}
        flow = sum(mass.values())
        streams[key] = dict(flow=flow, composition={k: v / flow for k, v in mass.items()})
        for node, sign in ((start, -1), (end, 1)):
            if node is None:
                continue
            row = totals.setdefault(node, dict.fromkeys([*ATOMS, "mass"], 0.0))
            row["mass"] += sign * flow
            for k, n in moles.items():
                for a, count in COUNTS[k].items():
                    row[a] += sign * n * count * scale

    def gas(co, nitrogen=1, **rest):
        return dict(CO=co, H2=2 * co, N2=nitrogen, **rest)

    stream("S1", None, "Mill", FUEL=1, ASH=2.5, H2O=8)
    stream("S2", None, "Mill", H2O=45)
    stream("S3", "Mill", "Gas", FUEL=1, ASH=2.5, H2O=53)
    stream("S4", None, "Gas", O2=39.5)
    stream("S5", None, "Gas", H2O=67)
    stream("S6", "Gas", None, ASH=2.5)
    stream("S7", "Gas", "Shift", CO=90, H2=60, CO2=10, H2S=1, N2=1, H2O=99)
    stream("S8", "Shift", "Wash", **gas(fresh, CO2=10+shift, H2S=1, H2O=99-shift))
    stream("S9", "Wash", None, CO2=10+shift)
    stream("S10", "Wash", None, H2S=1)
    stream("S11", "Wash", None, H2O=99-shift-0.1)
    stream("S12", "Wash", "Mix", **gas(fresh, H2O=0.1))
    stream("S13", "Mix", "Reactor", **gas(circulating, inert, H2O=0.1))
    stream("S14", "Reactor", "Flash", **gas(circulating-methanol, inert, MEOH=methanol, H2O=0.1))
    stream("S15", "Flash", "Split", **gas(circulating-methanol, inert))
    stream("S16", "Split", "Mix", **gas(circulating-fresh, inert-1))
    stream("S17", "Split", "Burn", **gas(purge))
    stream("S18", None, "Burn", O2=1.5*purge, N2=air_n)
    stream("S19", "Burn", None, CO2=purge, H2O=2*purge, N2=1+air_n)
    stream("S20", "Flash", "Column", MEOH=methanol, H2O=0.1)
    stream("S21", "Column", None, MEOH=methanol)
    stream("S22", "Column", None, H2O=0.1)
    for node, row in totals.items():
        for key, residual in row.items():
            assert math.isclose(residual, 0, abs_tol=1e-8), (node, key, residual)
    print("kg/kg coal, direct CO2:", streams["S1"]["flow"]/225000,
          (50+purge)*MW["CO2"]*scale/225000)
    return streams


if __name__ == "__main__":
    case = balance()
    if path := os.getenv("BALANCE_OUTPUT"):
        Path(path).write_text(json.dumps({"contract": "balance-output/1",
            "script": "scripts/balance.py", "cases": {"design": case}}))
