"""vcm-1 (#603): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core and given by
scripts/balance.py) are read as YAML and checked against what the folder states:

- the oxychlorination conversions per reaction are those of US 6 180 841 B1 Example 3;
- the product is 300 kt/a of 99.99+ wt% VCM;
- the HCl balance closes: all the cracker's HCl goes to oxychlorination, 1 % of it is neutralised;
- the specific consumptions and the chlorine balance are the ones DESIGN.md and process.yaml state;
- R-201's and R-101's heat cover the columns; the only steam import is C-402's DWSIM excess (D-016);
- the Tier 1 dataset is gone, pvc-1 links the Tier 2 dataset and the benchmark binds it by its keys.
"""

from __future__ import annotations

from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "vcm-1"


def _load(rel: str, root: Path = PROCESS) -> dict:
    return yaml.safe_load((root / rel).read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def streams() -> dict[str, dict]:
    sheet = _load("process/flowsheet.yaml")
    return {s["id"]: s["state"]["design"] for s in sheet["streams"] if "state" in s}


@pytest.fixture(scope="module")
def materials() -> dict[str, dict]:
    return {c["id"]: c for c in _load("process/materials.yaml")["components"]}


def _kg(streams: dict, materials: dict, sid: str) -> dict[str, float]:
    state = streams[sid]
    flow = float(state["flow"]["value"])
    comp = state["composition"]
    x = {k: float(v) for k, v in comp["values"].items()}
    if comp["basis"] == "mass_fraction":
        return {k: flow * v for k, v in x.items()}
    mass = {k: v * materials[k]["molar_mass"] for k, v in x.items()}
    total = sum(mass.values())
    return {k: flow * v / total for k, v in mass.items()}


def _kmol(streams, materials, sid):
    return {k: v / materials[k]["molar_mass"] for k, v in _kg(streams, materials, sid).items()}


def _duty(streams: dict, sid: str) -> float:
    return float(streams[sid]["duty"]["value"])


def test_example_3_conversions():
    # per mol ethylene converted: 99.12 EDC, 0.13 COx, 0.25 EtCl, 0.10 chloral, 0.40 heavies;
    # 99.0 % of the HCl converted; restated per reaction on the inlet HCl
    reactions = {r["id"]: r for r in _load("process/reactions.yaml")["reactions"]}
    hcl_per_eth = 2 * 0.9912 + 0.0025 + 3 * 0.0010 + 3 * 0.0040
    expect = {"OXC": 2 * 0.9912, "ETC": 0.0025, "CHL": 3 * 0.0010, "OTCE": 3 * 0.0040}
    total = 0.0
    for rid, hcl in expect.items():
        value = reactions[rid]["conversion"]["value"]
        assert value == pytest.approx(0.99 * hcl / hcl_per_eth, rel=1e-4)
        total += value
    assert total == pytest.approx(0.99, abs=1e-6)
    assert reactions["OCMB"]["conversion"]["value"] == pytest.approx(
        0.99 * 0.0013 / hcl_per_eth / 2.863, rel=1e-3)


def test_product(streams, materials):
    product = _kg(streams, materials, "S40")
    total = sum(product.values())
    assert product["VCM"] * 8000 / 1000 == pytest.approx(300000, rel=1e-5)
    assert product["VCM"] / total > 0.9999


def test_hcl_balance(streams, materials):
    made = _kmol(streams, materials, "S37")["HCL"]
    to_oxy = _kmol(streams, materials, "S10")["HCL"]
    assert to_oxy / made == pytest.approx(0.99999, abs=2e-5)
    unconverted = _kmol(streams, materials, "S20")["HCL"]
    assert unconverted / to_oxy == pytest.approx(0.01, rel=1e-3)
    # no HCl crosses the boundary as a product: only as NaCl in the effluent
    assert _kg(streams, materials, "S60").get("HCL", 0.0) == pytest.approx(0.0, abs=1e-6)


def test_specific_consumptions(streams, materials):
    t = _kg(streams, materials, "S40")["VCM"] / 1000
    eth = _kg(streams, materials, "S1")["C2H4"] + _kg(streams, materials, "S11")["C2H4"]
    assert eth / t == pytest.approx(466.6, abs=0.5)
    cl2 = _kg(streams, materials, "S2")["CL2"]
    assert cl2 / t == pytest.approx(595.3, abs=0.5)
    assert _kg(streams, materials, "S12")["O2"] / t == pytest.approx(130.2, abs=0.5)
    naoh = _kg(streams, materials, "S23")["NAOH"] + _kg(streams, materials, "S55")["NAOH"]
    assert naoh / t == pytest.approx(32.5, abs=0.2)
    residues = sum(_kg(streams, materials, "S31").values()) + sum(_kg(streams, materials, "S35").values())
    assert residues / t == pytest.approx(33.0, abs=0.2)
    assert 20 <= residues / t <= 62  # LVOC BREF 11.3.6


def test_chlorine_balance(streams, materials):
    cl = 35.453
    cl_in = _kmol(streams, materials, "S2")["CL2"] * 2 * cl
    vcm = _kmol(streams, materials, "S40")
    cl_out = (vcm["VCM"] + vcm.get("HCL", 0.0) + vcm.get("CLP", 0.0) + 2 * vcm.get("EDC", 0.0)) * cl
    ww = _kmol(streams, materials, "S60")
    cl_out += (ww["NACL"] + 3 * ww.get("CHLR", 0.0) + 2 * ww.get("EDC", 0.0)
               + 3 * ww.get("TCE", 0.0)) * cl
    assert cl_out == pytest.approx(cl_in, rel=1e-4)


def test_steam_integration(streams):
    r201 = sum(_duty(streams, q) for q in ("Q2", "Q3", "Q4", "Q5", "Q6", "Q8"))
    assert r201 == pytest.approx(17269, rel=2e-3)
    assert _duty(streams, "Q2") > 0 and _duty(streams, "Q20") > 0  # R-201's steam fully used, rest to CW
    assert _duty(streams, "Q1") + _duty(streams, "Q20") == pytest.approx(15062.7, rel=2e-3)
    sheet = _load("process/flowsheet.yaml")
    # one steam import (D-016): the DWSIM diagnostic's C-402 reboiler (6534 kW) less Q5
    steam = [f for f in sheet["feeds"] if f.get("utility", {}).get("kind") == "steam"]
    assert [f["id"] for f in steam] == ["MPS"]
    assert _duty(streams, "Q21") == pytest.approx(6534 - _duty(streams, "Q5"), abs=1.0)


def test_tier1_dataset_removed_and_consumer_linked():
    assert not (PROCESS / "lca" / "datasets").exists() or not list((PROCESS / "lca" / "datasets").glob("*.yaml"))
    pvc = _load("processes/pvc-1/lca/mappings.yaml", KIT)["exchanges"]["feed:VCMF"]["dataset"]
    assert pvc == {"path": "processes/vcm-1/lca/dataset.yaml", "product": "product:VCMP"}
    dataset_id = _load("lca/dataset.yaml")["id"]
    bench = _load("benchmarks/chlorinated-organics.yaml", KIT)
    binding = [d for d in bench["datasets"] if d["process"] == "vcm-1"]
    assert len(binding) == 1 and binding[0]["dataset"] == dataset_id
