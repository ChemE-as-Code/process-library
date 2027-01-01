"""acrylate-esters-1 (#1104): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core for each case and given by
scripts/ester_balance.py) are read as YAML, and the statements the folder makes in DESIGN.md,
README.md, process.yaml, design-basis.yaml and lca/ are checked against them:

- the acrylic acid feed is 79.2 kmol/h in every case and each alcohol is fed at 0.9 mol per mol of
  acid at the bed's inlet (D-002, D-004);
- every alcohol feed is idle outside its own case;
- the overall yield of acid to ester lies in the range the patents' examples report (D-005);
- the product meets its stated specification in every case (D-008);
- every separator's recovery fractions lie in [0, 1] and add up to at most 1 per component;
- the specific consumptions stated in README.md and process.yaml follow from S1, S2B and S23;
- the bed's duty is core's and the preheater's DWSIM's (calculated), the other duties the script's (assumed);
- every heat stream reaches the LCI, and the case datasets of the non-main cases exist;
- the deployment records cover the four esters, and claim the resin route only where it is stated (D-015);
- the process is public with CC-BY-4.0 and requires cheme-as-code 1.17.
"""

from __future__ import annotations

import csv
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "acrylate-esters-1"

# case: (alcohol feed stream, alcohol component, ester component, product flow kg/h)
CASES = {
    "butyl": ("S2B", "BUOH", "BA", 9918.14),
    "methyl": ("S2M", "MEOH", "MA", 6641.73),
    "ethyl": ("S2E", "ETOH", "EA", 7739.52),
    "ethylhexyl": ("S2H", "EHOH", "EHA", 14235.4),
}
ALCOHOL_FEEDS = {"S2B", "S2M", "S2E", "S2H"}


def _load(rel: str) -> dict:
    return yaml.safe_load((PROCESS / rel).read_text(encoding="utf-8"))


def _text(rel: str) -> str:
    return " ".join((PROCESS / rel).read_text(encoding="utf-8").split())


@pytest.fixture(scope="module")
def sheet() -> dict:
    return _load("process/flowsheet.yaml")


@pytest.fixture(scope="module")
def mw() -> dict[str, float]:
    return {c["id"]: c["molar_mass"] for c in _load("process/materials.yaml")["components"]}


def _stream(sheet: dict, sid: str, case: str) -> dict:
    return next(s for s in sheet["streams"] if s["id"] == sid)["state"][case]


def _kmol(stream: dict, mw: dict) -> dict[str, float]:
    """Component flows in kmol/h of a stream given in kg/h with mole or mass fractions."""
    comp = stream["composition"]
    z = {k: v for k, v in comp["values"].items() if v}
    flow = stream["flow"]["value"]
    if comp["basis"] == "mole_fraction":
        mean = sum(v * mw[k] for k, v in z.items()) / sum(z.values())
        total = flow / mean
        return {k: v / sum(z.values()) * total for k, v in z.items()}
    return {k: flow * v / mw[k] for k, v in z.items()}


def _mass_fractions(stream: dict, mw: dict) -> dict[str, float]:
    n = _kmol(stream, mw)
    m = {k: v * mw[k] for k, v in n.items()}
    total = sum(m.values())
    return {k: v / total for k, v in m.items()}


def test_cases_are_declared(sheet):
    assert [c["id"] for c in sheet["cases"]] == ["butyl", "methyl", "ethyl", "ethylhexyl"]
    assert [c["id"] for c in sheet["cases"] if c.get("default")] == ["butyl"]


@pytest.mark.parametrize("case", CASES)
def test_acid_feed_is_the_capacity(sheet, mw, case):
    s1 = _stream(sheet, "S1", case)
    assert _kmol(s1, mw)["AA"] == pytest.approx(79.2, rel=1e-3)


@pytest.mark.parametrize("case", CASES)
def test_alcohol_ratio_at_the_bed_inlet(sheet, mw, case):
    _, alcohol, _, _ = CASES[case]
    s4 = _kmol(_stream(sheet, "S4", case), mw)
    assert s4[alcohol] / s4["AA"] == pytest.approx(0.9, rel=2e-4)


@pytest.mark.parametrize("case", CASES)
def test_only_the_cases_alcohol_is_fed(sheet, case):
    feed = CASES[case][0]
    for sid in ALCOHOL_FEEDS:
        flow = _stream(sheet, sid, case)["flow"]["value"]
        if sid == feed:
            assert flow > 1000, sid
        else:
            assert flow == 0, sid


@pytest.mark.parametrize("case", CASES)
def test_yield_of_acid_to_ester_is_the_patents(sheet, mw, case):
    _, _, ester, _ = CASES[case]
    made = _kmol(_stream(sheet, "S23", case), mw)[ester]
    fed = _kmol(_stream(sheet, "S1", case), mw)["AA"]
    # US 4 280 010 A: 96.6 to 96.9 %; US 4 464 229 A: 97.5 to 97.8 %
    assert 0.966 <= made / fed <= 0.978


