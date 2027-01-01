"""The LCIA results table of the open variant (ADR 0066, #1848): the network the installer would
link, one sparse solve, the flags of each result and the CSV. The check against bw2calc on an
installed database is tests/test_lci_brightway.py::test_open_results_jsonld_and_ecospold2_agree_with_brightway."""

from __future__ import annotations

import csv
import shutil
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

pytest.importorskip("scipy")
yaml = pytest.importorskip("yaml")
pytest.importorskip("openpyxl")
pytest.importorskip("olca_schema")

KIT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(KIT / "scripts"))

import build_lci  # noqa: E402
import lci_results  # noqa: E402

DB = "db-open"
CO2, CH4 = "co2-uuid", "ch4-uuid"
METHOD_ROWS = [
    {"indicator": "gwp100", "flow uuid": CO2, "factor": 1.0}, {"indicator": "gwp100", "flow uuid": CH4, "factor": 29.8},
    {"indicator": "gwp20", "flow uuid": CO2, "factor": 1.0}, {"indicator": "gwp20", "flow uuid": CH4, "factor": 82.5},
]


def _activity(code: str, product: str, exchanges: list[dict], **row) -> SimpleNamespace:
    production = {"name": code, "reference product": product, "location": "GLO", "unit": "kilogram", "amount": 1.0, "type": "production", "database": DB}
    return SimpleNamespace(row={"code": code, "name": code, "reference product": product, "location": "GLO", "unit": "kilogram", **row}, metadata={}, exchanges=[production, *exchanges], comment="")


def _input(code: str, product: str, amount: float, **extra) -> dict:
    return {"name": code, "reference product": product, "location": "GLO", "unit": "kilogram", "amount": amount, "type": "technosphere", "database": DB, **extra}


def _network() -> dict:
    # a <- 2 b (CO2 1 kg) and 0.5 c (an input-output estimate emitting CH4 0.1 kg); a has a mapping gap; b loops 0.1 of itself
    b = _activity("b", "B", [_input("b", "B", 0.1), {"type": "biosphere", "amount": 1.0, "atlas flow uuid": CO2, "name": "CO2", "unit": "kilogram"}])
    c = _activity("c", "C", [{"type": "biosphere", "amount": 0.1, "atlas flow uuid": CH4, "name": "CH4", "unit": "kilogram", "comment": "ASSUMED"}], input_output={"model": "USEEIO"})
    a = _activity("a", "A", [
        _input("b", "B", 2.0, **{"atlas location rule": "site"}), _input("c", "C", 0.5),
        {"type": "biosphere", "amount": 3.0, "atlas gap": "unlinked, no biosphere mapping", "atlas key": "emission:X", "name": "X", "unit": "kilogram"},
    ])
    d = _activity("d", "D", [{"type": "biosphere", "amount": 0.5, "atlas flow uuid": CO2, "name": "CO2", "unit": "kilogram"}])
    return lci_results.network([a, b, c, d], DB)


def test_scores_are_the_supply_chain_sums_with_their_flags() -> None:
    nodes = _network()
    assert [k for k, _ in nodes["a"].unlinked] == ["gap"] and nodes["a"].inputs == {"b": 2.0, "c": 0.5}
    result = lci_results.scores(nodes, METHOD_ROWS, site="DE")
    b = 1.0 / 0.9  # its own loop
    assert result.values["gwp100"]["b"] == pytest.approx(b)
    assert result.values["gwp100"]["c"] == pytest.approx(0.1 * 29.8)
    a = 2 * b + 0.5 * 0.1 * 29.8
    assert result.values["gwp100"]["a"] == pytest.approx(a)
    assert result.values["gwp20"]["a"] == pytest.approx(2 * b + 0.5 * 0.1 * 82.5)
    share = round(100 * 0.5 * 0.1 * 29.8 / a)
    assert result.flags["a"] == ["mapping gap", f"input-output estimate {share}%", "ASSUMED parts", "site inputs at DE"]
    assert result.flags["b"] == [] and result.flags["c"] == ["input-output estimate 100%", "ASSUMED parts"] and result.flags["d"] == []


def test_a_background_input_by_name_cannot_be_scored() -> None:
    x = _activity("x", "X", [{**_input("bg", "electricity", 1.0), "database": None}])
    nodes = lci_results.network([x], DB)
    assert len(nodes["x"].background) == 1
    with pytest.raises(lci_results.NetworkError, match="open variant"):
        lci_results.scores(nodes, METHOD_ROWS)
    with pytest.raises(lci_results.NetworkError, match="not an activity"):
        lci_results.network([_activity("y", "Y", [_input("missing", "M", 1.0)])], DB)


