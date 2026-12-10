"""potassium-tert-butoxide-1 (#418): the folder's hand-written numbers against its own model.

Fast, without core: the flowsheet's calculated streams (written by cheme process propagate), the
materials' molar masses and heat capacities, the recipe and the LCI's inventory are enough to
check what the folder states by hand (DESIGN.md D-004 to D-012):

- the charge holds 8.6 mol of tert-butanol per mol of potassium, and the make-up is
  tert-butanol-1's dry product as delivered (issue #587, D-018): no sieve unit, no water feed;
- the hand duties (Q7, Q8, Q9, Q13) follow from the streams they name, Q1 is the recipe's
  heat-up, Q6 the dryer model's; the dryer's nitrogen bleed sets SP201's split;
- every assumed temperature of a mixed stream is the adiabatic mix of its inlets, and R-101's
  jacket is checked against the tempered water's log-mean;
- no tert-butanol condenser sees a coolant below the alcohol's freezing point (298.3 K): every
  cooling duty is on the tempered-water loop at 303 K or above, and the frozen-vent hazard and its
  trips are recorded (review of PR #420);
- Q6 is core's dryer duty to its written precision, not a stale copy, and the dryer's numbers in
  DESIGN.md are core's (review of PR #420);
- the heating media stay below the temperature limits the design states;
- every energy flow reaches the LCI: each utility's total per kg is the sum of its energy streams
  and is what DESIGN.md and process.yaml state;
- the yield and the assay stated hold and carry their caveats;
- the vent capacity's basis and the rate sensitivity are recorded, and the criticality classes
  DESIGN.md states as possible without a TD24 are those core's `criticality()` gives; with core,
  the screening and the largest cooling-failure release over the batch;
- the recipe's batch size times its batches gives 1000 t/a and the flowsheet's rate;
- di-tert-butyl-dicarbonate-1 links this product kg for kg; the process is public with CC-BY-4.0.
"""

from __future__ import annotations

import csv
import math
from pathlib import Path

import plant_lists
import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "potassium-tert-butoxide-1"


def _yaml(rel: str) -> dict:
    return yaml.safe_load((PROCESS / rel).read_text(encoding="utf-8"))


def _text(rel: str) -> str:
    return " ".join((PROCESS / rel).read_text(encoding="utf-8").split())


@pytest.fixture(scope="module")
def model():
    materials = {c["id"]: c for c in _yaml("process/materials.yaml")["components"]}
    streams = {s["id"]: s for s in _yaml("process/flowsheet.yaml")["streams"]}
    return materials, streams


def _state(model, sid: str) -> dict:
    return model[1][sid]["state"]["design"]


def _flow(model, sid: str) -> float:
    return _state(model, sid)["flow"]["value"]


def _temperature(model, sid: str) -> float:
    return _state(model, sid)["temperature"]["value"]


def _duty(model, qid: str) -> float:
    return _state(model, qid)["duty"]["value"]


def _kmol(model, sid: str) -> dict[str, float]:
    materials = model[0]
    state = _state(model, sid)
    flow, comp = state["flow"]["value"], state["composition"]
    if comp["basis"] == "mole_fraction":
        mm = sum(x * materials[k]["molar_mass"] for k, x in comp["values"].items())
        return {k: flow / mm * x for k, x in comp["values"].items()}
    return {k: flow * w / materials[k]["molar_mass"] for k, w in comp["values"].items()}


def _mcp(model, sid: str) -> float:
    """kJ/(K h) from the components' liquid heat capacities."""
    return sum(n * model[0][k].get("liquid_heat_capacity", 0.0) for k, n in _kmol(model, sid).items() if n)


def _mix(model, *sids: str) -> float:
    return sum(_mcp(model, s) * _temperature(model, s) for s in sids) / sum(_mcp(model, s) for s in sids)


def _psat_tba(model, t: float) -> float:
    vp = model[0]["TBA"]["vapour_pressure"]
    return 100.0 * 10 ** (vp["a"] - vp["b"] / (t + vp["c"]))  # kPa


def _recipe() -> dict:
    return _yaml("process/recipe.yaml")


def _cycle_h(model) -> float:
    recipe = _recipe()
    batches = _flow(model, "S15") * recipe["hours_per_year"]["value"] / recipe["batch_size"]["value"]
    return recipe["hours_per_year"]["value"] / batches


