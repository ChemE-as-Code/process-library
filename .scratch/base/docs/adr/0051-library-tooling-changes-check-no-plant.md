# 0051. A change to library tooling checks no plant

- **Status:** Proposed; amended by [0069](0069-check-scripts-declare-themselves-and-ci-runs-them.md)
  (`BALANCE` also takes `scripts/run_check_scripts.py`; a change to it checks every process's
  balance and check scripts)
- **Deciders:** the owner (drafted by an agent session to cut CI cost)
- **Scope:** continuous integration (`scripts/ci_scope.py`, `.github/workflows/validate.yml`);
  amends [0046](0046-ci-checks-the-plants-a-change-can-affect-slowest-first.md)

## Context

[0046](0046-ci-checks-the-plants-a-change-can-affect-slowest-first.md) sends a change to
`scripts/`, `schemas/`, `python/`, the workflows or the core pin to every plant. A pull request
that touches only the library's tooling therefore runs about 200 jobs. Measured with
`gh run view <id> --json jobs` (2026-12-12), sum of job durations, the validate jobs billed per
started minute:

| run | change | jobs | job minutes | validate jobs (minutes, billed) | library | engineering | balance |
|---|---|---|---|---|---|---|---|
| 49012507782 | merge of #1781 | 204 | 201.0 | 200 (162.0, 248) | 14.9 | 20.2 | 3.6 |
| 49004461817 | LCI estimate proxies (#1751 follow-up) | 201 | 196.0 | 197 (160.6, 238) | 11.3 | 20.3 | 3.6 |
| 49002212981 | LCI estimate proxies | 201 | 191.8 | 197 (159.9, 238) | 16.0 | 13.4 | 2.3 |

What each job reads outside `processes/<id>/` (core `0168cdd`, the pin of `validate.yml`;
the plant jobs run in `working-directory: processes/<id>`):

- `validate` job: `cheme fmt --check`, `cheme validate`, `cheme assess lca --check` (also
  `--case`, `lca-scenarios`) and `cheme check --no-write`, with `awk`, `grep` and `sed` on files
  of the plant. No step names a file of `scripts/`, `schemas/` or `python/`; the mention of
  `scripts/publication.py lca_withheld` in the workflow is a comment about why the LCA files
  must be current, not a command. Core finds a plant only by walking up to the nearest
  `plant.yaml` (`Workspace.find`), the library root has none, and its other paths are relative
  to that root (`process.yaml`, `lca/`, `process/`, ...). A search of core's `src/` for parent-
  directory lookups, a library root, `chemicals/`, `taxonomy/`, `markets/`, `lci/`,
  `coverage.yaml` and `schemas/` finds none. The only thing outside the folder is git
  (`cheme check` asks about the repository's HEAD and history), which no file change moves.
  No plant script or file refers above its folder to library files (`parents[N]`, `../..`,
  `sys.path`: all inside the plant or in run records).
- `balance-scripts` job: `scripts/check_balance_scripts.py` and its list
  `scripts/balance_known_deviations.yaml`, run in each process folder with the pinned cheme.
  Both depend on nothing else in the library.
- `engineering` job: pytest on `tests/` with `-m engineering`. The one marked module,
  `tests/test_co2_electrolysis_bpm_skids.py`, reads its process folder and `tests/` helpers
  (`lca_formulas.py`, `skid_formulas.py`, `plant_lists.py`), and imports nothing from
  `scripts/` or `python/`. The job installs `./python` only because pytest collects every test
  module; an import broken by a tooling change fails the `library` job, which has the same
  dependencies and more.
- `library` job (every run): tooling tests, catalog, public catalog, LCI database (strict and
  public). It reads everything above.

## Decision

- `ci_scope.py` has two new classes:
  - `TOOLING`: the library scripts named in `TOOLING_SCRIPTS` (build, catalog, LCI,
    registry, market, publication and fetch scripts; not `ci_scope.py` and not the balance
    checker), the JSON schemas in `schemas/` and everything under `python/`. A change to
    them checks no plant, no balance script and no engineering test; the `library` job (and
    `release.yml`) run them.
  - `BALANCE`: `scripts/check_balance_scripts.py` and `scripts/balance_known_deviations.yaml`.
    A change checks every process's balance scripts, no plant.
- Unchanged: a change under `processes/<id>/`, the workflows, the core pin, `ci_scope.py`,
  `templates/`, `benchmarks/` and any script not in `TOOLING_SCRIPTS` still checks every plant.
  A new script starts in that class and is added to the list in the pull request that shows
  nothing in a plant job reads it.
- `tests/test_ci_scope.py` enforces this: it parses `validate.yml` and fails when the
  `validate` or `balance-scripts` job names a script of `TOOLING_SCRIPTS`, `schemas/` or
  `./python`; when a module with the engineering marker imports tooling; and when a file of
  `scripts/` is in no class.

## Consequences

- A tooling-only pull request runs `discover` and `library`: 2 jobs, about 12 to 16 minutes
  instead of about 190 to 200 (a saving of about 175 to 185 job minutes, 90 percent, and the
  20 minute `engineering` job). On the three measured runs the validate jobs alone were 238 to
  248 billed minutes.
- A tooling change is no longer run against real plant folders. It cannot change what
  `cheme validate` says (the tooling is not an input), but a future step that makes a plant
  job read library tooling must also remove the path from `TOOLING`; the test above catches a
  step that names it in `validate.yml`, not one hidden in core.
- `ci_scope.py` itself still checks every plant, so a change to the scope rules is
  exercised on the whole library.
- `benchmarks/` and `templates/` are probably library-only too; they are left in the full
  class until read the same way.

## Evidence

`scripts/ci_scope.py` (`TOOLING_SCRIPTS`, `TOOLING`, `BALANCE`), `tests/test_ci_scope.py`
(`test_library_only_tooling_checks_no_plant`, `test_tooling_is_not_read_by_a_plant_job`,
`test_every_script_is_classified`), runs 49012507782, 49004461817 and 49002212981.
