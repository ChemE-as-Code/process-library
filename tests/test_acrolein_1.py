"""acrolein-1 (coverage rank 169): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core, the gas section's duties by
DWSIM, the recovery duties by scripts/acrolein_balance.py) are read as YAML, and the statements
the folder makes in DESIGN.md, process.yaml and lca/ are checked against them:

- the design specification for 60 kt/a holds and the product is the 97.1 wt% side draw;
- the reactor feed holds the four design specifications, the reactor its source's conversion
  and selectivity, and the overall yield is as stated;
- the specific consumptions stated in process.yaml and DESIGN.md D-010 follow from the streams;
- the plant's mass and carbon close;
- DESIGN.md's duty table matches every energy stream;
- the reactor's steam heats the reboilers, LP steam is only the make-up (D-015);
- the acid water is burnt in the foreground incinerator at 850 C with 6 mol% O2 (D-016);
- the LCI is cradle-to-gate with one product and links propylene-pdh-1 and natural gas;
- the registry, coverage, benchmarks and REFERENCE.md name the entry; it is public with
  CC-BY-4.0 and requires cheme-as-code 1.17.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "acrolein-1"
CARBON = {"C3H6": 3, "C3H8": 3, "CO2": 1, "CO": 1, "ACR": 3, "ACH": 2, "AA": 3, "HAC": 2, "CH4": 1}


def _load(rel: str) -> dict:
    return yaml.safe_load((PROCESS / rel).read_text(encoding="utf-8"))


def _text(rel: str) -> str:
    return " ".join((PROCESS / rel).read_text(encoding="utf-8").split())


@pytest.fixture(scope="module")
def mw() -> dict[str, float]:
    return {c["id"]: c["molar_mass"] for c in _load("process/materials.yaml")["components"]}


@pytest.fixture(scope="module")
def sheet() -> dict:
    return _load("process/flowsheet.yaml")


@pytest.fixture(scope="module")
def streams(sheet) -> dict[str, dict]:
    return {s["id"]: s["state"]["design"] for s in sheet["streams"] if s.get("kind") != "energy"}


@pytest.fixture(scope="module")
def duties(sheet) -> dict[str, float]:
    return {s["id"]: s["state"]["design"]["duty"]["value"] for s in sheet["streams"] if s.get("kind") == "energy"}


def _kg(state: dict, mw: dict) -> dict[str, float]:
    comp = state["composition"]
    x = {c: v for c, v in comp["values"].items() if v > 0}
    flow = state["flow"]["value"]
    if comp["basis"] == "mole_fraction":
        total = sum(v * mw[c] for c, v in x.items())
        return {c: flow * v * mw[c] / total for c, v in x.items()}
    return {c: flow * v for c, v in x.items()}


def _kmol(state: dict, mw: dict) -> dict[str, float]:
    return {c: v / mw[c] for c, v in _kg(state, mw).items()}


def _flow(streams, sid: str) -> float:
    return streams[sid]["flow"]["value"]


def test_rate_and_product(streams, mw):
    """D-002: 60 kt/a in 8000 h; 97.1 wt% acrolein, inside the reach of US 9,115,067 B1's side draws."""
    product = _flow(streams, "S23")
    assert product * 8000 / 1000 == pytest.approx(60000, rel=1e-4)
    kg = _kg(streams["S23"], mw)
    assert kg["ACR"] / product == pytest.approx(0.97115, abs=2e-4)
    assert kg["H2O"] / product < 0.03


def test_reactor_feed_specifications(streams, mw):
    """D-004: 6 mol% propylene, O2/propylene 1.8, 8 mol% water at the reactor inlet."""
    n = _kmol(streams["S6"], mw)
    total = sum(n.values())
    assert n["C3H6"] / total == pytest.approx(0.06, abs=1e-4)
    assert n["H2O"] / total == pytest.approx(0.08, abs=1e-4)
    assert n["O2"] / n["C3H6"] == pytest.approx(1.8, abs=1e-3)


