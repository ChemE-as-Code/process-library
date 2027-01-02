"""End-to-end climate check of the open LCI background (ADR 0052, #1755): do the open activities, solved
with their chains by bw2calc, give the climate result their ``source:`` texts claim?

The activities of ``lci/open/*.yaml`` are written into a temporary Brightway project (biosphere3 as
shipped with bw2io, packaged data, no network) and every technosphere input of ``use:`` form is linked
the way the open build links it: the ``open:`` target of ``lci/mappings.yaml`` at the default site (DE),
else its fallback. Inputs from a library dataset (``dataset:``) and the proxies need the Atlas build and
are left out here (``SKIPPED`` names them); the cases below assert only activities whose chain is closed.

The characterisation is an OWN minimal GWP100 table (tests/fixtures/ar6-gwp100.yaml, IPCC AR6 WG1
Table 7.15, cited facts), no LCIA method of a database. Note the basis of the sources: DESNZ states its
per-gas columns on AR5 GWPs (CH4 28, N2O 265) and the generator of the electricity uses AR5 WGIII figures,
so a hand sum with AR6 factors differs slightly; the tolerance of each case says how much.

    uv run --python 3.12 --with pytest --with pyyaml --with bw2calc --with bw2io pytest -m brightway \
        tests/test_open_background_climate.py
"""

from __future__ import annotations

import os
import tempfile
from pathlib import Path

import pytest

pytestmark = pytest.mark.brightway

os.environ["BRIGHTWAY2_DIR"] = tempfile.mkdtemp(prefix="atlas-open-gwp-")

if os.environ.get("ATLAS_REQUIRE_BRIGHTWAY"):  # CI: a missing package is a failure, not a skip
    import bw2calc as bc
    import bw2data as bd
    import bw2io as bi
    import yaml
else:
    yaml = pytest.importorskip("yaml")
    bd = pytest.importorskip("bw2data")
    bi = pytest.importorskip("bw2io")
    bc = pytest.importorskip("bw2calc")

KIT = Path(__file__).resolve().parents[1]
DB = "open-gwp"
METHOD = ("atlas-test", "climate change", "own AR6 GWP100")
SITE = "DE"  # default_site_location of lci/mappings.yaml

#: unused inputs by activity code, filled by the fixture: (activity, location) -> [what was left out]
SKIPPED: dict[str, list[str]] = {}


def _load_open() -> dict[tuple[str, str], dict]:
    activities = {}
    for path in sorted((KIT / "lci" / "open").glob("*.yaml")):
        for act in yaml.safe_load(path.read_text(encoding="utf-8"))["activities"]:
            activities[(act["id"], act["location"])] = act
    return activities


def _target(open_id: str, versions: dict[str, set[str]], fallback: str | None) -> tuple[str, str] | None:
    locations = versions.get(open_id, set())
    if SITE in locations and fallback:  # a version that follows the site
        return open_id, SITE
    if fallback and fallback in locations:
        return open_id, fallback
    return (open_id, next(iter(locations))) if len(locations) == 1 else None


@pytest.fixture(scope="module")
def gwp():
    bd.projects.set_current("atlas-open-gwp")
    if "biosphere3" not in bd.databases:
        bi.create_default_biosphere3()
    table = yaml.safe_load((KIT / "tests" / "fixtures" / "ar6-gwp100.yaml").read_text(encoding="utf-8"))["flows"]
    mappings = yaml.safe_load((KIT / "lci" / "mappings.yaml").read_text(encoding="utf-8"))["technosphere"]
    activities = _load_open()
    versions: dict[str, set[str]] = {}
    for open_id, location in activities:
        versions.setdefault(open_id, set()).add(location)

    if DB in bd.databases:
        del bd.databases[DB]
    data = {}
    for (open_id, location), act in activities.items():
        key = (DB, f"{open_id}:{location}")
        exchanges = [{"input": key, "amount": 1.0, "type": "production"}]
        SKIPPED[key[1]] = []
        for inp in act.get("inputs", []):
            use = inp.get("use")
            open_target = (mappings.get(use) or {}).get("open") or {}
            target = _target(open_target["activity"], versions, open_target.get("fallback")) if "activity" in open_target else None
            if target is None:
                SKIPPED[key[1]].append(use or "dataset")
                continue
            exchanges.append({"input": (DB, f"{target[0]}:{target[1]}"), "amount": float(inp["amount"]), "type": "technosphere"})
        for em in act.get("emissions", []):
            exchanges.append({"input": ("biosphere3", em["flow"]["uuid"]), "amount": float(em["amount"]), "type": "biosphere"})
        data[key] = {
            "name": act["name"], "reference product": act["reference_product"], "unit": act["unit"],
            "location": location, "type": "process", "exchanges": exchanges,
        }
    bd.Database(DB).write(data)

    method = bd.Method(METHOD)
    method.register(unit="kg CO2-eq")
    method.write([(("biosphere3", uuid), float(row["gwp100"])) for uuid, row in table.items()])
    return table


def _score(open_id: str, location: str) -> float:
    lca = bc.LCA({bd.get_node(database=DB, code=f"{open_id}:{location}"): 1.0}, METHOD)
    lca.lci()
    lca.lcia()
    return float(lca.score)


# --- the flows ---------------------------------------------------------------------------------


def test_every_flow_of_the_open_files_is_in_biosphere3_with_its_compartment_and_has_a_gwp_decision(gwp) -> None:
    """Every uuid is known to biosphere3 as shipped with bw2io, with the name, compartment and unit the
    open file gives, and the GWP table decides it (a flow with no entry would be silently zero)."""
    problems = []
    for (open_id, location), act in _load_open().items():
        for em in act.get("emissions", []):
            flow = em["flow"]
            try:
                node = bd.get_node(database="biosphere3", code=flow["uuid"])
            except Exception:  # noqa: BLE001 - bw2data raises its own error classes
                problems.append(f"{open_id}:{location}: uuid {flow['uuid']} ({flow['name']}) is not in biosphere3")
                continue
            if (node["name"], tuple(node["categories"]), node["unit"]) != (flow["name"], tuple(flow["categories"]), flow["unit"]):
                problems.append(f"{open_id}:{location}: {flow['uuid']} is {node['name']} {node['categories']} {node['unit']} in biosphere3, {flow['name']} {flow['categories']} {flow['unit']} here")
            if flow["uuid"] not in gwp:
                problems.append(f"{open_id}:{location}: flow {flow['name']} {flow['uuid']} has no entry in the GWP table")
    assert problems == []


