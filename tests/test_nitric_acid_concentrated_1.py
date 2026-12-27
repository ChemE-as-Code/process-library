"""Issue 1500. Solution masses are the reference flows on both sides."""
from pathlib import Path
import runpy

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1] / "processes/nitric-acid-concentrated-1"
STREAMS = runpy.run_path(str(ROOT / "scripts/balance.py"))["balance"]()


def mass(key, component):
    state = STREAMS[key]
    return state["flow"] * state["composition"].get(component, 0)


@pytest.mark.parametrize("component", ["HNO3", "H2O", "MGN"])
def test_closure(component):
    sheet = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text())
    for step in sheet["steps"]:
        def rate(port):
            return sum(mass(s["id"], component) for s in sheet["streams"]
                       if s.get("kind") != "energy" and s[port].split(".")[0] == step["id"])
        assert rate("to") == pytest.approx(rate("from"), abs=1e-8)
    assert mass("WEAK", component) + mass("MAKE", component) == pytest.approx(
        mass("SALE", component) + mass("DRAIN", component))


def test_solution_feed_once():
    exchanges = yaml.safe_load((ROOT / "lca/dataset.yaml").read_text())["exchanges"]
    feeds = [x for x in exchanges if x["key"].startswith("feed:") and x["unit"] == "kg"]
    assert {x["key"] for x in feeds} == {"feed:ACID", "feed:SALT"}
    assert sum(x["amount"] for x in feeds if x["key"] == "feed:ACID") == pytest.approx(1000)
    assert mass("WEAK", "HNO3") == pytest.approx(600)
    assert STREAMS["SALE"]["composition"]["HNO3"] >= .98
    mapping = yaml.safe_load((ROOT / "lca/mappings.yaml").read_text())["exchanges"]
    assert mapping["feed:ACID"]["dataset"] == {
        "path": "processes/nitric-acid-1/lca/dataset.yaml", "product": "product:ACID"}


def test_recovery_and_salt_recycle():
    assert STREAMS["WEAK"]["flow"] + STREAMS["MAKE"]["flow"] == pytest.approx(
        STREAMS["SALE"]["flow"] + STREAMS["DRAIN"]["flow"])
    assert mass("SALE", "HNO3") / mass("WEAK", "HNO3") == pytest.approx(598 / 600)
    assert mass("DRAIN", "HNO3") == pytest.approx(2)
    assert mass("MAKE", "MGN") > 0
    assert mass("BLEED", "MGN") == pytest.approx(mass("MAKE", "MGN"))
    assert STREAMS["LEAN"]["composition"]["MGN"] == pytest.approx(.735)


def test_steam_includes_regeneration():
    exchanges = yaml.safe_load((ROOT / "lca/dataset.yaml").read_text())["exchanges"]
    heat = next(x for x in exchanges if x["key"] == "feed:MPS")
    assert heat["unit"] == "kWh"
    assert heat["amount"] == pytest.approx(sum(STREAMS[k]["duty"] for k in ("PRE", "BOIL", "EVAP")))
    assert STREAMS["EVAP"]["duty"] >= mass("DIST", "H2O") * 2350 / 3600
