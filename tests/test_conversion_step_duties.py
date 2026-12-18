"""A heat stream that core's conversion-step model writes is not also given by a balance script.

Since core 1.9.0 (its ADR 0059) `cheme process propagate --fill` writes the duty of a conversion
step's heat stream (provenance calculated, source "cheme process propagate: conversion duty
..."). Where a process moved such a duty from its balance script to core (#396), the script
keeps its own value only as a printed cross-check: its balance output (library ADR 0027) gives
the values the flowsheet cites from it, and a duty cheme writes is not one of them. A script
that still gave it would make two sources of one number (review of PR 436: ethylene-1 Q102).

Each such process's migrated scripts are run here with BALANCE_OUTPUT set. A script whose
imports (thermo, CoolProp) are missing in this environment is skipped here. The same check runs
in the balance-scripts job of validate.yml, which has those imports:
scripts/check_balance_scripts.py re-runs every script the flowsheet cites and reports a duty it
gives that core writes as ``duplicate`` (its step 4), which fails the job. That covers a script
only if the flowsheet cites it, so test_every_script_is_re_run_by_the_balance_checker asserts
that each case's script is cited.
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(KIT / "scripts"))

import check_balance_scripts as cbs  # noqa: E402
import run_check_scripts as rcs  # noqa: E402

MISSING_MODULE = re.compile(r"ModuleNotFoundError: No module named '([\w.]+)'")


def _written_duties(flowsheet: dict) -> set[tuple[str, str]]:
    """(case, stream) of every duty that core's conversion-step model writes."""
    return set(cbs.conversion_duties(flowsheet))


def balance_scripts(folder: Path) -> list[str]:
    """The migrated balance scripts of a process folder: their code (not a docstring or a
    comment) names BALANCE_OUTPUT (check_balance_scripts.follows_contract), and they are not a
    declared check script (``# check-script:``, run_check_scripts.py, ADR 0069), which supplies
    the flowsheet nothing and is therefore never cited (#1878)."""
    out = []
    for script in sorted((folder / "scripts").glob("*.py")):
        text = script.read_text(encoding="utf-8")
        if cbs.follows_contract(text) and rcs.check_marker(text) is None:
            out.append(f"scripts/{script.name}")
    return out


def _cases() -> list[tuple[str, str, frozenset]]:
    cases = []
    for path in sorted((KIT / "processes").glob("*/process/flowsheet.yaml")):
        written = _written_duties(yaml.safe_load(path.read_text(encoding="utf-8")))
        if not written:
            continue
        folder = path.parents[1]
        for script in balance_scripts(folder):
            cases.append((folder.name, script, frozenset(written)))
    return cases


CASES = _cases()


def test_only_scripts_that_follow_the_contract_are_collected(tmp_path):
    """#1878: a docstring that names the variable, or a declared check script that writes an
    (empty) balance output, is not a balance script; one that calls the write is."""
    scripts = tmp_path / "scripts"
    scripts.mkdir()
    write = 'import os\nTARGET = os.environ.get("BALANCE_OUTPUT")\n'
    (scripts / "balance.py").write_text('"""The balance."""\n' + write)
    (scripts / "docstring.py").write_text('"""Writes no BALANCE_OUTPUT file."""\nprint(1)\n')
    (scripts / "comment.py").write_text("# not a BALANCE_OUTPUT script\nprint(1)\n")
    (scripts / "check.py").write_text("# check-script: DESIGN.md D-001\n" + write)
    assert balance_scripts(tmp_path) == ["scripts/balance.py"]


def test_the_entries_of_396_are_covered():
    covered = {process for process, _, _ in CASES}
    assert {"ethylene-1", "formic-acid-1", "hydrogen-bromide-1", "hydrogen-chloride-1",
            "phosphorus-oxychloride-1"} <= covered


@pytest.mark.parametrize("process,script,written", CASES, ids=[f"{p}:{s}" for p, s, _ in CASES])
def test_every_script_is_re_run_by_the_balance_checker(process, script, written):
    """The balance-scripts job runs only cited scripts; its ``duplicate`` check covers this one."""
    flowsheet = KIT / "processes" / process / "process" / "flowsheet.yaml"
    doc = yaml.safe_load(flowsheet.read_text(encoding="utf-8"))
    cited = {c.script for c in cbs.cited_values(doc)}
    assert script in cited, (
        f"{process}/{script} is not cited by its flowsheet, so check_balance_scripts.py does not "
        "re-run it and its duplicate check does not cover it where thermo/CoolProp are installed"
    )


@pytest.mark.parametrize("process,script,written", CASES, ids=[f"{p}:{s}" for p, s, _ in CASES])
def test_the_script_does_not_give_a_duty_cheme_writes(process, script, written, tmp_path):
    out = tmp_path / "balance-output.json"
    env = {**os.environ, "BALANCE_OUTPUT": str(out), "PYTHONIOENCODING": "utf-8"}
    proc = subprocess.run(
        [sys.executable, script], cwd=KIT / "processes" / process, env=env,
        capture_output=True, text=True, check=False, timeout=600,
    )
    missing = MISSING_MODULE.search(proc.stderr or "")
    if proc.returncode and missing:
        pytest.skip(f"{script} needs {missing.group(1)}; the balance-scripts job checks it "
                    "(check_balance_scripts.py, status duplicate)")
    assert proc.returncode == 0, proc.stderr[-2000:]
    cases = json.loads(out.read_text(encoding="utf-8"))["cases"]
    given = {
        (case, sid) for case, streams in cases.items() for sid, q in streams.items() if "duty" in q
    }
    assert not (given & written), (
        f"{process}/{script} gives {sorted(given & written)}, which core's conversion-step model "
        "writes: keep the script's value as a printed cross-check, out of its balance output"
    )