def test_the_gwp_table_names_flows_as_biosphere3_does(gwp) -> None:
    for uuid, row in gwp.items():
        node = bd.get_node(database="biosphere3", code=uuid)
        assert (node["name"], list(node["categories"])) == (row["name"], list(row["categories"])), uuid


# --- per-unit climate results ------------------------------------------------------------------
# (activity, location, expected kg CO2e per unit, relative tolerance, what the figure is)
EXACT = [
    ("platinum", "GLO", 12500.0, 1e-9, "Nuss and Eckelman 2014 Table S38, Pt TOTAL, kg/kg"),
    ("rhodium", "GLO", 35100.0, 1e-9, "Nuss and Eckelman 2014 Table S38, Rh TOTAL, kg/kg"),
    ("cobalt-oxide", "GLO", 8.3 * 58.933 / 74.932, 1e-4, "Co 8.3 kg/kg times the Co fraction of CoO"),
    ("natural-gas-supply", "GLO", 0.3366, 1e-9, "DESNZ 2026 WTT natural gas, per m3"),
    ("diesel-supply", "GLO", 0.752, 1e-9, "DESNZ 2026 WTT diesel, per kg"),
    ("lube-oil", "GLO", 1.1168, 1e-9, "DESNZ 2026 WTT lubricants, per kg"),
    # lorry per tkm: tank-to-wheel CO2 0.10205 + CH4 7e-7 x 29.8 + N2O 5.6e-6 x 273 + diesel 0.03225 kg x 0.752
    ("lorry-freight", "GLO", 0.10205 + 7e-7 * 29.8 + 5.6e-6 * 273 + 0.03225 * 0.752, 1e-9, "DESNZ 2026 average HGV, tank-to-wheel plus the diesel's well-to-tank"),
    # furnace per MJ heat: CO2 0.064361 + CH4 3.5e-6 x 29.8 + N2O 1.1e-7 x 273 + gas 0.031826 m3 x the site's gas supply
    ("heat-natural-gas-furnace", "GLO", None, 1e-9, "DESNZ 2026 natural gas, 0.87 efficiency, the site's gas supply chain included"),
    # limestone: the quarry diesel's CO2 + DE grid electricity + diesel supply (a derived value through the chain)
    ("limestone", "GLO", None, 1e-9, "own CO2 0.0028062 + 0.0029845 kWh x grid DE + 0.00088683 kg x diesel supply"),
]


@pytest.mark.parametrize(("open_id", "location", "expected", "rel", "what"), EXACT, ids=[f"{c[0]}" for c in EXACT])
def test_per_unit_result_matches_the_figure_of_the_source(gwp, open_id, location, expected, rel, what) -> None:
    got = _score(open_id, location)
    if open_id == "limestone":
        assert SKIPPED[f"{open_id}:{location}"] == []
        expected = 0.0028062 + 0.0029845 * _score("electricity-mv", SITE) + 0.00088683 * 0.752
    if open_id == "heat-natural-gas-furnace":
        expected = 0.064361 + 3.5e-6 * 29.8 + 1.1e-7 * 273 + 0.031826 * _score("natural-gas-supply", SITE)
    assert SKIPPED[f"{open_id}:{location}"] == [], "a closed chain is asserted here"
    assert got == pytest.approx(expected, rel=rel), what


def test_coke_counts_coal_supply_firing_and_electricity_and_only_its_steam_is_left_to_the_proxy(gwp) -> None:
    """Coke per MJ (EU Iron and Steel BREF 2013): coal supply 0.016048 + firing 0.0040483 kg CO2e, plus the
    plant electricity 0.00043908 kWh at the site grid. Its steam (steam-heat, a unit proxy) is not solved here."""
    got = _score("coke-oven-coke", "GLO")
    assert SKIPPED["coke-oven-coke:GLO"] == ["steam-heat"]
    expected = 0.016048 + 0.0040483 + 0.00043908 * _score("electricity-mv", SITE)
    assert got == pytest.approx(expected, rel=1e-6)
    assert 29.294 * got == pytest.approx(0.594, rel=0.02)  # about 0.59 kg CO2e per kg coke before steam


# Grid electricity, kg CO2e per kWh at medium voltage, 2024 generation mix with life cycle factors and
# grid losses. Ranges, not exact: the generator's own numbers (tests/test_open_electricity.py checks them by
# hand); here a plausibility band from outside knowledge, per country: FR nuclear dominated (about 55 g),
# DE about 0.35 to 0.45, IN coal heavy (0.75 to 0.95 with the loss of 14 %), GLO about 0.45 to 0.60.
BANDS = {"FR": (0.04, 0.08), "DE": (0.33, 0.50), "IN": (0.70, 0.95), "GLO": (0.42, 0.60)}


@pytest.mark.parametrize("location", sorted(BANDS))
def test_grid_electricity_is_plausible_and_ordered_by_voltage(gwp, location) -> None:
    low, high = BANDS[location]
    medium, hv = _score("electricity-mv", location), _score("electricity-hv", location)
    assert low < medium < high, medium
    assert 0.8 * medium < hv < medium  # high voltage carries one third of the loss only


def test_electricity_climate_result_is_dominated_by_co2_and_methane_and_n2o_follow_ar6(gwp) -> None:
    """CH4 and N2O are characterised with 29.8 and 273: their share of a coal-heavy grid is small, never the bulk."""
    act = _load_open()[("electricity-mv", "IN")]
    by_flow = {e["flow"]["name"]: e["amount"] * gwp[e["flow"]["uuid"]]["gwp100"] for e in act["emissions"]}
    total = sum(by_flow.values())
    assert by_flow["Carbon dioxide, fossil"] / total > 0.97
    assert _score("electricity-mv", "IN") == pytest.approx(total, rel=1e-9)


