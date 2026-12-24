"""polyvinyl-alcohol-1 (coverage rank 218): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams are read as YAML, and what DESIGN.md, process.yaml,
the README and lca/ state is checked against them: capacity and degree of hydrolysis, conversion,
mass and C/H/O closure, specific flows and utilities, no polymer in a recycle, the methyl acetate as
a declared co-product, the LCI links, and the entries at the library's root.
"""

from __future__ import annotations

import csv
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "polyvinyl-alcohol-1"
FEEDS = ("S01", "S13", "S15", "S40", "S42")
OUTLETS = ("S10", "S24", "S26", "S34", "S38")
MW = {"VAM": 86.090, "MEOH": 32.042, "PVAC": 86.090, "PVOH": 44.053, "MEOAC": 74.079, "NAOME": 54.024,
      "NAOAC": 82.034, "HOAC": 60.052, "ACH": 44.053, "H2O": 18.015}
ATOMS = {"VAM": (4, 6, 2, 0), "MEOH": (1, 4, 1, 0), "PVAC": (4, 6, 2, 0), "PVOH": (2, 4, 1, 0), "MEOAC": (3, 6, 2, 0),
         "NAOME": (1, 3, 1, 1), "NAOAC": (2, 3, 2, 1), "HOAC": (2, 4, 2, 0), "ACH": (2, 4, 1, 0), "H2O": (0, 2, 1, 0)}


