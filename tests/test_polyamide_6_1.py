"""polyamide-6-1 (#671): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core, the duties given by core's
conversion step or by scripts/balance.py) are read as YAML, and the statements the folder makes
in DESIGN.md, README.md, process.yaml and lca/ are checked against them:

- the design specifications hold (50 kt/a, 1.2 kg of extraction water per kg of chips);
- the melt leaves at the stated equilibrium (8.2 wt% caprolactam, 1.8 wt% oligomers, 0.15 wt%
  water) with Mn 18 000 g/mol, the degree of polymerisation counting every chain end;
- the chips hold the stated residuals and moisture, the wet chips 12.5 wt% water, the
  concentrate 90 wt% organics;
- the element balance of the plant closes;
- the specific consumptions stated in process.yaml and README.md follow from the streams;
- the LCI links its producers, and the process is public with CC-BY-4.0.
"""

from __future__ import annotations

from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "polyamide-6-1"
POLYMER = ("PA6U", "WEND", "ACEND")
ELEMENTS = {
    "CL": {"C": 6, "H": 11, "N": 1, "O": 1}, "PA6U": {"C": 6, "H": 11, "N": 1, "O": 1},
    "CYD": {"C": 12, "H": 22, "N": 2, "O": 2}, "H2O": {"H": 2, "O": 1}, "WEND": {"H": 2, "O": 1},
    "HAC": {"C": 2, "H": 4, "O": 2}, "ACEND": {"C": 2, "H": 4, "O": 2}, "N2": {"N": 2},
}


def _load(rel: str) -> dict:
    return yaml.safe_load((PROCESS / rel).read_text(encoding="utf-8"))


def _text(rel: str) -> str:
    return " ".join((PROCESS / rel).read_text(encoding="utf-8").split())


@pytest.fixture(scope="module")
def comps() -> dict[str, dict]:
    return {c["id"]: c for c in _load("process/materials.yaml")["components"]}


@pytest.fixture(scope="module")
def streams() -> dict[str, dict]:
    return {s["id"]: s["state"]["design"] for s in _load("process/flowsheet.yaml")["streams"] if "state" in s}


def _kmol(state: dict, comps) -> dict[str, float]:
    comp = state["composition"]
    x = {c: v for c, v in comp["values"].items() if v > 0}
    flow = state["flow"]["value"]
    if comp["basis"] == "mole_fraction":
        mw = sum(x[c] * comps[c]["molar_mass"] for c in x)
        return {c: flow / mw * v for c, v in x.items()}
    return {c: flow * v / comps[c]["molar_mass"] for c, v in x.items()}


def _wt(state: dict, comps) -> dict[str, float]:
    kg = {c: v * comps[c]["molar_mass"] for c, v in _kmol(state, comps).items()}
    total = sum(kg.values())
    return {c: v / total for c, v in kg.items()}


def _per_t(streams, sid: str) -> float:
    return streams[sid]["flow"]["value"] / streams["S16"]["flow"]["value"] * 1000.0


def test_the_design_specifications_hold(streams):
    """D-002, D-006."""
    assert streams["S16"]["flow"]["value"] * 8000 / 1000 == pytest.approx(50_000, rel=1e-4)
    assert streams["S12"]["flow"]["value"] / streams["S9"]["flow"]["value"] == pytest.approx(1.2, rel=1e-4)


def test_melt_at_the_stated_equilibrium_and_molar_mass(streams, comps):
    """D-005: 10 wt% extractables (8.2 caprolactam, 1.8 oligomers), 0.15 wt% water; Mn 18 000
    g/mol and DP 158.7 counting every chain (water-initiated and acid-capped)."""
    w = _wt(streams["S7"], comps)
    assert w["CL"] == pytest.approx(0.082, abs=2e-4)
    assert w["CYD"] == pytest.approx(0.018, abs=2e-4)
    assert w["H2O"] == pytest.approx(0.0015, abs=5e-5)
    n = _kmol(streams["S7"], comps)
    chains = n["WEND"] + n["ACEND"]
    mass = sum(n[c] * comps[c]["molar_mass"] for c in POLYMER)
    assert mass / chains == pytest.approx(18_000, rel=0.01)
    assert n["PA6U"] / chains == pytest.approx(158.7, rel=0.01)
    assert n["ACEND"] / chains == pytest.approx(0.45, abs=0.01)


