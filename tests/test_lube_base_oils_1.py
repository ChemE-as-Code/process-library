"""lube-base-oils-1: the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core, the temperatures, duties and
fuels given by scripts/balance.py) are read as YAML, and the statements the folder makes in
README.md, process.yaml, DESIGN.md and lca/ are checked against them:

- the feed lumps carry the assay's 1.00 wt% S and 0.17 wt% N; every reaction is balanced;
- the design specification holds (1300 Nm3 H2/m3 of treat gas, hydrogen to the hydrocracker);
- the per-t yields of README.md follow from the streams, the base oils meet the saturates and
  sulfur limits of API Group II in the lumped model;
- the functional unit and multi-functionality decision (D-013): medium neutral base oil, energy
  allocation over seven products, only the medium neutral with an inventory_key; the links to
  refinery-distillation-1 and hydrogen-1 and the H2S on the cut-off exclusion;
- the benchmark KPIs bind the dataset and the process is public with CC-BY-4.0.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "lube-base-oils-1"
ATOMIC = {"C": 12.011, "H": 1.008, "S": 32.06, "N": 14.007, "O": 15.999, "Ar": 39.948}
SATURATE_LUMPS = {"NAP", "PAR", "ISL", "ISM"}


def _load(rel: str, root: Path = PROCESS) -> dict:
    return yaml.safe_load((root / rel).read_text(encoding="utf-8"))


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
def streams() -> dict[str, dict]:
    return {s["id"]: s["state"]["design"] for s in _load("process/flowsheet.yaml")["streams"] if "state" in s}


def _kg_by_component(state: dict, comps) -> dict[str, float]:
    comp, flow = state["composition"], state["flow"]["value"]
    x = {c: v for c, v in comp["values"].items() if v > 0}
    if comp["basis"] == "mass_fraction":
        return {c: flow * v for c, v in x.items()}
    mw = sum(x[c] * comps[c]["molar_mass"] for c in x)
    return {c: flow * v * comps[c]["molar_mass"] / mw for c, v in x.items()}


def _kg(state: dict, comps, element: str | None = None) -> float:
    """The stream's flow in kg/h, or the mass flow of one element in it."""
    kg = _kg_by_component(state, comps)
    if element is None:
        return sum(kg.values())
    return sum(m / comps[c]["molar_mass"] * _atoms(comps[c]["formula"]).get(element, 0) * ATOMIC[element]
               for c, m in kg.items())


def test_feed_carries_the_assay_sulfur_and_nitrogen(streams, comps):
    feed = streams["S1"]
    total = _kg(feed, comps)
    assert total == pytest.approx(100000.0)
    assert 100 * _kg(feed, comps, "S") / total == pytest.approx(1.00, abs=0.005)
    assert 100 * _kg(feed, comps, "N") / total == pytest.approx(0.17, abs=0.002)
    assert 100 * _kg(feed, comps, "H") / total == pytest.approx(12.63, abs=0.02)


def test_reactions_are_balanced(comps):
    for r in _load("process/reactions.yaml")["reactions"]:
        net: dict[str, float] = {}
        for c, nu in r["stoichiometry"].items():
            for el, n in _atoms(comps[c]["formula"]).items():
                net[el] = net.get(el, 0) + nu * n
        assert all(abs(v) < 1e-9 for v in net.values()), r["id"]


def test_treat_gas_spec_holds(streams, comps):
    feed = _kg(streams["S1"], comps)
    h2 = _kg_by_component(streams["S22"], comps)["H2"]
    assert h2 / feed == pytest.approx(0.12559, rel=1e-4)


@pytest.mark.parametrize("sid,per_t", [("S63", 153.0), ("S64", 222.0), ("S65", 124.0), ("S68", 384.0),
                                       ("S67", 105.0), ("S39", 19.0), ("S37", 7.0), ("S41", 8.0),
                                       ("S43", 25.8), ("S42", 105.0)])
def test_readme_yields_follow_the_streams(streams, comps, sid, per_t):
    assert _kg(streams[sid], comps) / 100.0 == pytest.approx(per_t, abs=0.6)


def test_base_oils_are_group_ii_in_the_model(streams, comps):
    """Saturates at least 90 wt-% and sulfur at most 0.03 wt-% (REF BREF 2.3), by lump."""
    total = 0.0
    for sid in ("S63", "S64", "S65"):
        kg = _kg_by_component(streams[sid], comps)
        mass = sum(kg.values())
        total += mass
        saturates = sum(m for c, m in kg.items() if c in SATURATE_LUMPS) / mass
        assert saturates >= 0.90, sid
        assert 100 * _kg(streams[sid], comps, "S") / mass <= 0.03, sid
    # the grades share the base oil yield stated in README.md (about 50 wt-% of the VGO)
    assert total / 100000.0 == pytest.approx(0.498, abs=0.005)


def test_the_hydrogen_cascade_goes_through_dewaxing_first():
    """D-009: all make-up hydrogen to the dewaxing section, its gas back to the recycle loop."""
    links = {s["id"]: (s.get("from"), s.get("to")) for s in _load("process/flowsheet.yaml")["streams"]}
    assert links["S43"] == ("H2.out", "K102.in")
    assert links["S44"] == ("K102.out", "M105.gas")
    assert links["S20"] == ("V103.gas", "M104.dw")
    assert links["S21"] == ("M104.out", "K101.in")


def test_functional_unit_allocation_and_links():
    lca = _load("lca/lca.yaml")
    assert lca["functional_unit"]["product"] == "BO2"
    assert lca["allocation"]["method"] == "energy"
    assert set(lca["allocation"]["coproducts"]) == {"BO1", "BO2", "BO3", "DSL", "NAP", "LPG", "OFFGAS"}
    outputs = _load("process.yaml")["chemistry"]["outputs"]
    keyed = {o["inventory_key"] for o in outputs if o["role"] in ("main-product", "co-product") and "inventory_key" in o}
    assert keyed == {"product:BO2"}
    mappings = _load("lca/mappings.yaml")["exchanges"]
    assert mappings["product:H2S"]["use"] == "acid-gas-to-sulfur-recovery"
    for key, process in (("feed:VGO", "refinery-distillation-1"), ("feed:H2", "hydrogen-1")):
        target = mappings[key]["dataset"]
        assert target["path"].startswith(f"processes/{process}/")
        exchanges = _load(target["path"], KIT)["exchanges"]
        assert any(e["key"] == target["product"] for e in exchanges)
    shared = _load("lci/mappings.yaml", KIT)
    assert shared["allocation"]["lube-base-oils-1"]["method"] == "energy"
    assert shared["proxies"]["pt-alumina-catalyst"]["inputs"][0]["use"] == "platinum"


def test_benchmark_kpis_bind_the_dataset():
    bench = _load("benchmarks/refining.yaml", KIT)
    bound = [d for d in bench["datasets"] if d["process"] == "lube-base-oils-1"]
    assert len(bound) == 1
    kpis = bound[0]["kpis"]
    with_reference = [k for k, v in kpis.items() if "reference" in v]
    assert len(with_reference) >= 3
    assert "no_open_reference" in bench["kpis"]["lube-base-oil-yield"]


def test_requires_core_and_is_public():
    assert _load("plant.yaml")["requires"] == "cheme-as-code>=1.17"
    assert _load("process.yaml")["publication"] == {"status": "public", "license": "CC-BY-4.0"}
