"""propylene-pdh-1 (#624): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core, the duties given by core's
conversion steps or by scripts/balance.py) are read as YAML, and the statements the folder makes
in DESIGN.md, process.yaml and lca/ are checked against them:

- the design specifications hold (480 kt/a, 0.40 mol hydrogen per mol hydrocarbon at the reactor
  inlet, the flue gas's and the regenerator vent's oxygen);
- the reactor train converts about 31 % of its propane per pass, 90 % of it to propylene, and
  the dehydrogenation is an equilibrium step at 873.15 K and 150 kPa(a);
- the specific consumptions stated in DESIGN.md and process.yaml follow from the streams;
- the product key, unit and grade the consumers link stay stable, the consumers link the
  generated dataset and the Tier 1 dataset is gone; the allocation is energy with its curated rule;
- the process is public with CC-BY-4.0 and requires cheme-as-code 1.13.
"""

from __future__ import annotations

import math
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "propylene-pdh-1"
CONSUMERS = {
    "acrylic-acid-1": "feed:C3",
    "acrylonitrile-1": "feed:C3",
    "2-ethylhexanol-1": "feed:C3",
    "propylene-oxide-1": "feed:PRF",
}


def _load(rel: str, root: Path = PROCESS) -> dict:
    return yaml.safe_load((root / rel).read_text(encoding="utf-8"))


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


def _per_t(streams, sid: str) -> float:
    return streams[sid]["flow"]["value"] / streams["S23"]["flow"]["value"] * 1000.0


def test_the_design_specifications_hold(streams, comps):
    assert streams["S23"]["flow"]["value"] * 8000 / 1000 == pytest.approx(480000, rel=1e-4)
    n4 = _kmol(streams["S4"], comps)
    h2 = n4["H2"]
    assert h2 / (sum(n4.values()) - h2) == pytest.approx(0.40, rel=1e-4)
    for sid, o2 in (("S33", 0.03), ("S36", 0.02)):
        assert streams[sid]["composition"]["values"]["O2"] == pytest.approx(o2, rel=1e-3)


def test_the_train_is_equilibrium_limited(sheet, streams, comps):
    steps = {s["id"]: s for s in sheet["steps"]}
    assert steps["R102"]["reactor"] == "equilibrium" and steps["R102"]["reactions"] == ["DH"]
    assert steps["R101"]["reactor"] == "conversion"
    assert streams["S7"]["temperature"]["value"] == 873.15
    assert streams["S7"]["pressure"]["value"] == 150
    n5, n7 = _kmol(streams["S5"], comps), _kmol(streams["S7"], comps)
    converted = n5["C3H8"] - n7["C3H8"]
    to_propylene = n7["C3H6"] - n5.get("C3H6", 0.0)
    assert converted / n5["C3H8"] == pytest.approx(0.313, abs=0.002)
    assert to_propylene / converted == pytest.approx(0.900, abs=0.001)  # SRC-4: 89 to 91 %


def test_the_stated_consumptions_follow_from_the_streams(streams, comps):
    assert _per_t(streams, "S1") == pytest.approx(1187.8, abs=0.5)
    assert _per_t(streams, "S19") == pytest.approx(39.8, abs=0.1)
    power = sum(streams[p]["duty"]["value"] for p in ("P1", "P2", "P3", "P4"))
    assert power / streams["S23"]["flow"]["value"] * 1000 == pytest.approx(862.0, abs=0.5)
    steam = streams["Q6"]["duty"]["value"] / streams["S23"]["flow"]["value"] * 1000
    assert steam == pytest.approx(208.9, abs=0.5)
    co2 = (_kmol(streams["S33"], comps)["CO2"] + _kmol(streams["S36"], comps)["CO2"]) * 44.009
    assert co2 / streams["S23"]["flow"]["value"] * 1000 == pytest.approx(419.5, abs=0.5)
    n23 = _kmol(streams["S23"], comps)
    assert n23["C3H6"] / sum(n23.values()) == pytest.approx(0.996, abs=0.0005)
    # the duty core writes for R101 matches the script's Q2 (core compares them)
    assert streams["Q2"]["duty"]["provenance"] == "assumed"
    assert streams["Q6"]["duty"]["provenance"] == "calculated"


