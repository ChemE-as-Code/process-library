"""ammonium-hydroxide-1 (#158): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core, the duties and the
separators' shares given by scripts/balance.py) are read as YAML, and the statements the folder
makes in DESIGN.md, README.md, process.yaml and lca/ are checked against them:

- the design specifications hold (20 kt/a, 25.0 wt% NH3, the breathing air per kg);
- the feed is ammonia-1's product stream as it is (state and composition);
- the absorber runs subcooled: its pressure well above the solution's bubble pressure at its
  outlet temperature (DESIGN.md D-005's table);
- the specific consumptions stated in process.yaml and README.md follow from the streams;
  DESIGN.md's duty table matches every energy stream;
- the LCI links ammonia-1 and carries the vent's methane; the Tier 0 dataset is gone; the
  consumer power-generation-1 links this product;
- the process is public with CC-BY-4.0 and requires cheme-as-code 1.13.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "ammonium-hydroxide-1"
M = {"NH3": 17.031, "H2O": 18.015, "CH4": 16.043, "AR": 39.948, "N2": 28.014, "O2": 31.998}


def _load(rel: str, base: Path = PROCESS) -> dict:
    return yaml.safe_load((base / rel).read_text(encoding="utf-8"))


def _text(rel: str) -> str:
    return " ".join((PROCESS / rel).read_text(encoding="utf-8").split())


@pytest.fixture(scope="module")
def sheet() -> dict:
    return _load("process/flowsheet.yaml")


@pytest.fixture(scope="module")
def streams(sheet) -> dict[str, dict]:
    return {s["id"]: s["state"]["design"] for s in sheet["streams"] if "state" in s}


def _kg(state: dict) -> dict[str, float]:
    comp = state["composition"]
    x = {c: v for c, v in comp["values"].items() if v > 0}
    flow = state["flow"]["value"]
    if comp["basis"] == "mole_fraction":
        total = sum(x[c] * M[c] for c in x)
        return {c: flow * v * M[c] / total for c, v in x.items()}
    return {c: flow * v for c, v in x.items()}


def _w(state: dict, c: str) -> float:
    kg = _kg(state)
    return kg.get(c, 0.0) / sum(kg.values())


def _duty(streams, sid: str) -> float:
    return streams[sid]["duty"]["value"]


def test_the_design_specifications_hold(streams):
    """D-002, D-007, D-011."""
    p = streams["S13"]["flow"]["value"]
    assert p * 8000 / 1000 == pytest.approx(20000, rel=1e-5)
    assert _w(streams["S13"], "NH3") == pytest.approx(0.25, abs=1e-6)
    assert streams["S4"]["flow"]["value"] / p == pytest.approx(0.00025573, rel=1e-4)


def test_the_feed_is_ammonia_1s_product():
    """D-003: S1 is ammonia-1's S60, its inerts kept (H2 and N2 counted with the argon)."""
    nh3 = {s["id"]: s for s in _load("process/flowsheet.yaml", KIT / "processes" / "ammonia-1")["streams"]}["S60"]
    src = nh3["state"]["design"]
    s1 = {s["id"]: s for s in _load("process/flowsheet.yaml")["streams"]}["S1"]["state"]["design"]
    assert s1["temperature"]["value"] == src["temperature"]["value"]
    assert s1["pressure"]["value"] == src["pressure"]["value"]
    x = src["composition"]["values"]
    mine = s1["composition"]["values"]
    assert mine["NH3"] == pytest.approx(x["NH3"], abs=1e-6)
    assert mine["CH4"] == pytest.approx(x["CH4"], rel=1e-3)
    assert mine["AR"] == pytest.approx(x["AR"] + x["H2"] + x["N2"], rel=1e-2)


