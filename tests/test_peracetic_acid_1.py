"""peracetic-acid-1 (#1448): the folder's stated numbers against its own flowsheet.

Fast and without core. The streams are read as YAML and compared with the reaction's
stoichiometry, the grade (US 9,573,893 B2 Example 8) and the statements of DESIGN.md:

- per kg of peracetic acid 0.790 kg acetic acid and 0.447 kg hydrogen peroxide react and 0.237 kg
  water forms;
- mass closes, the water of the 50 wt% peroxide included;
- the streams carry the approach to the equilibrium (14.5 wt%, analysed) of their own point: 97 %
  after the ageing tanks, 99.1 % after the stirred product tank, so 14.36 wt% is dispatched, and
  every place that states the grade or the contained peracetic acid says so;
- the dispatched product meets the ASSUMED design target of 14.3 wt% (and the other limits, 40 CFR
  158.350 on the nominal contents), the ageing tanks alone do not, every place that states the target
  gives the same one, and suppliers' typical results are not called limits;
- the oxygen vents follow from the patent's storage loss over 85 weeks (week 1 to week 86);
- each vessel's conversions, reaction heat, oxygen and cooling duty belong to that extent, and the
  heat still to be released after dispatch is stated, not booked;
- the equilibrium of the same charge at the published constant is 12 % below the analysis, the
  deviation DESIGN.md D-004 states;
- the inventory per kg of solution and per kg of contained peracetic acid is DESIGN.md D-010's;
- no safety margin or vessel size is derived from another formulation's decomposition temperature.
"""

from __future__ import annotations

import csv
import math
import re
from pathlib import Path

import pytest
import yaml

PROCESS = Path(__file__).resolve().parents[1] / "processes" / "peracetic-acid-1"
FEEDS = ["S1", "S2", "S3", "S4", "S5", "S6"]
OUT = ["S10", "S14", "S16"]
W_EQ = 0.145  # peracetic acid at equilibrium, US 9,573,893 B2 Example 8
TARGET = 0.143  # design target at dispatch, ASSUMED (D-002)
K_OBS = math.log(1 / 0.12) / (18.0 * 1.3)  # 1/h, the patent's Example 1 (D-005)
APPROACH = 0.97  # after the ageing tanks
APPROACH_STORE = 1 - (1 - APPROACH) / (1 + K_OBS * 24.0)  # after one day in the stirred tank
DH = 13.7  # MJ/kmol released
MW = {"PAA": 76.051, "HAC": 60.052, "H2O2": 34.014, "H2O": 18.015}


def _load(rel: str) -> dict:
    return yaml.safe_load((PROCESS / rel).read_text(encoding="utf-8"))


def _state(sid: str) -> dict:
    return {s["id"]: s for s in _load("process/flowsheet.yaml")["streams"]}[sid]["state"]["design"]


def _duty(sid: str) -> float:
    return _state(sid)["duty"]["value"]


def _flows(sid: str) -> dict[str, float]:
    """Component mass flows of a stream, kg/h."""
    state = _state(sid)
    total, comp = state["flow"]["value"], state["composition"]["values"]
    return {k: total * v for k, v in comp.items()}


def _sum(streams: list[str]) -> dict[str, float]:
    total: dict[str, float] = {}
    for sid in streams:
        for comp, kg in _flows(sid).items():
            total[comp] = total.get(comp, 0.0) + kg
    return total


def test_reaction_consumes_the_stoichiometric_amounts() -> None:
    feed, out = _sum(FEEDS), _sum(OUT)
    paa = out["PAA"]
    decomposed = out["O2"] * 2 * MW["H2O2"] / 31.998
    assert (feed["HAC"] - out["HAC"]) / paa == pytest.approx(0.790, abs=0.001)
    assert (feed["H2O2"] - out["H2O2"] - decomposed) / paa == pytest.approx(0.447, abs=0.001)
    water = out["H2O"] - feed["H2O"] - decomposed * MW["H2O"] / MW["H2O2"]
    assert water / paa == pytest.approx(0.237, abs=0.001)


def test_mass_closes() -> None:
    assert sum(_sum(OUT).values()) == pytest.approx(sum(_sum(FEEDS).values()), rel=5e-4)


def _approach(sid: str) -> float:
    """Peracetic acid of a stream over that of the same charge at the analysed equilibrium."""
    return _flows(sid)["PAA"] / (W_EQ * sum(_sum(FEEDS).values()))


@pytest.mark.parametrize("sid", ["S9", "S11", "S12", "S13"])
def test_ageing_tanks_leave_at_97_percent(sid: str) -> None:
    assert _approach(sid) == pytest.approx(APPROACH, abs=1e-5)


