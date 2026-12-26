"""bioethanol-sugarcane-1 (#1478): the folder's stated numbers against its own flowsheet.

Fast, without core: the flowsheet's streams (propagated by core from the cane) are read as YAML and
checked against

- the second material balance of scripts/balance.py (plain Python, solved independently);
- the balances of mass, carbon, hydrogen and oxygen over the plant boundary;
- the ranges DESIGN.md cites (yield below 0.511 g/g, wine, cream, bagasse, filter cake);
- the numbers README.md, DESIGN.md and process.yaml state;
- the LCI's rules: energy allocation, the cane a gap and never `sucrose`, all carbon biogenic,
  every residue with a route;
- the markets, benchmarks, coverage and publication entries.
"""

from __future__ import annotations

import csv
import importlib.util
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "bioethanol-sugarcane-1"
FEEDS = ("S1", "S3", "S7", "S19", "S23", "S24", "S35")  # the steam cycle's S40 = S41 apart
PRODUCTS = ("S9", "S20", "S33", "S34", "S38", "S39")
ATOMIC = {"C": 12.011, "H": 1.008, "O": 15.999}
RHO_ETOH = 0.7894  # kg/L, 20 C
HOURS = 4000


def _load(rel: str, root: Path = PROCESS) -> dict:
    return yaml.safe_load((root / rel).read_text(encoding="utf-8"))


def _text(rel: str) -> str:
    return " ".join((PROCESS / rel).read_text(encoding="utf-8").split())


COMPONENTS = {c["id"]: c for c in _load("process/materials.yaml")["components"]}
MW = {k: c["molar_mass"] for k, c in COMPONENTS.items()}


@pytest.fixture(scope="module")
def sheet() -> dict:
    return _load("process/flowsheet.yaml")


@pytest.fixture(scope="module")
def mass(sheet) -> dict[str, dict[str, float]]:
    """Component mass flows in kg/h of every material stream."""
    out = {}
    for s in sheet["streams"]:
        state = s.get("state", {}).get("design", {})
        if "composition" not in state:
            continue
        comp, flow = state["composition"], state["flow"]["value"]
        w = dict(comp["values"])
        if comp["basis"] != "mass_fraction":
            total = sum(x * MW[k] for k, x in w.items())
            w = {k: x * MW[k] / total for k, x in w.items()}
        out[s["id"]] = {k: x * flow for k, x in w.items()}
    return out


@pytest.fixture(scope="module")
def duty(sheet) -> dict[str, float]:
    out = {}
    for group in ("streams", "energy_streams"):
        for s in sheet.get(group) or []:
            value = s.get("state", {}).get("design", {}).get("duty")
            if value:
                out[s["id"]] = value["value"]
    return out


