"""ethylene-odh-1: ethylene and acetic acid by oxidative dehydrogenation of ethane (#1479).

Reads the files of the folder only: the reactor's operating point, the plant's mass and element
balances, the products' specifications, the reactor's heat from the formation enthalpies, the two
CO2 sources, the allocation and the links of the LCI.
"""

from __future__ import annotations

import csv
import re
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
CASE = ROOT / "processes" / "ethylene-odh-1"
ATOMS = {"C2H6": (2, 6, 0), "C2H4": (2, 4, 0), "C2H2": (2, 2, 0), "ACOH": (2, 4, 2), "CH4": (1, 4, 0), "CO": (1, 0, 1), "CO2": (1, 0, 2),
         "O2": (0, 0, 2), "H2O": (0, 2, 1), "ETAC": (4, 8, 2), "NAOH": (0, 1, 1), "NA2CO3": (1, 0, 3), "AR": (0, 0, 0), "N2": (0, 0, 0)}
FEEDS = ("S1", "S4", "S6", "S24", "S39", "S53")
PRODUCTS = ("S22", "S26", "S33", "S40", "S45", "S52")


def load(name: str) -> dict:
    return yaml.safe_load((CASE / name).read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def materials() -> dict:
    return {c["id"]: c for c in load("process/materials.yaml")["components"]}


@pytest.fixture(scope="module")
def flowsheet() -> dict:
    return load("process/flowsheet.yaml")


@pytest.fixture(scope="module")
def streams(flowsheet) -> dict:
    return {s["id"]: s["state"]["design"] for s in flowsheet["streams"]}


@pytest.fixture(scope="module")
def kmol(streams, materials):
    def of(sid: str) -> dict[str, float]:
        flow, comp = streams[sid]["flow"]["value"], streams[sid]["composition"]
        mw = {c: materials[c]["molar_mass"] for c in comp["values"]}
        if comp["basis"] == "mass_fraction":
            return {c: flow * v / mw[c] for c, v in comp["values"].items()}
        mean = sum(v * mw[c] for c, v in comp["values"].items())
        return {c: flow * v / mean for c, v in comp["values"].items()}
    return of


def enthalpy(n: dict[str, float], t: float, materials: dict) -> float:
    """Ideal-gas enthalpy flow with formation enthalpies, kW."""
    total = 0.0
    for c, v in n.items():
        if v:
            gas = materials[c]["ideal_gas"]
            sensible = sum(float(a) / (i + 1) * (t ** (i + 1) - 298.15 ** (i + 1)) for i, a in enumerate(gas["cp_R"]))
            total += v * (gas["dHf_298"] + 8.314462618 * sensible)
    return total / 3600.0


def test_reactor_runs_at_the_pilot_point(flowsheet, streams, kmol):
    feed, out = kmol("S7"), kmol("S8")
    # 59:24:17 is printed in whole numbers; the oxygen that closes the run's balance rounds to it
    assert round(59 * feed["O2"] / feed["C2H6"]) == 24
    assert feed["H2O"] / feed["C2H6"] == pytest.approx(17 / 59, rel=1e-4)
    assert streams["S7"]["pressure"]["value"] == 381  # US 12 829 514 B2, Table 3
    converted = feed["C2H6"] - out["C2H6"]
    assert converted / feed["C2H6"] == pytest.approx(0.523, abs=1e-4)  # US 12 454 500 B2, Table 1, 167 to 215 h
    assert (out["C2H4"] - feed["C2H4"]) / converted == pytest.approx(0.8226, abs=1e-4)
    assert out["ACOH"] / converted == pytest.approx(0.1216, abs=1e-4)
    carbon = {c: out[c] / converted * n / 2 for c, n in {"CO": 1, "CO2": 1, "C2H2": 2}.items()}
    assert carbon == pytest.approx({"CO": 0.0362, "CO2": 0.0191, "C2H2": 0.0005}, abs=1e-4)
    r101 = next(s for s in flowsheet["steps"] if s["id"] == "R101")
    assert r101["selectivity"]["provenance"] == "given" and all(p in r101["selectivity"]["source"] for p in ("US 12 829 514 B2", "US 12 454 500 B2"))


def test_residual_oxygen_is_the_pilots(kmol):
    """The run's own measurement, 0.70 mol% of the dry gas behind the condensation (US 12 454 500 B2)."""
    gas = kmol("S10")
    dry = sum(gas.values()) - gas["H2O"]
    assert 100 * gas["O2"] / dry == pytest.approx(0.70, abs=0.02)


def test_total_mass_and_elements_close(streams, kmol):
    feeds, products = (sum(streams[s]["flow"]["value"] for s in group) for group in (FEEDS, PRODUCTS))
    assert products == pytest.approx(feeds, rel=1e-3)
    for i, element in enumerate("CHO"):
        inn, out = (sum(n * ATOMS[c][i] for s in group for c, n in kmol(s).items()) for group in (FEEDS, PRODUCTS))
        assert out == pytest.approx(inn, rel=5e-3), element


def test_ethane_recycle_is_converged(flowsheet, streams):
    assert {t["stream"] for t in flowsheet["tears"]} >= {"S37"}
    assert streams["S37"]["flow"]["provenance"] == "calculated"
    purge, bottoms = streams["S35"]["flow"]["value"], streams["S34"]["flow"]["value"]
    assert streams["S37"]["flow"]["value"] == pytest.approx(bottoms - purge, rel=1e-4)
    assert purge / bottoms == pytest.approx(0.005, rel=1e-3)


def test_products_meet_their_specifications(streams, kmol):
    ethylene = kmol("S33")
    total = sum(ethylene.values())
    assert ethylene["C2H4"] / total >= 0.999
    for component, ppm in {"C2H2": 1.0, "CO2": 5.0, "O2": 5.0}.items():
        assert 1e6 * ethylene[component] / total <= ppm, component
    assert ethylene["C2H4"] * 28.054 * 8000 / 1e6 == pytest.approx(400, rel=1e-3)
    acid = streams["S45"]["flow"]["value"]
    assert kmol("S45")["ACOH"] * 60.052 / acid >= 0.998


def test_reactor_heat_from_formation_enthalpies(streams, kmol, materials):
    released = enthalpy(kmol("S7"), streams["S7"]["temperature"]["value"], materials) - enthalpy(kmol("S8"), streams["S8"]["temperature"]["value"], materials)
    assert streams["Q2"]["duty"]["value"] == pytest.approx(released, rel=0.02)
    odh = materials["C2H4"]["ideal_gas"]["dHf_298"] + materials["H2O"]["ideal_gas"]["dHf_298"] - materials["C2H6"]["ideal_gas"]["dHf_298"]
    assert odh / 1000 == pytest.approx(-105, abs=1.0)  # US 12 829 514 B2 states -105 kJ/mol


def test_oxygen_is_gone_before_the_cold_section(kmol):
    assert 1e6 * kmol("S21")["O2"] / sum(kmol("S21").values()) < 1.0
    overhead = kmol("S31")
    assert 1e6 * overhead["O2"] / sum(overhead.values()) < 10  # normal case only; not a safety limit (DESIGN.md D-014, H-1)
    raw = kmol("S15")
    assert raw["CO"] / raw["O2"] > 2.0  # CO + 1/2 O2 -> CO2: 2 mol of CO per mol of O2
    burnt = 3 * (raw["C2H4"] - kmol("S16")["C2H4"]) + 2.5 * (raw["C2H2"] - kmol("S16")["C2H2"])
    assert burnt < raw["O2"]  # the hydrocarbons' share is covered, the CO takes the rest
    design = (CASE / "DESIGN.md").read_text(encoding="utf-8")
    assert "2 mol of CO per mol of O2" in design and "stoichiometric ratio 0.5" not in design


def test_the_flammability_hold_covers_the_gases_behind_the_reactor(kmol, streams):
    design = (CASE / "DESIGN.md").read_text(encoding="utf-8")
    text = design.split("## D-014")[1].split("## D-015")[0]
    assert "the gas is outside the range" not in design
    assert all(f"- H-1{part} " in text for part in "abcd")
    # the table states the flowsheet's oxygen contents
    for stream, stated in {"S8": "| 0.36 % |", "S10": "| 0.68 to 0.69 % |", "S15": "| 0.69 % |"}.items():
        n = kmol(stream)
        assert f"{100 * n['O2'] / sum(n.values()):.2f} %" in stated or f"{100 * n['O2'] / sum(n.values()):.2f} to" in stated, stream
        assert stated in text, stream
    assert streams["S8"]["temperature"]["value"] == pytest.approx(591, abs=0.5) and streams["S14"]["pressure"]["value"] == 2650
    # R-201 without conversion: its oxygen and the unburnt CO leave with the demethaniser overhead
    raw, treated, top = kmol("S15"), kmol("S17"), kmol("S31")
    slipped = raw["O2"] - treated["O2"]
    share = (top["O2"] + slipped) / (sum(top.values()) + slipped + raw["CO"] - treated["CO"])
    assert 100 * share == pytest.approx(12.5, abs=0.1) and "12.5 % O2" in text


def test_boiler_feed_water_of_the_exported_steam(streams):
    """The amount follows from the two enthalpies that D-011 states."""
    design = (CASE / "DESIGN.md").read_text(encoding="utf-8")
    steam, water = 2800.8, 443.1  # kJ/kg, IAPWS-95: saturated at 4000 kPa(a), and 378.15 K at the same pressure
    per_mwh = 3600 / (steam - water)
    assert per_mwh == pytest.approx(1.527, abs=0.001)
    export = streams["Q25"]["duty"]["value"] / 1000  # MW
    assert per_mwh * export == pytest.approx(131, abs=0.5)
    assert per_mwh * export * 1000 / streams["S33"]["flow"]["value"] == pytest.approx(2.6, abs=0.05)
    assert f"{steam} kJ/kg" in design and f"{water} kJ/kg" in design and "1.527 t/MWh" in design
    reason = next(x["reason"] for x in load("lca/lca.yaml")["emission_exclusions"] if x["id"] == "steam-system")
    for text in (reason, *((CASE / "lca" / f).read_text(encoding="utf-8") for f in ("dataset.yaml", "results.md"))):
        flat = " ".join(text.split())
        assert "1.53 t per MWh" in flat and "0.17 t" not in flat


def test_line_list_covers_the_flowsheet(streams):
    lines = load("piping/line-list.yaml")["lines"]
    named = [re.match(r"S\d+", line["note"])[0] for line in lines]
    inside_one_item = {"S16", "S25", "S46"}  # DESIGN.md D-016
    assert len(named) == len(set(named))
    assert set(named) == {s for s, state in streams.items() if "flow" in state} - inside_one_item
    assert all(re.fullmatch(r"DN\d+", line["NominalDiameterRepresentation"]) for line in lines)
    known = {e["id"] for e in load("equipment/equipment-list.yaml")["equipment"]} | {line["id"] for line in lines} | {"battery_limit", "atmosphere"}
    assert {line[end] for line in lines for end in ("from", "to")} <= known


def test_instrument_list_covers_the_controlled_values():
    instruments = {i["tag"]: i for i in load("control/instrument-list.yaml")["instruments"]}
    notes = " ".join(i["note"] for i in instruments.values())
    for spec in load("process/flowsheet.yaml")["specs"]:
        assert f"spec `{spec['id']}`" in notes, spec["id"]
    assert any("isolates the oxygen" in i["note"] and "TRIP candidate" in i["note"] for i in instruments.values())
    numbers = {tag.split("-")[1] for tag in instruments}
    assert len(numbers) == len(instruments)


def test_process_and_fired_co2_are_kept_apart(kmol):
    rows = {r["key"]: r for r in csv.DictReader((CASE / "lca" / "inventory.csv").open(encoding="utf-8"))}
    process, fired = (kmol(s)["CO2"] * 44.009 for s in ("S22", "S40"))
    assert process == pytest.approx(5385, rel=0.01) and fired == pytest.approx(8662, rel=0.01)
    assert float(rows["emission:CO2"]["plant"]) == pytest.approx(process + fired, rel=1e-3)
    design = (CASE / "DESIGN.md").read_text(encoding="utf-8")
    assert "process 0.108 and fired 0.173 kg per kg of ethylene" in design


def test_power_counts_compression_and_refrigeration(streams):
    rows = {r["key"]: r for r in csv.DictReader((CASE / "lca" / "inventory.csv").open(encoding="utf-8"))}
    drives = streams["Q6"]["duty"]["value"] + streams["Q18"]["duty"]["value"]
    assert min(streams["Q6"]["duty"]["value"], streams["Q18"]["duty"]["value"]) > 0
    assert float(rows["feed:POWER"]["plant"]) == pytest.approx(drives, rel=1e-4)


def test_steam_balance_closes(streams):
    duty = {q: streams[q]["duty"]["value"] for q in ("Q2", "Q3", "Q9", "Q11", "Q20", "Q21", "Q23", "Q25")}
    assert duty["Q2"] + duty["Q20"] == pytest.approx(sum(duty[q] for q in ("Q3", "Q9", "Q11", "Q21", "Q23", "Q25")), rel=1e-4)


def test_allocation_shares_sum_to_one_and_are_stated():
    line = next(x for x in (CASE / "lca" / "results.md").read_text(encoding="utf-8").splitlines() if x.startswith("- allocation:"))
    shares = {k: float(v) for k, v in re.findall(r"(\w+) ([\d.]+)%", line)}
    assert set(shares) == {"ETHYLENE", "ACETIC", "HPS"}
    assert sum(shares.values()) == pytest.approx(100, abs=0.15)
    readme = (CASE / "lca" / "README.md").read_text(encoding="utf-8")
    assert all(f"{k} {v} %" in readme for k, v in shares.items())
    curated = yaml.safe_load((ROOT / "lci" / "mappings.yaml").read_text(encoding="utf-8"))["allocation"]["ethylene-odh-1"]
    assert (curated["method"], curated["rule"]) == ("exergy", "physical-exergy") and load("lca/lca.yaml")["allocation"]["method"] == "exergy"


def test_lci_links_and_the_recorded_catalyst_gap():
    exchanges = load("lca/mappings.yaml")["exchanges"]
    assert exchanges["feed:OXY"]["dataset"] == {"path": "processes/asu-1/lca/dataset.yaml", "product": "product:GOXP"}
    ethane = next(i for i in load("process.yaml")["chemistry"]["inputs"] if i["chemical"] == "ethane")
    assert ethane["inventory_key"] == "feed:ETH"  # linked by the shared mapping `ethane`
    assert not any("catalyst" in k for k in exchanges)
    gaps = {r["key"] for r in csv.DictReader((CASE / "lca" / "gaps.csv").open(encoding="utf-8"))}
    assert "consumable:odh-catalyst" in gaps


def test_status_is_honest_and_the_flammability_hold_is_open():
    manifest = load("process.yaml")
    assert manifest["maturity"] == "concept" and manifest["validation"]["status"] == "unreviewed"
    design = (CASE / "DESIGN.md").read_text(encoding="utf-8")
    assert "must be taken as\n  flammable at reactor inlet conditions" in design and "H-1 flammability of the mixed feed and of the gases behind the reactor" in design
    market = (ROOT / "markets" / "ethylene.yaml").read_text(encoding="utf-8")
    assert "ethylene-odh-1" not in market  # the route is not in today's production mix
