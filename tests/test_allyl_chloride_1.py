"""allyl-chloride-1 (#1428): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core and given by
scripts/balance.py) are read as YAML, and the statements the folder makes in README.md,
process.yaml and lca/lca.yaml are checked against them:

- the selectivities follow from US 6 011 186 A, Example 1 (with the ASSUMED split of its
  others) and close the chlorine; the reactions balance their elements;
- the reactor sees the example's propene : chlorine of 4.2 and its chlorine rate; the propylene
  conversion per pass lies in US 6 004 517 A's 20-35 %;
- the acid is 32 wt%, the recycle holds 10 mol% propane, the product's purity is the stated one;
- the specific consumptions and the energy totals per kg are the stated ones;
- A101's water split is the saturation the script computes;
- the allocation shares are the mass shares of the two organic products, the acid at 0;
- propylene and chlorine are linked to their library producers;
- the registry has the slugs process.yaml names; the process is public with CC-BY-4.0.
"""

from __future__ import annotations

import math
import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "allyl-chloride-1"
# US 6 011 186 A, Example 1, mol% of the propene converted; the others (2.73) split ASSUMED
SHELL = {"ALC": 89.37, "CP2": 2.81, "DCP": 1.38, "D13": 1.95 + 1.76, "CP1": 0.79, "D23": 1.94}
CL2_PER = {"ALC": 1, "CP2": 1, "CP1": 1, "DCP": 1, "D13": 2, "D23": 2}
ELEMENTS = {"C3H6": {"C": 3, "H": 6}, "CL2": {"Cl": 2}, "HCL": {"H": 1, "Cl": 1},
            "ALC": {"C": 3, "H": 5, "Cl": 1}, "CP2": {"C": 3, "H": 5, "Cl": 1},
            "CP1": {"C": 3, "H": 5, "Cl": 1}, "DCP": {"C": 3, "H": 6, "Cl": 2},
            "D13": {"C": 3, "H": 4, "Cl": 2}, "D23": {"C": 3, "H": 4, "Cl": 2}}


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


def test_selectivities_follow_from_the_patent_and_close_the_chlorine(sheet):
    r101 = next(s for s in sheet["steps"] if s["id"] == "R101")
    sel = r101["selectivity"]["products"]
    assert sum(SHELL.values()) == pytest.approx(100.0, abs=1e-9)
    cl2 = sum(SHELL[k] * CL2_PER[k] for k in SHELL)
    for k in SHELL:
        assert sel[k] == pytest.approx(SHELL[k] / cl2, rel=1e-4), k
    assert sum(sel[k] * CL2_PER[k] for k in sel) == pytest.approx(1.0, abs=1e-9)
    assert r101["selectivity"]["conversion"] == 1.0


def test_reactions_balance():
    for r in _load("process/reactions.yaml")["reactions"]:
        change: dict[str, float] = {}
        for comp, nu in r["stoichiometry"].items():
            for el, n in ELEMENTS[comp].items():
                change[el] = change.get(el, 0.0) + nu * n
        assert all(abs(v) < 1e-9 for v in change.values()), r["id"]


def test_reactor_feed_ratio_and_conversion(streams, materials):
    assert float(streams["S2"]["flow"]["value"]) == 2536
    c3 = _kmol(streams, materials, "S4")["C3H6"]
    cl2 = _kmol(streams, materials, "S5")["CL2"]
    assert c3 / cl2 == pytest.approx(4.2, rel=1e-5)
    conversion = 1 - _kmol(streams, materials, "S6")["C3H6"] / c3
    assert 0.20 <= conversion <= 0.35
    assert conversion == pytest.approx(0.225, abs=0.001)
    assert _kmol(streams, materials, "S6").get("CL2", 0.0) == pytest.approx(0.0, abs=1e-9)


def test_product_acid_and_recycle(streams, materials):
    product = _kg(streams, materials, "S21")
    assert product["ALC"] / sum(product.values()) == pytest.approx(0.9980, abs=1e-4)
    acid = _kg(streams, materials, "S12")
    assert acid["HCL"] / sum(acid.values()) == pytest.approx(0.32, abs=1e-4)
    dry = _kmol(streams, materials, "S14")
    assert dry["C3H8"] / sum(dry.values()) == pytest.approx(0.10, abs=1e-4)
    alc = _kmol(streams, materials, "S21")["ALC"]
    assert alc / _kmol(streams, materials, "S1")["C3H6"] == pytest.approx(0.849, abs=0.001)
    assert alc / _kmol(streams, materials, "S2")["CL2"] == pytest.approx(0.833, abs=0.001)