def test_the_splitter_reflux_is_the_stage_by_stage_design():
    """D-014: the heat pump (scripts/balance.py) is sized on the reflux that scripts/c402_column.py
    shows reaches the split, above the stage-by-stage minimum of about 18.7 (the former 15 was
    below it)."""
    import re

    def const(script: str, name: str) -> float:
        text = (PROCESS / "scripts" / script).read_text(encoding="utf-8")
        return float(re.search(rf"^{name} = ([0-9.]+)", text, re.M).group(1))

    reflux = const("balance.py", "C402_REFLUX")
    assert reflux == const("c402_column.py", "R_DESIGN") == 20.5
    assert reflux >= 1.05 * 18.7
    assert const("c402_column.py", "N_DESIGN") == 175


def test_the_deethaniser_is_the_stage_by_stage_design(sheet, streams):
    """D-015: C-401's reboiler and condenser (scripts/balance.py) are scripts/c401_column.py's
    Peng-Robinson column at its design; the former boil-up (13.4 MW) could not strip the ethane
    to the split's 0.1 % at any stage count."""
    import re

    text = (PROCESS / "scripts" / "c401_column.py").read_text(encoding="utf-8")

    def const(name: str) -> float:
        return float(re.search(rf"^{name} = ([0-9.]+)", text, re.M).group(1))

    assert (const("N_DESIGN"), const("FEED_DESIGN"), const("R_DESIGN")) == (100, 11, 19.0)
    assert "c401_column.solve(c401_column.N_DESIGN" in (PROCESS / "scripts" / "balance.py").read_text(encoding="utf-8")
    c401 = next(s for s in sheet["steps"] if s["id"] == "C401")
    top = c401["recovery"]["outlets"]["top"]
    assert top["C2H6"] == 0.999 and top["C3H6"] == 0.0054 and top["C3H8"] == 0.0014
    assert streams["Q4"]["duty"]["value"] == pytest.approx(18826.8, abs=1.0)  # above the stripping limit, about 16 MW
    assert streams["Q11"]["duty"]["value"] > 10000.0  # the refrigerated condenser at reflux 19 and its compressor


def test_the_product_key_stays_and_the_consumers_link_the_generated_dataset():
    process = _load("process.yaml")
    main = [o for o in process["chemistry"]["outputs"] if o["role"] == "main-product"]
    assert main == [main[0]] and main[0]["chemical"] == "propylene"
    assert main[0]["inventory_key"] == "product:propylene"
    dataset = _load("lca/dataset.yaml")
    product = next(e for e in dataset["exchanges"] if e["key"] == "product:propylene")
    assert product["type"] == "product" and product["unit"] == "kg"
    assert not (PROCESS / "lca" / "datasets" / "propylene-propane-dehydrogenation.yaml").exists()
    for consumer, key in CONSUMERS.items():
        links = _load("lca/mappings.yaml", KIT / "processes" / consumer)["exchanges"]
        assert links[key]["dataset"] == {"path": "processes/propylene-pdh-1/lca/dataset.yaml",
                                         "product": "product:propylene"}, consumer


def test_the_allocation_is_energy_with_its_curated_rule():
    study = _load("lca/lca.yaml")["allocation"]
    assert study["method"] == "energy" and set(study["coproducts"]) == {"propylene", "H2", "HPS"}
    shared = _load("lci/mappings.yaml", KIT)["allocation"]["propylene-pdh-1"]
    assert shared == {**shared, "method": "energy", "rule": "physical-energy"}
    links = _load("lca/mappings.yaml")["exchanges"]
    assert links["consumable:caustic-50"]["dataset"]["path"] == "processes/chlor-alkali-1/lca/dataset.yaml"
    assert links["consumable:chlorine"]["dataset"]["product"] == "product:CL2"


def test_the_equilibrium_constant_from_the_materials(comps):
    """The equilibrium constant the materials give at 873.15 K is the order DESIGN.md D-004 uses
    (K about 0.30 with the standard state at 1 atm)."""
    r = 8.314462
    t0, t = 298.15, 873.15

    def h(c):
        ig = comps[c]["ideal_gas"]
        a = ig["cp_R"]
        return ig["dHf_298"] + r * sum(a[i] / (i + 1) * (t ** (i + 1) - t0 ** (i + 1)) for i in range(len(a)))

    def s(c):
        ig = comps[c]["ideal_gas"]
        a = ig["cp_R"]
        return ig["S_298"] + r * (a[0] * math.log(t / t0) + sum(a[i] / i * (t ** i - t0 ** i) for i in range(1, len(a))))

    g = (h("C3H6") - t * s("C3H6")) + (h("H2") - t * s("H2")) - (h("C3H8") - t * s("C3H8"))
    assert math.exp(-g / (r * t)) == pytest.approx(0.300, abs=0.005)


def test_public_and_core_version():
    process = _load("process.yaml")
    assert process["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert _load("plant.yaml")["requires"] == "cheme-as-code>=1.13"
