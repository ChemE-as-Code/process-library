"""aluminium-sulfate-1 (#1430): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core, the duties given by core's
conversion step or by scripts/balance.py) are read as YAML, and the statements the folder makes in
DESIGN.md, README.md, process.yaml, lca/ and the benchmarks are checked against them:

- the digesters convert the acid completely in UNIDO 1991 Table 4.1-4's ratios, and D101 boils off
  0.140 t of water per t of melt;
- the design specifications hold (36 kt/a solid, 72 kt/a liquid alum, 8.3 wt% Al2O3) and the
  products are inside their grades;
- DESIGN.md's duty table matches the energy streams, and the allocation shares follow the Al2O3;
- the LCI links the acid to sulfuric-acid-1 and leaves the hydrate a gap;
- the process is public with CC-BY-4.0 and its chemicals and grades are in the registry.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "aluminium-sulfate-1"
M_AL2O3 = 101.961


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


def _kmol(state: dict, comps) -> dict[str, float]:
    comp = state["composition"]
    x = {c: v for c, v in comp["values"].items() if v > 0}
    flow = state["flow"]["value"]
    if comp["basis"] == "mole_fraction":
        total = flow / sum(x[c] * comps[c]["molar_mass"] for c in x)
        return {c: total * v for c, v in x.items()}
    return {c: flow * v / comps[c]["molar_mass"] for c, v in x.items()}


def _al2o3(state: dict, comps) -> float:
    n = _kmol(state, comps)
    return (n.get("ALS", 0.0) + n.get("ATH", 0.0) / 2.0) * M_AL2O3 / state["flow"]["value"]


def test_digestion(streams, comps):
    """D-003 to D-005: UNIDO's ratios, the acid fully converted, 0.140 t boiled off per t of melt."""
    f = {k: streams[k]["flow"]["value"] for k in ("S01", "S02", "S04", "S06", "S07")}
    assert f["S04"] / f["S01"] == pytest.approx(0.501 / 0.304, rel=1e-4)
    assert f["S02"] / f["S01"] == pytest.approx(0.335 / 0.304, rel=1e-4)
    assert f["S01"] / f["S07"] == pytest.approx(0.304, rel=1e-3)
    assert f["S06"] / f["S07"] == pytest.approx(0.140, rel=2e-3)
    n16 = _kmol(streams["S16"], comps)
    assert n16["H2SO4"] / n16["ATH"] == pytest.approx(1.467, abs=1e-3)
    n07 = _kmol(streams["S07"], comps)
    assert n07.get("H2SO4", 0.0) == pytest.approx(0.0, abs=1e-9)
    assert n07["H2O"] / n07["ALS"] == pytest.approx(13.9, abs=0.1)


def test_products_and_specs(streams, comps):
    """D-002, D-006: 36 and 72 kt/a in 8000 h; the solid 17-18 % Al2O3, the liquid 8.3 %."""
    assert streams["S11"]["flow"]["value"] * 8000 / 1000 == pytest.approx(36000, rel=1e-4)
    assert streams["S15"]["flow"]["value"] * 8000 / 1000 == pytest.approx(72000, rel=1e-4)
    assert 0.17 <= _al2o3(streams["S11"], comps) <= 0.18
    assert _al2o3(streams["S15"], comps) == pytest.approx(0.083, abs=1e-4)
    assert 0.080 <= _al2o3(streams["S15"], comps) <= 0.084
    n15 = _kmol(streams["S15"], comps)
    assert n15.get("ATH", 0.0) == pytest.approx(0.0, abs=1e-6)  # the trim dissolved the hydrate
    assert n15.get("H2SO4", 0.0) * comps["H2SO4"]["molar_mass"] / streams["S15"]["flow"]["value"] < 2e-5


def test_duty_table(streams):
    """D-007's table states the energy streams' duties."""
    design = _text("DESIGN.md")
    for sid in ("Q00", "Q01", "Q04", "Q05", "Q06", "Q07", "P1", "P2"):
        duty = streams[sid]["duty"]["value"]
        row = re.search(rf"\| {sid} \|[^|]*\| ([0-9.]+) \|", design)
        assert row, sid
        assert float(row.group(1)) == pytest.approx(duty, abs=0.06), sid
    assert streams["Q01"]["duty"]["provenance"] == "calculated"
    assert streams["Q07"]["duty"]["provenance"] == "calculated"
    # the residual of D-005: Q02 + Q03 is what is left of Q01 after the evaporation
    rest = streams["Q02"]["duty"]["value"] + streams["Q03"]["duty"]["value"]
    assert rest / streams["Q01"]["duty"]["value"] == pytest.approx(0.2165, abs=0.002)


def test_allocation_follows_al2o3(streams, comps):
    """D-011: shares by the Al2O3 of the two products."""
    lca = _load("lca/lca.yaml")
    shares = lca["allocation"]["shares"]
    a = {p: streams[s]["flow"]["value"] * _al2o3(streams[s], comps) for p, s in (("PROD", "S11"), ("LIQ", "S15"))}
    total = sum(a.values())
    assert sum(shares.values()) == pytest.approx(1.0, abs=1e-9)
    for p in a:
        assert shares[p] == pytest.approx(a[p] / total, abs=2e-4)
    assert lca["allocation"].get("deviation")


def test_lci_links():
    maps = _load("lca/mappings.yaml")["exchanges"]
    assert maps["feed:ACF"]["dataset"]["path"] == "processes/sulfuric-acid-1/lca/dataset.yaml"
    assert maps["feed:ACL"]["dataset"]["path"] == "processes/sulfuric-acid-1/lca/dataset.yaml"
    assert "feed:HYD" not in maps
    flows = {f["key"]: f for f in _load("lca/lca.yaml")["flows"]}
    assert "not mapped" in flows["feed:HYD"]["missing"]


def test_manifest_and_registry():
    proc = _load("process.yaml")
    assert proc["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert proc["maturity"] == "concept"
    reg = yaml.safe_load((KIT / "chemicals" / "chemicals.yaml").read_text(encoding="utf-8"))
    by_slug = {c["slug"]: c for c in reg["chemicals"]}
    assert "aluminium-hydroxide" in by_slug
    grades = {g["slug"] for g in by_slug["aluminium-sulfate"]["grades"]}
    assert {"solid-17", "liquid-alum"} <= grades
    outs = {o["inventory_key"]: o["chemical"] for o in proc["chemistry"]["outputs"]}
    assert outs["product:PROD"] == "aluminium-sulfate/solid-17"
    assert outs["product:LIQ"] == "aluminium-sulfate/liquid-alum"
    assert "aluminium-sulfate-1" in (KIT / "REFERENCE.md").read_text(encoding="utf-8")
