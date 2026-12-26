"""Audit the net streams independently of the reactor conversion model."""

import csv
import re
from collections import Counter
from pathlib import Path

import pytest
import yaml

PROCESS = Path(__file__).resolve().parents[1] / "processes/m-phenylenediamine-1/process"


def test_unit_balances():
    components = yaml.safe_load((PROCESS / "materials.yaml").read_text())["components"]
    flowsheet = yaml.safe_load((PROCESS / "flowsheet.yaml").read_text())
    weights = {c["id"]: c["molar_mass"] for c in components}
    atoms = {
        c["id"]: {a: int(n or 1) for a, n in re.findall(r"([CHNOS])(\d*)", c["formula"])}
        for c in components
    }
    for step in flowsheet["steps"]:
        residual = Counter()
        for stream in flowsheet["streams"]:
            sign = int(stream["to"].startswith(step["id"] + ".")) - int(
                stream["from"].startswith(step["id"] + ".")
            )
            state = stream["state"]["design"]
            mass = sign * state["flow"]["value"]
            residual["kg"] += mass
            comp = state["composition"]
            assert comp["basis"] == "mass_fraction"
            assert sum(comp["values"].values()) == pytest.approx(1)
            for key, fraction in comp["values"].items():
                for element, count in atoms[key].items():
                    residual[element] += count * mass * fraction / weights[key]
        for key, value in residual.items():
            assert value == pytest.approx(0, abs=1e-8), (step["id"], key)


def test_net_requirements_and_reject():
    streams = yaml.safe_load((PROCESS / "flowsheet.yaml").read_text())["streams"]
    states = {s["id"]: s["state"]["design"] for s in streams}
    mass = {key: state["flow"]["value"] for key, state in states.items()}
    product = mass["S15"]
    assert product == pytest.approx(7.2 * 0.99 * 108.144)
    assert mass["S1"] / product == pytest.approx(1.01335, abs=1e-5)
    assert mass["S2"] * 0.60 == pytest.approx(20 * 63.012)
    assert mass["S10"] / product == pytest.approx(0.112981, abs=1e-6)
    reject = states["S8"]["composition"]["values"]
    assert {k: v * mass["S8"] / 168.108 for k, v in reject.items()} == pytest.approx(
        {"M": 1.8, "O": 0.6, "P": 0.4}
    )


def test_acid_inventory_counts_solution_mass():
    streams = yaml.safe_load((PROCESS / "flowsheet.yaml").read_text())["streams"]
    states = {s["id"]: s["state"]["design"] for s in streams}
    with (PROCESS.parent / "lca/inventory.csv").open(newline="") as inventory:
        rows = {row["key"]: row for row in csv.DictReader(inventory)}
    for stream, component, strength, key in [
        ("S2", "NA", 0.60, "feed:NAF"),
        ("S3", "SA", 0.985, "feed:SAF"),
    ]:
        feed = states[stream]
        assert feed["composition"]["values"][component] == pytest.approx(strength)
        assert rows[key]["unit"] == "kg"
        assert float(rows[key]["quantity"]) == pytest.approx(
            feed["flow"]["value"] / states["S15"]["flow"]["value"], rel=5e-6
        )
