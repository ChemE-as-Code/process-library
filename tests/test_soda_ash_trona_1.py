"""soda-ash-trona-1 (#1530): the main balances recomputed from the files, not from its script.

Fast and without core: the streams of process/flowsheet.yaml and the inventory of lca/dataset.yaml
are read as YAML and checked against stoichiometry, element balances and an enthalpy balance
written here, and the figures the folder states against both. scripts/monohydrate_balance.py is not
imported.
"""

from __future__ import annotations

import math
import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "soda-ash-trona-1"
FEEDS = ("S1", "S2", "S3", "S14")
PRODUCTS = ("S7", "S13", "S21", "S22", "S23")
# kg/kmol, from the formulas and the IUPAC 2021 abridged atomic weights
AW = {"H": 1.008, "C": 12.011, "N": 14.007, "O": 15.999, "Na": 22.990, "Si": 28.085, "S": 32.06, "Cl": 35.45}
ATOMS = {
    "TRONA": {"Na": 3, "C": 2, "H": 5, "O": 8}, "NA2CO3": {"Na": 2, "C": 1, "O": 3},
    "NA2CO3_L": {"Na": 2, "C": 1, "O": 3}, "MONO": {"Na": 2, "C": 1, "H": 2, "O": 4},
    "NACL": {"Na": 1, "Cl": 1}, "NA2SO4": {"Na": 2, "S": 1, "O": 4}, "INSOL": {"Si": 1, "O": 2},
    "H2O": {"H": 2, "O": 1}, "CH4": {"C": 1, "H": 4}, "O2": {"O": 2}, "N2": {"N": 2},
    "CO2P": {"C": 1, "O": 2}, "CO2F": {"C": 1, "O": 2},
}  # fmt: skip
MW = {c: sum(AW[e] * n for e, n in atoms.items()) for c, atoms in ATOMS.items()}


