"""oxo-butanols-1 (coverage ranks 174 and 175): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core, the columns and coolers
solved by DWSIM, the other steps' duties from scripts/balance.py) are read as YAML, and the
statements of DESIGN.md, process.yaml and lca/ are checked against them:

- the design specification for 100 kt/a of n-butanol holds and the products carry the purities
  of DESIGN.md D-005;
- the specific consumptions stated in process.yaml follow from the streams;
- the yield of propylene to the two butanols is 94.5 mol%;
- the LCI's energy allocation follows from the streams, the rhodium consumable and the benchmark
  binding are as stated;
- registry, coverage, benchmarks and REFERENCE.md name the entry; it is public with CC-BY-4.0.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "oxo-butanols-1"
HOURS = 8000.0


def _load(rel: str, root: Path = PROCESS) -> dict:
    return yaml.safe_load((root / rel).read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def mw() -> dict[str, float]:
    return {c["id"]: c["molar_mass"] for c in _load("process/materials.yaml")["components"]}


@pytest.fixture(scope="module")
def sheet() -> dict:
    return _load("process/flowsheet.yaml")


@pytest.fixture(scope="module")
def streams(sheet) -> dict[str, dict]:
    return {s["id"]: s["state"]["design"] for s in sheet["streams"] if "state" in s}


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


def test_rate_and_purities(streams, mw):
    """D-002, D-005, D-012: 100 kt/a of n-butanol leaves C-202; n-butanol 99.7 wt% (rigorous C-203), isobutanol 99.5 wt%."""
    assert _kg(streams["S22"], mw)["NBOL"] * HOURS / 1000 == pytest.approx(100000, rel=1e-3)
    nbol = _kg(streams["S31"], mw)
    assert nbol["NBOL"] / sum(nbol.values()) == pytest.approx(0.997, abs=0.001)
    ibol = _kg(streams["S28"], mw)
    assert ibol["IBOL"] / sum(ibol.values()) == pytest.approx(0.995, abs=0.001)


@pytest.mark.parametrize(
    "sid,per_kg",
    [("S1", 0.660), ("S2", 0.464), ("S16", 0.041), ("S28", 0.098), ("S33", 0.0485), ("S25", 0.011), ("S32", 0.0101)],
)
def test_specific_flows_as_stated(streams, sid, per_kg):
    assert _flow(streams, sid) / _flow(streams, "S31") == pytest.approx(per_kg, rel=0.02)


def test_yield_to_butanols(streams, mw):
    """D-010: 94.5 mol% of the fed propylene becomes n- and isobutanol."""
    c3 = _kg(streams["S1"], mw)["C3H6"] / mw["C3H6"]
    alc = sum(
        _kg(streams[s], mw).get(c, 0.0) / mw[c] for s in ("S31", "S28") for c in ("NBOL", "IBOL")
    )
    assert alc / c3 == pytest.approx(0.945, abs=0.005)


def test_allocation_follows_lhv(streams):
    """D-009: shares 0.8509 : 0.0830 : 0.0661 from LHV x flow (33.125, 33.033, 53.013 MJ/kg)."""
    e = {
        "NBOL": _flow(streams, "S31") * 33.125,
        "IBOL": _flow(streams, "S28") * 33.033,
        "OFFGAS": _flow(streams, "S33") * 53.013,
    }
    total = sum(e.values())
    shares = _load("lca/lca.yaml")["allocation"]["shares"]
    for k, v in e.items():
        assert shares[k] == pytest.approx(v / total, abs=2e-3)
    assert sum(shares.values()) == pytest.approx(1.0, abs=1e-4)


def test_links_and_rhodium_consumable(streams):
    maps = _load("lca/mappings.yaml")["exchanges"]
    assert "feed:SYN" in maps and "feed:C3" in maps and "feed:H2F" in maps
    assert maps["consumable:rhodium-loss"]["use"] == "rhodium"
    lca = _load("lca/lca.yaml")
    rh = next(c for c in lca["consumables"] if c["id"] == "rhodium-loss")
    aldehydes = _flow(streams, "S10") * lca["operation"]["hours_per_year"]
    assert rh["per_year"] == pytest.approx(1e-9 * aldehydes, rel=1e-3)
    assert rh["metals"] == {"Rh": 1.0} and rh["catalyst"] is True
    assert any(c["id"] == "triphenylphosphine-make-up" and c.get("catalyst") for c in lca["cutoff"])


def test_property_package_recorded():
    sim = _load("process/simulation.yaml")
    assert sim["property_package"] == "NRTL"


def test_registry_coverage_benchmarks_and_reference():
    chems = {c["slug"] for c in _load("chemicals/chemicals.yaml", KIT)["chemicals"]}
    assert {"isobutanol", "n-butanol", "propylene", "synthesis-gas"} <= chems
    cov = {e["id"]: e for e in _load("coverage.yaml", KIT)["entries"]}
    for slug, rank in (("n-butanol", 176), ("isobutanol", 177)):
        assert cov[slug]["rank"] == rank and cov[slug]["covered_by"][0]["process"] == "oxo-butanols-1"
    bench = _load("benchmarks/oxygenates.yaml", KIT)
    binding = next(d for d in bench["datasets"] if d["process"] == "oxo-butanols-1")
    assert binding["dataset"] == _load("lca/dataset.yaml")["id"] and len(binding["kpis"]) >= 2
    assert "[`oxo-butanols-1`](processes/oxo-butanols-1/)" in (KIT / "REFERENCE.md").read_text(encoding="utf-8")


def test_public_and_core_pin():
    proc = _load("process.yaml")
    assert proc["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert re.search(r"requires: cheme-as-code>=1\.17", (PROCESS / "plant.yaml").read_text(encoding="utf-8"))


def test_text_files_are_lf():
    crlf = [
        p.relative_to(PROCESS).as_posix()
        for p in PROCESS.rglob("*")
        if p.is_file()
        and ".claude" not in p.parts
        and p.suffix in {".yaml", ".md", ".py", ".csv", ".json", ".xml"}
        and b"\r\n" in p.read_bytes()
    ]
    assert crlf == []


def test_column_sizing_uses_rigorous_aspen_duties():
    equipment = _load("equipment/equipment-list.yaml")["equipment"]
    notes = {item["TagName"]: item.get("note", "") for item in equipment}
    run = _load("process/simulation-run.aspen-plus.json")["cases"]["design"]
    duties = {v["stream"]: round(v["crosscheck"]) for v in run["values"] if v["quantity"] == "duty"}
    for tag, stages, feed, reflux, heat, cool in [
        ("C-201", 36, 10, 15, "Q7", "Q8"),
        ("C-202", 120, 84, 36, "Q9", "Q10"),
        ("C-203", 34, 19, 1.5, "Q12", "Q13"),
    ]:
        assert f"{stages} stages, feed stage {feed}, reflux ratio {reflux}." in notes[tag]
        assert f"{duties[heat]} kW on MP steam ({heat})" in notes[tag]
        assert f"{duties[cool]} kW ({cool})" in notes[tag]
    assert "450 K" in notes["C-203"]