@pytest.mark.parametrize("sid", ["S14", "S15"])
def test_product_tank_leaves_at_the_stirred_tank_approach(sid: str) -> None:
    assert APPROACH_STORE == pytest.approx(0.9906, abs=1e-4)
    assert _approach(sid) == pytest.approx(APPROACH_STORE, abs=1e-5)


def test_ageing_volume_gives_the_approach() -> None:
    design = _design()
    hours = float(re.search(r"four stirred tanks need ([\d.]+) h", design)[1])
    assert 1 - (1 + K_OBS * hours / 4) ** -4 == pytest.approx(APPROACH, abs=2e-4)


def test_dispatched_product_is_the_grade() -> None:
    product = _flows("S14")
    total = sum(product.values())
    share = {c: m / total for c, m in product.items()}
    assert total == pytest.approx(5.0e6 / 8000, rel=1e-3)
    assert share["PAA"] == pytest.approx(0.1436, abs=5e-5)
    assert share["H2O2"] == pytest.approx(0.2175, abs=5e-5)
    assert share["HAC"] == pytest.approx(0.1704, abs=5e-5)


def test_product_meets_the_assumed_design_target_and_the_ageing_tanks_alone_do_not() -> None:
    """D-002: at least 14.3 wt%; the other limits 40 CFR 158.350(b)(2) on nominal 15.0 and 22.0 wt%."""
    paa, peroxide = (TARGET, 0.15 * 1.05), (0.22 * 0.97, 0.22 * 1.03)
    product, aged = (_flows(sid) for sid in ("S14", "S11"))
    assert paa[0] <= product["PAA"] / sum(product.values()) <= paa[1]
    assert peroxide[0] <= product["H2O2"] / sum(product.values()) <= peroxide[1]
    assert aged["PAA"] / sum(aged.values()) < paa[0]
    design = _design()
    assert "14.3 to 15.75" in design and "21.34 to 22.66" in design
    share = {sid: 100 * _flows(sid)["PAA"] / sum(_flows(sid).values()) for sid in ("S11", "S14")}
    margins = re.search(r"R-104 misses the target by ([\d.]+) wt%, the dispatched one meets it by ([\d.]+) wt%", design)
    assert float(margins[1]) == pytest.approx(100 * TARGET - share["S11"], abs=0.006)
    assert float(margins[2]) == pytest.approx(share["S14"] - 100 * TARGET, abs=0.006)
    # the hold in the product tank that just reaches the target (D-005)
    hold = ((1 - APPROACH) / (1 - paa[0] / W_EQ) - 1) / K_OBS
    stated = re.search(r"T-201 reaches the target with a hold of ([\d.]+) h.*?below about (\d+) %", design, re.S)
    assert float(stated[1]) == pytest.approx(hold, abs=0.06)
    assert float(stated[2]) == pytest.approx(100 * hold / 24, abs=0.6)
    without = 4 * ((1 - paa[0] / W_EQ) ** -0.25 - 1) / K_OBS
    alone = re.search(r"reach ([\d.]+) % themselves: ([\d.]+) h", design)
    assert float(alone[1]) == pytest.approx(100 * TARGET / W_EQ, abs=0.05)
    assert float(alone[2]) == pytest.approx(without, abs=0.06)


def test_every_statement_of_the_design_target_is_14_3() -> None:
    assert re.search(r"^W_PAA_TARGET = 0\.143$", (PROCESS / "scripts/balance.py").read_text(encoding="utf-8"), re.M)
    for rel in ("process/narrative.md", "equipment/equipment-list.yaml"):
        text = " ".join((PROCESS / rel).read_text(encoding="utf-8").split())
        assert "below about 54 % of the working volume the product misses the ASSUMED design target of 14.3 wt%" in text, rel
        assert "14.25" not in text, rel
    for rel in ("README.md", "process.yaml", "process/design-basis.yaml"):
        text = " ".join((PROCESS / rel).read_text(encoding="utf-8").split())
        assert re.search(r"ASSUMED design target[^.;]*at least 14\.3 wt%", text), rel
        assert "14.25" not in text, rel


