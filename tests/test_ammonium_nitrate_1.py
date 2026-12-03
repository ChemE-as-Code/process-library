"""ammonium-nitrate-1 (#609): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core, the duties given by core's
conversion steps or by scripts/balance.py) are read as YAML, and the statements the folder makes
in DESIGN.md, README.md, process.yaml and lca/ are checked against them:

- the neutraliser converts the acid completely with 0.05 % ammonia excess; the separator and the
  evaporators reach the stated concentrations (76, 95 and 99.7 wt%);
- the design specifications hold (500 kt/a, the melt's ammonia, the acid dosings, 30 wt% liquor);
- the emissions to air are at EFMA's levels for new plants (15 and 10 mg/Nm3, at most 0.5 and
  0.2 kg/t in total);
- the specific consumptions stated in process.yaml and README.md follow from the streams;
  DESIGN.md's duty table matches the energy streams;
- the LCI links ammonia and nitric acid to their library producers; the solid AN Tier 1
  dataset is replaced and the CAN Tier 1 dataset kept;
- the process is public with CC-BY-4.0 and requires cheme-as-code 1.13.
"""

from __future__ import annotations

from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "ammonium-nitrate-1"
NM3_PER_KMOL = 22.414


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


def test_neutraliser_and_concentrations(streams, comps):
    """D-003, D-005: acid fully neutralised, 0.05 % ammonia excess; 76, 95 and 99.7 wt%."""
    n10, n11 = _kmol(streams["S10"], comps), _kmol(streams["S11"], comps)
    assert n10["NH3"] / n10["HNO3"] == pytest.approx(1.0005, rel=1e-5)
    assert n11.get("HNO3", 0.0) == 0.0
    assert n11["AN"] == pytest.approx(n10["HNO3"], rel=2e-5)  # mole fractions to 6 digits
    assert _w(streams["S13"], comps, "AN") == pytest.approx(0.76, abs=2e-4)
    assert _w(streams["S17"], comps, "AN") == pytest.approx(0.95, abs=2e-4)
    assert _w(streams["S20"], comps, "AN") == pytest.approx(0.997, abs=2e-4)
    # the neutraliser at the BREF's 180 degC limit (D-005, D-009)
    assert streams["S11"]["temperature"]["value"] == pytest.approx(453.15)


def test_the_design_specifications_hold(streams, comps):
    """D-002, D-003, D-007."""
    assert streams["S25"]["flow"]["value"] * 8000 / 1000 == pytest.approx(500000, rel=1e-4)
    assert _w(streams["S22"], comps, "NH3") == pytest.approx(0.0004, abs=1e-6)
    assert _w(streams["S29"], comps, "AN") == pytest.approx(0.30, abs=1e-4)
    n9, n28 = _kmol(streams["S09"], comps), _kmol(streams["S28"], comps)
    assert n9["HNO3"] / n28["NH3"] == pytest.approx(1.05, rel=1e-3)
    n8, n30 = _kmol(streams["S08"], comps), _kmol(streams["S30"], comps)
    assert n8["HNO3"] / n30["NH3"] == pytest.approx(1.05, rel=0.01)  # converged to 1.0447 (D-003)
    # the product: 99.7 wt% NH4NO3, 34.9 % N
    w_an = _w(streams["S25"], comps, "AN")
    assert w_an == pytest.approx(0.997, abs=2e-4)
    assert w_an * 2 * 14.007 / comps["AN"]["molar_mass"] == pytest.approx(0.349, abs=5e-4)


def test_emissions_to_air_at_efma_levels(streams, comps):
    """D-007: about 15 mg/Nm3 dust and 10 mg/Nm3 ammonia; inside EFMA's 0.5 and 0.2 kg/t."""
    n27 = _kmol(streams["S27"], comps)
    nm3 = sum(n27.values()) * NM3_PER_KMOL
    kg27 = _kg(streams["S27"], comps)
    assert kg27["AN"] * 1e6 / nm3 == pytest.approx(15, abs=0.2)
    assert kg27["NH3"] * 1e6 / nm3 == pytest.approx(10, abs=0.2)
    product_t = streams["S25"]["flow"]["value"] / 1000
    assert kg27["AN"] / product_t < 0.5
    assert kg27["NH3"] / product_t < 0.2
    assert nm3 == pytest.approx(356000, rel=0.01)
    assert kg27["AN"] / product_t == pytest.approx(0.085, abs=0.001)
    assert kg27["NH3"] / product_t == pytest.approx(0.057, abs=0.001)
    # before abatement: 1.6 kg/t of dust (AP-42)
    assert _kg(streams["S26"], comps)["AN"] / product_t == pytest.approx(1.6, rel=0.01)


