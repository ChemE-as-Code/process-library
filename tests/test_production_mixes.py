"""Production mixes with route shares (ADR 0047, issue #1751): a region's routes weighted by
shares from an open statistic, a route without an Atlas process linked to a proxy or exported
unlinked as a gap, never renormalised, and the coverage of each market (Atlas processes, proxies,
gaps) in datapackage.json, index.json, the activity documentation and the change report."""

from __future__ import annotations

import json
import shutil
import sys
from pathlib import Path

import pytest

yaml = pytest.importorskip("yaml")
openpyxl = pytest.importorskip("openpyxl")

KIT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(KIT / "scripts"))

import build_lci  # noqa: E402
import markets as mk  # noqa: E402
import registry as reg  # noqa: E402

FIXTURES = KIT / "tests" / "fixtures"
SCHEMA = KIT / "schemas" / "markets.schema.json"
H2 = "fixture-electrolysis:fixture-electrolysis:product:H2"
NH3 = "fixture-ammonia:fixture-ammonia-hb:product:ammonia"
MIX = "market:hydrogen:DE"
URL = "https://example.org/statistic.pdf"


def _json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def _share(value: float, status: str = "cited", **extra) -> dict:
    return {"value": value, "status": status, "source": "fixture: a synthetic statistic of routes", "url": URL, "locator": "table 1", "accessed": "2026-12-12", **extra}


def _mix(**extra) -> dict:
    """A production mix of hydrogen in DE: the Atlas electrolyser (pem) 20 %, alkaline electrolysis
    10 % by proxy (the same electrolyser standing in), steam reforming 60 % by proxy (the
    background's hydrogen) and coal gasification 10 % as a gap."""
    mix = {
        "product": "hydrogen", "region": "DE", "layer": "production-mix",
        "consumption": {"equals_production": True, "reason": "fixture: no trade data, consumption equals production"},
        "statistic": {"basis": "production", "year": 2024},
        "suppliers": [
            {"process": "fixture-electrolysis", "technology": "pem", "share": _share(0.2)},
            {"technology": "alkaline", "share": _share(0.1), "proxy": {"process": "fixture-electrolysis", "reason": "fixture: another electrolysis stands in"}},
            {"technology": "steam-reforming", "share": _share(0.6, "calculated"), "proxy": {"use": "hydrogen", "reason": "fixture: the background's hydrogen stands in"}},
            {"technology": "coal-gasification", "share": _share(0.1), "gap": "fixture: no Atlas process of coal gasification"},
        ],
    }
    mix.update(extra)
    return mix


@pytest.fixture
def library(tmp_path: Path) -> Path:
    copy = tmp_path / "library"
    shutil.copytree(FIXTURES / "library", copy)
    return copy


def _add(library: Path, *entries: dict) -> None:
    path = library / "markets" / "hydrogen.yaml"
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    data["markets"].extend(entries)
    path.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")


def _exchange(activity: dict, key: str) -> dict:
    return next(e for e in activity["exchanges"] if e.get("atlas key") == key)


# --- the library's production mixes -----------------------------------------------------------


def test_library_route_shares_are_sourced_and_sum_to_one() -> None:
    markets, problems = mk.load(KIT / "markets", SCHEMA, reg.load(yaml.safe_load((KIT / "chemicals" / "chemicals.yaml").read_text(encoding="utf-8"))), KIT)
    assert problems == []
    mixes = [m for m in markets if m.statistic]
    assert {m.code for m in mixes} >= {"market:chlorine:RER", "market:chlorine:DE"}
    for market in mixes:
        coverage = market.coverage()
        assert coverage["atlas"] + coverage["proxy"] + coverage["gap"] == pytest.approx(1, abs=1e-9), market.code
        for supplier in market.suppliers:
            share = supplier["share"]
            assert share["status"] in ("cited", "calculated") and share["url"].startswith("http") and share["accessed"], (market.code, supplier)
    rer = next(m for m in mixes if m.code == "market:chlorine:RER").coverage()
    assert (rer["atlas"], rer["gap"]) == (pytest.approx(0.822), pytest.approx(0.178))  # diaphragm and others: gaps, not renormalised


