"""Sand plant, kg/h and kW. ASSUMED design parameters except as noted in DESIGN.md."""
import json
import os
from pathlib import Path


def dryer(moisture):
    water = 10000 * moisture / (1 - moisture)
    evaporation = water - 100
    # kJ/h, feed 25 C, discharge 80 C, stack 120 C. LHV basis.
    load = (10000 * .8 + 100 * 4.18) * 55 + evaporation * (4.18 * 75 + 2257 + 2 * 20)
    # Complete CH4 combustion with 20% excess air, 23.2 mass % oxygen
    air_ratio = 2.4 * 31.998 / 16.043 / .232
    fuel = load / (50000 * .9 - (1 + air_ratio) * 1.1 * 95)
    return water, fuel, fuel * air_ratio


def balance(moisture=.06):
    streams = {}

    def add(tag, **masses):
        rate = sum(masses.values())
        streams[tag] = dict(flow=rate, composition={k: v / rate for k, v in masses.items()})

    def sand(tag, quartz, oxide, water):
        add(tag, SiO2=quartz, Al2O3=oxide, H2O=water)

    water, fuel, air = dryer(moisture)
    # AP-42 11.19.1, Table 1, fabric filter. Treat escaping PM as quartz.
    dust = .0053 * 10.1
    sand("RAW", 10750 + dust, 350, 600)
    sand("OVER", 470, 30, 25)
    sand("PASS", 10280 + dust, 320, 575)
    add("MAKE", H2O=water + 525)
    add("RETURN", H2O=24900 - water)
    sand("PULP", 10280 + dust, 320, 26000)
    sand("TAIL", 330, 270, 1100)
    sand("CAKE", 9950 + dust, 50, water)
    add("GAS", CH4=fuel)
    add("AIR", O2=.232 * air, N2=.768 * air)
    extent = fuel / 16.043
    add("HOT", CO2=44.009 * extent, O2=.232 * air - 63.996 * extent,
        N2=.768 * air, H2O=36.03 * extent)
    add("VENT", **{k: v * streams["HOT"]["flow"] + (water - 100 if k == "H2O" else 0)
                   for k, v in streams["HOT"]["composition"].items()}, SiO2=dust)
    sand("DRY", 9950, 50, 100)
    sand("FINES", 100, 0, 0)
    sand("SALE", 9850, 50, 100)
    for tag, kw in dict(HANDLING=12, SCRUB=40, PUMPS=32, FAN=20, SCREEN=6).items():
        streams[tag] = dict(duty=kw)
    return streams


if __name__ == "__main__":
    data = balance()
    for x in (.04, .06, .08):
        print(x, dryer(x))
    if path := os.getenv("BALANCE_OUTPUT"):
        Path(path).write_text(json.dumps({"contract": "balance-output/1",
            "script": "scripts/balance.py", "cases": {"design": data}}))
