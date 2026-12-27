"""hydrogen-1 (#117): the sources that carry its calculation maturity (DESIGN.md D-020).

Fast, without core: the process files are read as YAML.

- every boundary feed's flow and composition and every furnace conversion is given with a source,
  and a source that is only this study's own choice says so;
- the natural gas is within 0.4 mol% per component of the published gas D-020 compares it with;
- the steam drum splits its feed water into 1 % blowdown and 99 % steam;
- the recorded calculation maturity is balanced, with the design claim and review status unmoved.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest
import yaml

PROCESS = Path(__file__).resolve().parents[1] / "processes" / "hydrogen-1"
# DOE/NETL-2022/3241, Exhibit 2-6 (facts, DESIGN.md D-020), mole fractions
NETL_GAS = {"CH4": 0.931, "C2H6": 0.032, "C3H8": 0.007, "C4H10": 0.004, "CO2": 0.010, "N2": 0.016}


def _load(rel: str) -> dict:
    return yaml.safe_load((PROCESS / rel).read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def streams() -> dict[str, dict]:
    return {s["id"]: s["state"]["design"] for s in _load("process/flowsheet.yaml")["streams"]}


@pytest.mark.parametrize("sid", ["S1", "S20", "S22", "S27", "S32", "S34"])
def test_boundary_feeds_and_drum_outlets_are_given_with_a_source(streams, sid):
    for quantity in ("flow", "composition"):
        value = streams[sid][quantity]
        assert value["provenance"] == "given", (sid, quantity)
        assert "D-020" in value["source"], (sid, quantity)


@pytest.mark.parametrize("sid", ["S1", "S20", "S22", "S27"])
def test_a_feed_flow_says_it_is_the_studys_own_specification(streams, sid):
    assert "design specification of this study" in streams[sid]["flow"]["source"]


def test_natural_gas_is_one_gas_close_to_the_published_one(streams):
    gas = streams["S1"]["composition"]["values"]
    assert gas == streams["S20"]["composition"]["values"]
    assert sum(gas.values()) == pytest.approx(1.0)
    for c in gas.keys() | NETL_GAS.keys():
        assert abs(gas.get(c, 0.0) - NETL_GAS.get(c, 0.0)) <= 0.004 + 1e-9, c


def test_drum_splits_one_percent_blowdown(streams):
    feed, steam, blowdown = (streams[s]["flow"]["value"] for s in ("S31", "S32", "S34"))
    assert blowdown / feed == pytest.approx(0.01, rel=1e-4)
    assert steam + blowdown == pytest.approx(feed, abs=1.0)


def test_furnace_conversions_are_sourced():
    burns = [r for r in _load("process/reactions.yaml")["reactions"] if r["id"].startswith("COMB_")]
    assert len(burns) == 5
    for r in burns:
        assert r["conversion"]["value"] == 1.0
        assert r["conversion"]["provenance"] == "given"
        assert "DOE/NETL-2022/3241" in r["conversion"]["source"], r["id"]


def test_maturity_record_and_claims():
    report = json.loads((PROCESS / "checks" / "maturity.json").read_text(encoding="utf-8"))
    assert report["level"] == "balanced"
    manifest = _load("process.yaml")
    assert manifest["maturity"] == "concept"
    assert manifest["validation"]["status"] == "unreviewed"
