# 0072. The validate jobs run in two matrix jobs

- **Status:** Proposed, 2026-12-25
- **Deciders:** the maintainer; drafted by an agent (main was red on the matrix limit)
- **Scope:** continuous integration (`.github/workflows/validate.yml`, `scripts/ci_scope.py`)

## Context

Every plant is validated in a job of its own, and each plant of `SLOW` in three parts
(ADR 0046). GitHub expands at most 256 jobs from one matrix. On 2026-12-25 the library reached
257 validate jobs for a full check, and `tests/test_ci_scope.py` turned main red, as it was
written to ("split the validate matrix (two jobs)"). New processes arrive several a day, so
dropping the parts of the slow plants would only postpone the limit by a few days.

## Decision

`scripts/ci_scope.py` writes the validate jobs, slowest first, as two outputs: `matrix`, the
first `MATRIX_MAX` (256) jobs, and `matrix2`, the rest. `validate.yml` runs `matrix` in the job
`validate` and `matrix2` in `validate-2`. `validate-2` runs the same steps through one YAML
anchor (`&validate-steps`), so the two cannot drift apart. It is skipped when `matrix2` is
empty, as it is for nearly every pull request. More than two matrices' worth of jobs stops
`ci_scope.py` with a message to add a third job.

## Consequences

- A full check runs again, and the limit is 512 jobs.
- The check names are unchanged (`validate (processes/<id>)`), in either job.
- `tests/test_ci_scope.py` checks that both halves fit and keep every job in order, and that
  `validate-2` runs `validate`'s steps on `matrix2`.
- YAML anchors in workflows need GitHub's anchor support; actionlint accepts the file.