def test_a_singular_technosphere_is_the_modules_own_error() -> None:
    x = _activity("x", "X", [_input("x", "X", 1.0)])  # it needs as much as it makes
    with pytest.raises(lci_results.NetworkError, match="singular"):
        lci_results.scores(lci_results.network([x], DB), METHOD_ROWS)


def test_the_csv_has_the_published_columns_and_one_row_per_activity_and_indicator(tmp_path: Path) -> None:
    nodes = _network()
    result = lci_results.scores(nodes, METHOD_ROWS)
    method = {"indicators": {"gwp100": {"name": ["x", "GWP100"], "unit": "kg CO2-Eq"}, "gwp20": {"name": ["x", "GWP20"], "unit": "kg CO2-Eq"}}}
    facts = {"a": {"status": "plant design, concept maturity, unreviewed", "year": 2026, "sources": "Atlas process design a (CC BY 4.0)"}}
    path = tmp_path / "results.csv"
    quality = lci_results.supply_chain_quality(nodes, result, lci_results.own_ratings(nodes, {}))
    lci_results.write_results(path, lci_results.results_rows(result, nodes, facts, method, quality))
    assert path.read_bytes().startswith(b"\xef\xbb\xbfcode,activity,reference product,location,unit,indicator,value,value unit,")
    rows = list(csv.DictReader(path.open(encoding="utf-8-sig")))
    assert tuple(rows[0]) == lci_results.RESULT_COLUMNS
    assert [(r["code"], r["indicator"]) for r in rows] == [(c, i) for c in "abcd" for i in ("IPCC AR6 GWP100", "IPCC AR6 GWP20")]
    first = rows[0]
    assert first["value unit"] == "kg CO2-Eq per kilogram" and first["reference year"] == "2026" and first["data-quality status"].startswith("plant design")
    assert float(first["value"]) == pytest.approx(result.values["gwp100"]["a"], rel=1e-7)
    assert float(first["supply-chain DQR"]) == quality["a"]["dqr"] and float(first["own-process DQR"]) == quality["a"]["own_process"]["dqr"]
    assert first["supply-chain DQR basis"].startswith("IPCC AR6 GWP100, absolute contributions")


def test_the_open_build_writes_the_results_and_lists_them(tmp_path: Path) -> None:
    from test_build_lci import _open_library

    library = tmp_path / "library"
    shutil.copytree(KIT / "tests" / "fixtures" / "library", library)
    _open_library(library)
    assert build_lci.build(library, tmp_path / "out", "0.1.0", commit="fixture", background="open").errors == []
    lci = tmp_path / "out" / "lci"
    name = "cheme-as-code-atlas-0.1.0-open-lcia-results.csv"
    index = build_lci.json.loads((lci / "index.json").read_text())
    entry = next(f for f in index["files"] if f["name"] == name)
    assert entry["format"] == "Atlas LCIA results (CSV)" and entry["format_version"] == lci_results.RESULTS_SCHEMA and len(entry["sha256"]) == 64
    package = build_lci.json.loads((lci / "datapackage.json").read_text())
    resource = next(r for r in package["resources"] if r["path"] == name)
    assert resource["columns"] == list(lci_results.RESULT_COLUMNS) and "ADR 0066" in resource["description"]
    rows = list(csv.DictReader((lci / name).open(encoding="utf-8-sig")))
    codes = {e["code"] for e in package["activities"]}
    assert {r["code"] for r in rows} == codes and len(rows) == 2 * len(codes)
    # no entry holds an impact value (ADR 0015): the results are in their own file only
    assert not any("gwp" in str(k).lower() for e in package["activities"] for k in e)
    grid = {r["indicator"]: r for r in rows if r["code"] == "open:grid-electricity-mv:DE"}
    assert float(grid["IPCC AR6 GWP100"]["value"]) == pytest.approx(0.4) and grid["IPCC AR6 GWP100"]["data-quality status"].startswith("open background")
    # the default build has no results table (its background is not in the database)
    assert build_lci.build(library, tmp_path / "default", "0.1.0", commit="fixture").errors == []
    assert not list((tmp_path / "default" / "lci").glob("*-lcia-results.csv"))


# --- data quality over the supply chain (ADR 0076) -----------------------------------------------


