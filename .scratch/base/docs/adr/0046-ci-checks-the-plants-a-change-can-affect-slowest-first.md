# 0046. CI validates the plants a change can affect, slowest first

- **Status:** Accepted, 2026-12-10
- **Deciders:** the maintainer (asked for a quicker CI); drafted by an agent
- **Scope:** continuous integration (`.github/workflows/validate.yml`, `scripts/ci_scope.py`)

## Context

The validate workflow checks each plant folder in a job of its own. `scripts/ci_scope.py`
picks the folders: a change under `processes/<id>/` checks that plant, a documentation change
none, and any other change every plant. A new process's pull request almost always also
touches `chemicals/chemicals.yaml`, `coverage.yaml`, `lci/mappings.yaml` and adds its
`tests/test_<id>.py`. So nearly every entry pull request validated all ~170 plants.

The full run of pull request #1585 (run 48573425515, 2026-12-10) took 38.5 minutes:

- 169 validate jobs; the median job took 0.6 min, the core install 3 s of it. The runners
  started about 20 jobs at a time, so the last jobs started 11 min after the run began;
- the matrix ran in alphabetical order, and the slowest plant,
  tert-butyldimethylsilyl-chloride-1 (27.8 min: `cheme validate` 11, `cheme assess lca --check`
  11.5, the informational gates step stopped at its 5-minute limit), started at 10.7 min and
  ended the run;
- the `library` and `engineering` jobs took 14 min each; 10 min of `library` were the tooling
  tests, run on one core of the four-core runner.

`cheme validate` and the LCA checks read the plant folder alone: core reads none of the
library's registries (`chemicals/`, `coverage.yaml`, `lci/`), its market and taxonomy data,
or its tests, and no plant folder reads them either (checked against core 067587f and the
plant scripts). The library job checks the registries and runs the tests on every run.

Options considered: batching the fast plants into a few jobs (rejected: the install takes 3 s,
so batching saves few runner minutes and no wall time once the slow plants start first, and it
would move the per-plant steps into a script); bigger runners (not available on the plan); and
the three changes below.

## Decision

- A change to `chemicals/`, `coverage.yaml`, `lci/`, `markets/`, `taxonomy/` or `tests/`
  validates no plant (`ci_scope.py` `NO_PLANT`); the library job checks them. The engineering
  job still runs when a changed test module carries the `engineering` marker, or a file under
  `tests/` that is not a test module (`conftest.py`, data) changed. A change to `scripts/`,
  `python/`, `schemas/`, the workflows or the core pin still checks every plant.
- The plants are validated slowest first. A plant whose job takes more than about 5 minutes
  is listed in `ci_scope.py` `SLOW` with its measured minutes and runs in three parallel jobs,
  `validate` (fmt, validate), `lca` (the three LCA checks) and `gates` (the informational
  gates); every other plant runs all its steps in one job (part `all`). Each step names the
  parts it runs in, so a split plant gets exactly the checks of an unsplit one
  (`tests/test_ci_scope.py`).
- The library job runs the tooling tests on all the runner's cores (`pytest -n auto`,
  pytest-xdist).
- Every `astral-sh/setup-uv` step pins one uv version (`tests/test_workflows.py`). Unpinned,
  each job asks the GitHub API for the latest release; an outage of that API failed eight
  validate jobs of #1585's run 48582416402 before any check ran.

## Consequences

- An entry pull request validates its own plant only: about 7 to 10 minutes instead of about
  40, set by the library job. A full run (weekly, a core pin bump, a change to `scripts/`) is
  bounded by the slowest part, about 12 minutes of tert-butyldimethylsilyl-chloride-1's LCA
  check, plus the queue.
- A registry change is no longer seen by a plant's `cheme validate`. Should core or a plant
  ever read a library registry, `NO_PLANT` must lose that path, or plants will pass CI on a
  registry they were not checked against.
- The changed paths are listed with `--no-renames`: a file moved out of a plant folder into a
  registry path names that plant too, so it is still checked.
- A full run is about 190 jobs; GitHub expands at most 256 from one matrix
  (`test_library_matrix_fits_one_github_matrix` fails before the workflow would).
- `SLOW` is measured by hand and goes stale: a plant that grows past 5 minutes is not split
  until it is added. A plant removed from the library fails `test_slow_plants_exist`.
- A split plant's job names carry the part, `validate (processes/<id>, lca)`; nothing requires
  the job names (main has no required status checks).
- The tooling tests must stay independent of each other to run in parallel: a test that writes
  a shared path outside `tmp_path` can fail intermittently.

## Evidence

`scripts/ci_scope.py` (`NO_PLANT`, `SLOW`, `PARTS`, `validate_matrix`), the `validate` and
`library` jobs of `.github/workflows/validate.yml`, `tests/test_ci_scope.py`; the timings of
run 48573425515 (pull request #1585).
