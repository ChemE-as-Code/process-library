"""Standalone construction inventories, before amortisation (#1824)."""

import math
from pathlib import Path

import pytest
import yaml

LCI = Path(__file__).resolve().parents[1] / "lci"
FILE = LCI / "open/infrastructure.yaml"
ACTIVITIES = {a["id"]: a for a in yaml.safe_load(FILE.read_text())["activities"]}


@pytest.mark.parametrize("key, average_mw, tonnes, volume", [
    ("plant-wind-1mw", 1 * 0.25, 460, 870),
    ("plant-coal-1mw", 1 * 0.78, 98, 160),
    ("plant-ngcc-1mw", 1 * 0.75, 3.3, 27),
])
def test_plant(key, average_mw, tonnes, volume):
    plant = ACTIVITIES[key]
    assert plant["unit"] == "unit"
    assert {i["use"]: i["amount"] for i in plant["inputs"]} == pytest.approx({
        "steel-sections": tonnes * 1000 * average_mw,
        "concrete": volume * average_mw,
    })


@pytest.mark.parametrize("mils", [465, 572, 748])
def test_pipe(mils):
    pipe = ACTIVITIES[f"pipeline-steel-36in-{mils}"]
    assert pipe["unit"] == "meter"
    steel, = pipe["inputs"]
    assert steel["use"] == "steel-sections"
    inner = (36 - 2 * mils / 1000) * .0254
    assert steel["amount"] == pytest.approx(math.pi / 4 * (.9144**2 - inner**2) * 7850)


def test_standalone():
    for path in [LCI / "mappings.yaml", *FILE.parent.glob("*.yaml")]:
        if path != FILE:
            content = path.read_text()
            for key in ACTIVITIES:
                assert key not in content, path
