"""Reproduce the CHDM concept basis and close every process block."""

import re
import runpy
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1] / "processes/cyclohexanedimethanol-1"
CASE = runpy.run_path(str(ROOT / "scripts/balance.py"))
DATA = CASE["data"]


def test_block_closure():
    materials = yaml.safe_load((ROOT / "process/materials.yaml").read_text())
    sheet = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text())
    atoms = {
        c["id"]: {a: int(n or 1) for a, n in re.findall(r"([CHO])(\d*)", c["formula"])}
        for c in materials["components"]
    }
    for step in sheet["steps"]:
        totals = dict.fromkeys(["mass", "C", "H", "O"], 0.0)
        for s in sheet["streams"]:
            if s.get("kind") == "energy":
                continue
            sign = int(s["to"].startswith(step["id"] + ".")) - int(
                s["from"].startswith(step["id"] + ".")
            )
            state = DATA[s["id"]]
            mass = sign * state["flow"]
            totals["mass"] += mass
            for component, fraction in state["composition"].items():
                for element, count in atoms[component].items():
                    totals[element] += count * mass * fraction / CASE["mw"][component]
        assert max(map(abs, totals.values())) < 1e-8, step["id"]


def test_specific_consumptions_and_recovery():
    product = DATA["S15"]["flow"]
    assert product == pytest.approx(1385.17, abs=0.01)
    assert DATA["S1"]["flow"] / product == pytest.approx(1.19936, abs=1e-5)
    assert DATA["S6"]["flow"] / product == pytest.approx(0.10469, abs=1e-5)
    assert CASE["released"] == pytest.approx(19.404)
    assert CASE["recycle"] == pytest.approx(19.30698)
    assert DATA["S2"]["flow"] == pytest.approx(22.20575, abs=1e-5)


def test_energy_and_column_limits():
    assert [DATA[k]["duty"] for k in ("Q1", "Q2", "Q3")] == pytest.approx(
        [121.23746, 563.75, 350.35]
    )
    for (rmin, nmin), reflux, stages in zip(CASE["columns"], CASE["reflux"], [12, 120]):
        assert 0 < rmin < reflux
        assert 0 < nmin < stages


def test_vacuum_finishing():
    sheet = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text())
    states = {s["id"]: s["state"]["design"] for s in sheet["streams"]}
    assert CASE["bottoms"] == pytest.approx([520.94, 459.5], abs=0.01)
    assert states["S14"]["temperature"]["value"] == pytest.approx(CASE["bottoms"][0], abs=0.01)
    assert states["S16"]["temperature"]["value"] == pytest.approx(CASE["ester_top"], abs=0.01)
    assert CASE["methanol_top"] - 308.15 >= 5
    assert 543 - max(CASE["bottoms"]) >= 10
    p = CASE["psat"](483)
    assert p["DMCD"] / p["CHDM"] == pytest.approx(2, abs=0.01)
    assert p["DMCD"] > p["DMT"] > p["CHDM"]
    assert CASE["columns"][1] == pytest.approx((118.01, 53.76), abs=0.01)
    assert DATA["S15"]["composition"] == {"CHDM": 1}
    assert set(DATA["S16"]["composition"]) == {"DMT", "DMCD", "CHDM"}
    for tag in ("Q6", "Q9"):
        assert states[tag]["duty"]["value"] == DATA[tag]["duty"] == pytest.approx(994.134, abs=0.001)
