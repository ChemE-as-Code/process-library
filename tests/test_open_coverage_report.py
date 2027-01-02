"""docs/open-coverage.md's generated tables follow lci/open/coverage/candidates.yaml (#1811)."""

import importlib.util
import re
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
        elif r.get("batch") == 2:
            assert (r.get("note") or "").strip(), r["id"]


def _outputs() -> dict[str, list[str]]:
    """The products and co-products each process lists in process.yaml (``chemistry.outputs``)."""
    found = {}
    for path in (ROOT / "processes").glob("*/process.yaml"):
        chemistry = yaml.safe_load(path.read_text(encoding="utf-8")).get("chemistry") or {}
        found[f"processes/{path.parent.name}"] = [
            o["chemical"] for o in chemistry.get("outputs") or [] if o.get("role") in ("main-product", "co-product") and o.get("chemical")
        ]
    return found


def _not_product_grades() -> set[str]:
    """``slug/grade`` of the registry grades named as not a product grade of their substance (e.g. a cut)."""
    registry = yaml.safe_load((ROOT / "chemicals/chemicals.yaml").read_text(encoding="utf-8"))
    entries = registry["chemicals"] if isinstance(registry, dict) else registry
    pattern = re.compile(r"\bnot an? [\w -]*product grade\b")
    return {f"{c['slug']}/{g['slug']}" for c in entries for g in c.get("grades") or [] if pattern.search(g.get("name", ""))}


def test_a_process_whose_output_is_only_a_cut_does_not_cover_the_product():
    """covered_by means "can supply the product" (docs/open-coverage.md section 1, #1875): a process whose
    only output of the substance is a grade the registry names as not a product grade does not cover it."""
    rows = yaml.safe_load((ROOT / "lci/open/coverage/candidates.yaml").read_text(encoding="utf-8"))["candidates"]
    outputs, cuts = _outputs(), _not_product_grades()
    assert "toluene/rich-cut" in cuts
    for r in rows:
        for cover in r.get("covered_by") or []:
            made = [c for c in outputs.get(cover, []) if c == r["id"] or c.startswith(r["id"] + "/")]
            assert not made or any(c not in cuts for c in made), f"{r['id']}: {cover} makes only {made}"
    toluene = next(r for r in rows if r["id"] == "toluene")
    assert "processes/p-xylene-1" not in toluene["covered_by"] and "rich-cut" in toluene["note"]


def test_reviewed_batches_explain_remaining_gaps():
    rows = yaml.safe_load((ROOT / "lci/open/coverage/candidates.yaml").read_text(encoding="utf-8"))["candidates"]
    for row in rows:
        if row.get("batch") in (3, 5, 7) and row["status"] == "uncovered":
            assert (row.get("note") or "").strip(), row["id"]
