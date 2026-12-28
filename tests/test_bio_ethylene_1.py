"""bio-ethylene-1 (#635): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core, the duties given by core's
conversion step or by scripts/balance.py) are read as YAML, and the statements the folder makes
in DESIGN.md, process.yaml and lca/ are checked against them:

- the reactor follows Arvidsson and Lundin's (2011) Table D1 and conversion;
- the design specifications hold (200 kt/a, 1 kg of dilution steam per kg of ethanol, the
  caustic's 2.1 mol NaOH per mol CO2, 2.5 mol% O2 in the flue gas);
- the product meets the polymer grade, the specific consumptions stated in process.yaml follow
  from the streams;
- the LCI links the ethanol to bioethanol-1, keeps biogenic and fossil CO2 apart, and the Tier 1
  dataset is gone;
- the process is public with CC-BY-4.0 and requires cheme-as-code 1.13.
"""

from __future__ import annotations

import csv
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "bio-ethylene-1"


def _load(rel: str) -> dict:
    return yaml.safe_load((PROCESS / rel).read_text(encoding="utf-8"))


def _text(rel: str) -> str:
    return " ".join((PROCESS / rel).read_text(encoding="utf-8").split())


@pytest.fixture(scope="module")
def comps() -> dict[str, dict]:
    return {c["id"]: c for c in _load("process/materials.yaml")["components"]}


@pytest.fixture(scope="module")
def streams() -> dict[str, dict]:
    sheet = _load("process/flowsheet.yaml")
    return {s["id"]: s["state"]["design"] for s in sheet["streams"] if "state" in s}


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


def test_the_reactor_follows_table_d1(streams, comps):
    feed, out = _kmol(streams["S6"], comps), _kmol(streams["S7"], comps)
    converted = feed["ETOH"] - out["ETOH"]
    assert converted / feed["ETOH"] == pytest.approx(0.995, abs=1e-4)
    formed = out["C2H4"] - feed.get("C2H4", 0.0)
    assert formed / converted == pytest.approx(0.988, abs=1e-4)
    # the eight selectivities add up to one: they are fractions of the converted ethanol
    reactions = {r["id"]: r for r in _load("process/reactions.yaml")["reactions"]}
    dehydration = ("DEH", "DEEF", "ACHF", "ETAF", "PROF", "BUTF", "COF", "CO2F")
    assert sum(reactions[r]["conversion"]["value"] for r in dehydration) == pytest.approx(0.995, abs=1e-5)


def test_the_design_specifications_hold(streams, comps):
    assert streams["S22"]["flow"]["value"] * 8000 / 1000 == pytest.approx(200000, rel=1e-4)
    ethanol = _kg(streams["S1"], comps)["ETOH"]
    assert _kg(streams["S24"], comps)["H2O"] / ethanol == pytest.approx(1.0, rel=1e-4)
    co2 = _kmol(streams["S13"], comps)["CO2B"]
    assert _kmol(streams["S15"], comps)["NAOH"] / co2 == pytest.approx(2.1, rel=1e-4)
    flue = _kmol(streams["S36"], comps)
    assert flue["O2"] / sum(flue.values()) == pytest.approx(0.025, rel=1e-3)


def test_the_product_is_polymer_grade(streams, comps):
    product = _kmol(streams["S22"], comps)
    total = sum(product.values())
    assert product["C2H4"] / total >= 0.9995
    assert product.get("C2H6", 0.0) / total <= 0.00041  # SRC-1: at most 0.041 mol% in the distillate
    assert product.get("CO", 0.0) == 0.0 and product.get("CO2B", 0.0) == 0.0


def test_the_stated_consumptions_follow_from_the_streams(streams, comps):
    t = streams["S22"]["flow"]["value"] / 1000.0
    ethanol = _kg(streams["S1"], comps)["ETOH"] / 1000.0 / t
    assert ethanol == pytest.approx(1.682, abs=0.001)
    mps = sum(_duty(streams, q) for q in ("Q1", "Q14", "Q8")) / 1000.0 / t
    assert mps == pytest.approx(1.55, abs=0.005)
    power = sum(_duty(streams, p) for p in ("P1", "P2", "P3", "P4")) / t
    assert power == pytest.approx(252, abs=1.0)
    cw = sum(_duty(streams, q) for q in ("Q5", "Q6", "Q7", "Q9", "Q13", "Q16", "Q17")) / 1000.0 / t
    assert cw == pytest.approx(1.97, abs=0.005)
    # K-501 is inside the plant. Its power and condenser heat enter the inventory once.
    assert _duty(streams, "P3") / t == pytest.approx(196, abs=1)
    with (PROCESS / "lca/inventory.csv").open(encoding="utf-8", newline="") as inventory:
        energy = {row["key"]: float(row["quantity"]) for row in csv.DictReader(inventory) if row["kind"] == "energy"}
    assert energy["feed:POWER"] == pytest.approx(power / 1000, rel=1e-5)
    assert energy["product:CW"] == pytest.approx(cw, rel=1e-5)
    assert {key for key in energy if key.startswith("product:")} == {"product:CW"}
    ng = streams["S33"]["flow"]["value"] / t
    assert ng == pytest.approx(19.7, abs=0.05)
    text = _text("process.yaml")
    for stated in ("1.682 kg as ethanol", "19.7 g of natural gas", "1.55 kWh MP steam", "0.252 kWh electricity", "1.97 kWh to cooling water"):
        assert stated in text


def test_biogenic_and_fossil_co2_apart(streams, comps):
    t = streams["S22"]["flow"]["value"] / 1000.0
    flue = _kg(streams["S36"], comps)
    assert flue["CO2"] / t == pytest.approx(53.9, abs=0.2)  # the natural gas's carbon
    assert flue["CO2B"] / t == pytest.approx(71.8, abs=0.2)  # the fired by-products' carbon
    ng_c = _kmol(streams["S33"], comps)["CH4"]
    assert _kmol(streams["S36"], comps)["CO2"] == pytest.approx(ng_c, rel=1e-5)
    lca = _load("lca/lca.yaml")
    origins = {f["key"]: f["elementary"]["origin"] for f in lca["flows"] if "elementary" in f}
    assert origins["emission:CO2"] == "fossil" and origins["emission:CO2B"] == "biogenic"
    assert lca["carbon_accounting"]["content"]["feed:ETF"]["biogenic_fraction"] == 1.0


def test_the_lci_links_and_the_tier1_dataset_is_gone():
    mappings = _load("lca/mappings.yaml")["exchanges"]
    assert mappings["feed:ETF"]["dataset"] == {"path": "processes/bioethanol-1/lca/dataset.yaml", "product": "product:ETOH"}
    assert mappings["feed:NAF"]["dataset"]["path"] == "processes/chlor-alkali-1/lca/dataset.yaml"
    assert not (PROCESS / "lca" / "datasets").exists()
    dataset = _load("lca/dataset.yaml")
    keys = {e["key"] for e in dataset["exchanges"]}
    assert {"feed:ETF", "feed:NAF", "feed:NG", "feed:MPS", "product:ETHP", "product:WW"} <= keys


def test_public_and_core_version():
    manifest = _load("process.yaml")
    assert manifest["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert _load("plant.yaml")["requires"] == "cheme-as-code>=1.13"
