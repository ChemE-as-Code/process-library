"""benzyl-chloride-1 (#590): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core and given by
scripts/balance.py) are read as YAML, and the statements the folder makes in README.md,
process.yaml and lca/lca.yaml are checked against them:

- the selectivities follow from CN 107473931 A's chlorination depth and close the chlorine, the
  reactions balance their elements;
- the degassed crude holds the source's 45 : 4.5 : 0.45, the toluene conversion per pass is
  below 50 %, the yield on toluene above 90 % (the open sources);
- the product meets the at least 99.5 % of the sources, the acid is 32 wt%;
- the specific consumptions and the energy totals per kg are the stated ones;
- V101's toluene split is the saturation at the vent condenser;
- the allocation shares are the mass shares of the two organic products, the acid at 0;
- toluene and chlorine are linked to their library producers;
- the registry has the slugs process.yaml names; the process is public with CC-BY-4.0.
"""

from __future__ import annotations

import math
import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "benzyl-chloride-1"
DEPTH_WT = {"BNCL": 45.0, "BZCL2": 4.5, "BTC": 0.45}
ELEMENTS = {"TOL": {"C": 7, "H": 8}, "CL2": {"Cl": 2}, "HCL": {"H": 1, "Cl": 1},
            "BNCL": {"C": 7, "H": 7, "Cl": 1}, "BZCL2": {"C": 7, "H": 6, "Cl": 2},
            "BTC": {"C": 7, "H": 5, "Cl": 3}}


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


def test_selectivities_follow_from_the_depth_and_close_the_chlorine(sheet, materials):
    r101 = next(s for s in sheet["steps"] if s["id"] == "R101")
    sel = r101["selectivity"]["products"]
    kmol = {k: v / materials[k]["molar_mass"] for k, v in DEPTH_WT.items()}
    cl2 = kmol["BNCL"] + 2 * kmol["BZCL2"] + 3 * kmol["BTC"]
    for k in ("BZCL2", "BTC"):
        assert sel[k] == pytest.approx(kmol[k] / cl2, rel=2e-4)
    assert sel["BNCL"] == pytest.approx(kmol["BNCL"] / cl2, rel=1e-5)
    assert sel["BNCL"] + 2 * sel["BZCL2"] + 3 * sel["BTC"] == pytest.approx(1.0, abs=1e-9)
    assert r101["selectivity"]["conversion"] == 1.0


def test_reactions_balance():
    for r in _load("process/reactions.yaml")["reactions"]:
        change: dict[str, float] = {}
        for comp, nu in r["stoichiometry"].items():
            for el, n in ELEMENTS[comp].items():
                change[el] = change.get(el, 0.0) + nu * n
        assert all(abs(v) < 1e-9 for v in change.values()), r["id"]


def test_crude_depth_conversion_and_yield(streams, materials):
    crude = _kg(streams, materials, "S6")
    total = sum(crude.values())
    for k, wt in DEPTH_WT.items():
        assert 100 * crude[k] / total == pytest.approx(wt, abs=0.01)
    tol_in = _kmol(streams, materials, "S3")["TOL"]
    tol_out = _kmol(streams, materials, "S6")["TOL"] + _kmol(streams, materials, "S5")["TOL"]
    conversion = 1 - tol_out / tol_in
    assert conversion == pytest.approx(0.415, abs=0.001)
    assert conversion < 0.5
    bncl = _kmol(streams, materials, "S12")["BNCL"]
    yield_tol = bncl / _kmol(streams, materials, "S1")["TOL"]
    assert yield_tol == pytest.approx(0.908, abs=0.001)
    assert yield_tol > 0.90
    assert bncl / _kmol(streams, materials, "S2")["CL2"] == pytest.approx(0.841, abs=0.001)


def test_product_and_acid(streams, materials):
    product = _kg(streams, materials, "S12")
    purity = product["BNCL"] / sum(product.values())
    assert purity == pytest.approx(0.9986, abs=0.0001)
    assert purity >= 0.995
    assert product["BNCL"] * 8000 / 1000 == pytest.approx(30000, rel=1e-4)
    acid = _kg(streams, materials, "S8")
    assert acid["HCL"] / sum(acid.values()) == pytest.approx(0.32, abs=1e-4)


