"""power-generation-coal-1 (#1819): the folder's numbers against a hand calculation.

Fast and without core. The expected values are worked out here from NETL's coal analysis and
flows (DOE/NETL-2023/4320, Case B12A), not taken from scripts/pc_balance.py:

- carbon, sulfur and ash close over the gas path, and the coal's CO2 stays apart from the
  limestone's;
- every material step of the gas path closes in mass;
- the net export is gross power less the auxiliaries (core does not balance the bus T901, L-3),
  and the efficiencies on HHV and LHV follow from it;
- the outlets agree with NETL's own outlet streams, which the balance does not read as inputs;
- the electricity has no inventory_key, the ash and the gypsum take no credit, and the coal
  links the shared hard-coal entry;
- the documents state the numbers of the flowsheet.
"""

from __future__ import annotations

import csv
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
KIT = ROOT / "processes" / "power-generation-coal-1"

COAL = 214_574.0  # kg/h as received, Exhibit 4-65
C, S, ASH = 0.6375, 0.0251, 0.0970  # as received, Exhibit 2-4
HHV, LHV = 27_113.0, 26_151.0  # kJ/kg as received
M_C, M_S, M_CO2, M_SO2, M_CACO3 = 12.011, 32.06, 44.009, 64.058, 100.086


def _load(rel: str):
    return yaml.safe_load((KIT / rel).read_text())


@pytest.fixture(scope="module")
def state():
    return {s["id"]: s["state"]["design"] for s in _load("process/flowsheet.yaml")["streams"]}


@pytest.fixture(scope="module")
def inventory():
    with (KIT / "lca" / "inventory.csv").open() as f:
        return {row["key"]: float(row["quantity"]) for row in csv.DictReader(f)}


def _flow(state, sid):
    return state[sid]["flow"]["value"]


def _part(state, sid, comp):
    return _flow(state, sid) * state[sid]["composition"]["values"].get(comp, 0.0)


def _duty(state, qid):
    return state[qid]["duty"]["value"]


def test_the_coals_carbon_closes(state):
    carbon = COAL * C
    char = _part(state, "S4", "CARB") + _part(state, "S12", "CARB") - _flow(state, "S9")
    assert char == pytest.approx(0.006 * carbon, rel=2e-3)  # 0.6 % unburnt, Exhibit 4-62
    air = _part(state, "S2", "CO2") + _part(state, "S7", "CO2") + _part(state, "S19", "CO2")
    stack = _part(state, "S20", "CO2")
    assert (stack - air) * M_C / M_CO2 + char == pytest.approx(carbon, rel=1e-3)


def test_the_limestone_co2_is_counted_apart(state):
    reacted = _part(state, "S15", "CACO3") - _part(state, "S21", "CACO3")
    assert _part(state, "S20", "CO2L") == pytest.approx(reacted * M_CO2 / M_CACO3, rel=2e-3)
    assert _part(state, "S20", "CO2L") < 0.02 * _part(state, "S20", "CO2")


def test_sulfur_and_ash_close(state):
    out = (
        _part(state, "S12", "CASO4") * M_S / 136.14
        + _part(state, "S21", "GYPS") * M_S / 172.17
        + _part(state, "S20", "SO2") * M_S / M_SO2
    )
    assert out == pytest.approx(COAL * S, rel=1e-3)
    ash = _part(state, "S4", "ASH") + _part(state, "S12", "ASH")
    assert ash == pytest.approx(COAL * ASH, rel=1e-3)
    absorbed = 1 - _part(state, "S20", "SO2") / _part(state, "S14", "SO2")
    assert absorbed == pytest.approx(0.98, abs=0.002)  # the FGD's design removal


@pytest.mark.parametrize(
    ("into", "out"),
    [
        (("S1", "S2"), ("S3", "S4")),
        (("S3", "S5", "S22"), ("S6",)),
        (("S6", "S7", "S8", "S9", "S10"), ("S11",)),
        (("S11",), ("S12", "S13")),
        (("S15", "S16"), ("S17",)),
        (("S14", "S17", "S18", "S19"), ("S20", "S21", "S10")),
    ],
)
def test_the_gas_path_closes_in_mass(state, into, out):
    total = sum(_flow(state, s) for s in into)
    assert sum(_flow(state, s) for s in out) == pytest.approx(total, rel=1e-5)


