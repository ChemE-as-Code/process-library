"""Steady design case. All screening assumptions are explained in DESIGN.md."""
import json
import os
from math import log, isclose
from pathlib import Path

import yaml

mw = {c["id"]: c["molar_mass"] for c in
      yaml.safe_load(Path("process/materials.yaml").read_text())["components"]}
fresh = 100.0  # kmol/h
conversion = 0.40
charge = fresh / conversion
recycle = charge - fresh
assert isclose(recycle, charge * (1 - conversion))
assert conversion < 1 - 0.437  # US3281483A, 400 C
# Primary and net secondary paths, respectively 2 T -> B + X, 3 T -> 2 B + C9.
heavy = fresh * 0.015 / 3
xylenes = (fresh - 3 * heavy) / 2
benzene = xylenes + 2 * heavy
split = dict(PX=0.24, MX=0.52, OX=0.24)
assert isclose(sum(split.values()), 1)
for t, b, x, h in [(7, 6, 8, 9), (8, 6, 10, 12)]:
    assert isclose(t * fresh, b * benzene + x * xylenes + h * heavy)

# Separator returns 99% of circulating gas internally. Balance shows the net purge.
gas = 2 * charge / 0.999
makeup = dict(H2=gas * 0.999 * 0.01, N2=gas * 0.001 * 0.01)
c8 = {i: xylenes * v for i, v in split.items()}
bottom = dict(**c8, TMB=heavy)
residue = dict(**bottom, TOL=recycle)
liquid = dict(**residue, BZ=benzene)
case = {}


def stream(tag, **moles):
    masses = {i: n * mw[i] for i, n in moles.items()}
    total = sum(masses.values())
    case[tag] = dict(flow=total, composition={i: m / total for i, m in masses.items()})


stream("S1", TOL=fresh)
stream("S2", **makeup)
stream("S3", TOL=recycle)
stream("S4", TOL=charge, **makeup)
stream("S5", **liquid, **makeup)
stream("S6", **makeup)
stream("S7", **liquid)
stream("S8", BZ=benzene)
stream("S9", **residue)
stream("S10", **bottom)
stream("S11", **c8)
stream("S12", TMB=heavy)
stream("S13", TOL=charge, **makeup)
stream("S14", **liquid, **makeup)
for ins, outs in [([1, 2, 3], [4]), ([4], [13]), ([13], [5]), ([5], [14]), ([14], [6, 7]),
                  ([7], [8, 9]), ([9], [3, 10]), ([10], [11, 12]),
                  ([1, 2], [6, 8, 11, 12])]:
    def total(ids):
        return sum(case[f"S{i}"]["flow"] for i in ids)
    assert isclose(total(ins), total(outs), abs_tol=0.1)

# kW, constant molar overflow. Neglect sensible heating.
steam = [250, benzene * 11 * 31000 / 3600, recycle * 4 * 33000 / 3600,
         xylenes * 4 * 36000 / 3600]
fuel = 0.25 * (charge * (175 * 360 + 33000) + gas * 29 * 360) / 3600
power = gas * 0.99 * 8.314 * 313 * log(25 / 22) / (3600 * 0.7) + 50
for i, q in enumerate(steam, 1):
    case[f"Q{i}"] = dict(duty=q)
case["Q5"] = dict(duty=fuel)
case["P1"] = dict(duty=power)
case["Q6"] = dict(duty=fuel + power)
for i, q in enumerate(steam, 7):
    case[f"Q{i}"] = dict(duty=q)
products = case["S8"]["flow"] + case["S11"]["flow"]
print("kg/h products", products, "benzene share", case["S8"]["flow"] / products)
print("per kg (T, makeup, steam, fired, power, cooling)",
      [v / products for v in (case["S1"]["flow"], case["S2"]["flow"],
                              sum(steam), fuel, power, sum(steam) + fuel + power)])
if path := os.getenv("BALANCE_OUTPUT"):
    Path(path).write_text(json.dumps(dict(contract="balance-output/1",
                                          script="scripts/balance.py", cases=dict(design=case))))