def _co2(amount: float) -> dict:
    return {"type": "biosphere", "amount": amount, "atlas flow uuid": CO2, "name": "CO2", "unit": "kilogram"}


def _rating(tech: float, geo: float, temporal: float, precision: float) -> dict:
    return {"TeR": tech, "GeR": geo, "TiR": temporal, "P": precision, "dqr": 0.0}


def _quality(activities: list, ratings: dict) -> dict[str, dict]:
    nodes = lci_results.network(activities, DB)
    return lci_results.supply_chain_quality(nodes, lci_results.scores(nodes, METHOD_ROWS), lci_results.own_ratings(nodes, ratings))


def test_the_supply_chain_rating_of_a_hand_computed_chain() -> None:
    """plant <- 2 feed (1 kg CO2 each), 0.5 of an estimate proxy made of feed, a credit of 1 power
    (0.5 kg CO2) and 1 kg CO2 of its own: |1| + |2| + |1| + |-0.5| = 4.5."""
    feed = _activity("feed", "F", [_co2(1.0)])
    power = _activity("open:power", "E", [_co2(0.5)], data_quality={"status": "screening", "reference_year": 2018})
    power.exchanges[0]["location"] = power.row["location"] = "DE"
    proxy = _activity("proxy:x", "X", [_input("feed", "F", 2.0)])
    proxy.metadata["atlas estimate"] = "1"
    plant = _activity("plant", "P", [
        _input("feed", "F", 2.0), _input("proxy:x", "X", 0.5), {**_input("open:power", "E", -1.0), "location": "DE"}, _co2(1.0),
        {"type": "technosphere", "amount": 3.0, "atlas gap": "no mapping", "atlas key": "feed:Y", "name": "Y", "unit": "kilogram"},
    ])
    found = _quality([feed, power, proxy, plant], {"feed": _rating(1, 1, 2, 2), "plant": _rating(3, 1, 1, 4)})
    assert found["feed"]["dqr"] == pytest.approx(4 / 3, abs=1e-4) and found["feed"]["own_process"]["share"] == 1
    # the open activity: screening (TeR 4, P 4), a country (GeR 1), 8 years old (TiR 3)
    assert [found["open:power"][k] for k in lci_results.QUALITY_INDICATORS] == [4, 1, 3, 4]
    # the estimate: its inputs are rated 1, 1, 2, 2, but it is never better than itself (4, GLO 3, 3, 4)
    assert [found["proxy:x"][k] for k in lci_results.QUALITY_INDICATORS] == [4, 3, 3, 4]
    assert found["proxy:x"]["raised_to_own"] == ["TeR", "GeR", "TiR", "P"]
    rated = found["plant"]
    assert rated["TeR"] == pytest.approx((1 * 3 + 2 * 1 + 1 * 4 + 0.5 * 4) / 4.5, abs=1e-4)
    assert rated["GeR"] == pytest.approx((1 * 1 + 2 * 1 + 1 * 3 + 0.5 * 1) / 4.5, abs=1e-4)
    assert rated["TiR"] == pytest.approx((1 * 1 + 2 * 2 + 1 * 3 + 0.5 * 3) / 4.5, abs=1e-4)
    assert rated["P"] == pytest.approx((1 * 4 + 2 * 2 + 1 * 4 + 0.5 * 4) / 4.5, abs=1e-4)
    assert rated["dqr"] == pytest.approx((11 + 6.5 + 9.5) / 4.5 / 3, abs=1e-4)
    assert rated["dqr_pef"] == pytest.approx((11 + 6.5 + 9.5 + 14) / 4.5 / 4, abs=1e-4)
    assert rated["weighted"] and rated["basis"].startswith("IPCC AR6 GWP100, absolute contributions") and rated["weakest"] == "TeR"
    assert rated["own_process"]["share"] == pytest.approx(1 / 4.5, abs=1e-4) and rated["own_process"]["dqr"] == pytest.approx(5 / 3, abs=1e-4)
    assert rated["inputs"] == [{"code": "feed", "share": 0.4444}, {"code": "proxy:x", "share": 0.2222}, {"code": "open:power", "share": 0.1111, "credit_share": 0.1111}]
    assert rated["incomplete"] == ["mapping gap"] and found["feed"]["incomplete"] == []  # a gap has no weight: it is named


