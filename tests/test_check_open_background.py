"""The completeness check of the open background variant (scripts/check_open_background.py, #1789):
what does not resolve, the technosphere matrix, the shares, and the install into an empty Brightway
project, which the check runs in a process of its own (BRIGHTWAY2_DIR)."""

from __future__ import annotations

import importlib.util
import json
import os
import shutil
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

pytest.importorskip("scipy")
pytest.importorskip("yaml")
pytest.importorskip("openpyxl")
pytest.importorskip("olca_schema")

KIT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(KIT / "scripts"))

import build_lci  # noqa: E402
import check_open_background as cob  # noqa: E402

DB, CO2 = "db-open", "co2-uuid"
CO2_FLOW = {"name": "Carbon dioxide", "type": "biosphere", "unit": "kilogram", "categories": "emission::air", "amount": 1.0, "atlas flow uuid": CO2, "atlas key": "emission:CO2"}


def _input(code: str, amount: float = 1.0, **extra) -> dict:
    return {"name": code, "reference product": code.upper(), "location": "GLO", "unit": "kilogram", "amount": amount, "type": "technosphere", "database": DB, "atlas key": f"feed:{code}", **extra}


def _activity(code: str, *exchanges: dict, production: float | None = 1.0, dataset: str | None = None) -> SimpleNamespace:
    """An activity; *production* None: it has no production exchange."""
    row = {"code": code, "name": code, "reference product": code.upper(), "location": "GLO", "unit": "kilogram", "type": "process"}
    if dataset:
        row |= {"atlas process": "p-1", "atlas dataset": dataset}
    made = [] if production is None else [{**_input(code, production), "type": "production", "atlas key": f"product:{code}"}]
    return SimpleNamespace(row=row, exchanges=[*made, *exchanges])


def _analyse(*activities: SimpleNamespace) -> dict:
    return cob.analyse(list(activities), DB, {CO2})


def _shares(report: dict) -> dict[str, tuple[int, int]]:
    return {r["activity"]: (r["resolved"], r["exchanges"]) for r in report["shares"]["activities"]}


def test_a_complete_database_has_no_finding() -> None:
    report = _analyse(_activity("a", _input("b", 2.0), CO2_FLOW), _activity("b", _input("b", 0.1), CO2_FLOW))  # b uses some of itself
    assert report["findings"] == [] and report["sources"] == []
    assert report["matrix"] == {"products": 2, "activities": 2, "square": True, "not_square": [], "singular": False, "singular_blocks": []}
    assert _shares(report) == {"a": (2, 2), "b": (2, 2)}
    assert report["counts"]["activities_resolving_fully"] == 2
    assert cob.complete({**report, "brightway": {"installed": True, "solved": True}})
    assert not cob.complete({**report, "brightway": {"installed": True, "solved": False}})


@pytest.mark.parametrize(
    ("exchange", "kind", "reason"),
    [
        (_input("missing"), "unlinked", "no activity 'missing'"),
        (_input("b", unit="ton"), "unlinked", "no activity 'b'"),
        ({**CO2_FLOW, "atlas flow uuid": "other"}, "unlinked", "elementary flow other"),
        ({**CO2_FLOW, "atlas flow uuid": None}, "unlinked", "(no UUID)"),
        (_input("x", database=None, **{"atlas gap": "unlinked, no open target: x"}), "gap", "no open target: x"),
        ({**CO2_FLOW, "atlas gap": "unlinked, no biosphere mapping"}, "gap", "no biosphere mapping"),
        (_input("x", database=None, **{"atlas gap": "no Atlas process", "atlas key": "route:smr"}), "route", "no Atlas process"),
        (_input("market for x", database=None), "background", "a background linked by name"),
        (_input("market for x", database="licensed-1.0"), "background", "of licensed-1.0"),
    ],
)
def test_an_exchange_that_does_not_resolve_is_named_with_its_reason(exchange: dict, kind: str, reason: str) -> None:
    report = _analyse(_activity("a", CO2_FLOW, exchange), _activity("b", CO2_FLOW))
    (finding,) = report["findings"]
    assert (finding["activity"], finding["key"], finding["kind"]) == ("a", exchange["atlas key"], kind)
    assert reason in finding["reason"]
    assert report["counts"]["unresolved"] == {k: int(k == kind) for k in cob.KINDS}
    assert _shares(report) == {"a": (1, 2), "b": (1, 1)}
    assert not cob.complete({**report, "brightway": {"installed": True, "solved": True}})