def test_reactor_conversion_and_selectivity():
    """D-005: 95 % conversion with 90 % selectivity (US 5,821,390 A, Example A); acrylic acid 5 %
    inside US 4,129,600 A's 3.6 to 7.0 %."""
    rx = {r["id"]: r for r in _load("process/reactions.yaml")["reactions"]}
    conv = {k: v for k, v in rx.items() if not k.startswith(("OX_", "INC_"))}
    total = sum(r["conversion"]["value"] for r in conv.values())
    assert total == pytest.approx(0.95, abs=1e-6)
    assert conv["R1"]["conversion"]["value"] / total == pytest.approx(0.90, abs=1e-6)
    assert 0.036 <= conv["R2"]["conversion"]["value"] / total <= 0.070


def test_overall_yield(streams, mw):
    """D-005: 86.1 % of the fresh propylene to product acrolein, 97.8 % converted overall."""
    c3 = _kmol(streams["S1"], mw)["C3H6"]
    assert _kmol(streams["S23"], mw)["ACR"] / c3 == pytest.approx(0.861, abs=0.002)
    assert 1 - _kmol(streams["S13"], mw)["C3H6"] / c3 == pytest.approx(0.978, abs=0.002)


@pytest.mark.parametrize(("sid", "per_kg"), [
    ("S1", 0.850), ("S2", 3.964), ("S4", 0.426), ("S10", 0.561), ("S20", 0.252), ("S28", 0.0538),
])
def test_specific_flows_as_stated(streams, sid, per_kg):
    """process.yaml chemistry notes and DESIGN.md D-010."""
    assert _flow(streams, sid) / _flow(streams, "S23") == pytest.approx(per_kg, rel=0.005)


def test_utilities_as_stated(streams, duties):
    """D-010: power 0.184 (with the incinerator's fan, D-016), reboiler heat 1.83 of which LP steam 0.143, cooling water 3.06 kWh/kg."""
    product = _flow(streams, "S23")
    assert (duties["Q1"] + duties["Q2"] + duties["Q11"] + duties["Q13"]) / product == pytest.approx(0.184, abs=0.001)
    assert (duties["Q6"] + duties["Q9"] + duties["Q12"]) / product == pytest.approx(1.83, abs=0.005)
    assert duties["Q12"] / product == pytest.approx(0.143, abs=0.001)
    assert (duties["Q4"] + duties["Q7"] + duties["Q8"] + duties["Q10"]) / product == pytest.approx(3.06, abs=0.005)
    assert "not validated" in _text("DESIGN.md")


def test_reactor_steam_heats_the_reboilers(sheet, duties):
    """D-015: the reactor's steam (Q3) is let down in U101 to both reboilers (Q6 + Q9 = Q3), LP
    steam makes up C-402's rest (Q12); no steam product."""
    ends = {s["id"]: (s["from"], s["to"]) for s in sheet["streams"] if s.get("kind") == "energy"}
    assert ends["Q3"] == ("R101.q", "U101.hp")
    assert ends["Q6"] == ("U101.c401", "C401.reb")
    assert ends["Q9"] == ("U101.c402", "C402.reb")
    assert ends["Q12"] == ("LPS.c402", "C402.reb_lp")
    assert duties["Q6"] + duties["Q9"] == pytest.approx(duties["Q3"], abs=0.2)
    assert "STMX" not in {p["id"] for p in sheet["products"]}


def test_plant_mass_and_carbon_close(streams, mw):
    feeds, products = ("S1", "S2", "S4", "S28", "S29"), ("S23", "S20", "S26", "S32")
    assert sum(_flow(streams, s) for s in products) == pytest.approx(sum(_flow(streams, s) for s in feeds), rel=1e-5)

    def carbon(sids):
        return sum(CARBON.get(c, 0) * v for s in sids for c, v in _kmol(streams[s], mw).items())

    assert carbon(products) == pytest.approx(carbon(feeds), rel=1e-4)


def test_design_table_matches_energy_streams(duties):
    """DESIGN.md D-010's duty table holds every energy stream's duty."""
    table = dict(re.findall(r"^\| (Q\d+) \| [^|]+ \| ([\d.]+) \|", (PROCESS / "DESIGN.md").read_text(encoding="utf-8"), re.M))
    assert set(table) == set(duties)
    for sid, value in duties.items():
        assert float(table[sid]) == pytest.approx(value, abs=0.15), sid


