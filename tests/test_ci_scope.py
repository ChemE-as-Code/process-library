"""The validate workflow checks the plant folders a change touches (scripts/ci_scope.py): a
process change checks that plant, a documentation, registry or test change no plant, anything
else every plant; slow plants first and in parts (ADR 0046)."""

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
    for changed in (["scripts/build_lci.py"], [".github/workflows/validate.yml"], ["schemas/x.json"], None):
        got = ci_scope.scope(lib, changed)
        assert got["full"] is True and got["plants"] == every and got["engineering"] is True
        assert got["processes"] == ["a-1", "b-1", "no-plant", "pilot-1"]


def test_registry_and_test_changes_check_no_plant(tmp_path):
    """A new process's pull request also touches the registries and adds its tests: those are
    checked by the library job, not by validating every plant (ADR 0046)."""
    lib = _library(tmp_path)
    changed = [
        "processes/a-1/DESIGN.md",
        "chemicals/chemicals.yaml",
        "coverage.yaml",
        "lci/mappings.yaml",
        "markets/x.yaml",
        "taxonomy/x.yaml",
        "tests/test_other.py",
        "tests/test_new_entry.py",  # added, then removed again: no file
    ]
    got = ci_scope.scope(lib, changed)
    assert got == {"full": False, "plants": ["processes/a-1"], "processes": ["a-1"], "engineering": False}


def test_engineering_runs_when_its_tests_change(tmp_path):
    lib = _library(tmp_path)
    for path in ("tests/test_pilot.py", "tests/conftest.py", "tests/data/x.yaml"):
        got = ci_scope.scope(lib, [path])
        assert got["full"] is False and got["plants"] == [] and got["engineering"] is True, path


def test_slow_plants_first_and_in_parts(tmp_path, monkeypatch):
    lib = _library(tmp_path)
    monkeypatch.setattr(ci_scope, "SLOW", {"b-1": 20, "pilot-1": 6})
    got = ci_scope.scope(lib, None)
    assert got["plants"] == ["processes/b-1", "processes/pilot-1", "processes/a-1"]
    matrix = ci_scope.validate_matrix(got["plants"])
    parts = [(m["plant"].removeprefix("processes/"), m["part"]) for m in matrix]
    assert parts == [
        ("b-1", "validate"), ("b-1", "lca"), ("b-1", "gates"),
        ("pilot-1", "validate"), ("pilot-1", "lca"), ("pilot-1", "gates"),
        ("a-1", "all"),
    ]


def test_marker_inside_a_string_does_not_count(tmp_path):
    lib = _library(tmp_path)
    (lib / "tests" / "test_scope.py").write_text("FIXTURE = 'x = pytest.mark.engineering'\n")
    assert ci_scope.scope(lib, ["tests/test_scope.py"])["engineering"] is False
    (lib / "tests" / "test_deco.py").write_text("import pytest\n\n@pytest.mark.engineering\ndef test_x():\n    pass\n")
    assert ci_scope.scope(lib, ["tests/test_deco.py"])["engineering"] is True
    (lib / "tests" / "test_mod.py").write_text("import pytest\npytestmark = [pytest.mark.engineering]\n")
    assert ci_scope.scope(lib, ["tests/test_mod.py"])["engineering"] is True


def test_library_matrix_fits_one_github_matrix():
    """GitHub expands at most 256 jobs from one matrix; a full run must stay below it."""
    every = ci_scope.scope(KIT, None)["plants"]
    assert len(ci_scope.validate_matrix(every)) <= 256, "split the validate matrix (two jobs)"


def test_this_repository_engineering_trigger():
    """Editing this test module (which names the marker only inside a string) does not run the
    engineering job; the real engineering module does."""
    assert ci_scope.scope(KIT, ["tests/test_ci_scope.py"])["engineering"] is False
    assert ci_scope.scope(KIT, ["tests/test_co2_electrolysis_bpm_skids.py"])["engineering"] is True


def test_slow_plants_exist():
    library = KIT / "processes"
    assert all((library / pid / "plant.yaml").is_file() for pid in ci_scope.SLOW), "a SLOW plant is gone"


def test_every_validate_step_runs_in_one_part():
    """Each check of a plant runs in part `all` and in exactly one of the split parts, so a
    split plant is checked exactly as an unsplit one."""
    import yaml

    workflow = yaml.safe_load((KIT / ".github" / "workflows" / "validate.yml").read_text())
    job = workflow["jobs"]["validate"]
    assert job["strategy"]["matrix"] == {"include": "${{ fromJson(needs.discover.outputs.matrix) }}"}
    checks = [s for s in job["steps"] if "uses" not in s and "uv tool install" not in s.get("run", "")]
    assert checks
    for step in checks:
        cond = step.get("if", "")
        parts = [p for p in ("all", *ci_scope.PARTS) if f"matrix.part == '{p}'" in cond]
        assert parts[0] == "all" and len(parts) == 2, (step.get("name") or step["run"], cond)
    covered = {p for s in checks for p in ci_scope.PARTS if f"matrix.part == '{p}'" in s["if"]}
    assert covered == set(ci_scope.PARTS)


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
