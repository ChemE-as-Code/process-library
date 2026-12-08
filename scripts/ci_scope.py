# /// script
# requires-python = ">=3.12"
# ///
"""Decide which process folders the validate workflow checks for a change.

Each plant is validated in a job of its own (``validate.yml``), about 150 jobs for the whole
library. A change to one process folder needs only that folder's job: ``cheme validate`` and
the LCA checks read the plant folder alone, and what crosses folders (catalog, LCI database,
the tooling tests) is checked by the library job on every run. So:

- a change under ``processes/<id>/`` checks that plant (and its balance scripts);
- a change only to the documentation (``docs/``, top-level Markdown, ``mkdocs.yml``,
  ``requirements-docs.txt``, the issue and pull request templates, the docs and issue-label
  workflows) checks no plant;
- a change under ``deployments/`` (records about real plants, no engineering input) checks no
  plant either: the library job validates them on every run;
- any other change (the workflows, ``python/``, ``scripts/``, ``tests/``, ``chemicals/``,
  ``lci/``, the core pin, ...) checks every plant, as does a run without a change list
  (schedule, manual run, a push whose previous commit is unknown).

The engineering tests (pytest marker ``engineering``) regenerate whole processes: they run on a
full check or when a process they name changed.

Reads the changed paths, one per line, from ``--changed`` (``-`` for stdin) and writes
``full``, ``plants`` (JSON list of plant folders), ``processes`` (space-separated ids for
``check_balance_scripts.py --process``) and ``engineering`` as ``key=value`` lines, the format of
``$GITHUB_OUTPUT``.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

DOCS_ONLY = (
    re.compile(r"docs/.*"),
    re.compile(r"[^/]+\.md"),
    re.compile(r"mkdocs\.yml"),
    re.compile(r"requirements-docs\.txt"),
    re.compile(r"\.github/ISSUE_TEMPLATE/.*"),
    re.compile(r"\.github/pull_request_template\.md"),
    re.compile(r"\.github/workflows/(docs|issue-labels)\.yml"),
)
#: Data outside processes/ that no plant check reads.
NO_PLANT = (re.compile(r"deployments/[^/]+\.yaml"),)
PROCESS = re.compile(r"processes/([^/]+)/.+")


def engineering_processes(library: Path) -> set[str]:
    """Process ids named in a test module that carries the engineering marker."""
    ids = {p.name for p in (library / "processes").iterdir() if p.is_dir()}
    named: set[str] = set()
    for module in sorted((library / "tests").glob("test_*.py")):
        text = module.read_text(encoding="utf-8")
        if "pytest.mark.engineering" in text:
            named |= {i for i in ids if re.search(rf"(?<![a-z0-9-]){re.escape(i)}(?![a-z0-9-])", text)}
    return named


def scope(library: Path, changed: list[str] | None) -> dict[str, object]:
    root = library / "processes"
    every = sorted(p.parent.name for p in root.glob("*/plant.yaml"))
    full = changed is None
    ids: set[str] = set()
    for path in changed or []:
        path = path.strip()
        if not path:
            continue
        if match := PROCESS.fullmatch(path):
            ids.add(match.group(1))
        elif not any(rule.fullmatch(path) for rule in (*DOCS_ONLY, *NO_PLANT)):
            full = True
    if full:
        ids = {p.name for p in root.iterdir() if p.is_dir()}
    existing = sorted(i for i in ids if (root / i).is_dir())  # a removed folder checks nothing
    plants = every if full else [i for i in existing if (root / i / "plant.yaml").is_file()]
    return {
        "full": full,
        "plants": [f"processes/{i}" for i in plants],
        "processes": existing,
        "engineering": full or bool(set(existing) & engineering_processes(library)),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--library", type=Path, default=Path("."), help="library root")
    parser.add_argument(
        "--changed",
        help="file with the changed paths, one per line (- for stdin); omitted: check everything",
    )
    args = parser.parse_args(argv)
    changed = None
    if args.changed is not None:
        text = sys.stdin.read() if args.changed == "-" else Path(args.changed).read_text()
        changed = text.splitlines()
    result = scope(args.library, changed)
    print(f"full={str(result['full']).lower()}")
    print(f"plants={json.dumps(result['plants'])}")
    print(f"processes={' '.join(result['processes'])}")
    print(f"engineering={str(result['engineering']).lower()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
