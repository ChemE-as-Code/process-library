"""Regression checks for the self-stripping loop and common recovery."""
from pathlib import Path

import pytest
import yaml


def test_ammonia_stripping():
    path = Path(__file__).parents[1] / "processes/urea-nh3-stripping-1/process/flowsheet.yaml"
    streams = {s["id"]: s for s in yaml.safe_load(path.read_text())["streams"]}
    assert streams["S6"]["to"] == "E102.co2"
    assert streams["S11"]["to"] == "E101.liq_in"
    feed = streams["S15"]["state"]["design"]["composition"]["values"]
    assert feed["NH3"] / feed["CO2"] == pytest.approx(3.5)
    for sid, pressure in [("S11", 15000), ("S17", 1700), ("S22", 450)]:
        assert streams[sid]["state"]["design"]["pressure"]["value"] == pressure
    for sid in ("S17", "S22"):
        assert streams[sid]["to"].startswith("E201.")
        assert streams[sid]["state"]["design"]["flow"]["value"] > 0
