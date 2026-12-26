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


def mass(stream, component):
    state = streams[stream]
    return state["flow"]["value"] * state["composition"]["values"][component]


# Vary the assumed liquid splits together, keeping the dryer and column cuts fixed.
for water_cut, ketone_loss, heads_water in (
    (0.95, 0.02, 0.50),
    (0.90, 0.05, 0.30),
    (0.95, 0.01, 0.70),
):
    feed_water = mass("S6", "H2O") * (1 - water_cut) * 0.20
    heads_loss = feed_water * 0.90 * (1 - heads_water) / heads_water
    ketone = mass("S6", "KETONE") * (1 - ketone_loss) - heads_loss
    water = feed_water * 0.10
    print(
        f"V101 water cut={water_cut:.0%} ketone loss={ketone_loss:.0%} "
        f"C101 heads water={heads_water:.0%} product ketone={ketone:.2f} kg/h "
        f"moisture={1e6 * water / (water + ketone):.0f} ppm"
    )