def test_french_wheat_by_hand_from_the_yield_and_the_rates(gwp) -> None:
    """Wheat in France 2018 (#1815), per kg: 165 kg N/ha over the FAOSTAT yield, mean of 2017 to 2019.
    Field N2O by the Tier 1 factors, CO2 of urea and the field diesel; the fertilisers are Atlas datasets or
    chains of them and are not solved here."""
    act = _load_open()[("wheat-grain-fr", "FR")]
    grain = (7253.8 + 6768.0 + 7742.8) / 3  # kg/ha
    n = 165.0 / grain
    residue = 435687693.3057 / (35424140.0 * 1000)  # kg N in residues over production, FAOSTAT 2018
    n2o = 44 / 28 * (n * (0.01 + 0.1 * 0.01 + 0.3 * 0.0075) + residue * (0.01 + 0.3 * 0.0075))
    urea = n * (961394 * 0.46 + 2428304 * 0.35 * 0.46) / 2169735 / 0.46
    diesel = 4.47e3 / 43.0 / grain
    field = [e for e in act["emissions"] if e["source"].startswith("FIELD")]
    assert sum(e["amount"] for e in field if e["flow"]["name"] == "Dinitrogen monoxide") == pytest.approx(n2o, rel=1e-4)
    expected = 273 * n2o + urea * 44 / 60 + diesel * (3.16433 + 2.17e-5 * 29.8 + 1.74e-4 * 273 + 0.752) + 0.05 * _score("heat-natural-gas-furnace", "GLO")
    assert len(SKIPPED["wheat-grain-fr:FR"]) == 3  # urea, ammonium nitrate, potassium chloride (dataset inputs)
    phosphate = next(i["amount"] for i in act["inputs"] if i.get("use") == "triple-superphosphate")
    assert phosphate == pytest.approx(19.0 / grain / 0.53628, rel=1e-4)
    expected += phosphate * _score("triple-superphosphate-rock-phosphoric-acid", "GLO")
    assert _score("wheat-grain-fr", "FR") == pytest.approx(expected, rel=1e-4)


def test_no_activity_of_the_open_files_has_a_negative_or_absurd_climate_result(gwp) -> None:
    """A sweep: every activity solves, no result is negative (a sign slip) or above the figure of the
    heaviest sourced metal (rhodium). Cases that leave a dataset input out are only bounded from below."""
    for (open_id, location), _ in _load_open().items():
        score = _score(open_id, location)
        assert 0.0 <= score <= 35100.0 * 1.001, f"{open_id}:{location} {score}"


# --- #1811 batch 1: standalone screening products (ADR 0063) -------------------------------------
CH4_GWP, N2O_GWP = 29.8, 273.0


def test_batch_1811_1_fuel_water_and_kiln_activities_by_hand(gwp) -> None:
    """Single-figure supply chains (DESNZ 2026) and the kilns (IPCC 2006 Table 2.3 per MJ of fuel plus the fuel's chain)."""
    for open_id, figure in (("gasoline-supply", 0.81594), ("wood-pellets-supply", 0.177), ("fuelwood-supply", 0.05214),
                            ("biogas-supply", 0.10286), ("biomethane-supply", 0.77405), ("sustainable-aviation-fuel-supply", 0.67052),
                            ("water-tap", 0.1913)):
        assert _score(open_id, "GLO") == pytest.approx(figure, rel=1e-9), open_id
    assert _score("bitumen-supply", "GLO") == pytest.approx(_score("fuel-oil-supply", "GLO"), rel=1e-9)
    coal = 0.0946 + 1e-5 * CH4_GWP + 1.5e-6 * N2O_GWP + 0.0387597 * _score("hard-coal", "GLO")
    assert _score("heat-coal-kiln", "GLO") == pytest.approx(coal, rel=1e-9)
    gas = 0.0561 + 1e-6 * CH4_GWP + 1e-7 * N2O_GWP + 0.027689 * _score("natural-gas-supply", SITE)
    assert _score("heat-natural-gas-kiln", "GLO") == pytest.approx(gas, rel=1e-9)
    grid = _score("electricity-mv", SITE)
    assert _score("water-desalinated-ro", "GLO") == pytest.approx(4.0 * grid, rel=1e-9)
    assert _score("water-groundwater-pumped", "GLO") == pytest.approx(0.227006 * grid, rel=1e-9)
    assert _score("heat-heat-pump", "GLO") == pytest.approx(0.106838 * _score("electricity-lv", SITE), rel=1e-9)


def test_batch_1811_1_steam_per_kg_and_the_chp_pair(gwp) -> None:
    """Steam per kg is the site steam market times the enthalpy above make-up water; the CHP's two
    products by exergy add up to the whole plant (fuel chain and combustion) per kWh of electricity."""
    market = _score("heat-from-steam", SITE)
    assert _score("steam-low-pressure", "GLO") == pytest.approx(2.680309 * market, rel=1e-9)
    assert _score("steam-high-pressure", "GLO") == pytest.approx(2.737246 * market, rel=1e-9)
    plant = 10.285714e-6 * (56100 + 1 * CH4_GWP + 0.1 * N2O_GWP) + 0.284797 * _score("natural-gas-supply", SITE)
    pair = _score("electricity-chp-gas", "GLO") + 4.628571 * _score("heat-district-chp", "GLO")
    assert pair == pytest.approx(plant, rel=1e-4)
    assert _score("electricity-chp-gas", "GLO") / plant == pytest.approx(0.812923, rel=1e-4)  # exergy share, ADR 0056


# --- #1811 batch 5: metals, ferro-alloys and steel ------------------------------------------------


def test_batch_1811_5_single_factors_and_alloys_on_the_elements_by_hand(gwp) -> None:
    """Nuss and Eckelman 2014 rows as single flows; alloys are the sum of their elements plus the melting electricity."""
    for open_id, figure in (("gold", 12500.0), ("ruthenium", 2110.0), ("tantalum", 260.0), ("titanium-sponge", 45.1),
                            ("manganese-metal-electrolytic", 2.6), ("copper-secondary", 1.8), ("lead-secondary", 0.7)):
        assert _score(open_id, "GLO") == pytest.approx(figure, rel=1e-9), open_id
    assert _score("ferronickel", "GLO") == pytest.approx(9.2 / 0.25, rel=1e-9)  # the 25 % Ni alloy row per kg of nickel
    grid = _score("electricity-hv", SITE)
    assert _score("brass", "GLO") == pytest.approx(0.63 * 2.8 + 0.37 * 3.1 + 0.35 * grid, rel=1e-9)
    assert _score("vanadium-pentoxide", "GLO") == pytest.approx(0.5602 * 33.1, rel=1e-9)
    assert _score("solder-tin-lead", "GLO") == pytest.approx(0.6 * 17.1 + 0.4 * 1.3 + 0.2 * grid, rel=1e-9)
    assert _score("bronze", "GLO") == pytest.approx(0.88 * 2.8 + 0.12 * 17.1 + 0.35 * grid, rel=1e-9)


