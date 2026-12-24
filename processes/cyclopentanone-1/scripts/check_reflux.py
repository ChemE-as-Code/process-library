# check-script: DESIGN.md D-02
"""Screen the organic branch using a saturated-liquid pinch and assumed local volatility."""
from pathlib import Path

import yaml

sheet = yaml.safe_load((Path(__file__).parents[1] / "process/flowsheet.yaml").read_text())
streams = {s["id"]: s["state"]["design"] for s in sheet["streams"]}


def water_fraction(stream):
    w = streams[stream]["composition"]["values"]["H2O"]
    return (w / 18.015) / (w / 18.015 + (1 - w) / 84.118)


x = water_fraction("S10")
distillate = water_fraction("S11")
reflux = 2.0
for alpha in (100, 150, 200):
    y = alpha * x / (1 + (alpha - 1) * x)
    minimum = max(0, (distillate - y) / (y - x))
    print(f"C101 alpha={alpha} Rmin={minimum:.3f} R={reflux:.1f}")
    if reflux <= minimum:
        raise ValueError("Reflux below pinch requirement")
