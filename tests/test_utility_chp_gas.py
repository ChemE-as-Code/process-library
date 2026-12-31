"""The gas turbine CHP utility (processes/utility-chp-gas, #1750): mass, element and energy balances
checked by hand against the committed flowsheet and dataset, independently of core and of the
folder's balance script; its exergy allocation; and that it never becomes an automatic supplier."""

from __future__ import annotations

from pathlib import Path

import pytest

yaml = pytest.importorskip("yaml")

KIT = Path(__file__).resolve().parents[1]
ENTRY = KIT / "processes" / "utility-chp-gas"
M = {"CH4": 16.043, "O2": 31.998, "N2": 28.014, "AR": 39.948, "CO2": 44.009, "H2O": 18.015}
ATOMS = {"CH4": {"C": 1, "H": 4}, "CO2": {"C": 1, "O": 2}, "H2O": {"H": 2, "O": 1}, "O2": {"O": 2}, "N2": {"N": 2}, "AR": {"Ar": 1}}
LB, MMBTU = 0.45359237, 1.05505585262e6 / 3600  # kg; kWh
LHV = 802584.0 / 16.043 / 3600  # kWh/kg methane, from the formation enthalpies of materials.yaml
# IAPWS-95: saturated steam and water at 1100 kPa(a), saturated steam and water at 120 kPa(a), make-up at 15 degC, kJ/kg
H_G, H_F, H_DG, H_DF, H_MU = 2780.648, 781.028, 2683.053, 439.359, 63.267
S_G, S_MU = 6.5520, 0.2243  # kJ/(kg K): steam tables, saturated steam at 11 bar(a) and water at 15 degC


