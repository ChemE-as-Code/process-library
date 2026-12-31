"""scripts/open_gas.py: open natural gas supply per country (#1759, ADR 0052)."""

from __future__ import annotations

import shutil
import sys
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import open_gas as og  # noqa: E402

CO2 = og.CO2["uuid"]
CH4 = og.CH4["uuid"]


@pytest.fixture(scope="module")
def library(tmp_path_factory: pytest.TempPathFactory) -> Path:
    lib = tmp_path_factory.mktemp("lib")
    (lib / "lci/open/sources").mkdir(parents=True)
    for name in (og.FACTORS, og.EXTRACT, og.EUROSTAT, og.OUTPUT, og.open_categories.FACTORS):
        shutil.copy(ROOT / name, lib / name)
    return lib


def _activities() -> dict[str, dict]:
    data = yaml.safe_load((ROOT / og.OUTPUT).read_text(encoding="utf-8"))
    return {a["location"]: a for a in data["activities"]}


def _amounts(activity: dict) -> dict[str, float]:
    return {e["flow"]["uuid"]: e["amount"] for e in activity["emissions"]}


def test_committed_output_is_current() -> None:
    assert og.main(["--library", str(ROOT), "--check"]) == 0


def test_deterministic_and_check_fails_when_stale(library: Path, capsys: pytest.CaptureFixture[str]) -> None:
    assert og.build(library) == og.build(library) == (ROOT / og.OUTPUT).read_text(encoding="utf-8")
    target = library / og.OUTPUT
    original = target.read_bytes()
    try:
        target.write_bytes(original + b"# stale\n")
        assert og.main(["--library", str(library), "--check"]) == 1
        assert "stale" in capsys.readouterr().err
        assert og.main(["--library", str(library)]) == 0
        assert target.read_bytes() == original
    finally:
        target.write_bytes(original)


def test_locations_flows_and_licences() -> None:
    factors = og.load_factors(ROOT)
    acts = _activities()
    assert set(acts) == set(factors["locations"]) | {"EU"}
    for code in ("DE", "US", "CN", "GB", "NL", "IT", "FR", "JP", "IN", "RU", "SA", "QA", "EU"):
        a = acts[code]
        assert a["id"] == "natural-gas-supply" and a["unit"] == "cubic meter" and a["data_quality"]["status"] == "screening"
        amounts = _amounts(a)
        assert set(amounts) == {CO2, CH4} and all(v > 0 for v in amounts.values()), code
        co2e = amounts[CO2] + 29.8 * amounts[CH4]
        assert 0.15 < co2e < 1.0, (code, co2e)  # the GLO well-to-tank is 0.3366
        assert 0.5e-3 < amounts[CH4] < 30e-3, code  # 0.07 % to 4 % of the 0.72 kg per m3
        licences = {s["licence"] for s in a["data_quality"]["sources"]}
        assert licences <= {"CC-BY-4.0", "public-domain", "own-work"} and "CC-BY-4.0" in licences


def test_norway_intensity_by_hand() -> None:
    """P and T of Norway from the extract's literal values (energy allocation, 2024: 366 days)."""
    f = og.load_factors(ROOT)
    row = og.read_extract(ROOT)["NOR"]
    gas = row["gas_prod_bcm"] * 1e9 * f["gas_mj_per_m3"]
    oil = row["crude_tbpd"] * 1e3 * 366 * f["oil_mj_per_barrel"]
    share = gas / (gas + oil)
    out = og.producer_intensity(row, f)
    assert out["P_co2"] == pytest.approx(share * row["prod_co2_t"] * 1e3 / (row["gas_prod_bcm"] * 1e9), rel=1e-12)
    assert 0.3 < share < 0.8
    assert f["gas_mj_per_m3"] == pytest.approx(164613312.4 / 4214.7834 / 1000, rel=1e-4)  # EIA world 2024: TJ over billion m3 gives GJ per 1000 m3


def test_net_exporter_takes_its_own_chain() -> None:
    """QA consumes about a third of what it makes and imports nothing: its supply is its own P + T."""
    model = og.Model(ROOT)
    own = model.chain("QAT")
    res = model.country("QA")
    assert res["domestic"] == 1.0
    assert res["co2"] == pytest.approx(own["co2"]) and res["ch4"] == pytest.approx(own["ch4"])


def test_importer_without_production_uses_the_pool_plus_its_network() -> None:
    model = og.Model(ROOT)
    res = model.country("JP")
    pool = model.pool("JPN")
    assert res["domestic"] == pytest.approx(0.0, abs=0.01)
    assert res["co2"] == pytest.approx(pool["co2"] + model.int["JPN"]["T_co2"], rel=0.02)


def test_eurostat_mix_sums_to_one_and_eu_is_a_weighted_mean() -> None:
    model = og.Model(ROOT)
    for geo, partners in model.eurostat.items():
        listed = sum(v for p, v in partners.items() if p != "TOTAL")
        assert listed == pytest.approx(partners["TOTAL"], rel=0.02), geo
    acts = _activities()
    members = model.f["eu_members"]
    w = {c: model.rows[model.f["locations"][c]["iso3"]]["gas_cons_bcm"] for c in members}
    mean = sum(w[c] * _amounts(acts[c])[CO2] for c in members) / sum(w.values())
    assert _amounts(acts["EU"])[CO2] == pytest.approx(mean, rel=1e-4)


def test_methane_is_a_separate_flow_for_every_location() -> None:
    for code, a in _activities().items():
        assert any(e["flow"]["name"] == "Methane, fossil" for e in a["emissions"]), code