def test_an_atlas_alternative_inside_the_database_resolves_a_background_name() -> None:
    entry = _input("market for b", database=None, **{"atlas activity": "b", "atlas reference product": "B", "atlas location": "GLO"})
    assert _analyse(_activity("a", entry), _activity("b", CO2_FLOW))["findings"] == []


def test_the_share_follows_a_gap_up_the_chain() -> None:
    """d has a gap; c takes d; a takes c and b; e and f form a loop that takes d. By hand:
    d 1 of 2, c 1 of 2 (its emission), a 2 of 3 (b and its emission), b 1 of 1, e 0 of 1, f 1 of 3."""
    gap = _input("x", database=None, **{"atlas gap": "no mapping"})
    report = _analyse(
        _activity("a", _input("b"), _input("c"), CO2_FLOW), _activity("b", CO2_FLOW), _activity("c", _input("d"), CO2_FLOW), _activity("d", gap, CO2_FLOW),
        _activity("e", _input("f", 0.1)), _activity("f", _input("e", 0.1), _input("d"), CO2_FLOW),
    )
    assert _shares(report) == {"a": (2, 3), "b": (1, 1), "c": (1, 2), "d": (1, 2), "e": (0, 1), "f": (1, 3)}
    assert report["counts"]["activities_resolving_fully"] == 1 and report["counts"]["activities_with_unresolved_exchanges"] == 1
    assert report["sources"] == [{"activity": "d", "breaks": 5}]
    # an activity without exchanges resolves
    assert _analyse(_activity("a"))["shares"]["activities"][0]["share"] == 1.0


def test_a_dataset_counts_the_exchanges_of_its_co_products_once() -> None:
    gap = _input("x", database=None, **{"atlas gap": "no mapping"})
    report = _analyse(_activity("a1", gap, gap, CO2_FLOW, dataset="a"), _activity("a2", gap, gap, CO2_FLOW, dataset="a"), _activity("b", CO2_FLOW))
    row = next(r for r in report["shares"]["datasets"] if r["dataset"] == "p-1:a")
    assert (row["kind"], row["activities"], row["resolved"], row["exchanges"]) == ("dataset", 2, 1, 3)
    assert report["counts"]["unresolved"]["gap"] == 4 and report["counts"]["unresolved_dataset_exchanges"]["gap"] == 2


def test_a_matrix_that_is_not_square_names_the_activities() -> None:
    matrix = _analyse(_activity("a", CO2_FLOW), _activity("b", CO2_FLOW, production=None))["matrix"]
    assert (matrix["products"], matrix["activities"], matrix["square"], matrix["singular"]) == (1, 2, False, None)
    assert matrix["not_square"] == [{"activity": "b", "problem": "0 production exchanges, not 1"}]
    twin = _activity("b", CO2_FLOW)
    twin.row["code"] = "b-again"
    matrix = _analyse(_activity("a", CO2_FLOW), _activity("b", CO2_FLOW), twin)["matrix"]
    assert (matrix["products"], matrix["activities"]) == (2, 3)
    assert [r["activity"] for r in matrix["not_square"]] == ["b", "b-again"]


def test_a_singular_matrix_names_the_loop_and_nothing_else() -> None:
    # b and c consume each other's whole output; a takes from the loop, e and f are a regular loop
    loop = [_activity("b", _input("c", 1000.0)), _activity("c", _input("b", 0.001))]
    rest = [_activity("a", _input("b")), _activity("e", _input("f", 0.5)), _activity("f", _input("e", 0.5))]
    matrix = _analyse(*rest, *loop)["matrix"]
    assert matrix["square"] and matrix["singular"] and matrix["singular_blocks"] == [["b", "c"]]
    # an activity that uses all it makes, and one that makes nothing
    assert _analyse(_activity("a", _input("a", 1.0)))["matrix"]["singular_blocks"] == [["a"]]
    assert _analyse(_activity("a", CO2_FLOW, production=0.0))["matrix"]["singular_blocks"] == [["a"]]
    # large and small amounts alone are not singular
    assert not _analyse(_activity("a", _input("b", 1e6)), _activity("b", _input("a", 1e-9)))["matrix"]["singular"]


def test_a_code_used_twice_is_refused() -> None:
    with pytest.raises(cob.CheckError, match="used twice: a"):
        _analyse(_activity("a"), _activity("a"))


# --- a finished build --------------------------------------------------------------------------


