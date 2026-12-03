"""polypropylene-1 (#616): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core, the duties given by core's
conversion steps or by scripts/balance.py) are read as YAML, and the statements the folder makes
in README.md, process.yaml and lca/ are checked against them:

- the design specifications hold (400 kt/a, 9.5 wt% propane and 40 ppm(wt) hydrogen in the
  reactor feed) and the loops leave about 32 and 50 wt% polymer;
- the degree of polymerisation of both loops is the design's 1500;
- the element balance of the plant closes (C and H through the polymer and its chain ends);
- the specific consumptions stated in process.yaml and README.md follow from the streams;
- the LCI links the feeds to their library producers and the Tier 1 dataset is gone;
- the process is public with CC-BY-4.0 and requires cheme-as-code 1.13.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "polypropylene-1"


def _load(rel: str) -> dict:
    return yaml.safe_load((PROCESS / rel).read_text(encoding="utf-8"))


def _text(rel: str) -> str:
    return " ".join((PROCESS / rel).read_text(encoding="utf-8").split())


@pytest.fixture(scope="module")
def sheet() -> dict:
    return _load("process/flowsheet.yaml")


@pytest.fixture(scope="module")
def comps() -> dict[str, dict]:
    return {c["id"]: c for c in _load("process/materials.yaml")["components"]}


@pytest.fixture(scope="module")
def streams(sheet) -> dict[str, dict]:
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


def _w(state: dict, comps, c: str) -> float:
    kg = _kg(state, comps)
    return kg.get(c, 0.0) / sum(kg.values())


def _per_t(streams, sid: str) -> float:
    """kg (or kWh for an energy stream) per t of pellets."""
    pellets = streams["S27"]["flow"]["value"] / 1000.0
    st = streams[sid]
    return (st["duty"]["value"] if "duty" in st else st["flow"]["value"]) / pellets


def test_design_specifications_hold(streams, comps):
    pp = _kg(streams["S27"], comps)["PP"]
    assert pp * 8000 / 1000 == pytest.approx(400_000, rel=1e-4)
    assert _w(streams["S4"], comps, "PRPN") == pytest.approx(0.095, abs=1e-5)
    assert _w(streams["S4"], comps, "H2") == pytest.approx(4.0e-5, rel=1e-3)
    assert _w(streams["S5"], comps, "PP") == pytest.approx(0.317, abs=0.002)
    assert _w(streams["S6"], comps, "PP") == pytest.approx(0.499, abs=0.002)


def test_degree_of_polymerisation_is_1500_in_both_loops(streams, comps):
    for s_in, s_out in (("S4", "S5"), ("S5", "S6")):
        n_in, n_out = _kmol(streams[s_in], comps), _kmol(streams[s_out], comps)
        units = n_out["PP"] - n_in.get("PP", 0.0)
        chains = n_out["HEND"] - n_in.get("HEND", 0.0)
        assert units / chains == pytest.approx(1500, rel=2e-3)


def test_plant_element_balance_closes(sheet, streams, comps):
    atoms = {"PROP": (3, 6), "PRPN": (3, 8), "H2": (0, 2), "PP": (3, 6), "HEND": (0, 2), "H2O": (0, 2), "N2": (0, 0)}
    feeds = {s["id"] for s in sheet["streams"] if s.get("kind", "material") == "material" and s["from"].split(".")[0] in {"C3F", "H2F", "STM", "NIT"}}
    products = {s["id"] for s in sheet["streams"] if s.get("kind", "material") == "material" and s["to"].split(".")[0] in {"PELLETS", "C3RET", "VENT", "WW"}}
    for i in (0, 1):
        inside = sum(v * atoms[c][i] for s in feeds for c, v in _kmol(streams[s], comps).items())
        outside = sum(v * atoms[c][i] for s in products for c, v in _kmol(streams[s], comps).items())
        assert outside == pytest.approx(inside, rel=1e-4)


def test_stated_consumptions_follow_from_the_streams(streams, comps):
    assert _per_t(streams, "S1") == pytest.approx(1028, abs=0.6)
    assert _per_t(streams, "S15") == pytest.approx(25.6, abs=0.1)
    assert _per_t(streams, "S2") * 1000 == pytest.approx(33, abs=0.5)
    assert _per_t(streams, "S17") == pytest.approx(64, abs=0.5)
    assert _per_t(streams, "S22") == pytest.approx(20, abs=0.1)
    assert _per_t(streams, "S25") == pytest.approx(58, abs=0.5)
    assert _per_t(streams, "S20") == pytest.approx(28, abs=0.5)
    power = sum(_per_t(streams, f"P{i}") for i in range(1, 8))
    assert power == pytest.approx(229, abs=0.5)
    assert _per_t(streams, "P6") == pytest.approx(160, abs=0.5)
    assert _per_t(streams, "Q3") + _per_t(streams, "Q7") == pytest.approx(78, abs=0.5)
    cooling = sum(_per_t(streams, q) for q in ("Q1", "Q2", "Q4", "Q5", "Q6", "Q8"))
    assert cooling == pytest.approx(798, abs=0.5)
    assert _per_t(streams, "Q1") + _per_t(streams, "Q2") == pytest.approx(525, abs=0.5)
    readme = _text("README.md")
    for phrase in ("1028 kg", "33 g", "64 kg", "229 kWh", "78 kWh", "798 kWh", "58 kg", "28 kg"):
        assert phrase in readme, phrase


def test_lci_links_the_library_producers():
    mappings = _load("lca/mappings.yaml")["exchanges"]
    assert mappings["feed:C3F"]["dataset"]["path"] == "processes/propylene-pdh-1/lca/datasets/propylene-propane-dehydrogenation.yaml"
    assert mappings["feed:H2F"]["dataset"]["path"] == "processes/hydrogen-1/lca/dataset.yaml"
    assert mappings["feed:NIT"]["dataset"]["product"] == "product:GANP"
    for m in mappings.values():
        path = m.get("dataset", {}).get("path")
        if path:
            assert (KIT / path).is_file(), path
    assert not (PROCESS / "lca" / "datasets").exists() or not list((PROCESS / "lca" / "datasets").glob("*.yaml"))
    dataset = _load("lca/dataset.yaml")
    keys = {e["key"] for e in dataset["exchanges"]}
    assert {"feed:C3F", "feed:H2F", "product:PELLETS", "product:C3RET"} <= keys


def test_manifest_is_public_and_needs_core_1_13():
    manifest = _load("process.yaml")
    assert manifest["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert manifest["maturity"] == "concept"
    assert re.search(r"cheme-as-code>=1\.13", (PROCESS / "plant.yaml").read_text(encoding="utf-8"))
    keys = {f.get("inventory_key") for part in ("inputs", "outputs", "utilities") for f in manifest["chemistry"][part]}
    assert {"feed:C3F", "feed:H2F", "product:PELLETS", "feed:POWER"} <= keys
