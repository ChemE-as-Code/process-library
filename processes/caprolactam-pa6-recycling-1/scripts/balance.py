"""Steady design in kg/h and kW. All numerical assumptions in DESIGN.md."""
import json
import os
from pathlib import Path

waste = 1000
pa = waste * 0.99
wet = waste - pa
steam = 5 * waste
monomer = pa * 0.95
water = steam + wet
condensate_cl = 0.90
retained = monomer * (1 - condensate_cl) / condensate_cl
distillate = monomer * 0.98
streams = {}


def stream(name, **rates):
    total = sum(rates.values())
    streams[name] = dict(flow=total, composition={k: v / total for k, v in rates.items()})


stream("S1", PA6=pa, H2O=wet)
stream("S2", H2O=steam)
stream("S3", H2O=steam)
stream("S4", CL=monomer, H2O=water)
stream("S5", PA6=pa - monomer)
stream("S6", H2O=water - retained)
stream("S7", H2O=retained, CL=monomer)
stream("S8", H2O=retained)
stream("S9", CL=monomer)
stream("S10", CL=distillate)
stream("S11", CL=monomer - distillate)

# Electric resistance heating, no heat recovery. kJ/kg or kJ/kg/K.
steam_heat = 4.2 * (473 - 298) + 1940 + 2.2 * (603 - 473)
streams["Q1"] = dict(duty=steam * steam_heat / 3600)
streams["Q2"] = dict(duty=(pa * (2 * 305 + 80 + 150) + wet * steam_heat
                           + monomer * 500) / 3600)
streams["Q3"] = dict(duty=retained * 2300 / 3600)
streams["Q4"] = dict(duty=monomer * (2 * 70 + 500 * 1.2) / 3600 + 25)

# Repeat units and monomer have identical formula. Check from boundary streams.
for counts in [(113.16, 18.015), (6, 0), (11, 2), (1, 0), (1, 1)]:
    organic, aqueous = counts
    def amount(key):
        s = streams[key]
        x = s["composition"]
        return s["flow"] * ((1 - x.get("H2O", 0)) * organic / 113.16
                            + x.get("H2O", 0) * aqueous / 18.015)
    assert abs(amount("S1") + amount("S2") - sum(
        amount(f"S{i}") for i in [5, 6, 8, 10, 11])) < 1e-8
assert 0 < distillate <= monomer <= pa
print(distillate, distillate / pa, distillate / waste, streams)
if path := os.getenv("BALANCE_OUTPUT"):
    Path(path).write_text(json.dumps({"contract": "balance-output/1",
        "script": "scripts/balance.py", "cases": {"design": streams}}))
