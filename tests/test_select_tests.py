"""The library tests run in parallel shards, and a pull request that changes only process folders
runs every module except the other processes' own (scripts/select_tests.py, ADR 0071)."""

from __future__ import annotations

import sys
from pathlib import Path

KIT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(KIT / "scripts"))

import select_tests  # noqa: E402


def _library(root: Path) -> Path:
    for pid in ("a-1", "b-1", "c-2"):
        (root / "processes" / pid).mkdir(parents=True)
    (root / "tests").mkdir()
    for name, size in (("test_a_1", 300), ("test_b_1", 200), ("test_c_2", 100),
                       ("test_registry", 400), ("test_build_lci", 50)):
        (root / "tests" / f"{name}.py").write_text("#" * size)
    (root / "tests" / "conftest.py").write_text("")
    return root


def _names(paths):
    return sorted(p.stem for p in paths)


def test_without_a_change_list_every_module_runs(tmp_path):
    lib = _library(tmp_path)
    assert _names(select_tests.select(lib, None)) == [
        "test_a_1", "test_b_1", "test_build_lci", "test_c_2", "test_registry"]


def test_a_process_change_runs_its_module_and_the_library_modules(tmp_path):
    lib = _library(tmp_path)
    got = select_tests.select(lib, ["processes/a-1/process/flowsheet.yaml", "docs/index.md"])
    assert _names(got) == ["test_a_1", "test_build_lci", "test_registry"]
    # a process module that names a changed process (its feed supplier) runs too
    (lib / "tests" / "test_c_2.py").write_text('FEED = "processes/a-1"  # not a-10\n')
    got = select_tests.select(lib, ["processes/a-1/process/flowsheet.yaml"])
    assert _names(got) == ["test_a_1", "test_build_lci", "test_c_2", "test_registry"]
    (lib / "tests" / "test_c_2.py").write_text('FEED = "a-10"\n')  # another process, not a-1
    assert "test_c_2" not in _names(select_tests.select(lib, ["processes/a-1/x.yaml"]))
    # a process's own test module changed: that module runs too
    got = select_tests.select(lib, ["tests/test_c_2.py", "processes/b-1/README.md"])
    assert _names(got) == ["test_b_1", "test_build_lci", "test_c_2", "test_registry"]


def test_any_other_change_runs_every_module(tmp_path):
    lib = _library(tmp_path)
    every = select_tests.select(lib, None)
    for other in ("chemicals/chemicals.yaml", "coverage.yaml", "lci/mappings.yaml",
                  "scripts/build_lci.py", "tests/conftest.py", "tests/test_registry.py",
                  ".github/workflows/validate.yml", "schemas/process.schema.json"):
        assert select_tests.select(lib, ["processes/a-1/process.yaml", other]) == every, other


def test_documentation_alone_runs_only_the_library_modules(tmp_path):
    lib = _library(tmp_path)
    assert _names(select_tests.select(lib, ["README.md", "docs/coverage.md"])) == [
        "test_build_lci", "test_registry"]


def test_shards_cover_every_module_once_and_balance_by_size(tmp_path):
    lib = _library(tmp_path)
    every = select_tests.select(lib, None)
    shards = [select_tests.shard(every, i, 2) for i in (1, 2)]
    assert sorted(p for s in shards for p in s) == sorted(every)
    sizes = [sum(p.stat().st_size for p in s) for s in shards]
    assert max(sizes) - min(sizes) <= 400, sizes
    # more shards than modules: the extra shards are empty
    assert select_tests.shard(every, 9, 9) == []


def test_the_workflow_runs_the_shards():
    import yaml

    jobs = yaml.safe_load((KIT / ".github" / "workflows" / "validate.yml").read_text())["jobs"]
    tests = jobs["library-tests"]
    assert tests["strategy"]["matrix"]["shard"] == [1, 2, 3, 4]
    text = "\n".join(step.get("run", "") for step in tests["steps"])
    assert "select_tests.py" in text and "--shards 4" in text and '-m "not engineering"' in text
    # the build job runs no tests any more
    assert "pytest" not in "\n".join(step.get("run", "") for step in jobs["library"]["steps"])
