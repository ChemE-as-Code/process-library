"""Open background ranking and regeneration from the public build."""

import csv
import json
from pathlib import Path

import pytest

from test_lci_results import DB, METHOD_ROWS, _activity, _co2, _input
import build_lci
import lci_results
import open_contributions

ROOT = Path(__file__).resolve().parents[1]


def test_signed_contributions_and_distinct_processes():
    activities = [
        _activity("a", "A", [_co2(2), _input("b", "B", 2)], **{"atlas process": "one"}),
        _activity("a2", "A2", [_input("c", "C", 1)], **{"atlas process": "one"}),
        _activity("d", "D", [_input("c", "C", 1), _input("c", "C", -1)], **{"atlas process": "two"}),
        _activity("b", "B", [_co2(1), _input("c", "C", 1)], **{"atlas open": "b"}),
        _activity("c", "C", [_co2(2)], **{"atlas open": "c"}),
        _activity("unused", "U", [_co2(10)], **{"atlas open": "unused"}),
    ]
    # 3 C at 2 + 2 B at 1 + 2 from A. Only the first two terms are open.
    report = open_contributions.rank(lci_results.network(activities, DB), METHOD_ROWS)
    assert report["total_gwp100_kg_co2e"] == 10
    assert report["activities"] == [
        dict(code="c", gwp100_kg_co2e=6, processes=2, cumulative_share=0.6),
        dict(code="b", gwp100_kg_co2e=2, processes=1, cumulative_share=0.8),
        dict(code="unused", gwp100_kg_co2e=0, processes=0, cumulative_share=0.8),
    ]


def test_public_ranking_is_current(tmp_path):
    result = build_lci.build(ROOT, tmp_path, "test", commit="fixture", public=True, background="open")
    assert not result.errors
    output = tmp_path / "report.json"
    open_contributions.main(["--build", str(tmp_path), "--json", str(output)])
    report = json.loads(output.read_text())
    index = json.loads((tmp_path / "lci/index.json").read_text())
    codes = {a["code"] for entries in index["processes"].values() for a in entries}
    with next((tmp_path / "lci").glob("*-lcia-results.csv")).open(encoding="utf-8-sig") as stream:
        total = sum(float(r["value"]) for r in csv.DictReader(stream)
                    if r["indicator"] == "IPCC AR6 GWP100" and r["code"] in codes)
    assert report["total_gwp100_kg_co2e"] == pytest.approx(total)

    snapshot = json.loads((ROOT / "lci/open/coverage/contributions.json").read_text())
    regenerate = (
        "Refresh the ranking with:\n"
        "uv run scripts/build_lci.py --library . --out dist-open --public --background open && "
        "uv run scripts/open_contributions.py --build dist-open --json lci/open/coverage/contributions.json"
    )
    committed = snapshot["activities"][:30]
    rebuilt = report["activities"][:30]
    assert [row["code"] for row in committed] == [row["code"] for row in rebuilt], regenerate
    for old, new in zip(committed, rebuilt):
        assert old["cumulative_share"] == pytest.approx(new["cumulative_share"], abs=0.005), (
            f"{new['code']}: {regenerate}"
        )
