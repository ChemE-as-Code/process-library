"""isophorone-1 (coverage rank 152): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core, the duties and temperatures
given by scripts/balance.py) are read as YAML, and the statements the folder makes in DESIGN.md,
README.md, process.yaml and lca/ are checked against them:

- R101's conversions are DE 1 095 818's per-pass figures (28 %, 78/9/13 %); the reactor feed
  holds about 20 wt% water and 0.06 wt% KOH;
- the design specification for 40 kt/a holds, the product meets the stated purity, the residue
  is US 9,035,102 B2's 0.12 kg/kg, the aqueous phase holds about 1 wt% isophorone, and the plant
  closes its mass and element balances;
- the specific consumptions stated in process.yaml and README.md follow from the streams;
- the LCI links the acetone to acetone-1; the registries, coverage and benchmarks name the entry;
  it is public with CC-BY-4.0 and requires cheme-as-code 1.14.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "isophorone-1"
MW = {"ACE": 58.080, "H2O": 18.015, "MO": 98.145, "IP": 138.210, "HC": 178.275, "KOH": 56.105}
ATOMS = {"ACE": {"C": 3, "H": 6, "O": 1}, "H2O": {"H": 2, "O": 1}, "MO": {"C": 6, "H": 10, "O": 1},
         "IP": {"C": 9, "H": 14, "O": 1}, "HC": {"C": 12, "H": 18, "O": 1}, "KOH": {"K": 1, "O": 1, "H": 1}}


def _load(rel: str) -> dict:
    return yaml.safe_load((PROCESS / rel).read_text(encoding="utf-8"))


def _text(rel: str) -> str:
    return " ".join((PROCESS / rel).read_text(encoding="utf-8").split())


@pytest.fixture(scope="module")
def sheet() -> dict:
    return _load("process/flowsheet.yaml")


@pytest.fixture(scope="module")
def streams(sheet) -> dict[str, dict]:
    return {s["id"]: s["state"]["design"] for s in sheet["streams"] if "state" in s}


def _kg(state: dict) -> dict[str, float]:
    comp = state["composition"]
    x = {c: v for c, v in comp["values"].items() if v > 0}
    flow = state["flow"]["value"]
    if comp["basis"] == "mole_fraction":
        total = sum(v * MW[c] for c, v in x.items())
        return {c: flow * v * MW[c] / total for c, v in x.items()}
    return {c: flow * v for c, v in x.items()}


def _w(state: dict, c: str) -> float:
    kg = _kg(state)
    return kg.get(c, 0.0) / sum(kg.values())


def _duty(streams, sid: str) -> float:
    return streams[sid]["duty"]["value"]


def test_r101_takes_the_patent_per_pass_figures(sheet):
    """D-004: 28 % of the inlet acetone, of it 78 % to isophorone, 9 % mesityl oxide, 13 % HC."""
    r101 = next(s for s in sheet["steps"] if s["id"] == "R101")["conversion"]
    assert sum(r101.values()) == pytest.approx(0.28, abs=1e-9)
    assert r101["IPF"] / 0.28 == pytest.approx(0.78)
    assert r101["MOF"] / 0.28 == pytest.approx(0.09)
    assert r101["HCF"] / 0.28 == pytest.approx(0.13)


def test_reactor_feed(streams):
    """D-003, D-005: about 20 wt% water (SRC-2's 80:20) and 0.06 wt% KOH (SRC-3)."""
    assert _w(streams["S3"], "H2O") == pytest.approx(0.20, abs=0.01)
    assert _w(streams["S3"], "KOH") == pytest.approx(0.0006, rel=1e-3)
    assert streams["S7"]["temperature"]["value"] == pytest.approx(493.15)


def test_rate_purity_residue_and_balances(streams, sheet):
    """D-002, D-006, D-007: 40 kt/a; 99.96 wt%; 0.12 kg/kg residue; 1 wt% isophorone in the water;
    mass and element balances close."""
    ip = _kg(streams["S20"])["IP"]
    assert ip * 8000 / 1000 == pytest.approx(40000, rel=1e-4)
    assert _w(streams["S20"], "IP") == pytest.approx(0.9996, abs=1e-4)
    assert streams["S21"]["flow"]["value"] / streams["S20"]["flow"]["value"] == pytest.approx(0.12, abs=0.002)
    assert _w(streams["S16"], "IP") == pytest.approx(0.01, abs=0.001)
    feeds = {f["id"] for f in sheet["feeds"]}
    products = {p["id"] for p in sheet["products"]}
    ins: dict[str, float] = {}
    outs: dict[str, float] = {}
    for s in sheet["streams"]:
        if s.get("kind") == "energy":
            continue
        side = ins if s["from"].split(".")[0] in feeds else outs if s["to"].split(".")[0] in products else None
        if side is None:
            continue
        for c, kg in _kg(s["state"]["design"]).items():
            for e, n in ATOMS[c].items():
                side[e] = side.get(e, 0.0) + kg / MW[c] * n
    for e in ins:
        assert ins[e] == pytest.approx(outs[e], rel=1e-5), e


def test_specific_consumptions_as_stated(streams):
    """process.yaml and README.md: the per-kg figures follow from the streams."""
    p = streams["S20"]["flow"]["value"]
    assert streams["S1"]["flow"]["value"] / p == pytest.approx(1.418, abs=5e-4)
    assert (_duty(streams, "Q1") + _duty(streams, "Q2")) / p == pytest.approx(2.11, abs=5e-3)
    assert sum(_duty(streams, q) for q in ("Q5", "Q7", "Q10")) / p == pytest.approx(1.24, abs=5e-3)
    cooling = sum(_duty(streams, q) for q in ("Q3", "Q4", "Q6", "Q8", "Q9", "Q11", "Q12")) / p
    assert cooling == pytest.approx(3.63, abs=5e-3)
    assert streams["S26"]["flow"]["value"] / p == pytest.approx(0.301, abs=5e-4)
    for text in (_text("process.yaml"), _text("README.md")):
        assert "1.418 kg" in text and "12.1 GJ/t" in text


def test_lci_links_and_dataset():
    maps = _load("lca/mappings.yaml")["exchanges"]
    assert maps["feed:ACEF"]["dataset"] == {"path": "processes/acetone-1/lca/dataset.yaml", "product": "product:ACETONE"}
    assert "feed:KOHF" not in maps  # a reported gap (D-011)
    # the residue to incineration, at the level of its fossil carbon (ADR 0053), never a supply (ADR 0042)
    assert maps["product:RES"]["use"] == "incineration-c75"
    dataset = (PROCESS / "lca" / "dataset.yaml").read_text(encoding="utf-8")
    assert "isophorone-by-liquid-phase-condensation-of-acetone-with-potassium-hydroxide-40-kt-a" in dataset


def test_registries_coverage_and_benchmarks():
    chems = {c["slug"] for c in yaml.safe_load((KIT / "chemicals" / "chemicals.yaml").read_text(encoding="utf-8"))["chemicals"]}
    assert "isophorone" in chems
    cov = yaml.safe_load((KIT / "coverage.yaml").read_text(encoding="utf-8"))["entries"]
    entry = next(e for e in cov if e["id"] == "isophorone")
    assert entry["covered_by"][0]["process"] == "isophorone-1"
    assert "isophorone" in next(e for e in cov if e["id"] == "cumene-phenol")["feeds"]
    bench = (KIT / "benchmarks" / "oxygenates.yaml").read_text(encoding="utf-8")
    assert "process: isophorone-1" in bench
    assert "isophorone-1" in (KIT / "REFERENCE.md").read_text(encoding="utf-8")


def test_public_and_core_pin():
    proc = _load("process.yaml")
    assert proc["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert re.search(r"requires: cheme-as-code>=1\.14", (PROCESS / "plant.yaml").read_text(encoding="utf-8"))
