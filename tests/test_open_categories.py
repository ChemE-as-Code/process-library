"""The impact categories beyond climate change of the open background (#1813, #1818): every activity of lci/open/*.yaml
carries the flows of each category or says which it does not model, the generated and edited files are current,
and the figures follow from the stated fuel and electricity amounts.

    uv run --python 3.12 --with pytest --with pyyaml --with jsonschema pytest tests/test_open_categories.py
"""

from __future__ import annotations

import re
import shutil
import sys
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(KIT / "scripts"))

import lci_flows  # noqa: E402
import open_categories as oc  # noqa: E402
import open_cooling_water as cooling  # noqa: E402

ENERGY, WATER, PM, ACID, SMOG, FRESHWATER, MARINE, MINERALS, ODP, RADIATION, HUMAN, ECO = oc.CATEGORIES
KINDS = {
    ENERGY: {"coal-hard", "coal-brown", "gas", "oil", "uranium", "hydro", "wind", "solar", "geothermal", "biomass"},
    WATER: {"water-cooling", "water-any", "water-river", "water-well", "water-sea", "water-to-air", "water-to-river"},
    PM: {"pm25", "pm10", "tsp", "so2", "nox", "nh3"},
    ACID: {"so2", "nox", "nh3"},
    SMOG: {"nox", "nmvoc", "co", "co-bio", "ch4"},
    FRESHWATER: {"phosphate"},
    MARINE: {"nitrate"},
    MINERALS: {k for k, f in oc.load_factors(KIT)["flows"].items() if f["categories"] == ["natural resource", "in ground"] and "mj" not in f},
    ODP: set(),
    RADIATION: set(),
    HUMAN: set(oc.TRACE),
    ECO: set(oc.TRACE),
}


@pytest.fixture(scope="module")
def factors() -> dict:
    return oc.load_factors(KIT)


@pytest.fixture(scope="module")
def activities() -> dict[tuple[str, str], dict]:
    found = {}
    for path in sorted((KIT / "lci" / "open").glob("*.yaml")):
        for act in yaml.safe_load(path.read_text(encoding="utf-8"))["activities"]:
            found[(act["id"], act["location"])] = act
    return found


def _amounts(act: dict, factors: dict) -> dict[str, float]:
    """The flows of the categories by the key of category-factors.yaml."""
    keys = {f["uuid"]: k for k, f in factors["flows"].items()}
    # SO2 from a high stack is the same pollutant in another compartment (chemicals-tier0.yaml)
    keys["78c3efe4-421c-4d30-82e4-b97ac5124993"] = "so2"
    # methane comes from the activities themselves, not from the category factors
    keys |= dict.fromkeys(("0795345f-c7ae-410c-ad25-1845784c75f5", "da1157e2-7593-4dfd-80dd-a3449b37a4d8"), "ch4")
    found: dict[str, float] = {}
    for item in [*(act.get("emissions") or []), *(act.get("resources") or [])]:
        key = keys.get(item["flow"]["uuid"])
        if key:
            found[key] = found.get(key, 0.0) + item["amount"]
    return found


def _mj(act: dict, factors: dict) -> dict[str, float]:
    return {k: v * factors["flows"][k]["mj"] for k, v in _amounts(act, factors).items() if k in KINDS[ENERGY]}


def _statement(act: dict) -> dict[str, str]:
    """The part of the statement per category."""
    notes = " ".join(act["data_quality"]["notes"].split())
    assert notes.count(oc.STATEMENT) == 1 and notes.endswith(oc.LAST), act["id"]
    text = notes.split(oc.STATEMENT)[1]
    pattern = " " + r"\. ".join(rf"{c} (.*)" for c in oc.CATEGORIES) + f" {re.escape(oc.LAST)}"
    match = re.fullmatch(pattern, text)
    assert match, (act["id"], text)
    return dict(zip(oc.CATEGORIES, match.groups(), strict=True))


@pytest.mark.parametrize("category", oc.CATEGORIES)
def test_every_activity_carries_the_category_or_says_what_it_does_not_model(category, activities, factors) -> None:
    """The acceptance of #1813 and #1818: carried here if and only if a flow is here, through the inputs only where there
    are inputs, else not modelled with a reason. A silent omission fails."""
    problems = []
    for (oid, location), act in activities.items():
        says = _statement(act)[category]
        carried = bool(KINDS[category] & set(_amounts(act, factors)))
        status = next((s for s in (oc.CARRIED, oc.INPUTS, oc.NOT) if says.startswith(s)), None)
        fits = {oc.CARRIED: carried, oc.INPUTS: not carried and bool(act.get("inputs")), oc.NOT: not carried and says.startswith(f"{oc.NOT}, ")}
        if not fits.get(status):
            problems.append(f"{oid}:{location}: {'carries' if carried else 'does not carry'} flows and says {says!r}")
    assert len(activities) > 900
    assert problems == []


