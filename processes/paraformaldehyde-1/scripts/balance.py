"""Steady equivalent-component balance, kg/h. See DESIGN.md for assumptions."""
import json
import os
from pathlib import Path

streams = {}
components = ("CH2O", "H2O", "N2", "O2")


def stream(key, f, w, air=0):
    masses = (f, w, air * .77, air * .23)
    total = sum(masses)
    streams[key] = dict(flow=dict(value=total, basis="mass"),
                        composition=dict(basis="mass_fraction",
                                         values=dict(zip(components, [m/total for m in masses]))))


# Solve backwards from one tonne of flakes and 1 kg/h entrainment + release.
hot = 951 / .85
second = hot * (.85 - .70) / (.70 - .40)
middle = hot + second
first = middle * (.70 - .50) / (.50 - .12)
feed = first + middle
water = hot * .15 - 50
stream("S1", feed/2, feed/2)
stream("S2", middle*.70, middle*.30)
stream("S3", first*.12, first*.88)
stream("S4", 951, hot*.15)
stream("S5", second*.40, second*.60)
stream("S6", 951, hot*.15)
stream("S7", 0, 0, 6000)
stream("S8", 950, 50)
stream("S9", 1, water, 6000)
stream("S10", 0, 100, 0)
stream("S11", .01, water, 6000)
stream("S12", .99, 100)
stream("S13", first*.12 + second*.40 + .99, first*.88 + second*.60 + 100)
for i, load in enumerate((first*.88, second*.60, water), 1):
    streams[f"Q{i}"] = {"duty": load * 2350 / 3600}
streams["Q4"] = {"duty": 50}

for c in components:
    def rate(i):
        s = streams[f"S{i}"]
        return s["flow"]["value"] * s["composition"]["values"][c]
    assert abs(sum(map(rate, (1, 7, 10))) - sum(map(rate, (8, 11, 13)))) < 1e-8

if target := os.getenv("BALANCE_OUTPUT"):
    Path(target).write_text(json.dumps({"contract": "balance-output/1",
                                       "script": "scripts/balance.py",
                                       "cases": {"design": streams}}, indent=2))
