"""Specified splits, kg/h and kW. All estimates are ASSUMED (DESIGN.md)."""
import json
import os
from pathlib import Path


def balance():
    streams = {}

    def add(key, temperature, acid=0, water=0, salt=0, pressure=101.325):
        masses = dict(HNO3=acid, H2O=water, MGN=salt)
        total = sum(masses.values())
        streams[key] = dict(temperature=temperature, pressure=pressure, flow=total,
                            composition={k: v / total for k, v in masses.items() if v})

    # Dry salt make-up replaces a bleed of hot regenerated liquor.
    feed = 1000
    strong = 5 * feed
    salt = strong * 0.735
    bleed = 0.0001
    water = strong - salt
    purge_water = water * bleed / (1 - bleed)
    add("WEAK", 298, 600, 400)
    add("HOT", 353, 600, 400)
    add("LEAN", 413, water=water, salt=salt)
    add("TOP", 358, 599, 10)
    add("COND", 313, 599, 10)
    add("SALE", 303, 598, 10)
    add("FUME", 313, 1)
    add("RICH", 403, 1, water + 390, salt)
    add("DIST", 313, 1, 390 - purge_water, pressure=20)
    add("REGEN", 413, water=water + purge_water, salt=salt, pressure=20)
    add("BLEED", 413, water=purge_water, salt=salt * bleed)
    add("RETURN", 413, water=water, salt=salt * (1 - bleed))
    add("MAKE", 298, salt=salt * bleed)
    add("WASH", 313, 2, 390 - purge_water)
    add("DRAIN", 313, 2, 390, salt * bleed)
    # Single effect, no heat integration. Allow for reflux and sensible heat.
    preheat = feed * 3 * (353 - 298) / 3600
    reboil = (609 * 3 * 650 + feed * 3 * 50) / 3600
    evaporation = ((390 - purge_water) * 2400 + 5391 * 2 * 10) / 3600
    for key, duty in dict(PRE=preheat, BOIL=reboil, EVAP=evaporation,
                          WORK=12, COOL=reboil + preheat, VAC=evaporation + 12).items():
        streams[key] = dict(duty=duty)
    return streams


if __name__ == "__main__":
    result = balance()
    if target := os.getenv("BALANCE_OUTPUT"):
        Path(target).write_text(json.dumps({"contract": "balance-output/1",
            "script": "scripts/balance.py", "cases": {"design": result}}))
    print("Steam heat kWh/t HNO3", sum(result[k]["duty"] for k in ("PRE", "BOIL", "EVAP")) / .598)