def test_every_electricity_activity_carries_energy(activities, factors) -> None:
    found = [k for k in activities if k[0].startswith("electricity-")]
    assert len(found) > 240
    for key in found:
        if not activities[key].get("inputs"):
            assert sum(_mj(activities[key], factors).values()) >= 3.6, key


def test_every_fuel_that_enters_the_background_carries_its_energy(activities, factors) -> None:
    supplies = {k for k in activities if re.search(r"(diesel|gasoline|fuel-oil|natural-gas|lignite|wood-chips|wood-pellets|fuelwood|biogas|biomethane|propane|n-butane|petroleum-coke)-supply$", k[0])}
    assert len(supplies) > 40
    for key in supplies:
        assert _mj(activities[key], factors), key


# --- spot checks by hand: energy against the stated fuel and electricity amounts ---------------------


def test_cooling_water_is_the_median_of_the_committed_plants(factors) -> None:
    """The water of each technology is the median of the EIA extract, or zero with the reason stated (#3162)."""
    found = cooling.medians(cooling.read(KIT))
    for tid, rule in factors["technologies"].items():
        assert tuple(rule["water"]) == (found[tid][:2] if tid in found else (0, 0)), tid
    for ref in ("eia-water", "eia-923"):
        assert factors["sources"][ref]["licence"] == "public-domain"


def test_cooling_water_extract_keeps_tower_plants_only() -> None:
    """Once-through, mixed, heat-and-power and unreported rows stay out; solar takes its generation from EIA-923."""
    def row(code, net, taken=10.0, lost=4.0, kind="(RI) Recirculate: Induced Draft", second="", chp="N", tech="Conventional Steam Coal"):
        return {"Generator Primary Technology": tech, "Plant Code": code, "Combined Heat and Power Generator?": chp,
                "860 Cooling Type 1": kind, "860 Cooling Type 2": second, "Net Generation from Steam Turbines (MWh)": net,
                "Water Withdrawal Volume (Million Gallons)": taken, "Water Consumption Volume (Million Gallons)": lost}

    solar = "Solar Thermal with Energy Storage"
    rows = [row(1, 100), row(1, 300), row(2, 100, kind="(ON) Once through No Cool Pond"), row(3, 100, kind="(RC) Recirculate: Cooling Pond"),
            row(4, 100, second="ON"), row(5, 100, chp="Y"), row(6, 100, lost=" "), row(7, 0), row(8, " ", tech=solar), row(8, " ", tech=solar)]
    made = cooling.extract(rows, [{"Plant Id": 8, "Reported Fuel Type Code": "SUN", "Net Generation (Megawatthours)": 50}])
    assert [tuple(r.values()) for r in made] == [("Conventional Steam Coal", 1, 400, 20.0, 8.0), (solar, 8, 50, 20.0, 8.0)]
    assert cooling.medians(made) == {"coal": (50000, 20000, 1), "solar-csp": (400000, 160000, 1)}


def test_coal_electricity_by_hand(activities, factors) -> None:
    """1 kWh at 39 %: 9.2308 MJ of coal; 630 gal per MWh withdrawn, 520 evaporated; EMEP Table 3-2 per GJ."""
    act = activities[("electricity-coal", "GLO")]
    fuel = 3.6 / 0.39
    assert _mj(act, factors) == {"coal-hard": pytest.approx(fuel, rel=1e-5)}
    found = _amounts(act, factors)
    assert found["water-cooling"] == pytest.approx(630 * 3.785411784e-6, rel=1e-5)
    assert found["water-to-air"] == pytest.approx(520 * 3.785411784e-6, rel=1e-5)
    assert found["water-cooling"] == pytest.approx(found["water-to-air"] + found["water-to-river"], rel=1e-5)
    assert (found["pm25"], found["pm10"], found["tsp"]) == pytest.approx(tuple(g * fuel * 1e-6 for g in (3.4, 7.7 - 3.4, 11.4 - 7.7)), rel=1e-5)
    assert (found["so2"], found["nox"]) == pytest.approx((820 * fuel * 1e-6, 209 * fuel * 1e-6), rel=1e-5)
    # the CO2 of the activity over the 94.6 kg per GJ of the same fuel, less the 60 g upstream, is the same energy
    assert (act["emissions"][0]["amount"] - 0.060) / 0.0946 == pytest.approx(fuel, rel=1e-4)