def _load(rel: str) -> dict:
    return yaml.safe_load((PROCESS / rel).read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def sheet() -> dict:
    return _load("process/flowsheet.yaml")


@pytest.fixture(scope="module")
def kg(sheet) -> dict[str, dict[str, float]]:
    """Component mass flows per stream, kg/h."""
    out = {}
    for s in sheet["streams"]:
        if s.get("kind") == "energy":
            continue
        state = s["state"]["design"]
        assert state["composition"]["basis"] == "mass_fraction"
        out[s["id"]] = {c: state["flow"]["value"] * v for c, v in state["composition"]["values"].items()}
    return out


@pytest.fixture(scope="module")
def duty(sheet) -> dict[str, float]:
    return {s["id"]: s["state"]["design"]["duty"]["value"] for s in sheet["streams"] if s.get("kind") == "energy"}


def _hydrolysis(stream: dict[str, float]) -> float:
    oh, ac = stream["PVOH"] / MW["PVOH"], stream["PVAC"] / MW["PVAC"]
    return oh / (oh + ac)


def test_capacity_and_degree_of_hydrolysis(kg):
    """D-002, D-003: 50 kt/a in 8000 h, 98.5 mol% in the product, the basis and the reaction alike."""
    assert sum(kg["S24"].values()) * 8 == pytest.approx(50000, rel=1e-4)
    assert _hydrolysis(kg["S24"]) == pytest.approx(0.985, abs=1e-4)
    assert _load("process/design-basis.yaml")["capacity"]["degree_of_hydrolysis"]["value"] == 98.5
    meth = next(r for r in _load("process/reactions.yaml")["reactions"] if r["id"] == "METH")
    assert meth["conversion"]["value"] == 0.985


def test_polymerisation(kg):
    """D-004: 35 parts of methanol per 100 of vinyl acetate, 50 % conversion."""
    assert kg["S03"]["MEOH"] / kg["S03"]["VAM"] == pytest.approx(0.35, rel=1e-4)
    assert 1 - kg["S05"]["VAM"] / kg["S03"]["VAM"] == pytest.approx(0.5, abs=1e-4)
    assert kg["S05"]["PVAC"] == pytest.approx(kg["S03"]["VAM"] - kg["S05"]["VAM"], rel=1e-4)


def test_stripping_vapour_as_stated(kg):
    """D-005: the C-101 check rests on the vapour S06 itself, not on the larger overhead S08."""
    s06, s08 = (sum(m / MW[c] for c, m in kg[s].items()) for s in ("S06", "S08"))
    assert s06 == pytest.approx(383, abs=0.5)
    assert s08 > 1.03 * s06
    design = (PROCESS / "DESIGN.md").read_text(encoding="utf-8")
    assert "S06 at 383 kmol/h" in design
    assert "1.045 times the least" in design
    assert "1.045 times the least" in _load("process.yaml")["validation"]["notes"]


def test_plant_mass_and_elements_close(kg):
    total = [sum(sum(kg[s].values()) for s in side) for side in (FEEDS, OUTLETS)]
    assert total[0] == pytest.approx(total[1], rel=1e-5)
    for e, name in enumerate(("C", "H", "O", "Na")):
        side = [sum(m / MW[c] * ATOMS[c][e] for s in ids for c, m in kg[s].items()) for ids in (FEEDS, OUTLETS)]
        assert side[0] == pytest.approx(side[1], rel=1e-3), name


def test_polymer_leaves_only_as_product(kg):
    for s in ("S02", "S07", "S10", "S17", "S19", "S25", "S26", "S34", "S38"):
        assert kg[s]["PVAC"] == kg[s]["PVOH"] == 0.0, s


@pytest.mark.parametrize("sid,per_kg", [("S01", 1.900), ("S42", 0.678), ("S13", 0.0593), ("S15", 0.0198), ("S40", 0.327),
                                        ("S34", 1.697), ("S10", 0.0097), ("S26", 0.00193), ("S38", 0.2746)])
def test_specific_flows_as_stated(kg, sid, per_kg):
    assert sum(kg[sid].values()) / sum(kg["S24"].values()) == pytest.approx(per_kg, rel=3e-3)


def test_monomer_against_the_stoichiometry(kg):
    """D-003: below the 1.954 kg/kg of full hydrolysis, by the acetate left and the volatiles."""
    need = (kg["S24"]["PVOH"] / MW["PVOH"] + kg["S24"]["PVAC"] / MW["PVAC"]) * MW["VAM"]
    assert need < kg["S01"]["VAM"] < 1.01 * need
    assert kg["S01"]["VAM"] / 6250 < MW["VAM"] / MW["PVOH"]


def test_utilities_as_stated(duty):
    steam = sum(duty[q] for q in ("Q3", "Q6", "Q9", "Q11", "Q13")) / 6250
    cooling = sum(duty[q] for q in ("Q1", "Q2", "Q4", "Q5", "Q7", "Q8", "Q10", "Q12", "Q14")) / 6250
    power = sum(duty[q] for q in ("P1", "P2", "P3", "P4", "P5")) / 6250
    assert steam == pytest.approx(3.246, abs=2e-3)
    assert cooling == pytest.approx(3.797, abs=2e-3)
    assert power == pytest.approx(0.192, abs=1e-4)


def test_lci_co_product_and_links():
    lca = _load("lca/lca.yaml")
    assert lca["boundary"] == "cradle-to-gate"
    assert lca["functional_unit"]["product"] == "PVOHP"
    assert lca["allocation"]["method"] == "mass"
    assert lca["allocation"]["coproducts"] == ["PVOHP", "MEACP"]
    assert "price" in lca["allocation"]["deviation"]
    maps = _load("lca/mappings.yaml")["exchanges"]
    for key, producer in {"feed:VAMF": "vinyl-acetate-1", "feed:MEOHF": "methanol-1", "feed:CATF": "sodium-methoxide-1",
                          "feed:HOACF": "acetic-acid-1", "feed:WMU": "demineralised-water-1"}.items():
        assert maps[key]["dataset"]["path"] == f"processes/{producer}/lca/dataset.yaml"
    with (PROCESS / "lca" / "inventory.csv").open(encoding="utf-8", newline="") as f:
        assert "product:MEACP" in f.read()
    assert "PVOHP 37.1%" in (PROCESS / "lca" / "results.md").read_text(encoding="utf-8")


def test_library_entries():
    cov = yaml.safe_load((KIT / "coverage.yaml").read_text(encoding="utf-8"))["entries"]
    entry = next(e for e in cov if e["id"] == "polyvinyl-alcohol")
    assert entry["covered_by"][0]["process"] == "polyvinyl-alcohol-1"
    market = yaml.safe_load((KIT / "markets" / "polyvinyl-alcohol.yaml").read_text(encoding="utf-8"))["markets"][0]
    assert [s["process"] for s in market["suppliers"]] == ["polyvinyl-alcohol-1"]
    assert "process: polyvinyl-alcohol-1" in (KIT / "benchmarks" / "polymers.yaml").read_text(encoding="utf-8")
    assert "[`polyvinyl-alcohol-1`](processes/polyvinyl-alcohol-1/)" in (KIT / "REFERENCE.md").read_text(encoding="utf-8")


def test_public_and_honest():
    proc = _load("process.yaml")
    assert proc["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert (proc["maturity"], proc["validation"]["status"]) == ("concept", "unreviewed")