def test_net_power_and_efficiencies(state):
    gross = _duty(state, "Q2")
    aux = sum(_duty(state, f"Q{i}") for i in range(5, 16))
    net = _duty(state, "Q16")
    assert aux == pytest.approx(35_950.0, abs=0.1)  # Exhibit 4-65
    assert net == pytest.approx(gross - aux, abs=0.1)
    hhv, lhv = (net / (COAL * h / 3600.0) * 100 for h in (HHV, LHV))
    assert hhv == pytest.approx(40.2, abs=0.1) and lhv == pytest.approx(41.7, abs=0.1)
    for name in ("DESIGN.md", "README.md", "process.yaml"):
        text = (KIT / name).read_text()
        assert f"{hhv:.2f} %" in text and f"{lhv:.2f} %" in text, name


def test_the_steam_side_energy_closes(state):
    # boiler heat + condensate pump work + feed heaters' loop = shaft work + condenser duty,
    # to the rounding of NETL's printed enthalpies
    shaft = _duty(state, "Q2") + _duty(state, "Q3")
    assert _duty(state, "Q1") == pytest.approx(shaft + _duty(state, "Q4"), rel=0.005)
    assert _duty(state, "Q1") / (COAL * HHV / 3600.0) == pytest.approx(0.880, abs=0.005)


def test_outlets_agree_with_netls_streams(state):
    # Exhibit 4-64; none of these is an input of the balance
    for sid, netl in {"S13": 2_448_262.0, "S20": 2_657_150.0, "S12": 19_473.0, "S21": 35_056.0}.items():
        assert _flow(state, sid) == pytest.approx(netl, rel=0.005), sid


def test_the_inventory_per_kwh(state, inventory):
    net = _duty(state, "Q16")
    assert inventory["feed:COAL"] == pytest.approx(COAL / net, rel=1e-4)
    co2 = inventory["emission:CO2"] + inventory["emission:CO2L"]
    assert co2 == pytest.approx(0.779, abs=0.001)  # NETL Exhibit 4-67, kg/kWh net
    for key, comp in {"CO2": "CO2", "CO2L": "CO2L", "SO2": "SO2", "NO2": "NO2"}.items():
        assert inventory[f"emission:{key}"] == pytest.approx(_part(state, "S20", comp) / net, rel=1e-3)
    # AP-42 Table 1.1-19: 0.04 lb CH4 and 0.03 lb N2O per short ton of coal
    assert inventory["emission:CH4"] == pytest.approx(inventory["feed:COAL"] * 0.04 / 2000, rel=1e-3)
    assert inventory["emission:N2O"] == pytest.approx(inventory["feed:COAL"] * 0.03 / 2000, rel=1e-3)
    dust = sum(inventory[f"emission:{k}"] for k in ("PM2.5", "PM2.5-10", "PM10-plus"))
    assert inventory["emission:PM2.5"] / dust == pytest.approx(0.53, abs=0.001)


def test_links_and_cut_offs():
    manifest = _load("process.yaml")
    for row in manifest["chemistry"]["outputs"]:
        if row["chemical"].startswith("electricity"):
            assert "inventory_key" not in row
    links = _load("lca/mappings.yaml")["exchanges"]
    assert links["feed:COAL"]["use"] == "hard-coal"
    assert links["product:GYP"]["use"] == "material-recovery"
    assert links["product:FA"]["use"] == links["product:BA"]["use"] == "inert-waste-landfill"
    assert "no inventory_key" in (KIT / "DESIGN.md").read_text()


def test_status_and_registration():
    manifest = _load("process.yaml")
    assert manifest["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert manifest["maturity"] == "concept"
    assert manifest["validation"]["status"] == "unreviewed"
    coverage = yaml.safe_load((ROOT / "coverage.yaml").read_text())["entries"]
    entry = next(e for e in coverage if e["id"] == "power-generation")
    assert "power-generation-coal-1" in {c["process"] for c in entry["covered_by"]}
    forms = sorted((ROOT / ".github" / "ISSUE_TEMPLATE").glob("[1-4]-*.yml"))
    assert len(forms) == 4
    for form in forms:
        assert '- "power-generation-coal-1"' in form.read_text(), form.name
