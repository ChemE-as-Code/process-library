"""neopentyl-glycol-1 (coverage rank 152): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core, the duties and temperatures
given by scripts/balance.py) are read as YAML, and the statements the folder makes in DESIGN.md,
README.md, process.yaml and lca/ are checked against them:

- the aldol feed holds the patent's ratios (isobutyraldehyde 1.1 and amine 0.04 mol per mol
  formaldehyde), and the reactions are element-balanced;
- the design specification for 80 kt/a holds, the product meets the purity stated, the plant
  closes its mass balance, and the yields stated in DESIGN.md D-008 follow from the streams;
- the caustic is spent before the hot columns (D-006) and its use is the one stated;
- DESIGN.md's duty table matches every energy stream, and the specific consumptions stated in
  process.yaml and README.md follow from the streams;
- the LCI links its feeds to the library's producers and carries the catalyst replacement;
- the registries, coverage, benchmarks and REFERENCE.md name the entry; it is public with
  CC-BY-4.0 and requires cheme-as-code 1.14.
"""

from __future__ import annotations

import re
from collections import Counter
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "neopentyl-glycol-1"


def _load(rel: str) -> dict:
    return yaml.safe_load((PROCESS / rel).read_text(encoding="utf-8"))


def _text(rel: str) -> str:
    return " ".join((PROCESS / rel).read_text(encoding="utf-8").split())


MATERIALS = {c["id"]: c for c in _load("process/materials.yaml")["components"]}
MW = {c: m["molar_mass"] for c, m in MATERIALS.items()}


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


def _kmol(state: dict) -> dict[str, float]:
    return {c: v / MW[c] for c, v in _kg(state).items()}


def _w(state: dict, c: str) -> float:
    kg = _kg(state)
    return kg.get(c, 0.0) / sum(kg.values())


def _duty(streams, sid: str) -> float:
    return streams[sid]["duty"]["value"]


def _atoms(formula: str) -> Counter:
    out: Counter = Counter()
    for el, n in re.findall(r"([A-Z][a-z]?)(\d*)", formula):
        out[el] += int(n or 1)
    return out


def test_reactions_are_element_balanced():
    for r in _load("process/reactions.yaml")["reactions"]:
        total: Counter = Counter()
        for c, nu in r["stoichiometry"].items():
            for el, n in _atoms(MATERIALS[c]["formula"]).items():
                total[el] += nu * n
        assert all(abs(v) < 1e-9 for v in total.values()), r["id"]


def test_aldol_feed_ratios(streams):
    """D-004: SRC-1's 1.1 : 1.0 : 0.04 at the reactor inlet, with the recycles."""
    n4 = _kmol(streams["S4"])
    assert n4["IBAL"] / n4["HCHO"] == pytest.approx(1.1, rel=1e-3)
    assert n4["TEA"] / n4["HCHO"] == pytest.approx(0.04, rel=1e-3)


def test_rate_purity_and_mass_balance(streams):
    """D-002, D-007: 80 kt/a; 99.76 wt% NPG; the plant closes."""
    assert _kg(streams["S28"])["NPG"] * 8000 / 1000 == pytest.approx(80000, rel=1e-4)
    assert _w(streams["S28"], "NPG") == pytest.approx(0.9976, abs=2e-4)
    ins = sum(streams[s]["flow"]["value"] for s in ("S1", "S2", "S3", "S9", "S18"))
    outs = sum(streams[s]["flow"]["value"] for s in ("S15", "S24", "S25", "S27", "S28", "S29"))
    assert ins == pytest.approx(outs, rel=1e-4)


def test_yields_as_stated(streams):
    """D-008: NPG formed 90.5 % on isobutyraldehyde, 87.6 % on formaldehyde; 88.2 / 85.4 % in the product."""
    ibal = _kmol(streams["S1"])["IBAL"]
    hcho = _kmol(streams["S2"])["HCHO"]
    formed = sum(_kmol(streams[s]).get("NPG", 0.0) for s in ("S24", "S25", "S27", "S28", "S29"))
    product = _kmol(streams["S28"])["NPG"]
    assert formed / ibal == pytest.approx(0.905, abs=5e-4)
    assert formed / hcho == pytest.approx(0.876, abs=5e-4)
    assert product / ibal == pytest.approx(0.882, abs=5e-4)
    assert product / hcho == pytest.approx(0.854, abs=5e-4)
    design = _text("DESIGN.md")
    assert "| NPG formed, on isobutyraldehyde | 90.5 | 90.6 |" in design