# --- the build ---------------------------------------------------------------------------------


def test_a_production_mix_names_every_route_and_reports_its_coverage(library: Path, tmp_path: Path) -> None:
    _add(library, _mix(losses=[{"kind": "pipeline-leakage", "fraction": 0.01, "released_as": "H2", "status": "assumed", "source": "fixture: leakage"}]))
    report = build_lci.build(library, tmp_path / "out", "0.1.0", commit="fixture")
    assert report.errors == [] and report.warnings == []
    lci = tmp_path / "out" / "lci"
    gross = 1 / 0.99
    mix = build_lci.read_workbook(next(lci.glob("*.xlsx")))[MIX]

    atlas = _exchange(mix, "supplier:fixture-electrolysis")
    assert atlas["amount"] == pytest.approx(0.2 * gross, rel=1e-11) and atlas["atlas code"] == H2
    stand_in = _exchange(mix, "route:alkaline")  # another Atlas process stands in, marked an estimate
    assert stand_in["amount"] == pytest.approx(0.1 * gross, rel=1e-11) and stand_in["atlas code"] == H2 and stand_in["atlas link"] == "proxy"
    assert stand_in["atlas estimate"].startswith("ESTIMATE (ADR 0047): the route alkaline has no Atlas process")
    background = _exchange(mix, "route:steam-reforming")  # a background entry stands in
    assert background["amount"] == pytest.approx(0.6 * gross, rel=1e-11) and background["name"] == "market for hydrogen, gaseous" and "database" not in background
    assert "atlas estimate" in background
    gap = _exchange(mix, "route:coal-gasification")  # unlinked, with its share: never renormalised
    assert gap["amount"] == pytest.approx(0.1 * gross, rel=1e-11) and "database" not in gap
    assert gap["name"] == "hydrogen, coal-gasification route (no Atlas process)"
    assert gap["atlas gap"].startswith("unlinked, no Atlas process of the route coal-gasification")
    assert "accessed 2026-12-12" in gap["comment"] and URL in gap["comment"]
    assert mix["meta"]["atlas gaps"] == 1 and mix["meta"]["atlas preliminary"] is True and mix["meta"]["atlas estimates"] == 2
    assert "Atlas processes 20.0 %, proxies 70.0 %, gaps 10.0 %" in mix["meta"]["comment"]
    assert "routes weighted by their shares from an open statistic" in mix["meta"]["comment"]

    package = _json(lci / "datapackage.json")
    entry = next(m for m in package["markets"] if m["code"] == MIX)
    coverage = entry["coverage"]
    assert (coverage["atlas"], coverage["proxy"], coverage["gap"]) == (pytest.approx(0.2), pytest.approx(0.7), pytest.approx(0.1))
    assert coverage["statistic"] == {"basis": "production", "year": 2024}
    assert [(r["technology"], r["covered_by"]) for r in coverage["routes"]] == [
        ("pem", "atlas"), ("alkaline", "proxy"), ("steam-reforming", "proxy"), ("coal-gasification", "gap"),
    ]
    # the Atlas stand-in is a supplier for publication; the background stand-in and the gap are not
    assert entry["suppliers"] == [{"code": H2, "share": pytest.approx(0.2)}, {"code": H2, "share": pytest.approx(0.1), "proxy": "alkaline"}]
    shares = [f for f in entry["facts"] if f["what"].endswith(" share")]
    assert len(shares) == 4 and all(f["url"] == URL for f in shares)
    assert any(c.startswith("PRODUCTION MIXES: 1 market(s)") and MIX in c for c in package["caveats"])
    glo = next(m for m in package["markets"] if m["code"] == "market:hydrogen:GLO")
    assert glo["coverage"]["statistic"] is None and glo["coverage"]["atlas"] is None  # no statistic: no share of production known

    page = next(a for a in package["activities"] if a["code"] == MIX)
    assert page["preliminary"] is True and page["gaps"] == 1 and page["estimates"] == 2
    assert page["market"]["coverage"]["gap"] == pytest.approx(0.1)
    assert next(e for e in page["exchanges"] if e["key"] == "route:coal-gasification")["gap"].startswith("unlinked")
    assert next(e for e in page["exchanges"] if e["key"] == "route:alkaline")["estimate"]["proxy"] == H2

    index = _json(lci / "index.json")
    listed = next(m for m in index["markets"] if m["code"] == MIX)
    assert listed["coverage"] == {"atlas": pytest.approx(0.2), "proxy": pytest.approx(0.7), "gap": pytest.approx(0.1)} and listed["preliminary"] is True
    assert "coverage" not in next(m for m in index["markets"] if m["code"] == "market:hydrogen:GLO")
    # the ammonia (location GLO) keeps its GLO market: a DE mix is not its region's
    ammonia = build_lci.read_workbook(next(lci.glob("*.xlsx")))[NH3]
    assert _exchange(ammonia, "feed:hydrogen")["atlas code"] == "market:hydrogen:GLO"


