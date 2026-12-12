"""terephthalic-acid-1 (#599): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core, the duties given by core's
conversion steps or by scripts/balance.py) are read as YAML, and the statements the folder makes
in DESIGN.md, README.md, process.yaml and lca/ are checked against them:

- the design specifications hold (1000 kt/a, 3.5 kg acetic acid per kg p-xylene and 800 ppm HBr
  in the reactor feed, 3.0 mol% O2 after the absorber);
- the plant reproduces the sourced figures it is tuned to (CN 105001073 A's p-xylene and acetic
  acid, US 5 961 942 A's methyl bromide) and the product meets the fibre-grade 4-CBA limit;
- the specific consumptions stated in process.yaml and README.md follow from the streams;
  DESIGN.md's duty table matches every energy stream; R101's duty nets the plant's LP users;
- the LCI links its producers, the consumer pet-1 links the new dataset and the Tier 0 dataset
  is gone;
- the process is public with CC-BY-4.0 and requires cheme-as-code 1.13.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "terephthalic-acid-1"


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


def _w(state: dict, comps, c: str) -> float:
    kg = _kg(state, comps)
    return kg.get(c, 0.0) / sum(kg.values())


def _mol(state: dict, comps, c: str) -> float:
    kg = _kg(state, comps)
    kmol = {k: v / comps[k]["molar_mass"] for k, v in kg.items()}
    return kmol.get(c, 0.0) / sum(kmol.values())


def _duty(streams, sid: str) -> float:
    return streams[sid]["duty"]["value"]


def _per_t(streams, sid: str) -> float:
    return streams[sid]["flow"]["value"] / streams["S41"]["flow"]["value"]


def test_the_design_specifications_hold(streams, comps):
    """D-002, D-004, D-005."""
    assert streams["S41"]["flow"]["value"] * 8000 / 1000 == pytest.approx(1_000_000, rel=1e-4)
    hac = _kg(streams["S6"], comps)["HAC"]
    assert hac / streams["S1"]["flow"]["value"] == pytest.approx(3.5, rel=1e-4)
    assert _w(streams["S6"], comps, "HBR") == pytest.approx(0.0008, rel=1e-3)
    assert _mol(streams["S20"], comps, "O2") == pytest.approx(0.030, abs=1e-4)


def test_tuned_to_the_sources(streams, comps):
    """D-004: CN 105001073 A's 655-657 kg p-xylene and 38-40 kg acetic acid per t for conventional
    plants (re-read 2026-12-03); about 50 ppm methyl bromide in US 5 961 942 A's typical oxidation
    effluent gas, taken as the gas after the absorber; the crude acid's 4-CBA inside US 3 584 039 A's
    1900-6600 ppm; the product below the 25 ppm fibre-grade limit."""
    assert 0.655 <= _per_t(streams, "S1") <= 0.657
    assert 0.038 <= _per_t(streams, "S2") <= 0.040
    assert 40e-6 <= _mol(streams["S20"], comps, "MB") <= 60e-6
    assert 1900e-6 <= _w(streams["S13"], comps, "CBA") <= 6600e-6
    assert _w(streams["S41"], comps, "CBA") < 25e-6
    assert _w(streams["S41"], comps, "TA") > 0.9999


def test_specific_consumptions_as_stated(streams, comps):
    """process.yaml and README.md: 0.655 kg p-xylene, 39.0 g acetic acid, 0.136 kWh electricity,
    0.272 kWh hot oil, 0.980 kWh cooling water, 1.51 kWh LP steam exported per kg."""
    p = streams["S41"]["flow"]["value"]
    assert _per_t(streams, "S1") == pytest.approx(0.655, abs=5e-4)
    assert _per_t(streams, "S2") == pytest.approx(0.0390, abs=5e-5)
    assert sum(_duty(streams, q) for q in ("P1", "P2", "P3")) / p == pytest.approx(0.136, abs=5e-4)
    assert (_duty(streams, "Q9") + _duty(streams, "Q12")) / p == pytest.approx(0.272, abs=5e-4)
    assert sum(_duty(streams, q) for q in ("Q2", "Q3", "Q5", "Q13")) / p == pytest.approx(0.980, abs=5e-4)
    assert _duty(streams, "Q1") / p == pytest.approx(1.51, abs=5e-3)
    co2 = _kg(streams["S30"], comps)["CO2"] / p
    assert co2 == pytest.approx(0.0876, abs=1e-4)
    for text in ("0.655 kg p-xylene", "39.0 g acetic acid", "0.136 kWh", "0.272 kWh", "0.980 kWh", "1.51 kWh"):
        assert text in _text("process.yaml"), text
        assert text in _text("README.md"), text


def test_the_reactor_heat_nets_the_plants_lp_users(streams):
    """D-008: R101's conversion duty (Q1 plus the LP users) is about 278 MW, 8.0 GJ/t."""
    users = sum(_duty(streams, q) for q in ("Q4", "Q6", "Q7", "Q8", "Q14"))
    gross = _duty(streams, "Q1") + users
    assert gross == pytest.approx(278_200, rel=2e-3)
    assert users == pytest.approx(90_100, rel=2e-3)


def test_design_duty_table_matches_the_flowsheet(streams):
    """D-008's table lists every energy stream with the flowsheet's value."""
    design = (PROCESS / "DESIGN.md").read_text(encoding="utf-8")
    table = dict(re.findall(r"^\| ([QPW]\d+) \| ([0-9.]+) \|", design, flags=re.M))
    energy = {k for k, v in streams.items() if "duty" in v}
    assert set(table) == energy
    for sid, value in table.items():
        assert float(value) == pytest.approx(_duty(streams, sid), abs=0.06), sid


def test_the_lci_links_its_producers():
    """D-010: p-xylene, acetic acid, HBr, hydrogen and caustic linked; the Tier 0 dataset gone."""
    ex = _load("lca/mappings.yaml")["exchanges"]
    assert ex["feed:HAC"]["dataset"]["path"] == "processes/acetic-acid-1/lca/dataset.yaml"
    assert ex["feed:HBRA"]["dataset"]["path"] == "processes/hydrogen-bromide-1/lca/dataset.yaml"
    assert ex["feed:H2"]["dataset"]["path"] == "processes/hydrogen-1/lca/dataset.yaml"
    assert ex["feed:NAOH"]["dataset"]["path"] == "processes/chlor-alkali-1/lca/dataset.yaml"
    assert ex["feed:PX"]["dataset"] == {"path": "processes/p-xylene-1/lca/dataset.yaml", "product": "product:PX"}
    assert not (PROCESS / "lca" / "datasets").exists()
    lca = _load("lca/lca.yaml")
    assert lca["allocation"]["shares"] == {"PTA": 1.0, "LPX": 0.0}
    dataset = _load("lca/dataset.yaml")
    assert any(e["key"] == "product:PTA" for e in dataset["exchanges"])


def test_the_consumer_links_this_product():
    """pet-1's PTA links the new dataset kg for kg (its Tier 2 flowsheet names the feed feed:PTA)."""
    pet = yaml.safe_load((KIT / "processes" / "pet-1" / "lca" / "mappings.yaml").read_text(encoding="utf-8"))
    assert pet["exchanges"]["feed:PTA"]["dataset"] == {
        "path": "processes/terephthalic-acid-1/lca/dataset.yaml", "product": "product:PTA"}


def test_requires_core_1_13_and_is_public():
    assert _load("plant.yaml")["requires"] == "cheme-as-code>=1.13"
    assert _load("process.yaml")["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert "Needs cheme-as-code 1.13.0" in _text("README.md")