def test_a_purchase_and_a_credit_of_one_provider_do_not_cancel_in_the_rating() -> None:
    """plant <- 3 and -2 power (1 kg CO2 each), 1 feed (1 kg CO2) and 1 kg CO2 of its own. The result
    nets the power: 1 + 1 + 1 = 3 kg. The rating does not: |1| + (|3| + |-2|) + |1| = 7, so
    TeR = (1 x 2 + 5 x 4 + 1 x 1) / 7 = 23/7 (netted: 7/3). swap <- 1 and -1 power alone: a result of 0,
    its rating the power's."""
    power, feed = _activity("power", "E", [_co2(1.0)]), _activity("feed", "F", [_co2(1.0)])
    plant = _activity("plant", "P", [_input("power", "E", 3.0), _input("feed", "F", 1.0), _input("power", "E", -2.0), _co2(1.0)])
    swap = _activity("swap", "S", [_input("power", "E", 1.0), _input("power", "E", -1.0)])
    nodes = lci_results.network([power, feed, plant, swap], DB)
    assert nodes["plant"].inputs == {"power": 1.0, "feed": 1.0} and nodes["plant"].input_amounts == {"power": [3.0, -2.0], "feed": [1.0]}
    result = lci_results.scores(nodes, METHOD_ROWS)
    assert result.values["gwp100"]["plant"] == pytest.approx(3) and result.values["gwp100"]["swap"] == pytest.approx(0)
    own = lci_results.own_ratings(nodes, {k: _rating(*[v] * 4) for k, v in {"power": 4, "feed": 1, "plant": 2, "swap": 1}.items()})
    found = lci_results.supply_chain_quality(nodes, result, own)
    assert found["plant"]["TeR"] == found["plant"]["dqr"] == pytest.approx(23 / 7, abs=1e-4)
    assert found["plant"]["own_process"]["share"] == pytest.approx(1 / 7, abs=1e-4)
    assert found["plant"]["inputs"] == [{"code": "power", "share": 0.7143, "credit_share": 0.2857}, {"code": "feed", "share": 0.1429}]
    assert found["swap"]["weighted"] and found["swap"]["dqr"] == 4 and found["swap"]["inputs"] == [{"code": "power", "share": 1.0, "credit_share": 0.5}]


def test_a_gap_behind_a_credit_makes_the_rating_incomplete() -> None:
    """What a credited provider lacks is named, also when a purchase cancels the credit, further down
    the chain and in a loop; an exchange of amount 0 reaches nothing."""
    gap = {"type": "technosphere", "amount": 1.0, "atlas gap": "no mapping", "atlas key": "feed:Y", "name": "Y", "unit": "kilogram"}
    heat = _activity("heat", "H", [_co2(1.0), gap])
    mix = _activity("market:mix:GLO", "M", [_co2(1.0), {**gap, "atlas key": "route:other"}])
    credited = _activity("credited", "C", [_input("heat", "H", -0.5), _input("market:mix:GLO", "M", -0.5), _co2(2.0)])
    cancelled = _activity("cancelled", "D", [_input("heat", "H", 1.0), _input("heat", "H", -1.0), _co2(1.0)])
    user = _activity("user", "U", [_input("credited", "C", 1.0)])
    loop_a = _activity("loop-a", "LA", [_input("loop-b", "LB", 0.5), _co2(1.0)])
    loop_b = _activity("loop-b", "LB", [_input("loop-a", "LA", 0.5), _input("heat", "H", -0.1), _co2(1.0)])
    unused = _activity("unused", "N", [_input("heat", "H", 0.0), _co2(1.0)])
    nodes = lci_results.network([heat, mix, credited, cancelled, user, loop_a, loop_b, unused], DB)
    result = lci_results.scores(nodes, METHOD_ROWS)
    found = lci_results.supply_chain_quality(nodes, result, lci_results.own_ratings(nodes, {}))
    # |2| + |-0.5| + |-0.5| = 3: the credited providers do weigh in the rating
    assert [i["share"] for i in found["credited"]["inputs"]] == pytest.approx([1 / 6, 1 / 6], abs=1e-4)
    assert {c: q["incomplete"] for c, q in found.items()} == {
        "heat": ["mapping gap"], "market:mix:GLO": ["route cut off"], "credited": ["mapping gap", "route cut off"], "cancelled": ["mapping gap"],
        "user": ["mapping gap", "route cut off"], "loop-a": ["mapping gap"], "loop-b": ["mapping gap"], "unused": [],
    }
    assert result.flags["credited"][:2] == ["mapping gap", "route cut off"]  # the results table says the same


