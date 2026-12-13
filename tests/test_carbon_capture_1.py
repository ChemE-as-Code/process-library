"""carbon-capture-1 (#638): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core, the duties given by core's
conversion step or by scripts/balance.py) are read as YAML, and the statements the folder makes
in DESIGN.md, README.md, process.yaml and lca/ are checked against them:

- the design point holds: 90 % of the flue gas's CO2 captured, rich loading 0.48 and lean 0.20
  mol/mol, 30 wt% MEA in the lean solvent, 1.6 kg MEA and 0.0348 kg NaOH per t of CO2 (TCM);
- the reboiler duty is TCM's 3.62 GJ per t of CO2 product; the product meets its registry grade;
- the specific consumptions stated in README.md follow from the streams;
- the LCI links MEA, NaOH and TEG to their library producers, keeps the flue gas and its
  passing gases free, and the high-purity Tier 1 dataset stays with its two consumers' links;
- the process is public with CC-BY-4.0 and requires cheme-as-code 1.13.
"""

from __future__ import annotations

from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "carbon-capture-1"


def _load(rel: str) -> dict:
    return yaml.safe_load((PROCESS / rel).read_text(encoding="utf-8"))


def _text(rel: str) -> str:
    return " ".join((PROCESS / rel).read_text(encoding="utf-8").split())


@pytest.fixture(scope="module")
def comps() -> dict[str, dict]:
    return {c["id"]: c for c in _load("process/materials.yaml")["components"]}


@pytest.fixture(scope="module")
def streams() -> dict[str, dict]:
    return {s["id"]: s["state"]["design"] for s in _load("process/flowsheet.yaml")["streams"] if "state" in s}


def _kmol(state: dict, comps) -> dict[str, float]:
    comp = state["composition"]
    x = {c: v for c, v in comp["values"].items() if v > 0}
    flow = state["flow"]["value"]
    if comp["basis"] == "mole_fraction":
        total = flow / sum(x[c] * comps[c]["molar_mass"] for c in x)
        return {c: total * v for c, v in x.items()}
    return {c: flow * v / comps[c]["molar_mass"] for c, v in x.items()}


def _kg(state: dict, comps) -> dict[str, float]:
    return {c: v * comps[c]["molar_mass"] for c, v in _kmol(state, comps).items()}


def _duty(streams, sid: str) -> float:
    return streams[sid]["duty"]["value"]


def test_the_design_point_holds(streams, comps):
    fg, gas = _kmol(streams["S1"], comps), _kmol(streams["S7"], comps)
    assert 1 - gas["CO2"] / fg["CO2"] == pytest.approx(0.90, abs=1e-3)
    rich, lean = _kmol(streams["S8"], comps), _kmol(streams["S22"], comps)
    assert rich["CO2"] / rich["MEA"] == pytest.approx(0.48, rel=1e-4)
    assert lean["CO2"] / lean["MEA"] == pytest.approx(0.20, abs=1e-3)
    kg = _kg(streams["S22"], comps)
    assert kg["MEA"] / sum(kg.values()) == pytest.approx(0.30, rel=1e-4)
    co2_t = _kg(streams["S30"], comps)["CO2"] / 1000.0
    assert streams["S20"]["flow"]["value"] / co2_t == pytest.approx(1.60, abs=0.005)  # kg MEA/t
    assert _kg(streams["S17"], comps)["NAOH"] / co2_t == pytest.approx(0.0348, rel=1e-3)  # kg NaOH/t


def test_reboiler_duty_and_product_grade(streams, comps):
    co2_kg = _kg(streams["S30"], comps)["CO2"]
    assert _duty(streams, "Q5") * 3.6 / co2_kg == pytest.approx(3.62, rel=1e-3)  # GJ/t = MJ/kg
    n = _kmol(streams["S30"], comps)
    total = sum(n.values())
    assert n["CO2"] / total >= 0.9995  # carbon-dioxide/dense-153bara-99.95
    assert n["H2O"] / total <= 500e-6
    assert streams["S30"]["pressure"]["value"] == 15300.0
    assert streams["S1"]["flow"]["value"] == 3927398.0  # power-generation-1's stack gas


def test_specific_consumptions_as_stated(streams, comps):
    t = sum(_kg(streams["S30"], comps).values()) / 1000.0
    power = sum(_duty(streams, k) for k in ("P1", "P2", "P3", "P4")) / t
    cw = sum(_duty(streams, k) for k in ("Q1", "Q2", "Q3", "Q6", "Q7", "Q8", "Q9", "Q10", "Q11")) / t
    assert power == pytest.approx(136.5, abs=0.1)
    assert (_duty(streams, "P2") + _duty(streams, "P3")) / t == pytest.approx(87.9, abs=0.1)
    assert cw == pytest.approx(1563, abs=1)
    assert _kg(streams["S7"], comps)["NH3"] / t == pytest.approx(0.289, abs=0.001)
    assert streams["S18"]["flow"]["value"] / t == pytest.approx(4.36, abs=0.01)
    text = _text("README.md")
    for stated in ("136.5 kWh", "3.62 GJ", "1563 kWh", "1.60 kg", "NH3 0.29 kg", "223.8 t/h"):
        assert stated in text


def test_the_lci_links_and_keeps_the_high_purity_dataset():
    links = _load("lca/mappings.yaml")["exchanges"]
    assert links["feed:MEAF"]["dataset"] == {"path": "processes/ethanolamines-1/lca/dataset.yaml", "product": "product:MEAP"}
    assert links["feed:NAOHF"]["dataset"] == {"path": "processes/chlor-alkali-1/lca/dataset.yaml", "product": "product:NAOH"}
    assert links["consumable:teg"]["dataset"]["path"] == "processes/ethylene-glycol-1/lca/dataset.yaml"
    assert links["feed:LPS"]["use"] == "steam-heat"
    assert links["product:RW"]["use"] == "incineration-c15"  # hazardous-waste incineration at its carbon level (ADR 0054, #309); was a reported gap
    flows = {f["key"]: f for f in _load("lca/lca.yaml")["flows"]}
    for key in ("feed:FG", "emission:CO2", "emission:N2", "emission:O2", "emission:AR", "emission:H2O"):
        assert flows[key]["free"] is True
    assert "elementary" in flows["emission:NH3"]
    assert sorted(p.name for p in (PROCESS / "lca" / "datasets").iterdir()) == ["co2-conditioning-ammonia-stripper-vent.yaml"]
    hp = "processes/carbon-capture-1/lca/datasets/co2-conditioning-ammonia-stripper-vent.yaml"
    for consumer, key in (("e-methane-1", "feed:CO2"), ("salicylic-acid-1", "feed:CO2F")):
        mapped = yaml.safe_load((KIT / "processes" / consumer / "lca" / "mappings.yaml").read_text(encoding="utf-8"))
        assert mapped["exchanges"][key]["dataset"]["path"] == hp


def test_requires_core_1_13_and_is_public():
    assert _load("plant.yaml")["requires"] == "cheme-as-code>=1.13"
    assert _load("process.yaml")["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert "Needs cheme-as-code 1.13.0" in _text("README.md")
