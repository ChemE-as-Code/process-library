"""ASSUMED extents in kmol/h, fixed splits and concept energy balance. See DESIGN.md."""
import json
import math
import os
from pathlib import Path

mw = dict(G=92.094, W=18.015, A=74.079, H=2.016, PG=76.095,
          EG=62.068, M=32.042, I=60.096)
streams = {}


def stream(name, **moles):
    masses = {k: v * mw[k] for k, v in moles.items()}
    total = sum(masses.values())
    streams[name] = dict(flow=total, composition={k: v / total for k, v in masses.items()})


# Extents RX0 to RX3, with complete conversion of intermediate acetol.
feed = 10
water = feed * mw["G"] * 0.003 / 0.997 / mw["W"]
acetol, cleavage, deep = 9.3, 0.5, 0.3
pg = acetol - deep
residue = feed - acetol - cleavage
purge, dissolved = 0.85, 0.05
consumption = pg + cleavage + 2 * deep
fresh = consumption + purge + dissolved
circulation = 3 * feed

stream("S1", G=feed, W=water)
stream("S2", H=fresh)
stream("S3", H=circulation - fresh)
stream("S4", A=acetol, G=feed - acetol, W=water + acetol)
lights = dict(W=water + acetol + deep, M=cleavage, I=deep)
glycols = dict(PG=pg, EG=cleavage)
stream("S5", H=circulation - consumption, G=residue, **lights, **glycols)
stream("S6", H=purge)
stream("S7", H=dissolved, G=residue, **lights, **glycols)
stream("S8", H=dissolved, **lights)
stream("S9", G=residue, **glycols)
stream("S10", G=residue)
stream("S11", **glycols)
top = dict(PG=0.99 * pg, EG=0.02 * cleavage)
bottom = {k: v - top[k] for k, v in glycols.items()}
stream("S12", **top)
stream("S13", **bottom)

# Constant relative volatility, saturated liquid feed. Binary pinch and Fenske.
alpha = 1.30
z, xd, xb = (mix["PG"] / sum(mix.values()) for mix in (glycols, top, bottom))
y = alpha * z / (1 + (alpha - 1) * z)
rmin = (xd - y) / (y - z)
nmin = math.log(xd * (1 - xb) / (xb * (1 - xd)), alpha)
reflux = 5
assert reflux > rmin and 60 > nmin
print(f"C203 minimum reflux {rmin:.3f}, minimum stages {nmin:.2f}")
q4 = (1 + reflux) * sum(top.values()) * 55000 / 3600
# 298 K formation enthalpies (kJ/mol), liquids except H2. Sources in D-004.
hf = dict(G=-669.6, W=-285.83, A=-373.74 - 45, H=0, PG=-501,
          EG=-460, M=-239.5, I=-317)
# Positive release in kW. Acetol cancels across the train.
r101 = acetol * (hf["G"] - hf["A"] - hf["W"]) / 3.6
r102 = (pg * (hf["A"] - hf["PG"])
        + cleavage * (hf["G"] - hf["EG"] - hf["M"])
        + deep * (hf["A"] - hf["I"] - hf["W"])) / 3.6


def sensible(tag, temperature):
    # ASSUMED constant liquid mixture Cp and gaseous hydrogen, kJ/kg/K.
    state = streams[tag]
    hydrogen = state["composition"].get("H", 0)
    cp = 14.4 * hydrogen + 2.7 * (1 - hydrogen)
    return state["flow"] * cp * (temperature - 298) / 3600


hot_feed = sensible("S4", 450)
q1 = round(hot_feed - r101)
q6 = round(r102 + hot_feed + sensible("S3", 323) - sensible("S5", 453))
exports = sum(sensible(tag, t) for tag, t in
              [("S6", 313), ("S8", 310), ("S10", 450), ("S12", 310), ("S13", 410)])
q2, q3, power = 200, 190, 80
steam = q1 + q2 + q3 + q4
q5 = round(steam + power + r101 + r102 - exports - q6)
residual = steam + power + r101 + r102 - exports - q5 - q6
print(f"kW: {r101=} {r102=} {exports=} {steam=} {q1=} {q5=} {q6=} {residual=}")
assert abs(residual) <= 0.5 and min(q1, q5, q6) > 0
for tag, duty in dict(Q1=q1, Q2=q2, Q3=q3, Q4=q4, P1=power, Q5=q5, Q6=q6).items():
    streams[tag] = dict(duty=duty)

if path := os.getenv("BALANCE_OUTPUT"):
    result = dict(contract="balance-output/1", script="scripts/balance.py",
                  cases=dict(design=streams))
    Path(path).write_text(json.dumps(result))
