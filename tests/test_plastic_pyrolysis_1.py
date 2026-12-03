"""plastic-pyrolysis-1 (#647): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core and given by
scripts/balance.py) are read as YAML and checked against what the folder states:

- the bales' composition meets the DKR 323-2 limits the entry cites (polyolefins >= 90 % of the
  dry matter, PET < 5 %);
- the raw oil is 69 % of the dry feed (JRC 2026), the element balance of the plant closes;
- the cracking reactions balance exactly and PP and the wax take the PE slate per CH2;
- the fuel gas and the export gas add up to the clean gas, the kiln's duty is the 10 % reading;
- the waste is free, the caustic and the nitrogen link their Atlas producers, the Tier 1 dataset
  is gone and the benchmark binds the Tier 2 dataset by its keys.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "plastic-pyrolysis-1"
ATOMIC = {"C": 12.011, "H": 1.008, "O": 15.999, "N": 14.007, "Cl": 35.45, "Ar": 39.948,
          "Si": 28.085, "Na": 22.990}


def _load(rel: str, root: Path = PROCESS) -> dict:
    return yaml.safe_load((root / rel).read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def streams() -> dict[str, dict]:
    sheet = _load("process/flowsheet.yaml")
    return {s["id"]: s["state"]["design"] for s in sheet["streams"] if "state" in s}


@pytest.fixture(scope="module")
def materials() -> dict[str, dict]:
    return {c["id"]: c for c in _load("process/materials.yaml")["components"]}


def _atoms(formula: str) -> dict[str, int]:
    out: dict[str, int] = {}
    for element, count in re.findall(r"([A-Z][a-z]?)(\d*)", formula):
        out[element] = out.get(element, 0) + int(count or 1)
    return out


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


def _elements(kg: dict[str, float], materials: dict) -> dict[str, float]:
    out: dict[str, float] = {}
    for k, m in kg.items():
        mm = materials[k]["molar_mass"]
        for e, n in _atoms(materials[k]["formula"]).items():
            out[e] = out.get(e, 0.0) + m / mm * n * ATOMIC[e]
    return out


FEEDS = ("S1", "S8", "S21", "S22", "S28")
OUTLETS = ("S3", "S12", "S18", "S24", "S27", "S32")


def test_bales_meet_the_cited_specification(streams):
    x = streams["S1"]["composition"]["values"]
    dry = 1.0 - x["H2O"]
    assert (x["PEU"] + x["PPU"]) / dry >= 0.90
    assert x["PET"] / dry < 0.05
    assert x["PEU"] / x["PPU"] == pytest.approx(2.5, rel=0.01)


def test_oil_yield_is_jrc_central_value(streams):
    dry = float(streams["S1"]["flow"]["value"]) * (1.0 - streams["S1"]["composition"]["values"]["H2O"])
    oil = float(streams["S18"]["flow"]["value"])
    assert oil / dry == pytest.approx(0.69, abs=0.002)


def test_plant_element_balance_closes(streams, materials):
    inn: dict[str, float] = {}
    out: dict[str, float] = {}
    for sid in FEEDS:
        for e, v in _elements(_kg(streams, materials, sid), materials).items():
            inn[e] = inn.get(e, 0.0) + v
    for sid in OUTLETS:
        for e, v in _elements(_kg(streams, materials, sid), materials).items():
            out[e] = out.get(e, 0.0) + v
    for e in inn:
        assert out.get(e, 0.0) == pytest.approx(inn[e], rel=1e-3, abs=0.05), e


def test_cracking_reactions_balance_and_share_the_slate(materials):
    reactions = {r["id"]: r for r in _load("process/reactions.yaml")["reactions"]}
    for rid, r in reactions.items():
        net: dict[str, float] = {}
        for comp, nu in r["stoichiometry"].items():
            for e, n in _atoms(materials[comp]["formula"]).items():
                net[e] = net.get(e, 0.0) + nu * n
        assert all(abs(v) < 1e-9 for v in net.values()), rid
    pe = reactions["CRACK_PE"]["stoichiometry"]
    for rid, key, factor in (("CRACK_PP", "PPU", 1.5), ("CRACK_WAX", "WAX", 15.0)):
        st = reactions[rid]["stoichiometry"]
        for comp, nu in pe.items():
            if comp != "PEU":
                assert st[comp] == pytest.approx(nu * factor, rel=1e-9), (rid, comp)


def test_fuel_and_export_gas_split_the_clean_gas(streams):
    clean = float(streams["S25"]["flow"]["value"])
    fuel = float(streams["S26"]["flow"]["value"])
    export = float(streams["S27"]["flow"]["value"])
    assert fuel + export == pytest.approx(clean, rel=1e-4)
    assert fuel / clean == pytest.approx(0.3289, abs=0.001)


def test_lca_scope_links_and_tier_1_gone():
    lca = _load("lca/lca.yaml")
    flows = {f["key"]: f for f in lca["flows"]}
    assert flows["feed:MPO"].get("free") is True
    assert lca["functional_unit"]["product"] == "OIL"
    assert lca["allocation"]["method"] == "energy"
    maps = _load("lca/mappings.yaml")["exchanges"]
    assert maps["feed:NAOH"]["dataset"]["path"] == "processes/chlor-alkali-1/lca/dataset.yaml"
    assert maps["feed:N2"]["dataset"]["path"] == "processes/asu-1/lca/dataset.yaml"
    assert not (PROCESS / "lca" / "datasets").exists()
    dataset_id = _load("lca/dataset.yaml")["id"]
    bench = _load("benchmarks/chemical-recycling.yaml", KIT)
    binding = next(d for d in bench["datasets"] if d["process"] == "plastic-pyrolysis-1")
    assert binding["dataset"] == dataset_id
    assert binding["kpis"]["pyrolysis-oil-yield"]["expression"] == "product:OIL / feed:MPO"
