"""D-002 to D-005. kg/h, kmol/h, kW. All design choices ASSUMED."""

import json
import os
from math import log
from pathlib import Path

# IUPAC 2021 abridged weights C 12.011 H 1.008 O 15.999
mw = dict(
    DEB=134.222,
    EVB=132.206,
    DVB=130.19,
    NAP=128.174,
    EB=106.168,
    ETH=28.054,
    H2=2.016,
    WATER=18.015,
    TBC=166.22,
)
grade = dict(DVB=54.0, EVB=42.0, DEB=2.0, NAP=1.9, TBC=0.1)
ring = 2.9 / mw["NAP"]
second = grade["DVB"] / mw["DVB"]
first = second + grade["EVB"] / mw["EVB"]
crack = first * 0.04 / 0.96
converted = (first + crack + ring) * mw["DEB"]
charge = converted / 0.75
fresh = converted + grade["DEB"]
steam = 4 * charge
gas = dict(H2=(first + second + 3 * ring) * mw["H2"], ETH=crack * mw["ETH"])
light = dict(EB=crack * mw["EB"])
bottom = dict(NAP=1.0, TBC=0.05)
cut = dict(grade, NAP=2.9, TBC=0.05)
rich = dict(cut, DEB=charge - converted)
oil = dict(rich, **light)
del oil["TBC"]
effluent = dict(oil, **gas, WATER=steam)
# chemicals.Hfg 1.5.2, kJ/mol (D-004): API_TDB_G for para-DEB, CRC for
# styrene, ethylbenzene and naphthalene, ATCT_G for ethylene and H2.
# EVB by styrene analogue. The 40.767 kW duty depends on the Joback
# group-contribution estimate for DVB (226.19 kJ/mol).
deb, evb, dvb = -20.37, -20.37 + 147.9 - 29.9, 226.19
reaction = (
    (evb - deb) * first
    + (dvb - evb) * second
    + (29.9 + 52.56 - deb) * crack
    + (150.6 - deb) * ring
) / 3.6
preheat = (steam * 2.1 * (893 - 457) + charge * (2 * (893 - 300) + 330)) / 3600
cool = (
    steam * (2.1 * (893 - 360) + 2300 + 4.2 * (360 - 308))
    + charge * 2 * (893 - 308)
    + sum(oil.values()) * 330
) / 3600


def column(alpha, feed, distillate, bottoms, overhead, temp):
    """Saturated liquid binary pinch and Fenske limit, D-005."""
    y = alpha * feed / (1 + (alpha - 1) * feed)
    rmin = (distillate - y) / (y - feed)
    nmin = log(distillate * (1 - bottoms) / bottoms / (1 - distillate)) / log(alpha)
    assert 0 < bottoms < feed < distillate < 1 and temp < 363 and rmin > 0
    return nmin, rmin, (1 + 1.5 * rmin) * overhead * 330 / 3600


def fraction(mix, key, heavy):
    a = mix[key] / mw[key]
    return a / (a + mix[heavy] / mw[heavy])


columns = [
    column(3, fraction(oil, "EB", "DEB"), 0.999, 0.0001, sum(light.values()), 344),
    column(
        1.25,
        fraction(rich, "DEB", "EVB"),
        0.999,
        fraction(cut, "DEB", "EVB"),
        charge - fresh,
        349,
    ),
    column(
        1.4,
        fraction(cut, "DVB", "NAP"),
        fraction(grade, "DVB", "NAP"),
        0.001,
        99.9,
        355,
    ),
]
streams = {}


def material(i, masses, t=300, p=101, phase="liquid"):
    total = sum(masses.values())
    streams[f"S{i}"] = dict(
        flow=total,
        temperature=t,
        pressure=p,
        phase=phase,
        composition={k: v / total for k, v in masses.items()},
    )


material(1, dict(DEB=fresh))
material(2, dict(DEB=charge - fresh), 315, 2)
material(3, dict(WATER=steam), 457, 1100, "vapor")
material(4, dict(DEB=charge, WATER=steam), 893, 65, "vapor")
material(5, effluent, 893, 60, "vapor")
material(6, effluent, 308, 55, "two-phase")
material(7, gas, 308, 55, "vapor")
material(8, dict(WATER=steam), 308, 55)
material(9, oil, 308, 55)
material(10, dict(TBC=0.05))
material(11, light, 305, 3)
material(12, rich, 344, 3)
material(13, cut, 349, 2)
material(14, bottom, 355, 1)
material(15, {k: v for k, v in grade.items() if k != "TBC"}, 310, 1)
material(16, dict(TBC=0.1))
material(17, grade, 288)
for i, duty in enumerate(
    [preheat, reaction, cool, 10] + [c[2] for c in columns for _ in range(2)], 1
):
    streams[f"Q{i}"] = dict(duty=duty)

if __name__ == "__main__":
    print(
        "DEB, steam, reaction kW, columns (Nmin, Rmin, kW)",
        fresh,
        steam,
        reaction,
        columns,
    )
    if path := os.getenv("BALANCE_OUTPUT"):
        Path(path).write_text(
            json.dumps(
                dict(
                    contract="balance-output/1",
                    script="scripts/balance.py",
                    cases=dict(design=streams),
                )
            )
        )