@pytest.mark.parametrize(
    ("activity", "expected_kg"),
    [
        ("coke-oven-coke", 3e-12 * 0.025090),  # kg I-TEQ per MJ
        ("iron-ore-sinter", 8e-12),
        ("iron-ore-pellets", 1e-13),
        ("pig-iron", 2e-15),
        ("crude-steel-eaf", 3e-12),
        ("crude-steel-dri-eaf", 3e-12),
        ("lead", 4.5e-12),
    ],
)
def test_process_dioxins_by_hand(activity, expected_kg, activities, factors) -> None:
    """1 µg I-TEQ/Mg product gives 1e-9 kg / 1000 kg = 1e-12 kg/kg."""
    found = _amounts(activities[(activity, "GLO")], factors)
    assert found["teq"] == pytest.approx(expected_kg, rel=1e-6, abs=0)


def test_french_grid_energy_by_hand(activities, factors) -> None:
    """Every share of the mix, from the shares in the notes, over the grid loss."""
    act = activities[("electricity-mv", "FR")]
    notes = act["data_quality"]["notes"]
    shares = {k: float(v) for k, v in re.findall(r"([a-z-]+) (0\.\d{4})", notes.split("Grid loss")[0])}
    gross = 1 / (1 - float(re.search(r"Grid loss ([\d.]+) %", notes).group(1)) / 100)
    energy = _mj(act, factors)
    assert energy["uranium"] == pytest.approx(shares["nuclear"] * 3.6 / 0.33 * gross, rel=1e-3)
    assert energy["hydro"] == pytest.approx(shares["hydro"] * 3.6 * gross, rel=1e-3)
    assert energy["gas"] == pytest.approx(shares["gas"] * 3.6 / 0.55 * gross, rel=3e-3)
    assert energy["uranium"] > 0.8 * sum(energy.values())


def test_gas_furnace_energy_comes_through_the_gas_and_its_nox_from_the_same_amount(activities, factors) -> None:
    """1 MJ of heat at 84 %: 0.0329623 m3, whose supply carries 1.1905 MJ; the CO2 is that of 56.1 kg per GJ."""
    act = activities[("heat-natural-gas-furnace", "GLO")]
    [gas] = act["inputs"]
    fuel = gas["amount"] * _mj(activities[("natural-gas-supply", "DE")], factors)["gas"]
    assert fuel == pytest.approx(1 / 0.84, rel=1e-4) and not _mj(act, factors)
    assert act["emissions"][0]["amount"] / 0.0561 == pytest.approx(fuel, rel=1e-4)
    found = _amounts(act, factors)
    assert found["nox"] == pytest.approx(74e-6 * fuel, rel=1e-4) and found["pm25"] == pytest.approx(0.78e-6 * fuel, rel=1e-4)
    assert "pm10" not in found and "tsp" not in found  # gaseous fuel: all below 2.5 um


def test_container_ship_by_hand(activities, factors) -> None:
    """The fuel from the direct CO2 0.01592 kg per tonne-km over 77.4 kg per GJ, not from the sum with the supply chain."""
    act = activities[("container-ship-freight", "GLO")]
    fuel = 0.01592 / 0.0774
    assert _mj(act, factors) == {"oil": pytest.approx(fuel, rel=1e-5)}
    assert _amounts(act, factors)["so2"] == pytest.approx(fuel / 40.4 * 0.010, rel=1e-5)


@pytest.mark.parametrize("oid", ["bulk-carrier-freight", "passenger-car-average", "air-freight-long-haul", "passenger-ferry"])
def test_the_direct_co2_of_a_transport_rule_is_the_one_the_activity_states(oid, activities, factors) -> None:
    """The rule repeats a number of the activity's own text: they must not drift apart."""
    text = " ".join(activities[(oid, "GLO")]["emissions"][0]["source"].split())
    for row in (factors["transport"][oid],):
        assert float(re.search(r"direct CO2 of the (?:vehicle|ship), ([\d.]+) kg", text).group(1)) == row["direct_co2"]
        assert ("occupancy" in text) == ("occupancy" in row)


