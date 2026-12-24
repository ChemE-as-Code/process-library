"""Independent checks of the assumed continuous basis in DESIGN.md."""
import re
from collections import Counter
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1] / "processes/sulfanilic-acid-1/process"
FLOW = yaml.safe_load((ROOT / "flowsheet.yaml").read_text())
COMP = {c["id"]: c for c in yaml.safe_load((ROOT / "materials.yaml").read_text())["components"]}
STATE = {s["id"]: s["state"]["design"] for s in FLOW["streams"]}


def mass(stream, component):
    state = STATE[stream]
    return state["flow"]["value"] * state["composition"]["values"].get(component, 0)


def test_consumption():
    product = mass("S14", "P")
    assert product == pytest.approx(9.6 * 173.19)
    for stream, key, mw, floor, excess in [
        ("S1", "A", 93.13, 0.538, 9.313),
        ("S2", "H", 98.08, 0.566, 0),
    ]:
        assert mw / 173.19 == pytest.approx(floor, abs=0.0005)
        assert mass(stream, key) == pytest.approx(product * mw / 173.19 / 0.96 + excess)
    assert mass("S11", "H") == pytest.approx(4.95 * 98.08)
    assert mass("S7", "N") == pytest.approx(9.9 * 40)
    assert mass("S12", "S") == pytest.approx(4.95 * 142.04)
    assert mass("S4", "A") == pytest.approx(9.313)
    assert mass("S9", "T") == pytest.approx(173.19 * 0.1)


def test_each_step_closes():
    for step in FLOW["steps"]:
        balance = Counter()
        for s in FLOW["streams"]:
            if s.get("kind") == "energy":
                continue
            sign = int(s["to"].startswith(step["id"] + ".")) - int(s["from"].startswith(step["id"] + "."))
            for key, component in COMP.items():
                kg = sign * mass(s["id"], key)
                balance["mass"] += kg
                for atom, count in re.findall(r"([A-Z][a-z]?)([0-9]*)", component["formula"]):
                    balance[atom] += kg * int(count or 1) / component["molar_mass"]
        for key, residual in balance.items():
            assert abs(residual) < FLOW["tolerance"]["abs"], (step["id"], key, residual)


def test_bake_heat():
    sensible = mass("S3", "B") * 1.5 * 150
    evaporation = (mass("S3", "W") + 10 * 18.02) * 2600
    assert STATE["S16"]["duty"]["value"] == pytest.approx((sensible + evaporation + 500000) / 3600)
