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


def test_plant_job_installs_props_and_units():
    """Without the units extra, cheme validate refuses the Watt duties of an Aspen mapping (#1787);
    without props, the phase and density rules find nothing."""
    import yaml

    jobs = yaml.safe_load((WORKFLOWS / "validate.yml").read_text())["jobs"]
    for name in ("validate", "validate-2"):
        installs = [s["run"] for s in jobs[name]["steps"] if "uv tool install" in s.get("run", "")]
        assert len(installs) == 1, name
        extras = re.search(r"cheme-as-code\[([^\]]+)\]", installs[0])
        assert extras and {"props", "units"} <= set(extras.group(1).split(",")), installs[0]


def test_uv_pinned_to_one_version():
    """setup-uv without a version asks the GitHub API for the latest uv in every job; an outage
    of that API failed eight validate jobs of one run (#1701)."""
    import yaml

    versions = {}
    for path in sorted(WORKFLOWS.glob("*.yml")):
        for job in yaml.safe_load(path.read_text())["jobs"].values():
            for step in job.get("steps", []):
                if str(step.get("uses", "")).startswith("astral-sh/setup-uv@"):
                    version = (step.get("with") or {}).get("version")
                    assert version and re.fullmatch(r"\d+\.\d+\.\d+", str(version)), f"{path.name}: uv not pinned"
                    versions.setdefault(str(version), []).append(path.name)
    assert len(versions) == 1, f"uv pinned to different versions: {versions}"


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
    return {s["name"]: s for s in steps if s.get("name") in names}


def _run_step(script: str, plant: Path, bindir: Path, stub_exit: int):
    import os
    import subprocess

    path = plant.parent / "step.sh"
    path.write_text(script)
    env = {**os.environ, "PATH": f"{bindir}{os.pathsep}{os.environ.get('PATH', '')}", "STUB_EXIT": str(stub_exit)}
    # exactly how GitHub runs a step with `shell: bash`: bash --noprofile --norc -eo pipefail {0}
    cmd = ["bash", "--noprofile", "--norc", "-eo", "pipefail", str(path)]
    return subprocess.run(cmd, cwd=plant, env=env, capture_output=True, text=True)


def _plant(root: Path, flowsheet: str, lca: str | None = None, datasets: tuple[str, ...] = ()) -> Path:
    (root / "process").mkdir(parents=True)
    (root / "plant.yaml").write_text(f"name: {root.name}\n")
    (root / "process" / "flowsheet.yaml").write_text(flowsheet)
    if lca is not None:
        (root / "lca" / "datasets").mkdir(parents=True)
        (root / "lca" / "lca.yaml").write_text(lca)
        for name in datasets:
            (root / "lca" / "datasets" / name).write_text("{}\n")
    return root


def test_lca_steps_under_the_ci_shell(tmp_path):
    """Both LCA steps run under GitHub's `shell: bash` (-eo pipefail) with a stub cheme: a plant
    without lca/lca.yaml (wwtp-a2o, wwtp-adm1, wwtp-mle today) is skipped; an lca.yaml without a
    case: line studies the flowsheet's default case (core's Flowsheet.default_case: marked
    default: true, else the first), so only the other cases' datasets are checked with --case;
    a flowsheet without cases: checks nothing by case; a failing check fails the step."""
    import shutil

    import pytest

    if shutil.which("bash") is None:
        pytest.skip("bash not available")
    steps = _lca_steps()
    assert set(steps) == {"LCA files current", "LCA case datasets current"}
    for step in steps.values():
        assert step.get("shell") == "bash", "run the LCA steps with -eo pipefail (shell: bash)"
    bindir = tmp_path / "bin"
    bindir.mkdir()
    calls = tmp_path / "calls.txt"
    cheme = bindir / "cheme"
    cheme.write_text(f'#!/bin/sh\necho "$@" >> "{calls}"\nexit "$STUB_EXIT"\n')
    cheme.chmod(0o755)

    def run(plant, stub_exit=0):
        calls.unlink(missing_ok=True)
        codes = {name: _run_step(step["run"], plant, bindir, stub_exit) for name, step in steps.items()}
        return codes, calls.read_text().splitlines() if calls.exists() else []

    two_cases = "cases:\n  - id: a\n    description: first\n  - id: b\n    default: true\nunits: []\n"
    # no lca/lca.yaml: skipped, cheme never runs
    codes, seen = run(_plant(tmp_path / "no-lca", two_cases), stub_exit=1)
    assert all(r.returncode == 0 for r in codes.values()), {n: r.stderr for n, r in codes.items()}
    assert seen == []
    # no case: line in lca.yaml: the default case b is the studied one, a is checked by --case
    plant = _plant(tmp_path / "no-case-line", two_cases, "title: x\n", ("x-a.yaml", "x-b.yaml"))
    codes, seen = run(plant)
    assert all(r.returncode == 0 for r in codes.values()), {n: r.stderr for n, r in codes.items()}
    assert seen == ["assess lca --check", "assess lca --check --case a"]
    # flow-style cases, none marked default: the first is studied
    flow = "cases:\n  - {id: a, description: \"one, id: no\"}\n  - {id: b}\nunits: []\n"
    codes, seen = run(_plant(tmp_path / "flow", flow, "title: x\n", ("x-a.yaml", "x-b.yaml")))
    assert all(r.returncode == 0 for r in codes.values()), {n: r.stderr for n, r in codes.items()}
    assert seen == ["assess lca --check", "assess lca --check --case b"]
    # no cases: in the flowsheet, no case: in lca.yaml
    codes, seen = run(_plant(tmp_path / "no-cases", "units: []\n", "title: x\n", ("x-a.yaml",)))
    assert all(r.returncode == 0 for r in codes.values()), {n: r.stderr for n, r in codes.items()}
    assert seen == ["assess lca --check"]
    # an explicit case: a, and every LCA stale: both steps fail
    plant = _plant(tmp_path / "stale", two_cases, "case: 'a'\n", ("x-b.yaml",))
    codes, seen = run(plant, stub_exit=1)
    assert all(r.returncode != 0 for r in codes.values()), "a stale LCA passed"
    assert seen == ["assess lca --check", "assess lca --check --case b"]