def test_wheat_ammonia_follows_its_nitrogen(activities, factors) -> None:
    act = activities[("wheat-grain-fr", "FR")]
    applied = 165.0 / ((7253.8 + 6768.0 + 7742.8) / 3)
    diesel = next(i["amount"] for i in act["inputs"] if i.get("use") == "diesel")
    assert _amounts(act, factors)["nh3"] == pytest.approx(applied * 0.1 * 17.031 / 14.007 + diesel * 8e-6, rel=1e-4)


def test_no_double_count_an_activity_with_fuel_inputs_carries_no_fossil_resource(activities, factors) -> None:
    fuels = {"natural-gas-m3", "natural-gas", "hard-coal", "diesel", "fuel-oil", "petroleum-coke"}
    for key, act in activities.items():
        if fuels & {i.get("use") for i in act.get("inputs") or []}:
            assert not {"coal-hard", "coal-brown", "gas", "oil"} & set(_amounts(act, factors)), key


# --- the factors ------------------------------------------------------------------------------------


def test_every_factor_has_its_source_and_the_size_classes_add_up(factors) -> None:
    assert all({"citation", "licence", "terms"} <= set(s) for s in factors["sources"].values())
    for name, row in factors["sets"].items():
        assert row["ref"] in factors["sources"] and row["text"], name
        classes = oc.size_classes(row["g"])
        assert all(v >= -1e-12 for v in classes.values()), name
        if "tsp" in row["g"]:
            assert classes["pm25"] + classes["pm10"] + classes["tsp"] == pytest.approx(row["g"]["tsp"]), name
    used = {r for part in ("combustion",) for rules in factors[part].values() for r in [v[0] for v in rules.values()]}
    used |= {v[0] for v in factors["process"].values()} | {t["set"] for t in factors["technologies"].values() if "set" in t}
    used |= {e["set"] for e in factors["engines"].values() if "set" in e} | {factors["diesel_default"], "farm-diesel"}
    assert used == set(factors["sets"])


def test_the_open_flows_give_the_calorific_values_back(factors) -> None:
    """The energy per unit written into the open files is the crosswalk's factor to FEDEFL's MJ."""
    crosswalk, problems = lci_flows.load_crosswalk(KIT / "lci/flows/fedefl-crosswalk.yaml", KIT / "schemas/lci-flow-crosswalk.schema.json")
    assert problems == []
    for key in KINDS[ENERGY]:
        spec = factors["flows"][key]
        entry = crosswalk["flows"][spec["uuid"]]
        assert entry["biosphere3"] == {k: spec[k] for k in ("name", "categories", "unit")}, key
        if key == "biomass":  # FEDEFL has biomass in kg: 16.34 MJ per kg, its own alternative unit
            assert entry["fedefl"]["unit"] == "kg" and entry["factor"] == pytest.approx(1 / 16.34, rel=1e-5)
        else:
            assert entry["fedefl"]["unit"] == "MJ" and entry.get("factor", 1) == spec["mj"], key


#: the TRACI 2.2 methods: id -> indicator key and unit
TRACI = {
    "traci-2-2-acidification": ("so2eq", "kg SO2-Eq"), "traci-2-2-ozone-depletion": ("cfc11eq", "kg CFC-11-Eq"),
    "traci-2-2-ozone-formation": ("o3eq", "kg O3-Eq"), "traci-2-2-particulate": ("pm25eq", "kg PM2.5-Eq"),
}


@pytest.fixture(scope="module")
def traci() -> dict[str, dict]:
    methods, problems = lci_flows.load_methods(KIT / "lci/methods", KIT / "schemas/lci-method.schema.json")
    assert problems == []
    return {m["id"]: m for m in methods if m["id"] in TRACI}


def test_every_method_file_gives_every_factor_a_source() -> None:
    methods, problems = lci_flows.load_methods(KIT / "lci/methods", KIT / "schemas/lci-method.schema.json")
    assert problems == [] and [m["id"] for m in methods] == ["ipcc-ar6-gwp", *TRACI]
    for method in methods:
        assert method["source"] and method["licence"] and all(f["source"].strip() for f in method["factors"])
    particulate = {f["flowable"]: f["pm25eq"] for f in methods[-1]["factors"]}
    assert particulate["Particulate matter, ≤ 2.5μm"] == 1 and all("TRACI 2.2" in f["source"] for m in methods[1:] for f in m["factors"])


