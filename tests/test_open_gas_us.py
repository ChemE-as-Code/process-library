"""scripts/open_gas_us.py: open natural gas supply of US regions (#3164, ADR 0086)."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import open_gas_us as ogu  # noqa: E402

CO2 = ogu.open_gas.CO2["uuid"]
CH4 = ogu.open_gas.CH4["uuid"]


@pytest.fixture(scope="module")
def model() -> ogu.Model:
    return ogu.Model(ROOT)


@pytest.fixture(scope="module")
def activities() -> dict[str, dict]:
    return {a["location"]: a for a in yaml.safe_load((ROOT / ogu.OUTPUT).read_text(encoding="utf-8"))["activities"]}


def test_committed_output_is_current() -> None:
    assert ogu.main(["--library", str(ROOT), "--check"]) == 0


def test_every_version_is_screening_and_from_us_government_works(activities: dict[str, dict]) -> None:
    for code, a in activities.items():
        quality = a["data_quality"]
        assert (a["id"], a["unit"], quality["status"], quality["reference_year"]) == ("natural-gas-supply", "cubic meter", "screening", 2023), code
        ours = [s for s in quality["sources"] if s["licence"] != "own-work"]
        assert ours and all(s["licence"] == "public-domain" and "17 U.S.C. 105" in s["terms"] for s in ours), code
        amounts = {e["flow"]["uuid"]: e["amount"] for e in a["emissions"]}
        assert set(amounts) == {CO2, CH4}
        # the country versions range over 0.15 to 1.0 (tests/test_open_gas.py)
        assert 0.15 < amounts[CO2] + 29.8 * amounts[CH4] < 0.6, code
        assert 0.5e-3 < amounts[CH4] < 15e-3, code


def test_the_country_version_stays() -> None:
    country = yaml.safe_load((ROOT / ogu.open_gas.OUTPUT).read_text(encoding="utf-8"))["activities"]
    assert sum(a["location"] == "US" for a in country) == 1


def test_every_egrid_subregion_that_burns_gas_has_a_version_or_a_stated_reason(activities: dict[str, dict], model: ogu.Model) -> None:
    egrid = yaml.safe_load((ROOT / "lci/open/egrid.yaml").read_text(encoding="utf-8"))["activities"]
    burning = {a["location"] for a in egrid if any(i.get("use") == "natural-gas-m3" for i in a["inputs"])}
    omitted = {f"US-{s}" for s in model.f["omitted_subregions"]}
    assert burning == {c for c in activities if not c.startswith("US-EIA-")} | omitted
    assert not omitted & set(activities)


def test_regions_cover_the_lower_48_states_once(model: ogu.Model) -> None:
    states = [s for r in model.f["regions"].values() for s in r["states"]]
    assert len(states) == len(set(states)) == 49  # 48 states and DC
    assert set(states) | {ogu.GULF} == set(model.states)


def test_texas_intensity_by_hand(model: ogu.Model) -> None:
    """2022, literals of the extract: million cubic feet, thousand barrels, kt."""
    net = 9078816 - 267633 - 194345
    gas, liquids, crude = net * 1e6 * 1036.0, 1585769e6 * 2518.1, 1873392e3 * 5.684e6
    m3 = net * 1e6 * 0.3048**3
    found = model.intensity["TX"]
    assert found["production"]["ch4"] == pytest.approx(1276.606e6 * gas / (gas + liquids + crude) / m3, rel=1e-9)
    assert found["production"]["co2"] == pytest.approx((10024.1376e6 + 267633e3 * 54.81) * gas / (gas + liquids + crude) / m3, rel=1e-9)
    assert found["processing"]["co2"] == pytest.approx((7489.8142e6 + 194345e3 * 54.81) * gas / (gas + liquids) / m3, rel=1e-9)


def test_the_traced_mix_balances_in_every_state(model: ogu.Model) -> None:
    """The origins sum to 1, and a state's gas is its inflows' mix over what the pipelines pass on."""
    for state, origin in model.origin.items():
        assert sum(origin.values()) == pytest.approx(1.0, abs=1e-9), state
    inflow = model.net("LA", 2023) + model.states["LA"]["imports_2023_mmcf"] + sum(v for (_, to), v in model.flows.items() if to == "LA")
    mixed = sum(v * model.x[a]["production", "ch4"] for (a, to), v in model.flows.items() if to == "LA")
    mixed += model.net("LA", 2023) * model.intensity["LA"]["production"]["ch4"] + model.states["LA"]["imports_2023_mmcf"] * model.mean["production"]["ch4"]
    assert model.x["LA"]["production", "ch4"] == pytest.approx(mixed / inflow / (1 - model.u["LA"]), rel=1e-9)


def test_origins_are_where_the_gas_is_produced(model: ogu.Model) -> None:
    found = model.locations()
    assert max(found["US-ERCT"]["origin"], key=found["US-ERCT"]["origin"].get) == "TX"
    assert max(found["US-RFCE"]["origin"], key=found["US-RFCE"]["origin"].get) == "PA"
    assert max(found["US-NWPP"]["origin"], key=found["US-NWPP"]["origin"].get) == "imports"  # western Canada


def test_liquefaction_fuel_is_not_pipeline_fuel(model: ogu.Model) -> None:
    """Louisiana's pipeline use less the LNG fuel is its level of 2015, before the exports (EIA: 36412)."""
    row = model.states["LA"]
    assert row["pipeline_2022_mmcf"] - model.f["liquefaction_fuel_share"] * row["liquefied_2022_mmcf"] == pytest.approx(36412, rel=0.01)


def test_the_installer_takes_the_gas_of_the_subregion_of_an_eia_region_or_of_the_us(activities: dict[str, dict]) -> None:
    from cheme_as_code_lci.install import InstallReport, _site_version

    codes = {f"open:natural-gas-supply:{c}" for c in [*activities, "US", "GLO"]}
    for site, used in (("US-ERCT", "US-ERCT"), ("US-EIA-EAST", "US-EIA-EAST"), ("US-AKGD", "US"), ("US", "US")):
        exchange = {"atlas code": "open:natural-gas-supply:DE", "atlas open fallback": "GLO"}
        _site_version(exchange, site, codes, InstallReport("atlas", "", "", "", site, False, False))
        assert exchange["atlas code"] == f"open:natural-gas-supply:{used}"