def test_the_change_report_lists_the_coverage_of_each_market(library: Path, tmp_path: Path) -> None:
    assert build_lci.build(library, tmp_path / "v1", "0.1.0", commit="fixture").errors == []
    _add(library, _mix())
    report = build_lci.build(library, tmp_path / "v2", "0.2.0", commit="fixture", previous=tmp_path / "v1")
    assert report.errors == []
    changes = _json(tmp_path / "v2" / "lci" / "changes.json")
    (added,) = changes["markets"]
    assert (added["code"], added["change"], added["status"]) == (MIX, "added", [None, "exported"])
    assert added["coverage"][0] is None and added["coverage"][1] == {"atlas": pytest.approx(0.2), "proxy": pytest.approx(0.7), "gap": pytest.approx(0.1)}
    markdown = (tmp_path / "v2" / "lci" / "CHANGES.md").read_text(encoding="utf-8")
    assert "## Markets" in markdown and f"| `{MIX}` | added | - -> exported | no route shares | atlas 20.0 %, proxy 70.0 %, gap 10.0 % |" in markdown


def test_a_planned_market_may_keep_its_gap_routes(library: Path, tmp_path: Path) -> None:
    planned = _mix(region="FR", planned="fixture: no Atlas process of any route of this region yet", suppliers=[
        {"technology": "steam-reforming", "share": _share(0.9), "gap": "fixture: no Atlas process of steam reforming"},
        {"technology": "coal-gasification", "share": _share(0.1), "gap": "fixture: no Atlas process of coal gasification"},
    ])
    _add(library, planned)
    report = build_lci.build(library, tmp_path / "out", "0.1.0", commit="fixture")
    assert report.errors == []
    entry = next(m for m in _json(tmp_path / "out" / "lci" / "datapackage.json")["markets"] if m["code"] == "market:hydrogen:FR")
    assert entry["status"] == "planned" and entry["coverage"]["gap"] == pytest.approx(1.0)


def test_a_proxy_process_left_out_of_a_public_build_makes_the_route_a_gap(library: Path, tmp_path: Path) -> None:
    """The stand-in is withheld while the market's own supplier is public: the route is a gap there,
    never a partial proxy, as for an estimate proxy (ADR 0039)."""
    other = library / "processes" / "fixture-electrolysis-2"
    shutil.copytree(library / "processes" / "fixture-electrolysis", other)
    for path in (other / "process.yaml", other / "lca" / "dataset.yaml"):
        text = path.read_text(encoding="utf-8").replace("id: fixture-electrolysis\n", "id: fixture-electrolysis-2\n")
        path.write_text(text.replace("status: public", "status: candidate"), encoding="utf-8")
    dataset = yaml.safe_load((other / "lca" / "dataset.yaml").read_text(encoding="utf-8"))
    dataset["location"] = "NL"  # its own activity identity beside the first electrolyser's
    (other / "lca" / "dataset.yaml").write_text(yaml.safe_dump(dataset, sort_keys=False), encoding="utf-8")
    mix = _mix()
    mix["suppliers"][1]["proxy"]["process"] = "fixture-electrolysis-2"
    _add(library, mix)
    report = build_lci.build(library, tmp_path / "out", "0.1.0", commit="fixture", public=True)
    assert report.errors == [], report.errors
    entry = next(m for m in _json(tmp_path / "out" / "lci" / "datapackage.json")["markets"] if m["code"] == MIX)
    alkaline = next(r for r in entry["coverage"]["routes"] if r["technology"] == "alkaline")
    assert alkaline["covered_by"] == "gap" and "not in the public build" in alkaline["gap"]
    assert (entry["coverage"]["proxy"], entry["coverage"]["gap"]) == (pytest.approx(0.6), pytest.approx(0.2))