def test_acid_water_incinerator(sheet, streams, mw):
    """D-016: the acid water S10 goes to the incinerator X502 with natural gas and air; the flue
    gas holds 6 mol% O2, DWSIM's adiabatic outlet reaches the 850 C of Directive 2010/75/EU
    Art. 50(2) and 99.99 % of the organics are destroyed."""
    ends = {s["id"]: (s["from"], s["to"]) for s in sheet["streams"]}
    assert ends["S10"][1] == "M502.aww"
    assert ends["S32"] == ("X502.out", "FLUEI.in")
    assert "AWW" not in {p["id"] for p in sheet["products"]}
    n = _kmol(streams["S32"], mw)
    assert n["O2"] / sum(n.values()) == pytest.approx(0.06, abs=5e-4)
    assert streams["S32"]["temperature"]["value"] >= 1123.15
    acid = _kmol(streams["S10"], mw)
    for c in ("AA", "HAC", "ACR"):
        assert n[c] / acid[c] == pytest.approx(1e-4, rel=0.01), c
    assert "Art. 50(2)" in _text("DESIGN.md")


def test_lci_allocation_and_links():
    """D-014, D-015: cradle-to-gate, one product (no steam export, nothing allocated), propylene
    from propylene-pdh-1, the inhibitor and the catalyst as consumables."""
    lca = _load("lca/lca.yaml")
    assert lca["boundary"] == "cradle-to-gate"
    assert "allocation" not in lca
    assert not any("STMX" in f["key"] for f in lca["flows"])
    flows = {f["key"]: f for f in lca["flows"]}
    for key in ("feed:POWER", "product:CW", "product:WW", "feed:NGF"):
        assert "missing" in flows[key], key
    assert "product:AWW" not in flows
    assert flows["product:FLUEI"]["emission"] is True
    assert {c["id"] for c in lca["consumables"]} == {"hydroquinone-inhibitor", "oxidation-catalyst"}
    maps = _load("lca/mappings.yaml")["exchanges"]
    assert maps["feed:C3F"]["dataset"] == {"path": "processes/propylene-pdh-1/lca/dataset.yaml", "product": "product:propylene"}
    assert maps["feed:LPS"]["use"] == "steam-heat"
    assert maps["feed:NGF"]["use"] == "natural-gas"
    assert "ACRP 100.0%" in (PROCESS / "lca" / "results.md").read_text(encoding="utf-8")


def test_consumer_link_counts_the_acrolein_content(streams, mw):
    """D-014: dl-methionine-1 counts pure acrolein; its link names this product at its ACR mass
    fraction (ADR 0043), the one of stream S23."""
    link = yaml.safe_load((KIT / "processes" / "dl-methionine-1" / "lca" / "mappings.yaml").read_text(encoding="utf-8"))["exchanges"]["feed:ACRF"]
    assert link["dataset"] == {"path": "processes/acrolein-1/lca/dataset.yaml", "product": "product:ACRP"}
    assert link["content"]["component"] == "ACR"
    kg = _kg(streams["S23"], mw)
    assert link["content"]["fraction"] == pytest.approx(kg["ACR"] / _flow(streams, "S23"), abs=1e-6)


def test_registry_coverage_benchmarks_and_reference():
    chems = {c["slug"] for c in yaml.safe_load((KIT / "chemicals" / "chemicals.yaml").read_text(encoding="utf-8"))["chemicals"]}
    assert {"acrolein", "propylene", "hydroquinone", "acrylic-acid"} <= chems
    cov = yaml.safe_load((KIT / "coverage.yaml").read_text(encoding="utf-8"))["entries"]
    entry = next(e for e in cov if e["id"] == "acrolein")
    assert entry["covered_by"][0]["process"] == "acrolein-1"
    bench = (KIT / "benchmarks" / "oxygenates.yaml").read_text(encoding="utf-8")
    assert "process: acrolein-1" in bench
    assert "[`acrolein-1`](processes/acrolein-1/)" in (KIT / "REFERENCE.md").read_text(encoding="utf-8")


def test_public_and_core_pin():
    proc = _load("process.yaml")
    assert proc["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert proc["maturity"] == "concept"
    assert re.search(r"requires: cheme-as-code>=1\.17", (PROCESS / "plant.yaml").read_text(encoding="utf-8"))


def test_text_files_are_lf():
    crlf = [p.relative_to(PROCESS).as_posix() for p in PROCESS.rglob("*")
            if p.is_file() and ".claude" not in p.parts and p.suffix in {".yaml", ".md", ".py", ".csv", ".json", ".xml"}
            and b"\r\n" in p.read_bytes()]
    assert crlf == []
