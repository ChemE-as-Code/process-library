"""ammonium-sulfate-1 (#613): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core, the duties given by core's
conversion step and dryer model or by scripts/balance.py) are read as YAML, and the statements the
folder makes in DESIGN.md, README.md, process.yaml and lca/ are checked against them:

- the reaction zone converts the acid completely with 0.1 % ammonia excess and redissolves the
  recycled crystals; the crystallizer leaves its liquor saturated at UNIDO's solubility;
- the design specifications hold (150 kt/a, the scrubber liquor, the wash, the vent acid);
- the crystallizer's energy balance spends the heat of neutralisation (Q01);
- the dust to air is AP-42's fluid-bed factor and inside the 1980 NSPS limit;
- the specific consumptions stated in process.yaml and README.md follow from the streams;
  DESIGN.md's duty table matches the energy streams;
- the LCI links ammonia and sulfuric acid to their library producers and the Tier 0 dataset is
  gone;
- the process is public with CC-BY-4.0 and requires cheme-as-code 1.13.
"""

from __future__ import annotations

from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "ammonium-sulfate-1"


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


def _duty(streams, sid: str) -> float:
    return streams[sid]["duty"]["value"]


def test_reaction_zone_and_crystallizer(streams, comps):
    """D-003 to D-005: acid fully neutralised, 0.1 % ammonia excess, crystals redissolved; the
    mother liquor saturated at 0.938 kg/kg water (UNIDO, linear at 343.15 K)."""
    n06, n07 = _kmol(streams["S06"], comps), _kmol(streams["S07"], comps)
    assert n06["NH3"] / n06["H2SO4"] == pytest.approx(2.002, rel=1e-4)
    assert n07.get("H2SO4", 0.0) == 0.0
    assert n07.get("AS_s", 0.0) == 0.0
    assert n07["AS"] == pytest.approx(n06["H2SO4"] + n06["AS_s"] + n06.get("AS", 0.0), rel=1e-5)
    kg11 = _kg(streams["S11"], comps)
    assert kg11["AS"] / kg11["H2O"] == pytest.approx(0.706 + 0.7 * (1.038 - 0.706), rel=1e-4)
    assert kg11["AS_s"] / streams["S11"]["flow"]["value"] == pytest.approx(0.35, abs=0.01)
    assert streams["S10"]["temperature"]["value"] == pytest.approx(343.15)
    assert streams["S10"]["pressure"]["value"] == pytest.approx(25.3)


def test_the_design_specifications_hold(streams, comps):
    """D-002, D-006, D-007."""
    assert streams["S34"]["flow"]["value"] * 8000 / 1000 == pytest.approx(150000, rel=1e-4)
    assert _w(streams["S33"], comps, "AS_s") == pytest.approx(0.30, abs=1e-4)
    assert _w(streams["S21"], comps, "H2SO4") == pytest.approx(0.10, abs=1e-4)
    cake_crystals = _kg(streams["S25"], comps)["AS_s"]
    assert streams["S24"]["flow"]["value"] / cake_crystals == pytest.approx(0.05, rel=1e-4)
    n05, n15 = _kmol(streams["S05"], comps), _kmol(streams["S15"], comps)
    assert n05["H2SO4"] / n15["NH3"] == pytest.approx(0.525, rel=0.005)
    # the product: 99.88 wt% (NH4)2SO4, 21.2 % N, moisture below the 0.2 % specification
    kg34 = _kg(streams["S34"], comps)
    w_as = (kg34["AS_s"] + kg34.get("AS", 0.0)) / sum(kg34.values())
    assert w_as == pytest.approx(0.9988, abs=1e-4)
    assert w_as * 2 * 14.007 / comps["AS_s"]["molar_mass"] == pytest.approx(0.212, abs=5e-4)
    assert kg34["H2O"] / sum(kg34.values()) < 0.002


def test_crystallizer_spends_the_heat_of_neutralisation(streams, comps):
    """D-004, D-005: evaporated water x latent heat less the heat of crystallization equals Q01."""
    evap = _kg(streams["S10"], comps)["H2O"]
    crystals = _kg(streams["S11"], comps)["AS_s"]
    duty = (evap * 2333.1 - crystals * 48.5) / 3600.0
    assert duty == pytest.approx(_duty(streams, "Q01"), rel=1e-3)
    assert evap / _kg(streams["S34"], comps)["AS_s"] == pytest.approx(0.8364, abs=2e-4)


