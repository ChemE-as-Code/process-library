"""The validate workflow checks the plant folders a change touches (scripts/ci_scope.py): a
process change checks that plant, a documentation, registry, test or library-tooling change no
plant, anything else every plant; slow plants first and in parts (ADR 0046, 0051)."""

from __future__ import annotations

import re
import sys
from pathlib import Path

import pytest
import yaml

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
    unlisted = ["scripts/ci_scope.py", "scripts/a_new_script.py", "schemas/x.yaml", "schemas/sub/x.schema.json"]
    for changed in ([".github/workflows/validate.yml"], ["templates/x.md"], *([p] for p in unlisted), None):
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


LIBRARY_ONLY = [
    "scripts/build_lci.py",
    "scripts/lci_activities.py",
    "schemas/lci-mappings.schema.json",
    "schemas/process.schema.json",
    "python/cheme_as_code_lci/install.py",
    "python/pyproject.toml",
]


def test_library_only_tooling_checks_no_plant(tmp_path):
    """The validate job runs core's cheme in the plant folder and reads none of the library's
    tooling, so a tooling-only change checks no plant, no balance script and no engineering
    test (ADR 0051); the library job checks it."""
    lib = _library(tmp_path)
    nothing = {"full": False, "plants": [], "processes": [], "engineering": False}
    for path in LIBRARY_ONLY:
        assert ci_scope.scope(lib, [path]) == nothing, path
    assert ci_scope.scope(lib, LIBRARY_ONLY) == nothing
    # next to a plant change, only that plant
    got = ci_scope.scope(lib, [*LIBRARY_ONLY, "processes/a-1/DESIGN.md"])
    assert got == {"full": False, "plants": ["processes/a-1"], "processes": ["a-1"], "engineering": False}


def test_what_a_plant_job_reads_still_checks_every_plant(tmp_path):
    lib = _library(tmp_path)
    for path in (
        ".github/workflows/validate.yml",  # the core pin
        "scripts/ci_scope.py",  # decides the scope
        "scripts/a_new_script.py",  # not listed: safe until a test shows no job reads it
        "schemas/notes.md",
    ):
        got = ci_scope.scope(lib, [path])
        assert got["full"] is True and len(got["plants"]) == 3, path


def test_balance_checker_checks_every_process_but_no_plant(tmp_path):
    lib = _library(tmp_path)
    for path in (
        "scripts/check_balance_scripts.py",
        "scripts/balance_known_deviations.yaml",
        "scripts/run_check_scripts.py",
    ):
        got = ci_scope.scope(lib, [path])
        assert got["full"] is False and got["plants"] == [] and got["engineering"] is False
        assert got["processes"] == ["a-1", "b-1", "no-plant", "pilot-1"], path


def _workflow():
    import yaml

    return yaml.safe_load((KIT / ".github" / "workflows" / "validate.yml").read_text())


def _job_text(job: dict) -> str:
    """The commands and arguments of a job's steps, and its environment."""
    parts = [str(job.get("env", {}))]
    for step in job["steps"]:
        parts += [step.get("run", ""), str(step.get("with", {})), str(step.get("env", {}))]
    return "\n".join(parts)


def test_tooling_is_not_read_by_a_plant_job():
    """ADR 0051: no step of the validate or balance-scripts job names a script, schema or
    package of the library tooling; they run only core's cheme, the balance checker and the
    check-script runner (ADR 0069). The engineering job installs ./python for the tests, but its
    marked modules import no tooling."""
    import ast

    workflow = _workflow()
    scripts = {p.name for p in (KIT / "scripts").iterdir() if p.is_file()}
    listed = {f"{name}.py" for name in ci_scope.TOOLING_SCRIPTS}
    assert listed <= scripts, f"TOOLING_SCRIPTS names a script that is gone: {listed - scripts}"
    assert not listed & {"ci_scope.py", "check_balance_scripts.py", "run_check_scripts.py"}
    for name in ("validate", "balance-scripts"):
        text = _job_text(workflow["jobs"][name])
        for script in listed:
            assert script not in text, (name, script)
        assert "schemas/" not in text and "./python" not in text and "cheme_as_code_lci" not in text, name
        used = set(re.findall(r"scripts/([\w.\-]+)", text))
        assert used <= {"ci_scope.py", "check_balance_scripts.py", "run_check_scripts.py"}, (name, used)
    # the balance job's checker reads its list of known deviations
    assert "balance_known_deviations.yaml" in (KIT / "scripts" / "check_balance_scripts.py").read_text()
    assert not any(rule.fullmatch("scripts/balance_known_deviations.yaml") for rule in ci_scope.TOOLING)
    # the engineering job: marked modules import nothing from scripts/ or python/
    tooling_modules = set(ci_scope.TOOLING_SCRIPTS) | {"cheme_as_code_lci"}
    for module in sorted((KIT / "tests").glob("test_*.py")):
        text = module.read_text(encoding="utf-8")
        if not ci_scope.MARKER.search(text):
            continue
        imported = set()
        for node in ast.walk(ast.parse(text)):
            if isinstance(node, ast.Import):
                imported |= {a.name.split(".")[0] for a in node.names}
            elif isinstance(node, ast.ImportFrom) and node.module:
                imported.add(node.module.split(".")[0])
        assert not imported & tooling_modules, (module.name, imported & tooling_modules)


