"""phthalimide-1 (#161): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core and given by
scripts/balance.py) are read as YAML and checked against what the folder states:

- the conversion and the ammonia ratio are those computed from US 4,419,519 Example 2;
- the product is 10 000 t/a of 99.8 wt% phthalimide, 80 % of it from the melt;
- the specific consumptions per kg of product are the ones process.yaml and DESIGN.md state;
- the tempered-oil cooler Q1 (core's conversion duty) is the reaction heat less the feeds'
  preheat Q2 and Q3, and the hot oil, steam, power and cooling-water totals are the stated ones;
- the Tier 0 dataset is gone and the benchmark binds the regenerated dataset by its keys.
"""

from __future__ import annotations

from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "phthalimide-1"


def _load(rel: str) -> dict:
    return yaml.safe_load((PROCESS / rel).read_text(encoding="utf-8"))


def _text(rel: str) -> str:
    return " ".join((PROCESS / rel).read_text(encoding="utf-8").split())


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
    x = {k: float(v) for k, v in state["composition"]["values"].items()}
    mass = {k: v * materials[k]["molar_mass"] for k, v in x.items()}
    total = sum(mass.values())
    return {k: flow * v / total for k, v in mass.items()}


def _duty(streams: dict, sid: str) -> float:
    return float(streams[sid]["duty"]["value"])


def test_example_2_basis(streams, materials):
    # US 4,419,519 Example 2: 715 parts/h anhydride, 82.5 ammonia, 709 of 99.8 % product
    pa_fed = 715 / 148.117
    pi_made = 709 * 0.998 / 147.133
    reaction = {r["id"]: r for r in _load("process/reactions.yaml")["reactions"]}["IMID"]
    assert reaction["conversion"]["value"] == pytest.approx(pi_made / pa_fed, abs=2e-5)
    s1 = _kg(streams, materials, "S1")["PA"] / 148.117
    s4 = _kg(streams, materials, "S4")["NH3"] / 17.031
    assert s4 / s1 == pytest.approx((82.5 / 17.031) / pa_fed, rel=1e-4)


def test_product(streams, materials):
    product = _kg(streams, materials, "S19")
    total = sum(product.values())
    assert total * 8000 / 1000 == pytest.approx(10000, rel=1e-6)
    assert product["PI"] / total == pytest.approx(0.998, abs=2e-4)
    melt = _kg(streams, materials, "S11")["PI"]
    assert melt / product["PI"] == pytest.approx(0.80, abs=0.002)


def test_specific_consumptions(streams, materials):
    product = sum(_kg(streams, materials, "S19").values())
    stated = {"S1": 1.0086, "S4": 0.1164, "S14": 0.101, "S15": 0.191}
    for sid, value in stated.items():
        got = sum(_kg(streams, materials, sid).values()) / product
        assert got == pytest.approx(value, abs=6e-4), sid
        assert f"{value}" in _text("process.yaml"), sid


def test_energy(streams, materials):
    product = sum(_kg(streams, materials, "S19").values())
    q = {sid: _duty(streams, sid) for sid in ("Q1", "Q2", "Q3", "Q4", "Q6", "Q7", "Q8", "Q9", "Q10")}
    reaction = 124.9
    assert q["Q1"] + q["Q2"] + q["Q3"] == pytest.approx(reaction, abs=0.1)
    power = sum(_duty(streams, f"P{i}") for i in range(1, 7))
    per_kg = {
        "hot oil": (q["Q4"] + q["Q9"] + q["Q10"]) / product,
        "steam": q["Q8"] / product,
        "power": power / product,
        "cooling": (q["Q1"] + q["Q6"] + q["Q7"]) / product,
    }
    assert per_kg["hot oil"] == pytest.approx(0.0506, abs=1e-4)
    assert per_kg["steam"] == pytest.approx(0.0276, abs=1e-4)
    assert per_kg["power"] == pytest.approx(0.0204, abs=1e-4)
    assert per_kg["cooling"] == pytest.approx(0.267, abs=1e-3)


def test_tier_0_dataset_replaced():
    assert not (PROCESS / "lca" / "datasets").exists() or not any((PROCESS / "lca" / "datasets").iterdir())
    dataset = _load("lca/dataset.yaml")
    bench = yaml.safe_load((KIT / "benchmarks" / "nitrogen-organics.yaml").read_text(encoding="utf-8"))
    binding = next(d for d in bench["datasets"] if d["process"] == "phthalimide-1")
    assert binding["dataset"] == dataset["id"]
    keys = {e["key"] for e in dataset["exchanges"]}
    assert {"feed:PA", "feed:NH3", "feed:POWER", "feed:HOIL", "feed:LPS", "product:PIP"} <= keys
