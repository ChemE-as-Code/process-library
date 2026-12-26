"""Regression checks independent of the concept balance script."""
import math
import re
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1] / "processes/propylene-glycol-glycerol-1"


def load(name):
    return yaml.safe_load((ROOT / "process" / f"{name}.yaml").read_text())


def test_element_closure_and_hydrogen_loop():
    materials = {m["id"]: m for m in load("materials")["components"]}
    states = {s["id"]: s["state"]["design"] for s in load("flowsheet")["streams"]}

    def mass(stream, component):
        state = states[stream]
        return state["flow"]["value"] * state["composition"]["values"].get(component, 0)

    def quantity(stream, element):
        total = 0
        for key, material in materials.items():
            atoms = dict(re.findall(r"([A-Z])([0-9]*)", material["formula"]))
            factor = 1 if not element else int(atoms.get(element, "0") or 1) / material["molar_mass"]
            total += factor * mass(stream, key)
        return total

    for element in ("C", "H", "O", None):
        inputs = sum(quantity(s, element) for s in ("S1", "S2"))
        outputs = sum(quantity(s, element) for s in ("S6", "S8", "S10", "S12", "S13"))
        assert inputs == pytest.approx(outputs, rel=0.001)

    reacted = sum(mass("S5", k) * n / materials[k]["molar_mass"]
                  for k, n in (("PG", 1), ("EG", 1), ("I", 2)))
    losses = mass("S6", "H") + mass("S8", "H")
    assert mass("S2", "H") == pytest.approx(reacted * materials["H"]["molar_mass"] + losses)
    assert mass("S3", "H") > mass("S2", "H")
    product = quantity("S12", None)
    assert mass("S12", "PG") / product >= 0.999
    assert mass("S1", "G") / product > 1.210
    assert mass("S2", "H") / product > 0.0265


def test_finishing_limits():
    import runpy

    case = runpy.run_path(str(ROOT / "scripts/balance.py"))
    assert math.ceil(case["nmin"]) == 33
    assert 3.42 < case["rmin"] < case["reflux"]


def test_energy_closure():
    states = {s["id"]: s["state"]["design"] for s in load("flowsheet")["streams"]}
    duty = {k: v["duty"]["value"] for k, v in states.items() if "duty" in v}
    # Net liquid reaction heat from D-004, eliminating intermediate acetol.
    release = (9 * 501 + 9.6 * 285.83 + 0.5 * (460 + 239.5)
               + 0.3 * 317 - 9.8 * 669.6) / 3.6
    exports = 0
    for tag in ("S6", "S8", "S10", "S12", "S13"):
        state = states[tag]
        hydrogen = state["composition"]["values"].get("H", 0)
        cp = 2.7 * (1 - hydrogen) + 14.4 * hydrogen
        exports += state["flow"]["value"] * cp * (state["temperature"]["value"] - 298) / 3600
    steam = sum(duty[k] for k in ("Q1", "Q2", "Q3", "Q4"))
    assert steam + duty["P1"] + release - exports == pytest.approx(
        duty["Q5"] + duty["Q6"], abs=0.5
    )
    assert 195 <= duty["Q6"] <= 205
    assert states["S10"]["temperature"]["value"] == 450
