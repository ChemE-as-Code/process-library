"""Screening balance on the one air-dry tonne design case."""

from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]


def test_tmp_balances():
    path = ROOT / "processes/mechanical-pulp-1/process/flowsheet.yaml"
    streams = {s["id"]: s["state"]["design"] for s in yaml.safe_load(path.read_text())["streams"]}
    for component in ("WOOD", "H2O"):
        mass = {
            k: v["flow"]["value"] * v["composition"]["values"][component]
            for k, v in streams.items() if "flow" in v
        }
        assert mass["S1"] + mass["S2"] == pytest.approx(mass["S3"])
        assert mass["S3"] + mass["S4"] == pytest.approx(mass["S5"] + mass["S6"] + mass["S7"])
        assert mass["S7"] == pytest.approx(900 if component == "WOOD" else 100)
    assert streams["Q1"]["duty"]["value"] * 3.6 == 2520
    assert sum(streams[k]["duty"]["value"] for k in ("P1", "P2")) == 2410


def test_tmp_market_proxy():
    markets = yaml.safe_load((ROOT / "markets/wood-pulp.yaml").read_text())["markets"]
    rows = [s for m in markets for s in m["suppliers"]
            if s["technology"] == "mechanical-and-semi-chemical"]
    assert len(rows) == 13
    for row in rows:
        assert row["proxy"]["process"] == "mechanical-pulp-1"
        assert row["proxy"]["reason"] and "gap" not in row
