"""polybutadiene-1 (coverage rank 184): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core, the recovery section's duties
by DWSIM) are read as YAML, and the statements the folder makes in DESIGN.md, process.yaml and
lca/ are checked against them:

- the design specifications hold: 60 kt/a of bales in 8000 h, 15 wt% butadiene in the reactor feed;
- the reactor converts 98 % of the butadiene and the heat of polymerisation is the stated one;
- the plant's mass closes and the polymer is not in any recycle or vent;
- the specific consumptions stated in process.yaml and the README follow from the streams;
- the DWSIM scope excludes the polymer-bearing steps and the recovery duties are DWSIM's;
- the LCI is cradle-to-gate with one product, links butadiene-1 and demineralised-water-1;
- the registry, coverage, benchmarks and REFERENCE.md name the entry; it is public with
  CC-BY-4.0 and requires cheme-as-code 1.17.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "polybutadiene-1"


def _load(rel: str) -> dict:
    return yaml.safe_load((PROCESS / rel).read_text(encoding="utf-8"))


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


def _flow(streams, sid: str) -> float:
    return streams[sid]["flow"]["value"]


def test_rate_and_product(streams, mw):
    """D-002: 60 kt/a in 8000 h; the bales are 99 mol% rubber units, 0.3 wt% volatiles."""
    product = _flow(streams, "S28")
    assert product * 8000 / 1000 == pytest.approx(60000, rel=1e-4)
    kg = _kg(streams["S28"], mw)
    assert kg["BR"] / product > 0.99
    assert (kg["H2O"] + kg["HEX"]) / product == pytest.approx(0.003, abs=3e-4)
    assert kg["AO"] / product == pytest.approx(0.003, abs=1e-4)


def test_reactor_feed_specification_and_conversion(streams, mw):
    """D-004: 15 wt% butadiene at the inlet, 98 % converted per pass, polymer made = butadiene lost."""
    feed = _kg(streams["S7"], mw)
    assert feed["BD"] / sum(feed.values()) == pytest.approx(0.15, abs=1e-4)
    out = _kg(streams["S8"], mw)
    assert 1 - out["BD"] / feed["BD"] == pytest.approx(0.98, abs=1e-3)
    assert out["BR"] == pytest.approx(feed["BD"] - out["BD"], rel=1e-4)
    assert _load("process/reactions.yaml")["reactions"][0]["heat_of_reaction"]["value"] == -73000


def test_plant_mass_closes(streams, mw):
    """Feeds in = bales + dryer vent + waste water; nothing else leaves."""
    feeds = sum(_flow(streams, s) for s in ("S1", "S2", "S9", "S10", "S12"))
    out = sum(_flow(streams, s) for s in ("S28", "S26", "S29"))
    assert feeds == pytest.approx(out, rel=1e-4)


def test_polymer_not_in_recycles_or_vent(streams, mw):
    for sid in ("S3", "S4", "S5", "S7", "S13", "S26"):
        comp = streams[sid]["composition"]["values"]
        assert comp.get("BR", 0.0) == 0.0, sid


@pytest.mark.parametrize(
    "sid,per_kg",
    [("S1", 0.996), ("S2", 0.00403), ("S9", 0.0030), ("S10", 0.0200), ("S12", 2.988), ("S29", 2.875), ("S26", 0.1358)],
)
def test_specific_flows_as_stated(streams, sid, per_kg):
    """process.yaml and the README state the specific flows per kg of bales."""
    assert _flow(streams, sid) / _flow(streams, "S28") == pytest.approx(per_kg, rel=2e-3)


def test_utilities_as_stated(duties, streams):
    """process.yaml's per-kg utilities; C-301's reboiler Q6 and condenser Q7 are the rigorous column's (D-014)."""
    per = _flow(streams, "S28")
    power = sum(duties[q] for q in ("Q1", "Q5", "Q9", "Q11", "Q12"))
    steam = sum(duties[q] for q in ("Q6", "Q13", "Q10"))
    cw = sum(duties[q] for q in ("Q2", "Q4", "Q7", "Q8"))
    assert power / per == pytest.approx(0.1324, rel=2e-3)
    assert steam / per == pytest.approx(0.5643, rel=2e-3)
    assert cw / per == pytest.approx(1.6155, rel=2e-3)