def test_oxygen_vents_follow_from_85_weeks_of_storage() -> None:
    """D-006: 13.2 wt% active oxygen in week 1, 12.2 wt% in week 86 (US 9,573,893 B2 Table 2)."""
    rate = (0.132 - 0.122) / ((86 - 1) * 168) * 625.0  # kg/h of oxygen per hour of residence
    ageing = 4 * ((1 - APPROACH) ** -0.25 - 1) / K_OBS
    vents = (_flows("S10")["O2"], _flows("S16")["O2"])
    assert vents == (pytest.approx(rate * ageing, rel=1e-3), pytest.approx(rate * 24.0, rel=1e-3))
    stated = re.search(r"([\d.]+) g of oxygen per kg of solution .*?: ([\d.]+) g/h from the ageing tanks\s+and ([\d.]+) g/h", _design())
    assert float(stated[1]) == pytest.approx(sum(vents) / 0.625, abs=0.0006)
    assert (float(stated[2]), float(stated[3])) == tuple(pytest.approx(1000 * v, abs=0.06) for v in vents)


def test_typical_results_are_not_presented_as_limits() -> None:
    design = " ".join(_design().split())
    assert "14.3 wt% is what the product usually shows, not a guaranteed minimum" in design
    assert "applying it here is ASSUMED" in design and "| A-11 | design target of at least 14.3 wt%" in design
    assert "It is no supplier's guaranteed minimum and no legal limit" in design
    assert "lower limit of the Lab Alley" not in design
    assert "ASSUMED design target" in _load("process/design-basis.yaml")["products"][0]["purity"]
    assert "ASSUMED design target" in (PROCESS / "README.md").read_text(encoding="utf-8")


def test_hydrogen_peroxide_at_equilibrium_agrees_with_the_analysis() -> None:
    feed = _sum(FEEDS)
    total = sum(feed.values())
    left = feed["H2O2"] / total - W_EQ * MW["H2O2"] / MW["PAA"]
    assert left == pytest.approx(0.214, rel=0.02)


def test_the_stated_grade_is_the_dispatched_one() -> None:
    root = PROCESS.parents[1]
    chemicals = yaml.safe_load((root / "chemicals/chemicals.yaml").read_text(encoding="utf-8"))
    entry = next(c for c in chemicals["chemicals"] if c["slug"] == "peracetic-acid")
    grade = next(g for g in entry["grades"] if g["slug"] == "equilibrium-15")
    share = _flows("S14")["PAA"] / sum(_flows("S14").values())
    assert grade["concentration"]["value"] == pytest.approx(100 * share, abs=0.05)
    assert "`content` of 0.1436" in grade["note"]
    assert "divide by 0.1436" in " ".join(_load("lca/lca.yaml")["goal"].split())
    manifest = _load("process.yaml")
    assert "divide by 0.1436" in manifest["description"]
    product = next(o for o in manifest["chemistry"]["outputs"] if o["role"] == "main-product")
    assert "14.4 wt% peracetic acid" in product["note"]
    assert "14.4 wt% peracetic acid" in _load("process/design-basis.yaml")["products"][0]["purity"]


def test_the_stated_capacity_counts_the_dispatched_peracetic_acid() -> None:
    """t/a of peracetic acid contained in process.yaml and design-basis.yaml, from stream S14."""
    contained = _flows("S14")["PAA"] * 8000 / 1000
    assert contained == pytest.approx(718, abs=0.5)
    basis = (PROCESS / "process/design-basis.yaml").read_text(encoding="utf-8")
    for text in (_load("process.yaml")["basis"]["capacity"], basis):
        stated = re.findall(r"(\d+) t/a (?:of )?peracetic acid contained", text)
        assert [float(v) for v in stated] == [pytest.approx(contained, abs=0.5)]


def test_step_conversions_belong_to_the_streams() -> None:
    steps = {s["id"]: s for s in _load("process/flowsheet.yaml")["steps"]}
    for step, inlet, outlet in (("R101", "S8", "S9"), ("T201", "S13", "S15")):
        before, after = _flows(inlet), _flows(outlet)
        conversion = steps[step]["conversion"]
        assert 1 - after["HAC"] / before["HAC"] == pytest.approx(conversion["PER"], abs=1e-5)
        lost = after["O2"] * 2 * MW["H2O2"] / 31.998
        assert lost / before["H2O2"] == pytest.approx(conversion["DEC"], rel=1e-3)


