"""polyethylene-1 (#614): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core, the duties given by core's
conversion step or by scripts/balance.py) are read as YAML, and the statements the folder makes
in DESIGN.md, README.md, process.yaml and lca/ are checked against them:

- the design specifications hold (300 kt/a, 1.6 wt% butene units, 59 wt% ethylene units in the
  discharge, 8 mol% O2 in the flare's flue gas);
- the molar mass (polymer mass over chain-end hydrogen) is that of DESIGN.md D-005;
- the monomer per t falls inside the POL BREF's range;
- the specific consumptions stated in process.yaml and README.md follow from the streams;
- every carbon of the fresh feeds is placed (polymer, waste, flare CO2 and unburnt, silo air);
- the LCI links its producers and the Tier 1 dataset is gone;
- the process is public with CC-BY-4.0 and requires cheme-as-code 1.13.
"""

from __future__ import annotations

from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "polyethylene-1"
POLYMER = ("PEU", "PBU", "HEND")
CARBON = {"C2H4": 2, "C2H6": 2, "C4H8": 4, "IC4": 4, "PEU": 2, "PBU": 4, "CO2": 1}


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


def _kmol(state: dict, comps) -> dict[str, float]:
    comp = state["composition"]
    x = {c: v for c, v in comp["values"].items() if v > 0}
    flow = state["flow"]["value"]
    if comp["basis"] == "mole_fraction":
        mw = sum(x[c] * comps[c]["molar_mass"] for c in x)
        return {c: flow / mw * v for c, v in x.items()}
    return {c: flow * v / comps[c]["molar_mass"] for c, v in x.items()}


def _kg(state: dict, comps) -> dict[str, float]:
    return {c: v * comps[c]["molar_mass"] for c, v in _kmol(state, comps).items()}


def _per_t(streams, sid: str) -> float:
    return streams[sid]["flow"]["value"] / streams["S29"]["flow"]["value"] * 1000.0


def _carbon(state: dict, comps) -> float:
    return sum(CARBON.get(c, 0) * v for c, v in _kmol(state, comps).items())


def test_the_design_specifications_hold(streams, comps):
    """D-002 to D-004, D-007."""
    assert streams["S29"]["flow"]["value"] * 8000 / 1000 == pytest.approx(300_000, rel=1e-4)
    pellets = _kg(streams["S29"], comps)
    assert pellets["PBU"] / sum(pellets.values()) == pytest.approx(0.016, rel=1e-3)
    discharge = _kg(streams["S8"], comps)
    assert discharge["PEU"] / sum(discharge.values()) == pytest.approx(0.59, rel=1e-3)
    flue = _kmol(streams["S33"], comps)
    assert flue["O2"] / sum(flue.values()) == pytest.approx(0.08, rel=1e-3)
    assert _per_t(streams, "S3") == pytest.approx(0.24, abs=0.005)  # eco-profile hydrogen


def test_molar_mass(streams, comps):
    """D-005: every chain ended by hydrogen, Mn about 20 100 g/mol, DP about 710."""
    n = _kmol(streams["S29"], comps)
    mass = sum(n[c] * comps[c]["molar_mass"] for c in POLYMER)
    assert mass / n["HEND"] == pytest.approx(20_100, rel=0.01)
    assert (n["PEU"] + n["PBU"]) / n["HEND"] == pytest.approx(710, rel=0.01)


def test_monomer_as_stated(streams):
    """1008.1 kg of monomer per t, the value DESIGN.md D-011, README and the benchmark state.

    POL BREF Table 3.11's 1008 and 1066 kg/t are the averages of the better half and of the 4th
    quartile of 24 plants, not bounds: half of the top-half plants use less. The model lands at
    1008.1 through two ASSUMED values (2 kg/t polymer waste, the 35 % lights purge), so only a
    plausibility band is checked here, not the BREF's group average as a floor."""
    monomer = _per_t(streams, "S1") + _per_t(streams, "S2")
    assert monomer == pytest.approx(1008.1, abs=0.1)
    assert 1000 <= monomer <= 1066  # plausibility band: stoichiometry plus small losses, up to the 4th-quartile average


def test_specific_consumptions_as_stated(streams):
    """process.yaml, README.md and DESIGN.md D-008."""
    p = streams["S29"]["flow"]["value"] / 1000.0  # t/h
    assert _per_t(streams, "S1") == pytest.approx(992.0, abs=0.1)
    assert _per_t(streams, "S2") == pytest.approx(16.1, abs=0.05)
    assert _per_t(streams, "S4") == pytest.approx(0.82, abs=0.01)
    power = sum(streams[f"P{i}"]["duty"]["value"] for i in range(1, 10))
    assert power / p == pytest.approx(293, abs=0.5)
    assert streams["P8"]["duty"]["value"] / p == pytest.approx(179.1, abs=0.1)
    steam = streams["Q2"]["duty"]["value"] + streams["Q4"]["duty"]["value"]
    assert steam / p == pytest.approx(13.7, abs=0.05)
    cw = sum(streams[q]["duty"]["value"] for q in ("Q1", "Q3", "Q5", "Q6"))
    assert cw / p == pytest.approx(1306, abs=1)
    assert streams["Q1"]["duty"]["value"] / p == pytest.approx(1048.7, abs=0.5)


def test_every_carbon_is_placed(streams, comps):
    """D-011: the fresh feeds' carbon leaves in the pellets, the waste, the flue gas and the silo air."""
    c_in = sum(_carbon(streams[s], comps) for s in ("S1", "S2", "S4"))
    c_out = sum(_carbon(streams[s], comps) for s in ("S29", "S35", "S33", "S30"))
    assert c_out == pytest.approx(c_in, rel=1e-4)
    co2 = _kg(streams["S33"], comps)["CO2"] / streams["S29"]["flow"]["value"] * 1000.0
    assert co2 == pytest.approx(21.2, abs=0.1)


def test_lci_links_and_tier1_dataset_removed():
    """D-010: ethylene from ethylene-1, nitrogen from asu-1, the pellet water from
    demineralised-water-1, isobutane from butane-isomerisation-1 and comonomer from 1-butene-1. The Tier 1
    dataset is gone."""
    mappings = _load("lca/mappings.yaml")["exchanges"]
    assert mappings["feed:ETH"]["dataset"] == {"path": "processes/ethylene-1/lca/dataset.yaml", "product": "product:ETHYLENE"}
    assert mappings["feed:N2"]["dataset"]["path"] == "processes/asu-1/lca/dataset.yaml"
    assert mappings["feed:DMW"]["dataset"]["path"] == "processes/demineralised-water-1/lca/dataset.yaml"
    assert mappings["feed:C4E"]["dataset"] == {"path": "processes/1-butene-1/lca/dataset.yaml", "product": "product:C4"}
    assert mappings["feed:IC4"]["dataset"] == {"path": "processes/butane-isomerisation-1/lca/dataset.yaml", "product": "product:IC4P"}
    assert not (PROCESS / "lca" / "datasets").exists()
    for rel in mappings.values():
        if "dataset" in rel:
            assert (KIT / rel["dataset"]["path"]).is_file()


def test_public_and_core_pin():
    manifest = _load("process.yaml")
    assert manifest["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert manifest["maturity"] == "concept"
    assert _load("plant.yaml")["requires"] == "cheme-as-code>=1.13"
    assert "Mn about 20 000 g/mol" in _text("README.md")