def test_simulation_scope():
    """D-012 and D-014 keep polymer outside the rigorous recovery model."""
    sim = _load("process/simulation.yaml")
    assert sim["simulator"] == "dwsim"
    assert set(sim["exclude"]) == {"R101", "M201", "X201", "V301", "X301", "B401", "M301"}
    for step in ("P101", "E201", "V202", "P201", "E202", "C301", "E301", "V302"):
        assert step in sim["specs"], step
    column = sim["specs"]["C301"]
    assert column["unit"] == "distillation_column"
    assert (column["stages"], column["feed_stage"]) == (24, 12)
    assert column["condenser_spec"]["reflux_ratio"] == 32
    run = _load("process/simulation-run.json")["cases"]["design"]
    x = {s["id"]: s["values"]["composition"]["values"] for s in run["streams"]
         if s["id"] in {"S3", "S20", "S21"}}
    assert x["S3"]["HEX"] <= 0.10
    assert x["S21"]["BD"] <= 0.0002
    z = x["S20"]["BD"]
    distillate_fraction = (z - x["S21"]["BD"]) / (x["S3"]["BD"] - x["S21"]["BD"])
    assert distillate_fraction == pytest.approx(0.00603, rel=0.001)
    assert distillate_fraction * x["S3"]["BD"] / z >= 0.96445


def test_lci_cradle_to_gate_and_links():
    lca = _load("lca/lca.yaml")
    assert lca["boundary"] == "cradle-to-gate"
    assert lca["functional_unit"]["product"] == "BRP"
    keys = {f["key"] for f in lca["flows"]}
    assert {"feed:BDF", "feed:HXF", "feed:AOF", "feed:SSW", "feed:STM", "feed:LPS", "feed:POWER", "product:CW", "product:WW"} <= keys
    assert {c["id"] for c in lca["consumables"]} == {"nd-versatate", "dibah", "easc"}
    maps = _load("lca/mappings.yaml")["exchanges"]
    assert maps["feed:BDF"]["dataset"] == {"path": "processes/butadiene-1/lca/dataset.yaml", "product": "product:BDP"}
    assert maps["feed:SSW"]["dataset"]["path"] == "processes/demineralised-water-1/lca/dataset.yaml"
    assert maps["feed:LPS"]["use"] == "steam-heat"
    assert "BRP 100.0%" in (PROCESS / "lca" / "results.md").read_text(encoding="utf-8")


def test_registry_coverage_benchmarks_and_reference():
    chems = {c["slug"] for c in yaml.safe_load((KIT / "chemicals" / "chemicals.yaml").read_text(encoding="utf-8"))["chemicals"]}
    assert {"polybutadiene", "butadiene", "n-hexane", "2-6-di-tert-butyl-4-methylphenol"} <= chems
    cov = yaml.safe_load((KIT / "coverage.yaml").read_text(encoding="utf-8"))["entries"]
    entry = next(e for e in cov if e["id"] == "polybutadiene")
    assert entry["covered_by"][0]["process"] == "polybutadiene-1"
    bench = (KIT / "benchmarks" / "polymers.yaml").read_text(encoding="utf-8")
    assert "process: polybutadiene-1" in bench
    assert "[`polybutadiene-1`](processes/polybutadiene-1/)" in (KIT / "REFERENCE.md").read_text(encoding="utf-8")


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


def test_deployment_matches_require_evidence_of_solution_polymerisation():
    record = _load("../../deployments/polybutadiene.yaml")
    assert record["issue"] == 809
    assert record["processes"] == [PROCESS.name]
    matched = {
        plant["id"] for plant in record["plants"]
        if PROCESS.name in plant.get("same_route_as", [])
    }
    assert matched == {"arlanxeo-orange", "arlanxeo-triunfo"}