def test_batch_1811_5_secondary_aluminium_and_chromite_by_hand(gwp) -> None:
    """Secondary aluminium: diesel, shredding and furnace heat plus the plant's electricity; chromite: mine diesel and grid."""
    mv = _score("electricity-mv", SITE)
    expected = 0.005 * 0.752 + 0.2 * mv + 4.0 * _score("heat-natural-gas-furnace", "GLO")
    assert _score("aluminium-secondary", "GLO") == pytest.approx(expected, rel=1e-6)
    assert SKIPPED["aluminium-secondary:GLO"] == []
    assert _score("chromite", "GLO") == pytest.approx(0.009493 + 0.03 * mv + 0.003 * 0.752, rel=1e-6)
    # copper concentrate: 3.7 kWh and 0.463 kg diesel (its CO2 1.465 and its well-to-tank) per kg of copper
    assert _score("copper-concentrate", "GLO") == pytest.approx(1.465 + 3.7 * mv + 0.463 * 0.752, rel=1e-6)


def test_batch_1811_5_carbon_balance_of_the_furnace_activities(gwp) -> None:
    """The direct CO2 of the ferro-alloy furnaces and of the iron making is the carbon balance of the row (coke 0.8234 kg C
    per kg, electrode 0.98): a hand sum of the emission rows, independent of the inputs a dataset or proxy provides."""
    acts = _load_open()
    c2co2 = 44.009 / 12.011
    def direct(open_id: str) -> float:
        return sum(e["amount"] for e in acts[(open_id, "GLO")]["emissions"] if e["flow"]["name"].startswith("Carbon dioxide"))
    fesi = (0.75 * 24.022 / 28.086 / 0.85 + 0.075 * 0.98 - 0.002) * c2co2
    assert direct("ferrosilicon") == pytest.approx(fesi, rel=2e-4)
    femn = (0.52 * 0.8234 + 0.012 * 0.98 - 0.07) * c2co2
    assert direct("ferromanganese-high-carbon") == pytest.approx(femn, rel=2e-4)
    pig = (0.310 * 0.8234 + 0.170 * 0.6656 - 0.045) * c2co2
    assert direct("pig-iron") == pytest.approx(pig, rel=2e-4)
    sinter = 0.0453 * 0.8234 * c2co2 + 0.163 * 0.4397
    assert direct("iron-ore-sinter") == pytest.approx(sinter, rel=2e-4)
    assert 1.0 < direct("pig-iron") < 1.6 and 2.5 < direct("ferrosilicon") < 3.5  # IPCC Table 4.1 and 4.5 scale, recalled
# --- #1811 batch 4: inorganic chemicals, gases, refrigerants and fertilisers ------------------------


def test_batch_1811_4_mined_minerals_metal_salts_and_process_co2_by_hand(gwp) -> None:
    """Closed chains: the quarry-proxy minerals (limestone plus grinding electricity), the elements counted by
    their content (lithium, boron), and the process CO2 of the stoichiometric reactions (a lower bound where an
    Atlas dataset input is left out of this test, as SKIPPED says)."""
    grid = _score("electricity-mv", SITE)
    lime = _score("limestone", "GLO")
    assert _score("calcium-carbonate-ground-limestone-filler", "GLO") == pytest.approx(lime + 0.08 * grid, rel=1e-9)
    assert _score("agricultural-lime-ground-limestone", "GLO") == pytest.approx(lime + 0.02 * grid, rel=1e-9)
    assert _score("barite-mined-ground", "GLO") == pytest.approx(1.8 * lime + 0.12 * grid, rel=1e-9)
    assert _score("lithium-carbonate-by-its-lithium", "GLO") == pytest.approx(2 * 6.94 / 73.891 * 7.1, rel=1e-4)
    assert _score("lithium-hydroxide-by-its-lithium", "GLO") == pytest.approx(6.94 / 23.948 * 7.1, rel=1e-4)
    assert _score("borax-pentahydrate-by-its-boron", "GLO") == pytest.approx(4 * 10.81 / 291.35 * 1.5, rel=1e-3)
    # MgCO3 -> MgO + CO2: the carbonate CO2 alone is 44.01 / 40.30 per kg MgO; the chain only adds to it
    assert _score("magnesium-oxide-magnesite-calcination", "GLO") > 44.01 / 40.30
    # CaCO3 + 2 HNO3 -> Ca(NO3)2 + CO2 + H2O: 44.01 / 164.09 per kg
    assert _score("calcium-nitrate-limestone-nitric-acid", "GLO") > 44.01 / 164.09
    # the refrigerant blend is its two components half and half plus the blending electricity (closed)
    # the fugitive losses of the product gases (ASSUMED 0.5 % of production, AR6 GWP100 of Table 7.SM.7 and 7.15)
    r32_loss = 0.005 * 771  # = 3.855 kg CO2e per kg R-32
    r125_loss = 0.005 * 3740  # = 18.7 kg CO2e per kg R-125
    r410a_loss = 0.0025 * 771 + 0.0025 * 3740  # = 1.9275 + 9.35 = 11.2775 kg CO2e per kg blend (0.5 % of the blend, half R-32, half R-125)
    sf6_loss = 0.005 * 24300  # = 121.5 kg CO2e per kg SF6
    n2o_loss = 0.005 * 273  # = 1.365 kg CO2e per kg N2O
    r32 = _score("difluoromethane-from-dichloromethane-hf", "GLO")
    r125 = _score("pentafluoroethane-from-tetrachloroethylene-hf", "GLO")
    # the loss is the only emission of the two refrigerants (their other inputs are chains or dataset inputs left out here)
    assert r32 > r32_loss and r125 > r125_loss
    # the refrigerant blend is its two components half and half (each with its own production loss, inside its score) plus the
    # blending electricity and its own blending loss (closed)
    r410a = 0.5 * r32 + 0.5 * r125 + 0.02 * grid + r410a_loss
    assert _score("refrigerant-r410a-blend-r32-r125", "GLO") == pytest.approx(r410a, rel=1e-9)
    # SF6: only the electricity is solved here (sulfur and HF are dataset inputs, steam none): (10.927 + 0.2) kWh = 11.127 kWh, plus the loss 121.5
    assert _score("sulfur-hexafluoride-from-sulfur-and-fluorine", "GLO") == pytest.approx(11.127 * grid + sf6_loss, rel=1e-9)
    # N2O: the Atlas ammonium nitrate (a dataset input) and the steam proxy are left out here: 0.3 kWh plus the loss 1.365
    assert _score("nitrous-oxide-from-ammonium-nitrate-decomposition", "GLO") == pytest.approx(0.3 * grid + n2o_loss, rel=1e-9)


