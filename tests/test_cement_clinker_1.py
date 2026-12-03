"""cement-clinker-1 (#626): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core and given by
scripts/balance.py) are read as YAML and checked against what the folder states:

- the raw meal at the preheater inlet has the oxide ratios of CEMCAP D3.2 Table 3.2;
- the clinker rate is 125 t/h, its free lime 0.7 wt%, its moduli those DESIGN.md D-005 states;
- the model's phases equal the Bogue formulas on its oxides within the CaSO4 and minor constituents;
- the calcination CO2 equals the carbonates of the raw materials, kept apart from the combustion CO2;
- the coal is the stated 3.1 GJ/t; the Tier 1 dataset is gone and the benchmark binds the new keys.
"""

from __future__ import annotations

from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "cement-clinker-1"
M = {"CAO": 56.077, "SIO2": 60.083, "AL2O3": 101.961, "FE2O3": 159.687}
PHASES = {"C3S": {"CAO": 3, "SIO2": 1}, "C2S": {"CAO": 2, "SIO2": 1},
          "C3A": {"CAO": 3, "AL2O3": 1}, "C4AF": {"CAO": 4, "AL2O3": 1, "FE2O3": 1}}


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


def _oxides(kg: dict, materials: dict) -> dict[str, float]:
    ox = {o: kg.get(o, 0.0) for o in M}
    for p, parts in PHASES.items():
        n = kg.get(p, 0.0) / materials[p]["molar_mass"]
        for o, k in parts.items():
            ox[o] += n * k * M[o]
    return ox


def test_raw_meal_has_the_cemcap_ratios(streams, materials):
    meal = _kg(streams, materials, "S10")
    assert meal["CACO3"] / meal["SIO2"] == pytest.approx(43.22 * 100.086 / 56.077 / 13.80, rel=1e-3)
    assert meal["SIO2"] / meal["FE2O3"] == pytest.approx(13.80 / 1.96, rel=1e-3)
    assert meal["AL2O3"] / meal["FE2O3"] == pytest.approx(3.25 / 1.96, rel=1e-3)
    assert 0.008 < meal["H2O"] / sum(meal.values()) < 0.012  # about 1 wt% (CEMCAP Table 3.2)


def test_clinker_rate_chemistry_and_bogue(streams, materials):
    clk = _kg(streams, materials, "S31")
    total = sum(clk.values())
    assert total == pytest.approx(125000.0, rel=1e-4)
    assert 100 * clk["CAO"] / total == pytest.approx(0.70, abs=0.02)  # free lime
    ox = {o: 100 * v / total for o, v in _oxides(clk, materials).items()}
    lsf = ox["CAO"] / (2.8 * ox["SIO2"] + 1.18 * ox["AL2O3"] + 0.65 * ox["FE2O3"])
    assert lsf == pytest.approx(0.95, abs=0.01)
    assert ox["SIO2"] / (ox["AL2O3"] + ox["FE2O3"]) == pytest.approx(2.56, abs=0.02)
    assert ox["AL2O3"] / ox["FE2O3"] == pytest.approx(1.79, abs=0.02)
    phase = {p: 100 * clk[p] / total for p in PHASES}
    assert phase["C4AF"] == pytest.approx(3.043 * ox["FE2O3"], rel=2e-3)
    assert phase["C3A"] == pytest.approx(2.650 * ox["AL2O3"] - 1.692 * ox["FE2O3"], rel=5e-3)
    assert phase["C3S"] == pytest.approx(59.6, abs=0.3)


def test_calcination_co2_is_the_carbonates_and_kept_apart(streams, materials):
    fresh = [_kg(streams, materials, s) for s in ("S1", "S2", "S3", "S4")]
    carb = sum(f.get("CACO3", 0) / 100.086 + f.get("MGCO3", 0) / 84.313 for f in fresh) * 44.009
    stack = _kg(streams, materials, "S7")
    assert stack["CO2"] == pytest.approx(carb, rel=1e-3)
    assert stack["CO2"] / 125.0 == pytest.approx(530.0, abs=1.5)  # kg/t
    assert stack["CO2F"] / 125.0 == pytest.approx(292.7, abs=1.5)


def test_coal_is_the_stated_fuel_energy(streams, materials):
    coal = float(streams["S14"]["flow"]["value"])
    assert coal * 27.15 / 125000.0 == pytest.approx(3.119, abs=0.005)  # GJ/t


def test_tier1_dataset_gone_and_benchmark_binds_the_new_keys():
    assert not (PROCESS / "lca" / "datasets" / "cement-clinker-dry-kiln-precalciner.yaml").exists()
    bench = _load("benchmarks/cement-lime.yaml", KIT)
    binding = next(b for b in bench["datasets"] if b["process"] == "cement-clinker-1")
    dataset = _load("lca/dataset.yaml")
    assert binding["dataset"] == dataset["id"]
    keys = {e["key"] for e in dataset["exchanges"]}
    for key in ("feed:COAL", "emission:CO2", "emission:CO2F", "product:CLK", "feed:POWER", "feed:LST"):
        assert key in keys
