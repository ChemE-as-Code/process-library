# /// script
# requires-python = ">=3.12"
# ///
"""Material balance of activated-alumina-1 (DESIGN.md D-006): feed back-solved from the product rate.

Run: cheme run scripts/alumina_balance.py

Core calculates the three conversion reactors and the agglomerator itself, but the cyclone,
dryer and activator separations (solids and steam apart) are specified, and the hydroxide feed
follows from the product rate through the assumed conversions. This script does that
stoichiometry and nothing else: every conversion below is ASSUMED (D-004, D-005, D-009) and
equals the value on the step in process/flowsheet.yaml. No property data is used.
"""

import json
import os
from pathlib import Path

MW = {"ALOH3": 78.004, "AL2O3": 101.961, "NA2O": 61.979, "H2O": 18.015}  # kg/kmol, materials.yaml

PRODUCT = 2500.0     # kg/h activated alumina, D-002
NA2O_FEED = 0.0007   # mass fraction of the hydroxide feed, D-003
X_FLASH = 0.80       # DEHYD conversion of Al(OH)3 in the flash calciner, D-004
X_CURE = 0.60        # RHYD conversion of Al2O3 in the cure, D-004
X_ACT = 0.8227       # DEHYD conversion in the activator (loss on ignition 6 wt%), D-004
WATER_PER_POWDER = 0.35  # kg water per kg of ground powder, D-005


def dehydrate(m, x):
    """2 Al(OH)3 -> Al2O3 + 3 H2O at conversion x of Al(OH)3; returns (solids, steam kg/h)."""
    n = m["ALOH3"] / MW["ALOH3"]
    ext = x * n / 2.0
    solids = dict(m)
    solids["ALOH3"] = m["ALOH3"] - 2 * ext * MW["ALOH3"]
    solids["AL2O3"] = m.get("AL2O3", 0.0) + ext * MW["AL2O3"]
    return solids, 3 * ext * MW["H2O"]


def rehydrate(m, water, x):
    """Al2O3 + 3 H2O -> 2 Al(OH)3 at conversion x of Al2O3; returns (solids, free water kg/h)."""
    ext = x * m["AL2O3"] / MW["AL2O3"]
    solids = dict(m)
    solids["AL2O3"] = m["AL2O3"] - ext * MW["AL2O3"]
    solids["ALOH3"] = m["ALOH3"] + 2 * ext * MW["ALOH3"]
    return solids, water - 3 * ext * MW["H2O"]


def chain(feed_rate):
    feed = {"ALOH3": feed_rate * (1 - NA2O_FEED), "AL2O3": 0.0, "NA2O": feed_rate * NA2O_FEED}
    s3, s4 = dehydrate(feed, X_FLASH)                    # flash calciner, cyclone
    water = WATER_PER_POWDER * sum(s3.values())          # S7, to the pan agglomerator
    cured, free = rehydrate(s3, water, X_CURE)           # cure
    s10, s11 = cured, free                               # dryer: all free water, no hydrate water
    s13, s14 = dehydrate(s10, X_ACT)                     # activator, cyclone
    return {"feed": feed, "S3": s3, "S4": s4, "S7": water, "S10": s10, "S11": s11, "S13": s13, "S14": s14}


def stream(solids):
    total = sum(solids.values())
    return {"flow": total, "composition": {k: v / total for k, v in solids.items()}}


def main():
    one = chain(1.0)
    feed_rate = PRODUCT / sum(one["S13"].values())       # the model is linear in the feed
    r = chain(feed_rate)
    steam = lambda kg: {"flow": kg, "composition": {"H2O": 1.0}}
    design = {
        "S1": {"flow": feed_rate},
        "S3": stream(r["S3"]), "S4": steam(r["S4"]),
        "S5": stream(r["S3"]), "S6": stream(r["S3"]),
        "S7": steam(r["S7"]),
        "S10": stream(r["S10"]), "S11": steam(r["S11"]),
        "S13": stream(r["S13"]), "S14": steam(r["S14"]),
    }
    loi = r["S13"]["ALOH3"] * 3 * MW["H2O"] / (2 * MW["ALOH3"]) / PRODUCT
    print(f"hydroxide feed {feed_rate:.3f} kg/h, binder water {r['S7']:.3f} kg/h, product LOI {loi:.4f}")
    for k, v in design.items():
        print(k, round(v["flow"], 3))
    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": {"design": design}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