def test_the_traci_methods_state_their_unit_and_name_known_flows(traci, crosswalk) -> None:
    """Every factor's flow is the crosswalk's flow to air of that name. The refrigerants, solvents and halons the
    library does not emit are in the ozone depletion method only, as NF3 is in the AR6 one."""
    air = {e["fedefl"]["name"]: e["fedefl"]["uuid"] for e in crosswalk["flows"].values() if e["fedefl"]["context"] == "emission/air"}
    for mid, (key, unit) in TRACI.items():
        assert {k: v["unit"] for k, v in traci[mid]["indicators"].items()} == {key: unit}
        outside = {f["flowable"] for f in traci[mid]["factors"] if air.get(f["flowable"]) != f["flow"]["uuid"]}
        if mid != "traci-2-2-ozone-depletion":
            assert outside == set(), mid
        else:
            assert "Methyl bromide" not in outside and not outside & set(air)
        assert all(f[key] > 0 and re.search(r"row \d+", f["source"]) for f in traci[mid]["factors"])


def test_the_factors_are_the_values_of_traci(traci) -> None:
    """Spot check against traci_2_2.xlsx, sheet Substances (rows 2663, 3946, 2675; 3946, 3821, 1814; 165, 212)."""
    value = {(mid, f["flowable"]): f[TRACI[mid][0]] for mid in TRACI for f in traci[mid]["factors"]}
    acid, smog, odp = ("traci-2-2-acidification", "traci-2-2-ozone-formation", "traci-2-2-ozone-depletion")
    assert [value[acid, n] for n in ("Sulfur dioxide", "Nitrogen oxides", "Ammonia")] == [1, 0.7, 1.88]
    assert [value[smog, n] for n in ("Nitrogen oxides", "Volatile organic compounds", "Carbon monoxide")] == [24.7936, 3.59536, 0.0556223]
    assert [value[odp, n] for n in ("Methyl bromide", "CFC-11")] == [0.51, 1]


def test_the_new_methods_decide_the_species_of_the_crosswalk(traci, crosswalk) -> None:
    """No air emission of the library is left out of ozone formation silently, no halogenated one of ozone depletion."""
    air = {e["fedefl"]["name"] for e in crosswalk["flows"].values() if e["fedefl"]["context"].startswith("emission/air")}
    decided = {mid: {f["flowable"] for f in m["factors"]} | set(m["not_characterised"]) for mid, m in traci.items()}
    assert air - decided["traci-2-2-ozone-formation"] == set()
    halogenated = {n for n in air if re.search(r"(?i)chloro|HFC|bromi|chlorine|iodine|phosgene|vinyl chl|methylene chl|hydrochl.*acid|trichloride", n)} - {"2,3,7,8-Tetrachlorodibenzo-p-dioxin", "Sodium hypochlorite", "Sodium chlorate"}
    assert halogenated - decided["traci-2-2-ozone-depletion"] == set()
    assert {n for n in air if re.search(r"(?i)acid$|^sulf|^nitr|ammonia|hydrogen sulf", n)} - {"Nitrogen"} - decided["traci-2-2-acidification"] == set()


def test_coal_electricity_acidification_and_ozone_by_hand(activities, traci, crosswalk) -> None:
    """EMEP Table 3-2, g per GJ: SO2 820, NOx 209, CO 8.7, NMVOC 1.0; over 3.6 / 0.39 MJ of coal."""
    act, gj = activities[("electricity-coal", "GLO")], 3.6 / 0.39 / 1000
    acid = _characterised(act, crosswalk, traci["traci-2-2-acidification"])["so2eq"]
    smog = _characterised(act, crosswalk, traci["traci-2-2-ozone-formation"])["o3eq"]
    assert acid == pytest.approx((820 + 0.7 * 209) * gj / 1000, rel=1e-5)
    assert smog == pytest.approx((24.7936 * 209 + 0.0556223 * 8.7 + 3.59536 * 1.0) * gj / 1000, rel=1e-5)


