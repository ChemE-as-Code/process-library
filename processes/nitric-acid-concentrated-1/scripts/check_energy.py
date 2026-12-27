# check-script: DESIGN.md D-003 (single-effect evaporation floor)
from balance import balance

s = balance()
removed = s["DIST"]["flow"] * s["DIST"]["composition"]["H2O"]
# Tempco steam table (DESIGN.md D-003), saturated water near 20 kPa, rounded down, kJ/kg
floor = removed * 2350 / 3600
assert s["EVAP"]["duty"] >= floor
assert sum(s[k]["duty"] for k in ("PRE", "BOIL", "EVAP")) > floor
print("Single-effect floor, kW", floor)
