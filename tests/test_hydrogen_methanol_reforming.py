"""Independent material and utility checks for the ideal generator in issue #1547."""

import csv
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1] / "processes/hydrogen-methanol-reforming-1"


def test_reforming_basis():
    def read(name):
        return yaml.safe_load((ROOT / "process" / f"{name}.yaml").read_text())

    sheet = read("flowsheet")
    states = {s["id"]: s["state"]["design"] for s in sheet["streams"]}
    mw = {c["id"]: c["molar_mass"] for c in read("materials")["components"]}

    def mass(i):
        return states[f"S{i}"]["flow"]["value"]

    def mol(i, key):
        x = states[f"S{i}"]["composition"]["values"]
        return mass(i) * x.get(key, 0) / sum(mw[k] * v for k, v in x.items())

    feed = mol(1, "MEOH")
    assert mass(7) == pytest.approx(10)
    assert mass(1) / mass(7) == pytest.approx(7.5685, abs=0.00005)
    assert mol(3, "H2O") / feed == pytest.approx(1.5)
    assert mol(2, "H2O") + mol(5, "H2O") == pytest.approx(mol(3, "H2O"))
    assert mol(4, "CO2") / feed == pytest.approx(1)
    assert mol(7, "H2") / mol(6, "H2") == pytest.approx(0.70)
    assert mol(8, "CO2") == pytest.approx(feed)
    assert mol(10, "CO2") == pytest.approx(feed)
    assert mol(10, "H2O") == pytest.approx(mol(8, "H2"))
    assert mass(1) + mass(2) + mass(9) == pytest.approx(mass(7) + mass(10))
    for file in ("README.md", "DESIGN.md"):
        doc = (ROOT / file).read_text()
        for value in ("10 kg/h", "S/C 1.5", "100% conversion", "70% recovery", "7.5685"):
            assert value in doc


def test_element_closure_at_each_step():
    import re

    def load(name):
        return yaml.safe_load((ROOT / "process" / f"{name}.yaml").read_text())

    sheet = load("flowsheet")
    components = {c["id"]: c for c in load("materials")["components"]}
    for step in sheet["steps"]:
        residual = dict.fromkeys("CHON", 0.0)
        for stream in sheet["streams"]:
            if stream.get("kind") == "energy":
                continue
            sign = int(stream["to"].startswith(step["id"] + ".")) - int(
                stream["from"].startswith(step["id"] + ".")
            )
            state = stream["state"]["design"]
            x = state["composition"]["values"]
            mw = sum(components[k]["molar_mass"] * v for k, v in x.items())
            for k, fraction in x.items():
                rate = sign * state["flow"]["value"] * fraction / mw
                for element, count in re.findall(r"([A-Z])(\d*)", components[k]["formula"]):
                    residual[element] += rate * int(count or 1)
        assert residual == pytest.approx(dict.fromkeys("CHON", 0), abs=1e-8), step["id"]


def test_screening_utilities_per_kg_hydrogen():
    chemistry = yaml.safe_load((ROOT / "process.yaml").read_text())["chemistry"]
    utilities = {u["inventory_key"]: u["chemical"] for u in chemistry["utilities"]}
    assert utilities["feed:POWER"] == "electricity"
    assert utilities["product:CW"] == "cooling-water"

    with (ROOT / "lca/inventory.csv").open(newline="") as inventory:
        rows = {row["key"]: row for row in csv.DictReader(inventory)}

    for key, duty, streams in (
        ("feed:POWER", 0.0705 + 0.00246 + 1.196 + 0.276, {"W1", "W2", "W3", "W4"}),
        ("product:CW", 33.91, {"Q3"}),
    ):
        row = rows[key]
        assert set(row["streams"].split()) == streams
        assert row["provenance"] == "assumed"
        assert row["unit"] == "kWh"
        assert float(row["quantity"]) == pytest.approx(duty / 10)
        assert row["mapping"].startswith("missing:")