# --- #1811 batch 6: cement, concrete, glass, ceramics and gypsum products -------------------------


def test_batch_1811_6_building_materials_by_hand(gwp) -> None:
    """Closed-chain activities of batch 6 against hand sums of their stated inputs (stoichiometry and the
    ASSUMED amounts of the source texts); the cement and concrete chains reach the library's clinker
    (a dataset input) and are compared in the PR from the installed open build instead."""
    mv, kiln, lorry, lime = _score("electricity-mv", SITE), _score("heat-natural-gas-kiln", "GLO"), _score("lorry-freight", "GLO"), _score("limestone", "GLO")
    sand_gravel = _score("aggregates-sand-gravel", "GLO")
    assert sand_gravel == pytest.approx(0.5 * lime, rel=1e-9)
    assert _score("gypsum-natural", "GLO") == pytest.approx(0.5 * lime, rel=1e-9)
    assert _score("fly-ash", "GLO") == pytest.approx(0.002 * mv + 0.1 * lorry, rel=1e-9)
    assert _score("slag-ggbs", "GLO") == pytest.approx(0.07 * mv + 0.4 * kiln + 0.1 * lorry, rel=1e-9)
    stucco = 172.1676 / 145.1469 * 0.5 * lime + 1.6 * kiln + 0.03 * mv
    assert _score("plaster-gypsum", "GLO") == pytest.approx(stucco, rel=1e-6)
    assert _score("plasterboard", "GLO") == pytest.approx(0.94 * stucco + 2.2 * kiln + 0.05 * mv + 0.1 * lorry, rel=1e-6)
    # brick: BREF 2.31 GJ/t, 92 % fuel, 8 % electricity; 1.25 % CaCO3 calcined; 1.15 kg clay (the open quarry proxy) hauled 50 km
    brick = 1.15 * _score("clay", "GLO") + 2.31 * 0.92 * kiln + 2.31 * 0.08 / 3.6 * mv + 0.0575 * lorry + 0.0125 * 44.0095 / 100.0869
    assert _score("brick-clay-fired", "GLO") == pytest.approx(brick, rel=1e-6)
    # asphalt: 5 % bitumen (fuel oil chain), 95 % rock, 0.30 MJ gas, 4 kWh/t, 0.05 tkm
    asphalt = 0.05 * _score("bitumen-supply", "GLO") + 0.95 * lime + 0.30 * kiln + 0.004 * mv + 0.05 * lorry
    assert _score("asphalt-mixture", "GLO") == pytest.approx(asphalt, rel=1e-6)
    # white cement's process CO2: 0.95 x 0.67 CaO per kg of cement x 44.009 / 56.077
    white = next(a for (i, _), a in _load_open().items() if i == "cement-white")
    assert white["emissions"][0]["amount"] == pytest.approx(0.95 * 0.67 * 44.0095 / 56.0774, rel=1e-4)


def test_batch_1811_6_glass_carbonate_co2_is_the_stoichiometry_of_the_batch(gwp) -> None:
    """The CO2 of the soda ash, dolomite and limestone of the float batch (13.8 % Na2O, 8.6 % CaO, 4.1 % MgO)
    is 0.2102 kg per kg of glass (IPCC 2006 carbonate factors 0.415, 0.477, 0.440 are the same numbers),
    times 1 - cullet share; the melting gas is the BREF midpoint of 6 GJ per tonne."""
    acts = {i: a for (i, _), a in _load_open().items()}
    na2co3 = 0.138 * 105.9884 / 61.9789
    dolomite = 0.041 / (40.3044 / 184.4013)
    limestone = (0.086 - dolomite * 56.0774 / 184.4013) * 100.0869 / 56.0774
    co2 = na2co3 * 44.0095 / 105.9884 + dolomite * 2 * 44.0095 / 184.4013 + limestone * 44.0095 / 100.0869
    assert co2 == pytest.approx(0.2102, abs=2e-4)
    assert acts["glass-flat-float"]["emissions"][0]["amount"] == pytest.approx(0.8 * co2, rel=1e-4)
    gas = next(i for i in acts["glass-flat-float"]["inputs"] if i.get("use") == "heat-natural-gas-kiln")
    assert gas["amount"] == pytest.approx(6.0)
    assert acts["glass-container"]["emissions"][0]["amount"] < acts["glass-flat-float"]["emissions"][0]["amount"]  # more cullet, less lime
    # dolomitic lime: 2 CO2 per CaO.MgO
    assert acts["dolomitic-lime"]["emissions"][0]["amount"] == pytest.approx(2 * 44.0095 / (56.0774 + 40.3044), rel=1e-4)


# --- #1811 batch 9: wood, paper, pulp and fibres ----------------------------------------------------------------


def test_batch_1811_9_wood_and_paper_by_hand(gwp) -> None:
    """Open-only chains of batch 9 against hand sums of their stated inputs (the Atlas-linked inputs, kraft pulp,
    PET, urea and formalin, are not in this harness and are compared in the PR from the installed open build).
    Biogenic CO2 is not a flow, so the wood chain is the machine diesel, the haul and the mill energy."""
    mv, lorry, diesel = _score("electricity-mv", SITE), _score("lorry-freight", "GLO"), _score("diesel-supply", "GLO")
    bio = _score("steam-boiler-biomass", "GLO")
    steam = _score("heat-from-steam", SITE) if ("heat-from-steam", SITE) in _load_open() else _score("heat-from-steam", "GLO")
    dsl = 1.7 * 0.835 / 900
    wood = dsl * diesel + dsl * 43.0 * 74.1 / 1000 + 0.1 * lorry
    assert _score("wood-roundwood-industrial", "GLO") == pytest.approx(wood, rel=1e-4)
    saw = 1.9 * wood + 0.06 * mv + 0.35 * (0.8 * bio + 0.2 * 3.6 * steam)
    assert _score("sawnwood", "GLO") == pytest.approx(saw, rel=1e-4)
    tmp = 1.9 * wood + 2.6 * mv + 0.33 * (0.5 * bio + 0.5 * 3.6 * steam)
    assert _score("pulp-mechanical", "GLO") == pytest.approx(tmp, rel=1e-4)
    paper = 0.1 * lorry + 0.05 * mv
    assert _score("paper-recovered-collection", "GLO") == pytest.approx(paper, rel=1e-4)
    pulp = 1.25 * paper + 0.45 * mv + 0.243 * (0.5 * bio + 0.5 * 3.6 * steam)
    assert _score("pulp-recycled-recovered-paper", "GLO") == pytest.approx(pulp, rel=1e-4)
    # no activity of the batch emits biogenic CO2 or a negative total
    assert 0 < _score("wood-roundwood-industrial", "GLO") < 0.05

