"""peracetic-acid-1 (#1448): the folder's stated numbers against its own flowsheet.

Fast and without core. The streams are read as YAML and compared with the reaction's
stoichiometry, the grade (US 9,573,893 B2 Example 8) and the statements of DESIGN.md:

- per kg of peracetic acid 0.790 kg acetic acid and 0.447 kg hydrogen peroxide react and 0.237 kg
  water forms;
- mass closes, the water of the 50 wt% peroxide included;
- the product is the 14.5 wt% grade, its hydrogen peroxide within 2 % of the analysis;
- the equilibrium of the same charge at the published constant is 12 % below the grade, the
  deviation DESIGN.md D-004 states;
- the inventory per kg of solution and per kg of contained peracetic acid is DESIGN.md D-010's;
- no vessel is larger than the tank in which the decomposition temperature was measured.
"""

from __future__ import annotations

import csv
import re
from pathlib import Path

import pytest
import yaml

PROCESS = Path(__file__).resolve().parents[1] / "processes" / "peracetic-acid-1"
FEEDS = ["S1", "S2", "S3", "S4", "S5", "S6"]
OUT = ["S10", "S14"]
MW = {"PAA": 76.051, "HAC": 60.052, "H2O2": 34.014, "H2O": 18.015}


def _flows(sid: str) -> dict[str, float]:
    """Component mass flows of a stream, kg/h."""
    flowsheet = yaml.safe_load((PROCESS / "process/flowsheet.yaml").read_text(encoding="utf-8"))
    state = {s["id"]: s for s in flowsheet["streams"]}[sid]["state"]["design"]
    total, comp = state["flow"]["value"], state["composition"]["values"]
    return {k: total * v for k, v in comp.items()}


def _sum(streams: list[str]) -> dict[str, float]:
    total: dict[str, float] = {}
    for sid in streams:
        for comp, kg in _flows(sid).items():
            total[comp] = total.get(comp, 0.0) + kg
    return total


def test_reaction_consumes_the_stoichiometric_amounts() -> None:
    feed, out = _sum(FEEDS), _sum(OUT)
    paa = out["PAA"]
    decomposed = out["O2"] * 2 * MW["H2O2"] / 31.998
    assert (feed["HAC"] - out["HAC"]) / paa == pytest.approx(0.790, abs=0.001)
    assert (feed["H2O2"] - out["H2O2"] - decomposed) / paa == pytest.approx(0.447, abs=0.001)
    water = out["H2O"] - feed["H2O"] - decomposed * MW["H2O"] / MW["H2O2"]
    assert water / paa == pytest.approx(0.237, abs=0.001)


def test_mass_closes() -> None:
    assert sum(_sum(OUT).values()) == pytest.approx(sum(_sum(FEEDS).values()), rel=5e-4)


def test_product_is_the_grade() -> None:
    product = _flows("S14")
    total = sum(product.values())
    assert total == pytest.approx(5.0e6 / 8000, rel=1e-3)
    assert product["PAA"] / total == pytest.approx(0.145, abs=1e-4)
    assert product["H2O2"] / total == pytest.approx(0.214, rel=0.02)


def test_published_constant_gives_the_stated_deviation() -> None:
    feed = _sum(FEEDS)
    acid, peroxide, water = (feed[c] / MW[c] for c in ("HAC", "H2O2", "H2O"))
    low, high = 0.0, min(acid, peroxide)
    for _ in range(80):
        x = (low + high) / 2
        if x * (water + x) < 2.10 * (acid - x) * (peroxide - x):
            low = x
        else:
            high = x
    share = x * MW["PAA"] / sum(feed.values())
    assert share == pytest.approx(0.128, abs=0.001)
    assert share / 0.145 - 1 == pytest.approx(-0.12, abs=0.005)
    assert "12.8 (12 % less)" in (PROCESS / "DESIGN.md").read_text(encoding="utf-8")


def test_design_inventory_table_matches_the_dataset() -> None:
    with (PROCESS / "lca/inventory.csv").open(encoding="utf-8", newline="") as handle:
        inventory = {row["key"]: float(row["quantity"]) for row in csv.DictReader(handle)}
    design = (PROCESS / "DESIGN.md").read_text(encoding="utf-8")
    rows = {"feed:HP": ("hydrogen peroxide 50 wt%, kg", 1), "feed:HACF": ("acetic acid, kg", 1),
            "feed:ACIDF": ("sulfuric acid 98.5 wt%, kg", 1),
            "feed:DW": ("demineralised water, kg", 1), "feed:HEDPF": ("HEDP, g", 1000),
            "feed:DPAF": ("dipicolinic acid, g", 1000), "feed:POWER": ("electricity, kWh", 1),
            "product:CHW": ("heat to chilled water, kWh", 1)}
    for key, (label, factor) in rows.items():
        found = re.search(rf"^\| {re.escape(label)} \| ([\d.]+) \| ([\d.]+) \|$", design, re.M)
        assert found, label
        assert float(found[1]) == pytest.approx(inventory[key] * factor, rel=0.005), label
        assert float(found[2]) == pytest.approx(inventory[key] * factor / 0.145, rel=0.005), label


def test_vessels_stay_below_the_tank_of_the_sadt_source() -> None:
    text = (PROCESS / "DESIGN.md").read_text(encoding="utf-8")
    found = re.search(r"17\.5 m3\*\*: ([\d.]+) m3 per ageing tank and ([\d.]+) m3", text)
    assert found and max(float(found[1]), float(found[2])) <= 17.5


def test_links_and_honest_status() -> None:
    mappings = (PROCESS / "lca/mappings.yaml").read_text(encoding="utf-8")
    for producer in ("hydrogen-peroxide-1", "acetic-acid-1", "sulfuric-acid-1"):
        assert producer in mappings
    manifest = yaml.safe_load((PROCESS / "process.yaml").read_text(encoding="utf-8"))
    assert manifest["maturity"] == "concept"
    assert manifest["validation"]["status"] == "unreviewed"
    assert manifest["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    readme = (PROCESS / "README.md").read_text(encoding="utf-8")
    for word in ("Self-accelerating", "Contamination", "Venting", "storage"):
        assert word in readme
