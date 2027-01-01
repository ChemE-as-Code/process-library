"""isopropanol-1 (#1129, #1223): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core, the duties given by core's
conversion step or by scripts/balance.py) are read as YAML, and the statements the folder makes
in DESIGN.md, README.md, process.yaml and lca/ are checked against them:

- the C3 cut is booked in three parts (92 mol% propylene), the train converts 97.2 % of the
  propylene and 99.4 % of that to isopropanol;
- the design specifications hold (100 kt/a, 10 kg of water per kg of cut); the product is
  99.96 wt% isopropanol;
- the specific consumptions stated in process.yaml and README.md follow from the streams;
  DESIGN.md's duty table matches every energy stream;
- the entrainer loop has a purge and the make-up replaces its cyclohexane (#1901, D-012);
- the LCI subdivides the cut and links the converted propylene to propylene-pdh-1;
- D-014's plant evidence agrees with deployments/isopropanol.yaml (#1129);
- the process is public with CC-BY-4.0 and requires cheme-as-code 1.17.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "isopropanol-1"


def _load(rel: str) -> dict:
    return yaml.safe_load((PROCESS / rel).read_text(encoding="utf-8"))


def _text(rel: str) -> str:
    return " ".join((PROCESS / rel).read_text(encoding="utf-8").split())


@pytest.fixture(scope="module")
def sheet() -> dict:
    return _load("process/flowsheet.yaml")


@pytest.fixture(scope="module")
def comps() -> dict[str, dict]:
    return {c["id"]: c for c in _load("process/materials.yaml")["components"]}


@pytest.fixture(scope="module")
def streams(sheet) -> dict[str, dict]:
    return {s["id"]: s["state"]["design"] for s in sheet["streams"] if "state" in s}


def _kg(state: dict, comps) -> dict[str, float]:
    comp = state["composition"]
    x = {c: v for c, v in comp["values"].items() if v > 0}
    flow = state["flow"]["value"]
    if comp["basis"] == "mole_fraction":
        total = sum(x[c] * comps[c]["molar_mass"] for c in x)
        return {c: flow * v * comps[c]["molar_mass"] / total for c, v in x.items()}
    return {c: flow * v for c, v in x.items()}


def _w(state: dict, comps, c: str) -> float:
    kg = _kg(state, comps)
    return kg.get(c, 0.0) / sum(kg.values())


def _duty(streams, sid: str) -> float:
    return streams[sid]["duty"]["value"]


def test_the_c3_cut_is_the_patents_in_three_parts(streams, comps):
    """D-003: 92 mol% propylene; the passing propylene and the propane per kg converted."""
    s1, s2, s3 = (streams[s]["flow"]["value"] for s in ("S1", "S2", "S3"))
    assert s2 / s1 == pytest.approx(0.028 / 0.972, rel=1e-5)
    assert s3 / s1 == pytest.approx(0.08 * 44.097 / (0.92 * 42.081 * 0.972), rel=1e-4)
    mol_c3h6 = _kg(streams["S4"], comps)["C3H6"] / comps["C3H6"]["molar_mass"]
    mol_c3h8 = _kg(streams["S4"], comps)["C3H8"] / comps["C3H8"]["molar_mass"]
    assert mol_c3h6 / (mol_c3h6 + mol_c3h8) == pytest.approx(0.92, abs=1e-4)


def test_the_train_converts_the_booked_propylene(streams, comps):
    """D-004, D-010: 97.2 % of the propylene, 99.4 % of it to isopropanol; feed:PRC is S1."""
    pr_in = _kg(streams["S6"], comps)["C3H6"]
    pr_out = _kg(streams["S7"], comps)["C3H6"]
    assert 1 - pr_out / pr_in == pytest.approx(0.972, abs=2e-4)
    assert pr_in - pr_out == pytest.approx(streams["S1"]["flow"]["value"], rel=1e-3)
    assert pr_out == pytest.approx(streams["S2"]["flow"]["value"], rel=1e-3)
    ipa = _kg(streams["S7"], comps)["IPA"] / comps["IPA"]["molar_mass"]
    dipe = _kg(streams["S7"], comps)["DIPE"] / comps["DIPE"]["molar_mass"]
    assert ipa / (ipa + 2 * dipe) == pytest.approx(0.994, abs=5e-4)


def test_the_design_specifications_hold(streams, comps):
    """D-002, D-005, D-007."""
    assert streams["S24"]["flow"]["value"] * 8000 / 1000 == pytest.approx(100000, rel=1e-4)
    assert _kg(streams["S6"], comps)["H2O"] / streams["S4"]["flow"]["value"] == pytest.approx(10.0, rel=1e-3)
    assert _w(streams["S22"], comps, "CYH") == pytest.approx(0.8416, abs=1e-4)
    assert _w(streams["S24"], comps, "IPA") == pytest.approx(0.9996, abs=1e-4)
    assert _w(streams["S12"], comps, "IPA") < 0.875  # below the azeotrope (88 wt%)


def test_specific_consumptions_as_stated(streams):
    """process.yaml and README.md: 0.707 kg propylene, 0.307 kg water, 1.311 kWh LP steam per kg."""
    p = streams["S24"]["flow"]["value"]
    assert streams["S1"]["flow"]["value"] / p == pytest.approx(0.707, abs=5e-4)
    assert streams["S5"]["flow"]["value"] / p == pytest.approx(0.307, abs=5e-4)
    assert (_duty(streams, "Q2") + _duty(streams, "Q4")) / p == pytest.approx(1.311, abs=5e-4)
    assert _duty(streams, "Q1") / p == pytest.approx(0.0451, abs=5e-5)
    cw = sum(_duty(streams, q) for q in ("Q3", "Q5", "Q6", "Q7")) / p
    assert cw == pytest.approx(1.563, abs=5e-4)
    assert sum(_duty(streams, q) for q in ("P1", "P2", "P3")) / p == pytest.approx(0.0423, abs=5e-5)
    for text in ("0.707 kg", "0.307 kg", "1.311 kWh", "0.0451 kWh", "1.563 kWh", "0.0423 kWh"):
        assert text in _text("process.yaml"), text
        assert text in _text("README.md"), text


def test_the_entrainer_loop_is_purged(sheet, streams, comps):
    """D-012 (#1901): X301 bleeds 0.155 % of the organic recycle to the light ends; the make-up
    replaces its cyclohexane (6.34 g/kg), and the steam is stated as a lower bound."""
    steps = {s["id"]: s for s in sheet["steps"]}
    assert steps["X301"]["split"] == {"purge": 0.00155}
    s14, s27 = streams["S14"]["flow"]["value"], streams["S27"]["flow"]["value"]
    assert s27 / s14 == pytest.approx(0.00155, rel=1e-3)
    p = streams["S24"]["flow"]["value"]
    assert streams["S25"]["flow"]["value"] / p == pytest.approx(0.00634, abs=5e-6)
    # the cyclohexane balance closes over the plant's outlets (residual gas, light ends with the
    # purge, product), and the purge carries nearly all of it
    cyh_out = sum(_kg(streams[s], comps).get("CYH", 0.0) for s in ("S8", "S28", "S24"))
    assert cyh_out == pytest.approx(streams["S25"]["flow"]["value"], rel=1e-3)
    assert _kg(streams["S27"], comps)["CYH"] / streams["S25"]["flow"]["value"] > 0.99
    assert "6.34 g/kg" in _text("process.yaml") and "6.34 g/kg" in _text("lca/mappings.yaml")
    assert "mg/kg" not in _text("lca/mappings.yaml")
    # the C6 rate that sizes the purge is an assumption, not a bound (US 4,760,203 reports
    # isohexenes plus n-propanol below 0.1 mol%)
    assert "upper bound" not in _text("lca/lca.yaml")
    lca = _text("lca/lca.yaml")
    assert "lower bound" in lca and "lower bound" in _text("DESIGN.md")


def test_design_duty_table_matches_the_flowsheet(streams):
    """D-008's table lists every energy stream with the flowsheet's value."""
    design = (PROCESS / "DESIGN.md").read_text(encoding="utf-8")
    table = dict(re.findall(r"^\| ([QP]\d+) \| ([0-9.]+) \|", design, flags=re.M))
    energy = {k for k, v in streams.items() if "duty" in v}
    assert set(table) == energy
    for sid, value in table.items():
        assert float(value) == pytest.approx(_duty(streams, sid), abs=0.06), sid


def test_the_lci_subdivides_the_c3_cut():
    """D-010: the converted propylene carries the burden; the rest of the cut is free."""
    flows = {f["key"]: f for f in _load("lca/lca.yaml")["flows"]}
    for key in ("feed:PRU", "feed:PRA"):
        assert flows[key].get("free") is True, key
    assert "free" not in flows["feed:PRC"]
    link = _load("lca/mappings.yaml")["exchanges"]["feed:PRC"]["dataset"]
    assert link == {"path": "processes/propylene-pdh-1/lca/dataset.yaml", "product": "product:propylene"}
    dataset = _load("lca/dataset.yaml")
    assert any(e["key"] == "product:IPAP" for e in dataset["exchanges"])


def test_requires_core_1_17_and_is_public():
    assert _load("plant.yaml")["requires"] == "cheme-as-code>=1.17"
    assert _load("process.yaml")["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert "Needs cheme-as-code 1.17.0" in _text("README.md")
    assert _load("process.yaml")["maturity"] == "concept"


def test_the_plant_evidence_agrees_with_the_deployment_file():
    """D-014 (#1129): only a plant whose source states the cation-exchange resin carries
    same_route_as; the capacities the decision compares are the recorded ones."""
    data = yaml.safe_load((KIT / "deployments" / "isopropanol.yaml").read_text(encoding="utf-8"))
    assert data["processes"] == ["isopropanol-1"] and data["issue"] == 1129
    plants = {p["id"]: p for p in data["plants"]}
    assert len(plants) == 11 and "eleven plants" in _text("DESIGN.md")
    marked = {i for i, p in plants.items() if "same_route_as" in p}
    assert marked == {"haike-xinyuan-dongying-ipa"}
    assert "cation-exchange resin" in plants["haike-xinyuan-dongying-ipa"]["route"]
    for plant in plants.values():  # direct hydration without the mark says why
        if "irect hydration" in plant["route"] and "same_route_as" not in plant:
            assert "no same_route_as" in plant["note"], plant["id"]
    capacity = {i: p["capacity"]["value"] for i, p in plants.items()}
    assert capacity["haike-xinyuan-dongying-ipa"] == 30000
    assert capacity["kailing-zhangjiagang-ipa"] == 50000
    assert (capacity["shell-pernis-ipa"], capacity["ineos-moers-ipa"], capacity["lg-chem-yeosu-ipa"]) == (150, 155000, 165000)
    assert (capacity["dfpcl-taloja-ipa"], capacity["ineos-herne-ipa"]) == (70200, 85000)


def test_what_the_plant_notes_cite_is_among_the_sources():
    """A note's licence, page or alternative capacity has its source in the same record."""
    data = yaml.safe_load((KIT / "deployments" / "isopropanol.yaml").read_text(encoding="utf-8"))
    plants = {p["id"]: p for p in data["plants"]}
    assert not [i for i, p in plants.items() if "http" in p.get("note", "")]
    supports = {i: {s["url"]: s["supports"] for s in p["sources"]} for i, p in plants.items()}
    for plant, url, fact in (
        ("dfpcl-taloja-ipa", "https://zcc.dicp.ac.cn/nengyuanhuagong2024.pdf", "operator"),
        ("deepak-phenolics-dahej-ipa", "https://www.godeepak.com/business-phenolics-overview/", "capacity"),
        ("haike-xinyuan-dongying-ipa", "https://www.cnfin.com/gs-lb/detail/20251113/4334418_1.html", "capacity"),
        ("haike-xinyuan-dongying-ipa", "https://dmto.dicp.ac.cn/dnl12eng/2005-15.PDF", "capacity"),
        ("jiangsu-xinhua-binhai-ipa", "https://www.skysevenchem.com/newslist.php?id=867", "capacity"),
    ):
        assert fact in supports[plant][url], (plant, url)
    # the licensed 100,000 t/a is another plant than the recorded one
    assert "capacity" not in supports["dfpcl-taloja-ipa"]["https://zcc.dicp.ac.cn/nengyuanhuagong2024.pdf"]


def test_the_documented_resin_plants_ratios():
    """D-014's arithmetic on the acceptance report's annual figures: 37,460.2 t of propylene for
    50,000 t of isopropanol and 3,000 t of ether."""
    ipa, ether = 50000 / 60.096, 3000 / 102.175
    assert 2 * ether / (ipa + 2 * ether) == pytest.approx(0.066, abs=5e-4)
    assert 37460.2 / 50000 == pytest.approx(0.749, abs=5e-4)
    # the propylene in both products is the feed, so the figures are consistent
    assert (ipa + 2 * ether) * 42.081 == pytest.approx(37460.2, rel=2e-3)
    text = _text("DESIGN.md")
    assert "about 6.6 %" in text and "0.749 kg/kg" in text
