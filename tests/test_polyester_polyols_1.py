"""polyester-polyols-1 (#1511): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core) are read as YAML.

- hydroxyl number, acid number and number-average molar mass of the polyol agree, as stated and as
  counted from the flowsheet's product stream;
- the monomers and the water of reaction per kg are recomputed from the target molar mass and end
  groups alone and compared with the flowsheet, the glycol loss as the difference;
- the elements close over the battery limit;
- the feed ratios, conversions and conditions are those of US 4 845 266 A, Comparative Example A;
- the heat balance, the recipe's rate, the utility levels, the coolers' approach to the
  cooling water (E-103 at 6 kPa(a) above all) and the LCI's completeness;
- the lci/open screening estimate the entry differs from is still there.
"""

from __future__ import annotations

import csv
import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "polyester-polyols-1"
ATOMS = {"C": 12.011, "H": 1.008, "O": 15.999}
KOH = 56100.0
OH_NUMBER, ACID_NUMBER = 55.2, 0.8
CHARGE = {"AA": 92.28, "EG": 28.94, "BDO": 20.99}  # US 4 845 266 A, Comparative Example A


def _load(rel: str) -> dict:
    return yaml.safe_load((PROCESS / rel).read_text(encoding="utf-8"))


def _text(rel: str) -> str:
    return " ".join((PROCESS / rel).read_text(encoding="utf-8").split())


def _atoms(formula: str) -> dict[str, int]:
    return {el: int(n) if n else 1 for el, n in re.findall(r"([A-Z][a-z]?)(\d*)", formula)}


@pytest.fixture(scope="module")
def sheet() -> dict:
    return _load("process/flowsheet.yaml")


@pytest.fixture(scope="module")
def components() -> dict[str, dict]:
    return {c["id"]: c for c in _load("process/materials.yaml")["components"]}


@pytest.fixture(scope="module")
def states(sheet) -> dict[str, dict]:
    return {s["id"]: s["state"]["design"] for s in sheet["streams"]}


@pytest.fixture(scope="module")
def kmol(components, states) -> dict[str, dict[str, float]]:
    """kmol per kg of polyol of each component in each material stream."""
    polyol = states["S17"]["flow"]["value"]
    out = {}
    for sid, state in states.items():
        if "flow" not in state:
            continue
        x = state["composition"]["values"]
        if state["composition"]["basis"] == "mole_fraction":
            mean = sum(v * components[c]["molar_mass"] for c, v in x.items())
            out[sid] = {c: state["flow"]["value"] / polyol * v / mean for c, v in x.items()}
        else:
            out[sid] = {c: state["flow"]["value"] / polyol * v / components[c]["molar_mass"] for c, v in x.items()}
    return out


def test_formulas_and_the_reaction_close(components):
    for cid, comp in components.items():
        mass = sum(ATOMS[el] * n for el, n in _atoms(comp["formula"]).items())
        assert comp["molar_mass"] == pytest.approx(mass, abs=1e-3), cid
    reaction = _load("process/reactions.yaml")["reactions"][0]
    for el in ATOMS:
        assert sum(n * _atoms(components[c]["formula"]).get(el, 0) for c, n in reaction["stoichiometry"].items()) == 0


def test_hydroxyl_number_acid_number_and_molar_mass_agree(kmol):
    polyol = kmol["S17"]
    # the glycols and the acid left in the product stream are the chain ends (DESIGN.md D-004)
    oh = 2 * (polyol["EG"] + polyol["BDO"]) * KOH
    acid = 2 * polyol["AA"] * KOH
    assert oh == pytest.approx(OH_NUMBER, abs=0.02)
    assert acid == pytest.approx(ACID_NUMBER, abs=0.002)
    chains = polyol["EG"] + polyol["BDO"] + polyol["AA"]
    assert 1 / chains == pytest.approx(KOH * 2 / (OH_NUMBER + ACID_NUMBER), rel=1e-3)
    assert KOH * 2 / (OH_NUMBER + ACID_NUMBER) == pytest.approx(2004, abs=0.5)
    basis = _load("process/design-basis.yaml")["products"][0]["purity"]
    assert "hydroxyl number 55.2 and acid number 0.8" in basis and "2004 g/mol" in basis


