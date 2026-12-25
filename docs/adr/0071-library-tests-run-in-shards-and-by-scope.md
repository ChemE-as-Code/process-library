# 0071. The library tests run in four shards, and a process-only pull request skips the other processes' own tests

- **Status:** Proposed, 2026-12-24
- **Deciders:** the maintainer (asked for a quicker CI with fewer minutes); drafted by an agent
- **Scope:** continuous integration (`.github/workflows/validate.yml`, `.github/workflows/docs.yml`, `scripts/select_tests.py`)

## Context

After ADR 0046 the plant jobs of a pull request take 0-4 min each. The `library` job sets the
length of a pull request's run: 20-22 min in December 2026, of which the tooling tests took
12.7 min (on the runner's four cores), the two catalog builds 4.5 min and the three LCI builds
2.4 min (runs 51552388830, 51551193812, 51548478927). Agents now open many pull requests a day,
each waiting for this job, and each fix round runs it again.

185 test modules, 131 of them a process's own (`tests/test_<id>.py`). A pull request that
changes only `processes/<id>/` can change the outcome of the library-wide modules (registry,
catalog, LCI, workflows), of that process's own module, and of the process modules that read
it: 87 of the 131 name other processes, mostly their feed suppliers (`hydrogen-1`,
`ammonia-1`, ...).

The docs build ran on every pull request, also when no file it reads changed.

Options considered: a self-hosted runner (fast, but on a public repository any pull request
could run code on it: rejected); GitHub's merge queue (fewer runs, but it serialises merges);
splitting the tests by module, with and without selecting modules by change.

## Decision

1. The tooling tests leave the `library` job for `library-tests`, four parallel jobs.
   `scripts/select_tests.py` spreads the modules over the shards by file size.
2. On a pull request whose changes are only under `processes/`, a process's own test module, or
   documentation, a shard runs every module that is not a process's own, plus the own modules
   of the changed processes, every process module that names a changed process id, and any
   changed own module. Any other change runs every module, and
   so do pushes to `main`, the weekly and the manual runs.
3. The `library` job keeps the catalog and LCI builds.
4. The `library-tests` and `library` jobs cache uv's downloads (`setup-uv` `enable-cache`).
5. The docs workflow runs only when a file the site is built from changed.

## Consequences

- A pull request's run should end after about 8-10 min instead of 21 (the build job, or the
  slowest shard), and a process-only pull request runs from about 54 of 185 test modules (a
  process nobody names) to most of them (a hub such as `hydrogen-1`).
- A process module that reads a changed process without naming its id (through a helper, a
  registry lookup) is not selected; it is caught on `main`, where every module runs on each
  push, not in the pull request. The library-wide modules still run on
  every pull request.
- A new process's pull request usually also changes `chemicals/`, `coverage.yaml` or `lci/`, so it
  still runs every module; for it the gain is the shards alone.
- Four test jobs instead of one use slightly more runner minutes on a full run (setup per
  shard); a process-only pull request uses fewer.
- A test that reads another process should name its id literally, so that it is selected.
