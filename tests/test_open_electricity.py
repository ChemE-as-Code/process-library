"""scripts/open_electricity.py: open grid electricity per country (#1758, ADR 0052)."""

from __future__ import annotations

import csv
import shutil
import sys
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import open_electricity as oe  # noqa: E402

CO2 = oe.CO2["uuid"]
CH4 = oe.CH4["uuid"]
N2O = oe.N2O["uuid"]
#: AR6 GWP100 (fossil methane 29.8, N2O 273), for the hand calculation only.
GWP = {CO2: 1.0, CH4: 29.8, N2O: 273.0}


@pytest.fixture(scope="module")
def library(tmp_path_factory: pytest.TempPathFactory) -> Path:
    lib = tmp_path_factory.mktemp("lib")
    (lib / "lci/open/sources").mkdir(parents=True)
    for name in (oe.FACTORS, oe.EXTRACT, oe.OUTPUT, oe.open_categories.FACTORS):
        shutil.copy(ROOT / name, lib / name)
    return lib


def _activities(lib: Path) -> dict[tuple[str, str], dict]:
    data = yaml.safe_load((lib / oe.OUTPUT).read_text(encoding="utf-8"))
    return {(a["id"], a["location"]): a for a in data["activities"]}


def _co2eq(activity: dict) -> float:
    return sum(e["amount"] * GWP.get(e["flow"]["uuid"], 0.0) for e in activity["emissions"])


def test_committed_output_is_current() -> None:
    assert oe.main(["--library", str(ROOT), "--check"]) == 0


def test_deterministic_and_check_fails_when_stale(library: Path, capsys: pytest.CaptureFixture[str]) -> None:
    assert oe.build(library) == oe.build(library) == (ROOT / oe.OUTPUT).read_text(encoding="utf-8")
    target = library / oe.OUTPUT
    original = target.read_bytes()
    try:
        target.write_bytes(original + b"# stale\n")
        assert oe.main(["--library", str(library), "--check"]) == 1
        assert "stale" in capsys.readouterr().err
        assert oe.main(["--library", str(library)]) == 0
        assert target.read_bytes() == original
        assert oe.main(["--library", str(library), "--check"]) == 0
    finally:
        target.write_bytes(original)


def test_locations_and_flows(library: Path) -> None:
    acts = _activities(library)
    factors = oe.load_factors(library)
    assert len(factors["locations"]) == 80  # 78 countries plus EU and GLO
    for code in factors["locations"]:
        for vid in ("electricity-mv", "electricity-hv", "electricity-lv"):
            a = acts[(vid, code)]
            assert a["data_quality"]["status"] == "screening" and a["data_quality"]["reference_year"] == oe.generation_year(factors, code)
            assert a["unit"] == "kilowatt hour" and a["emissions"] and a["data_quality"]["sources"]
            # the climate flows stay first; water and particulates (#1813) have their own test, test_open_categories.py
            assert a["emissions"][0]["flow"]["uuid"] == CO2 and a["resources"]
        mv, hv = acts[("electricity-mv", code)], acts[("electricity-hv", code)]
        assert _co2eq(hv) < _co2eq(mv)  # high voltage carries a third of the loss only
        assert _co2eq(acts[("electricity-lv", code)]) == pytest.approx(_co2eq(mv))  # the total loss, as medium voltage


def test_shares_sum_to_one_per_country(library: Path) -> None:
    factors = oe.load_factors(library)
    rows = oe.read_extract(library / oe.EXTRACT)
    for code, loc in factors["locations"].items():
        gen = oe.generation(rows, code, loc, oe.generation_year(factors, code))
        total = sum(gen.get(s, 0.0) for s in oe.EMBER_SOURCES)
        assert total > 0
        assert abs(total - gen["Total generation"]) <= oe.TOTAL_TOLERANCE * gen["Total generation"], code
        assert sum(gen.get(s, 0.0) / total for s in oe.EMBER_SOURCES) == pytest.approx(1.0), code


def test_synthetic_gas_only_mix_by_hand() -> None:
    gas = oe.load_factors(ROOT)["technologies"]["gas"]
    mix = oe.mix_emissions({"gas": 1.0}, {"gas": gas})
    fuel_tj = 3.6 / 0.55 / 1e6
    assert mix["co2"] == pytest.approx(56100 * fuel_tj + 0.120, rel=1e-12)  # 0.36720 + 0.120 kg/kWh
    assert mix["co2"] == pytest.approx(0.4872, abs=1e-4)
    assert mix["ch4"] == pytest.approx(1 * fuel_tj) and mix["n2o"] == pytest.approx(0.1 * fuel_tj)