def test_dust_and_ammonia_to_air(streams, comps):
    """D-006, D-007: AP-42's fluid-bed factors (109 and 0.14 kg/t), inside the NSPS 0.15 kg/t."""
    product_t = streams["S34"]["flow"]["value"] / 1000
    assert _kg(streams["S30"], comps)["AS_s"] / product_t == pytest.approx(109, rel=0.002)
    dust = _kg(streams["S32"], comps)["AS_s"] / product_t
    assert dust == pytest.approx(0.14, rel=0.005)
    assert dust < 0.15
    nh3 = _kg(streams["S22"], comps)["NH3"] / product_t * 1000  # g/t
    assert nh3 == pytest.approx(0.5, abs=0.05)


def test_specific_consumptions_as_stated(streams):
    """process.yaml and README.md: the per-t figures follow from the streams."""
    p = streams["S34"]["flow"]["value"]
    assert streams["S01"]["flow"]["value"] / p == pytest.approx(0.2575, abs=5e-5)
    assert streams["S03"]["flow"]["value"] / p == pytest.approx(0.7528, abs=5e-5)
    assert streams["S24"]["flow"]["value"] / p == pytest.approx(0.058, abs=5e-4)
    assert streams["S20"]["flow"]["value"] / p == pytest.approx(0.046, abs=5e-4)
    assert _duty(streams, "Q04") / p * 1000 == pytest.approx(53.2, abs=0.05)
    assert sum(_duty(streams, s) for s in ("P1", "P2", "P3")) / p * 1000 == pytest.approx(27.9, abs=0.05)
    assert _duty(streams, "Q03") / p * 1000 == pytest.approx(464, abs=0.5)
    for text in ("0.2575 kg", "0.753 kg", "0.053 kWh", "0.028 kWh", "0.46 kWh"):
        assert text in _text("process.yaml"), text
    for text in ("257.5 kg", "752.8 kg", "53.2 kWh", "27.9 kWh", "464 kWh"):
        assert text in _text("README.md"), text


def test_design_duty_table_matches_the_flowsheet(streams):
    """D-008's table: each stated duty with the flowsheet's value (kW, one decimal)."""
    stated = {"Q01": 9854.3, "Q02": 2003.9, "Q03": 8692.6, "Q04": 997.5, "P1": 101.6, "P2": 66.6, "P3": 355.6}
    design = _text("DESIGN.md")
    for sid, kw in stated.items():
        assert _duty(streams, sid) == pytest.approx(kw, abs=0.2), sid
        assert f"| {kw} |" in design, sid


def test_the_lci_links_the_library_producers():
    """D-010, D-012: ammonia and sulfuric acid linked; the Tier 0 dataset is gone."""
    links = _load("lca/mappings.yaml")["exchanges"]
    assert links["feed:NHF"]["dataset"] == {"path": "processes/ammonia-1/lca/dataset.yaml", "product": "product:NH3"}
    assert links["feed:ACF"]["dataset"] == {"path": "processes/sulfuric-acid-1/lca/dataset.yaml", "product": "product:ACID"}
    for key, link in links.items():
        if "dataset" in link:
            assert (KIT / link["dataset"]["path"]).exists(), key
    assert not (PROCESS / "lca" / "datasets").exists()
    dataset = _load("lca/dataset.yaml")
    assert any(e["key"] == "product:PROD" for e in dataset["exchanges"])
    manifest = _load("process.yaml")
    main = [o for o in manifest["chemistry"]["outputs"] if o["role"] == "main-product"]
    assert [(o["chemical"], o["inventory_key"]) for o in main] == [("ammonium-sulfate", "product:PROD")]


def test_requires_core_1_13_and_is_public():
    assert _load("plant.yaml")["requires"] == "cheme-as-code>=1.13"
    assert _load("process.yaml")["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert "Needs cheme-as-code 1.13.0" in _text("README.md")
