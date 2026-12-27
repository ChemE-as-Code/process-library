"""Independent checks for the solution and dry repeat bases of issue #1507."""

from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1] / "processes" / "polyacrylic-acid-1"


def read(name):
    return yaml.safe_load((ROOT / f"{name}.yaml").read_text())


def test_dry_repeat_consumption():
    flow = read("process/flowsheet")
    streams = {s["id"]: s["state"]["design"] for s in flow["streams"]}
    product = streams["S9"]
    rate = product["flow"]["value"]
    w = product["composition"]["values"]
    dry = rate * (w["PA"] + w["NA"])
    conversion = next(s for s in flow["steps"] if s["id"] == "R101")["batch"]["target"]["conversion"]
    # Equivalents in Example 3, adjusted for unreacted monomer.
    degree = (528 * 0.5 / 39.997) / (500 * conversion / 72.063)
    repeat = 72.063 + degree * (39.997 - 18.015)
    assert streams["S3"]["flow"]["value"] / dry == pytest.approx(72.063 / (conversion * repeat))
    assert streams["S7"]["flow"]["value"] * 0.5 / dry == pytest.approx(degree * 39.997 / repeat)
    assert rate * w["AA"] == pytest.approx(500 * (1 - conversion))
    assert rate * (w["PS"] + w["HP"]) == pytest.approx(41.8)
    assert dry / rate == pytest.approx(0.372, abs=0.0001)
    recipe = read("process/recipe")
    hours = sum(op["duration"]["value"] for op in recipe["unit_procedures"][0]["operations"])
    assert rate * hours == pytest.approx(recipe["batch_size"]["value"])


def test_heat_balance():
    streams = {s["id"]: s["state"]["design"] for s in read("process/flowsheet")["streams"]}
    net = sum(streams[q]["duty"]["value"] for q in ["Q2", "Q3", "Q4"]) - streams["Q1"]["duty"]["value"]
    release = 499.9 / 72.063 * 77500 + 264 / 39.997 * 58200
    assert net * 3600 == pytest.approx(release - 5 * (928 * 4.18 + 805.8 * 2))