def test_charge_ratio_and_dry_make_up(model):
    """D-004, D-018: 8.6 mol of tert-butanol per mol of potassium in the charge (Organic Syntheses,
    Coll. Vol. 4, 132); the make-up is tert-butanol-1's dry product with its composition."""
    ratio = _kmol(model, "S9")["TBA"] / _kmol(model, "S2")["K"]
    assert ratio == pytest.approx(8.6, abs=0.01)
    assert "8.60 kmol of tert-butanol per kmol" in _text("DESIGN.md")
    producer = yaml.safe_load((KIT / "processes" / "tert-butanol-1" / "process" / "flowsheet.yaml").read_text(encoding="utf-8"))
    s12 = next(s for s in producer["streams"] if s["id"] == "S12")["state"]["design"]["composition"]
    s3 = _state(model, "S3")["composition"]
    assert s3["basis"] == s12["basis"]
    for comp in ("TBA", "H2O"):
        assert s3["values"][comp] == pytest.approx(s12["values"][comp], abs=1e-6), comp
    water = _kmol(model, "S3")["H2O"] * model[0]["H2O"]["molar_mass"] / _flow(model, "S3")
    assert water == pytest.approx(0.0004, abs=0.00005)
    # the alkoxide's share of the solution, within US 4 577 045 A's 10-18 wt%
    s10 = _kmol(model, "S10")
    share = s10["KOTBU"] * model[0]["KOTBU"]["molar_mass"] / _flow(model, "S10")
    assert share == pytest.approx(0.167, abs=0.001) and 0.10 < share < 0.18
    assert "16.7 wt%" in _text("DESIGN.md") and "16.7 wt%" in _text("process.yaml")


def test_no_sieve_unit_and_no_water_feed(model):
    """Issue #587 (D-018): the drying is tert-butanol-1's, counted once; this plant has no sieve
    unit, no water feed and no regeneration condensate, and the make-up's water is what R101
    takes to KOH (WAT's extent is the water fed)."""
    flowsheet = _yaml("process/flowsheet.yaml")
    ids = {x["id"] for part in ("feeds", "products", "steps", "streams") for x in flowsheet[part]}
    for gone in ("TBAW", "WW", "A001", "S4", "S5", "S7", "Q10", "Q11", "Q12", "P4"):
        assert gone not in ids, gone
    assert not (PROCESS / "scripts" / "makeup_drying.py").exists()
    assert "A-001" not in {e["tag"] for e in plant_lists.entries(PROCESS, "equipment")}
    inventory = _inventory()
    assert "feed:TBAW" not in inventory and "product:WW" not in inventory
    assert _kmol(model, "S10")["KOH"] == pytest.approx(_kmol(model, "S6")["H2O"], rel=1e-3)
    assert "## D-018 Dry tert-butanol bought as delivered" in (PROCESS / "DESIGN.md").read_text(encoding="utf-8")


def test_hand_duties_follow_the_streams(model):
    """D-008, D-009."""
    cycle = _cycle_h(model)
    q7 = (_mcp(model, "S14") * (433.15 - 313.15) + 2000 * 120 / cycle) / 3600
    assert _duty(model, "Q7") == pytest.approx(q7, abs=0.01)
    n16 = _kmol(model, "S16")["TBA"]
    q8 = n16 * (141.0 * (433.15 - 355.45) + 39070 + 246.4 * (355.45 - 308.15)) / 3600 + 1.845
    assert _duty(model, "Q8") == pytest.approx(q8, abs=0.01)
    k = _kmol(model, "S1")["K"]
    q9 = k * (29.6 * (336.65 - 298.15) + 2270 + 32.03 * (353.15 - 336.65)) / 3600
    assert _duty(model, "Q9") == pytest.approx(q9, abs=0.001)
    q13 = _mcp(model, "S21") * (_temperature(model, "S21") - _temperature(model, "S24")) / 3600
    assert _duty(model, "Q13") == pytest.approx(q13, abs=0.01)
    # P3's vacuum pump share is what Q8 adds
    assert "1.845 kW" in _state(model, "Q8")["duty"]["source"] and "1.845 kW" in _state(model, "P3")["duty"]["source"]


