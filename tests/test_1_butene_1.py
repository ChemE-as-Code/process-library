"""Hydrocarbon and utility checks for the dimerisation concept (#879)."""
from pathlib import Path

import pytest
import yaml

PROCESS = Path(__file__).resolve().parents[1] / "processes" / "1-butene-1"


def test_recycle_grade_and_heat_removal():
    sheet = yaml.safe_load((PROCESS / "process/flowsheet.yaml").read_text())
    streams = {s["id"]: s["state"]["design"] for s in sheet["streams"]}

    def flow(key):
        return streams[key]["flow"]["value"]

    def duty(key):
        return streams[key]["duty"]["value"]

    assert flow("S2") == pytest.approx(flow("S1") + flow("S5"))
    assert flow("S1") == pytest.approx(flow("S7") + flow("S8"))
    reacted = flow("S2") * (1 - streams["S3"]["composition"]["values"]["ETY"])
    assert reacted / flow("S2") == pytest.approx(0.80)
    assert flow("S8") / reacted == pytest.approx(0.07)
    assert flow("S8") / flow("S7") == pytest.approx(0.0752672)
    assert duty("P1") == pytest.approx(49.995)
    grade = streams["S7"]["composition"]
    assert grade["basis"] == "mass_fraction"
    assert grade["values"]["C4"] >= 0.999
    assert grade["values"]["ETY"] * 1e6 == pytest.approx(21.505, abs=0.001)
    assert flow("S1") / flow("S7") == pytest.approx(1.07527, rel=1e-5)
    assert duty("Q1") == pytest.approx(2653, abs=1)
    heat_out = duty("Q1") + duty("Q2") + duty("Q4")
    assert heat_out == pytest.approx(duty("Q1") + duty("P1") + duty("Q3"))
    assert heat_out / flow("S7") == pytest.approx(0.85629, abs=0.0001)
