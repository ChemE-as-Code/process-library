"""ethyleneamines-1 (#1435): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core, the temperatures and duties
given by scripts/balance.py) are read as YAML, and the statements the folder makes in DESIGN.md,
process.yaml and lca/ are checked against them:

- R101's selectivities reproduce US 5 750 790 A's Example 41 split and account for all the MEA
  converted; the reactor feed meets the ammonia ratio and the hydrogen fraction;
- the products meet the purities stated, and the whole plant closes its mass and element balance;
- DESIGN.md's duty table matches the energy streams, and the specific utilities stated in
  process.yaml follow from them;
- the LCI allocates the five amines by mass and links MEA, ammonia and hydrogen to the library;
- the process is public with CC-BY-4.0 and requires cheme-as-code 1.14.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "ethyleneamines-1"
SPLIT = {"EDA": 70.86, "PIP": 5.73, "DETA": 10.50, "AEEA": 9.61, "AEP": 0.68, "HEP": 0.28, "TETA": 2.33}
MEA_PER = {"EDA": 1, "PIP": 2, "DETA": 2, "AEEA": 2, "AEP": 3, "HEP": 3, "TETA": 3}
PRODUCTS = ("S27", "S29", "S33", "S35", "S36")


def _load(rel: str) -> dict:
    return yaml.safe_load((PROCESS / rel).read_text(encoding="utf-8"))


def _materials() -> dict:
    return {c["id"]: c for c in _load("process/materials.yaml")["components"]}


def _streams() -> dict:
    return {s["id"]: s for s in _load("process/flowsheet.yaml")["streams"]}


def _kg(sid: str) -> dict[str, float]:
    mw = {c: m["molar_mass"] for c, m in _materials().items()}
    st = _streams()[sid]["state"]["design"]
    x = st["composition"]["values"]
    flow = st["flow"]["value"]
    if st["composition"]["basis"] == "mole_fraction":
        mass = {c: x[c] * mw[c] for c in x}
        total = sum(mass.values())
        return {c: flow * m / total for c, m in mass.items()}
    return {c: flow * x[c] for c in x}


def _flow(sid: str) -> float:
    return _streams()[sid]["state"]["design"]["flow"]["value"]


def _duty(sid: str) -> float:
    return _streams()[sid]["state"]["design"]["duty"]["value"]


def test_selectivities_reproduce_the_patent_split() -> None:
    node = next(s for s in _load("process/flowsheet.yaml")["steps"] if s["id"] == "R101")
    sel = node["selectivity"]["products"]
    assert node["selectivity"]["conversion"] == 0.4408
    assert sum(sel[c] * MEA_PER[c] for c in sel) == pytest.approx(1.0, abs=1e-10)
    mw = {c: m["molar_mass"] for c, m in _materials().items()}
    mass = {c: sel[c] * mw[c] for c in sel}
    total = sum(mass.values())
    for c, wt in SPLIT.items():
        assert 100 * mass[c] / total == pytest.approx(wt * 100 / sum(SPLIT.values()), abs=0.005), c


def test_reactor_feed() -> None:
    mw = {c: m["molar_mass"] for c, m in _materials().items()}
    s10 = _kg("S10")
    n = {c: v / mw[c] for c, v in s10.items()}
    assert n["NH3"] / n["MEA"] == pytest.approx(10.0, rel=1e-4)
    assert n["H2"] / sum(n.values()) == pytest.approx(0.04, rel=1e-3)
    s11 = _kg("S11")
    assert 1 - s11["MEA"] / s10["MEA"] == pytest.approx(0.4408, abs=1e-4)


@pytest.mark.parametrize("sid, comp, purity", [("S27", "EDA", 99.75), ("S29", "PIP", 98.91), ("S33", "DETA", 98.43), ("S35", "AEEA", 92.65), ("S36", "TETA", 84.01)])
def test_product_purities(sid: str, comp: str, purity: float) -> None:
    kg = _kg(sid)
    assert 100 * kg[comp] / sum(kg.values()) == pytest.approx(purity, abs=0.01)


def test_plant_mass_and_element_balance() -> None:
    ins, outs = ("S1", "S2", "S3"), ("S15", "S25") + PRODUCTS
    assert sum(_flow(s) for s in ins) == pytest.approx(sum(_flow(s) for s in outs), rel=1e-4)
    mats = _materials()

    def element(sids, el):
        total = 0.0
        for s in sids:
            for c, kg in _kg(s).items():
                atoms = dict(re.findall(r"([A-Z][a-z]?)(\d*)", mats[c]["formula"]))
                k = atoms.get(el)
                if k is not None:
                    total += kg / mats[c]["molar_mass"] * int(k or 1)
        return total

    for el in ("C", "H", "N", "O"):
        assert element(ins, el) == pytest.approx(element(outs, el), rel=2e-4), el


def test_design_table_matches_energy_streams() -> None:
    text = (PROCESS / "DESIGN.md").read_text(encoding="utf-8")
    stated: dict[str, float] = {}
    for ids, values in re.findall(r"^\| ((?:[QP]\d+)(?: / [QP]\d+)?) \| ([\d ]+(?: / [\d ]+)?) \|", text, re.M):
        for sid, v in zip(ids.split(" / "), values.split(" / ")):
            stated[sid] = float(v.replace(" ", ""))
    for sid, v in stated.items():
        assert v == pytest.approx(_duty(sid), abs=0.6), sid
    energy = {s["id"] for s in _load("process/flowsheet.yaml")["streams"] if s.get("kind") == "energy" and s["id"].startswith("Q")}
    assert energy == set(stated)


def test_specific_utilities_stated() -> None:
    product = sum(_flow(s) for s in PRODUCTS)
    hps = sum(_duty(q) for q in ("Q4", "Q7")) / product
    mps = sum(_duty(q) for q in ("Q2", "Q9", "Q11", "Q13", "Q15", "Q17")) / product
    cw = sum(_duty(q) for q in ("Q3", "Q5", "Q8", "Q10", "Q12", "Q14", "Q16", "Q18")) / product
    power = sum(_duty(p) for p in ("P1", "P2", "P3", "P4", "P5", "P6")) / product
    assert (round(hps, 2), round(mps, 2), round(cw, 2), round(power, 3)) == (3.79, 1.01, 5.04, 0.170)
    assert (round(_flow("S1") / product, 3), round(_flow("S2") / product, 3)) == (1.080, 0.221)
    manifest = (PROCESS / "process.yaml").read_text(encoding="utf-8")
    for text in ("1.080 kg MEA", "0.221 kg ammonia", "3.79 kWh HP", "1.01 kWh MP", "5.04 kWh to cooling water", "0.17 kWh electricity"):
        assert text in " ".join(manifest.split()), text


def test_lci_allocation_and_links() -> None:
    lca = _load("lca/lca.yaml")
    assert lca["allocation"]["method"] == "mass"
    assert lca["allocation"]["coproducts"] == ["EDAP", "PIPP", "DETAP", "AEEAP", "HVYP"]
    assert lca["allocation"]["deviation"]
    mappings = _load("lca/mappings.yaml")["exchanges"]
    assert mappings["feed:MEAF"]["dataset"] == {"path": "processes/ethanolamines-1/lca/dataset.yaml", "product": "product:MEAP"}
    assert mappings["feed:NH3F"]["dataset"]["path"] == "processes/ammonia-1/lca/dataset.yaml"
    assert mappings["feed:H2F"]["dataset"]["path"] == "processes/hydrogen-1/lca/dataset.yaml"


def test_public_and_core_pin() -> None:
    manifest = _load("process.yaml")
    assert manifest["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert _load("plant.yaml")["requires"] == "cheme-as-code>=1.14"
