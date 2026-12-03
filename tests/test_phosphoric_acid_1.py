"""phosphoric-acid-1 (#612): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core and given by
scripts/balance.py) are read as YAML and checked against what the folder states:

- the model rock reproduces the Khouribga analysis (33.4 % P2O5, 4.0 % F, 4.5 % CO2, 1.9 % SiO2);
- the product is 1000 t/d P2O5 of 54 % P2O5 merchant acid;
- the P2O5 efficiency is inside the BREF's 94-96 % for the dihydrate process;
- the fluorine divides as EFMA's typical dihydrate distribution;
- the specific consumptions are the ones DESIGN.md and process.yaml state;
- the Tier 1 dataset is gone, the benchmark binds the Tier 2 dataset by its keys and the
  sulfuric acid links sulfuric-acid-1.
(The flash cooler's water against the energy balance is checked by scripts/balance.py itself,
which the balance-scripts job runs.)
"""

from __future__ import annotations

from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "phosphoric-acid-1"
P2O5 = 141.943
H3PO4_TO_P2O5 = P2O5 / (2 * 97.994)


def _load(rel: str, root: Path = PROCESS) -> dict:
    return yaml.safe_load((root / rel).read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def streams() -> dict[str, dict]:
    sheet = _load("process/flowsheet.yaml")
    return {s["id"]: s["state"]["design"] for s in sheet["streams"] if "state" in s}


@pytest.fixture(scope="module")
def mw() -> dict[str, float]:
    return {c["id"]: c["molar_mass"] for c in _load("process/materials.yaml")["components"]}


def _kg(streams: dict, mw: dict, sid: str) -> dict[str, float]:
    state = streams[sid]
    flow = float(state["flow"]["value"])
    comp = state["composition"]
    x = {k: float(v) for k, v in comp["values"].items()}
    if comp["basis"] == "mass_fraction":
        return {k: flow * v for k, v in x.items()}
    mass = {k: v * mw[k] for k, v in x.items()}
    total = sum(mass.values())
    return {k: flow * v / total for k, v in mass.items()}


def _p2o5(kg: dict, mw: dict) -> float:
    return (kg.get("H3PO4", 0.0) / mw["H3PO4"] / 2 + kg.get("FAP", 0.0) / mw["FAP"] * 1.5
            + kg.get("DCPD", 0.0) / mw["DCPD"] / 2) * P2O5


def _f(kg: dict, mw: dict) -> float:
    atoms = {"FAP": 1, "CAF2": 2, "H2SIF6": 6, "HF": 1, "SIF4": 4}
    return 18.998 * sum(kg.get(c, 0.0) / mw[c] * n for c, n in atoms.items())


def test_model_rock_is_the_khouribga_analysis(streams, mw):
    rock = _kg(streams, mw, "S1")
    total = sum(rock.values())
    assert _p2o5(rock, mw) / total == pytest.approx(0.334, abs=0.0005)
    assert _f(rock, mw) / total == pytest.approx(0.040, abs=0.0005)
    assert rock["CACO3"] / mw["CACO3"] * 44.009 / total == pytest.approx(0.045, abs=0.0005)
    assert rock["SIO2"] / total == pytest.approx(0.019, abs=1e-6)


def test_product_rate_and_strength(streams, mw):
    acid = _kg(streams, mw, "S33")
    p2o5 = _p2o5(acid, mw)
    assert p2o5 == pytest.approx(41666.7, rel=1e-4)  # 1000 t/d
    assert p2o5 / sum(acid.values()) == pytest.approx(0.54, abs=1e-4)
    filter_acid = _kg(streams, mw, "S14")
    assert _p2o5(filter_acid, mw) / sum(filter_acid.values()) == pytest.approx(0.28, abs=1e-4)


def test_p2o5_efficiency_inside_the_bref_range(streams, mw):
    eta = _p2o5(_kg(streams, mw, "S33"), mw) / _p2o5(_kg(streams, mw, "S1"), mw)
    assert 0.94 <= eta <= 0.96


def test_fluorine_distribution(streams, mw):
    rock_f = _f(_kg(streams, mw, "S1"), mw)
    share = {sid: _f(_kg(streams, mw, sid), mw) / rock_f for sid in
             ("S33", "S21", "S23", "S24", "S25", "S38", "S40")}
    assert share["S33"] == pytest.approx(0.15, abs=0.005)  # acid
    assert share["S21"] == pytest.approx(0.43, abs=0.005)  # phosphogypsum
    assert share["S23"] + share["S24"] == pytest.approx(0.05, abs=0.002)  # reactor off-gas
    assert share["S25"] == pytest.approx(0.02, abs=0.002)  # flash cooler vapour
    assert share["S38"] + share["S40"] == pytest.approx(0.35, abs=0.005)  # concentrator vapour
    assert sum(share.values()) == pytest.approx(1.0, abs=1e-3)


def test_specific_consumptions(streams, mw):
    t = _p2o5(_kg(streams, mw, "S33"), mw) / 1000.0
    assert streams["S1"]["flow"]["value"] / 1000 / t == pytest.approx(3.12, abs=0.01)
    assert _kg(streams, mw, "S3")["H2SO4"] / 1000 / t == pytest.approx(2.66, abs=0.01)
    assert 4.0 <= streams["S20"]["flow"]["value"] / 1000 / t <= 7.0  # EFMA process water
    pg = _kg(streams, mw, "S21")
    dry = sum(v for k, v in pg.items() if k in ("FAP", "CAF2", "CACO3", "SIO2", "GANG", "GYP", "DCPD"))
    assert dry / 1000 / t == pytest.approx(4.99, abs=0.02)
    assert _kg(streams, mw, "S38")["H2SIF6"] / t == pytest.approx(46.6, abs=0.3)
    assert _kg(streams, mw, "S23")["CO2"] / t == pytest.approx(140.3, abs=0.5)
    stack_f = _kg(streams, mw, "S23")["HF"] * 18.998 / 20.006
    assert stack_f * 1000 / t == pytest.approx(40.0, abs=0.5)  # g F per t P2O5, EFMA new plants
    steam_t = streams["Q2"]["duty"]["value"] * 3600 / 2163.46 / 1000
    assert steam_t / t == pytest.approx(1.84, abs=0.01)
    power = streams["P1"]["duty"]["value"] + streams["P2"]["duty"]["value"]
    assert power / t == pytest.approx(180.0, abs=0.5)


def test_tier1_dataset_gone_and_links():
    assert not (PROCESS / "lca" / "datasets" / "phosphoric-acid-dihydrate.yaml").exists()
    dataset = _load("lca/dataset.yaml")
    bench = _load("benchmarks/phosphoric-acid.yaml", KIT)
    binding = next(b for b in bench["datasets"] if b["process"] == "phosphoric-acid-1")
    assert binding["dataset"] == dataset["id"]
    keys = {e["key"] for e in dataset["exchanges"]}
    for kpi in binding["kpis"].values():
        for token in kpi["expression"].replace("(", " ").replace(")", " ").split():
            if ":" in token and not token.startswith("const:"):
                assert token in keys, token
    mappings = _load("lca/mappings.yaml")["exchanges"]
    assert mappings["feed:ACID"]["dataset"]["path"] == "processes/sulfuric-acid-1/lca/dataset.yaml"
