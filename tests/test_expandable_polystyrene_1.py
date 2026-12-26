"""Independent checks of the EPS batch and finished bead basis."""
from pathlib import Path

import pytest
import yaml

PROCESS = Path(__file__).resolve().parents[1] / "processes/expandable-polystyrene-1/process"


def test_batch_and_pentane_balance():
    recipe = yaml.safe_load((PROCESS / "recipe.yaml").read_text())
    cycle = sum(op["duration"]["value"] for op in recipe["unit_procedures"][0]["operations"])
    batch = recipe["batch_size"]["value"]
    assert batch * recipe["hours_per_year"]["value"] / cycle == 8_000_000
    sheet = yaml.safe_load((PROCESS / "flowsheet.yaml").read_text())
    streams = {s["id"]: s["state"]["design"] for s in sheet["streams"]}

    def mass(stream, component):
        state = streams[stream]
        return state["flow"]["value"] * state["composition"]["values"].get(component, 0)

    assert streams[recipe["batch_size"]["stream"]]["flow"]["value"] == batch / cycle
    assert mass("S16", "PEN") == pytest.approx(60)
    assert mass("S16", "SM") == pytest.approx(0.5)
    for component in ("PEN", "INIT", "PVA", "W"):
        assert sum(mass(s, component) for s in ("S1", "S2", "S3", "S4", "S5", "S12")) == pytest.approx(
            sum(mass(s, component) for s in ("S7", "S9", "S10", "S13", "S15", "S16"))
        )
    assert mass("S1", "SM") == pytest.approx(mass("S16", "SM") + mass("S16", "PS") + mass("S13", "PS"))
