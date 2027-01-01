"""tdi-1 (#1161): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core) are read as YAML, and the
statements the folder makes in DESIGN.md, README.md, process.yaml and lca/lca.yaml are checked
against them:

- the sourced ratios hold on the propagated streams (2.04 mol HNO3 per mol toluene, 72 wt%
  sulfuric acid in the stage 2 mixed acid, 6.52 mol hydrogen per mol DNT, 15 wt% TDA in ODCB,
  30 wt% phosgene solution, 5 mol phosgene per mol TDA);
- the overall mass balance closes over the plant's terminals;
- the stated per-kg consumptions follow from the streams, the residue and the hydrogenation water
  are the BREF's figures, and the phosgene is inside phosgene-1's output;
- the reactions balance by element; every heat stream reaches the LCI;
- the mass allocation's shares are the products' masses;
- the process is public with CC-BY-4.0, the coverage item names it, and every chemical it names
  is in the registry.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "tdi-1"


def _load(rel: str) -> dict:
    return yaml.safe_load((PROCESS / rel).read_text(encoding="utf-8"))


def _text(rel: str) -> str:
    return " ".join((PROCESS / rel).read_text(encoding="utf-8").split())


@pytest.fixture(scope="module")
def materials() -> dict:
    return _load("process/materials.yaml")


@pytest.fixture(scope="module")
def mw(materials) -> dict[str, float]:
    return {c["id"]: c["molar_mass"] for c in materials["components"]}


@pytest.fixture(scope="module")
def sheet() -> dict:
    return _load("process/flowsheet.yaml")


@pytest.fixture(scope="module")
def streams(sheet) -> dict[str, dict]:
    return {s["id"]: s for s in sheet["streams"]}


def _kg(streams, mw, sid: str) -> dict[str, float]:
    """Component mass flows, kg/h, of a material stream."""
    state = streams[sid]["state"]["design"]
    flow = state["flow"]["value"]
    comp = state["composition"]
    values = comp["values"]
    if comp["basis"] == "mass_fraction":
        return {c: flow * x for c, x in values.items()}
    mean = sum(x * mw[c] for c, x in values.items())
    return {c: flow * x * mw[c] / mean for c, x in values.items()}


def _kmol(streams, mw, sid: str) -> dict[str, float]:
    return {c: m / mw[c] for c, m in _kg(streams, mw, sid).items()}


def _flow(streams, sid: str) -> float:
    return streams[sid]["state"]["design"]["flow"]["value"]


def test_the_sourced_ratios_hold_on_the_streams(streams, mw):
    assert _kmol(streams, mw, "S2")["HNO3"] / _kmol(streams, mw, "S1")["TOL"] == pytest.approx(2.04, rel=1e-3)
    acid = _kg(streams, mw, "S6")
    assert acid["H2SO4"] / sum(acid.values()) == pytest.approx(0.72, rel=1e-3)
    assert _kmol(streams, mw, "S27")["H2"] / _kmol(streams, mw, "S24")["DNT"] == pytest.approx(6.52, rel=1e-3)
    amine = _kg(streams, mw, "S40")
    assert amine["ODCB"] / sum(amine.values()) == pytest.approx(0.85, rel=1e-3)
    phos = _kg(streams, mw, "S43")
    assert phos["COCL2"] / sum(phos.values()) == pytest.approx(0.30, rel=1e-3)
    assert _kmol(streams, mw, "S43")["COCL2"] / _kmol(streams, mw, "S40")["TDA"] == pytest.approx(5.0, rel=1e-3)


def test_each_steam_level_is_hot_enough_for_what_it_heats(sheet):
    """A steam level heats a step only if its saturation temperature is at least the declared
    min_approach above the hottest material stream leaving that step (DESIGN.md D-009)."""
    steam = {f["id"]: f["utility"] for f in sheet["feeds"] if f.get("utility", {}).get("kind") == "steam"}
    hottest: dict[str, float] = {}
    for s in sheet["streams"]:
        if s.get("kind") == "energy":
            continue
        step = s["from"].split(".")[0]
        temp = s["state"]["design"]["temperature"]["value"]
        hottest[step] = max(hottest.get(step, 0.0), temp)
    checked = 0
    for s in sheet["streams"]:
        if s.get("kind") != "energy":
            continue
        source, user = s["from"].split(".")[0], s["to"].split(".")[0]
        if source not in steam:
            continue
        supply = steam[source]["supply_temperature"]["value"]
        approach = steam[source]["min_approach"]["value"]
        assert hottest[user] + approach <= supply, (s["id"], source, user, hottest[user], supply)
        checked += 1
    assert checked == 10


def test_every_duty_is_assumed_with_its_arithmetic(sheet):
    duties = [s for s in sheet["streams"] if s.get("kind") == "energy"]
    assert len(duties) == 28
    for s in duties:
        duty = s["state"]["design"]["duty"]
        assert duty["provenance"] == "assumed" and duty["value"] > 0
        assert "ASSUMED" in duty["source"] and "placeholder" not in duty["source"]


def test_the_reactions_balance_by_element(materials):
    formula = {c["id"]: c["formula"] for c in materials["components"] if c.get("formula")}

    def atoms(f: str) -> dict[str, int]:
        out: dict[str, int] = {}
        for el, n in re.findall(r"([A-Z][a-z]?)(\d*)", f):
            out[el] = out.get(el, 0) + int(n or 1)
        return out

    for r in _load("process/reactions.yaml")["reactions"]:
        total: dict[str, float] = {}
        for comp, nu in r["stoichiometry"].items():
            for el, n in atoms(formula[comp]).items():
                total[el] = total.get(el, 0) + nu * n
        assert all(abs(v) < 1e-9 for v in total.values()), (r["id"], total)


def test_the_plant_balance_closes(sheet, streams):
    feeds = {f["id"] for f in sheet["feeds"]}
    products = {p["id"] for p in sheet["products"]}
    inflow = outflow = 0.0
    for s in sheet["streams"]:
        if s.get("kind") == "energy":
            continue
        term_from = s["from"].split(".")[0]
        term_to = s["to"].split(".")[0]
        if term_from in feeds:
            inflow += _flow(streams, s["id"])
        if term_to in products:
            outflow += _flow(streams, s["id"])
    assert outflow == pytest.approx(inflow, rel=1e-4)


def test_the_stated_consumptions_follow_from_the_streams(streams):
    tdi = _flow(streams, "S53")
    assert tdi == pytest.approx(12500, rel=1e-3)
    assert _flow(streams, "S1") / tdi == pytest.approx(0.615, abs=5e-4)
    assert _flow(streams, "S42") / tdi == pytest.approx(1.196, abs=1e-3)
    assert _flow(streams, "S55") / tdi == pytest.approx(0.882, abs=1e-3)
    assert _flow(streams, "S54") / tdi == pytest.approx(0.054, abs=5e-4)
    # the BREF's 0.7 m3 of hydrogenation water per t of TDA (10.2.2.1.2) and 0.05 t of residue per t of TDI
    assert _flow(streams, "S31") / _flow(streams, "S37") == pytest.approx(0.65, abs=0.01)
    text = _text("README.md")
    for stated in ("0.615 kg toluene", "1.196 kg phosgene", "0.882 kg", "0.054 kg"):
        assert stated in text


def test_the_phosgene_is_within_phosgene_1(streams):
    # phosgene-1 supplies the plant's phosgene: the tdi-1 takes 86 % of its liquid output
    phosgene1 = yaml.safe_load((KIT / "processes" / "phosgene-1" / "process" / "flowsheet.yaml").read_text(encoding="utf-8"))
    s7 = next(s for s in phosgene1["streams"] if s["id"] == "S7")["state"]["design"]["flow"]["value"]
    share = _flow(streams, "S42") / s7
    assert 0.8 < share < 1.0
    assert share == pytest.approx(0.862, abs=0.005)


def test_every_heat_stream_reaches_the_lci(sheet):
    lca = _load("lca/lca.yaml")
    keys = {f["key"] for f in lca["flows"]}
    utilities = {t["id"]: kind for kind, terms in (("feed", sheet["feeds"]), ("product", sheet["products"])) for t in terms if t.get("category") == "utility"}
    used = set()
    for s in sheet["streams"]:
        if s.get("kind") != "energy":
            continue
        for end in (s["from"], s["to"]):
            term = end.split(".")[0]
            if term in utilities:
                used.add(f"{utilities[term]}:{term}")
    assert used and used <= keys


def test_every_feed_and_product_reaches_the_lci(sheet):
    lca = _load("lca/lca.yaml")
    keys = {f["key"] for f in lca["flows"]}
    functional = lca["functional_unit"]["product"]
    for f in sheet["feeds"]:
        assert f"feed:{f['id']}" in keys, f["id"]
    for p in sheet["products"]:
        if p["id"] in (functional, *lca["allocation"]["coproducts"]):
            continue
        assert f"product:{p['id']}" in keys, p["id"]


def test_the_mass_allocation_shares_are_the_product_masses(streams):
    lca = _load("lca/lca.yaml")
    assert lca["allocation"]["method"] == "mass"
    products = {"TDIP": "S53", "HCLG": "S55"}
    assert set(lca["allocation"]["coproducts"]) == set(products)
    total = sum(_flow(streams, s) for s in products.values())
    shares = {p: _flow(streams, s) / total for p, s in products.items()}
    results = (PROCESS / "lca" / "results.md").read_text(encoding="utf-8")
    for p, share in shares.items():
        assert f"{p} {100 * share:.1f}%" in results


def test_publication_coverage_and_registry():
    meta = _load("process.yaml")
    assert meta["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert "#1161" in meta["description"]
    coverage = yaml.safe_load((KIT / "coverage.yaml").read_text(encoding="utf-8"))
    item = next(e for e in coverage["entries"] if e["id"] == "mdi-tdi")
    assert any(c["process"] == "tdi-1" for c in item.get("covered_by", []))
    registry = yaml.safe_load((KIT / "chemicals" / "chemicals.yaml").read_text(encoding="utf-8"))
    slugs = {c["slug"] for c in registry["chemicals"]}
    named = {e["chemical"].split("/")[0] for part in ("inputs", "outputs", "utilities") for e in meta["chemistry"][part]}
    assert named <= slugs, named - slugs


def test_deployment_matches_require_liquid_phase_evidence():
    record = _load("../../deployments/toluene-diisocyanate.yaml")
    assert record["processes"] == ["tdi-1"]
    plants = {plant["id"]: plant for plant in record["plants"]}
    assert plants["basf-ludwigshafen"]["status"] == "decommissioned"
    for plant in plants.values():
        if "tdi-1" in plant.get("same_route_as", []):
            assert "liquid-phase phosgenation" in plant["route"].lower()
