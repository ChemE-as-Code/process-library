# /// script
# requires-python = ">=3.12"
# ///
"""Decide which process folders the validate workflow checks for a change.

Each plant is validated in a job of its own (``validate.yml``), about 240 plants and 257 jobs
for the whole library at the end of December 2026. GitHub expands at most 256 jobs from one
matrix, so the jobs are split over two matrix jobs, ``validate`` and ``validate-2`` (``matrix``
and ``matrix2``, ``MATRIX_MAX`` jobs each, ADR 0072; ``tests/test_ci_scope.py``). A change to one process folder needs only that folder's job: ``cheme validate`` and
the LCA checks read the plant folder alone, and what crosses folders (catalog, LCI database,
the tooling tests) is checked by the library job on every run. So:

- a change under ``processes/<id>/`` checks that plant (and its balance scripts);
- a change only to the documentation (``docs/``, top-level Markdown, ``mkdocs.yml``,
  ``requirements-docs.txt``, the issue and pull request templates, the docs and issue-label
  workflows) checks no plant;
- a change under ``deployments/`` (records about real plants, no engineering input) checks no
  plant either: the library job validates them on every run;
- a change to the library's registries and data (``chemicals/``, ``coverage.yaml``, ``lci/``,
  ``markets/``, ``taxonomy/``) or to its tests (``tests/``) checks no plant: core and the plant
  folders never read them (ADR 0046), and the library job checks them on every run;
- a change to the library tooling that only the library job runs (the scripts of ``TOOLING_SCRIPTS``
  by name, the JSON schemas in ``schemas/``, the LCI installer ``python/``) checks no plant
  and no balance script (ADR 0051): no step of the validate, engineering or balance-scripts
  job reads them (``tests/test_ci_scope.py`` parses the workflow and fails when one does);
- a change to the balance checker (``scripts/check_balance_scripts.py``, its list of known
  deviations) or the check-script runner (``scripts/run_check_scripts.py``, ADR 0069) checks no
  plant but every process's balance and check scripts;
- any other change (the workflows, ``scripts/ci_scope.py``, a script not listed in
  ``TOOLING``, the core pin, ...) checks every plant, as does a run without a change list
  (schedule, manual run, a push whose previous commit is unknown).

The engineering tests (pytest marker ``engineering``) regenerate whole processes: they run on a
full check, when a process they name changed, or when a module carrying the marker, or any
other file under ``tests/`` that is not a test module (``conftest.py``, fixtures), changed.

The plants come slowest first, and as many plants of ``SLOW`` as the 256-job limit allows run in three parallel parts
(``validate``, ``lca``, ``gates``) instead of one job: on a full check the matrix waits for
free runners, and the slowest plant, started last in alphabetical order, set the run's length
(ADR 0046).

Reads the changed paths, one per line, from ``--changed`` (``-`` for stdin) and writes
``full``, ``plants`` (JSON list of plant folders), ``matrix`` (JSON list of the validate jobs,
``{"plant", "part"}`` each, part ``all`` for a plant in one job; its first ``MATRIX_MAX`` jobs, with
``matrix2`` the rest, empty when there is none), ``processes`` (space-separated
ids for ``check_balance_scripts.py --process``) and ``engineering`` as ``key=value`` lines, the
format of ``$GITHUB_OUTPUT``.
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
#: Data outside processes/ that no plant check reads: cheme (core) and the plant folders read
#: only the plant folder; the library job checks these on every run.
NO_PLANT = (
    # the benchmark records the library job reads (scripts/benchmarks.py, docs/benchmarks.md) and
    # tests/test_benchmarks.py checks; no plant job opens one, and nearly every new process adds an
    # entry, which used to check all 92 plants for nothing (#2083)
    re.compile(r"benchmarks/.+"),
    re.compile(r"deployments/[^/]+\.yaml"),
    re.compile(r"chemicals/.+"),
    re.compile(r"coverage\.yaml"),
    re.compile(r"lci/.+"),
    re.compile(r"markets/.+"),
    re.compile(r"taxonomy/.+"),
    re.compile(r"tests/.+"),
)
#: Library tooling that only the library job (and the release workflow) runs: the validate job
#: runs core's ``cheme`` in the plant folder and calls none of these (ADR 0051). A script is
#: listed by name so that a new one checks every plant until it is added here; the test
#: ``test_tooling_is_not_read_by_a_plant_job`` fails when a step of the validate, engineering or
#: balance-scripts job reads one of them. ``ci_scope.py`` (it decides the scope) and
#: ``check_balance_scripts.py`` and ``run_check_scripts.py`` (BALANCE) are not in the list.
TOOLING_SCRIPTS = (
    "annual_sources",
    "benchmarks",
    "brief",
    "build_catalog",
    "build_lci",
    "check_mappings",
    "check_open_background",
    "check_open_plausibility",
    "open_contributions",
    "coverage_report",
    "deployments",
    "discovery",
    "export_ecospold2",
    "export_formats",
    "export_snapshots",
    "fetch_issues",
    "fetch_prices",
    "lca_allocation_notes",
    "lci_activities",
    "lci_flows",
    "lci_results",
    "markets",
    "open_categories",
    "open_coverage_report",
    "open_cooling_water",
    "open_crops",
    "open_egrid",
    "open_electricity",
    "open_electricity_balance",
    "open_gas",
    "open_input_output",
    "open_steam",
    "publication",
    "reactions",
    "readme_counts",
    "reference_impacts",
    "refetch_climate_trace",
    "refetch_eia",
    "refetch_ember",
    "refetch_eurostat",
    "refetch_faostat",
    "refetch_usgs",
    "regions",
    "registry",
    "release_metadata",
    "render_previews",
    "routes",
    "select_tests",
)
TOOLING = (
    re.compile(rf"scripts/(?:{'|'.join(TOOLING_SCRIPTS)})\.py"),
    re.compile(r"schemas/[^/]+\.schema\.json"),
    re.compile(r"python/.+"),
)
#: What the balance-scripts job runs besides the process folders (the balance checker, its known
#: deviations, the check-script runner of ADR 0069): a change checks every process's balance and
#: check scripts, no plant.
BALANCE = (
    re.compile(r"scripts/(?:check_balance_scripts\.py|balance_known_deviations\.yaml|run_check_scripts\.py)"),
)
PROCESS = re.compile(r"processes/([^/]+)/.+")
TEST_MODULE = re.compile(r"tests/test_[^/]+\.py")
#: The engineering marker applied in a module: at the start of a line (a decorator, an
#: assignment `engineering = pytest.mark.engineering`, `pytestmark = [...]`), not inside a string.
MARKER = re.compile(r"^[ \t]*(?:@|\w+[ \t]*=[ \t]*\[?[ \t]*)pytest\.mark\.engineering\b", re.M)

#: Minutes of each plant's validate job on the runner, when one takes more than 5 (validate run
#: 48573425515, core 067587f, 2026-12-10: validate, LCA check, gates): these start first and
#: run in three parallel parts when space permits. Add a plant here when its job grows past 5 minutes.
SLOW = {
    "tert-butyldimethylsilyl-chloride-1": 28,
    "oxalyl-chloride-1": 18,
    "benzyl-bromide-1": 17,
    "lactic-acid-1": 8,
    "lng-terminal-1": 8,
    "salicylic-acid-1": 6,
    "methanesulfonyl-chloride-1": 6,
    "potassium-tert-butoxide-1": 5,
}
#: The parts of a slow plant's check (validate.yml runs each step in the part named here).
PARTS = ("validate", "lca", "gates")


def engineering_processes(library: Path) -> set[str]:
    """Process ids named in a test module that carries the engineering marker."""
    ids = {p.name for p in (library / "processes").iterdir() if p.is_dir()}
    named: set[str] = set()
    for module in sorted((library / "tests").glob("test_*.py")):
        text = module.read_text(encoding="utf-8")
        if MARKER.search(text):
            named |= {i for i in ids if re.search(rf"(?<![a-z0-9-]){re.escape(i)}(?![a-z0-9-])", text)}
    return named


def scope(library: Path, changed: list[str] | None) -> dict[str, object]:
    root = library / "processes"
    every = sorted(p.parent.name for p in root.glob("*/plant.yaml"))
    full = changed is None
    ids: set[str] = set()
    tests_changed = False
    balance_all = False
    for path in changed or []:
        path = path.strip()
        if not path:
            continue
        if match := PROCESS.fullmatch(path):
            ids.add(match.group(1))
        elif any(rule.fullmatch(path) for rule in BALANCE):
            balance_all = True
        elif not any(rule.fullmatch(path) for rule in (*DOCS_ONLY, *NO_PLANT, *TOOLING)):
            full = True
        if path.startswith("tests/"):
            tests_changed |= _engineering_test_input(library, path)
    if full:
        ids = {p.name for p in root.iterdir() if p.is_dir()}
    existing = sorted(i for i in ids if (root / i).is_dir())  # a removed folder checks nothing
    plants = every if full else [i for i in existing if (root / i / "plant.yaml").is_file()]
    plants = sorted(plants, key=lambda i: -SLOW.get(i, 0))  # slowest first, stable otherwise
    engineering = full or tests_changed or bool(set(existing) & engineering_processes(library))
    if balance_all:  # the balance checker changed: every process's scripts, no plant
        existing = sorted(p.name for p in root.iterdir() if p.is_dir())
    return {
        "full": full,
        "plants": [f"processes/{i}" for i in plants],
        "processes": existing,
        "engineering": engineering,
    }


def _engineering_test_input(library: Path, path: str) -> bool:
    """Whether a changed path under tests/ may change an engineering test: a test module that
    carries the marker, or any file that is not a test module (conftest.py, fixtures). A removed
    test module changes none."""
    if not TEST_MODULE.fullmatch(path):
        return True
    module = library / path
    return module.is_file() and bool(MARKER.search(module.read_text(encoding="utf-8")))


#: GitHub expands at most 256 jobs from one matrix (ADR 0072)
MATRIX_MAX = 256
#: the matrix jobs of validate.yml: validate and validate-2
MATRIX_JOBS = 2


def matrix_halves(jobs: list[dict[str, str]]) -> tuple[list[dict[str, str]], list[dict[str, str]]]:
    """The validate jobs for ``validate`` and ``validate-2``: the first ``MATRIX_MAX`` jobs
    (slowest first, so they start first) and the rest."""
    if len(jobs) > MATRIX_MAX * MATRIX_JOBS:
        raise SystemExit(f"{len(jobs)} validate jobs exceed {MATRIX_JOBS} matrices of {MATRIX_MAX}: "
                         "add a matrix job to validate.yml (ADR 0072)")
    return jobs[:MATRIX_MAX], jobs[MATRIX_MAX:]


def validate_matrix(plants: list[str]) -> list[dict[str, str]]:
    """Reserve one job per plant, then parallelise the slowest checks first."""
    spare = 256 - len(plants)
    jobs = []
    for plant in plants:
        parts = ("all",)
        if plant.removeprefix("processes/") in SLOW and spare >= len(PARTS) - 1:
            parts = PARTS
            spare -= len(PARTS) - 1
        jobs += [{"plant": plant, "part": part} for part in parts]
    return jobs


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
    first, rest = matrix_halves(validate_matrix(result["plants"]))
    print(f"matrix={json.dumps(first)}")
    print(f"matrix2={json.dumps(rest)}")
    print(f"processes={' '.join(result['processes'])}")
    print(f"engineering={str(result['engineering']).lower()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
