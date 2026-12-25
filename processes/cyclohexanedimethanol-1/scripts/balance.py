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


# Two-point Clausius-Clapeyron fits and NIST methanol Antoine (D-004).
def psat(t):
    def fit(tb, tref, pref):
        b = math.log(101.325 / pref) / (1 / tref - 1 / tb)
        return 101.325 * math.exp(b * (1 / tb - 1 / t))

    return dict(
        CHDM=fit(556, 459.5, 5.3),
        DMCD=fit(536, 405.2, 1.5),
        DMT=13.332 * math.exp(62000 / 8.314 * (1 / 481.15 - 1 / t)),
    )


def bubble(pressure, mol):
    low, high = 420, 550
    for _ in range(50):
        t = (low + high) / 2
        p = psat(t)
        if sum(n * p[k] for k, n in mol.items()) < pressure * sum(mol.values()):
            low = t
        else:
            high = t
    return t


bottoms = [bubble(40, dict(residue, CHDM=ester)), bubble(5.3, dict(CHDM=ester))]
methanol_top = 33.50 + 1581.341 / (5.20409 - math.log10(0.4))
p2 = psat(bottoms[1])
ester_top = bubble(5.3, dict(residue, CHDM=0.01 * ester))
alpha1 = 100 * 10 ** (5.15853 - 1569.613 / (500 - 34.846)) / max(psat(500).values())
alpha2 = min(p2[k] for k in residue) / p2["CHDM"]
lights = sum(residue.values())
distillate = lights + 0.01 * ester
columns = [
    shortcut(alpha1, released / (released + acid), 0.999, 0.001),
    shortcut(alpha2, lights / acid, lights / distillate, 0.0001),
]
reflux = [1, 150]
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
        released * (1 + reflux[0]) * 35000 / 3600,
        distillate * (1 + reflux[1]) * 60000 / 3600,
    ],
    1,
):
    data[f"Q{i}"] = dict(duty=duty)
for i in range(4, 7):
    data[f"Q{i + 3}"] = dict(duty=data[f"Q{i}"]["duty"] - (250 if i == 4 else 0))

if __name__ == "__main__":
    print(bottoms, methanol_top, alpha1, alpha2, columns, data)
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