def test_dryer_bleed_sets_the_alcohol_loss(model):
    """D-008: 10 Nm3 of nitrogen a batch leaves E-201 saturated with tert-butanol at 308.15 K."""
    flowsheet = _yaml("process/flowsheet.yaml")
    split = next(s for s in flowsheet["steps"] if s["id"] == "SP201")["split"]["loss"]
    y = _psat_tba(model, 308.15) / 101.325
    assert _psat_tba(model, 308.15) == pytest.approx(10.32, abs=0.01)
    lost = 10 / 22.414 * y / (1 - y)  # kmol a batch
    vapour = _kmol(model, "S16")["TBA"] * _cycle_h(model)
    assert split == pytest.approx(lost / vapour, rel=0.002)
    consumable = _yaml("lca/lca.yaml")["consumables"][0]
    assert "DR-101's bleed during the drying (10 Nm3" in consumable["source"]


def test_assumed_temperatures_are_the_adiabatic_mixes(model):
    assert _temperature(model, "S8") == pytest.approx(_mix(model, "S6", "S19"), abs=0.02)
    assert _temperature(model, "S21") == pytest.approx(_mix(model, "S12", "S18"), abs=0.02)
    recipe = _recipe()
    heat = next(op for up in recipe["unit_procedures"] for op in up["operations"] if op["id"] == "heat")
    assert heat["temperatures"][0] == _temperature(model, "S8")
    # the vent header: both inlets at the condensers' 308.15 K
    assert _temperature(model, "S23") == _temperature(model, "S20") == 308.15


def test_jacket_on_the_log_mean_of_the_cooling_water(model):
    """Lesson of the wave-2 reviews: the jacket's coolant temperature is the log-mean equivalent
    of the cooling water's supply and return at the reaction temperature."""
    flowsheet = _yaml("process/flowsheet.yaml")
    cw = next(p for p in flowsheet["products"] if p["id"] == "CW")["utility"]
    t_in, t_out = cw["supply_temperature"]["value"], cw["return_temperature"]["value"]
    tp = _temperature(model, "S9")
    lmtd = ((tp - t_in) - (tp - t_out)) / math.log((tp - t_in) / (tp - t_out))
    jacket = next(u for u in _recipe()["unit_procedures"] if u["id"] == "REACT")["vessel"]["jacket"]
    assert jacket["coolant_temperature"] == pytest.approx(tp - lmtd, abs=0.01)
    # the vent condenser stays above tert-butanol's freezing point (298.3 K)
    r101 = next(s for s in flowsheet["steps"] if s["id"] == "R101")
    assert r101["batch"]["vent"]["condenser"]["temperature"] > 298.3 + 5


def test_heating_media_below_the_stated_limits(model):
    """D-008: MP steam (453 K) below the alkoxide's sublimation at 493 K and 0.13 kPa and its
    melting point 529 K; the dryer at 433 K; the still on LP steam (412 K)."""
    flowsheet = _yaml("process/flowsheet.yaml")
    feeds = {f["id"]: f for f in flowsheet["feeds"]}
    mps = feeds["MPS"]["utility"]["supply_temperature"]["value"]
    lps = feeds["LPS"]["utility"]["supply_temperature"]["value"]
    assert mps < 493.15 < 529.15 and lps < mps
    d101 = next(s for s in flowsheet["steps"] if s["id"] == "D101")["dryer"]
    assert d101["temperature"] < mps
    assert "below the alkoxide's sublimation at 493 K" in _text("DESIGN.md")
    # the alkoxide's vapour pressure at the dryer: Clausius-Clapeyron between Wikipedia's points
    slope = math.log(0.13332 / 0.001) / (1 / 413.15 - 1 / 493.15)
    p433 = 0.001 * math.exp(slope * (1 / 413.15 - 1 / 433.15))
    assert p433 == pytest.approx(0.004, abs=0.0005)


def _inventory() -> dict[str, list[str]]:
    with (PROCESS / "lca" / "inventory.csv").open(encoding="utf-8") as fh:
        return {r["key"]: r for r in csv.DictReader(fh)}


def test_every_energy_flow_reaches_the_lci(model):
    """Library ADR 0035: each utility's per-kg total is its energy streams' sum, as stated."""
    _, streams = model
    product = _flow(model, "S15")
    inventory = _inventory()
    expect = {
        "product:CW": ({"Q2", "Q3", "Q5", "Q7", "Q8", "Q13"}, 1.403),
        "feed:LPS": ({"Q1", "Q4", "Q9", "Q14"}, 0.964),
        "feed:MPS": ({"Q6"}, 0.357),
        "feed:POWER": ({"P1", "P2", "P3"}, 0.171),
    }
    for key, (ids, per_kg) in expect.items():
        node = key.split(":")[1]
        found = {
            s["id"] for s in streams.values()
            if s.get("kind") == "energy" and (s["from"].startswith(node + ".") or s["to"].startswith(node + "."))
        }
        assert found == ids, key
        total = sum(_duty(model, q) for q in ids) / product
        assert total == pytest.approx(per_kg, abs=0.0006), key
        assert float(inventory[key]["quantity"]) == pytest.approx(total, rel=1e-3), key
        assert f"{per_kg:.3f} kWh" in _text("DESIGN.md"), key
        assert f"{per_kg:.3f} kWh" in _text("process.yaml"), key