# --- #1811 batch 2: transport services and waste treatment -----------------------------------------
def test_batch_1811_2_transport_and_waste_by_hand(gwp) -> None:
    """Road: DESNZ direct gases plus the diesel chain; ships and aircraft: direct gases plus the DESNZ well-to-tank;
    the electric ones are the site's grid times the energy per unit; waste: the EPA hub figures."""
    diesel = _score("diesel-supply", "GLO")
    assert _score("lorry-articulated-over-33t", "GLO") == pytest.approx(
        0.07708 + 1e-5 / 28 * CH4_GWP + 0.00125 / 265 * N2O_GWP + 0.07708 / 3.16433 * diesel, rel=2e-5)
    container = 0.01612 + 0.00365  # DESNZ total (CO2e) of the average container ship plus its well-to-tank, per tonne-km
    assert _score("container-ship-freight", "GLO") == pytest.approx(container, rel=0.01)  # AR5 against AR6 weights of CH4, N2O
    grid_hv, grid_lv = _score("electricity-hv", SITE), _score("electricity-lv", SITE)
    assert _score("rail-freight-electric", "GLO") == pytest.approx(0.14 / 3.6 * grid_hv, rel=1e-5)
    assert _score("passenger-car-electric", "GLO") == pytest.approx(0.20358 / 1.6 * grid_lv, rel=1e-5)
    # landfill of mixed MSW: 0.58 t CO2e per short ton, AR4 methane carries all but 0.02 t of it
    k = 1000 / 907.185
    assert _score("msw-landfill", "GLO") == pytest.approx(0.02 * k + (0.58 - 0.02) * k / 25 * 27.0, rel=1e-5)
    # WARM 6-18 without recovery, adding back stored carbon before converting methane.
    assert _score("msw-landfill-no-recovery", "GLO") == pytest.approx((0.02 + (1.27 + 0.21 - 0.02) * 27 / 25) * k, rel=1e-5)
    assert _score("weee-recycling-sorting", "GLO") == pytest.approx(0.02 * k, rel=1e-5)
    assert _score("metal-scrap-recycling-sorting", "GLO") == pytest.approx(0.23 * k, rel=1e-5)
    # Unallocated hourly rates per 5 t of bales. The standalone fixture omits Atlas and proxy inputs.
    assert SKIPPED["waste-polyolefin-pyrolysis:GLO"] == ["dataset", "sodium-hydroxide", "water", "cooling-water"]
    stack = 1243.91 + 0.020663 * CH4_GWP + 0.0020663 * N2O_GWP
    assert _score("waste-polyolefin-pyrolysis", "GLO") == pytest.approx((stack + 1720.2 * _score("electricity-mv", SITE)) / 5000)
    assert _score("msw-incineration", "GLO") == pytest.approx(0.43 * k, rel=1e-5)
    assert _score("methane-venting", "GLO") == pytest.approx(CH4_GWP, rel=1e-5)



def test_soybean_oil_energy_follows_from_the_cited_greet_figures() -> None:
    """Crushing and refining energy of soybean-oil-refined from the R&D GREET 2024 figures (ANL/ESIA-24/21 Tables 15
    and 26, #1804): Btu per lb and carrier shares to kWh per kg of refined oil, mass allocation on the crushing only."""
    act = _load_open()[("soybean-oil-refined", "GLO")]
    amounts = {i["use"]: i["amount"] for i in act["inputs"]}
    allocated = 1.0256 * 0.206  # kg crude per kg refined x mass share of the oil
    crushing, refining = (btu_per_lb * 2.326 / 3600 for btu_per_lb in (1756, 314.8))  # kWh per kg
    assert amounts["electricity"] == pytest.approx(crushing * 0.135 * allocated + refining * 0.126, abs=1e-6)
    # fuel to delivered heat with the efficiency the linked heat entry divides by
    assert amounts["heat-natural-gas"] == pytest.approx(0.87 * (crushing * 0.79301 * allocated + refining * 0.653), abs=1e-6)
    assert amounts["steam-boiler-coal"] == pytest.approx(0.83 * (crushing * 0.045 * allocated + refining * 0.217), abs=1e-6)
    assert amounts["n-hexane"] == pytest.approx(0.003 * allocated, abs=1e-6)
    assert act["emissions"][0]["amount"] == pytest.approx(0.316 * 5.2 * allocated, abs=1e-5)


# --- #1811 batch 3: organic chemicals, monomers, rubbers, resins, surfactants, fermentation products ------


