"""lubricants-1 (#1071): the folder's stated numbers against its own flowsheet.

Fast and without core: the additive and base oil shares follow the sourced formulation and sum to
1, the mass balance closes, heat and power are recomputed here from the stated inputs, the recipe
gives the flowsheet's rate, and the LCI links and the unlinked share are what README.md states.
"""

from __future__ import annotations

import math
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "lubricants-1"
FEEDS = ("S1", "S2", "S6", "S7", "S8", "S9")
# wt% of the blend as supplied, DESIGN.md D-003 (SRC-1, reference blend)
FORMULATION = {"S6": 0.45, "S7": 0.25 + 0.15, "S8": 0.06 + 0.03 + 0.015 + 0.10, "S9": 0.005}


def _load(rel: str) -> dict:
    return yaml.safe_load((PROCESS / rel).read_text(encoding="utf-8"))


def _text(rel: str) -> str:
    return " ".join((PROCESS / rel).read_text(encoding="utf-8").split())


@pytest.fixture(scope="module")
def state() -> dict[str, dict]:
    return {s["id"]: s["state"]["design"] for s in _load("process/flowsheet.yaml")["streams"]}


@pytest.fixture(scope="module")
def flow(state) -> dict[str, float]:
    return {k: v["flow"]["value"] for k, v in state.items() if "flow" in v}


@pytest.fixture(scope="module")
def per_kg() -> dict[str, float]:
    amounts = {e["key"]: e["amount"] for e in _load("lca/dataset.yaml")["exchanges"]}
    return {k: v / amounts["product:HYD46"] for k, v in amounts.items()}


def test_formulation_sums_to_one_and_the_balance_closes(flow, state):
    blend = sum(flow[s] for s in FEEDS)
    for sid, wt in FORMULATION.items():
        assert 100 * flow[sid] / blend == pytest.approx(wt, rel=5e-4)  # flows are rounded to 0.1 g/h
    base = flow["S1"] + flow["S2"]
    assert 100 * base / blend == pytest.approx(100 - sum(FORMULATION.values()), abs=1e-4)
    assert flow["S2"] / base == pytest.approx(0.28, abs=1e-5)
    assert blend == pytest.approx(flow["S13"] + flow["S14"], abs=1e-2)
    assert flow["S13"] / blend == pytest.approx(0.002, abs=1e-6)
    assert sum(state["S14"]["composition"]["values"].values()) == pytest.approx(1.0, abs=1e-6)


def _cp(t_c: float, sg: float) -> float:
    return 4.1868 * (0.388 + 0.00045 * (1.8 * t_c + 32)) / math.sqrt(sg)  # Cragoe 1929, eq. 5


def test_heat_and_power_follow_from_the_stated_inputs(flow, state):
    base, blend = flow["S1"] + flow["S2"], flow["S10"]
    sg = base / (flow["S1"] / 0.8594 + flow["S2"] / 0.8712)
    duty = {q: state[q]["duty"]["value"] for q in ("Q1", "Q2", "P1", "P2", "P3")}
    assert duty["Q1"] == pytest.approx(blend * _cp(40, sg) * 40 / 3600, rel=1e-3)
    assert duty["Q2"] == pytest.approx(flow["S14"] * _cp(50, 0.864) * 20 / 3600, rel=1e-3)
    assert duty["P1"] == pytest.approx(base / 3600 / (1000 * sg) * 500 / 0.5, rel=1e-3)
    assert duty["P2"] == pytest.approx(20 / 0.864 * 1.25 / 6.4, rel=1e-3)
    assert duty["P3"] == pytest.approx(blend / 3600 / 864 * 800 / 0.5, rel=1e-3)


def test_recipe_gives_the_flowsheet_rate(flow):
    recipe = _load("process/recipe.yaml")
    hours = sum(o["duration"]["value"] for o in recipe["unit_procedures"][0]["operations"])
    assert hours == pytest.approx(6.4)
    assert recipe["batch_size"]["value"] / hours == pytest.approx(flow["S14"], rel=1e-4)
    assert flow["S14"] * recipe["hours_per_year"]["value"] == pytest.approx(25e6, rel=1e-4)


def test_inventory_per_kg_is_what_the_readme_states(per_kg):
    assert per_kg["feed:BO150"] == pytest.approx(0.7138, abs=5e-5)
    assert per_kg["feed:BO500"] == pytest.approx(0.2776, abs=5e-5)
    additives = sum(per_kg[f"feed:{k}"] for k in ("ZDDP", "AOX", "MINOR", "DEFOAM"))
    assert additives == pytest.approx(0.0106, abs=5e-5)
    assert per_kg["feed:LPS"] == pytest.approx(0.0218, abs=5e-5)
    assert per_kg["feed:POWER"] == pytest.approx(0.0023, abs=5e-5)
    assert per_kg["product:WASTE"] == pytest.approx(0.0020, abs=5e-5)
    readme = _text("README.md")
    for stated in ("713.8 / 277.6 kg", "| 10.6 kg |", "21.8 / 2.3 kWh", "| 2.0 kg |"):
        assert stated in readme


def test_links_and_the_unlinked_share(per_kg):
    links = _load("lca/mappings.yaml")["exchanges"]
    assert links["feed:BO150"]["dataset"]["product"] == "product:BO2"
    assert links["feed:BO500"]["dataset"]["product"] == "product:BO3"
    unlinked = [k for k in ("feed:BO150", "feed:BO500", "feed:ZDDP", "feed:AOX", "feed:MINOR", "feed:DEFOAM") if k not in links]
    assert unlinked == ["feed:ZDDP", "feed:DEFOAM"]
    assert 100 * sum(per_kg[k] for k in unlinked) == pytest.approx(0.46, abs=0.005)
    assert "0.46 % of the product mass is an unlinked gap" in _text("README.md")


def test_entry_is_public_and_honest():
    manifest = _load("process.yaml")
    assert manifest["maturity"] == "concept"
    assert manifest["validation"]["status"] == "unreviewed"
    assert manifest["publication"] == {"status": "public", "license": "CC-BY-4.0"}
