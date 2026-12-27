"""propane-1-3-diol-fermentation-1 (#2064): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core) are read as YAML and checked:

- every reaction balances on C, H, O and N, and PDOF is redox neutral (no oxygen), which is what
  makes 1.5 kmol of the diol per kmol of glucose the ceiling of the route (DESIGN.md D-003);
- the design yield is inside the band US 2004/0152174 A1 claims (more than 35 %, preferably more
  than 40 % by mass) and below the ceiling;
- the glucose per kg of product, recomputed from the yield and the two recoveries that lose the
  diol alone, agrees with the feed of the converged flowsheet;
- every component and every element closes over the plant boundary;
- the broth titre is the 135 g/L of D-004 at the stated broth density, and the cell mass and the
  glycerol are the stated fractions of the diol;
- the product is 99.7 wt% and the contained diol is the capacity process.yaml states;
- the duties of scripts/balance.py give the heat and power per kg that DESIGN.md states;
- the fermenter CO2 is declared biogenic, the feed carbon is biogenic, and the gate-to-gate
  climate result is therefore zero;
- DESIGN.md and README.md quote the flowsheet's figures; registry, coverage, docs and the issue
  forms name the process.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "propane-1-3-diol-fermentation-1"

# US 2004/0152174 A1: the claimed mass-yield band, and the span of its fermenter examples (g/L)
CLAIMED_YIELD_MIN, CLAIMED_YIELD_PREFERRED = 0.35, 0.40
EXAMPLE_TITRE = (130.0, 141.0)
# DESIGN.md D-003, D-004, D-007, D-009: the design point and the recoveries
YIELD = 0.460
TITRE, BROTH_DENSITY = 135.0, 1040.0
CAKE_SOLUTE_LOSS, DIST_RECOVERY = 0.01, 0.98
ELEMENTS = {"C", "H", "O", "N", "S"}


def _load(rel: str, root: Path = PROCESS) -> dict:
    return yaml.safe_load((root / rel).read_text(encoding="utf-8"))


def _text(rel: str) -> str:
    return " ".join((PROCESS / rel).read_text(encoding="utf-8").split())


@pytest.fixture(scope="module")
def sheet() -> dict:
    return _load("process/flowsheet.yaml")


@pytest.fixture(scope="module")
def components() -> dict:
    return {c["id"]: c for c in _load("process/materials.yaml")["components"]}


@pytest.fixture(scope="module")
def streams(sheet: dict) -> dict:
    return {s["id"]: s for s in sheet["streams"]}


def _atoms(formula: str) -> dict[str, float]:
    """The atom counts of a formula, fractional subscripts included (CH1.8O0.5N0.2)."""
    found = re.findall(r"([A-Z][a-z]?)(\d*\.?\d*)", formula)
    return {el: float(n) if n else 1.0 for el, n in found if el}


def _mass(sid: str, streams: dict, components: dict) -> tuple[float, dict[str, float]]:
    """(total kg/h, kg/h by component) of a stream, from whichever basis it carries."""
    state = streams[sid]["state"]["design"]
    total = state["flow"]["value"]
    comp = state["composition"]
    if comp["basis"] == "mole_fraction":
        mm = sum(x * components[c]["molar_mass"] for c, x in comp["values"].items())
        return total, {c: total * x * components[c]["molar_mass"] / mm for c, x in comp["values"].items()}
    assert comp["basis"] == "mass_fraction", sid
    return total, {c: total * x for c, x in comp["values"].items()}


def _boundary(sheet: dict) -> tuple[list[str], list[str]]:
    """The material streams crossing the boundary: (from a feed, to a product)."""
    feeds = {f["id"] for f in sheet["feeds"]}
    products = {p["id"] for p in sheet["products"]}
    ins, outs = [], []
    for s in sheet["streams"]:
        if s.get("kind") == "energy":
            continue
        if s["from"].split(".")[0] in feeds:
            ins.append(s["id"])
        if s["to"].split(".")[0] in products:
            outs.append(s["id"])
    return ins, outs


# --- the reactions ------------------------------------------------------------------------------

def test_every_reaction_balances_on_every_element(components: dict) -> None:
    for rx in _load("process/reactions.yaml")["reactions"]:
        created: dict[str, float] = {}
        for cid, nu in rx["stoichiometry"].items():
            for el, n in _atoms(components[cid]["formula"]).items():
                created[el] = created.get(el, 0.0) + nu * n
        for el, n in created.items():
            assert abs(n) < 1e-5, f"{rx['id']} creates {n:+.3g} {el}"


def test_the_diol_reaction_is_redox_neutral_and_sets_the_ceiling(components: dict) -> None:
    """PDOF uses no oxygen, which is what makes 1.5 kmol/kmol the ceiling of the route (D-003)."""
    pdof = next(r for r in _load("process/reactions.yaml")["reactions"] if r["id"] == "PDOF")
    assert "O2" not in pdof["stoichiometry"]
    assert pdof["stoichiometry"]["PDO"] / -pdof["stoichiometry"]["GLC"] == 1.5
    ceiling = 1.5 * components["PDO"]["molar_mass"] / components["GLC"]["molar_mass"]
    assert ceiling == pytest.approx(0.634, abs=0.001)
    assert YIELD / ceiling == pytest.approx(0.726, abs=0.001)


def test_the_design_yield_is_inside_the_patent_band(sheet: dict, components: dict) -> None:
    sel = next(s for s in sheet["steps"] if s["id"] == "R1")["selectivity"]
    yield_ = sel["products"]["PDO"] * components["PDO"]["molar_mass"] / components["GLC"]["molar_mass"]
    assert yield_ == pytest.approx(YIELD, abs=5e-5)
    assert CLAIMED_YIELD_PREFERRED < yield_ < 1.5 * components["PDO"]["molar_mass"] / components["GLC"]["molar_mass"]
    assert yield_ > CLAIMED_YIELD_MIN


def test_the_selectivities_convert_exactly_the_glucose_they_claim(sheet: dict) -> None:
    """The three extents must add up to the conversion, or core cannot solve the reactor."""
    sel = next(s for s in sheet["steps"] if s["id"] == "R1")["selectivity"]
    per_glucose = {}
    for rx in _load("process/reactions.yaml")["reactions"]:
        product = next(c for c, nu in rx["stoichiometry"].items() if nu > 0 and c in sel["products"])
        per_glucose[product] = rx["stoichiometry"][product] / -rx["stoichiometry"]["GLC"]
    extents = sum(sel["products"][c] / per_glucose[c] for c in sel["products"])
    assert extents == pytest.approx(sel["conversion"], abs=1e-9)


# --- the balance --------------------------------------------------------------------------------

def test_glucose_per_product_follows_from_the_yield_and_the_two_diol_losses(
    streams: dict, components: dict
) -> None:
    """Recomputed from D-003, D-007 and D-009 alone: only the cake and the residue lose diol."""
    _, product = _mass("S18", streams, components)
    _, syrup = _mass("S1", streams, components)
    expected = product["PDO"] / (YIELD * (1 - CAKE_SOLUTE_LOSS) * DIST_RECOVERY)
    assert syrup["GLC"] == pytest.approx(expected, rel=2e-4)


def test_every_component_closes_over_the_boundary(sheet: dict, streams: dict, components: dict) -> None:
    ins, outs = _boundary(sheet)
    into: dict[str, float] = {}
    out_of: dict[str, float] = {}
    for sid in ins:
        for c, kg in _mass(sid, streams, components)[1].items():
            into[c] = into.get(c, 0.0) + kg
    for sid in outs:
        for c, kg in _mass(sid, streams, components)[1].items():
            out_of[c] = out_of.get(c, 0.0) + kg
    # components the reactions make or consume are checked by the element balance below
    made = {c for rx in _load("process/reactions.yaml")["reactions"] for c in rx["stoichiometry"]}
    for c in set(into) | set(out_of):
        if c in made:
            continue
        assert out_of.get(c, 0.0) == pytest.approx(into.get(c, 0.0), rel=5e-3, abs=1.0), c


def test_every_element_closes_over_the_boundary(sheet: dict, streams: dict, components: dict) -> None:
    ins, outs = _boundary(sheet)

    def elements(ids: list[str]) -> dict[str, float]:
        total: dict[str, float] = {}
        for sid in ids:
            for c, kg in _mass(sid, streams, components)[1].items():
                mm = components[c]["molar_mass"]
                for el, n in _atoms(components[c]["formula"]).items():
                    total[el] = total.get(el, 0.0) + kg / mm * n
        return total

    into, out_of = elements(ins), elements(outs)
    assert set(into) <= ELEMENTS and set(out_of) <= ELEMENTS
    for el in set(into) | set(out_of):
        assert out_of.get(el, 0.0) == pytest.approx(into.get(el, 0.0), rel=1e-3), el


def test_the_broth_is_the_stated_titre_cell_mass_and_glycerol(streams: dict, components: dict) -> None:
    total, broth = _mass("S9", streams, components)
    assert EXAMPLE_TITRE[0] <= TITRE <= EXAMPLE_TITRE[1]
    assert broth["PDO"] / total == pytest.approx(TITRE / BROTH_DENSITY, rel=1e-3)
    assert broth["GLY"] / broth["PDO"] == pytest.approx(1 / 9, rel=1e-3)      # D-004
    assert broth["BIO"] / total * BROTH_DENSITY == pytest.approx(15.0, abs=0.2)  # D-005


def test_the_product_grade_and_the_stated_capacity(streams: dict, components: dict) -> None:
    total, product = _mass("S18", streams, components)
    assert product["PDO"] / total == pytest.approx(0.997, abs=0.0005)
    hours = _load("process.yaml")["basis"]["operating_hours_per_year"]
    assert total * hours / 1e6 == pytest.approx(20.0, abs=0.05)
    assert product["PDO"] * hours / 1e6 == pytest.approx(19.95, abs=0.05)
    assert "19.95 kt/a" in _text("process.yaml")


def test_the_cake_keeps_every_cell_and_is_the_stated_wet_composition(
    streams: dict, components: dict
) -> None:
    total, cake = _mass("S12", streams, components)
    _, broth = _mass("S9", streams, components)
    assert cake["BIO"] == pytest.approx(broth["BIO"], rel=1e-6)
    _, feed = _mass("S11", streams, components)   # broth plus the diafiltration wash
    assert cake["H2O"] / feed["H2O"] == pytest.approx(0.047, rel=5e-3)        # D-007
    assert cake["BIO"] / total == pytest.approx(0.250, abs=0.001)
    assert (total - cake["H2O"]) / total == pytest.approx(0.276, abs=0.001)
    assert "25.0 wt% cell mass" in _text("DESIGN.md") and "27.6 wt% non-water" in _text("DESIGN.md")
    assert cake["PDO"] / feed["PDO"] == pytest.approx(CAKE_SOLUTE_LOSS, rel=1e-3)


def test_the_concentrate_leaves_the_evaporator_at_the_stated_water(streams: dict, components: dict) -> None:
    total, conc = _mass("S15", streams, components)
    assert conc["H2O"] / total == pytest.approx(0.25, abs=0.002)              # D-009


def test_the_overall_diol_recovery_is_the_one_design_md_states(streams: dict, components: dict) -> None:
    _, broth = _mass("S9", streams, components)
    _, product = _mass("S18", streams, components)
    assert product["PDO"] / broth["PDO"] == pytest.approx(0.970, abs=0.002)
    assert "97.0 %" in _text("DESIGN.md")


# --- energy, as heuristics ------------------------------------------------------------------------

def test_the_duties_give_the_heat_and_power_per_kg_design_md_states(streams: dict) -> None:
    def duty(sid: str) -> float:
        return streams[sid]["state"]["design"]["duty"]["value"]

    product = streams["S18"]["state"]["design"]["flow"]["value"]
    heat = sum(duty(q) for q in ("Q1", "Q2", "Q3")) / product
    power = sum(duty(w) for w in ("W1", "W2", "W3")) / product
    assert heat == pytest.approx(2.02, abs=0.01)
    assert power == pytest.approx(0.90, abs=0.01)
    assert "2.02 kWh" in _text("DESIGN.md") and "0.90 kWh" in _text("DESIGN.md")
    # the condensers reject what the three heat inputs put in (D-010)
    assert duty("QC2") == pytest.approx(sum(duty(q) for q in ("Q1", "Q2", "Q3")), rel=1e-6)


def test_every_cited_duty_comes_from_the_balance_script(streams: dict) -> None:
    for sid, s in streams.items():
        if s.get("kind") != "energy":
            continue
        source = s["state"]["design"]["duty"]["source"]
        assert source.startswith("scripts/balance.py"), sid


# --- the inventory ---------------------------------------------------------------------------------

def test_the_fermentation_co2_is_biogenic_and_the_gate_result_is_zero() -> None:
    lca = _load("lca/lca.yaml")
    co2 = next(f for f in lca["flows"] if f["key"] == "emission:CO2")
    assert co2["elementary"]["origin"] == "biogenic"
    assert lca["carbon_accounting"]["content"]["feed:SUG"]["biogenic_fraction"] == 1.0
    row = re.search(r"\| Climate change \| kg CO2-eq \| ([-\d.]+) \|", _text("lca/results.md").replace(" |", " |"))
    assert row and float(row.group(1)) == 0.0


def test_the_inventory_is_per_kg_of_product_not_of_contained_diol() -> None:
    lca = _load("lca/lca.yaml")
    assert lca["functional_unit"] == {"product": "PROD", "amount": 1, "unit": "kg"}
    assert "99.7 wt% product" in " ".join(lca["goal"].split())


# --- the folder is named where the library expects it ------------------------------------------------

def test_registry_coverage_docs_and_issue_forms_name_the_process() -> None:
    chemicals = yaml.safe_load((KIT / "chemicals" / "chemicals.yaml").read_text(encoding="utf-8"))
    entry = next(c for c in chemicals["chemicals"] if c["slug"] == "propanediol-1-3")
    assert entry["formula"] == "C3H8O2" and entry["cas"] == "504-63-2"
    coverage = yaml.safe_load((KIT / "coverage.yaml").read_text(encoding="utf-8"))
    covered = next(e for e in coverage["entries"] if e["id"] == "propanediol-1-3")
    assert covered["covered_by"][0]["process"] == "propane-1-3-diol-fermentation-1"
    # not ranked yet, so the table shows "-" in the rank column (ADR 0073)
    assert covered.get("rank") is None
    assert "| - | `propanediol-1-3`" in (KIT / "docs" / "coverage.md").read_text(encoding="utf-8")
    forms = list((KIT / ".github" / "ISSUE_TEMPLATE").glob("*.yml"))
    naming = [f for f in forms if "propane-1-3-diol-fermentation-1" in f.read_text(encoding="utf-8")]
    assert len(naming) == 4, [f.name for f in naming]


def test_readme_states_the_ceiling_and_the_design_point() -> None:
    readme = _text("README.md")
    assert "0.634 kg/kg" in readme and "0.460 kg/kg" in readme
    assert "ASSUMED" in readme