def test_yield_and_assay_as_stated(model):
    materials, _ = model
    product = _kmol(model, "S15")
    mass = _flow(model, "S15")
    assay = product["KOTBU"] * materials["KOTBU"]["molar_mass"] / mass
    assert assay == pytest.approx(0.9961, abs=0.00005)
    assert product["KOH"] * materials["KOH"]["molar_mass"] / mass == pytest.approx(0.0009, abs=0.00005)
    on_k = product["KOTBU"] / _kmol(model, "S1")["K"]
    assert on_k == pytest.approx(0.9982, abs=0.0005)
    on_tba = product["KOTBU"] / _kmol(model, "S3")["TBA"]
    assert on_tba == pytest.approx(0.904, abs=0.0005)
    for rel in ("process.yaml", "DESIGN.md", "README.md"):
        text = _text(rel)
        assert "99.61 wt%" in text and "upper bound" in text, rel
        assert "99.8 % on potassium" in text or "99.82 % on potassium" in text, rel
        assert "90.4 %" in text, rel


def _hazard() -> dict:
    return next(s for s in _yaml("process/flowsheet.yaml")["steps"] if s["id"] == "R101")["hazard"]


def test_vent_capacity_basis_and_sensitivity_are_recorded():
    """D-006, D-011, D-015: the vent's 400 m3/h (ASSUMED; 200 m3/h before D-015) covers every
    accumulation up to the 11.3 % limit (not up to the content's boiling point: k/5 exceeds it
    without boiling, review of PR #505), so it rests on the accumulation trip; its basis in the
    node's source, the rate sensitivity recorded as a design finding; no TD24 estimated."""
    hazard = _hazard()
    assert hazard["vent_capacity"] == 400 and hazard["provenance"] == "assumed"
    assert "rests on the dosing's trip" in hazard["source"] and "1.86 times 200" not in hazard["source"]
    assert "**The vent therefore rests on the accumulation trip of the next bullet**" in _text("DESIGN.md")
    assert "It does not cover every accumulation up to the content's boiling point" in _text("DESIGN.md")
    assert "td24" not in hazard and "mtt" not in hazard
    # the normal peak before the vent condenser, from the recipe's rate past it
    past = 0.3817  # mol/s, cheme process recipe
    y308 = 10.32 / 101.325
    wet = past * (1 - y308) / (1 - 0.656) / 1000 * 8.314 * 348.15 / 101.325 * 3600
    assert wet == pytest.approx(102.5, abs=0.1)
    assert "102.5 m3/h" in hazard["source"] and "133.4 m3/h" in hazard["source"]
    design = _text("DESIGN.md")
    assert "| k (design) | 3.09 % | 350.1 K | 0.743 h | 38.36 m3/h | 133.4 m3/h, 0.67 of the vent |" in design
    assert "| k/10 | 29.6 % | 366.9 K |" in design and "| k/100 | 85.1 % | 399.9 K |" in design
    assert "**Design finding:**" in design and "emergency relief" in design
    assert "**Loss of the flare**" in design and "**Water and potassium**" in design


def test_criticality_classes_without_td24_are_cores():
    """The classes DESIGN.md states as possible are those core's criticality() can give."""
    pytest.importorskip("chemeascode")
    from chemeascode.domains.safety.reaction_hazards import criticality

    mtt = 355.45
    for mtsr, stated in ((350.14, "classes 1 (TD24 above the MTT), 2 (TD24 between the MTSR and the MTT) or 5 (TD24 below the MTSR)"), (366.9, "classes 3 (TD24 above the MTSR), 4 or 5")):
        possible = {criticality(mtsr, mtt, td24) for td24 in (300.0, 340.0, 352.0, 360.0, 380.0, 450.0)}
        assert str(sorted(possible)) and stated in _text("DESIGN.md")
        numbers = {int(c) for c in stated.replace(",", " ").split() if c.isdigit()}
        assert possible == numbers, mtsr


