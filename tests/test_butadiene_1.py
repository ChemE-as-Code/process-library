"""butadiene-1 (#615): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core, the duties given by
scripts/balance.py) are read as YAML, and the statements the folder makes in DESIGN.md,
README.md, process.yaml, lca/ and benchmarks/ are checked against them:

- the crude C4 is US EPA (1996)'s typical cut and the design specifications hold (100 kt/a,
  10 kg of solvent per kg of feed, 8.3 wt% water, 100 mg/kg TBC, 20 mol% vinylacetylene);
- the products meet the sourced compositions (raffinate 0.30 wt% butadiene, the product's
  specification, the propyne off-gas, 25 wt% butadiene in the bottoms) and the recovery is as
  stated;
- the specific consumptions in process.yaml and README.md follow from the streams; DESIGN.md's
  duty table matches every energy stream;
- the LCI allocates by mass among five products, links the crude C4 to ethylene-1, the Tier 1
  dataset is gone and both raffinate consumers link the new dataset;
- the process is public with CC-BY-4.0 and requires cheme-as-code 1.13.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "butadiene-1"


def _load(rel: str) -> dict:
    return yaml.safe_load((PROCESS / rel).read_text(encoding="utf-8"))


def _text(rel: str) -> str:
    return " ".join((PROCESS / rel).read_text(encoding="utf-8").split())


@pytest.fixture(scope="module")
def comps() -> dict[str, dict]:
    return {c["id"]: c for c in _load("process/materials.yaml")["components"]}


@pytest.fixture(scope="module")
def streams() -> dict[str, dict]:
    return {s["id"]: s["state"]["design"] for s in _load("process/flowsheet.yaml")["streams"] if "state" in s}


def _kg(state: dict, comps) -> dict[str, float]:
    comp = state["composition"]
    x = {c: v for c, v in comp["values"].items() if v > 0}
    flow = state["flow"]["value"]
    if comp["basis"] == "mole_fraction":
        total = sum(x[c] * comps[c]["molar_mass"] for c in x)
        return {c: flow * v * comps[c]["molar_mass"] / total for c, v in x.items()}
    return {c: flow * v for c, v in x.items()}


def _w(state, comps, c: str) -> float:
    kg = _kg(state, comps)
    return kg.get(c, 0.0) / sum(kg.values())


def _x(state, comps, c: str) -> float:
    kg = _kg(state, comps)
    n = {k: v / comps[k]["molar_mass"] for k, v in kg.items()}
    return n.get(c, 0.0) / sum(n.values())


def _duty(streams, sid: str) -> float:
    return streams[sid]["duty"]["value"]


def test_the_feed_is_epas_typical_cut(streams):
    """D-003: US EPA (1996), Table 4-3, 39.30 wt% butadiene, summing to 1."""
    values = streams["S1"]["composition"]["values"]
    assert values["BD"] == pytest.approx(0.393)
    assert values["MA"] == pytest.approx(0.0065)
    assert sum(values.values()) == pytest.approx(1.0, abs=1e-9)


def test_the_design_specifications_hold(streams, comps):
    product = streams["S29"]["flow"]["value"]
    assert product * 8000 / 1000 == pytest.approx(100000, rel=1e-4)
    assert streams["S22"]["flow"]["value"] / streams["S1"]["flow"]["value"] == pytest.approx(10.0, rel=1e-4)
    assert _w(streams["S22"], comps, "H2O") == pytest.approx(0.083, abs=1e-5)
    assert _w(streams["S29"], comps, "TBC") == pytest.approx(1e-4, rel=1e-3)
    assert _x(streams["S14"], comps, "VA") == pytest.approx(0.20, abs=1e-4)
    # the acetylenes in the diluted stream stay below 30 mol% (US 7 393 992 B2)
    assert _x(streams["S14"], comps, "VA") + _x(streams["S14"], comps, "EA") < 0.30


def test_the_products_carry_the_sourced_compositions(streams, comps):
    """D-004, D-006, D-007."""
    assert _w(streams["S3"], comps, "BD") == pytest.approx(0.0030, abs=5e-5)
    assert _w(streams["S7"], comps, "H2O") == pytest.approx(405e-6, abs=5e-6)
    assert streams["S10"]["flow"]["value"] / streams["S22"]["flow"]["value"] == pytest.approx(0.1004, abs=5e-4)
    side = _kg(streams["S11"], comps)
    assert side["BD"] / (side["VA"] + side["EA"]) == pytest.approx(0.6, abs=0.005)
    top = _kg(streams["S25"], comps)
    assert top["MA"] / (top["MA"] + top["BD"]) == pytest.approx(0.35, abs=0.002)
    assert _x(streams["S25"], comps, "MA") < 0.50
    assert _w(streams["S30"], comps, "BD") == pytest.approx(0.25, abs=0.002)
    p = _kg(streams["S29"], comps)
    total = sum(p.values())
    assert p["BD"] / total >= 0.996
    assert p.get("MA", 0) / total < 10e-6
    assert p.get("BD12", 0) / total < 50e-6
    assert (p.get("VA", 0) + p.get("EA", 0)) / total < 5e-6


def test_recovery_and_specific_flows_as_stated(streams, comps):
    product = streams["S29"]["flow"]["value"]
    feed_bd = _kg(streams["S1"], comps)["BD"]
    assert _kg(streams["S29"], comps)["BD"] / feed_bd == pytest.approx(0.960, abs=5e-4)
    assert streams["S1"]["flow"]["value"] / product == pytest.approx(2.647, abs=5e-4)
    assert streams["S4"]["flow"]["value"] / product == pytest.approx(1.575, abs=5e-4)
    residues = sum(streams[s]["flow"]["value"] for s in ("S14", "S25", "S30")) / product
    assert residues == pytest.approx(0.0725, abs=5e-5)
    mp = _duty(streams, "Q4") / product
    lp = (_duty(streams, "Q3") + _duty(streams, "Q8")) / product
    assert mp == pytest.approx(0.906, abs=5e-4)
    assert lp == pytest.approx(0.243, abs=5e-4)
    assert (mp + lp) * 3.6 == pytest.approx(4.14, abs=5e-3)
    power = sum(_duty(streams, p) for p in ("P1", "P2", "P3")) / product
    assert power * 1000 == pytest.approx(76.4, abs=0.05)
    cw = sum(_duty(streams, q) for q in ("Q1", "Q2", "Q5", "Q6", "Q7", "Q9", "Q10")) / product
    assert cw == pytest.approx(1.195, abs=5e-4)
    for text in ("2.647 t", "1.575 t", "4.14 GJ", "76.4 kWh", "96.0 %"):
        assert text in _text("README.md"), text
        assert text in _text("process.yaml"), text


def test_design_duty_table_matches_the_flowsheet(streams):
    """D-008's table lists every energy stream with the flowsheet's value."""
    design = (PROCESS / "DESIGN.md").read_text(encoding="utf-8")
    table = dict(re.findall(r"^\| ((?:QX|Q|P)\d+) \| ([0-9.]+) \|", design, flags=re.M))
    energy = {k for k, v in streams.items() if "duty" in v}
    assert set(table) == energy
    for sid, value in table.items():
        assert float(value) == pytest.approx(_duty(streams, sid), abs=0.06), sid


def test_the_lci_allocates_by_mass_and_links():
    lca = _load("lca/lca.yaml")
    assert lca["allocation"]["coproducts"] == ["BDP", "RAF1", "C4AC", "C3L", "HVY"]
    assert "method" not in lca["allocation"]
    mappings = _load("lca/mappings.yaml")["exchanges"]
    assert mappings["feed:CC4"]["dataset"] == {"path": "processes/ethylene-1/lca/dataset.yaml", "product": "product:CRUDEC4"}
    # no co-product is linked (ADR 0042)
    assert not any(key.startswith("product:") for key in mappings)
    assert not (PROCESS / "lca" / "datasets").exists()
    keys = {e["key"] for e in _load("lca/dataset.yaml")["exchanges"]}
    assert {"product:BDP", "product:RAF1", "feed:CC4"} <= keys


@pytest.mark.parametrize("consumer", ["mtbe-1", "tert-butanol-1"])
def test_the_raffinate_consumers_link_this_dataset(consumer):
    mappings = yaml.safe_load((KIT / "processes" / consumer / "lca" / "mappings.yaml").read_text(encoding="utf-8"))
    assert mappings["exchanges"]["feed:IBC"]["dataset"] == {"path": "processes/butadiene-1/lca/dataset.yaml",
                                                           "product": "product:RAF1"}


def test_requires_core_1_13_and_is_public():
    assert _load("plant.yaml")["requires"] == "cheme-as-code>=1.13"
    assert _load("process.yaml")["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert "Needs cheme-as-code 1.13.0" in _text("README.md")