def _load(rel: str, root: Path = PROCESS) -> dict:
    return yaml.safe_load((root / rel).read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def sheet() -> dict:
    return _load("process/flowsheet.yaml")


@pytest.fixture(scope="module")
def kg(sheet) -> dict[str, dict[str, float]]:
    """kg/h by component of every material stream."""
    out = {}
    for s in sheet["streams"]:
        state = s["state"]["design"]
        if "flow" in state:
            comp = state["composition"]["values"]
            assert sum(comp.values()) == pytest.approx(1.0, abs=1e-6), s["id"]
            out[s["id"]] = {c: x * state["flow"]["value"] for c, x in comp.items()}
    return out


@pytest.fixture(scope="module")
def duty(sheet) -> dict[str, float]:
    return {s["id"]: s["state"]["design"]["duty"]["value"] for s in sheet["streams"] if s.get("kind") == "energy"}


def _elements(streams) -> dict[str, float]:
    out: dict[str, float] = {}
    for stream in streams:
        for c, m in stream.items():
            for e, n in ATOMS[c].items():
                out[e] = out.get(e, 0.0) + m / MW[c] * n
    return out


def _soda(stream: dict[str, float]) -> float:
    """Na2CO3 of a stream, crystal soda and dissolved soda together."""
    return (stream.get("NA2CO3", 0) + stream.get("NA2CO3_L", 0) + stream.get("MONO", 0) * MW["NA2CO3"] / MW["MONO"])


def test_the_plant_balances_close(kg):
    into, out = [kg[s] for s in FEEDS], [kg[s] for s in PRODUCTS]
    assert sum(sum(s.values()) for s in into) == pytest.approx(sum(sum(s.values()) for s in out), rel=1e-5)
    ein, eout = _elements(into), _elements(out)
    assert set(ein) == set(eout) == set(AW)
    for e in ein:  # the issue asks 0.1 % for mass, Na, C and water
        assert ein[e] == pytest.approx(eout[e], rel=1e-4), e
    # water by itself: with the ore's, the wash water and the fuel's
    ore_water = 2.5 * kg["S1"]["TRONA"] / MW["TRONA"] * MW["H2O"]
    fuel_water = 2 * kg["S2"]["CH4"] / MW["CH4"] * MW["H2O"]
    water_out = sum(kg[s].get("H2O", 0) for s in PRODUCTS)
    assert ore_water + fuel_water + kg["S14"]["H2O"] == pytest.approx(water_out, rel=1e-4)


def test_every_step_balances(sheet, kg):
    flows: dict[str, list[float]] = {}
    for s in sheet["streams"]:
        if s["id"] in kg:
            total = sum(kg[s["id"]].values())
            flows.setdefault(s["to"].split(".")[0], [0.0, 0.0])[0] += total
            flows.setdefault(s["from"].split(".")[0], [0.0, 0.0])[1] += total
    steps = [s["id"] for s in sheet["steps"]]
    assert len(steps) == 11
    for step in steps:
        assert flows[step][0] == pytest.approx(flows[step][1], rel=1e-4), step


def test_calcination_co2_against_stoichiometry_and_the_ipcc_factors(kg):
    trona = kg["S1"]["TRONA"]
    formed = trona / (2 * MW["TRONA"]) * 3 * MW["NA2CO3"]
    co2 = kg["S7"]["CO2P"]
    assert co2 == pytest.approx(trona / (2 * MW["TRONA"]) * MW["CO2P"], rel=1e-5)
    assert co2 / trona == pytest.approx(0.0974, abs=1e-4)  # IPCC 2006, as EPA's TSD quotes it
    assert co2 / formed == pytest.approx(0.138, abs=5e-4)
    # the fuel's CO2 is a component of its own
    assert kg["S7"]["CO2F"] == pytest.approx(kg["S2"]["CH4"] / MW["CH4"] * MW["CO2F"], rel=1e-5)
    # the soda formed: product, purge, tailings and dust, nothing lost unseen
    ends = {s: _soda(kg[s]) for s in PRODUCTS}
    assert sum(ends.values()) == pytest.approx(formed, rel=1e-5)
    assert ends["S21"] / formed == pytest.approx(0.0332, abs=1e-4)
    assert ends["S13"] / formed == pytest.approx(0.0040, abs=1e-4)
    assert ends["S22"] / formed == pytest.approx(0.962, abs=1e-3)


def test_liquor_crystals_and_purge(kg):
    clear, mother = kg["S12"], kg["S19"]
    assert clear["NA2CO3_L"] / sum(clear.values()) == pytest.approx(0.30, abs=1e-5)
    assert mother["NA2CO3_L"] / (mother["NA2CO3_L"] + mother["H2O"]) == pytest.approx(0.314, abs=1e-4)
    assert mother["NA2CO3_L"] / clear["NA2CO3_L"] == pytest.approx(0.30, abs=1e-3)
    # D-006: carbon in with the liquor (50 ppm) leaves with the purge at 5000 ppm of its soda
    carbon = 50e-6 * sum(clear.values())
    assert carbon / kg["S21"]["NA2CO3_L"] == pytest.approx(5000e-6, rel=1e-3)
    # the water evaporated is what the liquor holds beyond crystals, cake and purge
    crystal_water = kg["S18"]["MONO"] * MW["H2O"] / MW["MONO"]
    evaporated = clear["H2O"] - crystal_water - kg["S18"]["H2O"] - kg["S21"]["H2O"]
    assert kg["S15"]["H2O"] == pytest.approx(evaporated, rel=1e-4)


def test_energy_from_reaction_heats_and_latent_heat(sheet, kg, duty):
    """Coarse bounds by another path than the script's formation enthalpies per stream."""
    heat = {r["id"]: r["heat_of_reaction"]["value"] for r in _load("process/reactions.yaml")["reactions"]}
    # calciner: decomposition, sensible heat of ash and gas from 298 K, the shell loss
    decomposition = heat["CAL"] * kg["S1"]["TRONA"] / (2 * MW["TRONA"])
    ash = sum(kg["S4"].values()) * 1.12 * 150
    gas = sum(kg["S7"].values()) * 1.24 * 175
    fired = -heat["COMB"] * kg["S2"]["CH4"] / MW["CH4"]
    assert fired * 0.95 == pytest.approx(decomposition + ash + gas, rel=0.02)
    # evaporators: water evaporated over three effects of about 2.3 MJ/kg each
    economy = kg["S15"]["H2O"] * 2300 / (duty["Q1"] * 3600)
    assert 2.4 < economy < 3.0
    # dryer, by way of 298 K: the cake cooled from 348 K, dehydrated and dried there (2442 kJ/kg,
    # the latent heat at 298 K), the product heated to 423 K and the vapour to 393 K
    cake = kg["S18"]["MONO"] * 1.2 * 50 + (sum(kg["S18"].values()) - kg["S18"]["MONO"]) * 3.4 * 50
    dehydration = heat["DEH"] * kg["S18"]["MONO"] / MW["MONO"] + kg["S18"]["H2O"] * 2442
    warming = sum(kg["S22"].values()) * 1.15 * 125 + kg["S23"]["H2O"] * 1.9 * 95
    assert duty["Q4"] * 3600 * 0.95 == pytest.approx(dehydration + warming - cake, rel=0.02)
    # D-011: the total with boiler losses, GJ/t
    t = sum(kg["S22"].values()) / 1000
    total = (fired + (duty["Q1"] + duty["Q4"]) * 3600 / 0.85 + duty["P1"] * 3600) / 1e6 / t
    assert total == pytest.approx(4.88, abs=0.01)
    assert "**4.88 GJ/t**" in (PROCESS / "DESIGN.md").read_text(encoding="utf-8")


@pytest.fixture(scope="module")
def load_table() -> dict[str, float]:
    """kW by load of DESIGN.md D-013's table."""
    text = (PROCESS / "DESIGN.md").read_text(encoding="utf-8").split("### D-013")[1].split("**Boundary.**")[0]
    return {n.strip("* "): float(x) for n, x in re.findall(r"^\| ([^|]+) \| \**([\d.]+)\** \|", text, re.M)}


def _m3_s(stream: dict[str, float], temp: float) -> float:
    """Gas volume from the molar volume at 273.15 K and 1 atm; the dust takes none."""
    return sum(m / MW[c] for c, m in stream.items() if c != "NA2CO3") * 22.414 * temp / 273.15 / 3600


def _drum_kw(kg_h: float, arm: float, rpm: float) -> float:
    """Half an hour's bed, its centre of mass `arm` m off the axis: torque times angular speed."""
    return kg_h * 0.5 * 9.81 * arm * (rpm * math.pi / 30) / 1000 / 0.85


def test_electric_loads_recomputed_from_the_streams(kg, duty, load_table):
    """D-013: every load again from the flowsheet's streams and the parameters DESIGN.md states."""
    flow = {s: sum(c.values()) for s, c in kg.items()}
    gas = _m3_s(kg["S5"], 473.15)

    def lift(metres: dict[str, float]) -> float:  # kW, 1 t/h over 367 m is 1 kW
        return sum(flow[s] / 1000 * m for s, m in metres.items()) / 367.1

    # heat into the effects' liquor by the first law on their vapour: the latent heat at the mean
    # effect temperature (2.32 MJ/kg at 348 K), the liquor warmed or cooled to it, and the
    # heat of crystallisation of process/reactions.yaml
    heat = {x["id"]: x["heat_of_reaction"]["value"] for x in _load("process/reactions.yaml")["reactions"]}
    boiled = kg["S15"]["H2O"] * 2320
    sensible = flow["S12"] * 3.4 * (348 - 363)
    crystals = heat["CRY"] * kg["S18"]["MONO"] / MW["MONO"]
    effects = (boiled + sensible + crystals) / 3600  # kW
    cp = sum(kg["S17"][c] * x for c, x in {"MONO": 1.2, "NA2CO3_L": 1.7, "H2O": 4.19}.items()) / flow["S17"]
    circulation = effects / (cp * 3.0)  # kg/s

    expected = {
        "Kiln drive": _drum_kw(flow["S1"] + flow["S6"], 1.15, 2.5),
        "Combustion air blower": _m3_s(kg["S3"], 298.15) * 2.5 / 0.65,
        "Kiln induced-draught fan": gas * 3.0 / 0.65,
        # EPA: 35,144 ft2 for 50,000 acfm, 1.94 W/ft2; 1 m3/s is 2118.9 acfm
        "Electrostatic precipitator": gas * 2118.9 * 35144 / 50000 * 1.94e-3,
        "Dissolver agitator": flow["S9"] / 1300 * 0.5 * 0.5 / 0.95,
        "Clarifier and thickener rakes": 30.0,
        "Process pumps": lift({"S11": 50, "S13": 40, "S15": 30, "S17": 25, "S20": 25, "S21": 25,
                               "S8": 20, "S9": 20, "S10": 20}) / (0.70 * 0.95),
        "Crystallizer circulation pumps": circulation * 9.81 * 4 / 1000 / (0.75 * 0.95),
        "Vacuum pump": 200 / 3600 * 0.28705 * 313.15 * math.log(101.325 / 9) / 0.35,
        "Centrifuges": 3 * flow["S18"] / 1000,
        "Dryer drive": _drum_kw(flow["S18"], 1.0, 4.0),
        "Dryer exhaust fan": _m3_s(kg["S23"], 393.15) * 2.5 / 0.65,
        "Conveyors": lift({"S1": 40, "S22": 30, "S4": 20, "S6": 20, "S18": 15}) / 0.50,
    }  # fmt: skip
    expected["Auxiliaries"] = 0.10 * sum(expected.values())
    assert set(load_table) == {*expected, "Sum"}
    for name, kw in expected.items():
        # the circulation, and through it the auxiliaries, rests on the coarser heat balance above
        rel = {"Crystallizer circulation pumps": 0.03, "Auxiliaries": 0.02}.get(name, 0.003)
        assert load_table[name] == pytest.approx(kw, rel=rel), name
    assert duty["P1"] == pytest.approx(sum(expected.values()), rel=0.015)


def test_electricity_closes_from_the_loads_to_the_inventory(sheet, kg, duty, load_table):
    parts = sum(kw for name, kw in load_table.items() if name != "Sum")
    assert load_table["Sum"] == pytest.approx(parts, abs=0.5)
    assert load_table["Sum"] == pytest.approx(duty["P1"], abs=0.5)
    # one electricity stream, so nothing is counted beside the sum
    assert [s["id"] for s in sheet["streams"] if s["from"].startswith("POWER.")] == ["P1"]
    amount = {x["key"]: x["amount"] for x in _load("lca/dataset.yaml")["exchanges"]}
    assert amount["feed:POWER"] == pytest.approx(duty["P1"], rel=1e-5)
    per_kg = amount["feed:POWER"] / amount["product:SODA"]
    assert per_kg == pytest.approx(0.0326, abs=5e-5)
    # the sector's purchased electricity (DOE 2002, Table 3-1) stays a comparison, not an input
    sector = [1600 / (13.4 * 0.90718), 1300 / (15.8 * 0.90718)]  # kWh/t, 1992 and 1997
    assert sum(sector) / 2 == pytest.approx(111.1, abs=0.1)
    assert per_kg * 1000 < 0.5 * min(sector)
    kpi = _load("benchmarks/inorganic-chemicals.yaml", KIT)["kpis"]["trona-soda-ash-electricity"]
    assert kpi["references"][0]["range"] == pytest.approx([min(sector) / 1000, max(sector) / 1000], abs=1e-4)


def test_cooling_water_pumping_is_left_to_its_utility():
    """D-013: the linked cooling-tower dataset holds the pumps and fans, so P1 must not."""
    tower = {x["key"]: x for x in _load("lca/dataset.yaml", KIT / "processes" / "utility-cooling-tower")["exchanges"]}
    assert tower["feed:POWER"]["amount"] > 0
    boundary = (PROCESS / "DESIGN.md").read_text(encoding="utf-8").split("**Boundary.**")[1].split("**Comparison")[0]
    assert "cooling-water pumps and tower fans" in " ".join(boundary.split())


def test_inventory_per_kg_follows_the_streams(kg):
    data = _load("lca/dataset.yaml")
    amount = {x["key"]: x["amount"] for x in data["exchanges"]}
    soda = amount["product:SODA"]
    per_kg = sum(kg["S22"].values())
    for key, value in {
        "feed:ORE": sum(kg["S1"].values()),
        "feed:NG": sum(kg["S2"].values()),
        "feed:PW": sum(kg["S14"].values()),
        "product:TAIL": sum(kg["S13"].values()),
        "product:PURGE": sum(kg["S21"].values()),
        "emission:CO2P": kg["S7"]["CO2P"],
        "emission:CO2F": kg["S7"]["CO2F"],
        "emission:NA2CO3": kg["S7"]["NA2CO3"] + kg["S23"]["NA2CO3"],
    }.items():
        assert amount[key] / soda == pytest.approx(value / per_kg, rel=1e-4), key
    # AP-42 Table 8.12-1: 0.12 kg/t from the calciner and 0.25 kg/t from the dryer
    assert amount["emission:NA2CO3"] / soda == pytest.approx(0.37e-3, rel=1e-3)
    assert amount["feed:ORE"] / soda == pytest.approx(1.596, abs=5e-4)


def test_the_gaps_are_reported_not_linked():
    mapped = _load("lca/mappings.yaml")["exchanges"]
    flows = {f["key"]: f for f in _load("lca/lca.yaml")["flows"]}
    for key in ("feed:ORE", "product:TAIL", "product:PURGE", "emission:NA2CO3"):
        assert key not in mapped and flows[key]["missing"], key


def test_registry_coverage_and_markets():
    manifest = _load("process.yaml")
    assert (manifest["maturity"], manifest["validation"]["status"]) == ("concept", "unreviewed")
    assert manifest["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    main = next(o for o in manifest["chemistry"]["outputs"] if o["role"] == "main-product")
    assert main["chemical"] == "sodium-carbonate/dense"
    slugs = {c["slug"]: c for c in _load("chemicals/chemicals.yaml", KIT)["chemicals"]}
    assert {"trona", "trona-tailings", "soda-ash-purge-liquor"} <= set(slugs)
    assert [g["slug"] for g in slugs["sodium-carbonate"]["grades"]] == ["dense"]
    suppliers = {
        m["region"]: {s["technology"]: s.get("process") for s in m["suppliers"]}
        for m in _load("markets/sodium-carbonate.yaml", KIT)["markets"]
        if m["layer"] == "production-mix"  # a consumption mix's imports name a market, not a route
    }
    for region in ("GLO", "US", "CN", "KE"):
        assert suppliers[region]["natural"] == "soda-ash-trona-1", region
    assert suppliers["BW"]["natural"] is None  # brine, not trona ore (D-012)
