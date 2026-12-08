"""The validate workflow checks the plant folders a change touches (scripts/ci_scope.py): a
process change checks that plant, a documentation change no plant, anything else every plant."""

from __future__ import annotations

import sys
from pathlib import Path

KIT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(KIT / "scripts"))

import ci_scope  # noqa: E402


def _library(root: Path) -> Path:
    for pid in ("a-1", "b-1", "pilot-1"):
        (root / "processes" / pid).mkdir(parents=True)
        (root / "processes" / pid / "plant.yaml").write_text(f"name: {pid}\n")
    (root / "processes" / "no-plant").mkdir()  # a process folder without a plant.yaml
    (root / "tests").mkdir()
    (root / "tests" / "test_pilot.py").write_text(
        'import pytest\nengineering = pytest.mark.engineering\nPLANT = "processes/pilot-1"\n'
    )
    (root / "tests" / "test_other.py").write_text('PLANT = "a-1"\n')
    return root


def test_process_change_checks_that_plant(tmp_path):
    lib = _library(tmp_path)
    got = ci_scope.scope(lib, ["processes/a-1/process/flowsheet.yaml", "docs/index.md"])
    assert got == {"full": False, "plants": ["processes/a-1"], "processes": ["a-1"], "engineering": False}
    # a process without a plant.yaml: no validate job, but its balance scripts are checked
    got = ci_scope.scope(lib, ["processes/no-plant/scripts/x.py"])
    assert got["plants"] == [] and got["processes"] == ["no-plant"]


def test_engineering_runs_for_the_processes_its_tests_name(tmp_path):
    lib = _library(tmp_path)
    assert ci_scope.scope(lib, ["processes/pilot-1/DESIGN.md"])["engineering"] is True
    # a test module without the marker does not count
    assert ci_scope.scope(lib, ["processes/a-1/DESIGN.md"])["engineering"] is False


def test_docs_only_checks_nothing(tmp_path):
    lib = _library(tmp_path)
    changed = ["docs/adr/0001-x.md", "README.md", "mkdocs.yml", ".github/workflows/docs.yml"]
    assert ci_scope.scope(lib, changed) == {"full": False, "plants": [], "processes": [], "engineering": False}


def test_deployment_records_check_no_plant(tmp_path):
    lib = _library(tmp_path)
    got = ci_scope.scope(lib, ["deployments/ammonia.yaml"])
    assert got == {"full": False, "plants": [], "processes": [], "engineering": False}


def test_other_changes_and_unknown_check_everything(tmp_path):
    lib = _library(tmp_path)
    every = ["processes/a-1", "processes/b-1", "processes/pilot-1"]
    for changed in (["scripts/build_lci.py"], [".github/workflows/validate.yml"], ["tests/x.py"], None):
        got = ci_scope.scope(lib, changed)
        assert got["full"] is True and got["plants"] == every and got["engineering"] is True
        assert got["processes"] == ["a-1", "b-1", "no-plant", "pilot-1"]


def test_removed_process_checks_nothing(tmp_path):
    lib = _library(tmp_path)
    assert ci_scope.scope(lib, ["processes/gone-1/plant.yaml"])["processes"] == []


def test_workflow_uses_the_scope():
    import yaml

    workflow = yaml.safe_load((KIT / ".github" / "workflows" / "validate.yml").read_text())
    on = workflow[True]  # YAML 1.1 reads the key `on` as True
    assert on["push"] == {"branches": ["main"]}, "a branch push is checked by its pull_request run"
    jobs = workflow["jobs"]
    assert "ci_scope.py" in jobs["discover"]["steps"][-1]["run"]
    for job in ("validate", "engineering", "balance-scripts"):
        assert jobs[job]["needs"] == "discover" and "needs.discover.outputs" in jobs[job]["if"]