def test_core_screens_the_reactor():
    pytest.importorskip("chemeascode")
    from chemeascode.domains.chemistry.thermochemistry import R
    from chemeascode.domains.process.model import load
    from chemeascode.domains.process.recipe import hours_per_batch
    from chemeascode.domains.process.stirred_tank import solve_node, vent_gas_rate
    from chemeascode.domains.safety.reaction_hazards import screen

    report = screen(PROCESS)
    entry = next(e for e in report.entries if e.node == "R101")
    assert entry.mtsr == pytest.approx(350.14, abs=0.01)
    assert entry.mtt == pytest.approx(355.45, abs=0.01)
    assert entry.accumulation == pytest.approx(0.0309, abs=0.0001)
    assert entry.adiabatic_rise == pytest.approx(60.2, abs=0.05)
    gas = entry.gas_release
    assert gas["per_batch"] and gas["rate_m3_h"] == pytest.approx(133.4, abs=0.1)
    assert gas["noncondensable_m3_h"] == pytest.approx(38.36, abs=0.01)
    assert gas["capacity_ratio"] == pytest.approx(133.4 / 400, abs=0.0005)
    # core 1.12.0 (ADR 0069, D-015): the largest release over the batch is above the one at the
    # end of the dosing that D-011 took as the largest; with the dry make-up (D-018) at 0.424 h
    over = gas["largest_over_batch"]
    assert over["rate_m3_h"] == pytest.approx(179.4, abs=0.05)
    assert over["time_s"] / 3600 == pytest.approx(0.424, abs=0.001)
    assert over["rate_m3_h"] / 400 == pytest.approx(0.448, abs=0.0005)
    assert not [f for f in report.findings if f.level in ("warning", "error")]
    # the largest non-condensable release over the batch is at core's worst moment
    process, _ = load(PROCESS)
    fs = process.flowsheet
    case = fs.default_case()
    hours = hours_per_batch(process, case)
    item = process.nodes["R101"]
    inlets = [s for s in fs.streams if s.kind == "material" and (e := process.ends(s)[1]) is not None and e.node == "R101"]
    solved, _ = solve_node(process, item, inlets, case)
    best = max(
        (hours * vent_gas_rate(process, item, p.moles, p.mtsr(), solved.pressure) * R * p.mtsr() / solved.pressure * 3600, p.time)
        for p in solved.cooling_profile
    )
    assert best[0] == pytest.approx(38.36, abs=0.01) and best[1] == pytest.approx(10800.0, abs=1.0)


def test_recipe_basis_gives_1000_t_per_year(model):
    """D-002, D-003, D-018: the nominal 1000 t/a; the same potassium with the dry make-up makes
    1001.4 t/a."""
    recipe = _recipe()
    rate = _flow(model, "S15")
    assert rate * recipe["hours_per_year"]["value"] / 1000 == pytest.approx(1001.4, rel=0.0005)
    assert plant_lists.basis_value(_yaml("process/design-basis.yaml")["capacity"], "kotbu_t_per_year", "kotbu") == 1000
    batches = rate * recipe["hours_per_year"]["value"] / recipe["batch_size"]["value"]
    assert batches == pytest.approx(1202.5, abs=0.1)  # D-003
    assert _cycle_h(model) == pytest.approx(6.586, abs=0.001)
    assert "6.586 h" in _text("DESIGN.md") and "1202 batches" in _text("process.yaml")


def test_property_sources_are_registered():
    """ADR 0037: the package values have a register row that names the package, version, method
    and underlying work and does not call them open data."""
    register = next(line for line in (PROCESS / "DESIGN.md").read_text(encoding="utf-8").splitlines() if line.startswith("| SRC-9 |"))
    for name in ("chemicals` 1.5.2", "thermo` 0.6.1", "DIPPR_PERRY_8E", "Perry's", "CRC", "NIST", "CoolProp"):
        assert name in register, name
    assert "not open data" in register
    assert "SRC-9" in _text("process/materials.yaml")