@pytest.mark.parametrize(("flow", "carried", "other"), [("Phosphate", FRESHWATER, MARINE), ("Nitrate", MARINE, FRESHWATER)])
@pytest.mark.parametrize("inputs", [[], [{"use": "diesel"}]])
def test_each_eutrophication_category_follows_its_own_nutrient(flow, carried, other, inputs) -> None:
    """Phosphorus alone never makes an activity carry marine eutrophication, nor nitrogen the freshwater one."""
    plan = oc.Plan()
    oc.further(plan, [{"flow": {"name": flow}}], inputs, "no such flow")
    assert plan.status[carried].startswith(f"{oc.CARRIED}, {flow.lower()}")
    assert plan.status[other].startswith(oc.INPUTS if inputs else oc.NOT)


def test_every_crop_carries_freshwater_eutrophication(activities, factors) -> None:
    _crops_carry(FRESHWATER, "phosphate", activities, factors)


def test_every_crop_carries_marine_eutrophication(activities, factors) -> None:
    _crops_carry(MARINE, "nitrate", activities, factors)


def _crops_carry(category: str, flow: str, activities, factors) -> None:
    """The crops of open_crops.py carry the nutrient in a positive amount and say so; no other activity does."""
    crops = {(a["id"], a["location"]) for a in yaml.safe_load((KIT / "lci/open/crops.yaml").read_text(encoding="utf-8"))["activities"]}
    assert crops and {k for k, a in activities.items() if _amounts(a, factors).get(flow, 0.0) > 0} == crops
    assert {k for k, a in activities.items() if _statement(a)[category].startswith(oc.CARRIED)} == crops
    assert all(f"{oc.CARRIED}, {flow}" in _statement(activities[k])[category] for k in crops)


def test_wheat_marine_eutrophication_by_hand(activities, factors) -> None:
    """Nitrate is the leached nitrogen behind the indirect N2O of the same activity."""
    act = activities[("wheat-grain-fr", "FR")]
    n_applied = found_n = None
    for item in act["emissions"]:
        if item["source"].startswith("Nitrate leached"):
            n_applied, found_n = (float(x) for x in re.findall(r"([\d.]+) kg N of", item["source"]))
    assert _amounts(act, factors)["nitrate"] == pytest.approx((n_applied + found_n) * 0.3 * 62.004 / 14.007, rel=1e-3)


def test_wheat_freshwater_eutrophication_by_hand(activities, factors) -> None:
    """Phosphorus is 5 % of what is applied, counted as phosphate."""
    act = activities[("wheat-grain-fr", "FR")]
    tsp = next(i["amount"] for i in act["inputs"] if i.get("use") == "triple-superphosphate")
    assert _amounts(act, factors)["phosphate"] == pytest.approx(tsp * 0.53628 * 61.948 / 141.945 * 0.05 * 94.971 / 30.974, rel=1e-4)


def test_every_mine_carries_its_mineral(activities, factors) -> None:
    flows = factors["flows"]
    for oid, (flow, amount, basis) in factors["minerals"].items():
        act = next(a for (i, _), a in activities.items() if i == oid)
        assert basis and "mj" not in flows[flow] and flow in KINDS[MINERALS]
        assert _amounts(act, factors)[flow] == pytest.approx(amount), oid
    assert {"lead-secondary", "copper-secondary", "limestone"}.isdisjoint(factors["minerals"])


def test_the_particulate_method_decides_every_particulate_flow_of_the_open_files(factors) -> None:
    crosswalk, _ = lci_flows.load_crosswalk(KIT / "lci/flows/fedefl-crosswalk.yaml", KIT / "schemas/lci-flow-crosswalk.schema.json")
    method = next(m for m in lci_flows.load_methods(KIT / "lci/methods", KIT / "schemas/lci-method.schema.json")[0] if m["id"] == "traci-2-2-particulate")
    decided = {f["flowable"] for f in method["factors"]} | set(method["not_characterised"])
    assert {crosswalk["flows"][factors["flows"][k]["uuid"]]["fedefl"]["name"] for k in KINDS[PM]} <= decided


# --- the cumulative energy demand (ADR 0074) ----------------------------------------------------------

GROUPS = {
    "fossil": {"coal-hard", "coal-brown", "gas", "oil"},
    "nuclear": {"uranium"},
    "renewable": {"hydro", "wind", "solar", "geothermal", "biomass"},
}


@pytest.fixture(scope="module")
def crosswalk() -> dict:
    return lci_flows.load_crosswalk(KIT / "lci/flows/fedefl-crosswalk.yaml", KIT / "schemas/lci-flow-crosswalk.schema.json")[0]