def test_choose_ignores_gap_routes_when_excluding_the_consumers_own_market() -> None:
    own = mk.Market("m", _mix(), "hydrogen", None)
    assert mk.choose([own], "hydrogen", None, "DE", exclude="fixture-electrolysis")[0] is None
    assert mk.choose([own], "hydrogen", None, "DE", exclude="fixture-ammonia")[0] is own


def test_a_region_is_never_given_another_regions_route_shares() -> None:
    """The only market of a product is the default for every region, unless it holds the route
    shares of one country: a consumer elsewhere then falls back to GLO or RER, or to none."""
    de = mk.Market("m", _mix(), "hydrogen", None)
    chosen, others = mk.choose([de], "hydrogen", None, "FR")
    assert chosen is None and others == [de]
    glo = mk.Market("m", _mix(region="GLO"), "hydrogen", None)
    assert mk.choose([de, glo], "hydrogen", None, "FR")[0] is glo


def test_a_country_falls_back_to_its_world_region_market() -> None:
    """ADR 0059: a consumer in JP takes the RAS mix before GLO (JP -> RAS -> GLO); one in SA the
    RAS mix through RME; one in BR, outside Asia, takes GLO, and with no GLO market none (RAS
    holds route shares, so it is no market for every region)."""
    ras = mk.Market("m", _mix(region="RAS", statistic={"basis": "production", "year": 2024, "area": "fixture: the countries of Asia in the table"}), "hydrogen", None)
    glo = mk.Market("m", _mix(region="GLO"), "hydrogen", None)
    assert mk.choose([ras, glo], "hydrogen", None, "JP")[0] is ras
    assert mk.choose([ras], "hydrogen", None, "SA")[0] is ras
    assert mk.choose([ras, glo], "hydrogen", None, "BR")[0] is glo
    assert mk.choose([ras], "hydrogen", None, "BR")[0] is None
    assert mk.choose([ras, glo], "hydrogen", None, "RAS")[0] is ras


def test_a_world_region_production_mix_builds_with_its_area(library: Path, tmp_path: Path) -> None:
    _add(library, _mix(region="RAF", statistic={"basis": "production", "year": 2024, "area": "fixture: the African countries of the statistic"}))
    report = build_lci.build(library, tmp_path / "out", "0.1.0", commit="fixture")
    assert report.errors == [], report.errors
    entry = next(m for m in _json(tmp_path / "out" / "lci" / "datapackage.json")["markets"] if m["code"] == "market:hydrogen:RAF")
    assert entry["status"] == "exported" and entry["region"] == "RAF"


def test_a_market_of_the_substance_takes_a_suppliers_single_grade(library: Path, tmp_path: Path) -> None:
    """The electrolyser's hydrogen is graded (flow_grades): the market of hydrogen (no grade)
    takes it, as a wood pulp mix takes kraft-pulp-1's bleached kraft grade (ADR 0047); a market
    of another grade does not."""
    path = library / "chemicals" / "chemicals.yaml"
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    data["flow_grades"] = {"fixture-electrolysis/product:H2": "hydrogen/gaseous-30bar"}
    path.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
    _add(library, _mix())
    report = build_lci.build(library, tmp_path / "out", "0.1.0", commit="fixture")
    assert report.errors == [], report.errors
    entries = {m["code"]: m for m in _json(tmp_path / "out" / "lci" / "datapackage.json")["markets"]}
    assert entries[MIX]["status"] == "exported" and entries["market:hydrogen:GLO"]["status"] == "exported"
    mix = build_lci.read_workbook(next((tmp_path / "out" / "lci").glob("*.xlsx")))[MIX]
    assert _exchange(mix, "supplier:fixture-electrolysis")["atlas code"] == H2

    _add(library, _mix(product="hydrogen/liquid", region="FR"))
    report = build_lci.build(library, tmp_path / "out2", "0.1.0", commit="fixture")
    assert any("supplier fixture-electrolysis exports no activity of hydrogen/liquid" in e for e in report.errors), report.errors


