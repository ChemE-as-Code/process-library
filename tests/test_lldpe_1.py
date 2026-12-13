"""lldpe-1 (#1514): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated and simulated by core, the duties of
the extruder, chiller and silos given by scripts/balance.py) are read as YAML, and the statements
the folder makes in DESIGN.md, README.md, process.yaml and lca/ are checked against them:

- the design specifications hold (300 kt/a, 6 wt% hexene units, 14 mol% isopentane, 8 mol% O2);
- the molar mass (polymer mass over chain-end hydrogen) is that of DESIGN.md D-005;
- the monomer per t is the stated one and near the POL BREF's LLDPE figure;
- the condensed liquid fraction of the cooled cycle gas is the one the README states;
- every carbon of the fresh feeds is placed;
- the LCI links its producers, isopentane stays a gap;
- the process is public with CC-BY-4.0 and requires cheme-as-code 1.17;
- the gas loop was solved by DWSIM with Peng-Robinson.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "lldpe-1"
POLYMER = ("PEU", "PHU", "HEND")
CARBON = {"C2H4": 2, "C2H6": 2, "C6H12": 6, "IC5": 5, "PEU": 2, "PHU": 6, "CO2": 1}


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
    return streams[sid]["flow"]["value"] / streams["S40"]["flow"]["value"] * 1000.0


def _carbon(state: dict, comps) -> float:
    return sum(CARBON.get(c, 0) * v for c, v in _kmol(state, comps).items())


def test_the_design_specifications_hold(streams, comps):
    """D-002 to D-004, D-007."""
    assert streams["S40"]["flow"]["value"] * 8000 / 1000 == pytest.approx(300_000, rel=1e-3)
    pellets = _kg(streams["S40"], comps)
    assert pellets["PHU"] / sum(pellets.values()) == pytest.approx(0.06, rel=1e-3)
    cycle = _kmol(streams["S16"], comps)
    total = sum(cycle.values())
    assert cycle["IC5"] / total == pytest.approx(0.14, rel=1e-3)
    assert cycle["H2"] / total == pytest.approx(0.036, rel=1e-3)
    assert cycle["N2"] / total == pytest.approx(0.394, rel=1e-3)
    flue = _kmol(streams["S45"], comps)
    assert flue["O2"] / sum(flue.values()) == pytest.approx(0.08, rel=1e-3)


def test_molar_mass(streams, comps):
    """D-005: every chain ended by hydrogen, Mn about 31 850 g/mol, DP about 1090."""
    n = _kmol(streams["S40"], comps)
    mass = sum(n[c] * comps[c]["molar_mass"] for c in POLYMER)
    assert mass / n["HEND"] == pytest.approx(31_850, rel=0.01)
    assert (n["PEU"] + n["PHU"]) / n["HEND"] == pytest.approx(1090, rel=0.01)


def test_monomer_as_stated(streams):
    """1010 kg of monomer per t (D-003): near the POL BREF's LLDPE top-half average and BAT (1015)."""
    ethylene = _per_t(streams, "S1")
    hexene = _per_t(streams, "S18")
    assert ethylene == pytest.approx(949.0, abs=0.5)
    assert hexene == pytest.approx(60.9, abs=0.2)
    assert ethylene + hexene == pytest.approx(1009.9, abs=0.5)
    assert 1000 <= ethylene + hexene <= 1043


def test_condensed_mode_as_stated(streams):
    """D-004: about 17 wt% of the cooled cycle gas is liquid; the gas leaves the bed at 358 K."""
    liquid = streams["S9"]["flow"]["value"] / streams["S7"]["flow"]["value"]
    assert liquid == pytest.approx(0.166, abs=0.005)
    assert streams["S15"]["temperature"]["value"] == pytest.approx(358.15)
    assert streams["S7"]["temperature"]["value"] == pytest.approx(318.15)


def test_specific_consumptions_as_stated(streams):
    """process.yaml, README.md and DESIGN.md D-008."""
    p = streams["S40"]["flow"]["value"] / 1000.0  # t/h
    power = sum(streams[f"P{i}"]["duty"]["value"] for i in range(1, 10))
    assert power / p == pytest.approx(247.7, abs=0.5)
    assert streams["P8"]["duty"]["value"] / p == pytest.approx(139.5, abs=0.2)
    assert streams["P2"]["duty"]["value"] / p == pytest.approx(90.5, abs=0.2)
    cw = sum(streams[q]["duty"]["value"] for q in ("Q1", "Q2", "Q3", "Q5"))
    assert cw / p == pytest.approx(1205.5, abs=1)
    assert streams["Q1"]["duty"]["value"] / p == pytest.approx(1059.9, abs=0.5)


def test_every_carbon_is_placed(streams, comps):
    """The fresh feeds' carbon leaves in the pellets, the waste, the flue gas and the silo air."""
    c_in = sum(_carbon(streams[s], comps) for s in ("S1", "S18", "S19"))
    c_out = sum(_carbon(streams[s], comps) for s in ("S40", "S37", "S45", "S41"))
    assert c_out == pytest.approx(c_in, rel=1e-3)


def test_gas_loop_simulated_with_peng_robinson():
    """D-009: DWSIM, Peng-Robinson, the polymer sections excluded."""
    simulation = _load("process/simulation.yaml")
    assert "Peng-Robinson" in json.dumps(simulation)
    assert {"R101", "X301", "R401"} <= set(simulation["exclude"])
    run = json.loads((PROCESS / "process" / "simulation-run.json").read_text(encoding="utf-8"))
    assert "DWSIM" in json.dumps(run)


def test_lci_links_and_isopentane_proxy():
    """D-010: ethylene from ethylene-1, 1-hexene from linear-alpha-olefins-1 (product C6), nitrogen
    from asu-1, the pellet water from demineralised-water-1; isopentane counted as isobutane."""
    mappings = _load("lca/mappings.yaml")["exchanges"]
    assert mappings["feed:ETH"]["dataset"] == {"path": "processes/ethylene-1/lca/dataset.yaml", "product": "product:ETHYLENE"}
    assert mappings["feed:C6E"]["dataset"] == {"path": "processes/linear-alpha-olefins-1/lca/dataset.yaml", "product": "product:C6"}
    assert mappings["feed:N2F"]["dataset"]["path"] == "processes/asu-1/lca/dataset.yaml"
    assert mappings["feed:DMW"]["dataset"]["path"] == "processes/demineralised-water-1/lca/dataset.yaml"
    assert mappings["feed:IC5F"]["use"] == "isobutane"
    assert "PROXY" in mappings["feed:IC5F"]["source"]
    for rel in mappings.values():
        if "dataset" in rel:
            assert (KIT / rel["dataset"]["path"]).is_file()


def test_registered_in_coverage():
    coverage = yaml.safe_load((KIT / "coverage.yaml").read_text(encoding="utf-8"))
    entry = next(e for e in coverage["entries"] if e["id"] == "polyethylene") if "entries" in coverage else None
    if entry is None:  # the file's top-level key differs: search every mapping
        text = (KIT / "coverage.yaml").read_text(encoding="utf-8")
        assert "process: lldpe-1" in text
    else:
        assert "lldpe-1" in {c["process"] for c in entry["covered_by"]}


def test_public_and_core_pin():
    manifest = _load("process.yaml")
    assert manifest["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert manifest["maturity"] == "concept"
    assert _load("plant.yaml")["requires"] == "cheme-as-code>=1.17"
    assert "Mn about 32 000" in _text("README.md")
