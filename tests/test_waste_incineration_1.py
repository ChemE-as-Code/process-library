"""waste-incineration-1 (#595): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core and given by
scripts/balance.py) are read as YAML and checked against what the folder states:

- the waste is the Tier 1 entry's ultimate analysis (carbon 37.78 % of the dry waste, 41.5 %
  fossil) in its lumped components;
- the SNCR's ammonia water is the 25 wt% solution, linked kg for kg to ammonium-hydroxide-1;
- the element balance of the whole plant closes for C, H, O, N, S, Cl and F;
- the net electricity and heat, the residues and the CO2 per t are the ones DESIGN.md states;
- the electrical bus and the district-heating condenser balance;
- the Tier 1 dataset is gone and the benchmark binds the Tier 2 dataset by its keys.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "waste-incineration-1"
ATOMIC = {"C": 12.011, "H": 1.008, "O": 15.999, "N": 14.007, "S": 32.06, "Cl": 35.45, "F": 18.998,
          "Ar": 39.948, "Ca": 40.078, "Si": 28.085}


def _load(rel: str, root: Path = PROCESS) -> dict:
    return yaml.safe_load((root / rel).read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def streams() -> dict[str, dict]:
    sheet = _load("process/flowsheet.yaml")
    return {s["id"]: s["state"]["design"] for s in sheet["streams"] if "state" in s}


@pytest.fixture(scope="module")
def materials() -> dict[str, dict]:
    return {c["id"]: c for c in _load("process/materials.yaml")["components"]}


def _atoms(formula: str) -> dict[str, int]:
    out: dict[str, int] = {}
    for element, count in re.findall(r"([A-Z][a-z]?)(\d*)", formula):
        out[element] = out.get(element, 0) + int(count or 1)
    return out


def _kg(streams: dict, materials: dict, sid: str) -> dict[str, float]:
    state = streams[sid]
    flow = float(state["flow"]["value"])
    comp = state["composition"]
    x = {k: float(v) for k, v in comp["values"].items()}
    if comp["basis"] == "mass_fraction":
        return {k: flow * v for k, v in x.items()}
    mass = {k: v * materials[k]["molar_mass"] for k, v in x.items()}
    total = sum(mass.values())
    return {k: flow * v / total for k, v in mass.items()}


def _elements(kg: dict[str, float], materials: dict) -> dict[str, float]:
    out: dict[str, float] = {}
    for k, m in kg.items():
        mm = materials[k]["molar_mass"]
        for e, n in _atoms(materials[k]["formula"]).items():
            out[e] = out.get(e, 0.0) + m / mm * n * ATOMIC[e]
    return out


def _duty(streams: dict, sid: str) -> float:
    return float(streams[sid]["duty"]["value"])


FEEDS = ("S1", "S2", "S3", "S4", "S20", "S21", "S24")
OUTLETS = ("S6", "S10", "S26", "S27")


def test_waste_is_the_tier_1_ultimate_analysis(streams, materials):
    kg = _kg(streams, materials, "S1")
    t = sum(kg.values()) / 1000.0
    assert t == pytest.approx(20.0)
    dry = sum(kg.values()) - kg["H2O"]
    carbon = _elements({k: kg[k] for k in ("ORGF", "ORGB")}, materials)["C"]
    assert carbon / dry == pytest.approx(0.3778, rel=1e-5)
    fossil = _elements({"ORGF": kg["ORGF"]}, materials)["C"]
    assert fossil / carbon == pytest.approx(0.415, rel=1e-5)
    assert kg["H2O"] / 1000.0 / t == pytest.approx(0.275)


def test_ammonia_water_is_the_25_wt_solution_linked_kg_for_kg(streams):
    s4 = streams["S4"]
    assert float(s4["flow"]["value"]) == pytest.approx(45.0)  # 2.25 kg/t x 20 t/h
    assert s4["composition"]["values"] == {"NH3": 0.25, "H2O": 0.75}
    link = _load("lca/mappings.yaml")["exchanges"]["feed:NH3W"]["dataset"]
    assert link == {"path": "processes/ammonium-hydroxide-1/lca/dataset.yaml", "product": "product:AQ"}


def test_element_balance_closes(streams, materials):
    into: dict[str, float] = {}
    out: dict[str, float] = {}
    for sid in FEEDS:
        for e, v in _elements(_kg(streams, materials, sid), materials).items():
            into[e] = into.get(e, 0.0) + v
    for sid in OUTLETS:
        for e, v in _elements(_kg(streams, materials, sid), materials).items():
            out[e] = out.get(e, 0.0) + v
    for element in ("C", "H", "O", "N", "S", "Cl", "F"):
        assert out[element] == pytest.approx(into[element], rel=1e-4), element


def test_per_tonne_numbers_as_stated(streams, materials):
    t = 20.0
    assert _duty(streams, "Q10") / t == pytest.approx(312.5, abs=0.1)  # kWh/t net electricity
    assert _duty(streams, "Q5") / t == pytest.approx(1639.5, abs=0.1)  # kWh/t net heat
    stack = _kg(streams, materials, "S27")
    assert stack["CO2"] / t == pytest.approx(439.47, abs=0.05)
    assert stack["CO2B"] / t == pytest.approx(587.11, abs=0.05)
    assert float(streams["S6"]["flow"]["value"]) / t == pytest.approx(234.4, abs=0.1)
    assert float(streams["S10"]["flow"]["value"]) / t == pytest.approx(30.0, abs=0.01)
    assert float(streams["S26"]["flow"]["value"]) / t == pytest.approx(37.5, abs=0.01)


def test_bus_and_condenser_balance(streams):
    gen = _duty(streams, "Q3")
    own = _duty(streams, "Q7") + _duty(streams, "Q8") + _duty(streams, "Q9")
    assert own / 20.0 == pytest.approx(107.0, abs=0.01)  # WI BREF Table 3.37 average
    assert gen - own == pytest.approx(_duty(streams, "Q10"), abs=0.2)
    assert _duty(streams, "Q6") / 20.0 == pytest.approx(163.0)  # CEWEP CHP self-used heat


def test_tier_1_dataset_gone_and_benchmark_bound():
    assert not (PROCESS / "lca" / "datasets").exists()
    dataset = _load("lca/dataset.yaml")
    bench = _load("benchmarks/waste-treatment.yaml", KIT)
    bound = [d for d in bench["datasets"] if d["process"] == "waste-incineration-1"]
    assert [d["dataset"] for d in bound] == [dataset["id"]]
    keys = {e["key"] for e in dataset["exchanges"]}
    for kpi in bound[0]["kpis"].values():
        for key in re.findall(r"[a-z]+:[A-Za-z0-9]+", kpi["expression"]):
            assert key in keys, key


def test_requires_core_1_13_and_is_public():
    assert _load("plant.yaml")["requires"] == "cheme-as-code>=1.13"
    assert _load("process.yaml")["publication"] == {"status": "public", "license": "CC-BY-4.0"}
