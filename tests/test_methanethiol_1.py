"""methanethiol-1 (coverage rank 168): the folder's stated numbers against its own flowsheet.

Fast and without core or DWSIM: the flowsheet's streams (simulated by DWSIM through cheme
process simulate, R-101 by cheme process propagate) are read as YAML, and the statements the
folder makes in DESIGN.md, process.yaml and lca/ are checked against them:

- 50 kt/a in 8000 h and at least 99.5 wt% mercaptan;
- the specific consumptions stated in process.yaml and DESIGN.md D-013 follow from the streams;
- the reactor feed holds 1.8 mol H2S per mol methanol (US 5,866,721 A) and the DMS is about 2 %
  of the mercaptan (D-005);
- sulfur closes over the plant (molten sulfur in; product, DMS and purge out);
- the utilities per kg of D-010 follow from the energy streams;
- the simulation run is recorded as converged;
- the LCI links the stated producers and treats the purge as acid gas to sulfur recovery;
- the registry, coverage, benchmarks and REFERENCE.md name the entry; it is public with
  CC-BY-4.0 and requires cheme-as-code 1.17.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "methanethiol-1"
SULFUR = {"H2S": 1, "MESH": 1, "DMS": 1, "COS": 1, "S": 1}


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
    return {s["id"]: s["state"]["design"] for s in sheet["streams"] if "state" in s}


def _kmol(state: dict, mw: dict) -> dict[str, float]:
    comp = state["composition"]
    x = {c: v for c, v in comp["values"].items() if v > 0}
    flow = state["flow"]["value"]
    if comp["basis"] == "mole_fraction":
        total = flow / sum(v * mw[c] for c, v in x.items())
        return {c: total * v for c, v in x.items()}
    return {c: flow * v / mw[c] for c, v in x.items()}


def _flow(streams, sid: str) -> float:
    return streams[sid]["flow"]["value"]


def test_rate_and_purity(streams, mw):
    """D-002: about 6.25 t/h (50 kt/a in 8000 h); at least 99.5 wt% mercaptan."""
    product = _flow(streams, "S24")
    assert product * 8000 / 1000 == pytest.approx(50000, rel=0.005)
    n = _kmol(streams["S24"], mw)
    assert n["MESH"] * mw["MESH"] / product >= 0.995


@pytest.mark.parametrize(("sid", "per_kg"), [
    ("S1", 0.700), ("S2", 0.044), ("S7", 0.693), ("S28", 0.0205), ("S18", 0.028), ("S26", 0.389),
])
def test_specific_consumptions_as_stated(streams, sid, per_kg):
    """process.yaml chemistry notes and DESIGN.md D-013."""
    assert _flow(streams, sid) / _flow(streams, "S24") == pytest.approx(per_kg, rel=0.02)


def test_feed_ratio_and_dms_share(streams, mw):
    """D-005, D-006: 1.8 mol H2S per mol methanol at the reactor; DMS about 2 % of the product."""
    feed = _kmol(streams["S11"], mw)
    assert feed["H2S"] / feed["MEOH"] == pytest.approx(1.80, abs=0.03)
    dms = _kmol(streams["S28"], mw)["DMS"] * mw["DMS"]
    assert dms / _flow(streams, "S24") == pytest.approx(0.020, abs=0.002)


def test_sulfur_closes(streams, mw):
    """D-013: the sulfur fed leaves with the product, the DMS and the purge."""
    def s(sid: str) -> float:
        return sum(SULFUR.get(c, 0) * v for c, v in _kmol(streams[sid], mw).items())
    out = sum(s(sid) for sid in ("S24", "S28", "S18", "S26"))
    assert out == pytest.approx(s("S1"), rel=0.005)
    assert _kmol(streams["S24"], mw)["MESH"] / s("S1") == pytest.approx(0.950, abs=0.005)


def test_stripper_pressure_for_the_chilled_water_approach(sheet, streams):
    """D-008: C-301 at 1000 kPa(a), fed by P-202, so that its overhead's dew point (292.7 K)
    lies at least 5 K above the chilled-water return (285.15 K)."""
    steps = {s["id"]: s for s in sheet["steps"]}
    assert steps["P202"]["links"] == [{"target": "equipment", "ref": "P-202"}]
    s20 = next(s for s in sheet["streams"] if s["id"] == "S20")
    assert s20["state"]["design"]["pressure"]["value"] == pytest.approx(1000.0)
    s30 = next(s for s in sheet["streams"] if s["id"] == "S30")
    assert (s30["from"], s30["to"]) == ("P202.out", "C301.feed")


def test_utilities_as_stated(sheet, streams):
    """D-010 as revised by D-019: LP steam 0.597, power 0.0244, cooling water 0.915 and chilled
    water 0.228 kWh/kg."""
    totals: dict[str, float] = {}
    for s in sheet["streams"]:
        if s.get("kind") != "energy":
            continue
        ends = (s["from"].split(".")[0], s["to"].split(".")[0])
        terminal = next(e for e in ends if e in {"LPS", "POWER", "CW", "CHW"})
        totals[terminal] = totals.get(terminal, 0.0) + s["state"]["design"]["duty"]["value"]
    product = _flow(streams, "S24")
    for terminal, per_kg in (("LPS", 0.597), ("POWER", 0.0244), ("CW", 0.915), ("CHW", 0.228)):
        assert totals[terminal] / product == pytest.approx(per_kg, rel=0.02), terminal


def test_simulation_run_converged():
    run = json.loads((PROCESS / "process" / "simulation-run.json").read_text(encoding="utf-8"))
    design = run["cases"]["design"]
    assert design["converged"] is True and design["simulator"]["name"] == "dwsim"
    assert _load("process/simulation.yaml")["exclude"] == ["R101"]


def test_lci_links_and_purge():
    """D-012: gate-to-gate; the three feeds link their library producers, the purge is acid gas
    to sulfur recovery, the DMS shares the burdens by mass."""
    lca = _load("lca/lca.yaml")
    assert lca["boundary"] == "gate-to-gate"
    assert lca["functional_unit"]["product"] == "MESH"
    assert lca["allocation"]["coproducts"] == ["MESH", "DMSP"] and "deviation" in lca["allocation"]
    maps = _load("lca/mappings.yaml")["exchanges"]
    for key, path, product in (
        ("feed:SULF", "processes/sulfur-recovery-1/lca/dataset.yaml", "product:SULF"),
        ("feed:H2F", "processes/hydrogen-1/lca/dataset.yaml", "product:H2"),
        ("feed:MEOHF", "processes/methanol-1/lca/dataset.yaml", "product:MEOH"),
    ):
        assert maps[key]["dataset"] == {"path": path, "product": product}, key
        assert (KIT / path).exists(), path
    assert maps["product:PURGE"]["use"] == "acid-gas-to-sulfur-recovery"
    assert maps["feed:LPS"]["use"] == "steam-heat"
    dataset = _load("lca/dataset.yaml")
    keys = {e["key"] for e in dataset["exchanges"]}
    assert {"feed:SULF", "feed:H2F", "feed:MEOHF", "product:MESH", "product:DMSP", "product:PURGE"} <= keys
    assert _load("process.yaml")["lca"]["source"] == "auto"


def test_consumer_dl_methionine_links_this_dataset():
    """D-015: dl-methionine-1 takes its methyl mercaptan from this dataset."""
    maps = yaml.safe_load((KIT / "processes" / "dl-methionine-1" / "lca" / "mappings.yaml").read_text(encoding="utf-8"))["exchanges"]
    assert maps["feed:MESHF"]["dataset"] == {"path": "processes/methanethiol-1/lca/dataset.yaml", "product": "product:MESH"}


def test_registry_coverage_benchmarks_and_reference():
    chems = {c["slug"] for c in yaml.safe_load((KIT / "chemicals" / "chemicals.yaml").read_text(encoding="utf-8"))["chemicals"]}
    assert {"methanethiol", "hydrogen-sulfide", "sulfur", "dimethyl-sulfide", "dimethyl-ether", "carbonyl-sulfide", "chilled-water"} <= chems
    cov = yaml.safe_load((KIT / "coverage.yaml").read_text(encoding="utf-8"))["entries"]
    entry = next(e for e in cov if e["id"] == "methanethiol")
    assert entry["covered_by"][0]["process"] == "methanethiol-1"
    assert entry["family"] == "sulfur-organics" and _load("process.yaml")["families"] == ["sulfur-organics"]
    bench = (KIT / "benchmarks" / "sulfur-organics.yaml").read_text(encoding="utf-8")
    assert "process: methanethiol-1" in bench
    assert "[`methanethiol-1`](processes/methanethiol-1/)" in (KIT / "REFERENCE.md").read_text(encoding="utf-8")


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
