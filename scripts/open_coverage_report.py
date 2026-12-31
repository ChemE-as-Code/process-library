#!/usr/bin/env python3
"""Write the generated parts of docs/open-coverage.md from lci/open/coverage/candidates.yaml (#1811).

The count sentence, the table by category and the table of the 30 highest ranked uncovered products in
section 2 sit between ``<!-- coverage:... -->`` markers and are rewritten from the ranking, so that a batch
only edits candidates.yaml and runs this script (and two batches merged in turn need no hand-made counts).

    python scripts/open_coverage_report.py          # rewrite the generated parts
    python scripts/open_coverage_report.py --check  # exit 1 if they are not current
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
CANDIDATES = ROOT / "lci/open/coverage/candidates.yaml"
DOC = ROOT / "docs/open-coverage.md"
STATUSES = ("atlas-product", "open-activity", "uncovered")


def _num(value: float) -> str:
    return f"{value:g}" if value < 1e5 else f"{value:.0f}"


def counts(rows: list[dict]) -> str:
    n = {s: sum(r["status"] == s for r in rows) for s in STATUSES}
    # an input-output estimate is no process data (ADR 0062): its id ends in -io, and the count says so
    io = sum(r["status"] == "open-activity" and any(c.endswith("-io") for c in r["covered_by"]) for r in rows)
    head = (
        f"{len(rows)} candidates: **{n['atlas-product']} are Atlas products**, **{n['open-activity']} have an open "
        f"activity**,\n**{n['uncovered']} are not covered** (all open activities are at `screening`, #1791). Of the open activities, {io} are\n"
        f"input-output estimates of low resolution, not process data (ADR 0062). By category:\n"
    )
    lines = ["", "| category | candidates | Atlas product | open activity | uncovered |", "|---|---:|---:|---:|---:|"]
    for cat in sorted({r["category"] for r in rows}):
        sub = [r for r in rows if r["category"] == cat]
        c = [sum(r["status"] == s for r in sub) for s in STATUSES]
        lines.append(f"| {cat} | {len(sub)} | {c[0]} | {c[1]} | {c[2]} |")
    return head + "\n".join(lines) + "\n"


def top(rows: list[dict], k: int = 30) -> str:
    lines = [
        "| rank | id | category | volume | kg CO2e per unit | relevance, Mt CO2e/a | batch |",
        "|---:|---|---|---:|---:|---:|---:|",
    ]
    for r in sorted((r for r in rows if r["status"] == "uncovered"), key=lambda r: r["rank"])[:k]:
        v, i = r["volume"], r["intensity"]
        lines.append(
            f"| {r['rank']} | `{r['id']}` | {r['category']} | {_num(v['value'])} {v['unit']} | {_num(i['value'])} | "
            f"{r['relevance_mtco2e']:,.0f} | {r.get('batch') if r.get('batch') is not None else ''} |"
        )
    return "\n".join(lines) + "\n"


def render(doc: str, rows: list[dict]) -> str:
    for name, body in (("counts", counts(rows)), ("top30", top(rows))):
        pattern = re.compile(rf"(<!-- coverage:{name}:start -->\n).*?(<!-- coverage:{name}:end -->)", re.S)
        if not pattern.search(doc):
            raise SystemExit(f"docs/open-coverage.md: markers <!-- coverage:{name}:start/end --> not found")
        doc = pattern.sub(lambda m: m.group(1) + body + m.group(2), doc)
    return doc


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true", help="exit 1 if the generated parts are not current")
    args = parser.parse_args()
    rows = yaml.safe_load(CANDIDATES.read_text(encoding="utf-8"))["candidates"]
    doc = DOC.read_text(encoding="utf-8")
    new = render(doc, rows)
    if args.check:
        if new != doc:
            print("docs/open-coverage.md is not current: run scripts/open_coverage_report.py", file=sys.stderr)
            return 1
        return 0
    DOC.write_text(new, encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