def test_batch_1811_3_organic_chemicals_by_hand(gwp) -> None:
    """Closed-chain activities of batch 3 against hand sums of their stated inputs (the steam heat is a proxy and the
    Atlas feeds are dataset inputs, both left out of this test's chain, so equality holds for the inputs that remain),
    and the process CO2 of the carbon balances against the stoichiometry of their source texts."""
    acts = {i: a for (i, _), a in _load_open().items()}
    mv, lorry = _score("electricity-mv", SITE), _score("lorry-freight", "GLO")
    corn, glucose, soy = _score("corn-grain-farm-assumed", "GLO"), _score("glucose-corn-wet-milling", "GLO"), _score("soybean-oil-refined", "GLO")
    assert _score("starch-maize-wet-milling", "GLO") == pytest.approx(corn / (0.60 * 0.95) + 0.25 * mv, rel=1e-6)
    assert _score("high-fructose-corn-syrup-isomerisation", "GLO") == pytest.approx(glucose + 0.1 * mv, rel=1e-6)
    assert _score("sorbitol-glucose-hydrogenation", "GLO") == pytest.approx(180.156 / 182.172 * glucose + 0.25 * mv, rel=1e-3)  # hydrogen is an Atlas entry
    assert _score("lysine-hydrochloride-fermentation-glucose", "GLO") == pytest.approx(glucose / 0.45 + 2.0 * mv, rel=1e-6)  # ammonia, HCl: Atlas
    assert _score("ethylene-glycol-recovered-distillation", "GLO") == pytest.approx(0.2 * lorry + 0.1 * mv, rel=1e-6)
    assert _score("turpentine-sulfate-digester-relief", "GLO") == pytest.approx(0.03 * mv, rel=1e-6)
    assert _score("soap-sodium-fatty-acid-saponification", "GLO") == pytest.approx(0.96946 * soy + 0.1 * mv, rel=1e-4)  # NaOH: Atlas
    # process CO2 by carbon balance (fossil CO2 of the activity itself)
    def co2(open_id: str) -> float:
        return next(e["amount"] for e in acts[open_id]["emissions"] if e["flow"]["uuid"] == "349b29d1-3e58-4c66-98b9-9d1a076efd2e")
    c_co2 = 44.009 / 12.011
    assert co2("melamine-from-urea") == pytest.approx(3 * 44.009 / 126.123, rel=1e-3)  # 3 CO2 per melamine
    assert co2("carbon-black-furnace-aromatic-oil") == pytest.approx((1 / 0.60 * 0.90 - 0.97) * c_co2, rel=1e-4)  # oil C minus black C
    assert co2("dimethyl-carbonate-oxidative-carbonylation") == pytest.approx(0.31095 * (1 / 0.9 - 1) * 44.009 / 28.010, rel=1e-3)
    assert co2("methyl-isobutyl-ketone-acetone") == pytest.approx(1.15973 * (1 / 0.9 - 1) * 36.033 / 58.080 * c_co2, rel=1e-3)
    assert co2("dimethyl-terephthalate-witten-process") == pytest.approx(0.54673 * (1 / 0.92 - 1) * 96.088 / 106.17 * c_co2, rel=1e-3)
    assert co2("benzaldehyde-toluene-chlorination-hydrolysis") == pytest.approx(0.86824 * (1 / 0.85 - 1) * 84.077 / 92.14 * c_co2, rel=1e-3)
    # the synthetic-rubber recipes use the monomer shares of their texts and the yield
    sbr = {i.get("dataset", {}).get("product", i.get("use")): i["amount"] for i in acts["styrene-butadiene-rubber-emulsion"]["inputs"]}
    assert sbr["product:BDP"] == pytest.approx(0.765 / 0.97, rel=1e-3) and sbr["styrene-monomer"] == pytest.approx(0.235 / 0.97, rel=1e-3)


def test_tetrabutylammonium_bromide_closes_its_balance_and_replaces_the_generic_reagent(gwp) -> None:
    """#1748: 4 n-butanol + NH3 + HBr -> TBAB + 4 water at 90 % yield, the loss burnt; the mapping names it."""
    open_id = "tetrabutylammonium-bromide-from-n-butanol-ammonia-and-hydrogen-bromide"
    act = _load_open()[(open_id, "GLO")]
    amounts = {i.get("dataset", {}).get("product", i.get("use")): i["amount"] for i in act["inputs"]}
    tbab, made = 322.375, 0.90
    feeds = {"product:NBOL": 4 * 74.123, "ammonia": 17.031, "product:HBRACID": 80.912}
    for key, mass in feeds.items():
        assert amounts[key] == pytest.approx(mass / tbab / made, rel=1e-4), key
    assert sum(amounts[k] for k in feeds) == pytest.approx((1 + 4 * 18.015 / tbab) / made, rel=1e-4)
    co2 = (1 / made - 1) * 16 * 44.009 / tbab
    assert _score(open_id, "GLO") == pytest.approx(co2 + amounts["electricity"] * _score("electricity-mv", SITE), rel=1e-4)  # feeds, steam: Atlas
    mappings = yaml.safe_load((KIT / "lci" / "mappings.yaml").read_text(encoding="utf-8"))
    assert mappings["technosphere"]["tetrabutylammonium-bromide"]["open"]["activity"] == open_id


def test_methyl_isobutyl_carbinol_closes_its_balance_and_is_mapped(gwp) -> None:
    """#1744: 2 acetone + H2 -> MIBK + water, MIBK + H2 -> MIBC, 90 % yield each, the losses burnt; the mapping names it."""
    open_id = "methyl-isobutyl-carbinol-from-acetone"
    activities = _load_open()

    def inputs(code: str) -> dict[str, float]:
        return {i.get("dataset", {}).get("product", i.get("use")): i["amount"] for i in activities[(code, "GLO")]["inputs"]}

    amounts = inputs(open_id)
    acetone, h2, water, mibk, mibc = 58.080, 2.016, 18.015, 100.161, 102.177
    ketone_yield, carbinol_yield = 0.90, 0.90
    ketone = mibk / mibc / carbinol_yield  # kg MIBK per kg MIBC
    h2_second = h2 / mibc / carbinol_yield
    assert amounts["product:ACETONE"] == pytest.approx(2 * acetone / mibc / ketone_yield / carbinol_yield, rel=1e-4)
    assert amounts["hydrogen"] == pytest.approx(h2 / mibc / ketone_yield / carbinol_yield + h2_second, rel=1e-3)
    # the MIBK step is the library's own MIBK entry, scaled: a change of one must reach the other
    ketone_entry = inputs("methyl-isobutyl-ketone-acetone")
    assert amounts["product:ACETONE"] == pytest.approx(ketone * ketone_entry["product:ACETONE"], rel=1e-3)
    assert amounts["hydrogen"] == pytest.approx(ketone * ketone_entry["hydrogen"] + h2_second, rel=1e-3)
    assert amounts["electricity"] == pytest.approx(ketone * ketone_entry["electricity"] + 0.1, abs=0.005)
    assert amounts["steam-heat"] == pytest.approx(ketone * ketone_entry["steam-heat"] + 0.5, abs=0.005)
    # in = product + reaction water + the losses of the two steps
    loss = (1 / ketone_yield - 1) * ketone * (mibk + water) / mibk + (1 / carbinol_yield - 1)
    assert amounts["product:ACETONE"] + amounts["hydrogen"] == pytest.approx(1 + ketone * water / mibk + loss, rel=1e-4)
    co2 = (1 / (ketone_yield * carbinol_yield) - 1) * 6 * 44.009 / mibc
    assert _score(open_id, "GLO") == pytest.approx(co2 + amounts["electricity"] * _score("electricity-mv", SITE), rel=1e-4)  # feeds, steam: Atlas
    mappings = yaml.safe_load((KIT / "lci" / "mappings.yaml").read_text(encoding="utf-8"))
    assert mappings["technosphere"]["methyl-isobutyl-carbinol"]["open"]["activity"] == open_id


