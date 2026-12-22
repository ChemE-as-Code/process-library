"""propylene-oxide-1 (#604): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core, the duties given by core's
conversion steps or by scripts/balance.py) are read as YAML, and the statements the folder makes
in DESIGN.md, README.md, process.yaml and lca/ are checked against them:

- the reactor reproduces US 6,878,836 B2 Example 4 (95.8 % H2O2 conversion, 90 % selectivity,
  the by-products' ratios to the propylene oxide);
- the design specifications hold (100 kt/a, 1.85 mol propylene per mol H2O2 and 57 wt% methanol
  at the reactor, 15 wt% water in C-102's bottoms, 8 mol% oxygen in both vents);
- the specific consumptions stated in process.yaml and README.md follow from the streams, with
  the two-pressure methanol column heat integration of D-011 (#1896);
  DESIGN.md's duty table matches every energy stream;
- the LCI links the feeds to their library producers and the chlorohydrin Tier 0 dataset is gone;
- the process is public with CC-BY-4.0 and requires cheme-as-code 1.13.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "propylene-oxide-1"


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


def _kg(state: dict, comps) -> dict[str, float]:
    return {c: v * comps[c]["molar_mass"] for c, v in _kmol(state, comps).items()}


def _w(state: dict, comps, c: str) -> float:
    kg = _kg(state, comps)
    return kg.get(c, 0.0) / sum(kg.values())


def _x(state: dict, comps, c: str) -> float:
    n = _kmol(state, comps)
    return n.get(c, 0.0) / sum(n.values())


def _duty(streams, sid: str) -> float:
    return streams[sid]["duty"]["value"]


def test_the_reactor_reproduces_example_4(streams, comps):
    """D-004: 95.8 % conversion, 90 % to PO, MP 2.1 and PG 0.9 mol% of the PO formed."""
    n6, n7 = _kmol(streams["S6"], comps), _kmol(streams["S7"], comps)
    converted = n6["H2O2"] - n7["H2O2"]
    po_formed = n7["PO"] - n6.get("PO", 0.0)
    assert converted / n6["H2O2"] == pytest.approx(0.958, abs=1e-4)
    assert po_formed / converted == pytest.approx(0.90, abs=1e-4)
    assert n7["MP"] / po_formed == pytest.approx(0.021, abs=1e-4)
    assert n7["PG"] / po_formed == pytest.approx(0.009, abs=1e-4)


def test_the_design_specifications_hold(streams, comps):
    """D-002, D-005 to D-007."""
    assert streams["S14"]["flow"]["value"] * 8000 / 1000 == pytest.approx(100000, rel=1e-4)
    n6 = _kmol(streams["S6"], comps)
    assert n6["C3"] / n6["H2O2"] == pytest.approx(1.85, rel=1e-4)
    assert _w(streams["S6"], comps, "MEOH") == pytest.approx(0.57, abs=1e-5)
    assert _w(streams["S15"], comps, "H2O") == pytest.approx(0.15, abs=1e-5)
    assert _x(streams["S22"], comps, "O2") == pytest.approx(0.08, abs=1e-5)
    assert _x(streams["S18"], comps, "O2") == pytest.approx(0.08, abs=1e-5)
    # the product as stated: 99.985 wt% PO, about 50 ppm methanol and 100 ppm water
    assert _w(streams["S14"], comps, "PO") == pytest.approx(0.99985, abs=2e-5)
    assert _w(streams["S14"], comps, "MEOH") < 1.0e-4
    # the methanol recycle about 97 wt% (US 6,878,836 B2: preferably 97 wt%)
    assert _w(streams["S5"], comps, "MEOH") == pytest.approx(0.97, abs=0.005)


def test_specific_consumptions_as_stated(streams, sheet):
    """process.yaml and README.md: the per-kg figures follow from the streams."""
    p = streams["S14"]["flow"]["value"]
    f = {s: streams[s]["flow"]["value"] / p for s in ("S1", "S2", "S3", "S12", "S24", "S23")}
    assert f["S1"] == pytest.approx(0.750, abs=5e-4)
    assert f["S2"] == pytest.approx(1.358, abs=5e-4)
    assert f["S3"] == pytest.approx(0.0196, abs=5e-5)
    assert f["S12"] == pytest.approx(0.272, abs=5e-4)
    assert f["S24"] == pytest.approx(1.360, abs=5e-4)
    assert f["S23"] == pytest.approx(0.397, abs=5e-4)
    assert (streams["S25"]["flow"]["value"] + streams["S26"]["flow"]["value"]) / p == pytest.approx(0.357, abs=5e-4)
    # D-011 (#1896): MP steam on C-301B only; C-101 and C-102 reboiled by C-301A's top vapour
    ends = {s["id"]: s["from"] for s in sheet["streams"] if s.get("kind") == "energy"}
    assert ends["Q2"] == "C301.td1" and ends["Q5"] == "C301.td2" and ends["Q9"] == "MPS.c301"
    assert not any(e.startswith("LPS.") for e in ends.values())
    assert _duty(streams, "Q9") / p == pytest.approx(1.768, abs=5e-4)
    cw = sum(_duty(streams, q) for q in ("Q1", "Q3", "Q4", "Q6", "Q7", "Q8", "Q10", "Q11", "Q12", "Q17")) / p
    assert cw == pytest.approx(2.98, abs=5e-3)
    assert (_duty(streams, "Q15") + _duty(streams, "Q16")) / p == pytest.approx(0.0169, abs=5e-5)
    power = sum(_duty(streams, q) for q in ("P1", "P2", "P3")) / p
    assert power == pytest.approx(0.0804, abs=5e-5)
    for text in ("0.750 kg", "1.358 kg", "1.768 kWh", "0.0804 kWh"):
        assert text in _text("process.yaml") or text.replace(" kg", " kg/kg") in _text("process.yaml"), text
        assert text in _text("README.md"), text


def test_design_duty_table_matches_the_flowsheet(streams):
    """D-008's table lists every energy stream with the flowsheet's value."""
    design = (PROCESS / "DESIGN.md").read_text(encoding="utf-8")
    table = dict(re.findall(r"^\| ([QP]\d+) \| ([0-9.]+) \|", design, flags=re.M))
    energy = {k for k, v in streams.items() if "duty" in v}
    assert set(table) == energy
    for sid, value in table.items():
        assert float(value) == pytest.approx(_duty(streams, sid), abs=0.06), sid


def test_the_lci_links_the_library_producers():
    """D-010: propylene, H2O2, methanol and nitrogen linked; the chlorohydrin dataset is gone."""
    links = _load("lca/mappings.yaml")["exchanges"]
    assert links["feed:PRF"]["dataset"] == {"path": "processes/propylene-pdh-1/lca/dataset.yaml",
                                            "product": "product:propylene"}
    assert links["feed:HPF"]["dataset"] == {"path": "processes/hydrogen-peroxide-1/lca/dataset.yaml", "product": "product:PROD"}
    assert links["feed:MEF"]["dataset"] == {"path": "processes/methanol-1/lca/dataset.yaml", "product": "product:MEOH"}
    assert links["feed:NIT"]["dataset"] == {"path": "processes/asu-1/lca/dataset.yaml", "product": "product:GANP"}
    for key, link in links.items():
        if "dataset" in link:
            assert (KIT / link["dataset"]["path"]).exists(), key
    assert not (PROCESS / "lca" / "datasets").exists()
    dataset = _load("lca/dataset.yaml")
    assert any(e["key"] == "product:POP" for e in dataset["exchanges"])


def test_requires_core_1_13_and_is_public():
    assert _load("plant.yaml")["requires"] == "cheme-as-code>=1.13"
    assert _load("process.yaml")["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert "Needs cheme-as-code 1.13.0" in _text("README.md")
