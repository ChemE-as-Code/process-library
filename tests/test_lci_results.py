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
    lci_results.write_results(path, lci_results.results_rows(result, nodes, facts, method))
    assert path.read_bytes().startswith(b"\xef\xbb\xbfcode,activity,reference product,location,unit,indicator,value,value unit,")
    rows = list(csv.DictReader(path.open(encoding="utf-8-sig")))
    assert tuple(rows[0]) == lci_results.RESULT_COLUMNS
    assert [(r["code"], r["indicator"]) for r in rows] == [(c, i) for c in "abcd" for i in ("IPCC AR6 GWP100", "IPCC AR6 GWP20")]
    first = rows[0]
    assert first["value unit"] == "kg CO2-Eq per kilogram" and first["reference year"] == "2026" and first["data-quality status"].startswith("plant design")
    assert float(first["value"]) == pytest.approx(result.values["gwp100"]["a"], rel=1e-7)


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
