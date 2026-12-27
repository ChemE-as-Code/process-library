"""Issue 1468 — check yield bases, water removal and cut-off independently."""

from pathlib import Path

import pytest
import yaml

PROCESSES = Path(__file__).resolve().parents[1] / "processes"
PLANT = PROCESSES / "caprolactam-pa6-recycling-1"


def test_recovery_and_evaporation():
    sheet = yaml.safe_load((PLANT / "process/flowsheet.yaml").read_text())
    states = {s["id"]: s["state"]["design"] for s in sheet["streams"]}

    def rate(stream, component):
        state = states[stream]
        return state["flow"]["value"] * state["composition"]["values"].get(component, 0)

    dry = rate("S1", "PA6")
    product = rate("S10", "CL")
    assert product <= dry
    assert product / dry == pytest.approx(0.931)
    assert product / states["S1"]["flow"]["value"] == pytest.approx(0.92169)
    assert dry == pytest.approx(product + rate("S5", "PA6") + rate("S11", "CL"))
    assert rate("S2", "H2O") == pytest.approx(5 * states["S1"]["flow"]["value"])
    assert states["S7"]["composition"]["values"]["CL"] == pytest.approx(0.90)
    assert rate("S6", "H2O") == pytest.approx(4905.5)
    assert rate("S8", "H2O") == pytest.approx(104.5)
    assert states["Q1"]["duty"]["value"] == pytest.approx(4112.5)
    assert rate("S8", "H2O") == pytest.approx(rate("S7", "H2O"))
    assert states["Q3"]["duty"]["value"] == pytest.approx(rate("S8", "H2O") * 2300 / 3600)


def test_cutoff_and_primary_supply():
    scope = yaml.safe_load((PLANT / "lca/lca.yaml").read_text())
    assert scope["system_model"] == "cutoff"
    assert next(f for f in scope["flows"] if f["key"] == "feed:SCRAP")["free"]
    links = yaml.safe_load((PROCESSES / "polyamide-6-1/lca/mappings.yaml").read_text())
    assert links["exchanges"]["feed:CPLF"]["dataset"] == {
        "path": "processes/caprolactam-1/lca/dataset.yaml",
        "product": "product:PROD",
    }