def test_caustic_spent_before_the_hot_columns(sheet, streams):
    """D-006 (review): the caustic is spent in R-301 below 393 K; 0.0162 kg NaOH per kg."""
    assert _w(streams["S20"], "NAOH") <= 2e-5
    assert streams["S20"]["temperature"]["value"] < 393.15
    r301 = next(s for s in sheet["steps"] if s["id"] == "R301")
    assert r301["links"][0]["ref"] == "R-301"
    naoh = _kg(streams["S18"])["NAOH"] / streams["S28"]["flow"]["value"]
    assert naoh == pytest.approx(0.0162, abs=1e-4)


def test_design_table_matches_energy_streams(streams):
    """DESIGN.md D-009 lists every duty as in the flowsheet."""
    design = _text("DESIGN.md")
    for sid in ("Q1", "Q2", "Q3", "Q4", "Q5", "Q6", "Q7", "Q8", "Q9", "Q10", "Q11", "Q12", "Q13", "Q14", "Q15", "P1", "P2", "P3"):
        assert f"{_duty(streams, sid):.1f}" in design, sid


def test_specific_consumptions_as_stated(streams):
    """process.yaml and README.md: the per-kg figures follow from the streams."""
    p = streams["S28"]["flow"]["value"]
    assert streams["S1"]["flow"]["value"] / p == pytest.approx(0.783, abs=5e-4)
    assert streams["S2"]["flow"]["value"] / p == pytest.approx(0.674, abs=5e-4)
    assert streams["S18"]["flow"]["value"] / p == pytest.approx(0.032, abs=5e-4)
    mp = sum(_duty(streams, q) for q in ("Q9", "Q12", "Q14")) / p
    assert mp == pytest.approx(0.959, abs=5e-4)
    cooling = sum(_duty(streams, q) for q in ("Q1", "Q2", "Q4", "Q6", "Q7", "Q10", "Q11", "Q13", "Q15")) / p
    assert cooling == pytest.approx(1.32, abs=5e-3)
    for text in (_text("process.yaml"), _text("README.md")):
        assert "0.783 kg" in text and "0.032 kg caustic soda" in text


def test_lci_links_and_catalyst():
    """D-010: the feeds to their Atlas producers; the copper chromite as a bounding consumable."""
    maps = _load("lca/mappings.yaml")["exchanges"]
    assert maps["feed:IBAL"]["dataset"] == {"path": "processes/2-ethylhexanol-1/lca/dataset.yaml", "product": "product:IBAL"}
    assert maps["feed:FORM"]["dataset"]["path"] == "processes/formaldehyde-1/lca/dataset.yaml"
    assert maps["feed:H2F"]["dataset"]["path"] == "processes/hydrogen-1/lca/dataset.yaml"
    assert maps["feed:NAOH"]["dataset"]["path"] == "processes/chlor-alkali-1/lca/dataset.yaml"
    lca = _load("lca/lca.yaml")
    cat = next(c for c in lca["consumables"] if c["id"] == "copper-chromite")
    assert cat["per_year"] == 326 and cat["unit"] == "t"
    assert "bounding" in cat["source"]


def test_registries_coverage_benchmarks_and_consumer():
    chems = {c["slug"] for c in yaml.safe_load((KIT / "chemicals" / "chemicals.yaml").read_text(encoding="utf-8"))["chemicals"]}
    assert "neopentyl-glycol" in chems
    cov = yaml.safe_load((KIT / "coverage.yaml").read_text(encoding="utf-8"))["entries"]
    entry = next(e for e in cov if e["id"] == "neopentyl-glycol")
    assert entry["covered_by"][0]["process"] == "neopentyl-glycol-1"
    bench = (KIT / "benchmarks" / "oxygenates.yaml").read_text(encoding="utf-8")
    assert "process: neopentyl-glycol-1" in bench
    assert "neopentyl-glycol-1" in (KIT / "REFERENCE.md").read_text(encoding="utf-8")
    assert "neopentyl-glycol-1" in (KIT / "processes" / "2-ethylhexanol-1" / "README.md").read_text(encoding="utf-8")


def test_public_and_core_pin():
    proc = _load("process.yaml")
    assert proc["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert re.search(r"requires: cheme-as-code>=1\.14", (PROCESS / "plant.yaml").read_text(encoding="utf-8"))
