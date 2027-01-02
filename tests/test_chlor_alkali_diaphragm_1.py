"""Regress the diaphragm case against the independent balance and product basis."""

import runpy
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1] / "processes" / "chlor-alkali-diaphragm-1"


def test_diaphragm_balance():
    flows = runpy.run_path(str(ROOT / "scripts/balance.py"))["flows"]
    sheet = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text())
    assert len(flows) == len(sheet["streams"])
    for stream in sheet["streams"]:
        state = stream["state"]["design"]
        expected = flows[stream["title"]]
        if "duty" in state:
            assert state["duty"]["value"] == pytest.approx(expected)
        else:
            assert {
                key: fraction * state["flow"]["value"]
                for key, fraction in state["composition"]["values"].items()
            } == pytest.approx(expected)
    product = flows["Caustic"]
    assert product["NaOH"] == pytest.approx(0.5 * sum(product.values()))
    assert product["NaCl"] == pytest.approx(0.01 * sum(product.values()))
    assert flows["Liquid chlorine"]["Cl2"] * 8000 == 100_000_000
    assert flows["Recovered crystals"]["NaCl"] + product["NaCl"] == pytest.approx(
        flows["Cell liquor"]["NaCl"]
    )


def test_gate_element_balance():
    """Compare atomic kmol at the gate, independently of the reaction extents."""
    import re
    from collections import Counter

    materials = yaml.safe_load((ROOT / "process/materials.yaml").read_text())
    components = {item["id"]: item for item in materials["components"]}
    sheet = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text())

    def atoms(terminals, endpoint):
        ids = {item["id"] for item in sheet[terminals]}
        totals = Counter()
        for stream in sheet["streams"]:
            if stream[endpoint].split(".")[0] not in ids or stream.get("kind") == "energy":
                continue
            state = stream["state"]["design"]
            for key, fraction in state["composition"]["values"].items():
                component = components[key]
                kmol = fraction * state["flow"]["value"] / component["molar_mass"]
                for atom, count in re.findall(r"([A-Z][a-z]?)([0-9]*)", component["formula"]):
                    totals[atom] += kmol * int(count or 1)
        return dict(totals)

    assert atoms("feeds", "from") == pytest.approx(atoms("products", "to"), rel=1e-8)