def test_monomers_and_reaction_water_follow_from_molar_mass_and_end_groups(components, kmol):
    """Per kg of polyol, without the flowsheet: k kmol of repeat units, glycol and acid ends."""
    mw = {c: v["molar_mass"] for c, v in components.items()}
    mn = KOH * 2 / (OH_NUMBER + ACID_NUMBER)
    dry = 1 - 0.0004  # 0.04 wt% water
    ends = 2 * dry / mn  # kmol of chain ends
    acid = ends * ACID_NUMBER / (OH_NUMBER + ACID_NUMBER) / 2  # kmol of unreacted diacid
    glycol = ends * OH_NUMBER / (OH_NUMBER + ACID_NUMBER) / 2  # kmol of glycol beyond the units
    bdo_ratio = (CHARGE["BDO"] / mw["BDO"]) / (CHARGE["AA"] / mw["AA"])

    def unit_mass(units: float) -> float:
        bdo_ends = bdo_ratio * (3 * units + acid) - units
        return units * mw["EBA"] + acid * mw["AA"] + bdo_ends * mw["BDO"] + (glycol - bdo_ends) * mw["EG"]

    lo, hi = 0.0, 0.01
    for _ in range(80):
        units = (lo + hi) / 2
        lo, hi = (units, hi) if unit_mass(units) < dry else (lo, units)
    aa, water = 3 * units + acid, 6 * units
    bound_glycol = 3 * units + glycol
    fed_glycol = aa * (CHARGE["EG"] / mw["EG"] + CHARGE["BDO"] / mw["BDO"]) / (CHARGE["AA"] / mw["AA"])

    assert kmol["S1"]["AA"] == pytest.approx(aa, rel=1e-3)
    assert kmol["S2"]["EG"] + kmol["S3"]["BDO"] == pytest.approx(fed_glycol, rel=1e-3)
    made = kmol["S19"]["H2O"] + kmol["S17"]["H2O"]
    assert made == pytest.approx(water, rel=1e-3)
    loss = (fed_glycol - bound_glycol) * mw["EG"]  # kg per kg, a small difference
    assert loss == pytest.approx(0.00526, abs=5e-5)
    assert kmol["S19"]["EG"] * mw["EG"] == pytest.approx(loss, abs=5e-5)
    assert "5.26 g of glycol per kg" in _text("DESIGN.md")
    assert water * mw["H2O"] == pytest.approx(0.191, abs=5e-4)


def test_elements_close_over_the_battery_limit(components, kmol):
    for el in ATOMS:
        def kg(streams, el=el):
            return sum(n * _atoms(components[c]["formula"]).get(el, 0) for s in streams for c, n in kmol[s].items())
        assert kg(("S1", "S2", "S3")) == pytest.approx(kg(("S17", "S19")), rel=2e-5), el


def test_recipe_and_conditions_are_the_patents(sheet, states, kmol, components):
    ratios = sheet["specs"][0]["vary"]["with"]
    assert ratios["S2"] == pytest.approx(CHARGE["EG"] / CHARGE["AA"], abs=1e-6)
    assert ratios["S3"] == pytest.approx(CHARGE["BDO"] / CHARGE["AA"], abs=1e-6)
    for sid in ("S7", "S10", "S13", "S15"):
        assert states[sid]["temperature"]["value"] == pytest.approx(483.15)  # 210 C
    assert states["S13"]["pressure"]["value"] == pytest.approx(6.0)  # 60 mbar
    # the vacuum starts at an acid number of 30
    mass = sum(n * components[c]["molar_mass"] for c, n in kmol["S10"].items())
    assert 2 * kmol["S10"]["AA"] * KOH / mass == pytest.approx(30, abs=0.1)
    # CS 200 893 B1, Example 3: 0.15 wt% ethylene glycol in the distillate
    dist = {c: n * components[c]["molar_mass"] for c, n in kmol["S12"].items()}
    assert dist["EG"] / sum(dist.values()) == pytest.approx(0.0015, abs=1e-5)


def test_batches_make_the_year_average_rate(states):
    recipe = _load("process/recipe.yaml")
    ops = recipe["unit_procedures"][0]["operations"]
    cycle = sum(op["duration"]["value"] for op in ops)
    assert cycle == pytest.approx(30)
    assert sum(op["duration"]["value"] for op in ops if op["kind"] == "react") == pytest.approx(24)
    batches = recipe["hours_per_year"]["value"] / cycle
    assert batches == pytest.approx(264)
    rate = states["S17"]["flow"]["value"]
    assert recipe["batch_size"]["value"] * batches / 7920 == pytest.approx(rate, rel=1e-4)
    assert rate * 7920 / 1000 == pytest.approx(5000, rel=1e-4)


def test_specific_consumptions_and_heat(states):
    polyol = states["S17"]["flow"]["value"]
    for sid, value in {"S1": 0.776, "S2": 0.243, "S3": 0.177, "S19": 0.196}.items():
        assert states[sid]["flow"]["value"] / polyol == pytest.approx(value, abs=6e-4), sid
    duty = {sid: s["duty"]["value"] for sid, s in states.items() if "duty" in s}
    oil = sum(duty[q] for q in ("Q1", "Q2", "Q3", "Q6"))
    cooling = sum(duty[q] for q in ("Q4", "Q5", "Q7", "Q8"))
    power = sum(duty[p] for p in ("P1", "P2", "P3"))
    assert oil / polyol == pytest.approx(0.311, abs=6e-4)
    assert cooling / polyol == pytest.approx(0.250, abs=6e-4)
    assert power / polyol == pytest.approx(0.025, abs=6e-4)
    # evaporating the distillate and vacuum water alone, at 2.26 MJ/kg, is a floor for Q3 + Q6
    water = states["S12"]["flow"]["value"] + states["S18"]["flow"]["value"]
    assert duty["Q3"] + duty["Q6"] > water * 2260 / 3600 * 0.9
    # the omitted steel and heat losses are stated with their estimate (D-008)
    design = _text("DESIGN.md")
    assert "0.011 kWh/kg" in design and "0.007 kWh/kg" in design and "0.311 kWh/kg" in design


