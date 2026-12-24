"""morpholine-1 (#1437): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core, the duties given by
scripts/balance.py) are read as YAML, and the statements the folder makes are checked:

- the reactor feed holds the ASSUMED gas ratio and says so (US 4,739,051 A, Example 1, gives no time
  unit for its gas), and the conversions give that example's product split; the main reaction uses no hydrogen;
- the plant closes its mass and element balances; the feeds are not below stoichiometry and the
  excess is what the named losses take;
- the hydrogen make-up equals the purge and the side reaction to 2-methoxyethanol;
- the product meets the stated grade and the specific values of process.yaml follow from the streams;
- the LCI has one product, no allocation, and links glycol, ammonia and hydrogen to their producers;
- the recorded DWSIM run agrees with the duties of scripts/balance.py;
- the process is public with CC-BY-4.0, concept, unreviewed.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "morpholine-1"
MW = {"DEG": 106.121, "NH3": 17.031, "H2": 2.016, "CH4": 16.043, "MOR": 87.122, "MOE": 76.095,
      "ADG": 105.137, "MDEG": 175.228, "H2O": 18.015}
ATOMS = {"DEG": {"C": 4, "H": 10, "O": 3}, "NH3": {"N": 1, "H": 3}, "H2": {"H": 2},
         "CH4": {"C": 1, "H": 4}, "MOR": {"C": 4, "H": 9, "N": 1, "O": 1},
         "MOE": {"C": 3, "H": 8, "O": 2}, "ADG": {"C": 4, "H": 11, "N": 1, "O": 2},
         "MDEG": {"C": 8, "H": 17, "N": 1, "O": 3}, "H2O": {"H": 2, "O": 1}}
FEEDS = ("S1", "S4", "S5", "S20")
OUTS = ("S21", "S24", "S26", "S28")


def _load(rel: str) -> dict:
    return yaml.safe_load((PROCESS / rel).read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def streams() -> dict:
    return {s["id"]: s["state"]["design"] for s in _load("process/flowsheet.yaml")["streams"]}


def _kmol(st: dict) -> dict[str, float]:
    x, flow = st["composition"]["values"], st["flow"]["value"]
    if st["composition"]["basis"] == "mole_fraction":
        total = flow / sum(x[c] * MW[c] for c in x)
        return {c: total * x.get(c, 0.0) for c in MW}
    return {c: flow * x.get(c, 0.0) / MW[c] for c in MW}


def _kg(st: dict) -> float:
    return st["flow"]["value"]


def test_reactor_feed_ratio_is_assumed(streams: dict) -> None:
    specs = _load("process/flowsheet.yaml")["specs"]
    assert {s["id"]: s["provenance"] for s in specs} == {"ammonia": "assumed", "hydrogen": "assumed"}
    assert all("ASSUMED" in s["source"] for s in specs)
    feed = _kmol(streams["S10"])
    ratio = (4.0 / 2 / 22.414) / (0.2 * 1.118 / 106.121)  # 4 m3 of 50/50 gas ASSUMED per hour, 0.2 l/h of glycol
    assert feed["NH3"] / feed["DEG"] == pytest.approx(ratio, rel=1e-3)
    assert feed["H2"] / feed["DEG"] == pytest.approx(ratio, rel=1e-3)
    assert streams["S11"]["temperature"]["value"] == pytest.approx(483.15)
    assert streams["S11"]["pressure"]["value"] == 800


def test_conversions_give_the_patent_product_split() -> None:
    make = dict.fromkeys(("MOR", "MOE", "ADG", "MDEG"), 0.0)
    converted = 0.0
    for r in _load("process/reactions.yaml")["reactions"]:
        nu = r["stoichiometry"]
        for element in ("C", "H", "N", "O"):
            assert sum(v * ATOMS[c].get(element, 0) for c, v in nu.items()) == 0, (r["id"], element)
        if r["conversion"]["key"] == "DEG":
            converted += r["conversion"]["value"]
            for c in make:
                make[c] += r["conversion"]["value"] * nu.get(c, 0) / -nu["DEG"] * MW[c]
        if r["id"] == "R1":
            assert "H2" not in nu
    assert converted == pytest.approx(0.98, abs=1e-5)
    total = sum(make.values())
    assert [100 * make["MOR"] / total, 100 * make["MOE"] / total,
            100 * (make["ADG"] + make["MDEG"]) / total] == pytest.approx([93, 3, 4], abs=0.01)


def test_plant_mass_and_element_balance(streams: dict) -> None:
    assert sum(_kg(streams[s]) for s in FEEDS) == pytest.approx(sum(_kg(streams[s]) for s in OUTS), rel=1e-4)
    for element in ("C", "H", "N", "O"):
        flows = [sum(v * ATOMS[c].get(element, 0) for s in side for c, v in _kmol(streams[s]).items())
                 for side in (FEEDS, OUTS)]
        assert flows[0] == pytest.approx(flows[1], rel=1e-4), element


def test_feeds_and_named_losses(streams: dict) -> None:
    n = {s: _kmol(streams[s]) for s in FEEDS + OUTS}
    morpholine = n["S26"]["MOR"] * MW["MOR"]
    assert _kg(streams["S1"]) / morpholine > 1.218
    assert _kg(streams["S4"]) / morpholine > 0.1954
    residue = n["S28"]
    lost = (n["S24"]["MOE"] + n["S26"]["MOE"] + residue["DEG"] + residue["ADG"] + 2 * residue["MDEG"]
            + residue["MOR"] + n["S24"]["MOR"] + n["S26"]["DEG"] + n["S26"]["ADG"])
    assert n["S26"]["MOR"] + lost == pytest.approx(n["S1"]["DEG"], rel=1e-4)
    # reaction water: 0.414 kg per kg from the ring closure, the rest from the by-products
    water = (n["S24"]["H2O"] + n["S21"]["H2O"] - n["S20"]["H2O"]) * MW["H2O"] / morpholine
    assert 0.4136 < water < 0.43


def test_hydrogen_make_up_is_purge_and_side_reaction(streams: dict) -> None:
    fed, purge, crude = (_kmol(streams[s]) for s in ("S5", "S21", "S24"))
    methoxyethanol = crude["MOE"] + _kmol(streams["S26"])["MOE"]
    assert purge["CH4"] == pytest.approx(methoxyethanol, rel=1e-3)
    # the methane stated in process.yaml is not the mass of the whole purge
    product = _kg(streams["S26"])
    assert 1000 * purge["CH4"] * MW["CH4"] / product == pytest.approx(6.6, abs=0.05)
    assert 1000 * _kg(streams["S21"]) / product == pytest.approx(12.4, abs=0.05)
    note = next(o["note"] for o in _load("process.yaml")["chemistry"]["outputs"] if o["chemical"] == "methane")
    assert note.startswith("6.6 g of methane per kg") and "12.4 g per kg in all" in note
    assert fed["H2"] == pytest.approx(purge["H2"] + 2 * methoxyethanol, rel=1e-3)


def test_product_grade_and_stated_values(streams: dict) -> None:
    n, product = _kmol(streams["S26"]), _kg(streams["S26"])
    share = {c: 100 * v * MW[c] / product for c, v in n.items()}
    assert share["MOR"] == pytest.approx(99.61, abs=0.02) and share["MOR"] >= 99.5
    assert share["MOE"] < 0.5 and share["H2O"] <= 0.05
    per = {s: _kg(streams[s]) / product for s in FEEDS + OUTS}
    assert per["S1"] == pytest.approx(1.268, abs=0.001)
    assert per["S4"] == pytest.approx(0.196, abs=0.001)
    assert per["S5"] == pytest.approx(0.0068, abs=0.0001)
    kwh = {q: st["duty"]["value"] / product for q, st in streams.items() if "duty" in st}
    assert kwh["Q1"] == pytest.approx(0.49, abs=0.006)
    assert kwh["Q3"] + kwh["Q7"] == pytest.approx(0.49, abs=0.006)
    assert kwh["Q5"] == pytest.approx(1.63, abs=0.006)
    assert sum(kwh[q] for q in ("Q2", "Q4", "Q6", "Q8", "Q10")) == pytest.approx(3.04, abs=0.006)
    assert sum(kwh[p] for p in ("P1", "P2", "P3")) == pytest.approx(0.26, abs=0.003)


def test_dwsim_run_agrees_with_the_balance_script(streams: dict) -> None:
    cases = json.loads((PROCESS / "process/simulation-run.json").read_text(encoding="utf-8"))["cases"]
    run = cases[0] if isinstance(cases, list) else cases["design"]
    assert run["converged"] is True
    units = {u["id"]: u for u in run["units"]}
    for step, stream in (("K101", "P2"), ("E102C", "Q9"), ("E101", "Q1")):
        assert units[step]["results"]["duty_kW"] == pytest.approx(streams[stream]["duty"]["value"], rel=0.02)
    for step in ("R101", "C101", "C102", "C103"):  # not claimed as simulated (DESIGN.md D-012)
        assert units[step]["status"] == "excluded"


def test_lci_links_and_no_allocation() -> None:
    lca = _load("lca/lca.yaml")
    assert "allocation" not in lca
    links = _load("lca/mappings.yaml")["exchanges"]
    assert links["feed:DEGF"]["dataset"] == {"path": "processes/ethylene-glycol-1/lca/dataset.yaml",
                                             "product": "product:DEG"}
    assert links["feed:NH3F"]["dataset"]["path"] == "processes/ammonia-1/lca/dataset.yaml"
    assert links["feed:H2F"]["dataset"]["path"] == "processes/hydrogen-1/lca/dataset.yaml"


def test_claims_and_publication() -> None:
    manifest = _load("process.yaml")
    assert manifest["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert manifest["maturity"] == "concept"
    assert manifest["validation"]["status"] == "unreviewed"
