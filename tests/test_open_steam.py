"""scripts/open_steam.py: open boilers and per-country steam markets (#1750, ADR 0058)."""

from __future__ import annotations

import shutil
import sys
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import open_steam as os_  # noqa: E402

GWP = {os_.CO2["uuid"]: 1.0, os_.CH4["uuid"]: 29.8, os_.N2O["uuid"]: 273.0}  # AR6, for the hand calculation only


@pytest.fixture(scope="module")
def library(tmp_path_factory: pytest.TempPathFactory) -> Path:
    lib = tmp_path_factory.mktemp("lib")
    (lib / "lci/open/sources").mkdir(parents=True)
    for rel in (os_.FACTORS, os_.EUROSTAT, os_.MECS, os_.IEO, os_.OUT_MARKETS, os_.OUT_BOILERS, os_.open_categories.FACTORS):
        shutil.copy(ROOT / rel, lib / rel)
    return lib


def _acts(path: Path) -> dict[tuple[str, str], dict]:
    return {(a["id"], a["location"]): a for a in yaml.safe_load(path.read_text(encoding="utf-8"))["activities"]}


def _co2e(activity: dict) -> float:
    return sum(e["amount"] * GWP.get(e["flow"]["uuid"], 0.0) for e in activity.get("emissions", []))


def test_committed_output_is_current() -> None:
    assert os_.main(["--library", str(ROOT), "--check"]) == 0


def test_check_fails_when_stale(library: Path, capsys: pytest.CaptureFixture[str]) -> None:
    target = library / os_.OUT_MARKETS
    original = target.read_bytes()
    try:
        target.write_bytes(original + b"# stale\n")
        assert os_.main(["--library", str(library), "--check"]) == 1
        assert "stale" in capsys.readouterr().err
    finally:
        target.write_bytes(original)


def test_every_location_has_a_market_with_shares_summing_to_one(library: Path) -> None:
    factors = os_.load_factors(library)
    acts = _acts(library / os_.OUT_MARKETS)
    assert len(factors["locations"]) == 53 and "GLO" in factors["locations"]
    for code in factors["locations"]:
        market = acts[("heat-from-steam", code)]
        assert market["unit"] == "megajoule" and market["data_quality"]["status"] == "screening" and market["data_quality"]["sources"]
        heat = 0.0
        for item in market["inputs"]:
            heat += item["amount"] * 3.6 if "use" in item else item["amount"] / factors["gas_boiler"]["steam_kg_per_mj"]
        assert heat == pytest.approx(1.0, abs=1e-4), code


def test_the_gas_share_reuses_the_library_boiler_and_no_gas_boiler_is_duplicated() -> None:
    acts = _acts(ROOT / os_.OUT_BOILERS)
    assert {i for i, _ in acts} == {"fuel-oil-supply", "steam-boiler-coal", "steam-boiler-oil", "steam-boiler-biomass", "steam-boiler-electric"}
    market = _acts(ROOT / os_.OUT_MARKETS)[("heat-from-steam", "DE")]
    [gas] = [i for i in market["inputs"] if "dataset" in i]
    assert gas["dataset"]["path"] == "processes/utility-steam-ng-boiler/lca/dataset.yaml"


def test_coal_boiler_by_hand() -> None:
    boiler = _acts(ROOT / os_.OUT_BOILERS)[("steam-boiler-coal", "GLO")]
    tj = 3.6 / 0.83 / 1e6
    assert _co2e(boiler) == pytest.approx((94600 + 29.8 * 10 + 273 * 1.5) * tj, rel=1e-5)
    [coal] = boiler["inputs"]
    assert coal["use"] == "hard-coal" and coal["amount"] == pytest.approx(3.6 / 0.83 / 25.8, rel=1e-5)


def test_biomass_boiler_emits_no_biogenic_co2() -> None:
    boiler = _acts(ROOT / os_.OUT_BOILERS)[("steam-boiler-biomass", "GLO")]
    carbon = {e["flow"]["uuid"] for e in boiler["emissions"] if "Carbon dioxide" in e["flow"]["name"] or e["flow"]["uuid"] in GWP}
    assert carbon == {os_.CH4["uuid"], os_.N2O["uuid"]}


def test_germany_shares_by_hand(library: Path) -> None:
    import csv

    tj: dict[str, float] = {}
    with (ROOT / os_.EUROSTAT).open(encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            if row["geo"] == "DE" and row["nrg_bal"] == "FC_IND_CPC_E":
                tj[row["siec"]] = float(row["tj"])
    fuel = {
        "gas": (tj["G3000"] + tj["O4610"] + tj["O4630"]) * 0.87,
        "coal": (tj["C0000X0350-0370"] + tj["P1000"] + tj["S2000"]) * 0.83,
        "oil": (tj["O4000XBIO"] - tj["O4610"] - tj["O4630"]) * 0.80,
        "biomass": tj["RA000"] * 0.81,
    }
    total = sum(fuel.values())
    market = _acts(library / os_.OUT_MARKETS)[("heat-from-steam", "DE")]
    coal = next(i for i in market["inputs"] if i.get("use") == "steam-boiler-coal")
    assert coal["amount"] * 3.6 == pytest.approx(fuel["coal"] / total, rel=1e-4)
    assert fuel["gas"] / total > 0.9  # German chemical industry heat is gas-based


def test_us_is_gas_based_and_china_coal_based(library: Path) -> None:
    acts = _acts(library / os_.OUT_MARKETS)

    def share(code: str, use: str) -> float:
        return sum(i["amount"] * 3.6 for i in acts[("heat-from-steam", code)]["inputs"] if i.get("use") == use)

    assert share("CN", "steam-boiler-coal") > 0.5 > share("US", "steam-boiler-coal") > 0.0
    assert share("US", "steam-boiler-coal") < 0.1
    assert share("CN", "steam-boiler-coal") > 5 * share("DE", "steam-boiler-coal")


def test_markets_use_known_mapping_entries_with_open_targets() -> None:
    mappings = yaml.safe_load((ROOT / "lci/mappings.yaml").read_text(encoding="utf-8"))["technosphere"]
    target = mappings["heat-from-steam"]["open"]
    assert target["activity"] == "heat-from-steam" and target["site"] is True and target["fallback"] == "GLO"
    assert mappings["heat-from-steam"]["activity"]["location"] == "RER"  # the licensed profile stays European (ADR 0058)
    for item in _acts(ROOT / os_.OUT_MARKETS)[("heat-from-steam", "CN")]["inputs"]:
        if "use" in item:
            assert item["use"] in mappings and mappings[item["use"]]["open"]["activity"] == item["use"]


@pytest.mark.parametrize("region,gas,coal,oil,wood", [
    ("NORTHEAST", 75, 0, 3, 0),
    ("MIDWEST", 675, 20, 1 + 2, 2),
    ("SOUTH", 1762, 20, 6 + 11, 7),
    ("WEST", 73, 24, 0, 11),
])
def test_us_regional_steam(region, gas, coal, oil, wood):
    market = _acts(ROOT / os_.OUT_MARKETS)[("heat-from-steam", f"US-{region}")]
    quality = market["data_quality"]
    assert quality["reference_year"] == 2022
    assert quality["sources"][0]["licence"] == "public-domain"
    total = gas * .87 + coal * .83 + oil * .80 + wood * .81
    [boiler] = [item for item in market["inputs"] if "dataset" in item]
    assert boiler["amount"] == pytest.approx(gas * .87 / total / 2.717571, rel=1e-5)