def test_specific_numbers_as_stated(streams):
    p = float(streams["S21"]["flow"]["value"])
    per = {sid: float(streams[sid]["flow"]["value"]) / p for sid in ("S1", "S2", "S11", "S12", "S22", "S19", "S16")}
    assert per["S1"] == pytest.approx(0.649, abs=5e-4)
    assert per["S2"] == pytest.approx(1.110, abs=5e-4)
    assert per["S11"] == pytest.approx(1.215, abs=5e-4)
    assert per["S12"] == pytest.approx(1.755, abs=5e-4)
    assert per["S22"] == pytest.approx(0.121, abs=5e-4)
    assert per["S19"] == pytest.approx(0.062, abs=5e-4)
    assert per["S16"] == pytest.approx(0.013, abs=6e-4)
    steam = sum(_duty(streams, q) for q in ("Q2", "Q4", "Q8", "Q10")) / p
    cw = sum(_duty(streams, q) for q in ("Q3", "Q5", "Q6", "Q7", "Q9", "Q11")) / p
    power = sum(_duty(streams, q) for q in ("P1", "P2", "P3", "P4")) / p
    assert steam == pytest.approx(0.506, abs=5e-4)
    assert cw == pytest.approx(1.528, abs=5e-4)
    assert power == pytest.approx(0.206, abs=5e-4)
    readme = _text("README.md")
    for stated in ("0.649 kg propylene", "1.110 kg chlorine", "1.215 kg water", "1.755 kg of 32 wt%",
                   "0.121 kg of crude dichlorides", "0.506 kWh of LP steam", "1.528 kWh to cooling water",
                   "0.206 kWh of electricity"):
        assert stated in readme, stated


def test_absorber_water_split_is_saturation(sheet, streams, materials):
    """Water's vapour pressure at 308.15 K (the Antoine fit of scripts/balance.py)."""
    a, b, c = 16.6352, 4033.12466, -37.59439
    psat = math.exp(a - b / (308.15 + c))
    p = float(streams["S13"]["pressure"]["value"])
    gas = _kmol(streams, materials, "S13")
    dry = sum(v for k, v in gas.items() if k != "H2O")
    assert gas["H2O"] == pytest.approx(dry * psat / (p - psat), rel=0.02)


def test_allocation_shares_are_the_organic_mass_shares(streams):
    shares = _load("lca/lca.yaml")["allocation"]["shares"]
    a = float(streams["S21"]["flow"]["value"])
    b = float(streams["S22"]["flow"]["value"])
    assert shares["ALCP"] == pytest.approx(a / (a + b), abs=1e-4)
    assert shares["HEAVY"] == pytest.approx(b / (a + b), abs=1e-4)
    assert shares["HCLAQ"] == 0.0
    assert sum(shares.values()) == pytest.approx(1.0, abs=1e-9)


def test_feeds_linked_to_library_producers():
    ex = _load("lca/mappings.yaml")["exchanges"]
    assert ex["feed:C3F"]["dataset"] == {"path": "processes/propylene-pdh-1/lca/dataset.yaml", "product": "product:propylene"}
    assert ex["feed:CL2"]["dataset"] == {"path": "processes/chlor-alkali-1/lca/dataset.yaml", "product": "product:CL2"}
    for d in (ex["feed:C3F"]["dataset"], ex["feed:CL2"]["dataset"]):
        assert (KIT / d["path"]).is_file()


def test_registry_and_publication():
    manifest = _load("process.yaml")
    slugs = {c["slug"] for c in yaml.safe_load((KIT / "chemicals/chemicals.yaml").read_text(encoding="utf-8"))["chemicals"]}
    for group in manifest["chemistry"].values():
        for item in group:
            assert item["chemical"].split("/")[0] in slugs, item["chemical"]
    assert manifest["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert re.search(r"cheme-as-code>=1\.14", (PROCESS / "plant.yaml").read_text(encoding="utf-8"))