def test_chips_wet_chips_and_concentrate(streams, comps):
    """D-006, D-007."""
    w16 = _wt(streams["S16"], comps)
    assert w16["CL"] == pytest.approx(0.0020, abs=5e-5)
    assert w16["CYD"] == pytest.approx(0.0025, abs=5e-5)
    assert w16["H2O"] == pytest.approx(0.0006, abs=2e-5)
    assert _wt(streams["S13"], comps)["H2O"] == pytest.approx(0.125, abs=1e-3)
    assert 1 - _wt(streams["S3"], comps)["H2O"] == pytest.approx(0.90, abs=2e-3)
    assert _per_t(streams, "S8") == pytest.approx(0.008, abs=2e-4)  # caprolactam to air, kg/t


def test_element_balance_closes(streams, comps):
    feeds = ("S1", "S2", "S10", "S15")
    outs = ("S16", "S21", "S8", "S18")
    for el in ("C", "H", "N", "O"):
        e_in = sum(ELEMENTS[c].get(el, 0) * v for s in feeds for c, v in _kmol(streams[s], comps).items())
        e_out = sum(ELEMENTS[c].get(el, 0) * v for s in outs for c, v in _kmol(streams[s], comps).items())
        assert e_out == pytest.approx(e_in, rel=1e-4), el


def test_specific_consumptions_as_stated(streams):
    """process.yaml, README.md and DESIGN.md D-008."""
    p = streams["S16"]["flow"]["value"] / 1000.0  # t/h
    assert _per_t(streams, "S1") == pytest.approx(997.4, abs=0.1)
    assert _per_t(streams, "S2") == pytest.approx(1.50, abs=0.01)
    assert _per_t(streams, "S10") == pytest.approx(133.9, abs=0.2)
    assert _per_t(streams, "S21") == pytest.approx(132.8, abs=0.2)
    power = sum(streams[f"P{i}"]["duty"]["value"] for i in range(1, 6))
    assert power / p == pytest.approx(98.0, abs=0.2)
    htm = streams["Q1"]["duty"]["value"] + streams["Q2"]["duty"]["value"]
    assert htm / p == pytest.approx(97.0, abs=0.2)
    steam = sum(streams[q]["duty"]["value"] for q in ("Q5", "Q6", "Q8"))
    assert steam / p == pytest.approx(558.4, abs=0.5)
    cw = sum(streams[q]["duty"]["value"] for q in ("Q3", "Q4", "Q7", "Q9"))
    assert cw / p == pytest.approx(732.3, abs=0.5)
    assert (power + htm + steam) * 3.6 / 1000.0 / p == pytest.approx(2.71, abs=0.01)  # GJ/t


def test_lci_links():
    """D-010: caprolactam from caprolactam-1, acetic acid from acetic-acid-1, nitrogen from asu-1,
    the extraction make-up from demineralised-water-1."""
    mappings = _load("lca/mappings.yaml")["exchanges"]
    assert mappings["feed:CPLF"]["dataset"] == {"path": "processes/caprolactam-1/lca/dataset.yaml", "product": "product:PROD"}
    assert mappings["feed:HACF"]["dataset"] == {"path": "processes/acetic-acid-1/lca/dataset.yaml", "product": "product:HAC"}
    assert mappings["feed:N2F"]["dataset"]["path"] == "processes/asu-1/lca/dataset.yaml"
    assert mappings["feed:DMW"]["dataset"]["path"] == "processes/demineralised-water-1/lca/dataset.yaml"
    for rel in mappings.values():
        if "dataset" in rel:
            assert (KIT / rel["dataset"]["path"]).is_file()


def test_public_and_core_pin():
    manifest = _load("process.yaml")
    assert manifest["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert manifest["maturity"] == "concept"
    assert _load("plant.yaml")["requires"] == "cheme-as-code>=1.13"
    assert "Mn 18 000 g/mol" in _text("README.md")