def test_specific_consumptions_as_stated(streams):
    """process.yaml and README.md: the per-t figures follow from the streams."""
    p = streams["S25"]["flow"]["value"]
    assert streams["S01"]["flow"]["value"] / p == pytest.approx(0.212, abs=5e-4)
    assert streams["S05"]["flow"]["value"] / p == pytest.approx(1.308, abs=5e-4)
    assert streams["S35"]["flow"]["value"] / p == pytest.approx(0.520, abs=5e-4)
    assert _duty(streams, "Q07") / p * 1000 == pytest.approx(41.4, abs=0.05)
    assert _duty(streams, "Q07") * 3600 / 1985.4 / (p / 1000) == pytest.approx(75, abs=0.5)
    assert (_duty(streams, "P1") + _duty(streams, "P2")) / p * 1000 == pytest.approx(14.0, abs=0.05)
    cw = sum(_duty(streams, q) for q in ("Q05", "Q06", "Q08", "Q09", "Q10", "Q12", "Q13")) / p * 1000
    assert cw == pytest.approx(284, abs=0.5)
    for text in ("0.212 kg", "1.308 kg", "75 kg", "0.284 kWh", "0.0140 kWh"):
        assert text in _text("process.yaml"), text
    for text in ("212 kg", "1308 kg", "41.4 kWh", "14.0 kWh", "284 kWh", "85 g", "57 g"):
        assert text in _text("README.md"), text


def test_design_duty_table_matches_the_flowsheet(streams):
    """D-008's table: each stated duty with the flowsheet's value (kW, rounded)."""
    stated = {"Q03": 7274, "Q04": 6991, "Q11": 3985, "Q05": 3900, "Q01": 5504, "Q02": 1240,
              "Q06": 7270, "Q07": 2587, "Q08": 2141, "Q09": 2270, "Q10": 2112, "P1": 644, "P2": 233}
    design = _text("DESIGN.md")
    for sid, kw in stated.items():
        assert _duty(streams, sid) == pytest.approx(kw, abs=1.0), sid
        assert f"{kw:,}".replace(",", " ") in design, sid
    assert _duty(streams, "Q12") + _duty(streams, "Q13") == pytest.approx(45, abs=1.0)
    # the loop heat and the process steam together give E-201 its heat
    assert _duty(streams, "Q04") + _duty(streams, "Q11") == pytest.approx(10975, abs=2.0)


def test_the_lci_links_the_library_producers():
    """D-010: ammonia and nitric acid linked; the CAN Tier 1 dataset kept with its links."""
    links = _load("lca/mappings.yaml")["exchanges"]
    assert links["feed:NHF"]["dataset"] == {"path": "processes/ammonia-1/lca/dataset.yaml", "product": "product:NH3"}
    assert links["feed:HNF"]["dataset"] == {"path": "processes/nitric-acid-1/lca/dataset.yaml", "product": "product:ACID"}
    for key, link in links.items():
        if "dataset" in link:
            assert (KIT / link["dataset"]["path"]).exists(), key
    # the CAN dataset stays hand-written at Tier 1 beside the generated dataset (D-001)
    assert sorted(p.name for p in (PROCESS / "lca" / "datasets").iterdir()) == ["calcium-ammonium-nitrate-granulation.yaml"]
    assert links["feed:ammonia"]["dataset"]["path"] == "processes/ammonia-1/lca/dataset.yaml"
    assert links["feed:nitric-acid"]["dataset"]["path"] == "processes/nitric-acid-1/lca/dataset.yaml"
    assert links["feed:limestone"]["use"] == "limestone"
    dataset = _load("lca/dataset.yaml")
    assert any(e["key"] == "product:PRILL" for e in dataset["exchanges"])
    manifest = _load("process.yaml")
    main = [o for o in manifest["chemistry"]["outputs"] if o["role"] == "main-product"]
    assert sorted((o["chemical"], o["inventory_key"]) for o in main) == [
        ("ammonium-nitrate/solid", "product:PRILL"),
        ("calcium-ammonium-nitrate", "product:calcium-ammonium-nitrate"),
    ]


def test_requires_core_1_13_and_is_public():
    assert _load("plant.yaml")["requires"] == "cheme-as-code>=1.13"
    assert _load("process.yaml")["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert "Needs cheme-as-code 1.13.0" in _text("README.md")