def test_reaction_heat_is_split_between_the_vessels_and_dispatch() -> None:
    full = W_EQ * sum(_sum(FEEDS).values()) / MW["PAA"] * DH / 3.6
    aged = _flows("S9")["PAA"] / MW["PAA"] * DH / 3.6
    stored = (_flows("S15")["PAA"] - _flows("S13")["PAA"]) / MW["PAA"] * DH / 3.6
    left = full - aged - stored
    assert (aged, stored, left) == (pytest.approx(4.40, abs=0.005), pytest.approx(0.093, abs=0.001),
                                    pytest.approx(0.043, abs=0.001))
    design = _design()
    for row in ("| 1.156 | 4.40 |", "| 0.0245 | 0.093 |", "0.043, not in the balance"):
        assert row in design
    # the product tank's duty: its reaction, decomposition, agitator and the transfer pump
    decomposed = _flows("S15")["O2"] / 31.998 * 2 * 98.0 / 3.6
    assert _duty("Q2") == pytest.approx(stored + decomposed + _duty("W3") + _duty("W4"), abs=0.002)
    # the ageing tanks': the rest of Q1 is the acid's dilution (1.25 kW) and the feeds' cooling (2.72)
    decomposed = _flows("S9")["O2"] / 31.998 * 2 * 98.0 / 3.6
    rest = _duty("Q1") - aged - decomposed - _duty("W1") - _duty("W2")
    assert rest == pytest.approx(1.25 + 2.72, abs=0.01)


def _design() -> str:
    return (PROCESS / "DESIGN.md").read_text(encoding="utf-8")


def test_published_constant_gives_the_stated_deviation() -> None:
    feed = _sum(FEEDS)
    acid, peroxide, water = (feed[c] / MW[c] for c in ("HAC", "H2O2", "H2O"))
    low, high = 0.0, min(acid, peroxide)
    for _ in range(80):
        x = (low + high) / 2
        if x * (water + x) < 2.10 * (acid - x) * (peroxide - x):
            low = x
        else:
            high = x
    share = x * MW["PAA"] / sum(feed.values())
    assert share == pytest.approx(0.128, abs=0.001)
    assert share / 0.145 - 1 == pytest.approx(-0.12, abs=0.005)
    assert "12.8 (12 % less)" in _design()


def test_design_inventory_table_matches_the_dataset() -> None:
    with (PROCESS / "lca/inventory.csv").open(encoding="utf-8", newline="") as handle:
        inventory = {row["key"]: float(row["quantity"]) for row in csv.DictReader(handle)}
    design = _design()
    dispatched = _flows("S14")["PAA"] / sum(_flows("S14").values())
    rows = {"feed:HP": ("hydrogen peroxide 50 wt%, kg", 1), "feed:HACF": ("acetic acid, kg", 1),
            "feed:ACIDF": ("sulfuric acid 98.5 wt%, kg", 1),
            "feed:DW": ("demineralised water, kg", 1), "feed:HEDPF": ("HEDP, g", 1000),
            "feed:DPAF": ("dipicolinic acid, g", 1000), "feed:POWER": ("electricity, kWh", 1),
            "product:CHW": ("heat to chilled water, kWh", 1)}
    for key, (label, factor) in rows.items():
        found = re.search(rf"^\| {re.escape(label)} \| ([\d.]+) \| ([\d.]+) \|$", design, re.M)
        assert found, label
        assert float(found[1]) == pytest.approx(inventory[key] * factor, rel=0.005), label
        assert float(found[2]) == pytest.approx(inventory[key] * factor / dispatched, rel=0.005), label


def test_no_safety_conclusion_from_another_formulation() -> None:
    """The published SADTs are of other formulations or packages: cited, never used as a limit."""
    folder = {rel: " ".join((PROCESS / rel).read_text(encoding="utf-8").split()) for rel in (
        "DESIGN.md", "README.md", "process.yaml", "process/flowsheet.yaml",
        "process/design-basis.yaml", "equipment/equipment-list.yaml", "scripts/balance.py")}
    for rel, text in folder.items():
        for claim in ("below the SADT", "below that SADT", "not start a runaway", "no vessel exceeds",
                      "larger than that", "well below"):
            assert claim.lower() not in text.lower(), f"{rel}: {claim}"
    assert "SADT" not in folder["scripts/balance.py"]
    assert "Thermal stability is not established" in folder["DESIGN.md"]
    assert "I-03 Thermal stability of this formulation" in folder["DESIGN.md"]
    assert "the thermal stability of this formulation is not established" in folder["README.md"]


def test_links_and_honest_status() -> None:
    mappings = (PROCESS / "lca/mappings.yaml").read_text(encoding="utf-8")
    for producer in ("hydrogen-peroxide-1", "acetic-acid-1", "sulfuric-acid-1"):
        assert producer in mappings
    manifest = yaml.safe_load((PROCESS / "process.yaml").read_text(encoding="utf-8"))
    assert manifest["maturity"] == "concept"
    assert manifest["validation"]["status"] == "unreviewed"
    assert manifest["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    readme = (PROCESS / "README.md").read_text(encoding="utf-8")
    for word in ("Self-accelerating", "Contamination", "Venting", "Storage temperature"):
        assert word in readme
