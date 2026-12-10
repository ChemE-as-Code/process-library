"""ethylamines-1 (#1434): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core, the duties given by
scripts/balance.py) are read as YAML, and the statements the folder makes in DESIGN.md,
process.yaml and lca/ are checked against them:

- R101's selectivities follow from US 4,314,084 A's Table I row 4/1/1 and account for all the
  ethanol converted; the reactor feed meets the 4/1/1 ratio of the design specifications;
- the products meet the purities stated, and the plant closes its mass and element balances;
- the specific feeds and utilities stated in process.yaml follow from the streams;
- the LCI allocates MEA, DEA and TEA by mass and links ethanol, ammonia and hydrogen to their
  library producers;
- the process is public with CC-BY-4.0 and requires cheme-as-code 1.14.
"""

from __future__ import annotations

from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "ethylamines-1"
MW = {"ETOH": 46.069, "NH3": 17.031, "H2": 2.016, "CH4": 16.043, "MEA": 45.085, "DEA": 73.139,
      "TEA": 101.193, "H2O": 18.015}
ATOMS = {"ETOH": {"C": 2, "H": 6, "O": 1}, "NH3": {"N": 1, "H": 3}, "H2": {"H": 2},
         "CH4": {"C": 1, "H": 4}, "MEA": {"C": 2, "H": 7, "N": 1}, "DEA": {"C": 4, "H": 11, "N": 1},
         "TEA": {"C": 6, "H": 15, "N": 1}, "H2O": {"H": 2, "O": 1}}
FEEDS = ("S1", "S2", "S7", "S26")
OUTS = ("S20", "S21", "S23", "S25", "S27")


def _load(rel: str) -> dict:
    return yaml.safe_load((PROCESS / rel).read_text(encoding="utf-8"))


def _flowsheet() -> dict:
    return _load("process/flowsheet.yaml")


def _streams() -> dict:
    return {s["id"]: s for s in _flowsheet()["streams"]}


def _kmol(sid: str) -> dict[str, float]:
    st = _streams()[sid]["state"]["design"]
    x = st["composition"]["values"]
    flow = st["flow"]["value"]
    if st["composition"]["basis"] == "mole_fraction":
        total = flow / sum(x[c] * MW[c] for c in x)
        return {c: total * x[c] for c in x}
    return {c: flow * x[c] / MW[c] for c in x}


def _kg(sid: str) -> float:
    return _streams()[sid]["state"]["design"]["flow"]["value"]


def _duty(sid: str) -> float:
    return _streams()[sid]["state"]["design"]["duty"]["value"]


def test_selectivities_follow_the_patent_row() -> None:
    node = next(s for s in _flowsheet()["steps"] if s["id"] == "R101")
    sel = node["selectivity"]["products"]
    assert node["selectivity"]["conversion"] == pytest.approx(0.9598)
    assert sel["MEA"] + 2 * sel["DEA"] + 3 * sel["TEA"] + sel["CH4"] / 2 == pytest.approx(1.0, abs=1e-6)
    amines = sel["MEA"] + sel["DEA"] + sel["TEA"]
    shares = [100 * sel[c] / amines for c in ("MEA", "DEA", "TEA")]
    assert shares == pytest.approx([52.43 / 99.76 * 100, 40.47 / 99.76 * 100, 6.86 / 99.76 * 100], abs=0.01)
    assert sel["CH4"] == pytest.approx(2 * 0.0267)


def test_reactor_feed_ratio() -> None:
    s10 = _kmol("S10")
    assert s10["NH3"] / s10["ETOH"] == pytest.approx(4.0, rel=1e-4)
    assert s10["H2"] / s10["ETOH"] == pytest.approx(1.0, rel=1e-4)


@pytest.mark.parametrize("sid, comp, purity", [("S20", "MEA", 99.91), ("S21", "DEA", 99.87), ("S23", "TEA", 99.95)])
def test_product_purities(sid: str, comp: str, purity: float) -> None:
    n = _kmol(sid)
    mass = {c: v * MW[c] for c, v in n.items()}
    assert 100 * mass[comp] / sum(mass.values()) == pytest.approx(purity, abs=0.01)


def test_plant_mass_and_element_balance() -> None:
    assert sum(_kg(s) for s in FEEDS) == pytest.approx(sum(_kg(s) for s in OUTS), rel=1e-5)
    for element in ("C", "H", "N", "O"):
        inflow = sum(v * ATOMS[c].get(element, 0) for s in FEEDS for c, v in _kmol(s).items())
        outflow = sum(v * ATOMS[c].get(element, 0) for s in OUTS for c, v in _kmol(s).items())
        assert inflow == pytest.approx(outflow, rel=1e-5), element


def test_stated_specific_values() -> None:
    product = sum(_kg(s) for s in ("S20", "S21", "S23"))
    assert _kg("S1") / product == pytest.approx(1.211, abs=0.001)
    assert _kg("S2") / product == pytest.approx(0.283, abs=0.001)
    mps = _duty("Q2") + _duty("Q4")
    lps = sum(_duty(q) for q in ("Q6", "Q8", "Q10", "Q12"))
    cw = sum(_duty(q) for q in ("Q3", "Q5", "Q7", "Q9", "Q11", "Q13"))
    power = sum(_duty(p) for p in ("P1", "P2", "P3"))
    assert (mps / product, lps / product, cw / product) == pytest.approx((1.31, 0.54, 2.05), abs=0.006)
    assert power / product == pytest.approx(0.032, abs=0.0006)


def test_lci_allocation_and_links() -> None:
    lca = _load("lca/lca.yaml")
    assert lca["allocation"]["method"] == "mass"
    assert set(lca["allocation"]["coproducts"]) == {"MEAP", "DEAP", "TEAP"}
    links = _load("lca/mappings.yaml")["exchanges"]
    assert links["feed:ETOHF"]["dataset"]["path"] == "processes/ethanol-1/lca/dataset.yaml"
    assert links["feed:NH3F"]["dataset"]["path"] == "processes/ammonia-1/lca/dataset.yaml"
    assert links["feed:H2F"]["dataset"]["path"] == "processes/hydrogen-1/lca/dataset.yaml"


def test_public_and_core_pin() -> None:
    manifest = _load("process.yaml")
    assert manifest["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert manifest["maturity"] == "concept"
    assert manifest["validation"]["status"] == "unreviewed"
    assert "cheme-as-code>=1.14" in (PROCESS / "plant.yaml").read_text(encoding="utf-8")
