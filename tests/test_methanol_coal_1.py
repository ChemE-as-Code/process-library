"""Independent boundary checks for the coal route (#3089)."""

import csv
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1] / "processes/methanol-coal-1"


def test_carbon_partition_and_inventory():
    materials = yaml.safe_load((ROOT / "process/materials.yaml").read_text())
    sheet = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text())
    mw = {c["id"]: c["molar_mass"] for c in materials["components"]}
    states = {s["id"]: s["state"]["design"] for s in sheet["streams"]}

    def kmol(stream, component):
        state = states[stream]
        mass = state["flow"]["value"] * state["composition"]["values"][component]
        return mass / mw[component]

    product = kmol("S21", "MEOH")
    assert product * mw["MEOH"] * 8000 == pytest.approx(1.8e9)
    assert kmol("S12", "H2") == pytest.approx(2 * kmol("S12", "CO"))
    assert kmol("S16", "N2") == pytest.approx(0.96 * kmol("S15", "N2"))
    assert kmol("S19", "CO2") == pytest.approx(kmol("S17", "CO"))
    emitted = kmol("S9", "CO2") + kmol("S19", "CO2")
    assert product + emitted == pytest.approx(100 * kmol("S1", "FUEL"))

    with (ROOT / "lca/inventory.csv").open() as handle:
        inventory = {row["key"]: row for row in csv.DictReader(handle)}
    direct = inventory["emission:CO2"]
    assert direct["unit"] == "kg"
    assert float(direct["quantity"]) == pytest.approx(
        emitted * mw["CO2"] / (product * mw["MEOH"]), rel=1e-5
    )