@pytest.fixture(scope="module")
def ced(crosswalk) -> dict:
    method, problems = lci_flows.load_energy_method(KIT / "lci" / lci_flows.ENERGY_FACTORS, crosswalk)
    assert problems == []
    return method


def _characterised(act: dict, crosswalk: dict, ced: dict) -> dict[str, float]:
    """The direct score per group as an installed open database gives it: the flows exported to FEDEFL
    (lci_flows.to_open) times the rows of the method table."""
    exchanges = [
        {"type": "biosphere", "name": i["flow"]["name"], "categories": "::".join(i["flow"]["categories"]), "unit": i["flow"]["unit"], "amount": i["amount"], "atlas flow uuid": i["flow"]["uuid"]}
        for i in [*(act.get("emissions") or []), *(act.get("resources") or [])]
    ]
    lci_flows.to_open(exchanges, crosswalk, act["id"])
    scores = dict.fromkeys(ced["indicators"], 0.0)
    for row in lci_flows.method_table(crosswalk, ced):
        scores[row["indicator"]] += row["factor"] * sum(e["amount"] for e in exchanges if e["atlas flow uuid"] == row["flow uuid"])
    return scores


def test_the_energy_method_is_versioned_and_sourced_and_groups_every_energy_flow(crosswalk, ced, factors) -> None:
    assert (ced["id"], ced["version"]) == ("cumulative-energy-demand", "1.0.0")
    assert lci_flows.method_meta(ced)["version"] == "1.0.0" and lci_flows.method_meta(ced)["file"] == "lci/open/sources/category-factors.yaml"
    assert ced["source"] and ced["convention"] and all(f["source"].strip() for f in ced["factors"])
    names = {k: crosswalk["flows"][factors["flows"][k]["uuid"]]["fedefl"]["name"] for k in KINDS[ENERGY]}
    rows = lci_flows.method_table(crosswalk, ced)
    for group, keys in GROUPS.items():
        assert {r["flow name"]: r["factor"] for r in rows if r["indicator"] == f"ced{group}"} == {names[k]: 16.34 if k == "biomass" else 1.0 for k in keys}
    assert {r["flow name"]: r["factor"] for r in rows if r["indicator"] == "cedtotal"} == {n: 16.34 if n == "Biomass" else 1.0 for n in names.values()}
    # no resource in MJ of the crosswalk is left out, and nothing but a resource has a factor
    assert {e["fedefl"]["name"] for e in crosswalk["flows"].values() if e["fedefl"]["unit"] == "MJ" and e["fedefl"]["context"].startswith("resource")} <= set(names.values())
    assert all(r["flow categories"].startswith("resource::") for r in rows)


def test_the_energy_method_gives_every_activity_the_energy_it_states(activities, crosswalk, ced, factors) -> None:
    """The kg, m3 and MJ of the files, through FEDEFL's units and the method, are the net calorific values again."""
    seen = dict.fromkeys(GROUPS, 0)
    for key, act in activities.items():
        stated, found = _mj(act, factors), _characterised(act, crosswalk, ced)
        for group, keys in GROUPS.items():
            expected = sum(v for k, v in stated.items() if k in keys)
            assert found[f"ced{group}"] == pytest.approx(expected, rel=1e-5, abs=1e-15), (key, group)
            seen[group] += expected > 0
        assert found["cedtotal"] == pytest.approx(sum(stated.values()), rel=1e-5, abs=1e-15), key
    assert all(n > 50 for n in seen.values()), seen


def test_the_energy_method_by_hand(activities, crosswalk, ced) -> None:
    coal = _characterised(activities[("electricity-coal", "GLO")], crosswalk, ced)
    assert coal == {"cedfossil": pytest.approx(3.6 / 0.39, rel=1e-5), "cednuclear": 0, "cedrenewable": 0, "cedtotal": pytest.approx(3.6 / 0.39, rel=1e-5)}
    wood = {"id": "wood", "resources": [{"flow": oc.load_factors(KIT)["flows"]["biomass"], "amount": 16.34}]}
    assert _characterised(wood, crosswalk, ced)["cedrenewable"] == pytest.approx(16.34, rel=1e-5)  # 1 kg in FEDEFL, not 1 MJ