# --- checks ------------------------------------------------------------------------------------


def _without(entry: dict, number: int, *keys: str) -> dict:
    entry["suppliers"][number] = {k: v for k, v in entry["suppliers"][number].items() if k not in keys}
    return entry


def _share_without(entry: dict, number: int, key: str) -> dict:
    entry["suppliers"][number]["share"] = {k: v for k, v in entry["suppliers"][number]["share"].items() if k != key}
    return entry


@pytest.mark.parametrize(
    ("entry", "message"),
    [
        (_mix(suppliers=[{**_mix()["suppliers"][0], "share": _share(0.2, "assumed")}, *_mix()["suppliers"][1:]]), "never assumed"),
        (_share_without(_mix(), 3, "url"), "names no url of its source"),
        (_share_without(_mix(), 0, "accessed"), "names no accessed of its source"),
        (_mix(suppliers=[*_mix()["suppliers"][:3], {**_mix()["suppliers"][3], "technology": "pem"}]), "a route appears twice: pem"),
        (_without(_mix(), 0, "technology"), "every supplier names its route"),
        (_mix(suppliers=[s for s in _mix()["suppliers"] if s.get("technology") != "coal-gasification"]), "the shares sum to 0.9"),  # never renormalised
        ({**{k: v for k, v in _mix().items() if k != "statistic"}}, "belongs in a production mix with route shares"),
        (_mix(layer="consumption-mix", trade_source="fixture: trade data", consumption=None), "make a production mix, not a consumption-mix"),
        (_mix(suppliers=[{**_mix()["suppliers"][3], "share": _share(1.0)}]), "every route is a gap or a proxy"),
        (_mix(planned="fixture: planned while an Atlas process supplies it"), "is planned (with the reason) and has none"),
        (_mix(region="RAS"), "a world region's statistic states the area it covers"),
        (_mix(region="EUR"), "does not match"),
        (_mix(suppliers=[{**_mix()["suppliers"][0], "share": _share(0.3)}, {**_mix()["suppliers"][3], "share": _share(0.7), "proxy": {"use": "hydrogen", "reason": "fixture: both a gap and a proxy"}}]), "is valid under each of"),
    ],
)
def test_invalid_production_mixes_fail_with_the_reason(library: Path, tmp_path: Path, entry: dict, message: str) -> None:
    _add(library, {k: v for k, v in entry.items() if v is not None})
    report = build_lci.build(library, tmp_path / "out", "0.1.0", commit="fixture")
    assert any(message in e and "markets/hydrogen.yaml" in e for e in report.errors), report.errors
    assert not (tmp_path / "out" / "lci").exists()


@pytest.mark.parametrize(
    ("proxy", "message"),
    [
        ({"use": "no-such-entry", "reason": "fixture: an unknown background entry"}, "proxy uses unknown technosphere entry 'no-such-entry'"),
        ({"use": "electricity", "reason": "fixture: a stand-in in another unit"}, "but the exchange is in kilogram"),
        ({"process": "fixture-ammonia", "reason": "fixture: a process of another product"}, "proxy fixture-ammonia exports no activity of hydrogen"),
    ],
)
def test_a_proxy_that_cannot_stand_in_fails(library: Path, tmp_path: Path, proxy: dict, message: str) -> None:
    mix = _mix()
    mix["suppliers"][2]["proxy"] = proxy
    _add(library, mix)
    report = build_lci.build(library, tmp_path / "out", "0.1.0", commit="fixture")
    assert any(message in e for e in report.errors), report.errors
