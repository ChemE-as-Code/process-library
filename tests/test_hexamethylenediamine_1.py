"""hexamethylenediamine-1 (#577): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core and given by
scripts/balance.py) are read as YAML, and the statements the folder makes in DESIGN.md,
README.md and process.yaml are checked against them:

- the reactions balance their elements, and the selectivities use up the adiponitrile;
- the reactor's HMDA yield is US 3 821 305 A Example 1's 99.2 %, and 98.4 % of the adiponitrile
  ends as product;
- the caustic and the water follow the adiponitrile at Example 1's ratios;
- the hydrogen circulation and the recycle gas's hydrogen content are the specifications';
- the product holds 99.985 wt% HMDA and 100 ppm DCH;
- the specific consumptions and the energy totals per kg are the stated ones;
- polyamide-66-1 links its diamine to this entry's product.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "hexamethylenediamine-1"
ATOMS = {"C": 12.011, "H": 1.008, "N": 14.007, "O": 15.999, "Na": 22.990}


def _load(rel: str, root: Path = PROCESS) -> dict:
    return yaml.safe_load((root / rel).read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def sheet() -> dict:
    return _load("process/flowsheet.yaml")


@pytest.fixture(scope="module")
def streams(sheet) -> dict[str, dict]:
    return {s["id"]: s["state"]["design"] for s in sheet["streams"] if "state" in s}


@pytest.fixture(scope="module")
def materials() -> dict[str, dict]:
    return {c["id"]: c for c in _load("process/materials.yaml")["components"]}


def _kg(streams: dict, materials: dict, sid: str) -> dict[str, float]:
    state = streams[sid]
    flow = float(state["flow"]["value"])
    comp = state["composition"]
    x = {k: float(v) for k, v in comp["values"].items()}
    if comp["basis"] == "mole_fraction":
        mass = {k: v * materials[k]["molar_mass"] for k, v in x.items()}
        total = sum(mass.values())
        x = {k: v / total for k, v in mass.items()}
    return {k: flow * v for k, v in x.items()}


def _kmol(streams, materials, sid) -> dict[str, float]:
    return {k: v / materials[k]["molar_mass"] for k, v in _kg(streams, materials, sid).items()}


def _duty(streams, sid: str) -> float:
    return float(streams[sid]["duty"]["value"])


def _atoms(formula: str) -> dict[str, int]:
    out: dict[str, int] = {}
    for el, n in re.findall(r"([A-Z][a-z]?)(\d*)", formula):
        out[el] = out.get(el, 0) + (int(n) if n else 1)
    return out


def test_reactions_balance_their_elements(materials):
    for r in _load("process/reactions.yaml")["reactions"]:
        total: dict[str, float] = {}
        for comp, nu in r["stoichiometry"].items():
            for el, n in _atoms(materials[comp]["formula"]).items():
                total[el] = total.get(el, 0.0) + nu * n
        assert all(abs(v) < 1e-9 for v in total.values()), r["id"]


def test_molar_masses_follow_the_formulas(materials):
    for c in materials.values():
        mw = sum(ATOMS[el] * n for el, n in _atoms(c["formula"]).items())
        assert c["molar_mass"] == pytest.approx(mw, abs=0.01), c["id"]


def test_selectivities_use_up_the_adiponitrile(sheet):
    r101 = next(s for s in sheet["steps"] if s["id"] == "R101")
    sel = r101["selectivity"]["products"]
    adn_per_product = {"HMDA": 1, "DCH": 1, "HMI": 1, "ACN": 1, "BHMT": 2}
    assert sum(adn_per_product[p] * v for p, v in sel.items()) == pytest.approx(1.0, abs=1e-12)
    assert sel["HMDA"] == 0.992


def test_yields(streams, materials):
    adn = _kmol(streams, materials, "S1")["ADN"]
    formed = _kmol(streams, materials, "S6")["HMDA"]
    product = _kmol(streams, materials, "S22")["HMDA"]
    assert formed / adn == pytest.approx(0.992, rel=1e-4)
    assert product / adn == pytest.approx(0.984, abs=0.0005)


def test_caustic_and_water_follow_example_1(streams, materials):
    adn = _kg(streams, materials, "S1")["ADN"]
    naoh = _kg(streams, materials, "S3")["NAOH"]
    water = _kg(streams, materials, "S3")["H2O"] + _kg(streams, materials, "S4")["H2O"]
    assert naoh / adn * 1000 == pytest.approx(0.44, abs=0.005)   # kg per t of adiponitrile
    assert water / adn * 1000 == pytest.approx(44.6, abs=0.1)


def test_hydrogen_specifications(streams, materials):
    h2_in = _kmol(streams, materials, "S5")["H2"]
    adn = _kmol(streams, materials, "S1")["ADN"]
    assert h2_in / adn == pytest.approx(6.0, rel=1e-3)
    rec = _kmol(streams, materials, "S10")
    assert rec["H2"] / sum(rec.values()) == pytest.approx(0.95, abs=1e-4)


def test_product_purity(streams, materials):
    kg = _kg(streams, materials, "S22")
    total = sum(kg.values())
    assert kg["HMDA"] / total == pytest.approx(0.99985, abs=2e-5)
    assert kg["DCH"] / total * 1e6 == pytest.approx(100, abs=2)


def test_specific_numbers_per_kg(streams, materials):
    product = float(streams["S22"]["flow"]["value"])
    assert float(streams["S1"]["flow"]["value"]) / product == pytest.approx(0.946, abs=0.0005)
    assert float(streams["S2"]["flow"]["value"]) / product == pytest.approx(0.0727, abs=0.00005)
    steam = sum(_duty(streams, q) for q in ("Q2", "Q4", "Q6"))
    cw = sum(_duty(streams, q) for q in ("Q1", "Q3", "Q5", "Q7", "Q8"))
    power = _duty(streams, "P1") + _duty(streams, "P2")
    assert steam / product == pytest.approx(0.754, abs=0.005)
    assert cw / product == pytest.approx(1.386, abs=0.005)
    assert power / product == pytest.approx(0.012, abs=0.0005)
    assert _duty(streams, "Q1") == pytest.approx(7736, abs=1)


def test_ammonia_is_handled_not_fed(streams, materials):
    formed = _kmol(streams, materials, "S6").get("NH3", 0.0) - _kmol(streams, materials, "S5").get("NH3", 0.0)
    out = _kmol(streams, materials, "S13")["NH3"] + _kmol(streams, materials, "S24")["NH3"]
    assert formed == pytest.approx(out, rel=1e-3)
    assert _kg(streams, materials, "S13")["NH3"] == pytest.approx(4.3, abs=0.05)


def test_polyamide_66_links_its_diamine_here():
    mappings = _load("lca/mappings.yaml", KIT / "processes" / "polyamide-66-1")["exchanges"]
    link = mappings["feed:HMDAF"]["dataset"]
    assert link == {"path": "processes/hexamethylenediamine-1/lca/dataset.yaml", "product": "product:HMDAP"}


def test_public_and_core_version():
    manifest = _load("process.yaml")
    assert manifest["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert _load("plant.yaml")["requires"] == "cheme-as-code>=1.13"