@pytest.fixture(scope="module")
def script():
    spec = importlib.util.spec_from_file_location("bioethanol_sugarcane_balance", PROCESS / "scripts" / "balance.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _total(x: dict[str, float]) -> float:
    return sum(x.values())


def _tph(mass) -> float:
    return _total(mass["S1"]) / 1000.0


def _formula(comp: str) -> dict[str, float]:
    import re

    f = COMPONENTS[comp].get("formula") or ""
    out: dict[str, float] = {}
    for el, n in re.findall(r"([A-Z][a-z]?)(\d*\.?\d*)", f):
        out[el] = out.get(el, 0.0) + float(n or 1)
    return out


def _element(x: dict[str, float], el: str) -> float:
    return sum(m / MW[c] * _formula(c).get(el, 0.0) * ATOMIC[el] for c, m in x.items() if m)


def test_the_script_solves_the_same_balance(mass, script):
    solved = script.material()
    names = {"S2": "evaporated", "S3": "makeup", "S5": "bagasse", "S6": "juice", "S9": "cake", "S10": "clear",
             "S11": "must", "S17": "gas", "S18": "wine", "S20": "vent", "S21": "scrub_liquor", "S22": "cream",
             "S24": "dilution", "S26": "column_feed", "S27": "phlegm", "S29": "hydrous", "S30": "phlegmasse",
             "S32": "regenerate", "S33": "product", "S34": "vinasse"}
    for sid, name in names.items():
        total = _total(solved[name])
        for c in set(mass[sid]) | set(solved[name]):
            assert mass[sid].get(c, 0.0) == pytest.approx(solved[name].get(c, 0.0), abs=1e-5 * total), (sid, c)


def test_mass_and_elements_close_over_the_plant(mass):
    into = sum(_total(mass[s]) for s in FEEDS)
    out = sum(_total(mass[s]) for s in PRODUCTS)
    assert out == pytest.approx(into, rel=1e-5)
    assert _total(mass["S40"]) == pytest.approx(_total(mass["S41"]), rel=1e-9)
    for el in ATOMIC:
        assert sum(_element(mass[s], el) for s in PRODUCTS) == pytest.approx(
            sum(_element(mass[s], el) for s in FEEDS), rel=1e-4), el


def test_the_cane_is_the_only_carbon_source(mass):
    for sid in FEEDS:
        carbon = _element(mass[sid], "C")
        assert (carbon > 0) == (sid == "S1"), sid
    assert "CO2" not in {c for x in mass.values() for c, m in x.items() if m > 0}  # all CO2 is CO2B


def test_yield_follows_from_the_balance(mass):
    ethanol = mass["S33"]["ETOH"]
    per_tonne = ethanol / _tph(mass)
    sugars = mass["S1"]["SUC"] * 2 * MW["HEX"] / MW["SUC"] + mass["S1"]["HEX"]
    theoretical = 2 * MW["ETOH"] / MW["HEX"]
    assert theoretical == pytest.approx(0.511, abs=0.001)
    assert per_tonne / RHO_ETOH == pytest.approx(83.5, abs=0.05)
    assert ethanol / sugars / theoretical == pytest.approx(0.849, abs=0.0006)
    # the fermentation alone, on the sugars of the must; the inversion takes water
    made = mass["S18"]["ETOH"] + mass["S17"]["ETOH"] - mass["S14"].get("ETOH", 0.0)
    hexoses = mass["S14"]["SUC"] * 2 * MW["HEX"] / MW["SUC"] + mass["S14"]["HEX"]
    assert made / hexoses < 0.511
    assert made / hexoses / theoretical == pytest.approx(0.90, abs=0.002)
    assert mass["S14"]["SUC"] * MW["H2O"] / MW["SUC"] == pytest.approx(3260, abs=10)  # D-008
    for doc in ("README.md", "DESIGN.md", "process.yaml"):
        assert "83.5" in _text(doc) and "84.9 %" in _text(doc), doc


def test_product_and_capacity(mass):
    product = mass["S33"]
    assert product["ETOH"] / _total(product) == pytest.approx(0.9956, abs=5e-5)
    assert round(_total(product) * HOURS / 1000, -2) == 132400
    for doc in ("README.md", "DESIGN.md", "process.yaml"):
        assert "132 400 t/a" in _text(doc), doc


def test_streams_lie_in_the_cited_ranges(mass):
    t = _tph(mass)
    wine, cream, cane = mass["S18"], mass["S22"], mass["S1"]
    wet = 4.0  # wet cells of 25 wt% dry matter (D-008)
    assert 0.68 <= cane["H2O"] / _total(cane) <= 0.72
    assert 0.12 <= (cane["SUC"] + cane["HEX"]) / _total(cane) <= 0.17
    assert 0.18 <= (mass["S11"]["SUC"] + mass["S11"]["HEX"]) / _total(mass["S11"]) <= 0.22
    assert 0.07 <= mass["S26"]["ETOH"] / _total(mass["S26"]) <= 0.10
    assert 0.60 <= wet * cream["YST"] / _total(cream) <= 0.70
    assert mass["S5"]["H2O"] / _total(mass["S5"]) == pytest.approx(0.50, abs=0.001)
    assert _total(mass["S5"]) / t == pytest.approx(277.8, abs=0.1)
    assert 30 <= _total(mass["S9"]) / t <= 40
    assert 0.926 <= mass["S29"]["ETOH"] / _total(mass["S29"]) <= 0.938
    assert _total(mass["S34"]) / (mass["S33"]["ETOH"] / RHO_ETOH) == pytest.approx(9.3, abs=0.05)
    assert 0.0 < wine["HEX"] / _total(wine) < 0.01


def test_the_bagasse_covers_steam_and_power(mass, duty):
    t = _tph(mass)
    fuel = _total(mass["S5"]) * 7565 / 3600
    assert duty["Q0"] == pytest.approx(fuel, rel=1e-4)
    assert duty["Q1"] == pytest.approx(0.80 * fuel, rel=1e-4)
    own = sum(duty[f"Q{i}"] for i in range(7, 12))
    assert own / t == pytest.approx(28.0, abs=0.01)
    assert (own + duty["Q12"]) / t == pytest.approx(97.5, abs=0.06)
    assert duty["Q12"] / t == pytest.approx(69.5, abs=0.05)
    # boiler heat = process heat + power at the shaft + condenser + losses, so the rest is small and positive
    used = sum(duty[f"Q{i}"] for i in range(2, 7)) + (own + duty["Q12"]) / 0.95 + duty["Q17"]
    assert 0.90 * duty["Q1"] < used < duty["Q1"]
    for doc in ("README.md", "DESIGN.md", "process.yaml"):
        assert "69.5" in _text(doc) and "97.5" in _text(doc), doc


@pytest.fixture(scope="module")
def temperature(sheet) -> dict[str, float]:
    states = {s["id"]: s.get("state", {}).get("design", {}) for s in sheet["streams"]}
    return {sid: st["temperature"]["value"] for sid, st in states.items() if "temperature" in st}


def test_the_hot_condensate_warms_the_mill(mass, temperature, script):
    """Cane, make-up water and condensate in = juice and bagasse out, at one heat capacity (D-005)."""
    def heat(*sids: str) -> float:
        return sum(_total(mass[s]) * temperature[s] for s in sids) * script.CP_JUICE / 3600.0

    assert temperature["S2"] == temperature["S10"] == 378.15  # the condensate returns hot, not cooled
    assert heat("S4") == pytest.approx(heat("S2", "S3"), abs=2)
    assert heat("S5", "S6") == pytest.approx(heat("S1", "S2", "S3"), abs=5)
    assert temperature["S5"] == temperature["S6"] == pytest.approx(script.mill_temperature(script.material()), abs=0.01)
    stated = f"{temperature['S6'] - 273.15:.1f} C"
    assert stated == "45.5 C"
    assert stated in _text("DESIGN.md") and stated in _text("equipment/equipment-list.yaml")


def test_the_evaporator_heat_balance_closes(mass, duty, script, temperature):
    """Steam in = juice heating + cooling water; no vapour without a destination (D-007)."""
    cp, latent = script.CP_JUICE, script.LATENT_EVAP
    must = _total(mass["S11"]) * cp / 3600.0  # kW/K
    juice = _total(mass["S6"]) * cp * (378.15 - temperature["S6"]) / 3600.0  # from the mill to 105 C
    first = duty["Q2"]  # first-effect vapour carries the heat of its steam
    last = _total(mass["S2"]) * latent / 3600.0 - first
    flash = duty["Q3"] - must * 25.0  # what the steriliser supplies beyond 105 to 130 C
    bleed = first - (last - flash)
    assert first - last == pytest.approx(16_900, abs=100)  # without the flash
    assert flash > 0 and 0 < last - flash < first
    assert duty["Q19"] == pytest.approx(last + bleed - juice, abs=5)
    assert duty["Q19"] == pytest.approx(first + flash - juice, abs=5)
    assert duty["Q13"] == pytest.approx(must * 98.0, abs=2)  # 130 to 32 C, all of it
    # the envelope of mill and juice section with the condensate recycle inside: only streams that cross it, above
    # the cane's temperature (the lime, 0.2 % of the juice, left out)
    cane = temperature["S1"]
    out = (_total(mass["S11"]) * (temperature["S12"] - cane) + (_total(mass["S9"]) - mass["S9"]["CAO"]) * (378.15 - cane)
           + _total(mass["S5"]) * (temperature["S5"] - cane)) * cp / 3600.0
    cold = _total(mass["S3"]) * (cane - temperature["S3"]) * cp / 3600.0
    assert duty["Q2"] + duty["Q3"] == pytest.approx(duty["Q13"] + duty["Q19"] + out + cold, abs=10)
    design = _text("DESIGN.md")
    for value in (first, flash, juice, duty["Q19"], duty["Q13"], bleed):
        assert f"{value / 1000:.1f}" in design, value


def test_the_cooling_duties_agree(sheet, duty):
    cooling = [s["id"] for s in sheet["streams"] if str(s.get("to", "")).startswith("CW.")]
    assert sorted(cooling) == [f"Q{i}" for i in range(13, 20)]
    total = sum(duty[q] for q in cooling)
    assert f"Cooling water: {total / 1000:.1f} MW in all (Q13 to Q19)" in _text("DESIGN.md")
    assert f"turbine condenser: {total / 1000:.0f} MW" in _text("process/design-basis.yaml")
    inventory = {r["key"]: r for r in csv.DictReader((PROCESS / "lca" / "inventory.csv").open(encoding="utf-8"))}
    assert float(inventory["product:CW"]["plant"]) == pytest.approx(total, rel=1e-5)
    equipment = _text("equipment/equipment-list.yaml")
    assert f"{duty['Q13'] / 1000:.1f} MW to cooling water (Q13)" in equipment
    assert f"{duty['Q19'] / 1000:.1f} go to the vapour condenser (Q19)" in equipment


def test_the_steam_shares_stated(mass, duty):
    """D-011: the share of the live steam that goes to the users or is lost, from the flows."""
    live = duty["Q1"] * 3600.0 / 2951.2  # kJ/kg, feed water at 110 C to steam at 65 bar and 500 C (IAPWS-95)
    loss = _total(mass["S41"])
    used = loss / 0.05 + loss  # the loss is 5 % of the process steam (SRC-2)
    assert used / live == pytest.approx(0.828, abs=0.0005)
    assert f"{100 * used / live:.1f} % of the live steam" in _text("DESIGN.md")
    assert f"{used / 1000:.1f} of {live / 1000:.1f} t/h" in _text("DESIGN.md")


def test_emissions_follow_the_stated_factors(mass):
    bagasse = _total(mass["S5"]) / 1000.0
    lb_per_ton = 0.5  # kg/t
    assert mass["S38"]["NO2"] == pytest.approx(1.2 * lb_per_ton * bagasse, rel=1e-3)
    assert mass["S38"]["ASH"] == pytest.approx(1.4 * lb_per_ton * bagasse, rel=1e-3)
    assert 740 <= mass["S38"]["CO2B"] / bagasse <= 820  # AP-42: 780 kg/t
    inventory = {r["key"]: r for r in csv.DictReader((PROCESS / "lca" / "inventory.csv").open(encoding="utf-8"))}
    hhv_gj = 1311.0
    assert float(inventory["emission:CH4"]["plant"]) == pytest.approx(hhv_gj * 3.2e-2 / 1.055056, rel=1e-3)
    assert float(inventory["emission:N2O"]["plant"]) == pytest.approx(hhv_gj * 4.2e-3 / 1.055056, rel=1e-3)


def test_the_specific_flows_stated(mass, duty):
    product = _total(mass["S33"])
    water = sum(_total(mass[s]) for s in ("S3", "S19", "S24", "S40"))
    values = {"15.1 kg": _total(mass["S1"]), "3.66 kg": water, "0.031 kg": _total(mass["S7"]),
              "0.0082 kg": _total(mass["S23"]), "11.7 kg": _total(mass["S34"]), "0.56 kg": _total(mass["S9"]),
              "5.29 kWh": sum(duty[f"Q{i}"] for i in range(13, 20))}
    readme = _text("README.md")
    for stated, flow in values.items():
        number = stated.split()[0]
        digits = len(number.split(".")[1])
        assert f"{flow / product:.{digits}f}" == number, stated
        assert stated in readme, stated


def test_energy_allocation_without_a_credit(mass, duty):
    lca = _load("lca/lca.yaml")
    alloc = lca["allocation"]
    assert alloc["method"] == "energy" and lca["system_model"] == "cutoff"
    ethanol = _total(mass["S33"]) * alloc["properties"]["ETOH"]["energy"]
    power = duty["Q12"] * alloc["properties"]["EEXP"]["energy"]
    assert power / (ethanol + power) == pytest.approx(0.124, abs=0.0005)
    assert "12.4 %" in _text("README.md") and "87.6 %" in _text("DESIGN.md")
    rule = _load("lci/mappings.yaml", KIT)["allocation"]["bioethanol-sugarcane-1"]
    assert (rule["method"], rule["rule"]) == ("energy", "physical-energy")


def test_the_cane_is_a_gap_and_never_cane_sugar():
    flows = {f["key"]: f for f in _load("lca/lca.yaml")["flows"]}
    assert "sucrose" in flows["feed:CANE"]["missing"] and "gap" not in flows["feed:CANE"]
    maps = _load("lca/mappings.yaml")["exchanges"]
    assert "feed:CANE" not in maps
    assert "sucrose" not in {m.get("use") for m in maps.values()}
    chem = {c.get("inventory_key"): c["chemical"] for c in _load("process.yaml")["chemistry"]["inputs"]}
    assert chem["feed:CANE"] == "sugarcane"
    for key in ("product:VIN", "product:CAKE", "product:BASH"):
        assert maps[key]["use"] == "material-recovery" and flows[key]["treatment"]["route"], key
    assert flows["emission:CO2B"]["elementary"]["origin"] == "biogenic"
    for doc in ("README.md", "DESIGN.md", "process.yaml"):
        text = _text(doc)
        assert "land-use change" in text and "outside the gate" in text.lower(), doc


def test_no_simulation_is_claimed():
    assert not (PROCESS / "process" / "simulation.yaml").exists()
    assert "No process simulation was made" in _text("DESIGN.md")
    assert "No process simulation was made" in _text("process.yaml")


def test_markets_use_the_process_where_the_route_fits():
    markets = {m["region"]: m for m in _load("markets/ethanol.yaml", KIT)["markets"]}

    def route(region: str, technology: str) -> dict:
        return next(s for s in markets[region]["suppliers"] if s.get("technology") == technology)

    thailand = route("TH", "sugarcane-juice-fermentation")
    assert thailand["process"] == "bioethanol-sugarcane-1" and thailand["share"]["value"] == 0.049
    # India's share counts juice, sugar and syrup together: a stand-in with its reason, not a supplier
    india = route("IN", "sugarcane-juice-fermentation")
    assert "process" not in india and india["proxy"]["process"] == "bioethanol-sugarcane-1"
    assert "juice, sugar and syrup" in " ".join(india["proxy"]["reason"].split())
    assert india["share"]["value"] == 0.15894 and india["share"]["status"] == "calculated"
    assert "165.31 crore litres" in india["share"]["source"]
    for region in ("IN", "TH"):
        assert "gap" in route(region, "molasses-fermentation")
    assert "planned" not in markets["TH"]
    brazil = route("BR", "sugarcane-fermentation")
    assert brazil["proxy"]["process"] == "bioethanol-sugarcane-1" and "molasses" in brazil["proxy"]["reason"]
    assert brazil["share"]["value"] == 0.728738
    argentina = route("AR", "sugarcane-fermentation")
    assert "gap" in argentina and argentina["share"]["value"] == 0.408727


def test_benchmarks_lie_in_their_ranges(mass, duty):
    bench = _load("benchmarks/bioethanol.yaml", KIT)
    bound = next(d for d in bench["datasets"] if d["process"] == "bioethanol-sugarcane-1")
    assert bound["dataset"] == _load("lca/dataset.yaml")["id"]
    values = {"sugarcane-ethanol-yield": _total(mass["S33"]) / _tph(mass),
              "sugarcane-surplus-electricity": duty["Q12"] / _tph(mass)}
    assert set(bound["kpis"]) == set(values)
    for kpi, value in values.items():
        ref = next(r for r in bench["kpis"][kpi]["references"] if r["id"] == bound["kpis"][kpi]["reference"])
        assert ref["range"][0] <= value <= ref["range"][1], kpi
        assert ref["source"]["url"].startswith("https://doi.org/")


def test_library_entries_and_honest_status():
    manifest = _load("process.yaml")
    assert manifest["maturity"] == "concept"
    assert manifest["validation"]["status"] == "unreviewed"
    assert manifest["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    entry = next(e for e in _load("coverage.yaml", KIT)["entries"] if e.get("id") == "bioethanol")
    assert "bioethanol-sugarcane-1" in {c["process"] for c in entry["covered_by"]}
    slugs = {c["slug"] for c in _load("chemicals/chemicals.yaml", KIT)["chemicals"]}
    named = {c["chemical"] for group in manifest["chemistry"].values() for c in group}
    assert named <= slugs
    assert "bioethanol-sugarcane-1" in (KIT / "REFERENCE.md").read_text(encoding="utf-8")
