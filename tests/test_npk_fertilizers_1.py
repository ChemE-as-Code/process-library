"""npk-fertilizers-1 (#617): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core, the duties given by core's
crystalliser or by scripts/balance.py) are read as YAML, and the statements the folder makes in
DESIGN.md, README.md, process.yaml and lca/ are checked against them:

- the rock model is the Khouribga analysis (33.4 % P2O5, 4.0 % F, 4.5 % CO2, 1.9 % SiO2);
- the reactions are element-balanced;
- the NP solution has EFMA's typical CaO/P2O5 and free acid; the product is 15-15-15 with 1 %
  water; the AN solution is 95 wt%;
- the emissions to air are at EFMA's BAT levels (acid units) and AMI Linz's loads (NPK unit);
- the specific consumptions stated in README.md follow from the streams; DESIGN.md's duty
  table matches the energy streams;
- the LCI links nitric acid, ammonia and potash to their library producers, allocates by mass
  between three co-products, and the Tier 0 dataset is gone;
- the process is public with CC-BY-4.0 and requires cheme-as-code 1.13.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "npk-fertilizers-1"
ATOMIC = {"H": 1.008, "C": 12.011, "N": 14.007, "O": 15.999, "F": 18.998, "Na": 22.990, "Mg": 24.305,
          "Si": 28.085, "P": 30.974, "Cl": 35.45, "K": 39.098, "Ca": 40.078}
P2O5, K2O, CAO = 141.943, 94.195, 56.077


def _load(rel: str) -> dict:
    return yaml.safe_load((PROCESS / rel).read_text(encoding="utf-8"))


def _text(rel: str) -> str:
    return " ".join((PROCESS / rel).read_text(encoding="utf-8").split())


def _atoms(formula: str) -> dict[str, int]:
    out: dict[str, int] = {}
    for el, n in re.findall(r"([A-Z][a-z]?)(\d*)", formula):
        out[el] = out.get(el, 0) + int(n or 1)
    return out


@pytest.fixture(scope="module")
def comps() -> dict[str, dict]:
    return {c["id"]: c for c in _load("process/materials.yaml")["components"]}


@pytest.fixture(scope="module")
def sheet() -> dict:
    return _load("process/flowsheet.yaml")


@pytest.fixture(scope="module")
def streams(sheet, comps) -> dict[str, dict[str, float]]:
    """kg/h by component of every material stream."""
    out = {}
    for s in sheet["streams"]:
        if s.get("kind") == "energy":
            continue
        st = s["state"]["design"]
        x, flow = st["composition"]["values"], st["flow"]["value"]
        if st["composition"]["basis"] == "mole_fraction":
            mm = sum(v * comps[c]["molar_mass"] for c, v in x.items())
            out[s["id"]] = {c: flow * v * comps[c]["molar_mass"] / mm for c, v in x.items() if v}
        else:
            out[s["id"]] = {c: flow * v for c, v in x.items() if v}
    return out


@pytest.fixture(scope="module")
def duties(sheet) -> dict[str, float]:
    return {s["id"]: s["state"]["design"]["duty"]["value"] for s in sheet["streams"] if s.get("kind") == "energy"}


def _kmol(d: dict[str, float], comps, c: str) -> float:
    return d.get(c, 0.0) / comps[c]["molar_mass"]


def test_molar_masses_follow_the_formulas(comps):
    for c in comps.values():
        mm = sum(ATOMIC[el] * n for el, n in _atoms(c["formula"]).items())
        assert c["molar_mass"] == pytest.approx(mm, abs=0.002), c["id"]


def test_reactions_are_element_balanced(comps):
    for r in _load("process/reactions.yaml")["reactions"]:
        total: dict[str, float] = {}
        for c, nu in r["stoichiometry"].items():
            for el, n in _atoms(comps[c]["formula"]).items():
                total[el] = total.get(el, 0) + nu * n
        assert all(abs(v) < 1e-9 for v in total.values()), (r["id"], total)


def test_rock_is_the_khouribga_analysis(streams, comps):
    rock = streams["S01"]
    m = sum(rock.values())
    p2o5 = _kmol(rock, comps, "FAP") * 1.5 * P2O5 / m
    f = (_kmol(rock, comps, "FAP") + 2 * _kmol(rock, comps, "CAF2")) * ATOMIC["F"] / m
    co2 = _kmol(rock, comps, "CACO3") * 44.009 / m
    assert p2o5 == pytest.approx(0.334, abs=0.0005)
    assert f == pytest.approx(0.040, abs=0.0005)
    assert co2 == pytest.approx(0.045, abs=0.0005)
    assert rock["SIO2"] / m == pytest.approx(0.019, abs=1e-6)


def test_np_solution_has_efma_typical_ratios(streams, comps):
    s20 = streams["S20"]
    p2o5 = _kmol(s20, comps, "H3PO4") / 2 * P2O5
    assert _kmol(s20, comps, "CN") * CAO / p2o5 == pytest.approx(5.8 / 23, rel=0.003)
    assert _kmol(s20, comps, "HNO3") / _kmol(s20, comps, "H3PO4") == pytest.approx(0.6835, rel=0.001)


def test_product_is_15_15_15(streams, comps):
    s62 = streams["S62"]
    m = sum(s62.values())
    assert m == pytest.approx(50000.0, rel=1e-4)
    n = (2 * _kmol(s62, comps, "AN") + _kmol(s62, comps, "MAP")) * ATOMIC["N"] / m
    p = (_kmol(s62, comps, "MAP") + _kmol(s62, comps, "DCP")) / 2 * P2O5 / m
    k = _kmol(s62, comps, "KCL") / 2 * K2O / m
    for value in (n, p, k):
        assert value == pytest.approx(0.15, abs=0.0005)
    assert s62["H2O"] / m == pytest.approx(0.010, abs=0.0005)


def test_an_solution_and_slurry_concentrations(streams):
    s38 = streams["S38"]
    assert s38["AN"] / sum(s38.values()) == pytest.approx(0.95, abs=0.002)
    s35 = streams["S35"]
    assert 0.50 <= s35["AN"] / sum(s35.values()) <= 0.655  # EFMA 50-65 %, BREF approx. 65 %
    s52 = streams["S52"]
    assert s52["H2O"] / sum(s52.values()) == pytest.approx(0.12, abs=0.002)


def test_emissions_to_air(streams):
    p = sum(streams["S62"].values()) / 1000  # t/h
    og1, og2, st = streams["S17"], streams["S30"], streams["S60"]
    assert og1["NO2"] / p == pytest.approx(0.2, rel=0.01)  # EFMA 8.1.1
    assert og1["HF"] * 18.998 / 20.006 / p == pytest.approx(0.02, rel=0.01)
    assert og2["NH3"] / p == pytest.approx(0.2, rel=0.01)
    assert st["NH3"] == pytest.approx(1.9, rel=0.01)  # AMI Linz, BREF Table 7.12
    assert st["NO2"] == pytest.approx(5.6, rel=0.01)
    assert st["HF"] == pytest.approx(0.4, rel=0.01)
    dust = sum(st.get(c, 0.0) for c in ("AN", "MAP", "DCP", "CAF2", "KCL", "NACL", "DOL", "GANG", "SIO2"))
    assert dust == pytest.approx(6.7, abs=0.3)


def test_specific_consumptions_as_stated(streams, duties):
    p = sum(streams["S62"].values()) / 1000
    per_t = {sid: sum(streams[sid].values()) / p for sid in ("S01", "S02", "S22", "S26", "S50", "S51", "S40", "S34")}
    stated = {"S01": 450, "S02": 1151, "S22": 219, "S26": 154, "S50": 240, "S51": 84, "S40": 549, "S34": 430}
    for sid, value in stated.items():
        assert per_t[sid] == pytest.approx(value, abs=1.0), sid
    readme = _text("README.md")
    for value in ("450 kg", "1151 kg", "219 kg", "154 kg", "240 kg", "84 kg", "549 kg", "430 kg"):
        assert value in readme
    assert duties["Q05"] / p == pytest.approx(145, abs=0.5)
    power = (duties["P1"] + duties["P2"] + duties["P3"]) / p
    assert power == pytest.approx(31, abs=0.5)
    cw = sum(duties[q] for q in ("Q01", "Q02", "Q04", "Q06", "Q07", "Q08")) / p
    assert cw == pytest.approx(453, abs=1.0)


def test_design_duty_table_matches_the_flowsheet(duties):
    design = _text("DESIGN.md")
    for q, text in (("Q04", "10 657"), ("Q05", "7249"), ("Q06", "5253"), ("Q07", "4813"), ("Q03", "2844")):
        assert text in design
        assert duties[q] == pytest.approx(float(text.replace(" ", "")), abs=1.0), q


def test_crystalliser_cold_from_the_ammonia(streams, duties):
    """The ammonia feed's evaporation takes the crystallisers' and part of the precooler's heat."""
    assert duties["Q02N"] > 0
    assert duties["Q02"] > 0


