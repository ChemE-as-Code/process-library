"""lime-1 (#618): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core and given by
scripts/balance.py) are read as YAML and checked against what the folder states:

- the stone is SRC-1 Table 6.29 as minerals with 2 wt% moisture;
- the product is 500 t/d of quicklime with 93.6 wt% CaO and 1.5 wt% residual CO2;
- process and fuel CO2 are kept apart and have the stated values per t;
- the fuel heat per t lies inside the CLM BREF's PFRK range;
- the Tier 1 dataset is gone, every consumer links the Tier 2 dataset by product:quicklime and
  the benchmark binds it by its keys.
"""

from __future__ import annotations

from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "lime-1"
CONSUMERS = ("alumina-1", "bioethanol-1", "hydrogen-fluoride-1", "iron-steel-1", "kraft-pulp-1",
             "lactic-acid-1", "titanium-dioxide-1", "titanium-dioxide-sulfate-1", "waste-incineration-1")


def _load(rel: str, root: Path = PROCESS) -> dict:
    return yaml.safe_load((root / rel).read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def streams() -> dict[str, dict]:
    sheet = _load("process/flowsheet.yaml")
    return {s["id"]: s["state"]["design"] for s in sheet["streams"] if "state" in s}


@pytest.fixture(scope="module")
def materials() -> dict[str, dict]:
    return {c["id"]: c for c in _load("process/materials.yaml")["components"]}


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


def test_stone_is_table_6_29(streams, materials):
    stone = _kg(streams, materials, "S1")
    total = sum(stone.values())
    dry = total - stone["H2O"]
    assert stone["H2O"] / total == pytest.approx(0.02, abs=1e-6)
    # MgO 0.91 % as MgCO3; Al2O3 0.27, Fe2O3 0.09; SiO2 with TiO2, K2O, Na2O, SO3 0.43 %
    assert stone["MGCO3"] / dry == pytest.approx(0.0091 * 84.313 / 40.304, rel=1e-4)
    assert stone["AL2O3"] / dry == pytest.approx(0.0027, rel=1e-3)
    assert stone["FE2O3"] / dry == pytest.approx(0.0009, rel=1e-3)
    assert stone["SIO2"] / dry == pytest.approx(0.0043, rel=1e-3)


def test_product(streams, materials):
    product = _kg(streams, materials, "S9")
    total = sum(product.values())
    assert total * 24 / 1000 == pytest.approx(500, rel=1e-5)
    assert product["CAO"] / total == pytest.approx(0.936, abs=0.001)
    assert product["CACO3"] * 44.009 / 100.086 / total == pytest.approx(0.015, abs=2e-4)
    byproduct = sum(_kg(streams, materials, "S11").values())
    assert byproduct / (byproduct + total) == pytest.approx(0.03, abs=1e-3)


def test_process_and_fuel_co2(streams, materials):
    product = sum(_kg(streams, materials, "S9").values())
    stack = _kg(streams, materials, "S8")
    assert stack["CO2P"] / product == pytest.approx(0.775, abs=0.001)
    assert stack["CO2F"] / product == pytest.approx(0.198, abs=0.001)
    # the fuel CO2 is the methane burnt; nothing of the carbonates lands in CO2F
    fuel = float(streams["S2"]["flow"]["value"])
    assert stack["CO2F"] == pytest.approx(fuel * 44.009 / 16.043, rel=1e-4)


def test_fuel_heat_inside_bref_pfrk_range(streams, materials):
    product = sum(_kg(streams, materials, "S9").values())
    gj_per_t = float(streams["S2"]["flow"]["value"]) * 50.025 / product
    assert 3.2 <= gj_per_t <= 4.2
    assert gj_per_t == pytest.approx(3.61, abs=0.01)


def test_tier_1_dataset_gone_and_consumers_relinked():
    assert not (PROCESS / "lca" / "datasets").exists() or not list((PROCESS / "lca" / "datasets").glob("*.yaml"))
    assert (PROCESS / "lca" / "dataset.yaml").exists()
    for proc in CONSUMERS:
        maps = _load("lca/mappings.yaml", KIT / "processes" / proc)["exchanges"]
        links = [m["dataset"] for m in maps.values() if isinstance(m, dict) and "dataset" in m
                 and m["dataset"]["path"].startswith("processes/lime-1/")]
        assert links == [{"path": "processes/lime-1/lca/dataset.yaml", "product": "product:quicklime"}], proc


def test_benchmark_binds_the_tier_2_keys():
    bench = _load("benchmarks/cement-lime.yaml", KIT)
    binding = next(d for d in bench["datasets"] if d["process"] == "lime-1")
    dataset = _load("lca/dataset.yaml")
    assert binding["dataset"] == dataset["id"]
    keys = {e["key"] for e in dataset["exchanges"]}
    for kpi in binding["kpis"].values():
        for token in kpi["expression"].replace("(", " ").replace(")", " ").split():
            if ":" in token and not token.startswith("const:"):
                assert token in keys, token
