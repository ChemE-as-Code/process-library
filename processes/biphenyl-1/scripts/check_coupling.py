# check-script: DESIGN.md D-002 and D-003
"""Independent atom, recycle and heat checks on the concept case."""
from math import isclose
from pathlib import Path

import yaml

root = Path(__file__).resolve().parents[1] / "process"
streams = yaml.safe_load((root / "flowsheet.yaml").read_text())["streams"]
states = {s["id"]: s["state"]["design"] for s in streams}
mw = {c["id"]: c["molar_mass"] for c in yaml.safe_load((root / "materials.yaml").read_text())["components"]}


def rate(stream):
    return states[stream]["flow"]["value"]


def moles(stream, species):
    return rate(stream) * states[stream]["composition"]["values"][species] / mw[species]


fresh, bp, tp, gas = (moles(*pair) for pair in
                      [("S1", "BZ"), ("S9", "BP"), ("S10", "TP"), ("S6", "H2")])
assert isclose(6 * fresh, 12 * bp + 18 * tp)
assert isclose(6 * fresh, 10 * bp + 14 * tp + 2 * gas)
assert isclose(rate("S1"), sum(rate(i) for i in ("S6", "S9", "S10")))
assert isclose(rate("S3"), rate("S1") + rate("S2"))
# US2702307A Example VI, reactor only.
per_pass = 0.0745
yield_bp = 0.90
recycle = 1 - per_pass / yield_bp
assert states["S4"]["temperature"]["value"] == 898
assert isclose(2 * bp / fresh, yield_bp)
assert isclose(rate("S2"), recycle * rate("S3"))
assert rate("S1") / rate("S9") >= 1.013

# Check the actual reactor outlet against both declared reactions. Net BP
# production excludes the intermediate consumed in the second reaction.
reactions = yaml.safe_load((root / "reactions.yaml").read_text())["reactions"]
extents = {"FIRST": bp + tp, "SECOND": tp}
assert {r["id"] for r in reactions} == extents.keys()
for species in mw:
    change = sum(extents[r["id"]] * r["stoichiometry"].get(species, 0) for r in reactions)
    inlet = moles("S3", "BZ") if species == "BZ" else 0
    assert isclose(moles("S4", species), inlet + change), species

# Fixed point for complete recovery of unreacted benzene.
charge = fresh
for iteration in range(400):
    updated = fresh + recycle * charge
    if isclose(updated, charge, rel_tol=1e-12):
        break
    charge = updated
assert isclose(charge, moles("S3", "BZ"))
assert isclose(2 * bp / charge, per_pass)
assert isclose(3 * tp / fresh, 1 - yield_bp)


def duty(stream):
    return states[stream]["duty"]["value"] * 3600  # kJ/h


efficiency = 0.8
rise = states["S4"]["temperature"]["value"] - states["S3"]["temperature"]["value"]
absorbed = duty("Q11") + rate("S6") * 120000 * efficiency
assert isclose(absorbed, rate("S3") * (2 * rise + 400) + sum(extents.values()) * 15000)
assert 0.95 < duty("Q12") / (rate("S3") * (2 * rise + 400)) < 1
for heater, cooler, distillate, reflux, latent in [
    ("Q13", "Q14", "S2", 1, 400),
    ("Q15", "Q16", "S9", 2, 300),
]:
    assert isclose(duty(heater), rate(distillate) * (1 + reflux) * latent)
    assert isclose(duty(heater), duty(cooler))

external = sum(duty(q) for q in ("Q11", "Q13", "Q15"))
cooling = sum(duty(q) for q in ("Q12", "Q14", "Q16"))
methane = external / (efficiency * 50000)
print(f"Unallocated heat and cooling (GJ/t BP): {external / rate('S9') / 1000:.3f}, "
      f"{cooling / rate('S9') / 1000:.3f}")
print(f"Fuel (kg/h): {methane:.2f} CH4, emitting {methane * 44 / 16:.2f} CO2")