def _yaml(rel: str) -> dict:
    return yaml.safe_load((ENTRY / rel).read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def streams() -> dict[str, dict]:
    return {s["id"]: s for s in _yaml("process/flowsheet.yaml")["streams"]}


@pytest.fixture(scope="module")
def amounts() -> dict[str, float]:
    return {e["key"]: e["amount"] for e in _yaml("lca/dataset.yaml")["exchanges"]}


def _flow(streams: dict, sid: str) -> float:
    return streams[sid]["state"]["design"]["flow"]["value"]


def _duty(streams: dict, sid: str) -> float:
    return streams[sid]["state"]["design"]["duty"]["value"]


def _kmol(streams: dict, sid: str) -> dict[str, float]:
    """kmol/h by component of a gas stream given by mass flow and mole fractions."""
    composition = streams[sid]["state"]["design"]["composition"]
    assert composition["basis"] == "mole_fraction"
    x = composition["values"]
    total = _flow(streams, sid) / sum(x[c] * M[c] for c in x)
    return {c: total * x[c] for c in x}


def test_mass_balances(streams: dict) -> None:
    f = {sid: _flow(streams, sid) for sid in (f"S{i}" for i in range(1, 15))}
    assert f["S4"] == pytest.approx(f["S1"] + f["S3"], rel=1e-6)
    assert f["S5"] == f["S4"]
    assert f["S10"] == pytest.approx(f["S11"] + f["S14"], abs=0.2)
    assert f["S11"] == pytest.approx(f["S12"] + f["S13"], abs=0.2)
    assert f["S6"] + f["S7"] == pytest.approx(f["S8"] + f["S9"], abs=0.2)
    # over the fence: what enters leaves
    assert f["S1"] + f["S2"] + f["S6"] == pytest.approx(f["S5"] + f["S8"] + f["S12"] + f["S14"], abs=0.5)


def test_element_balances_of_the_turbine(streams: dict) -> None:
    def atoms(*ids: str) -> dict[str, float]:
        out: dict[str, float] = {}
        for sid in ids:
            for component, n in _kmol(streams, sid).items():
                for element, count in ATOMS[component].items():
                    out[element] = out.get(element, 0.0) + n * count
        return out

    into, out = atoms("S1", "S3"), atoms("S5")
    assert set(into) == {"C", "H", "O", "N", "Ar"}
    for element, n in into.items():
        assert out[element] == pytest.approx(n, rel=2e-4), element


def test_the_machine_is_the_catalogues_system_3(streams: dict) -> None:
    fuel = _flow(streams, "S2")
    assert fuel * 55.49 / 3.6 == pytest.approx(124.2 * MMBTU, rel=1e-5)  # HHV
    assert _flow(streams, "S4") == pytest.approx(334000 * LB, rel=1e-5)
    assert _duty(streams, "Q1") == pytest.approx(9950, abs=0.5)  # core's conversion step less Q2
    assert _duty(streams, "Q7") == pytest.approx(52.36 * MMBTU, rel=1e-5)
    assert (9950 + _duty(streams, "Q7")) / (fuel * 55.49 / 3.6) == pytest.approx(0.695, abs=5e-4)
    # the calculated stack against the catalogue's 322 degF, which the design does not use
    assert streams["S5"]["state"]["design"]["temperature"]["value"] == pytest.approx((322 - 32) / 1.8 + 273.15, abs=12)


def test_the_bus_and_the_water_side_close(streams: dict) -> None:
    q = {i: _duty(streams, f"Q{i}") for i in range(1, 8)}
    assert q[1] == pytest.approx(q[4] + q[5] + q[6], abs=0.1)
    steam, bd, feed = _flow(streams, "S11"), _flow(streams, "S14"), _flow(streams, "S10")
    pump = q[5] * 3600 / feed  # kJ/kg, all of it heats the water
    assert q[7] == pytest.approx((steam * H_G + bd * H_F - feed * (H_DF + pump)) / 3600, rel=1e-4)
    # deaerator
    into = _flow(streams, "S6") * H_MU + _flow(streams, "S7") * H_G
    assert into == pytest.approx(_flow(streams, "S8") * H_DG + _flow(streams, "S9") * H_DF, rel=1e-3)


def test_the_plants_energy_balance_closes(streams: dict) -> None:
    fuel = _flow(streams, "S2") * LHV
    steam = _flow(streams, "S12") * (H_G - H_MU) / 3600
    # sensible heat of the stack gas by mean heat capacities between 25 and 151 degC, kJ/(kmol K)
    cp = {"N2": 29.2, "O2": 29.9, "AR": 20.79, "CO2": 40.0, "H2O": 34.0}
    dt = streams["S5"]["state"]["design"]["temperature"]["value"] - 298.15
    stack = sum(n * cp[c] for c, n in _kmol(streams, "S5").items() if c in cp) * dt / 3600
    cold = (sum(n * {"N2": 29.1, "O2": 29.3, "AR": 20.79}[c] for c, n in _kmol(streams, "S1").items()) + _kmol(streams, "S2")["CH4"] * 35.5) * 10 / 3600
    water = (_flow(streams, "S14") * (H_F - H_MU) + _flow(streams, "S8") * (H_DG - H_MU)) / 3600
    out = _duty(streams, "Q6") + steam + stack + _duty(streams, "Q2") + _duty(streams, "Q3") + water + cold
    assert out == pytest.approx(fuel, rel=2e-3)  # the hand heat capacities; the script closes within 0.2 kW
    assert _duty(streams, "Q6") / fuel == pytest.approx(0.299, abs=1e-3)
    assert (_duty(streams, "Q6") + steam) / fuel == pytest.approx(0.753, abs=1e-3)


def test_the_steam_is_the_registry_grade(streams: dict) -> None:
    export = streams["S12"]["state"]["design"]
    assert export["pressure"]["value"] == 1100.0
    assert export["temperature"]["value"] == pytest.approx(457.21, abs=0.02)
    outputs = {o["chemical"] for o in _yaml("process.yaml")["chemistry"]["outputs"]}
    assert {"steam/mp-11bara", "electricity/medium-voltage"} <= outputs


def test_dataset_emissions(amounts: dict) -> None:
    kmol = amounts["feed:NG"] / M["CH4"]
    assert amounts["emission:CO2"] == pytest.approx(kmol * M["CO2"], rel=2e-4)
    assert amounts["emission:H2O"] == pytest.approx(2 * kmol * M["H2O"] + amounts["product:VENT"], rel=2e-4)
    # EPA catalogue, Table 3-8, System 3 without SCR: lb per MWh of its 9.95 MW
    for key, factor in (("NOx", 0.69), ("CO", 0.70), ("NMVOC", 0.08)):
        assert amounts[f"emission:{key}"] == pytest.approx(factor * 9.95 * LB, rel=1e-3), key
    # AP-42 Table 3.1-2a: lb per MMBtu HHV
    for key, factor in (("CH4", 8.6e-3), ("N2O", 3.0e-3), ("PM2.5", 6.6e-3)):
        assert amounts[f"emission:{key}"] == pytest.approx(factor * 124.2 * LB, rel=1e-3), key


def test_exergy_allocation(amounts: dict) -> None:
    allocation = _yaml("lca/lca.yaml")["allocation"]
    assert allocation["method"] == "exergy" and set(allocation["coproducts"]) == {"steam", "ELEC"}
    given = {p: v["exergy"] for p, v in allocation["properties"].items()}
    # Carnot factor at the mean temperature dh/ds of raising the steam from water at 15 degC (ADR 0056)
    dh = H_G - H_MU
    assert given["steam"] == pytest.approx(dh * (1 - 298.15 * (S_G - S_MU) / dh), rel=2e-3)
    assert given["ELEC"] == 3600.0
    steam, power = amounts["product:steam"] * given["steam"], amounts["product:ELEC"] * given["ELEC"]
    assert steam / (steam + power) == pytest.approx(0.3165, abs=2e-4)
    assert "steam 31.6%, ELEC 68.4%" in (ENTRY / "lca/results.md").read_text(encoding="utf-8")


def test_break_even_grid_intensity(amounts: dict) -> None:
    """DESIGN.md D-009: the CHP against the gas boiler plus grid power."""
    boiler = {e["key"]: e["amount"] for e in yaml.safe_load(
        (KIT / "processes/utility-steam-ng-boiler/lca/dataset.yaml").read_text(encoding="utf-8"))["exchanges"]}
    scale = amounts["product:steam"] / boiler["product:steam"]
    extra = amounts["emission:CO2"] - scale * boiler["emission:CO2"]
    assert extra / (amounts["product:ELEC"] + scale * boiler["feed:POWER"]) == pytest.approx(0.314, abs=1e-3)


def test_never_an_automatic_supplier() -> None:
    manifest = _yaml("process.yaml")
    for output in manifest["chemistry"]["outputs"]:
        if output["chemical"].split("/")[0] in ("steam", "electricity"):
            assert "inventory_key" not in output and "no inventory_key" in output["note"], output


def test_published_as_an_unreviewed_concept() -> None:
    manifest = _yaml("process.yaml")
    assert manifest["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert (manifest["maturity"], manifest["validation"]["status"]) == ("concept", "unreviewed")
    covered = {c["process"] for e in yaml.safe_load((KIT / "coverage.yaml").read_text(encoding="utf-8"))["entries"]
               if e["id"] == "steam-generation" for c in e["covered_by"]}
    assert covered == {"utility-steam-ng-boiler", "utility-chp-gas"}