def test_the_absorber_runs_subcooled(streams):
    """D-004, D-005: 400 kPa(a) at least three times the bubble pressure at A-101's outlet."""
    design = (PROCESS / "DESIGN.md").read_text(encoding="utf-8")
    table = {float(t): float(p) for t, p in re.findall(r"^\| (3\d\d\.\d\d) \| ([0-9.]+) \|", design, flags=re.M)}
    t7 = streams["S7"]["temperature"]["value"]
    below = max(t for t in table if t <= t7)
    above = min(t for t in table if t >= t7)
    p_bubble = table[below] + (table[above] - table[below]) * (t7 - below) / (above - below)
    assert streams["S7"]["pressure"]["value"] / p_bubble > 3.0
    # the tank's product below its atmospheric bubble pressure
    assert table[303.15] < 101.325


def test_specific_consumptions_as_stated(streams):
    """process.yaml and README.md: 0.2501 t NH3, 0.7500 t water, 22.1 kWh cooling, 0.46 kWh power per t."""
    p = streams["S13"]["flow"]["value"]
    assert streams["S1"]["flow"]["value"] / p == pytest.approx(0.2501, abs=5e-5)
    assert streams["S3"]["flow"]["value"] / p == pytest.approx(0.7500, abs=5e-5)
    assert _duty(streams, "Q1") / p * 1000 == pytest.approx(22.1, abs=0.05)
    power = sum(_duty(streams, w) for w in ("W1", "W2", "W3", "W4"))
    assert power / p * 1000 == pytest.approx(0.46, abs=0.005)
    ch4 = _kg(streams["S15"])["CH4"]
    assert ch4 / p * 1e6 == pytest.approx(22.1, abs=0.05)  # g per t
    for text in ("0.2501 t ammonia", "0.7500 t demineralised water", "22.1 kWh"):
        assert text in _text("process.yaml"), text
        assert text in _text("README.md"), text


def test_design_duty_table_matches_the_flowsheet(streams):
    """D-006's table lists every energy stream with the flowsheet's value."""
    design = (PROCESS / "DESIGN.md").read_text(encoding="utf-8")
    table = dict(re.findall(r"^\| ([QW]\d+) \| ([0-9.]+) \|", design, flags=re.M))
    energy = {k for k, v in streams.items() if "duty" in v}
    assert set(table) == energy
    for sid, value in table.items():
        assert float(value) == pytest.approx(_duty(streams, sid), abs=0.001), sid


def test_the_lci_links_ammonia_1_and_counts_the_vent():
    """D-010: the ammonia linked to ammonia-1; the vent's methane an emission; Tier 0 dataset gone."""
    link = _load("lca/mappings.yaml")["exchanges"]["feed:NH3"]["dataset"]
    assert link == {"path": "processes/ammonia-1/lca/dataset.yaml", "product": "product:NH3"}
    flows = {f["key"]: f for f in _load("lca/lca.yaml")["flows"]}
    assert flows["emission:CH4"]["elementary"]["compartment"] == "air"
    assert flows["feed:AIR"]["free"] is True
    assert not (PROCESS / "lca" / "datasets").exists()
    dataset = _load("lca/dataset.yaml")
    assert any(e["key"] == "product:AQ" for e in dataset["exchanges"])


def test_the_consumer_links_this_product():
    """power-generation-1's SCR reagent and waste-incineration-1's SNCR ammonia water (#595) link
    the 25 wt% solution kg for kg."""
    aq = {"path": "processes/ammonium-hydroxide-1/lca/dataset.yaml", "product": "product:AQ"}
    pg = _load("lca/mappings.yaml", KIT / "processes" / "power-generation-1")
    assert pg["exchanges"]["consumable:scr-ammonia"]["dataset"] == aq
    wi = _load("lca/mappings.yaml", KIT / "processes" / "waste-incineration-1")
    assert wi["exchanges"]["feed:NH3W"]["dataset"] == aq


def test_requires_core_1_13_and_is_public():
    assert _load("plant.yaml")["requires"] == "cheme-as-code>=1.13"
    assert _load("process.yaml")["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert "Needs cheme-as-code 1.13.0" in _text("README.md")