def test_the_supply_chain_rating_is_cycle_safe() -> None:
    """a <- 0.5 b, b <- 0.5 a, 1 kg CO2 each: both 2 kg, half own and half the other's rating, so
    Qa = 1/2 + Qb/2 and Qb = 4/2 + Qa/2: Qa = 2, Qb = 3. A loop without a burden keeps its own ratings."""
    a, b = _activity("a", "A", [_input("b", "B", 0.5), _co2(1.0)]), _activity("b", "B", [_input("a", "A", 0.5), _co2(1.0)])
    c, d = _activity("c", "C", [_input("d", "D", 0.5)]), _activity("d", "D", [_input("c", "C", 0.5)])
    found = _quality([a, b, c, d], {k: _rating(*[v] * 4) for k, v in {"a": 1, "b": 4, "c": 2, "d": 3}.items()})
    assert [found[k]["dqr"] for k in "abcd"] == pytest.approx([2, 3, 2, 3], abs=1e-4)
    assert not found["c"]["weighted"] and found["c"]["basis"].startswith("own process") and found["c"]["inputs"] == []


def test_own_ratings_and_their_defaults() -> None:
    pedigree = {"atlas pedigree": "2,4,1,3,5"}  # reliability, completeness, temporal, geographical, technological
    nodes = lci_results.network([
        _activity("rated", "R", []), _activity("scored", "S", [{**_co2(1.0), **pedigree}]), _activity("bare", "B", [_co2(1.0)]),
        _activity("market:x:GLO", "M", []), _activity("proxy:s", "Q", []),
        _activity("open:io", "I", [], data_quality={"status": "screening", "reference_year": 2022}, input_output={"model": "USEEIO"}),
        _activity("open:sourced", "O", [], data_quality={"status": "sourced", "reference_year": 2026}),
    ], DB)
    own = lci_results.own_ratings(nodes, {"rated": _rating(1, 2, 3, 4), "scored": {"proxy_penalty": {"recomputed": False}}})
    assert {c: o.scores for c, o in own.items()} == {
        "rated": (1, 2, 3, 4), "scored": (5, 3, 1, 2), "bare": (5, 3, 5, 5), "market:x:GLO": (3, 3, 5, 3), "proxy:s": (4, 3, 3, 4),
        "open:io": (5, 3, 2, 4), "open:sourced": (2, 3, 1, 3),
    }
    assert {c for c, o in own.items() if o.estimate} == {"proxy:s", "open:io"}
    assert [lci_results.geographical_score(x) for x in ("DE", "CA-BC", "EU", "RER", "GLO", "")] == [1, 1, 3, 3, 3, 5]
    assert [lci_results.temporal_score(y) for y in (2026, 2023, 2020, 2016, 2011, None)] == [1, 2, 3, 4, 5, 5]


@pytest.mark.parametrize("variant", [{}, {"system_model": "substitution"}, {"background": "open"}], ids=["default", "substitution", "open"])
def test_every_activity_of_every_variant_has_a_supply_chain_rating(tmp_path: Path, variant: dict) -> None:
    from test_build_lci import _open_library

    library = tmp_path / "library"
    shutil.copytree(KIT / "tests" / "fixtures" / "library", library)
    _open_library(library)
    assert build_lci.build(library, tmp_path / "out", "0.1.0", commit="fixture", **variant).errors == []
    package = build_lci.json.loads((tmp_path / "out" / "lci" / "datapackage.json").read_text())
    network = lci_results.QUALITY_NETWORKS["own" if variant.get("background") == "open" else "open"]
    assert package["activities"]
    for entry in package["activities"]:
        rated = entry["supply_chain_quality"]
        assert all(1 <= rated[k] <= 5 for k in ("TeR", "GeR", "TiR", "P", "dqr", "dqr_pef")), entry["code"]
        assert rated["basis"].endswith(network) if rated["weighted"] else rated["basis"].startswith("own process"), entry["code"]
        assert rated["own_process"]["share"] + sum(i["share"] for i in rated["inputs"]) == pytest.approx(1, abs=1e-3), entry["code"]
    assert any(e["supply_chain_quality"]["weighted"] and e["supply_chain_quality"]["inputs"] for e in package["activities"] if e["kind"] == "dataset")
    # the own-process rating of a dataset stays what lca/manifest.json says
    for process in package["processes"]:
        for dataset in process["datasets"]:
            path = library / "processes" / process["id"] / "lca" / "manifest.json"
            if dataset["path"].endswith("lca/dataset.yaml") and path.is_file():
                assert dataset["data_quality"] == build_lci.json.loads(path.read_text()).get("data_quality")
