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
for alpha in (10, 20, 30):
    y = alpha * x / (1 + (alpha - 1) * x)
    minimum = max(0, (distillate - y) / (y - x))
    print(f"C101 alpha={alpha} Rmin={minimum:.3f} R={reflux:.1f}")
    if reflux <= minimum:
        raise ValueError("Reflux below pinch requirement")


def mass(stream, component):
    state = streams[stream]
    return state["flow"]["value"] * state["composition"]["values"][component]


# Tie-line endpoints are water in organic and ketone in aqueous (mass basis).
water = mass("S6", "H2O")
total = water + mass("S6", "KETONE")
for organic_water, aqueous_ketone in ((0.12, 0.25), (0.144, 0.286), (0.17, 0.32)):
    aqueous = (water - organic_water * total) / (1 - aqueous_ketone - organic_water)
    organic = total - aqueous
    feed_water = organic * organic_water * 0.20
    for heads_water in (0.30, 0.50, 0.70):
        for cut in (0.90, 0.98):
            heads_loss = feed_water * cut * (1 - heads_water) / heads_water
            ketone = organic * (1 - organic_water) - heads_loss
            residual = feed_water * (1 - cut)
            ppm = 1e6 * residual / (residual + ketone)
            print(
                f"S8 water={organic_water:.1%} S7 ketone={aqueous_ketone:.1%} "
                f"V101 water cut={1 - organic * organic_water / water:.1%} "
                f"C101 heads water={heads_water:.0%} water cut={cut:.0%} "
                f"product ketone={ketone:.2f} kg/h moisture={ppm:.0f} ppm "
                f"{'PASS' if ppm <= 1000 else 'FAIL'}"
            )
