"""CI installs one pinned core (#91): an unpinned install changes generated records under us."""

from __future__ import annotations

import re
from pathlib import Path

KIT = Path(__file__).resolve().parents[1]
WORKFLOWS = KIT / ".github" / "workflows"


def test_core_pinned_to_one_commit():
    refs = {}
    for path in sorted(WORKFLOWS.glob("*.yml")):
        for url in re.findall(r"github\.com/ChemE-as-Code/core\.git[^\s\"']*", path.read_text()):
            match = re.fullmatch(r"github\.com/ChemE-as-Code/core\.git@([0-9a-f]{40})", url)
            assert match, f"{path.name}: core not pinned to a full commit: {url}"
            refs.setdefault(match.group(1), []).append(path.name)
    assert {"validate.yml", "release.yml"} <= {name for names in refs.values() for name in names}
    assert len(refs) == 1, f"core pinned to different commits: {refs}"


def test_lca_files_checked_per_plant():
    """A stale LCA run manifest withholds a public footprint (#422, ADR 0038): the per-plant job
    checks the LCA files wherever lca/lca.yaml exists, and a failure fails the job."""
    import yaml

    steps = yaml.safe_load((WORKFLOWS / "validate.yml").read_text())["jobs"]["validate"]["steps"]
    step = next((s for s in steps if s.get("name") == "LCA files current"), None)
    assert step, "validate job has no 'LCA files current' step"
    assert "cheme assess lca --check" in step["run"] and "lca/lca.yaml" in step["run"]
    assert not step.get("continue-on-error"), "the LCA check must fail the job"
    # a case dataset (lca/datasets/*-<case>.yaml) is checked with --case (core ADR 0045)
    case = next((s for s in steps if s.get("name") == "LCA case datasets current"), None)
    assert case, "validate job has no 'LCA case datasets current' step"
    assert "cheme assess lca --check --case" in case["run"] and "lca/datasets/" in case["run"]
    assert not case.get("continue-on-error"), "the case dataset check must fail the job"


def _lca_steps():
    import yaml

    steps = yaml.safe_load((WORKFLOWS / "validate.yml").read_text())["jobs"]["validate"]["steps"]
    names = ("LCA files current", "LCA case datasets current")
    return {s["name"]: s["run"] for s in steps if s.get("name") in names}


def _run_step(script: str, plant: Path, bindir: Path):
    import os
    import subprocess

    env = {**os.environ, "PATH": f"{bindir}{os.pathsep}{os.environ.get('PATH', '')}"}
    # GitHub runs a `run:` step without an explicit shell as `bash -e {0}`
    return subprocess.run(["bash", "-e", "-c", script], cwd=plant, env=env, capture_output=True, text=True)


def test_lca_steps_skip_a_plant_without_lca_and_fail_a_stale_one(tmp_path):
    """A plant without lca/lca.yaml (wwtp-a2o, wwtp-adm1, wwtp-mle today) is skipped, not failed;
    a plant with one fails the job when `cheme assess lca --check` fails, also for a case dataset."""
    import shutil

    import pytest

    if shutil.which("bash") is None:
        pytest.skip("bash not available")
    steps = _lca_steps()
    assert len(steps) == 2
    bindir = tmp_path / "bin"
    bindir.mkdir()
    calls = tmp_path / "calls.txt"
    cheme = bindir / "cheme"
    cheme.write_text(f'#!/bin/sh\necho "$@" >> "{calls}"\nexit 1\n')  # every LCA is "stale"
    cheme.chmod(0o755)

    plant = tmp_path / "no-lca"
    (plant / "process").mkdir(parents=True)
    (plant / "plant.yaml").write_text("name: no-lca\n")
    (plant / "process" / "flowsheet.yaml").write_text("cases:\n  - id: a\n  - id: b\nunits: []\n")
    for name, script in steps.items():
        result = _run_step(script, plant, bindir)
        assert result.returncode == 0, f"{name} failed a plant without lca/lca.yaml: {result.stderr}"
    assert not calls.exists(), "cheme ran in a plant without lca/lca.yaml"

    (plant / "lca" / "datasets").mkdir(parents=True)
    (plant / "lca" / "lca.yaml").write_text("case: a\n")
    (plant / "lca" / "datasets" / "x-b.yaml").write_text("{}\n")
    for name, script in steps.items():
        assert _run_step(script, plant, bindir).returncode != 0, f"{name} passed a stale LCA"
    assert calls.read_text().splitlines() == ["assess lca --check", "assess lca --check --case b"]
