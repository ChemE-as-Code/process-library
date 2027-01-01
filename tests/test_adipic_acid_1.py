"""adipic-acid-1 (#600): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core, the duties given by
scripts/balance.py) are read as YAML, and the statements the folder makes in process.yaml,
DESIGN.md, lca/, the benchmarks and polyamide-66-1's link are checked against them:

- the product rate and purity; the reactor feed's 40 : 1 nitric acid ratio (EPA-450/3-91-026);
- the mother liquor inside US 5,210,297's composition, below the nitric acid-water azeotrope;
- the reactions are element-balanced and their heats are the formation enthalpies of DESIGN.md;
- the N2O generated and emitted per t, the abatement factors, and the abated emission inside the
  benchmark range;
- the separators close per component;
- the cyclohexanone and nitric acid are linked to cyclohexanone-1 and nitric-acid-1,
  polyamide-66-1's adipic acid to this entry, and the process is public with CC-BY-4.0.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "adipic-acid-1"

# Standard formation enthalpies at 298.15 K, kJ/mol (chemicals 1.5.2; DESIGN.md SRC-8): liquids and
# solids in their standard states, the gases as ideal gases
HF = {"CHN": -271.2, "CHOL": -348.2, "HNO3": -174.1, "H2O": -285.825, "AA": -994.3, "GA": -960.0,
      "SA": -940.5, "N2O": 82.574, "NO": 91.089, "CO2": -393.474, "N2": 0.0, "O2": 0.0}


def _load(rel: str, root: Path = PROCESS) -> dict:
    return yaml.safe_load((root / rel).read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def comps() -> dict[str, dict]:
    return {c["id"]: c for c in _load("process/materials.yaml")["components"]}


@pytest.fixture(scope="module")
def streams() -> dict[str, dict]:
    sheet = _load("process/flowsheet.yaml")
    return {s["id"]: s["state"]["design"] for s in sheet["streams"] if "state" in s}


def _kmol(state: dict, comps) -> dict[str, float]:
    comp = state["composition"]
    x = comp["values"]
    flow = state["flow"]["value"]
    if comp["basis"] == "mole_fraction":
        total = flow / sum(x[c] * comps[c]["molar_mass"] for c in x)
        return {c: total * v for c, v in x.items()}
    return {c: flow * v / comps[c]["molar_mass"] for c, v in x.items()}


def _kg(state: dict, comps) -> dict[str, float]:
    return {c: n * comps[c]["molar_mass"] for c, n in _kmol(state, comps).items()}


def _w(state: dict, comps) -> dict[str, float]:
    kg = _kg(state, comps)
    total = sum(kg.values())
    return {c: m / total for c, m in kg.items()}


def _atoms(formula: str) -> dict[str, int]:
    out: dict[str, int] = {}
    for el, n in re.findall(r"([A-Z][a-z]?)(\d*)", formula):
        out[el] = out.get(el, 0) + (int(n) if n else 1)
    return out


def test_product_rate_and_purity(streams, comps):
    product = _kg(streams["S33"], comps)
    assert product["AA"] == pytest.approx(12500.0, abs=1.0)
    assert product["AA"] / sum(product.values()) > 0.998
    assert streams["S03"]["flow"]["value"] / streams["S01"]["flow"]["value"] == pytest.approx(0.36)


def test_reactor_feed_ratio(streams, comps):
    x = _kmol(streams["S05"], comps)
    assert x["HNO3"] / x["CHN"] == pytest.approx(40.0, rel=1e-4)  # EPA-450/3-91-026, 3.2.2.3


def test_mother_liquor_is_us5210297s(streams, comps):
    w = _w(streams["S25"], comps)
    assert 0.30 <= w["HNO3"] <= 0.36
    assert 0.15 <= w["H2O"] <= 0.21
    assert 0.23 <= w["GA"] <= 0.30
    assert 0.10 <= w["SA"] <= 0.13
    assert 0.09 <= w["AA"] <= 0.11
    strength = w["HNO3"] / (w["HNO3"] + w["H2O"])
    assert 0.50 <= strength < 0.688  # EPA: 50 to 60 % acid; below the 68.8 wt% azeotrope


def test_reactions_balance_and_heats(comps):
    for r in _load("process/reactions.yaml")["reactions"]:
        st = r["stoichiometry"]
        elements: dict[str, float] = {}
        for c, nu in st.items():
            for el, n in _atoms(comps[c]["formula"]).items():
                elements[el] = elements.get(el, 0.0) + nu * n
        assert all(abs(v) < 1e-9 for v in elements.values()), r["id"]
        dh = sum(nu * HF[c] for c, nu in st.items()) * 1000.0
        assert r["heat_of_reaction"]["value"] == pytest.approx(dh, abs=5), r["id"]


@pytest.mark.parametrize("case, availability", [("design", 0.97), ("ipcc-tier-1", 0.89)])
def test_n2o_generation_abatement_and_benchmark(case, availability, comps):
    sheet = _load("process/flowsheet.yaml")
    streams = {s["id"]: s["state"][case] for s in sheet["streams"] if "state" in s}
    t = _kg(streams["S33"], comps)["AA"] / 1000.0
    generated = _kg(streams["S13"], comps)["N2O"] / t
    emitted = _kg(streams["S17"], comps)["N2O"] / t
    assert generated == pytest.approx(229.2, abs=0.5)  # D-005
    assert emitted == pytest.approx(generated * (1 - availability * 0.925), rel=1e-3)
    assert streams["S14"]["flow"]["value"] == pytest.approx(
        streams["S13"]["flow"]["value"] * (1 - availability), rel=1e-4)
    rx = {r["id"]: r for r in _load("process/reactions.yaml")["reactions"]}
    assert rx["DEC"]["conversion"]["value"] == 0.925
    bench = _load("benchmarks/oxygenates.yaml", KIT)
    ref = next(r for r in bench["kpis"]["aa-n2o-emission-abated"]["references"])["range"]
    assert ref[0] <= emitted <= ref[1]


def test_separators_close(streams, comps):
    for step, inlets, outlets in (("C101", ["S06", "S04"], ["S07", "S08"]),
                                  ("D102", ["S11"], ["S12", "S13"]),
                                  ("C201", ["S08"], ["S20", "S21"]),
                                  ("K201", ["S21"], ["S22", "S25"]),
                                  ("C202", ["S24"], ["S26", "S27"]),
                                  ("K401", ["S30"], ["S31", "S32"]),
                                  ("D401", ["S31"], ["S33", "S35"])):
        fin: dict[str, float] = {}
        for s in inlets:
            for c, m in _kg(streams[s], comps).items():
                fin[c] = fin.get(c, 0.0) + m
        fout: dict[str, float] = {}
        for s in outlets:
            for c, m in _kg(streams[s], comps).items():
                fout[c] = fout.get(c, 0.0) + m
        for c in fin:
            # six-digit fractions on a 780 t/h liquor: a relative tolerance as well
            assert fout.get(c, 0.0) == pytest.approx(fin[c], rel=1e-5, abs=0.05), (step, c)


def test_links_and_publication():
    own = _load("lca/mappings.yaml")["exchanges"]
    assert own["feed:KAF"]["dataset"] == {"path": "processes/cyclohexanone-1/lca/dataset.yaml",
                                          "product": "product:PROD"}
    assert own["feed:HNF"]["dataset"] == {"path": "processes/nitric-acid-1/lca/dataset.yaml",
                                          "product": "product:ACID"}
    pa66 = _load("lca/mappings.yaml", KIT / "processes" / "polyamide-66-1")["exchanges"]
    assert pa66["feed:AAF"]["dataset"] == {"path": "processes/adipic-acid-1/lca/dataset.yaml",
                                           "product": "product:PROD"}
    design = _load("lca/dataset.yaml")
    assert design["provenance"]["case"] == "design"
    sensitivity = _load(f"lca/datasets/{design['id']}-ipcc-tier-1.yaml")
    assert sensitivity["provenance"]["case"] == "ipcc-tier-1"
    for dataset, expected in ((design, 0.0235221), (sensitivity, 0.0404626)):
        amounts = {row["key"]: row["amount"] for row in dataset["exchanges"]}
        assert amounts["emission:N2O"] / amounts["product:PROD"] == pytest.approx(expected, rel=1e-4)
    manifest = _load("process.yaml")
    assert manifest["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert manifest["maturity"] == "concept"
    assert _load("plant.yaml")["requires"] == "cheme-as-code>=1.13"
