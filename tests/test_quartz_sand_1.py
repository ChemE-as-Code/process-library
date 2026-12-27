"""Reconcile the published sand plant streams independently of the balance script."""
from pathlib import Path

import pytest
import yaml


def test_sand_plant():
    path = Path(__file__).parents[1] / "processes/quartz-sand-1/process/flowsheet.yaml"
    streams = {s["id"]: s["state"]["design"] for s in yaml.safe_load(path.read_text())["streams"]}

    def flow(tag):
        return streams[tag]["flow"]["value"]

    def mass(tags, component):
        return sum(flow(t) * streams[t]["composition"]["values"].get(component, 0)
                   for t in tags.split())

    for component in ("SiO2", "Al2O3", "H2O"):
        for feeds, products in [
            ("RAW", "PASS OVER"),
            ("PASS MAKE RETURN", "PULP"),
            ("PULP", "CAKE TAIL RETURN"),
            ("CAKE HOT", "DRY VENT"),
            ("DRY", "SALE FINES"),
            ("RAW MAKE HOT", "OVER TAIL VENT SALE FINES"),
        ]:
            assert mass(feeds, component) == pytest.approx(mass(products, component), rel=1e-6)

    assert flow("SALE") == 10000
    assert streams["SALE"]["composition"]["values"] == {"SiO2": .985, "Al2O3": .005, "H2O": .01}
    assert flow("GAS") / 16.043 == pytest.approx(mass("VENT", "CO2") / 44.009)
    assert mass("VENT", "SiO2") == pytest.approx(.0053 * flow("DRY") / 1000)
    assert sum(s["duty"]["value"] for s in streams.values() if "duty" in s) == 110

    evaporated = mass("VENT", "H2O") - mass("HOT", "H2O")
    assert mass("CAKE", "H2O") / flow("CAKE") == pytest.approx(.06, rel=1e-5)
    assert evaporated == pytest.approx(mass("CAKE", "H2O") - 100)
    sensible = (10000 * .8 + 100 * 4.18) * (80 - 25)
    steam = evaporated * (4.18 * 75 + 2257 + 2 * 20)
    stack = flow("HOT") * 1.1 * (120 - 25)
    fired = flow("GAS") * 50000
    assert fired == pytest.approx(sensible + steam + stack + .1 * fired)

    # Clarifier return is internal. Only incoming moisture and make-up
    # replace the losses from the wash circuit and water in the cake.
    assert flow("RETURN") == pytest.approx(26000 - mass("TAIL CAKE", "H2O"))
    assert flow("MAKE") == pytest.approx(mass("OVER TAIL CAKE", "H2O") - mass("RAW", "H2O"))
    assert flow("AIR") + flow("GAS") == pytest.approx(flow("HOT"))
    assert mass("HOT", "H2O") == pytest.approx(2 * 18.015 * flow("GAS") / 16.043)
    assert mass("AIR", "O2") == pytest.approx(2.4 * 31.998 * flow("GAS") / 16.043)
