"""hydrocracking-1 (#651): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core, the temperatures, duties and
fuels given by scripts/balance.py) are read as YAML, and the statements the folder makes in
README.md, process.yaml, DESIGN.md and lca/ are checked against them:

- the feed lumps carry the assay's 1.00 wt% S and 0.17 wt% N; every reaction is balanced;
- the design specifications hold (bleed 2.5 % of the fresh feed, 1500 Nm3 H2/m3 of treat gas);
- the per-t yields of README.md follow from the streams;
- the functional unit and multi-functionality decision (D-010): diesel, energy allocation over
  seven products, only the diesel and the bleed with an inventory_key; the links to
  refinery-distillation-1 and hydrogen-1 and the H2S on the cut-off exclusion; the Tier 1 dataset
  is gone;
- the process is public with CC-BY-4.0 and requires cheme-as-code 1.13.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "hydrocracking-1"
ATOMIC = {"C": 12.011, "H": 1.008, "S": 32.06, "N": 14.007, "O": 15.999, "Ar": 39.948}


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


def _kg(state: dict, comps, element: str | None = None) -> float:
    """The stream's flow in kg/h, or the mass flow of one element in it."""
    comp, flow = state["composition"], state["flow"]["value"]
    x = {c: v for c, v in comp["values"].items() if v > 0}
    if comp["basis"] == "mass_fraction":
        kg = {c: flow * v for c, v in x.items()}
    else:
        mw = sum(x[c] * comps[c]["molar_mass"] for c in x)
        kg = {c: flow * v * comps[c]["molar_mass"] / mw for c, v in x.items()}
    if element is None:
        return sum(kg.values())
    return sum(m / comps[c]["molar_mass"] * _atoms(comps[c]["formula"]).get(element, 0) * ATOMIC[element]
               for c, m in kg.items())


def test_feed_carries_the_assay_sulfur_and_nitrogen(streams, comps):
    feed = streams["S1"]
    total = _kg(feed, comps)
    assert total == pytest.approx(200000.0)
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


def test_specs_hold(streams, comps):
    feed = _kg(streams["S1"], comps)
    assert _kg(streams["S43"], comps) / feed == pytest.approx(0.025, rel=1e-4)
    h2 = streams["S26"]
    x = h2["composition"]["values"]
    mw = sum(v * comps[c]["molar_mass"] for c, v in x.items())
    h2_kg = h2["flow"]["value"] * x["H2"] * comps["H2"]["molar_mass"] / mw
    assert h2_kg / feed == pytest.approx(0.14491, rel=1e-4)


@pytest.mark.parametrize("sid,per_t", [("S40", 285.0), ("S39", 508.0), ("S38", 106.0), ("S37", 51.0),
                                       ("S48", 29.0), ("S46", 13.0), ("S43", 25.0), ("S50", 8.0),
                                       ("S24", 29.1), ("S51", 85.0)])
def test_readme_yields_follow_the_streams(streams, comps, sid, per_t):
    assert _kg(streams[sid], comps) / 200.0 == pytest.approx(per_t, abs=0.6)


def test_functional_unit_allocation_and_links():
    lca = _load("lca/lca.yaml")
    assert lca["functional_unit"]["product"] == "DSL"
    assert lca["allocation"]["method"] == "energy"
    assert set(lca["allocation"]["coproducts"]) == {"DSL", "KERO", "HN", "LN", "LPG", "OFFGAS", "UCO"}
    outputs = _load("process.yaml")["chemistry"]["outputs"]
    keyed = {o["inventory_key"] for o in outputs if o["role"] in ("main-product", "co-product") and "inventory_key" in o}
    assert keyed == {"product:DSL", "product:UCO"}
    mappings = _load("lca/mappings.yaml")["exchanges"]
    assert mappings["product:H2S"]["use"] == "acid-gas-to-sulfur-recovery"
    for key, process in (("feed:VGO", "refinery-distillation-1"), ("feed:H2", "hydrogen-1")):
        target = mappings[key]["dataset"]
        assert target["path"].startswith(f"processes/{process}/")
        exchanges = _load(target["path"], KIT)["exchanges"]
        assert any(e["key"] == target["product"] for e in exchanges)
    shared = _load("lci/mappings.yaml", KIT)
    assert shared["allocation"]["hydrocracking-1"]["method"] == "energy"
    assert not (PROCESS / "lca" / "datasets").exists()


def test_requires_core_1_13_and_is_public():
    assert _load("plant.yaml")["requires"] == "cheme-as-code>=1.13"
    assert _load("process.yaml")["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert "Needs cheme-as-code 1.13.0" in _text("process.yaml")
