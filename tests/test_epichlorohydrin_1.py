"""epichlorohydrin-1 (#1119): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core and given by
scripts/balance.py) are read as YAML, and the statements the folder makes in README.md,
process.yaml and lca/lca.yaml are checked against them:

- the selectivities close the chlorine, the allyl chloride and the dichlorohydrins; the reactions
  balance their elements;
- the chlorine is equimolar to the allyl chloride, the liquor holds 4.0 wt% dichlorohydrin at the
  70:30 isomer split, the milk of lime is 15 wt% and the lime 1.05 equivalents;
- the product's purity, the yield on allyl chloride and the specific consumptions are the stated ones;
- the brine's chlorine closes with the calcium chloride and the unconverted salts;
- the feeds are linked to their library producers; the registry has the slugs process.yaml
  names; the process is public with CC-BY-4.0.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "epichlorohydrin-1"
ELEMENTS = {
    "ALC": {"C": 3, "H": 5, "Cl": 1}, "CL2": {"Cl": 2}, "H2O": {"H": 2, "O": 1}, "HCL": {"H": 1, "Cl": 1},
    "D23": {"C": 3, "H": 6, "Cl": 2, "O": 1}, "D13": {"C": 3, "H": 6, "Cl": 2, "O": 1},
    "TCP": {"C": 3, "H": 5, "Cl": 3}, "BCE": {"C": 6, "H": 10, "Cl": 4, "O": 1},
    "ECH": {"C": 3, "H": 5, "Cl": 1, "O": 1}, "MCH": {"C": 3, "H": 7, "Cl": 1, "O": 2},
    "CAO": {"Ca": 1, "O": 1}, "CAOH2": {"Ca": 1, "O": 2, "H": 2}, "CACL2": {"Ca": 1, "Cl": 2},
}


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


def _flow(streams, sid: str) -> float:
    return float(streams[sid]["flow"]["value"])


def _duty(streams, sid: str) -> float:
    return float(streams[sid]["duty"]["value"])


def test_selectivities_close_the_chlorine_and_the_ring_closures(sheet):
    r101 = next(s for s in sheet["steps"] if s["id"] == "R101")
    sel = r101["selectivity"]["products"]
    # chlorine: one per dichlorohydrin and trichloropropane, two per chloroether
    assert sel["D23"] + sel["D13"] + sel["TCP"] + 2 * sel["BCE"] == pytest.approx(1.0, abs=1e-9)
    assert sel["D23"] / (sel["D23"] + sel["D13"]) == pytest.approx(0.70, abs=1e-9)
    assert sel["D23"] + sel["D13"] == pytest.approx(0.90, abs=1e-9)
    assert r101["selectivity"]["conversion"] == 1.0
    for sid in ("R201", "R202"):
        step = next(s for s in sheet["steps"] if s["id"] == sid)
        assert sum(step["selectivity"]["products"].values()) == pytest.approx(1.0, abs=1e-9)
        assert step["selectivity"]["products"]["ECH"] == pytest.approx(0.970, abs=1e-9)


def test_reactions_balance():
    for r in _load("process/reactions.yaml")["reactions"]:
        change: dict[str, float] = {}
        for comp, nu in r["stoichiometry"].items():
            for el, n in ELEMENTS[comp].items():
                change[el] = change.get(el, 0.0) + nu * n
        assert all(abs(v) < 1e-9 for v in change.values()), r["id"]


def test_feed_ratios_dilution_and_lime(streams, materials):
    assert _kmol(streams, materials, "S1")["ALC"] == pytest.approx(_kmol(streams, materials, "S2")["CL2"], rel=1e-5)
    liquor = _kg(streams, materials, "S5")
    dch = liquor["D23"] + liquor["D13"]
    assert dch / sum(liquor.values()) == pytest.approx(0.040, abs=1e-4)
    assert liquor["D23"] / dch == pytest.approx(0.70, abs=1e-3)
    milk = _kg(streams, materials, "S12")
    assert milk["CAOH2"] / sum(milk.values()) == pytest.approx(0.15, abs=1e-5)
    # equivalents of lime: 0.5 mol Ca(OH)2 per mol of HCl and of dichlorohydrin
    need = 0.5 * (_kmol(streams, materials, "S7")["HCL"] + _kmol(streams, materials, "S7")["D23"]
                  + _kmol(streams, materials, "S7")["D13"])
    assert _kmol(streams, materials, "S12")["CAOH2"] / need == pytest.approx(1.05, abs=3e-3)
    assert _kmol(streams, materials, "S5").get("CL2", 0.0) == pytest.approx(0.0, abs=1e-9)


def test_product_and_yield(streams, materials):
    product = _kg(streams, materials, "S23")
    assert _flow(streams, "S23") == pytest.approx(6250.0, abs=1.0)
    assert product["ECH"] / sum(product.values()) > 0.999
    yield_alc = _kmol(streams, materials, "S23")["ECH"] / _kmol(streams, materials, "S1")["ALC"]
    assert yield_alc == pytest.approx(0.841, abs=0.001)


def test_brine_chlorine_closes(streams, materials):
    brine = _kmol(streams, materials, "S25")
    mass = _kg(streams, materials, "S25")
    assert mass["CACL2"] / sum(mass.values()) == pytest.approx(0.031, abs=0.001)
    # the chlorine of the dichlorohydrin, acid and trichloropropane that left the epoxide is calcium chloride
    assert brine["CACL2"] > 70.0
    assert brine.get("HCL", 0.0) == pytest.approx(0.0, abs=1e-9)


def test_specific_numbers_as_stated(streams):
    p = _flow(streams, "S23")
    per = {sid: _flow(streams, sid) / p for sid in ("S1", "S2", "S3", "S9", "S10", "S6", "S24", "S25")}
    assert per["S1"] == pytest.approx(0.984, abs=5e-4)
    assert per["S2"] == pytest.approx(0.911, abs=5e-4)
    assert per["S3"] == pytest.approx(35.4, abs=0.05)
    assert per["S9"] == pytest.approx(0.693, abs=5e-4)
    assert per["S10"] == pytest.approx(5.41, abs=5e-3)
    assert per["S6"] == pytest.approx(0.182, abs=5e-4)
    assert per["S24"] == pytest.approx(0.0038, abs=5e-5)
    assert per["S25"] == pytest.approx(42.2, abs=0.05)
    steam = sum(_duty(streams, q) for q in ("Q2", "Q4", "Q6")) / p
    cw = sum(_duty(streams, q) for q in ("Q3", "Q5", "Q7", "Q8", "Q9")) / p
    power = _duty(streams, "P1") / p
    assert steam == pytest.approx(1.81, abs=5e-3)
    assert cw == pytest.approx(2.57, abs=5e-3)
    assert power == pytest.approx(0.025, abs=5e-4)
    readme = _text("README.md")
    for stated in ("0.984 kg allyl chloride", "0.911 kg chlorine", "0.693 kg CaO", "35.4 kg process water",
                   "1.81 kWh of LP steam", "2.57 kWh to cooling water", "42.2 kg of brine"):
        assert stated in readme, stated


def test_energy_is_ordered(streams):
    # the stripper dominates the steam; the feed-effluent exchanger recovers more than the reboilers supply
    assert _duty(streams, "Q2") > 0.8 * sum(_duty(streams, q) for q in ("Q2", "Q4", "Q6"))
    assert _duty(streams, "Q1") > _duty(streams, "Q2")
    assert streams["S19"]["temperature"]["value"] > streams["S7"]["temperature"]["value"] + 10.0 - 1e-9


def test_feeds_linked_to_library_producers():
    ex = _load("lca/mappings.yaml")["exchanges"]
    assert ex["feed:ALCF"]["dataset"] == {"path": "processes/allyl-chloride-1/lca/dataset.yaml", "product": "product:ALCP"}
    assert ex["feed:CL2"]["dataset"] == {"path": "processes/chlor-alkali-1/lca/dataset.yaml", "product": "product:CL2"}
    assert ex["feed:CAO"]["dataset"]["path"] == "processes/lime-1/lca/dataset.yaml"
    assert ex["feed:CAO"]["content"] == {"component": "CAO", "fraction": 0.936117}
    for key in ("feed:ALCF", "feed:CL2", "feed:CAO"):
        assert (KIT / ex[key]["dataset"]["path"]).is_file()


def test_registry_and_publication():
    manifest = _load("process.yaml")
    slugs = {c["slug"] for c in yaml.safe_load((KIT / "chemicals/chemicals.yaml").read_text(encoding="utf-8"))["chemicals"]}
    for group in manifest["chemistry"].values():
        for item in group:
            assert item["chemical"].split("/")[0] in slugs, item["chemical"]
    assert manifest["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert re.search(r"cheme-as-code>=1\.17", (PROCESS / "plant.yaml").read_text(encoding="utf-8"))


def test_finishing_column_is_simulated(streams, materials):
    # D-012: C302 (only) is a DWSIM run; its duties and the heavy ends' state are calculated values
    sim = _load("process/simulation.yaml")
    assert sim["simulator"] == "dwsim"
    assert sim["property_package"] == "Peng-Robinson (PR)"
    assert "C302" not in sim["exclude"] and "C301" in sim["exclude"] and "C201" in sim["exclude"]
    assert sim["specs"]["C302"]["stages"] == 24
    for cas_id in ("ECH", "D23", "D13", "BCE"):
        assert materials[cas_id]["simulator_compound"] == "user-defined", cas_id
    assert "simulator_compound" not in materials["MCH"]   # absent from every simulated stream
    for sid, quantity in (("Q6", "duty"), ("Q7", "duty"), ("S24", "temperature"), ("S26", "temperature")):
        assert streams[sid][quantity]["provenance"] == "calculated", (sid, quantity)
    # reboiler, condenser and the script's Underwood cross-check: the column is ~1 MW, not 0.1 MW
    assert 900.0 < _duty(streams, "Q6") < 1100.0
    assert 1000.0 < _duty(streams, "Q7") < 1200.0
    assert 350.0 < streams["S26"]["temperature"]["value"] < 370.0
    # the product is the distillate cooled: same flow and composition as S26
    assert _flow(streams, "S23") == pytest.approx(_flow(streams, "S26"), rel=1e-6)
    for sid in ("S26", "S23"):
        mol = _kmol(streams, materials, sid)
        assert 1e6 * mol["TCP"] / sum(mol.values()) == pytest.approx(3.0, abs=0.005)
    record = json.loads((PROCESS / "process" / "simulation-run.json").read_text(encoding="utf-8"))
    assert record["cases"]["design"]["converged"] is True
    text = _text("DESIGN.md")
    for stated in ("D-012", "Peng-Robinson", "96-24-2", "unqualified"):
        assert stated in text, stated


def test_deployment_route_matches():
    records = _load("../../deployments/epichlorohydrin.yaml")
    plants = {plant["id"]: plant for plant in records["plants"]}
    for site in ("dow-freeport", "shell-norco"):
        assert PROCESS.name in plants[site]["same_route_as"]
    assert "same_route_as" not in plants["vinythai-map-ta-phut"]
    assert "capacity" not in plants["shell-norco"]  # Shell reports the sites together.
