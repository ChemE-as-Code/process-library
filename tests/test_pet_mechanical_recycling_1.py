"""Independent checks per operating hour at one tonne of pellets."""
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1] / "processes/pet-mechanical-recycling-1"


def test_reclaimer_balance():
    dataset = yaml.safe_load((ROOT / "lca/dataset.yaml").read_text())
    mass = {e["key"]: e["amount"] for e in dataset["exchanges"]}
    assert mass["product:RPET"] / mass["feed:BALES"] == 0.8
    recovered = mass["product:RPET"] + mass["product:CAPS"]
    assert recovered == pytest.approx(1000 / 0.98)
    landfill = mass["product:REJECT"] + mass["product:SLUDGE"]
    assert landfill == pytest.approx(220 / 0.98)
    makeup = mass["feed:WATER"] + mass["feed:BASE"] + mass["feed:AIDS"]
    fines = mass["product:PURGE"] - makeup
    assert fines == pytest.approx(2.98 / 0.98)
    assert mass["product:LOSS"] == pytest.approx(2.06122449)
    assert recovered + landfill + fines + mass["product:LOSS"] == pytest.approx(1250)
    assert mass["feed:BASE"] == pytest.approx(23.8 / 0.98)
    assert mass["feed:AIDS"] == pytest.approx((2.87 + 0.76 + 2.23 + 0.87) / 0.98)
    assert mass["feed:WATER"] == pytest.approx(402.7935)
    assert mass["feed:POWER"] == pytest.approx((208 / 0.98 + 218) / 0.45359237)
    assert mass["consumable:gas"] == pytest.approx(76.888315)


def test_stage_balances():
    sheet = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text())
    streams = {s["id"]: s["state"]["design"]["flow"]["value"]
               for s in sheet["streams"] if s["id"].startswith("S")}
    assert streams["S1"] == streams["S2"] + streams["S3"]
    assert sum(streams[f"S{i}"] for i in range(3, 7)) == pytest.approx(
        sum(streams[f"S{i}"] for i in range(7, 12))
    )
    assert streams["S11"] == streams["S12"] == 1000