def test_batch_1811_7_plastics_recycling_and_conversion_by_hand(gwp) -> None:
    """Batch 7: the recycled-pellet activities (closed chains of grid, steam, gas and water) against hand sums of
    their stated inputs, and the DOE Btu per lb conversions and BREF per-tonne figures of the polymer activities."""
    acts = {i: a for (i, _), a in _load_open().items()}
    mv = _score("electricity-mv", SITE)
    steam = _score("heat-from-steam", SITE)
    gas = _score("heat-natural-gas-furnace", "GLO")
    tap, ww = _score("water-tap", "GLO"), _score("wastewater-treatment", "GLO")
    kwh = 1141 * 0.000293071 / 0.45359237  # DOE Table 3-2 sheet production, kWh per kg on site
    # sorting and washing per kg of flake over the 0.80 yield, then the extruder: 60 % electricity, 40 % gas heat
    hdpe = (0.35 * mv + 1.0 * steam + 0.0005 * tap + 0.0005 * ww) / 0.8 + 0.6 * kwh * mv + 0.4 * kwh * 3.6 * gas
    assert _score("plastic-recycled-pellet-hdpe", "GLO") == pytest.approx(hdpe, rel=1e-4)
    assert _score("plastic-recycled-pellet-pp", "GLO") == pytest.approx(hdpe, rel=1e-4)

    def amount(act: str, use: str) -> float:
        return sum(i["amount"] for i in acts[act]["inputs"] if i.get("use") == use)

    btu = 0.000293071 / 0.45359237
    # conversion: the DOE intensity splits 60 % electricity, 40 % gas heat
    assert amount("plastic-blow-moulded-bottle-hdpe", "electricity") == pytest.approx(0.6 * 3081 * btu, rel=1e-3)
    assert amount("plastic-blow-moulded-bottle-hdpe", "heat-natural-gas-furnace") == pytest.approx(0.4 * 3081 * btu * 3.6, rel=1e-3)
    assert amount("polypropylene-film-biaxially-oriented", "polypropylene-granulate") == pytest.approx(1 / 0.95, rel=1e-3)
    # EPS (BREF Table 4.14): 0.939 t styrene, 0.065 t pentane, 1.8 GJ per tonne
    assert amount("polystyrene-expandable", "styrene-monomer") == pytest.approx(0.939)
    assert amount("polystyrene-expandable", "heat-from-steam") + amount("polystyrene-expandable", "electricity") * 3.6 == pytest.approx(1.8, rel=1e-3)
    # EVA (BREF Table 3.10): 1020 kg monomer and 1250 kWh per tonne
    assert amount("ethylene-vinyl-acetate", "ethylene") + amount("ethylene-vinyl-acetate", "vinyl-acetate-atlas") == pytest.approx(1.02, rel=1e-4)
    assert amount("ethylene-vinyl-acetate", "electricity") == pytest.approx(1.25)
    # PBT: stoichiometry of PTA and butanediol over the 220.22 repeat unit
    assert amount("polybutylene-terephthalate", "terephthalic-acid-atlas") == pytest.approx(166.13 / 220.22 * 1.01, rel=1e-4)
    # flexible foam: the CO2 of 3.5 parts of water, fossil, per kg of foam
    co2 = acts["polyurethane-flexible-foam"]["emissions"][0]["amount"]
    assert co2 == pytest.approx(3.5 / 18.015 * 44.01 / (100 + 44 + 3.5 + 1.5 - 3.5 / 18.015 * 44.01), rel=1e-3)


def test_freight_1822_by_hand(gwp) -> None:
    """Net tonne-km with site electricity, including empty returns for dedicated vehicles."""
    mv = _score("electricity-mv", SITE)
    lv = _score("electricity-lv", SITE)
    hv = _score("electricity-hv", SITE)
    for mode, expected in {
        "pipeline-gas": 0.518 * 288 * 0.262364 / 75 / 3.6 * mv,
        "pipeline-oil": 60 / 850 / 0.75 / 3.6 * mv,
        "pipeline-products": 0.125 / 3.6 * mv,
        "pipeline-co2": 1 / 12 / 3.6 * mv,
        "cryogenic-lorry": 2.2 / 2.7 * mv,
        "pressurised-gas-trailer": 2.2 / 0.765 * mv,
        "last-mile-van": 0.25862 / 0.36 * lv,
        "tank-wagon-chemicals": 0.14 * 110 / (3.6 * 85) * hv,
    }.items():
        assert _score(f"freight-{mode}", "GLO") == pytest.approx(expected, rel=1e-5)


def test_batch_3169_grid_losses_and_water_services(gwp) -> None:
    mv = _score("electricity-mv", SITE)
    assert _score("electricity-transmission-loss-service", "GLO") == pytest.approx(_score("electricity-hv", SITE) / 19)
    assert _score("electricity-battery-storage", "GLO") == pytest.approx(mv * 18 / 82)
    assert _score("electricity-ev-charging", "GLO") == pytest.approx(_score("electricity-lv", SITE))
    tap = _score("water-tap", "GLO")
    for product, head, feed in (
        ("water-steam-condensate-return", 30, 0),
        ("water-industrial-process-treated", 10, tap),
        ("water-cooling-makeup", 15, tap),
        ("water-irrigation-drip", 20, 0),
        ("water-reclaimed-reuse", 40, 0),
    ):
        assert _score(product, "GLO") == pytest.approx(feed + mv * head * 9.80665 / 2160), product
    assert _score("water-supply-network-loss", "GLO") == pytest.approx(tap)
    assert _score("water-ice", "GLO") == pytest.approx(tap + mv * 417600 / 7200)
    assert _score("heat-industrial-waste", "GLO") == pytest.approx(mv / (83.6 * 21.6))
    assert _score("coal-briquettes", "GLO") == pytest.approx(_score("hard-coal", "GLO") + mv / 36)
