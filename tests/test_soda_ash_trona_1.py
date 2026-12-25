"""soda-ash-trona-1 (#1530): the main balances recomputed from the files, not from its script.

Fast and without core: the streams of process/flowsheet.yaml and the inventory of lca/dataset.yaml
are read as YAML and checked against stoichiometry, element balances and an enthalpy balance
written here, and the figures the folder states against both. scripts/monohydrate_balance.py is not
imported.
"""

from __future__ import annotations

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
    assert total == pytest.approx(5.17, abs=0.01)
    assert "5.17 GJ/t" in (PROCESS / "DESIGN.md").read_text(encoding="utf-8")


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
    }
    for region in ("GLO", "US", "CN", "KE"):
        assert suppliers[region]["natural"] == "soda-ash-trona-1", region
    assert suppliers["BW"]["natural"] is None  # brine, not trona ore (D-012)
