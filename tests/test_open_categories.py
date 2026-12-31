"""Energy, water and particulate matter of the open background (#1813): every activity of lci/open/*.yaml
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

ENERGY, WATER, PM = oc.CATEGORIES
KINDS = {
    ENERGY: {"coal-hard", "coal-brown", "gas", "oil", "uranium", "hydro", "wind", "solar", "geothermal", "biomass"},
    WATER: {"water-cooling", "water-any", "water-river", "water-well", "water-sea", "water-to-air", "water-to-river"},
    PM: {"pm25", "pm10", "tsp", "so2", "nox", "nh3"},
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
    """The flows of the three categories by the key of category-factors.yaml."""
    keys = {f["uuid"]: k for k, f in factors["flows"].items()}
    # SO2 from a high stack is the same pollutant in another compartment (chemicals-tier0.yaml)
    keys["78c3efe4-421c-4d30-82e4-b97ac5124993"] = "so2"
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
    pattern = rf" {ENERGY} (.*)\. {WATER} (.*)\. {PM} (.*) {re.escape(oc.LAST)}"
    match = re.fullmatch(pattern, text)
    assert match, (act["id"], text)
    return dict(zip(oc.CATEGORIES, match.groups(), strict=True))


@pytest.mark.parametrize("category", oc.CATEGORIES)
def test_every_activity_carries_the_category_or_says_what_it_does_not_model(category, activities, factors) -> None:
    """The acceptance of #1813: carried here if and only if a flow is here, through the inputs only where there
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


def test_coal_electricity_by_hand(activities, factors) -> None:
    """1 kWh at 39 %: 9.2308 MJ of coal; 1005 gal per MWh withdrawn, 687 evaporated; EMEP Table 3-2 per GJ."""
    act = activities[("electricity-coal", "GLO")]
    fuel = 3.6 / 0.39
    assert _mj(act, factors) == {"coal-hard": pytest.approx(fuel, rel=1e-5)}
    found = _amounts(act, factors)
    assert found["water-cooling"] == pytest.approx(1005 * 3.785411784e-6, rel=1e-5)
    assert found["water-to-air"] == pytest.approx(687 * 3.785411784e-6, rel=1e-5)
    assert found["water-cooling"] == pytest.approx(found["water-to-air"] + found["water-to-river"], rel=1e-5)
    assert (found["pm25"], found["pm10"], found["tsp"]) == pytest.approx(tuple(g * fuel * 1e-6 for g in (3.4, 7.7 - 3.4, 11.4 - 7.7)), rel=1e-5)
    assert (found["so2"], found["nox"]) == pytest.approx((820 * fuel * 1e-6, 209 * fuel * 1e-6), rel=1e-5)
    # the CO2 of the activity over the 94.6 kg per GJ of the same fuel, less the 60 g upstream, is the same energy
    assert (act["emissions"][0]["amount"] - 0.060) / 0.0946 == pytest.approx(fuel, rel=1e-4)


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
    """1 MJ of heat at 87 %: 0.031826 m3, whose supply carries 1.1494 MJ; the CO2 at 56 kg per GJ agrees."""
    act = activities[("heat-natural-gas-furnace", "GLO")]
    [gas] = act["inputs"]
    fuel = gas["amount"] * _mj(activities[("natural-gas-supply", "DE")], factors)["gas"]
    assert fuel == pytest.approx(1 / 0.87, rel=1e-4) and not _mj(act, factors)
    assert act["emissions"][0]["amount"] / 0.0561 == pytest.approx(fuel, rel=5e-3)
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


def test_every_method_file_gives_every_factor_a_source() -> None:
    methods, problems = lci_flows.load_methods(KIT / "lci/methods", KIT / "schemas/lci-method.schema.json")
    assert problems == [] and [m["id"] for m in methods] == ["ipcc-ar6-gwp", "traci-2-2-particulate"]
    for method in methods:
        assert method["source"] and method["licence"] and all(f["source"].strip() for f in method["factors"])
    particulate = {f["flowable"]: f["pm25eq"] for f in methods[1]["factors"]}
    assert particulate["Particulate matter, ≤ 2.5μm"] == 1 and all("TRACI 2.2" in f["source"] for f in methods[1]["factors"])


def test_the_particulate_method_decides_every_particulate_flow_of_the_open_files(factors) -> None:
    crosswalk, _ = lci_flows.load_crosswalk(KIT / "lci/flows/fedefl-crosswalk.yaml", KIT / "schemas/lci-flow-crosswalk.schema.json")
    method = lci_flows.load_methods(KIT / "lci/methods", KIT / "schemas/lci-method.schema.json")[0][1]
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
