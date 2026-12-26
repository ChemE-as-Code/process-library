#!/usr/bin/env python3
"""Write the generated table of docs/coverage.md from coverage.yaml (ADR 0073).

The doc has always said "The table below is generated from `coverage.yaml`", but nothing
generated it: a test only compared the ranks and ids of the two, so the other columns could and
did drift. Generating it also means a branch that adds an entry never hand-merges the doc, which
is half of the merge churn ADR 0073 is about.

Only the rows between the table's header and the blank line after it are rewritten. Everything
else in docs/coverage.md is prose and is left alone.

    python scripts/coverage_report.py            # rewrite the table
    python scripts/coverage_report.py --check     # fail if it is not current
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
COVERAGE = ROOT / "coverage.yaml"
DOC = ROOT / "docs/coverage.md"
HEADER = ("| rank | id | product or process | family | volume (Mt/a) | GHG and other burdens "
          "| variants | feeds | tier | covered |")
RULE = "|---|---|---|---|---|---|---|---|---|---|"


def order(entries: list[dict]) -> list[dict]:
    """The ranked entries first by ascending rank, then the unranked ones by id (ADR 0073)."""
    return sorted(entries, key=lambda e: (e.get("rank") is None, e.get("rank") or 0, e["id"]))


def burdens(relevance: dict) -> str:
    """The GHG judgement and, after it, the other burdens the entry names (`relevance.other`).
    The hand-kept table put those in the variants column, which is for technology variants."""
    other = ", ".join(relevance.get("other", []))
    ghg = relevance.get("ghg", "n/a")
    return f"{ghg}; {other}" if other else ghg


def row(entry: dict) -> str:
    rank = entry.get("rank")
    band = entry["volume"].get("band", "n/a")
    source = entry["volume"].get("source")
    cells = [
        str(rank) if rank is not None else "-",
        f"`{entry['id']}`" + (" **next**" if entry.get("next") else ""),
        entry["title"],
        entry["family"],
        "n/a, to be sourced" if band == "n/a" else f"{band} ({source})" if source else band,
        burdens(entry["relevance"]),
        ", ".join(v["id"] for v in entry.get("variants", [])) or "-",
        ", ".join(entry.get("feeds", [])) or "-",
        str(entry["tier"]),
        ", ".join(f"{c['process']} (T{c['tier']})" for c in entry.get("covered_by", [])) or "-",
    ]
    return "| " + " | ".join(cells) + " |"


def table(entries: list[dict]) -> str:
    return "\n".join([HEADER, RULE, *(row(e) for e in order(entries))])


#: How the table is found in the doc, so that its header can change with this script.
TABLE_START = "| rank | id | product or process |"


def rewrite(text: str, entries: list[dict]) -> str:
    lines = text.split("\n")
    start = next(i for i, l in enumerate(lines) if l.startswith(TABLE_START))
    end = start + 2
    while end < len(lines) and lines[end].startswith("| "):
        end += 1
    return "\n".join(lines[:start] + table(entries).split("\n") + lines[end:])


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="fail if the table is not current")
    args = parser.parse_args()
    entries = yaml.safe_load(COVERAGE.read_text(encoding="utf-8"))["entries"]
    current = DOC.read_text(encoding="utf-8")
    wanted = rewrite(current, entries)
    if args.check:
        if current != wanted:
            print(f"{DOC.relative_to(ROOT)}: the table is not what coverage.yaml says; "
                  "run python scripts/coverage_report.py", file=sys.stderr)
            return 1
        print(f"{DOC.relative_to(ROOT)}: the table is current ({len(entries)} entries)")
        return 0
    DOC.write_text(wanted, encoding="utf-8")
    ranked = sum(1 for e in entries if e.get("rank") is not None)
    print(f"{DOC.relative_to(ROOT)}: {len(entries)} rows ({ranked} ranked, "
          f"{len(entries) - ranked} not ranked yet)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
