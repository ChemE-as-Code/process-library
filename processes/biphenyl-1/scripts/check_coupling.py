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
assert isclose(rate("S2"), 0.89 * rate("S3"))
assert rate("S1") / rate("S9") >= 1.013
absorbed = states["Q11"]["duty"]["value"] * 3600 + rate("S6") * 120000 * 0.8
assert isclose(absorbed, rate("S3") * (2 * 615 + 400) + (bp + 2 * tp) * 15000)
for duty, distillate, reflux, latent in [("Q13", "S2", 1, 400), ("Q15", "S9", 2, 300)]:
    assert isclose(states[duty]["duty"]["value"] * 3600, rate(distillate) * (1 + reflux) * latent)