def test_heating_and_cooling_levels(sheet):
    oil = next(f for f in sheet["feeds"] if f["id"] == "HOTOIL")["utility"]
    assert oil["return_temperature"]["value"] - oil["min_approach"]["value"] >= 483.15
    for sid in ("R101", "R102"):
        step = next(s for s in sheet["steps"] if s["id"] == sid)
        assert 483.15 < step["hazard"]["mtt"] < oil["supply_temperature"]["value"], sid


def _cooling_water(sheet, duty: str) -> dict:
    """The utility data of the cooling-water terminal an energy stream ends at."""
    terminal = next(s for s in sheet["streams"] if s["id"] == duty)["to"].split(".")[0]
    utility = next(p for p in sheet["products"] if p["id"] == terminal)["utility"]
    assert utility["kind"] == "cooling_water"
    return {k: utility[k]["value"] for k in ("supply_temperature", "return_temperature", "min_approach")}


def test_vacuum_condenser_keeps_its_approach_to_the_cooling_water(sheet, states):
    """E-103 (D-008): at 6 kPa(a) water condenses at 309.3 K, too close to a 308.15 K return."""
    from chemicals.iapws import iapws95_Tsat

    water = _cooling_water(sheet, "Q7")
    approach = water["min_approach"]
    assert approach >= 5
    saturation = iapws95_Tsat(states["S14"]["pressure"]["value"] * 1000)
    assert saturation == pytest.approx(309.31, abs=0.02)
    # glycol only raises the condensing temperature, so pure water's is the closest plateau
    assert saturation - water["return_temperature"] >= approach
    condensate = states["S18"]["temperature"]["value"]
    assert condensate < saturation
    assert condensate - water["supply_temperature"] >= approach - 1e-6
    # the design basis states the same utility
    basis = next(u for u in _load("process/design-basis.yaml")["utilities"] if u["name"] == "Cooling water to the vacuum condenser")
    for key in ("supply_temperature", "return_temperature"):
        assert basis[key]["value"] == water[key], key
    assert "303.15 K water outlet" in _text("DESIGN.md")


@pytest.mark.parametrize(("duty", "hot_in", "hot_out"), [("Q4", "S11", "S11"), ("Q5", "S11", "S12"), ("Q8", "S15", "S16")])
def test_other_coolers_keep_their_approach(sheet, states, duty, hot_in, hot_out):
    """E-101 condenses at the column's head temperature, S11; the others are counter-current."""
    water = _cooling_water(sheet, duty)
    assert states[hot_in]["temperature"]["value"] - water["return_temperature"] >= water["min_approach"]
    assert states[hot_out]["temperature"]["value"] - water["supply_temperature"] >= water["min_approach"]


def test_every_terminal_is_in_the_lci_and_the_manifest(sheet):
    with (PROCESS / "lca" / "inventory.csv").open(encoding="utf-8") as fh:
        keys = {row["key"] for row in csv.DictReader(fh)}
    terminals = {f"feed:{f['id']}" for f in sheet["feeds"]} | {f"product:{p['id']}" for p in sheet["products"]}
    assert terminals <= keys
    manifest = _load("process.yaml")
    listed = {c["inventory_key"] for group in manifest["chemistry"].values() for c in group}
    assert terminals | {"consumable:catalyst", "consumable:nitrogen"} == listed
    mappings = _load("lca/mappings.yaml")["exchanges"]
    for key, process in {"feed:AAF": "adipic-acid-1", "feed:EGF": "ethylene-glycol-1", "feed:BDOF": "1-4-butanediol-1"}.items():
        path = mappings[key]["dataset"]["path"]
        assert path.startswith(f"processes/{process}/") and (KIT / path).exists(), key


def test_status_is_honest_and_the_screening_estimate_is_kept():
    manifest = _load("process.yaml")
    assert manifest["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert manifest["maturity"] == "concept" and manifest["validation"]["status"] == "unreviewed"
    assert "polyester-polyol-poly-ethylene-adipate" in _text("DESIGN.md")
    assert "id: polyester-polyol-poly-ethylene-adipate" in (KIT / "lci/open/chemicals-organics-b3.yaml").read_text(encoding="utf-8")
