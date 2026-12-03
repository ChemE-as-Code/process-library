"""ethanolamines-1 (#589): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core, the duties given by
scripts/balance.py) are read as YAML, and the statements the folder makes in DESIGN.md,
process.yaml and lca/ are checked against them:

- R101's selectivities reproduce US 5 545 757 A's split at 7.6 mol/mol and account for all the
  ethylene oxide converted; the reactor feed meets the ratio and the 87 wt% ammonia;
- the reactor effluent carries the patent's split, and the products meet the purities stated;
- every separator and the whole plant close their mass balance, and the only water losses are
  replaced by the make-up;
- DESIGN.md's duty table matches every energy stream, and the specific utilities stated in
  process.yaml follow from them;
- the LCI allocates MEA, DEA and TEA by mass, links the ammonia to ammonia-1 and the ethylene
  oxide to ethylene-oxide-1 (#670);
- the process is public with CC-BY-4.0 and requires cheme-as-code 1.13.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "ethanolamines-1"
MW = {"EO": 44.053, "NH3": 17.031, "H2O": 18.015, "MEA": 61.084, "DEA": 105.137, "TEA": 149.190}


def _load(rel: str) -> dict:
    return yaml.safe_load((PROCESS / rel).read_text(encoding="utf-8"))


def _flowsheet() -> dict:
    return _load("process/flowsheet.yaml")


def _streams() -> dict:
    return {s["id"]: s for s in _flowsheet()["streams"]}


def _kg(sid: str) -> dict[str, float]:
    st = _streams()[sid]["state"]["design"]
    x = st["composition"]["values"]
    flow = st["flow"]["value"]
    if st["composition"]["basis"] == "mole_fraction":
        mass = {c: x[c] * MW[c] for c in x}
        total = sum(mass.values())
        return {c: flow * m / total for c, m in mass.items()}
    return {c: flow * x[c] for c in x}


def _duty(sid: str) -> float:
    return _streams()[sid]["state"]["design"]["duty"]["value"]


def test_selectivities_reproduce_the_patent_split() -> None:
    node = next(s for s in _flowsheet()["steps"] if s["id"] == "R101")
    sel = node["selectivity"]["products"]
    assert node["selectivity"]["conversion"] == 1.0
    assert sel["MEA"] + 2 * sel["DEA"] + 3 * sel["TEA"] == pytest.approx(1.0, abs=1e-7)
    mass = {c: sel[c] * MW[c] for c in sel}
    total = sum(mass.values())
    assert [100 * mass[c] / total for c in ("MEA", "DEA", "TEA")] == pytest.approx([52.6, 33.9, 13.5], abs=0.01)


def test_reactor_feed_and_effluent() -> None:
    s4, s5, s6 = _kg("S4"), _kg("S5"), _kg("S6")
    assert s4["NH3"] / sum(s4.values()) == pytest.approx(0.87, abs=1e-4)
    assert (s5["NH3"] / MW["NH3"]) / (s5["EO"] / MW["EO"]) == pytest.approx(7.6, rel=1e-4)
    amines = s6["MEA"] + s6["DEA"] + s6["TEA"] - s5.get("MEA", 0.0)
    assert (s6["DEA"] / amines, s6["TEA"] / amines) == pytest.approx((0.339, 0.135), abs=5e-4)
    assert s6.get("EO", 0.0) == pytest.approx(0.0, abs=1e-6)


@pytest.mark.parametrize("sid, comp, purity", [("S16", "MEA", 99.68), ("S18", "DEA", 99.49), ("S20", "TEA", 99.24)])
def test_product_purities(sid: str, comp: str, purity: float) -> None:
    kg = _kg(sid)
    assert 100 * kg[comp] / sum(kg.values()) == pytest.approx(purity, abs=0.01)


def test_plant_mass_balance_and_water() -> None:
    flow = {sid: s["state"]["design"]["flow"]["value"] for sid, s in _streams().items() if s.get("kind") != "energy"}
    inputs = flow["S1"] + flow["S2"] + flow["S3"]
    outputs = flow["S8"] + flow["S16"] + flow["S18"] + flow["S20"] + flow["S21"]
    assert inputs == pytest.approx(outputs, rel=1e-4)
    water_out = sum(_kg(s).get("H2O", 0.0) for s in ("S8", "S16", "S18", "S20", "S21"))
    assert flow["S3"] == pytest.approx(water_out, rel=0.01)


def test_design_table_matches_energy_streams() -> None:
    text = (PROCESS / "DESIGN.md").read_text(encoding="utf-8")
    rows = dict(re.findall(r"^\| ([QP]\d+) \| ([\d.]+) \|", text, re.M))
    energy = [s["id"] for s in _flowsheet()["streams"] if s.get("kind") == "energy"]
    assert sorted(rows) == sorted(energy)
    for sid in energy:
        assert float(rows[sid]) == pytest.approx(_duty(sid), abs=0.05), sid


def test_specific_utilities_stated() -> None:
    product = sum(_streams()[s]["state"]["design"]["flow"]["value"] for s in ("S16", "S18", "S20"))
    mps = sum(_duty(q) for q in ("Q2", "Q4", "Q5")) / product
    hps = sum(_duty(q) for q in ("Q7", "Q9", "Q11")) / product
    cw = sum(_duty(q) for q in ("Q1", "Q3", "Q6", "Q8", "Q10", "Q12")) / product
    power = sum(_duty(p) for p in ("P1", "P2", "P3", "P4")) / product
    assert (round(mps, 2), round(hps, 2), round(cw, 2), round(power, 3)) == (0.80, 0.34, 1.81, 0.073)
    eo = _streams()["S2"]["state"]["design"]["flow"]["value"] / product
    nh3 = _streams()["S1"]["state"]["design"]["flow"]["value"] / product
    assert (round(eo, 3), round(nh3, 3)) == (0.785, 0.218)


def test_lci_allocation_and_links() -> None:
    lca = _load("lca/lca.yaml")
    assert lca["allocation"]["method"] == "mass"
    assert lca["allocation"]["coproducts"] == ["MEAP", "DEAP", "TEAP"]
    assert lca["allocation"]["deviation"]
    mappings = _load("lca/mappings.yaml")["exchanges"]
    assert mappings["feed:NH3F"]["dataset"]["path"] == "processes/ammonia-1/lca/dataset.yaml"
    assert mappings["feed:EOF"]["dataset"] == {"path": "processes/ethylene-oxide-1/lca/dataset.yaml", "product": "product:EOP"}
    keys = {f["key"] for f in lca["flows"]}
    assert {"feed:EOF", "feed:NH3F", "feed:MPS", "feed:HPS", "feed:POWER", "product:CW"} <= keys


def test_public_and_core_pin() -> None:
    manifest = _load("process.yaml")
    assert manifest["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert _load("plant.yaml")["requires"] == "cheme-as-code>=1.13"
