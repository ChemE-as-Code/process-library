#!/usr/bin/env python3
"""Write README.md's counts paragraph from the repository itself.

The front page said "50 processes" until 2026-12-28, by which time the library held 338: the
figures were hand-written, nothing generated them and no test checked them, so they drifted by
about sevenfold without anyone noticing. docs/coverage.md does not drift, because
scripts/coverage_report.py writes it and tests/test_registry.py fails when it is stale. This is
the same arrangement for the README.

Only the lines between the `counts` markers are rewritten; the rest of README.md is prose and is
left alone. The paragraph carries no date on purpose: the test keeps it current with the commit
it is in, so a date would only go stale, and it would make `--check` fail every day it was not
regenerated.

    python scripts/readme_counts.py            # rewrite the paragraph
    python scripts/readme_counts.py --check    # fail if it is not current
"""

from __future__ import annotations

import argparse
import sys
import textwrap
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"
PROCESSES = ROOT / "processes"

START = "<!-- counts: written by scripts/readme_counts.py; do not edit by hand -->"
END = "<!-- /counts -->"


def manifests(processes: Path = PROCESSES) -> list[Path]:
    """The process folders that are processes: a folder under processes/ with a process.yaml.

    Some folders hold only a README and a DESIGN.md -- a brief in a process slot, with no
    manifest (cement-1, fatty-alcohol-ethoxylates-1 and methanol-to-gasoline-1 on 2026-12-28).
    Counting folders would overstate the library by those; counting manifests is what every
    other tool here means by a process.
    """
    return sorted(p / "process.yaml" for p in processes.iterdir()
                  if p.is_dir() and (p / "process.yaml").exists())


def counts(processes: Path = PROCESSES) -> dict:
    """The figures the paragraph states, read from the process folders."""
    found = manifests(processes)
    maturity: dict[str, int] = {}
    public = 0
    for path in found:
        manifest = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        level = manifest.get("maturity") or "not stated"
        maturity[level] = maturity.get(level, 0) + 1
        pub = manifest.get("publication") or {}
        if pub.get("status") == "public" and pub.get("license"):
            public += 1

    runs = sorted(processes.glob("*/runs/*/run.yaml"))
    cost, uncosted = 0.0, 0
    for run in runs:
        record = yaml.safe_load(run.read_text(encoding="utf-8")) or {}
        spend = record.get("cost_usd")
        if isinstance(spend, (int, float)):
            cost += float(spend)
        else:
            uncosted += 1

    return {
        "processes": len(found),
        "runs": len(runs),
        "processes_with_runs": len({r.parents[2].name for r in runs}),
        "cost_usd": round(cost),
        "uncosted": uncosted,
        "maturity": maturity,
        "public": public,
    }


#: Small numbers read as words in prose, as the hand-written paragraph had them.
WORDS = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five",
         6: "six", 7: "seven", 8: "eight", 9: "nine"}


def spelled(n: int) -> str:
    return WORDS.get(n, str(n))


def maturity_phrase(maturity: dict[str, int]) -> str:
    """`337 at concept stage and 1 at screening`, commonest level first."""
    parts = [f"{n} at {level} stage" for level, n in
             sorted(maturity.items(), key=lambda kv: (-kv[1], kv[0]))]
    if len(parts) > 1:
        parts[-1] = parts[-1].replace(" stage", "")  # "337 at concept stage and 1 at screening"
        return ", ".join(parts[:-1]) + " and " + parts[-1]
    return parts[0] if parts else "none with a stated maturity"


#: README.md wraps its prose at 100 columns.
WIDTH = 100


def paragraph(c: dict) -> str:
    """The generated block, markers included, wrapped as the rest of the file is."""
    if c["uncosted"] == 1:
        uncosted = "one run records no cost, "
    elif c["uncosted"]:
        uncosted = f"{spelled(c['uncosted'])} runs record no cost, "
    else:
        uncosted = ""
    text = (
        f"{c['processes']} processes, {c['runs']} recorded agent runs in "
        f"{c['processes_with_runs']} of them, about US${c['cost_usd']} of recorded agent cost; "
        f"{maturity_phrase(c['maturity'])}, none independently reviewed. The figure counts "
        "recorded runs only (`processes/*/runs/*/run.yaml`), with costs as the runs reported "
        f"them: {uncosted}and agent work outside a recorded run is not included. These counts "
        "are written from the repository by `scripts/readme_counts.py` and held current by the "
        "tests, so they are the figures for this commit."
    )
    return "\n".join([START, *textwrap.wrap(text, width=WIDTH), END])


def rewrite(text: str, c: dict) -> str:
    """README.md with the counts paragraph replaced. Raises if the markers are missing."""
    lines = text.split("\n")
    try:
        start = lines.index(START)
        end = lines.index(END)
    except ValueError as exc:  # pragma: no cover - a broken README is a loud failure
        raise SystemExit(
            f"README.md: the {START!r} / {END!r} markers are missing; the counts paragraph "
            "cannot be found. Put them back around it."
        ) from exc
    return "\n".join(lines[:start] + paragraph(c).split("\n") + lines[end + 1:])


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true",
                        help="fail if the paragraph is not what the repository says")
    args = parser.parse_args()
    c = counts()
    current = README.read_text(encoding="utf-8")
    wanted = rewrite(current, c)
    if args.check:
        if current != wanted:
            print("README.md: the counts are not what the repository says; "
                  "run python scripts/readme_counts.py", file=sys.stderr)
            return 1
        print(f"README.md: the counts are current ({c['processes']} processes, {c['runs']} runs)")
        return 0
    README.write_text(wanted, encoding="utf-8")
    print(f"README.md: {c['processes']} processes, {c['runs']} recorded runs in "
          f"{c['processes_with_runs']} of them, about US${c['cost_usd']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