def test_france_medium_voltage_by_hand(library: Path) -> None:
    """kg CO2-eq/kWh of FR at medium voltage, from the extract's TWh and literal factors."""
    twh: dict[str, float] = {}
    with (ROOT / oe.EXTRACT).open(encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            if row["ISO 3 code"] == "FRA":
                twh[row["Electricity source"]] = float(row["Generation (TWh)"])
    total = sum(twh.get(s, 0.0) for s in oe.EMBER_SOURCES)
    per_kwh = {  # kg CO2-eq per kWh generated: fossil CO2 + CH4 + N2O (AR6) + upstream, else the AR5 median
        "Coal": (94600 * 3.6 / 0.39 / 1e6 + 0.060) + 29.8 * 1 * 3.6 / 0.39 / 1e6 + 273 * 1.5 * 3.6 / 0.39 / 1e6,
        "Gas": (56100 * 3.6 / 0.55 / 1e6 + 0.120) + 29.8 * 1 * 3.6 / 0.55 / 1e6 + 273 * 0.1 * 3.6 / 0.55 / 1e6,
        "Other fossil": (77400 * 3.6 / 0.321 / 1e6 + 0.090) + 29.8 * 3 * 3.6 / 0.321 / 1e6 + 273 * 0.6 * 3.6 / 0.321 / 1e6,
        "Nuclear": 0.012, "Hydro": 0.024, "Wind": 0.011, "Solar": 0.048, "Bioenergy": 0.230, "Other renewables": 0.038,
    }
    busbar = sum(twh.get(s, 0.0) / total * v for s, v in per_kwh.items())
    loss = 39054.974 / (39054.974 + 397784.436)  # Eurostat 2024, FR
    expected = busbar / (1 - loss)
    assert _co2eq(_activities(library)[("electricity-mv", "FR")]) == pytest.approx(expected, rel=1e-4)
    assert 0.04 < expected < 0.08  # nuclear-dominated: about 55 g CO2-eq/kWh


def test_every_location_has_a_sourced_loss_in_range() -> None:
    factors = oe.load_factors(ROOT)
    assert "total_default" not in factors["losses"]  # no ASSUMED default loss any more
    for code, loc in factors["locations"].items():
        total, source = oe.loss_for(code, loc, factors["losses"])
        assert 0.0 <= total <= 0.3 and ("Eurostat" in source or "EIA" in source), code


def test_india_loss_from_eia_by_hand(library: Path) -> None:
    loss = 291.918 / (291.918 + 1744.187)  # EIA 2024 series 2-9 over 2-9 plus 2-2, about 14.3 %
    total, _ = oe.loss_for("IN", oe.load_factors(library)["locations"]["IN"], oe.load_factors(library)["losses"])
    assert total == pytest.approx(loss, rel=1e-12)
    note = _activities(library)[("electricity-mv", "IN")]["data_quality"]["notes"]
    assert "14.34 %" in note


def test_technology_activities_by_hand(library: Path) -> None:
    """#1811: one technology per kWh generated, GLO, the factors of the mixes (no grid loss)."""
    acts = _activities(library)
    techs = {oid for oid, loc in acts if loc == "GLO" and not oid.startswith(("electricity-mv", "electricity-hv", "electricity-lv"))}
    assert techs == set(oe.load_factors(library)["technology_activities"])
    coal = 94600 * 3.6 / 0.39 / 1e6 + 0.060 + 29.8 * 1 * 3.6 / 0.39 / 1e6 + 273 * 1.5 * 3.6 / 0.39 / 1e6
    assert _co2eq(acts[("electricity-coal", "GLO")]) == pytest.approx(coal, rel=1e-5)
    gt = 3.6 / 0.3447 / 1e6
    assert _co2eq(acts[("electricity-gas-open-cycle", "GLO")]) == pytest.approx(56100 * gt + 0.191 + 29.8 * gt + 273 * 0.1 * gt, rel=1e-5)
    biogas = acts[("electricity-biogas", "GLO")]
    assert _co2eq(biogas) == pytest.approx(0.0436 + 29.8 * 3.6 / 0.4248 / 1e6 + 273 * 0.1 * 3.6 / 0.4248 / 1e6, rel=1e-5)  # biogenic CO2 not written
    for oid, g in (("electricity-nuclear", 12), ("electricity-hydro", 24), ("electricity-wind-offshore", 12), ("electricity-solar-pv-rooftop", 41),
                   ("electricity-solar-pv-utility", 48), ("electricity-solar-csp", 27), ("electricity-geothermal", 38), ("electricity-biomass", 230)):
        assert _co2eq(acts[(oid, "GLO")]) == pytest.approx(g / 1000.0), oid
    for oid in techs:
        a = acts[(oid, "GLO")]
        assert a["reference_product"] == "electricity, high voltage" and a["data_quality"]["status"] == "screening"


def test_iceland_medium_voltage_by_hand(library: Path) -> None:
    """Ember 2025 TWh weighted by AR5 medians, with EIA losses in billion kWh."""
    generated = (13.013 * 0.024 + 5.235 * 0.038 + 0.01 * 0.048 + 0.008 * 0.011) / 18.266
    delivered = generated * (18.584 + 0.572) / 18.584
    assert _co2eq(_activities(library)[("electricity-mv", "IS")]) == pytest.approx(delivered, rel=1e-5)


def test_egrid_delivered_rates_and_fuel_supply():
    import open_egrid
    from cheme_as_code_lci.install import InstallReport, _site_version

    text = open_egrid.build()
    assert text == open_egrid.OUTPUT.read_text(encoding="utf-8")
    rows = yaml.safe_load(text)["activities"]
    by_code = {f"open:{a['id']}:{a['location']}": a for a in rows}
    assert len(by_code) == 27 * 3
    report = InstallReport("atlas", "", "", "", "US-ERCT", False, False)
    for voltage, loss in (("mv", .042), ("hv", .014), ("lv", .042)):
        exchange = {"atlas code": f"open:electricity-{voltage}:US", "atlas open fallback": "GLO"}
        _site_version(exchange, "US-ERCT", set(by_code), report)
        activity = by_code[exchange["atlas code"]]
        assert activity["location"] == "US-ERCT"
        assert {i["use"] for i in activity["inputs"]} == {"hard-coal", "natural-gas-m3", "fuel-oil"}
        expected = (733.862 + .043 * 29.8 + .006 * 273) * .00045359237 / (1 - loss)
        assert _co2eq(activity) == pytest.approx(expected, rel=1e-5)