def test_the_lci_links_and_allocation():
    mappings = _load("lca/mappings.yaml")["exchanges"]
    assert mappings["feed:HNA"]["dataset"]["path"] == "processes/nitric-acid-1/lca/dataset.yaml"
    assert mappings["feed:NH3L"]["dataset"]["path"] == "processes/ammonia-1/lca/dataset.yaml"
    assert mappings["feed:KCLF"]["dataset"] == {"path": "processes/potassium-chloride-1/lca/dataset.yaml", "product": "product:KCLP"}
    assert mappings["feed:CO2F"]["atlas"] is False
    lca = _load("lca/lca.yaml")
    allocation = lca["allocation"]
    assert allocation["method"] == "shares"
    assert set(allocation["coproducts"]) == {"NPK", "ANS", "LIME"}
    assert allocation["shares"]["LIME"] == 0.0
    assert sum(allocation["shares"].values()) == pytest.approx(1.0, abs=1e-9)
    # NPK and AN solution by the masses of their streams
    assert allocation["shares"]["NPK"] == pytest.approx(50000 / (50000 + 27471.1), abs=1e-4)
    assert any(c["id"] == "handling-and-auxiliary-power" and c["unit"] == "kWh" for c in lca["cutoff"])
    assert lca["allocation"]["deviation"]
    assert not (PROCESS / "lca" / "datasets").exists() or not any((PROCESS / "lca" / "datasets").iterdir())


def test_requires_core_1_13_and_is_public():
    assert _load("plant.yaml")["requires"] == "cheme-as-code>=1.13"
    manifest = _load("process.yaml")
    assert manifest["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert "Needs cheme-as-code 1.13.0" in _text("README.md")
