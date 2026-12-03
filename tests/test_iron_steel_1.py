"""iron-steel-1 (#659): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core, energy streams given by
scripts/balance.py) are read as YAML and checked against what the folder states:

- 500 t/h of crude steel; 310 kg coke and 170 kg coal per t of hot metal (480, inside the
  BREF's 453 to 514); hot metal with 4.5 % C and 0.5 % Si; BF slag CaO/SiO2 1.15;
- the top gas inside the BREF's composition and volume ranges (DESIGN.md D-006);
- the carbon of the feeds leaves with the steel and the stacks;
- the electricity bus balances; the Tier 1 dataset is gone and the benchmark binds the new keys.
"""

from __future__ import annotations

from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "iron-steel-1"
VM = 22.414


def _load(rel: str, root: Path = PROCESS) -> dict:
    return yaml.safe_load((root / rel).read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def sheet() -> dict:
    return _load("process/flowsheet.yaml")


@pytest.fixture(scope="module")
def streams(sheet) -> dict[str, dict]:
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


def _flow(streams: dict, sid: str) -> float:
    return float(streams[sid]["flow"]["value"])


def test_rates(streams, mw):
    hm = _flow(streams, "S19")
    assert _flow(streams, "S35") == pytest.approx(500000, rel=1e-4)
    assert _flow(streams, "S11") / hm == pytest.approx(0.310, rel=1e-3)
    assert _flow(streams, "S12") / hm == pytest.approx(0.170, rel=1e-3)
    assert 453 <= (_flow(streams, "S11") + _flow(streams, "S12")) / hm * 1000 <= 514
    metal = _kg(streams, mw, "S19")
    assert metal["C"] / hm == pytest.approx(0.045, rel=1e-3)
    assert metal["SI"] / hm == pytest.approx(0.005, rel=0.02)
    slag = _kg(streams, mw, "S20")
    assert slag["CAO"] / slag["SIO2"] == pytest.approx(1.15, rel=1e-3)
    assert 150.0 <= _flow(streams, "S20") / hm * 1000 <= 346.6


def test_top_gas_inside_the_bref_ranges(streams, mw):
    kg = _kg(streams, mw, "S21")
    mol = {k: v / mw[k] for k, v in kg.items() if v > 0 and k != "H2O"}
    total = sum(mol.values())
    x = {k: v / total for k, v in mol.items()}
    assert 0.20 <= x["CO"] <= 0.28
    assert 0.17 <= x["CO2"] <= 0.25
    assert 0.01 <= x["H2"] <= 0.05
    assert 0.50 <= x["N2"] + x.get("AR", 0.0) <= 0.55
    nm3 = total * VM / (_flow(streams, "S19") / 1000)
    assert 1200 <= nm3 <= 2000


def test_carbon_balance(streams, mw):
    def carbon(sid: str) -> float:
        kg = _kg(streams, mw, sid)
        per = {"C": 1, "CO": 1, "CO2": 1, "CH4": 1, "CACO3": 1, "MGCO3": 1}
        return sum(kg.get(k, 0.0) / mw[k] * n * 12.011 for k, n in per.items())
    c_in = sum(carbon(s) for s in ("S2", "S3", "S4", "S11", "S12", "S26", "S27", "S42"))
    c_out = sum(carbon(s) for s in ("S35", "S8", "S24", "S41", "S44", "S47"))
    assert c_out == pytest.approx(c_in, rel=1e-3)


def test_electricity_bus(sheet):
    duty = {s["id"]: s["state"]["design"]["duty"]["value"] for s in sheet["streams"]
            if s.get("kind") == "energy"}
    assert duty["P1"] == pytest.approx(duty["P2"] + duty["P3"] + duty["P4"] + duty["P5"], abs=0.5)
    assert duty["P5"] > 0


def test_tier_1_dataset_removed_and_benchmark_binds_new_keys():
    assert not (PROCESS / "lca" / "datasets").exists()
    bench = _load("benchmarks/iron-steel.yaml", KIT)
    binding = next(d for d in bench["datasets"] if d["process"] == "iron-steel-1")
    dataset = _load("lca/dataset.yaml")
    assert binding["dataset"] == dataset["id"]
    keys = {e["key"] for e in dataset["exchanges"]}
    for kpi in binding["kpis"].values():
        for token in kpi["expression"].replace("(", " ").replace(")", " ").split():
            if ":" in token and not token.startswith("const:"):
                assert token in keys, token
