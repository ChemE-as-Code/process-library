# 0069. Check scripts declare themselves with a comment, and CI runs them

- **Status:** Proposed, 2026-12-17
- **Deciders:** the maintainer asked for option 1 of #1878; drafted by an agent session, the
  details below are the session's, recorded for review
- **Scope:** process folders (`processes/<id>/scripts/`), the library tooling
  (`scripts/run_check_scripts.py`, `scripts/check_balance_scripts.py`, `scripts/ci_scope.py`),
  `tests/test_conversion_step_duties.py` and CI (`.github/workflows/validate.yml`); amends 0027
  (how a balance script is recognised) and 0051 (what the balance-scripts job runs)

## Context

Several entries carry a script under `scripts/` that computes an independent bound on the
design (a minimum reflux, an energy-balance residual, an equilibrium limit, a dew point) and
whose result `DESIGN.md` quotes: dmf-1 `check_columns.py` and `check_energy.py`,
cyclohexanone-1 `column_shortcut.py` (C-202's bottoms minimum reflux of 2.16 above its design
reflux of 2) and eight more. Such a check supplies the flowsheet no value through the
balance-output contract: no flowsheet stream value's `source` starts with its path (a source or
a hand-set design basis may name it in passing, as formic-acid-1's reflux of 1.2 R_min names
`c301_rmin.py`), so `check_balance_scripts.py` (ADR 0027), which runs only cited scripts,
never runs it. Nothing else did: a check that stopped running (a renamed stream, a moved
helper, a core bump that changed `thermo`) went unnoticed while its numbers stayed in print.
They also need core's `props` extra (thermo, chemicals), which a plain `cheme` install lacks.

A related trap (#1874): `tests/test_conversion_step_duties.py` took every script whose **text**
contained `BALANCE_OUTPUT` as a migrated balance script and required the flowsheet to cite it.
A check script that wrote an empty balance output, or whose docstring only named the variable,
was pulled into a contract it does not belong to; the checker's own `is_migrated` used the same
substring test.

Where a script could declare itself a check:

1. **`checks/checks.yaml`** (a `kind: command` gate). That file is core's schema
   (`cheme/checks/v1`) and its gates belong to stage sign-off; CI runs `cheme check` only as an
   informational step. The library would read core's format to find its own checks.
2. **`process.yaml`** (a list under a new key). The library's own schema, but it is the Atlas
   manifest: its header says results are derived from the engineering files, not repeated
   there, and manifest-only entries carry one too. A list there also drifts from the scripts
   when one is renamed, and needs a schema change for a tooling concern.
3. **A comment in the script.** The script states what it is, as a balance script states its
   contract by reading `BALANCE_OUTPUT` (ADR 0027): the process folder stays a self-contained
   project, a rename carries the declaration along, and no schema changes.

## Decision

- **Declaration.** A check script carries a comment line of its own, starting at column 0,
  best the file's first line: `# check-script: <where its numbers are published>` (e.g.
  `# check-script: DESIGN.md D-013 (column reflux margins)`). The text after the colon must not
  be empty. Only a real comment counts: the runner tokenizes the file, so the words in a
  docstring, a string, after code or indented declare nothing. A helper a check imports
  (dmf-1's `check_common.py`) carries no marker.
- **Runner.** `scripts/run_check_scripts.py` finds the declared scripts under
  `processes/<id>/scripts/` (subfolders included) of the given processes or all, runs each as
  `cheme run <script>` in its process folder with `BALANCE_OUTPUT` removed from the environment,
  and reports per script `ok`, `error` (non-zero exit, timeout, or an empty marker) or `cited`
  (the flowsheet cites the script as a `source`: it is a balance script, so the marker is
  wrong). Any status but `ok` exits 1. `--markdown`/`--json` write the report, `--list` lists
  the declarations without running them.
- **CI.** The `balance-scripts` job runs the runner as a second step, `check scripts still
  run`, with the core it already installs for the balance scripts (`props,units,cantera` at the
  one pinned commit), on the processes `discover` selects (`--process` per touched process; all
  on a full check). It runs even when the balance step failed (`!cancelled()`), and both tables
  go into the job summary. `ci_scope.py` treats the runner like the balance checker: a change to
  it checks every process's balance and check scripts and no plant (amends 0051).
- **What counts as a balance script.** A script follows the balance-output contract when its
  **code** names `BALANCE_OUTPUT` (a string constant that is not a docstring or a bare string;
  a comment is not code): `check_balance_scripts.follows_contract`, used by the checker's
  `is_migrated` and by `tests/test_conversion_step_duties.py`. The test also leaves out declared
  check scripts, so a check that writes an (empty) balance output is not required to be cited.
  All 171 scripts the substring test found are still found (a test asserts it).
- **Declared on 2026-12-17** (all 11 pass with the pinned core, about 20 s in total):
  ammonia-1 `check_loop_targets.py`; bioethanol-1 `separation_train_check.py`; butadiene-1
  `hand_checks.py`; cyclohexanone-1 `column_shortcut.py`; dmf-1 `check_columns.py`,
  `check_energy.py`; ethylene-oxide-1 `dwsim-crosscheck/independent_checks.py`; formic-acid-1
  `c301_rmin.py`; methanethiol-1 `check_stripper_dew_point.py`; tris-1 `kla_check.py`,
  `solubility_check.py`. Not declared: methylamines-1 `crosscheck_sensitivities.py` and
  ethylene-oxide-1 `dwsim-crosscheck/run.py`, which need DWSIM, which CI does not install.

## Consequences

- A check whose numbers `DESIGN.md` quotes can no longer silently stop running: a change to
  its process runs it, and a full (weekly) check runs all of them, so a core bump that breaks
  one shows.
- It catches a crash, not drift. A check that still runs but prints a different minimum reflux
  passes; the quoted numbers remain hand-pasted. The next step (option 2 of #1878) is a
  `check-output` contract like ADR 0027's: the runner sets an environment variable, the script
  writes the numbers it prints as JSON, and the runner compares them with values recorded where
  the marker points (a machine-readable record per decision, to be chosen then). The runner's
  per-script result already carries the marker's text for that comparison; the `cited` and
  `error` statuses stay.
- A script that needs DWSIM, a licence or network access cannot be declared; it must still say
  in `DESIGN.md` that no CI job runs it.
- The step costs a few seconds per touched process (the core install is the job's own); a full
  check about 20 s more for the 11 scripts today.
- A check script must exit 0 when it ran. One that signals a finding by its exit code (a
  failing bound) would fail CI; that is a design choice for its entry, stated in its decision.
- Declaring is opt-in: a new check script that lacks the marker is not run, as before. A test
  could later require the marker on any script whose name or docstring says "check"; not done,
  because names vary and the false positives would be generator scripts.

## Evidence

- Issue #1878; the trap of #1874 (`column_shortcut.py`).
- `scripts/run_check_scripts.py`, `tests/test_run_check_scripts.py`
- `scripts/check_balance_scripts.py` (`follows_contract`), `tests/test_check_balance_scripts.py`,
  `tests/test_conversion_step_duties.py` (`balance_scripts`,
  `test_only_scripts_that_follow_the_contract_are_collected`)
- `.github/workflows/validate.yml`, job `balance-scripts`, step `check scripts still run`;
  `scripts/ci_scope.py` (`BALANCE`), `tests/test_ci_scope.py`
- `CONTRIBUTING.md` (repository root), "A check script whose numbers DESIGN.md quotes"
