"""anthraquinone-1 (#1465): the folder's stated numbers against its own flowsheet and inventory.

Fast and without core: elements close over the battery limit, the charge ratios are the sourced ones,
the consumptions agree with the step yields and stay above stoichiometry, and the LCI links and gaps
are what README.md and DESIGN.md state.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "anthraquinone-1"
FEEDS = ("S1", "S2", "S5", "S8", "S11", "S12", "S17", "S22", "S24", "S26", "S29", "S30", "S33")
OUTS = ("S9", "S19", "S28", "S36", "S38", "S39")


def _load(rel: str) -> dict:
    return yaml.safe_load((PROCESS / rel).read_text(encoding="utf-8"))


def _text(rel: str) -> str:
    return " ".join((PROCESS / rel).read_text(encoding="utf-8").split())


@pytest.fixture(scope="module")
def components() -> dict[str, dict]:
    return {c["id"]: c for c in _load("process/materials.yaml")["components"]}


@pytest.fixture(scope="module")
def kmol(components) -> dict[str, dict[str, float]]:
    """kmol/h of every component in every material stream."""
    out = {}
    for s in _load("process/flowsheet.yaml")["streams"]:
        state = s["state"]["design"]
        if "composition" not in state:
            continue
        x, flow = state["composition"], state["flow"]["value"]
        mw = {k: components[k]["molar_mass"] for k in x["values"]}
        if x["basis"] == "mass_fraction":
            out[s["id"]] = {k: flow * v / mw[k] for k, v in x["values"].items()}
        else:
            mean = sum(v * mw[k] for k, v in x["values"].items())
            out[s["id"]] = {k: flow * v / mean for k, v in x["values"].items()}
    return out


@pytest.fixture(scope="module")
def per_kg() -> dict[str, float]:
    amounts = {e["key"]: e["amount"] for e in _load("lca/dataset.yaml")["exchanges"]}
    return {k: v / amounts["product:AQ"] for k, v in amounts.items()}


@pytest.mark.parametrize("element", ["C", "H", "O", "Al", "Cl", "S", "Na"])
def test_elements_close_over_the_battery_limit(kmol, components, element):
    def total(streams) -> float:
        n = 0.0
        for sid in streams:
            for k, v in kmol[sid].items():
                counts = re.findall(r"([A-Z][a-z]?)(\d*)", components[k]["formula"])
                n += v * sum(int(d or 1) for e, d in counts if e == element)
        return n

    assert total(FEEDS) > 0
    assert total(OUTS) == pytest.approx(total(FEEDS), rel=1e-4)


def test_charge_ratios_are_the_sourced_ones(kmol):
    pa = kmol["S2"]["PA"]
    assert kmol["S5"]["ALCL3"] / pa == pytest.approx(2.15, rel=1e-4)
    assert (kmol["S1"]["BZ"] + kmol["S3"]["BZ"]) / pa == pytest.approx(3.5, rel=1e-3)
    assert kmol["S22"]["H2SO4"] / pa == pytest.approx(0.80, rel=1e-3)
    assert (kmol["S11"]["H2SO4"] + kmol["S22"]["H2SO4"]) / pa == pytest.approx(1.51, rel=1e-3)


def test_consumption_agrees_with_the_step_yields(kmol, per_kg):
    pa, aq = kmol["S2"]["PA"], kmol["S36"]["AQ"]
    # acylation, F-101 recovery, ring closure, F-102 and F-103 recoveries
    assert aq / pa == pytest.approx(0.9635 * 0.995 * 0.975 * 0.9975**2, rel=1e-4)
    assert aq / pa == pytest.approx(0.93, abs=5e-4)
    assert per_kg["feed:PAN"] > 0.711
    assert per_kg["feed:BENZ"] > 0.375
    assert kmol["S9"]["HCL"] / pa == pytest.approx(0.9635, rel=1e-4)


def test_inventory_per_kg_is_what_the_readme_states(per_kg):
    stated = {"feed:PAN": 0.764, "feed:BENZ": 0.436, "feed:ALCL": 1.478, "feed:ACID": 0.775, "product:HCLAQ": 0.604, "feed:POWER": 0.114}
    for key, value in stated.items():
        assert per_kg[key] == pytest.approx(value, abs=6e-4), key
    for key, value in {"feed:MPS": 1.56, "product:ALIQ": 9.34, "product:SPACID": 5.35}.items():
        assert per_kg[key] == pytest.approx(value, abs=6e-3), key
    readme = _text("README.md")
    for text in ("0.764 / 0.436 kg", "| 1.478 kg |", "| 0.775 kg |", "1.56 / 0.114 kWh", "| 0.604 kg |", "| 9.34 kg |", "| 5.35 kg |"):
        assert text in readme


def test_recipe_gives_the_flowsheet_rate():
    recipe = _load("process/recipe.yaml")
    flow = {s["id"]: s["state"]["design"].get("flow") for s in _load("process/flowsheet.yaml")["streams"]}
    assert recipe["batch_size"]["value"] / flow["S36"]["value"] == pytest.approx(8.240, abs=2e-3)
    assert flow["S36"]["value"] * recipe["hours_per_year"]["value"] == pytest.approx(2.5e6, rel=1e-4)


def test_links_and_the_acidic_liquors_stay_gaps(per_kg):
    links = _load("lca/mappings.yaml")["exchanges"]
    producers = {"feed:PAN": "phthalic-anhydride-1", "feed:BENZ": "btx-1", "feed:ALCL": "aluminium-chloride-anhydrous-1", "feed:ACID": "sulfuric-acid-1"}
    for key, process in producers.items():
        assert links[key]["dataset"]["path"] == f"processes/{process}/lca/dataset.yaml"
    for key in ("product:ALIQ", "product:SPACID"):
        assert key in per_kg
        assert key not in links
    assert "product:HCLAQ" not in links  # no credit for the by-product acid


def test_entry_is_public_and_honest():
    manifest = _load("process.yaml")
    assert manifest["maturity"] == "concept"
    assert manifest["validation"]["status"] == "unreviewed"
    assert manifest["publication"] == {"status": "public", "license": "CC-BY-4.0"}