@pytest.mark.parametrize("case", CASES)
def test_product_flow_and_specification(sheet, mw, case):
    _, alcohol, ester, flow = CASES[case]
    s23 = _stream(sheet, "S23", case)
    assert s23["flow"]["value"] == pytest.approx(flow, rel=1e-4)
    w = _mass_fractions(s23, mw)
    assert w[ester] >= 0.9995
    assert w["MEHQ"] == pytest.approx(15e-6, rel=0.05)
    assert w.get("H2O", 0) <= 25e-6
    assert w.get("AA", 0) <= 1e-6
    assert w.get(alcohol, 0) <= 0.0005


def test_stated_specific_consumption(sheet, mw):
    s1 = _stream(sheet, "S1", "butyl")["flow"]["value"]
    s2b = _stream(sheet, "S2B", "butyl")["flow"]["value"]
    product = _stream(sheet, "S23", "butyl")["flow"]["value"]
    assert round(s1 / product, 3) == 0.575
    assert round(s2b / product, 3) == 0.579
    for rel in ("README.md", "process.yaml"):
        text = _text(rel)
        assert "0.575 kg" in text and "0.579 kg" in text, rel


def test_recovery_fractions_are_shares(sheet):
    seen = 0
    for step in sheet["steps"]:
        rec = step.get("recovery")
        if not rec:
            continue
        seen += 1
        totals: dict[str, float] = {}
        for comps in rec["outlets"].values():
            for comp, share in comps.items():
                assert 0 <= share <= 1, (step["id"], comp)
                totals[comp] = totals.get(comp, 0) + share
        assert all(v <= 1 + 1e-12 for v in totals.values()), step["id"]
    assert seen >= 4


@pytest.mark.parametrize("case", CASES)
def test_duty_provenance(sheet, case):
    energy = {s["id"]: s["state"][case]["duty"] for s in sheet["streams"] if s.get("kind") == "energy"}
    assert energy["Q3"]["provenance"] == "calculated"
    # the preheater's duty is DWSIM's (process/simulation.yaml), the bed's core's
    assert energy["Q2"]["provenance"] == "calculated" and "DWSIM" in energy["Q2"]["source"]
    for qid in (f"Q{i}" for i in range(1, 14) if i not in (2, 3)):
        assert energy[qid]["provenance"] == "assumed" and energy[qid]["source"].startswith("scripts/ester_balance.py"), qid


def test_every_heat_stream_reaches_the_lci(sheet):
    with (PROCESS / "lca" / "inventory.csv").open(encoding="utf-8") as fh:
        cited = " ".join(row["streams"] for row in csv.DictReader(fh))
    for s in sheet["streams"]:
        if s.get("kind") == "energy":
            assert s["id"] in cited.split(), s["id"]


def test_case_datasets_exist_for_the_other_cases():
    lca = _load("lca/lca.yaml")
    assert lca["case"] == "butyl"
    files = {p.name for p in (PROCESS / "lca" / "datasets").glob("*.yaml")}
    for case in ("methyl", "ethyl", "ethylhexyl"):
        assert any(name.endswith(f"-{case}.yaml") for name in files), case


def test_alcohol_feeds_are_mapped_to_library_producers():
    exchanges = _load("lca/mappings.yaml")["exchanges"]
    assert exchanges["feed:AAF"]["dataset"]["path"] == "processes/acrylic-acid-1/lca/dataset.yaml"
    assert exchanges["feed:ALCM"]["dataset"]["path"] == "processes/methanol-1/lca/dataset.yaml"
    assert exchanges["feed:ALCE"]["dataset"]["path"] == "processes/ethanol-1/lca/dataset.yaml"
    assert exchanges["feed:ALCH"]["dataset"]["path"] == "processes/2-ethylhexanol-1/lca/dataset.yaml"
    assert exchanges["feed:ALCB"]["dataset"] == {"path": "processes/oxo-butanols-1/lca/dataset.yaml", "product": "product:NBOL"}
    for key in exchanges:
        assert key.split(":")[0] in {"feed", "product"}, key


def test_published_public_with_cc_by():
    publication = _load("process.yaml")["publication"]
    assert publication == {"status": "public", "license": "CC-BY-4.0"}


def test_requires_core_1_17():
    assert _load("plant.yaml")["requires"] == "cheme-as-code>=1.17"


def _plants() -> list[dict]:
    data = yaml.safe_load((KIT / "deployments" / "acrylate-esters.yaml").read_text(encoding="utf-8"))
    assert data["processes"] == ["acrylate-esters-1"] and data["issue"] == 1104
    return data["plants"]


@pytest.mark.parametrize("ester", ["methyl acrylate", "ethyl acrylate", "n-butyl acrylate", "2-ethylhexyl acrylate"])
def test_deployments_cover_each_ester_with_a_capacity(ester):
    products = [p["capacity"]["product"] for p in _plants() if "capacity" in p]
    assert any(product.startswith(ester) for product in products)


def test_same_route_needs_a_stated_resin_and_the_folder_says_what_is_open():
    """D-015: a plant is the design's route only if its sourced route names the resin."""
    same = [p for p in _plants() if "acrylate-esters-1" in p.get("same_route_as", [])]
    assert all("resin" in p["route"] for p in same)
    assert same == [], "a plant now claims the resin route: update D-015, README.md and process.yaml"
    for rel in ("README.md", "process.yaml"):
        assert "D-015" in _text(rel) and "all four" in _text(rel) and "ASSUMED" in _text(rel)
    assert "as industry runs it" not in _text("DESIGN.md")