def test_specific_numbers_as_stated(streams, materials):
    p = float(streams["S12"]["flow"]["value"])
    per = {sid: float(streams[sid]["flow"]["value"]) / p for sid in ("S1", "S2", "S7", "S8", "S13", "S9")}
    assert per["S1"] == pytest.approx(0.800, abs=5e-4)
    assert per["S2"] == pytest.approx(0.670, abs=5e-4)
    assert per["S7"] == pytest.approx(0.726, abs=5e-4)
    assert per["S8"] == pytest.approx(1.068, abs=5e-4)
    assert per["S13"] == pytest.approx(0.121, abs=5e-4)
    assert 1000 * per["S9"] == pytest.approx(8.3, abs=0.05)
    steam = (_duty(streams, "Q4") + _duty(streams, "Q6")) / p
    cw = sum(_duty(streams, q) for q in ("Q1", "Q3", "Q5", "Q7")) / p
    power = (_duty(streams, "P1") + _duty(streams, "P2")) / p
    assert steam == pytest.approx(0.335, abs=5e-4)
    assert cw == pytest.approx(0.839, abs=5e-4)
    assert power == pytest.approx(0.025, abs=5e-4)
    assert _duty(streams, "Q2") / p == pytest.approx(0.011, abs=5e-4)
    readme = _text("README.md")
    for stated in ("0.800 kg toluene", "0.670 kg chlorine", "0.726 kg water", "1.068 kg of 32 wt%",
                   "0.121 kg of crude benzal chloride", "0.335 kWh of LP steam", "0.839 kWh to cooling water"):
        assert stated in readme, stated


def test_vent_condenser_split_is_saturation(sheet, streams, materials):
    """Toluene's vapour pressure at 258.15 K (DIPPR 101 of scripts/balance.py)."""
    c1, c2, c3, c4, c5 = 76.945, -6729.8, -8.179, 5.3017e-06, 2.0
    t, p = 258.15, float(streams["S5"]["pressure"]["value"])
    psat = math.exp(c1 + c2 / t + c3 * math.log(t) + c4 * t**c5) / 1000.0
    gas = _kmol(streams, materials, "S5")
    inert = sum(v for k, v in gas.items() if k != "TOL")
    assert gas["TOL"] == pytest.approx(inert * psat / (p - psat), rel=0.01)
    v101 = next(s for s in sheet["steps"] if s["id"] == "V101")
    share = v101["recovery"]["outlets"]["gas"]["TOL"]
    assert share == pytest.approx(gas["TOL"] / _kmol(streams, materials, "S4")["TOL"], rel=1e-3)


def test_allocation_shares_are_the_organic_mass_shares(streams):
    lca = _load("lca/lca.yaml")
    shares = lca["allocation"]["shares"]
    a = float(streams["S12"]["flow"]["value"])
    b = float(streams["S13"]["flow"]["value"])
    assert shares["BNCLP"] == pytest.approx(a / (a + b), abs=1e-4)
    assert shares["HEAVY"] == pytest.approx(b / (a + b), abs=1e-4)
    assert shares["HCLAQ"] == 0.0
    assert sum(shares.values()) == pytest.approx(1.0, abs=1e-9)


def test_feeds_linked_to_library_producers():
    ex = _load("lca/mappings.yaml")["exchanges"]
    assert ex["feed:TOL"]["dataset"]["path"] == "processes/btx-1/lca/datasets/btx-reformate-extraction.yaml"
    assert ex["feed:CL2"]["dataset"] == {"path": "processes/chlor-alkali-1/lca/dataset.yaml", "product": "product:CL2"}
    for d in (ex["feed:TOL"]["dataset"], ex["feed:CL2"]["dataset"]):
        assert (KIT / d["path"]).is_file()


def test_registry_and_publication():
    manifest = _load("process.yaml")
    slugs = {c["slug"] for c in yaml.safe_load((KIT / "chemicals/chemicals.yaml").read_text(encoding="utf-8"))["chemicals"]}
    for group in manifest["chemistry"].values():
        for item in group:
            assert item["chemical"].split("/")[0] in slugs, item["chemical"]
    assert manifest["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert re.search(r"cheme-as-code>=1\.13", (PROCESS / "plant.yaml").read_text(encoding="utf-8"))