def test_every_script_is_classified():
    """Each .py file of scripts/ is a listed tooling script, the balance checker, or ci_scope.py
    (checks every plant); a new script starts as an unlisted one that checks every plant until
    it is added to ci_scope.TOOLING_SCRIPTS here, after the test above shows no job reads it."""
    for path in sorted((KIT / "scripts").glob("*.py")):
        rel = f"scripts/{path.name}"
        tooling = any(rule.fullmatch(rel) for rule in ci_scope.TOOLING)
        balance = any(rule.fullmatch(rel) for rule in ci_scope.BALANCE)
        assert not (tooling and balance), rel
        assert tooling or balance or path.name == "ci_scope.py", (
            f"{rel} checks every plant: add it to ci_scope.TOOLING_SCRIPTS if no plant job reads it"
        )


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


def test_matrix_reserves_space_for_every_plant(monkeypatch):
    monkeypatch.setattr(ci_scope, "SLOW", {"slow": 20, "next": 6})
    plants = ["slow", "next", *(str(i) for i in range(252))]
    jobs = ci_scope.validate_matrix(plants)
    assert len(jobs) == 256
    assert [job["part"] for job in jobs[:3]] == list(ci_scope.PARTS)
    assert jobs[3:] == [{"plant": plant, "part": "all"} for plant in plants[1:]]


def test_marker_inside_a_string_does_not_count(tmp_path):
    lib = _library(tmp_path)
    (lib / "tests" / "test_scope.py").write_text("FIXTURE = 'x = pytest.mark.engineering'\n")
    assert ci_scope.scope(lib, ["tests/test_scope.py"])["engineering"] is False
    (lib / "tests" / "test_deco.py").write_text("import pytest\n\n@pytest.mark.engineering\ndef test_x():\n    pass\n")
    assert ci_scope.scope(lib, ["tests/test_deco.py"])["engineering"] is True
    (lib / "tests" / "test_mod.py").write_text("import pytest\npytestmark = [pytest.mark.engineering]\n")
    assert ci_scope.scope(lib, ["tests/test_mod.py"])["engineering"] is True


def test_library_matrix_fits_the_matrix_jobs():
    """GitHub expands at most 256 jobs from one matrix; a full run is split over validate and
    validate-2 (ADR 0072), each within the limit, together all the jobs in order."""
    jobs = ci_scope.validate_matrix(ci_scope.scope(KIT, None)["plants"])
    first, rest = ci_scope.matrix_halves(jobs)
    assert len(first) <= 256 and len(rest) <= 256, "add a matrix job to validate.yml (ADR 0072)"
    assert first + rest == jobs


def test_matrix_halves_split_after_the_limit():
    jobs = [{"plant": f"processes/p-{i}", "part": "all"} for i in range(300)]
    first, rest = ci_scope.matrix_halves(jobs)
    assert (len(first), len(rest)) == (256, 44) and first[0]["plant"] == "processes/p-0"
    assert ci_scope.matrix_halves(jobs[:10]) == (jobs[:10], [])
    with pytest.raises(SystemExit):
        ci_scope.matrix_halves(jobs * 2)


def test_workflow_second_matrix_job_runs_the_same_steps():
    """validate-2 runs validate's steps on matrix2 (one YAML anchor), and only when it has jobs."""
    jobs = yaml.safe_load((KIT / ".github" / "workflows" / "validate.yml").read_text())["jobs"]
    assert jobs["validate-2"]["steps"] == jobs["validate"]["steps"]
    assert "matrix2" in jobs["validate-2"]["strategy"]["matrix"]["include"]
    assert "matrix2" in jobs["validate-2"]["if"]
    assert jobs["discover"]["outputs"]["matrix2"]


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
