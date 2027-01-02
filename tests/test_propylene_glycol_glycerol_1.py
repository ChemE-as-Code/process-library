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
    assert states["S1"]["flow"]["value"] / product == pytest.approx(1.36115, abs=1e-5)
    assert mass("S2", "H") / product == pytest.approx(0.0326777, abs=1e-7)


def test_finishing_and_utility_limits():
    import runpy

    case = runpy.run_path(str(ROOT / "scripts/balance.py"))
    assert case["hot_min"] == pytest.approx(971.09, abs=0.005)
    assert case["cold_min"] == pytest.approx(1353.20, abs=0.005)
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
        duty["Q5"], abs=0.05
    )
    assert duty["Q6"] == duty["Q7"] == pytest.approx(230.903, abs=0.001)
    assert duty["Q4"] + duty["Q7"] == pytest.approx(6 * 8.92 * 55000 / 3600)
    assert steam == pytest.approx(991.76, abs=0.01)
    assert states["S12"]["flow"]["value"] == pytest.approx(678.63, abs=0.01)
    assert states["S5"]["composition"]["values"] == states["S15"]["composition"]["values"]
    temp = {k: v["temperature"]["value"] for k, v in states.items() if "temperature" in v}
    assert temp["S5"] - temp["S14"] >= 10
    assert temp["S15"] - max(temp["S2"], temp["S3"]) >= 10
    assert temp["S5"] - 432 >= 20
    cold = sum(mass_h2["flow"]["value"] * 14.4 * (temp["S14"] - temp[k])
               for k, mass_h2 in states.items() if k in ("S2", "S3"))
    cp = 2.7 + 11.7 * states["S5"]["composition"]["values"]["H"]
    assert cold == pytest.approx(states["S5"]["flow"]["value"] * cp * (temp["S5"] - temp["S15"]))
    assert states["S10"]["temperature"]["value"] == 450
