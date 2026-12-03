"""propylene-glycol-1 (coverage rank 152): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core, the duties and temperatures
given by scripts/balance.py) are read as YAML, and the statements the folder makes in DESIGN.md,
README.md, process.yaml and lca/ are checked against them:

- R101's selectivities keep the propylene oxide balance (complete conversion) and give the
  stated glycol split; the reactor feed holds 15 mol water per mol propylene oxide;
- the design specification for 80 kt/a holds, the products meet the purities stated, and the
  plant closes its mass balance;
- DESIGN.md's duty table matches every energy stream, and the specific consumptions stated in
  process.yaml and README.md follow from the streams;
- the LCI allocates MPG, DPG and TPG by mass, links the propylene oxide to propylene-oxide-1,
  and makes the steam's range visible in the dataset's system boundary;
- the registries, coverage and benchmarks name the entry; it is public with CC-BY-4.0 and
  requires cheme-as-code 1.13.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "propylene-glycol-1"
MW = {"PO": 58.079, "H2O": 18.015, "PG": 76.094, "DPG": 134.175, "TPG": 192.255}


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


def _kg(state: dict) -> dict[str, float]:
    comp = state["composition"]
    x = {c: v for c, v in comp["values"].items() if v > 0}
    flow = state["flow"]["value"]
    if comp["basis"] == "mole_fraction":
        total = sum(v * MW[c] for c, v in x.items())
        return {c: flow * v * MW[c] / total for c, v in x.items()}
    return {c: flow * v for c, v in x.items()}


def _kmol(state: dict) -> dict[str, float]:
    return {c: v / MW[c] for c, v in _kg(state).items()}


def _w(state: dict, c: str) -> float:
    kg = _kg(state)
    return kg.get(c, 0.0) / sum(kg.values())


def _duty(streams, sid: str) -> float:
    return streams[sid]["duty"]["value"]


def test_selectivities_close_the_oxide_balance(sheet):
    """D-004: complete conversion; each glycol counts its oxide units."""
    r101 = next(s for s in sheet["steps"] if s["id"] == "R101")["selectivity"]
    assert r101["conversion"] == 1.0
    p = r101["products"]
    assert p["PG"] + 2 * p["DPG"] + 3 * p["TPG"] == pytest.approx(1.0, abs=1e-6)
    assert p["PG"] == pytest.approx(0.8926, abs=1e-4)


def test_reactor_feed_and_effluent(streams):
    """D-003, D-004: 15 mol/mol; the stated glycol split of the effluent (90.5/9.0/0.5 wt%)."""
    n4 = _kmol(streams["S4"])
    assert n4["H2O"] / n4["PO"] == pytest.approx(15.0, rel=1e-4)
    kg7 = _kg(streams["S7"])
    assert "PO" not in kg7 or kg7["PO"] < 1e-6
    glycols = kg7["PG"] + kg7["DPG"] + kg7["TPG"]
    assert kg7["DPG"] / glycols == pytest.approx(0.090, abs=0.002)
    assert kg7["TPG"] / glycols == pytest.approx(0.005, abs=0.001)
    assert streams["S7"]["temperature"]["value"] == pytest.approx(490.6, abs=0.5)


def test_rate_purities_and_mass_balance(streams):
    """D-002, D-006: 80 kt/a; MPG 99.85 wt%; the plant closes."""
    assert streams["S16"]["flow"]["value"] * 8000 / 1000 == pytest.approx(80000, rel=1e-4)
    assert _w(streams["S16"], "PG") == pytest.approx(0.9985, abs=2e-4)
    assert _w(streams["S19"], "DPG") == pytest.approx(0.995, abs=0.002)
    assert _w(streams["S22"], "TPG") == pytest.approx(0.98, abs=0.01)
    ins = streams["S1"]["flow"]["value"] + streams["S2"]["flow"]["value"]
    outs = sum(streams[s]["flow"]["value"] for s in ("S13", "S16", "S19", "S21", "S22"))
    assert ins == pytest.approx(outs, rel=1e-4)


def test_design_table_matches_energy_streams(streams):
    """DESIGN.md D-008 lists every duty as in the flowsheet."""
    design = _text("DESIGN.md")
    for sid in ("Q1", "Q2", "Q3", "Q4", "Q6", "Q8", "Q11", "Q14", "P1", "P2"):
        assert f"{_duty(streams, sid):.1f}" in design, sid


def test_specific_consumptions_as_stated(streams):
    """process.yaml and README.md: the per-kg figures follow from the streams."""
    p = streams["S16"]["flow"]["value"]
    assert streams["S1"]["flow"]["value"] / p == pytest.approx(0.854, abs=5e-4)
    assert streams["S2"]["flow"]["value"] / p == pytest.approx(0.270, abs=5e-4)
    assert streams["S19"]["flow"]["value"] / p == pytest.approx(0.100, abs=5e-4)
    steam = sum(_duty(streams, q) for q in ("Q1", "Q2", "Q4", "Q6", "Q9", "Q12")) / p
    assert steam == pytest.approx(1.241, abs=5e-4)
    cooling = sum(_duty(streams, q) for q in ("Q3", "Q5", "Q7", "Q8", "Q10", "Q11", "Q13", "Q14")) / p
    assert cooling == pytest.approx(1.603, abs=5e-4)
    assert (_duty(streams, "P1") + _duty(streams, "P2")) / p == pytest.approx(0.0201, abs=5e-5)
    for text in (_text("process.yaml"), _text("README.md")):
        assert "0.854 kg" in text and "1.241 kWh" in text


def test_evaporator_steam_on_the_steam_latent_heat(streams):
    """D-005 (review of #679): steam = water evaporated / economy 3.2, at MP steam's condensing heat."""
    kg7, kg9 = _kg(streams["S7"]), _kg(streams["S9"])
    water = kg7["H2O"] - kg9["H2O"]
    gross = water / 3.2 * 1946.4 / 3600.0
    assert _duty(streams, "Q2") == pytest.approx(gross - 2904.6, abs=2.0)


def test_lci_allocation_links_and_steam_gap():
    """D-010 to D-012: mass allocation recorded with its deviation, the PO link, the steam's range visible."""
    lca = _load("lca/lca.yaml")
    assert lca["allocation"]["method"] == "mass"
    assert lca["allocation"]["coproducts"] == ["MPGP", "DPGP", "TPGP"]
    assert "WBCSD" in lca["allocation"]["deviation"]
    excluded = " ".join(lca["dataset"]["system_boundary"]["excluded"])
    assert "steam economy" in excluded and "ANL/ESD-14/9" in excluded
    maps = _load("lca/mappings.yaml")["exchanges"]
    assert maps["feed:POF"]["dataset"]["path"] == "processes/propylene-oxide-1/lca/dataset.yaml"
    assert maps["feed:POF"]["dataset"]["product"] == "product:POP"
    for key in ("product:DPGP", "product:TPGP"):
        assert key not in maps  # co-products, never linked to a supply (ADR 0042)
    dataset = (PROCESS / "lca" / "dataset.yaml").read_text(encoding="utf-8")
    assert "propylene-glycol-by-non-catalytic-hydration-of-propylene-oxide-80-kt-a-mpg" in dataset


def test_registries_coverage_and_benchmarks():
    chems = {c["slug"] for c in yaml.safe_load((KIT / "chemicals" / "chemicals.yaml").read_text(encoding="utf-8"))["chemicals"]}
    assert {"propylene-glycol", "dipropylene-glycol", "tripropylene-glycol"} <= chems
    cov = yaml.safe_load((KIT / "coverage.yaml").read_text(encoding="utf-8"))["entries"]
    entry = next(e for e in cov if e["id"] == "propylene-glycol")
    assert entry["rank"] == 152 and entry["covered_by"][0]["process"] == "propylene-glycol-1"
    po = next(e for e in cov if e["id"] == "propylene-oxide")
    assert "propylene-glycol" in po["feeds"]
    bench = (KIT / "benchmarks" / "oxygenates.yaml").read_text(encoding="utf-8")
    assert "process: propylene-glycol-1" in bench
    assert "propylene-glycol-1" in (KIT / "REFERENCE.md").read_text(encoding="utf-8")


def test_public_and_core_pin():
    proc = _load("process.yaml")
    assert proc["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert re.search(r"requires: cheme-as-code>=1\.13", (PROCESS / "plant.yaml").read_text(encoding="utf-8"))
