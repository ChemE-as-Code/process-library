"""Steady design case in kmol/h, kg/h and kW. All estimates per DESIGN.md."""

import json
import math
import os
from pathlib import Path

mw = dict(
    PTA=166.132,
    MeOH=32.042,
    H2O=18.015,
    DMT=194.186,
    H2=2.016,
    DMCD=200.234,
    CHDM=144.214,
)
# C10H10O4 = 120.11 + 10.08 + 63.996
data = {}


def stream(tag, **mol):
    mass = {k: v * mw[k] for k, v in mol.items()}
    total = sum(mass.values())
    data[tag] = dict(flow=total, composition={k: v / total for k, v in mass.items()})


acid = 10
ring = acid * 0.99
ester = ring * 0.98
released = 2 * ester
recycle = released * 0.995
h_ring = 3 * ring * 1.05
h_ester = 4 * ester * 1.05
stream("S1", PTA=acid)
stream("S2", MeOH=2 * acid - recycle)
stream("S3", MeOH=recycle)
stream("S4", H2O=2 * acid)
stream("S5", DMT=acid)
stream("S6", H2=h_ring + h_ester)
stream("S7", H2=h_ring)
stream("S8", H2=h_ester)
stream("S9", DMT=acid - ring, DMCD=ring)
stream("S10", H2=h_ring - 3 * ring)
stream("S11", H2=h_ester - 4 * ester)
residue = dict(DMT=acid - ring, DMCD=ring - ester)
stream("S12", **residue, CHDM=ester, MeOH=released)
stream("S13", MeOH=released - recycle)
stream("S14", **residue, CHDM=ester)
stream("S15", CHDM=0.99 * ester)
stream("S16", **residue, CHDM=0.01 * ester)


def shortcut(alpha, z, xd, xb):
    """Saturated liquid feed pinch and Fenske total reflux limit."""
    y = alpha * z / (1 + (alpha - 1) * z)
    return (xd - y) / (y - z), math.log(xd * (1 - xb) / xb / (1 - xd)) / math.log(alpha)


columns = [
    shortcut(20, released / (released + acid), 0.999, 0.001),
    shortcut(3, ester / acid, 0.9999, 0.01 * ester / (acid - 0.99 * ester)),
]
# Isothermal compression with overall efficiency
power = (
    8.314
    * 310
    / 0.7
    * (h_ring * math.log(10000 / 2850) + h_ester * math.log(20000 / 2850))
    / 3600
)
for i, duty in enumerate(
    [
        power,
        ring * 205000 / 3600,
        ester * 130000 / 3600,
        20 * 41000 / 3600 + 250,
        released * 2 * 35000 / 3600,
        0.99 * ester * 3 * 60000 / 3600,
    ],
    1,
):
    data[f"Q{i}"] = dict(duty=duty)
for i in range(4, 7):
    data[f"Q{i + 3}"] = dict(duty=data[f"Q{i}"]["duty"] - (250 if i == 4 else 0))

if __name__ == "__main__":
    print(columns, data)
    if path := os.getenv("BALANCE_OUTPUT"):
        Path(path).write_text(
            json.dumps(
                {
                    "contract": "balance-output/1",
                    "script": "scripts/balance.py",
                    "cases": {"design": data},
                }
            )
        )