def test_downstream_links_this_product():
    """D-014: di-tert-butyl-dicarbonate-1's feed:KOTBU links this product kg for kg."""
    boc = yaml.safe_load((KIT / "processes" / "di-tert-butyl-dicarbonate-1" / "lca" / "mappings.yaml").read_text(encoding="utf-8"))
    link = boc["exchanges"]["feed:KOTBU"]["dataset"]
    assert link == {"path": "processes/potassium-tert-butoxide-1/lca/dataset.yaml", "product": "product:KOTBU"}
    dataset = _yaml("lca/dataset.yaml")
    assert any(e["key"] == "product:KOTBU" and e["unit"] == "kg" for e in dataset["exchanges"])
    mine = _yaml("lca/mappings.yaml")["exchanges"]
    assert mine["feed:TBAF"]["dataset"] == {"path": "processes/tert-butanol-1/lca/dataset.yaml", "product": "product:TBAP"}
    assert "feed:K" not in mine  # potassium metal stays a gap (D-012)


def test_requires_core_1_12_and_is_public():
    """tert-butanol's melting_point (D-016) needs core 1.12.0."""
    assert _yaml("plant.yaml")["requires"] == "cheme-as-code>=1.12"
    assert _yaml("process.yaml")["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert "Needs cheme-as-code 1.12.0" in _text("README.md")


FREEZING_TBA = 298.3  # K, tert-butanol's fusion point (NIST WebBook, SRC-9)


def test_no_tert_butanol_condenser_on_coolant_below_its_freezing_point(model):
    """Review of PR #420: a condenser's tube wall runs close to its coolant's temperature (E-104's
    gas is 90 mol% hydrogen, its film coefficient low), so the coolant's supply, not only the
    condensate's outlet, must stay above tert-butanol's freezing point. Every cooling duty goes to
    the tempered-water loop (CW) at 303 K or above; the site's cooling water at 298 K serves only
    the loop's exchanger."""
    flowsheet = _yaml("process/flowsheet.yaml")
    cw = next(p for p in flowsheet["products"] if p["id"] == "CW")
    supply = cw["utility"]["supply_temperature"]["value"]
    approach = cw["utility"]["min_approach"]["value"]
    assert supply >= 303.0 and supply - FREEZING_TBA >= 4.8
    assert "Tempered water" in cw["title"]
    # E-104 and every condensate on CW leave at or above the supply plus the minimum approach
    r101 = next(s for s in flowsheet["steps"] if s["id"] == "R101")
    assert r101["batch"]["vent"]["condenser"]["temperature"] >= supply + approach
    for sid in ("S6", "S11", "S17", "S24"):
        assert _temperature(model, sid) >= supply + approach, sid
    # the vent's gas is mostly hydrogen: the reason the wall follows the coolant
    assert _kmol(model, "S11")["H2"] / sum(_kmol(model, "S11").values()) > 0.85
    # every energy stream to a cooling utility goes to the tempered loop
    _, streams = model
    coolers = {s["id"] for s in streams.values() if s.get("kind") == "energy" and s["to"].startswith("CW.")}
    assert coolers == {"Q2", "Q3", "Q5", "Q7", "Q8", "Q13"}
    # the design basis: the loop for every cooling duty, the site's water for its exchanger only
    utilities = {u["name"]: u for u in _yaml("process/design-basis.yaml")["utilities"]}
    tw, site = utilities["Tempered water"], utilities["Cooling water"]
    assert plant_lists.basis_value(tw, "supply_K", "supply_temperature") == supply
    assert plant_lists.basis_value(tw, "return_K", "return_temperature") == cw["utility"]["return_temperature"]["value"]
    assert plant_lists.basis_value(site, "supply_K", "supply_temperature") < FREEZING_TBA and "exchanger only" in site["use"]
    for duty in ("the still's condenser", "E-201", "E-202"):
        assert duty in tw["use"], duty
    # D-016: R-101's jacket and its vent condenser E-104 on their own hydrocarbon loop (U-302),
    # at the same 303/313 K, no water in the metal's vessel
    htf = utilities["R-101 heat-transfer fluid"]
    def supply_return(u):
        return (plant_lists.basis_value(u, "supply_K", "supply_temperature"),
                plant_lists.basis_value(u, "return_K", "return_temperature"))

    assert supply_return(htf) == supply_return(tw)
    for duty in ("vent condenser E-104", "R-101's jacket"):
        assert duty in htf["use"], duty
    assert "E-104" not in tw["use"] and "every cooling duty of the plant but R-101's (D-016)" in tw["use"]
    # the equipment list puts each tert-butanol condenser and R-101's jacket on a 303/313 K loop
    equipment = {e["tag"]: e for e in plant_lists.entries(PROCESS, "equipment")}
    for tag in ("E-201", "E-202", "C-101"):
        notes = equipment[tag]["notes"]
        assert "tempered water 303/313 K" in notes and "on cooling water" not in notes.lower(), tag
    for tag in ("E-104", "R-101"):
        notes = equipment[tag]["notes"]
        assert "U-302's hydrocarbon heat-transfer fluid at 303/313 K" in notes, tag
        assert "tempered water" not in notes and "on cooling water" not in notes.lower(), tag
    assert "U-301" in equipment and "U-302" in equipment
    # the hazard review covers the frozen vent condenser, its trips and the relief for it
    design = _text("DESIGN.md")
    assert "**A blocked vent: frozen E-104.**" in design
    for words in ("high R-101 pressure", "differential pressure across E-104", "sized for a blocked vent",
                  "low supply temperature alarming and tripping the dosing"):
        assert words in design, words
    assert "neither at its outlet temperature nor at its coolant's supply temperature" in design  # L-9
    assert "the tempered-water loop's supply limit against the condensers' wall temperatures" in design


def test_jacket_coolant_is_the_loops_log_mean(model):
    """Review of PR #420: R-101's jacket moved to the tempered water with its condensers; the
    recipe's coolant temperature and the jacket's capacity stated follow."""
    jacket = next(u for u in _recipe()["unit_procedures"] if u["id"] == "REACT")["vessel"]["jacket"]
    assert jacket["coolant_temperature"] == pytest.approx(308.36, abs=0.005)
    assert "tempered water enters the jacket at 303.15 K" in jacket["source"]
    assert "removes 249.2 kW" in _text("DESIGN.md") and "removes 249.2 kW" in _text("equipment/equipment-list.yaml")


def test_dryer_duty_is_cores_to_its_precision(model, monkeypatch):
    """Review of PR #420: Q6 is assumed, so propagate --check does not see it drift, and core's
    cheme.process-dryer-duty only flags it beyond the flowsheet's tolerance (rel 0.002); this test
    holds it to its written precision. The dryer's numbers DESIGN.md quotes are core's."""
    pytest.importorskip("chemeascode")
    import json

    from typer.testing import CliRunner

    from chemeascode.interfaces.cli import app

    monkeypatch.chdir(PROCESS)
    result = CliRunner().invoke(app, ["process", "crystallizers", "--json"])
    assert result.exit_code == 0, result.output
    unit = next(u for u in json.loads(result.output)["units"] if u["node"] == "D101")
    energy, per_batch = unit["solution"]["energy"], unit["solution"]["per_batch"]
    assert _duty(model, "Q6") == pytest.approx(energy["duty_kW"], abs=1e-4)
    assert f"{energy['duty_kW']:.6g} kW" in _state(model, "Q6")["duty"]["source"]
    design = _text("DESIGN.md")
    for term in ("sensible", "evaporation", "vessel"):
        assert f"{term} {energy[term + '_kJ_h']:.6g}" in design, term
    batch_kg = f"{per_batch['evaporated_kg']:.1f} kg"
    assert batch_kg == "546.4 kg"
    assert f"{batch_kg} a batch" in design and f"the {batch_kg} of vapour" in design
    for stale in ("36424", "546.7 kg", "546.3 kg", "45.1062"):
        assert stale not in design and stale not in _text("process/flowsheet.yaml"), stale
    # the dryer's metal: core's vessel term is the 240 MJ a batch Q7 takes out again
    cycle = _cycle_h(model)
    assert energy["vessel_kJ_h"] * cycle == pytest.approx(240e3, rel=1e-4)
    assert f"= {240e3 / cycle:.0f} kJ/h" in _state(model, "Q7")["duty"]["source"]
    # LCI: the MP steam per kg follows Q6
    assert float(_inventory()["feed:MPS"]["quantity"]) == pytest.approx(_duty(model, "Q6") / _flow(model, "S15"), rel=1e-5)


def test_make_up_water_as_stated(model):
    """Review of PR #420, issue #587: D-004's water in the make-up is S6's (the dry grade's
    0.04 wt%), and the KOH it makes."""
    water = _kmol(model, "S6")["H2O"] * model[0]["H2O"]["molar_mass"]
    assert f"then {water:.4f} kg/h" in _text("DESIGN.md")
    assert water / model[0]["H2O"]["molar_mass"] == pytest.approx(_kmol(model, "S10")["KOH"], rel=2e-3)