def _build(tmp_path: Path, hydrogen: bool = True, background: str | None = "open") -> Path:
    from test_build_lci import _open_library

    library = tmp_path / "library"
    shutil.copytree(KIT / "tests" / "fixtures" / "library", library)
    _open_library(library, hydrogen=hydrogen)
    extra = {"background": background} if background else {}
    assert build_lci.build(library, tmp_path / "out", "0.1.0", commit="fixture", **extra).errors == []
    return tmp_path / "out"


def _brightway_needed() -> None:
    missing = [m for m in ("bw2data", "bw2io", "bw2calc") if importlib.util.find_spec(m) is None]
    if missing and not os.environ.get("ATLAS_REQUIRE_BRIGHTWAY"):
        pytest.skip(f"not installed: {', '.join(missing)}")


def test_only_a_finished_open_build_is_read(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    assert cob.main(["--build", str(tmp_path)]) == 2
    assert cob.main(["--build", str(_build(tmp_path, background=None))]) == 2
    assert "not an open background build" in capsys.readouterr().err


def test_the_workbook_is_read_as_the_build_wrote_it(tmp_path: Path) -> None:
    out = _build(tmp_path, hydrogen=False)
    build = cob.read_build(out)
    package = json.loads((out / "lci" / "datapackage.json").read_text(encoding="utf-8"))
    assert {a.row["code"] for a in build.activities} == {e["code"] for e in package["activities"]}
    report = cob.analyse(build.activities, build.database, build.flows)
    # the build counts the same gaps
    assert report["counts"]["unresolved_dataset_exchanges"]["gap"] == json.loads((out / "lci" / "gaps.json").read_text(encoding="utf-8"))["count"] == 1
    assert [(f["kind"], f["key"]) for f in report["findings"]] == [("gap", "feed:hydrogen")]


def test_a_complete_build_passes_strict_and_leaves_the_build_alone(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    _brightway_needed()
    out = _build(tmp_path)
    before = {p.name: p.read_bytes() for p in (out / "lci").iterdir()}
    target, readable = tmp_path / "r.json", tmp_path / "r.md"
    assert cob.main(["--build", str(out), "--json", str(target), "--markdown", str(readable), "--strict"]) == 0
    report = json.loads(target.read_text(encoding="utf-8"))
    assert report["complete"] and report["brightway"]["installed"] and report["brightway"]["solved"]
    assert len(report["brightway"]["databases"]) == 2 and report["brightway"]["gaps_left_out"] == 0  # the Atlas and its flow list only
    assert "completeness: complete" in capsys.readouterr().out and "completeness: complete" in readable.read_text(encoding="utf-8")
    assert {p.name: p.read_bytes() for p in (out / "lci").iterdir()} == before


def test_a_gap_is_reported_and_fails_only_strict(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    _brightway_needed()
    out, target = _build(tmp_path, hydrogen=False), tmp_path / "r.json"
    assert cob.main(["--build", str(out), "--json", str(target)]) == 0
    printed = capsys.readouterr().out
    assert "not complete" in printed and "feed:hydrogen" in printed and "with 1 gap(s)" in printed
    installed = json.loads(target.read_text(encoding="utf-8"))["brightway"]
    assert installed["gaps_left_out"] == 1 and installed["installed"] and installed["solved"]
    assert cob.main(["--build", str(out), "--strict"]) == 1


@pytest.mark.parametrize("case", ["singular", "not square"])
def test_a_bad_matrix_is_a_finding_and_not_a_crash(tmp_path: Path, case: str) -> None:
    _brightway_needed()
    activities = [_activity("a", _input("b", 1.0)), _activity("b", _input("a", 1.0))] if case == "singular" else [_activity("a"), _activity("b", _input("a"), production=None)]
    built = [build_lci.Activity(a.row, "", {**{k: v for k, v in a.row.items() if k != "name"}, "atlas process": "p-1", "atlas dataset": "d"}, a.exchanges) for a in activities]
    path = tmp_path / "x.xlsx"
    meta = {"atlas background profile": "open", "atlas flow list": "fedefl-test", "atlas default site location": "GLO"}
    build_lci.write_workbook(path, DB, meta, built, [], [])
    report = cob.check(path)
    assert not report["complete"] and not report["findings"]
    if case == "singular":
        assert report["matrix"]["singular"] is True
        assert not report["brightway"]["solved"] and report["brightway"]["error"], report["brightway"]
    else:  # Brightway assumes a production of 1 where none is stated and solves: only the matrix check sees it
        assert report["matrix"]["square"] is False
    assert case in cob.markdown(report)
