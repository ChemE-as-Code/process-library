"""FCC gas plant extension. Units kg/h, kmol/h and kW. See DESIGN.md."""
import json
import math
import os
from pathlib import Path

MW = dict(C3H6=42.081, C3H8=44.097, IC4=58.124, NC4=58.124, C4H8=56.108)
# fcc-1 S23, rounded mole fractions. Normalise through total mass.
Z = dict(C3H6=.28003, C3H8=.114531, IC4=.210866, NC4=.0768654, C4H8=.317707)


def mass(n):
    return sum(n[k] * MW[k] for k in MW)


def stages(feed, top, bottom, alpha, reflux):
    """Binary McCabe-Thiele screen with a saturated liquid feed (D-002)."""
    pinch = alpha * feed / (1 + (alpha - 1) * feed)
    minimum = (top - pinch) / (pinch - feed)
    if reflux <= minimum:
        raise ValueError(f"Reflux must exceed {minimum}")
    intersection = (reflux * feed + top) / (reflux + 1)
    slope = (intersection - bottom) / (feed - bottom)
    y = top
    for stage in range(1, 501):
        x = y / (alpha - (alpha - 1) * y)
        if x <= bottom:
            return minimum, stage
        if x >= feed:
            y = (reflux * x + top) / (reflux + 1)
        else:
            y = bottom + slope * (x - bottom)
    raise ValueError("More than 500 stages required")


def balance():
    feed = {k: z * 36463.8 / mass(Z) for k, z in Z.items()}
    light = {k: v if k.startswith("C3") else 0 for k, v in feed.items()}
    heavy = {k: feed[k] - light[k] for k in MW}
    product = dict.fromkeys(MW, 0.)
    product["C3H6"] = .985 * light["C3H6"]
    product["C3H8"] = product["C3H6"] * .004 / .996
    bottoms = {k: light[k] - product[k] for k in MW}
    result = {}
    for i, n in enumerate([feed, feed, light, heavy, product, bottoms], 1):
        result[f"S{i}"] = dict(flow=mass(n), composition={k: v / sum(n.values()) for k, v in n.items()})
    # D-003. Constant overflow and isothermal compression corrected for efficiency.
    steam = sum(light.values()) * 4 * 14000 / 3600
    power = sum(product.values()) * 21.5 * 8.314 * 292.5 * math.log(1.601) / .80 / 3600
    for key, duty in dict(Q1=steam, Q2=steam, P1=power, Q3=power).items():
        result[key] = dict(duty=duty)
    return result


if __name__ == "__main__":
    design = balance()
    for alpha in (1.10, 1.19):
        print("Splitter alpha, (minimum reflux, stages)", alpha, stages(
            *(design[s]["composition"]["C3H6"] for s in ("S3", "S5", "S6")), alpha, 20.5))
    print("Depropaniser minimum reflux, stages", stages(
        sum(design["S1"]["composition"][k] for k in ("C3H6", "C3H8")), .9999, .0001, 2.5, 3))
    for key, values in design.items():
        print(key, values)
    if path := os.environ.get("BALANCE_OUTPUT"):
        Path(path).write_text(json.dumps({
            "contract": "balance-output/1", "script": "scripts/balance.py",
            "cases": {"design": design}
        }))
