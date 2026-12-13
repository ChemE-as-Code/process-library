"""docs/open-coverage.md's generated tables follow lci/open/coverage/candidates.yaml (#1811)."""

import importlib.util
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]


def _module():
    spec = importlib.util.spec_from_file_location("open_coverage_report", ROOT / "scripts/open_coverage_report.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_open_coverage_tables_are_current():
    report = _module()
    rows = yaml.safe_load((ROOT / "lci/open/coverage/candidates.yaml").read_text(encoding="utf-8"))["candidates"]
    doc = (ROOT / "docs/open-coverage.md").read_text(encoding="utf-8")
    assert report.render(doc, rows) == doc, "run scripts/open_coverage_report.py"


def test_every_candidate_has_a_known_status_and_covered_rows_name_what_covers_them():
    rows = yaml.safe_load((ROOT / "lci/open/coverage/candidates.yaml").read_text(encoding="utf-8"))["candidates"]
    assert len({r["id"] for r in rows}) == len(rows)
    for r in rows:
        assert r["status"] in ("atlas-product", "open-activity", "uncovered"), r["id"]
        if r["status"] != "uncovered":
            assert r.get("covered_by"), r["id"]