@pytest.mark.parametrize(("old", "new", "message"), [
    ("nuclear: [uranium]", "nuclear: []", "uranium: in 0 groups"),
    ("nuclear: [uranium]", "nuclear: [uranium, gas]", "gas: in 2 groups"),
    ("nuclear: [uranium]", "nuclear: [uranium, water-any]", "water-any: no energy resource"),
    ("biomass: {value: 16.34,", "biomass: {value: 18,", "biomass: 18.0 MJ per kg times"),
    ("    biomass: {value: 16.34,", "    wind: {value: 16.34,", "biomass: FEDEFL counts it in kg"),
    ("  version: 1.0.0\n", "", "no version"),
])
def test_a_broken_energy_method_is_refused(tmp_path: Path, crosswalk, old, new, message) -> None:
    text = (KIT / "lci" / lci_flows.ENERGY_FACTORS).read_text(encoding="utf-8")
    assert text.count(old) == 1
    path = tmp_path / "category-factors.yaml"
    path.write_text(text.replace(old, new), encoding="utf-8")
    method, problems = lci_flows.load_energy_method(path, crosswalk)
    assert method is None and any(message in p for p in problems), problems


# --- the generator ----------------------------------------------------------------------------------


def test_the_hand_written_files_are_current_and_a_second_run_changes_nothing() -> None:
    for rel, text in oc.build(KIT).items():
        assert (KIT / rel).read_text(encoding="utf-8") == text, f"{rel} is stale: run python3 scripts/open_categories.py"


def test_strip_gives_the_file_back_and_a_changed_input_is_stale(tmp_path: Path, capsys, factors) -> None:
    text = (KIT / "lci/open/heat.yaml").read_text(encoding="utf-8")
    bare = oc.strip(text)
    assert oc.BEGIN not in bare and oc.STATEMENT not in bare and "Particulate Matter" not in bare
    assert oc.rewrite(bare, factors) == text
    shutil.copytree(KIT / "lci" / "open", tmp_path / "lci" / "open")
    target = tmp_path / "lci/open/heat.yaml"
    assert oc.main(["--library", str(tmp_path), "--check"]) == 0
    target.write_text(text.replace("amount: 0.0387597", "amount: 0.05"), encoding="utf-8")
    assert oc.main(["--library", str(tmp_path), "--check"]) == 1 and "heat.yaml is stale" in capsys.readouterr().err
    assert oc.main(["--library", str(tmp_path)]) == 0
    assert oc.main(["--library", str(tmp_path), "--check"]) == 0


def test_a_rule_for_no_activity_is_refused(tmp_path: Path) -> None:
    shutil.copytree(KIT / "lci" / "open", tmp_path / "lci" / "open")
    path = tmp_path / oc.FACTORS
    path.write_text(path.read_text(encoding="utf-8").replace("  hard-coal: [coal-hard,", "  no-such-coal: [coal-hard,"), encoding="utf-8")
    with pytest.raises(SystemExit, match="no-such-coal"):
        oc.build(tmp_path)


def test_trace_mass_by_hand(activities, factors):
    coal = _amounts(activities["electricity-coal", "GLO"], factors)
    gj = 3.6 / 0.39 / 1000
    assert coal["hg"] == pytest.approx(1.4e-6 * gj, rel=1e-5, abs=0)
    assert coal["teq"] == pytest.approx(10e-12 * gj, rel=1e-5, abs=0)
    assert _amounts(activities["lead", "GLO"], factors)["pb"] == pytest.approx(1.8e-3 / 1000)
    assert _amounts(activities["msw-incineration", "GLO"], factors)["hg"] == pytest.approx(18.8e-6 / 1000)


def test_steam_market_leaves_trace_emissions_to_boilers(activities, factors):
    assert _amounts(activities["steam-boiler-coal", "GLO"], factors)["hg"] > 0
    markets = [a for (oid, _), a in activities.items() if oid == "heat-from-steam"]
    assert markets and all(set(oc.TRACE).isdisjoint(_amounts(a, factors)) for a in markets)


def test_trace_flows_use_fedefl_air_identifiers(factors, crosswalk):
    # FEDEFL 1.4.0 flowlist.py calls esupy.make_uuid(flowable, context, unit).
    from uuid import NAMESPACE_OID, uuid3

    assert {k for row in factors["trace_mg"].values() for k in row} == set(oc.TRACE)
    for k in oc.TRACE:
        entry = crosswalk["flows"][factors["flows"][k]["uuid"]]["fedefl"]
        assert (entry["context"], entry["unit"]) == ("emission/air", "kg")
        assert entry["uuid"] == str(uuid3(NAMESPACE_OID, entry["name"].lower() + "/emission/air/kg"))
