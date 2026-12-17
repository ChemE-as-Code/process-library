"""Check scripts (scripts/run_check_scripts.py, ADR 0069): a script that declares itself a check
with a ``# check-script:`` comment is run, and a non-zero exit fails (#1878)."""

from __future__ import annotations

import json
import sys
import textwrap
from pathlib import Path

import yaml

KIT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(KIT / "scripts"))

import check_balance_scripts as cbs  # noqa: E402
import run_check_scripts as rcs  # noqa: E402

# `cheme run SCRIPT` stand-in: runs the script with this interpreter in the working directory
FAKE_CHEME = textwrap.dedent(
    """
    import runpy, sys
    assert sys.argv[1] == "run", sys.argv
    sys.argv = sys.argv[2:]
    sys.path.insert(0, __import__("os").path.dirname(sys.argv[0]))
    runpy.run_path(sys.argv[0], run_name="__main__")
    """
)


def test_marker_is_a_comment_of_its_own_line():
    assert rcs.check_marker("# check-script: DESIGN.md D-013\nprint(1)\n") == "DESIGN.md D-013"
    assert rcs.check_marker('"""Doc."""\n\n#check-script:   D-1  \nx = 1\n') == "D-1"
    assert rcs.check_marker("# check-script:\nx = 1\n") == ""  # declared, names nothing: an error
    # the same words in a docstring, a string, after code or indented do not declare a check
    assert rcs.check_marker('"""\n# check-script: D-1\n"""\n') is None
    assert rcs.check_marker('x = "# check-script: D-1"\n') is None
    assert rcs.check_marker("x = 1  # check-script: D-1\n") is None
    assert rcs.check_marker("if True:\n    # check-script: D-1\n    x = 1\n") is None
    assert rcs.check_marker("# a check script: D-1\n") is None


def test_a_declared_script_that_no_longer_tokenizes_stays_declared():
    """A syntax error after the marker must not make the script drop out of the checks unseen."""
    for broken in ("x = (1,\n", 's = """abc\n', "s = 'abc\n", "if x:\n    a = 1\n  b = 2\n", "def f(:\n"):
        assert rcs.check_marker("# check-script: D-1\n" + broken) == "D-1", broken
    assert rcs.check_marker("x = (1,\n# check-script: D-1\n") == "D-1"  # marker after the error
    assert rcs.check_marker("x = (1,\n") is None
    assert rcs.check_marker("\ufeff# check-script: D-1\nx = 1\n") == "D-1"  # a UTF-8 BOM


def test_a_declared_script_with_a_syntax_error_fails(tmp_path):
    folder = tmp_path / "processes" / "p-1"
    (folder / "scripts").mkdir(parents=True)
    (folder / "scripts" / "chk.py").write_text("# check-script: DESIGN.md D-1\nx = compute(\nprint(x)\n")
    fake = tmp_path / "fake_cheme.py"
    fake.write_text(FAKE_CHEME)
    js = tmp_path / "checks.json"
    code = rcs.main(["--library", str(tmp_path), "--cheme", f'"{sys.executable}" "{fake}"', "--json", str(js)])
    assert code == 1
    (result,) = json.loads(js.read_text())
    assert result["script"] == "scripts/chk.py" and result["status"] == "error"


def test_contract_is_followed_by_code_not_by_prose():
    """#1878: the balance-output contract was detected by a plain substring, so a docstring that
    named the variable pulled a script into it."""
    assert cbs.follows_contract('import os\nout = os.environ.get("BALANCE_OUTPUT")\n')
    assert cbs.follows_contract('ENV = "BALANCE_OUTPUT"\n')
    assert not cbs.follows_contract('"""It writes no BALANCE_OUTPUT file."""\nprint(1)\n')
    assert not cbs.follows_contract("# BALANCE_OUTPUT is not set here\nprint(1)\n")
    assert not cbs.follows_contract('def f():\n    """BALANCE_OUTPUT."""\n    return 1\n')
    assert not cbs.follows_contract("print(1)\n")


def test_every_balance_script_of_the_library_still_follows_the_contract():
    """The code-based detection drops no script the substring test found (171 in December 2026)."""
    lost = []
    for path in sorted((KIT / "processes").glob("*/scripts/**/*.py")):
        text = path.read_text(encoding="utf-8")
        if cbs.ENV in text and not cbs.follows_contract(text):
            lost.append(str(path.relative_to(KIT)))
    assert not lost, lost


def _library(tmp_path: Path) -> Path:
    folder = tmp_path / "processes" / "p-1"
    (folder / "scripts" / "sub").mkdir(parents=True)
    (folder / "process").mkdir()
    flowsheet = {
        "streams": [
            {
                "id": "S1",
                "state": {
                    "design": {
                        "flow": {"value": 1.0, "provenance": "assumed", "source": "scripts/cited.py: S1"}
                    }
                },
            }
        ]
    }
    (folder / "process" / "flowsheet.yaml").write_text(yaml.safe_dump(flowsheet))
    s = folder / "scripts"
    (s / "common.py").write_text("VALUE = 2\n")  # a helper, not declared
    (s / "good.py").write_text(
        '# check-script: DESIGN.md D-001\n"""A check."""\nimport os\nfrom common import VALUE\n'
        'assert "BALANCE_OUTPUT" not in os.environ\nprint("Rmin", VALUE)\n'
    )
    (s / "sub" / "deep.py").write_text("# check-script: DESIGN.md D-002\nprint('ok')\n")
    (s / "broken.py").write_text("# check-script: DESIGN.md D-003\nraise SystemExit(3)\n")
    (s / "unnamed.py").write_text("# check-script:\nprint('ok')\n")
    (s / "cited.py").write_text("# check-script: DESIGN.md D-004\nprint('ok')\n")
    (s / "mentions.py").write_text('"""Not a # check-script: D-9 script."""\nraise SystemExit(1)\n')
    return tmp_path


def test_runner_reports_each_script(tmp_path, monkeypatch):
    lib = _library(tmp_path)
    fake = tmp_path / "fake_cheme.py"
    fake.write_text(FAKE_CHEME)
    monkeypatch.setenv("BALANCE_OUTPUT", str(tmp_path / "never.json"))
    md, js = tmp_path / "checks.md", tmp_path / "checks.json"
    code = rcs.main(
        ["--library", str(lib), "--cheme", f'"{sys.executable}" "{fake}"', "--markdown", str(md), "--json", str(js)]
    )
    assert code == 1
    got = {r["script"]: r for r in json.loads(js.read_text())}
    assert set(got) == {
        "scripts/good.py",
        "scripts/sub/deep.py",
        "scripts/broken.py",
        "scripts/unnamed.py",
        "scripts/cited.py",
    }
    assert got["scripts/good.py"]["status"] == "ok" and got["scripts/good.py"]["published"] == "DESIGN.md D-001"
    assert got["scripts/sub/deep.py"]["status"] == "ok"
    assert got["scripts/broken.py"]["status"] == "error" and got["scripts/broken.py"]["exit_code"] == 3
    assert got["scripts/unnamed.py"]["status"] == "error" and got["scripts/unnamed.py"]["exit_code"] is None
    assert got["scripts/cited.py"]["status"] == "cited" and got["scripts/cited.py"]["exit_code"] is None
    assert not (tmp_path / "never.json").exists()
    table = md.read_text()
    assert "| p-1 | `scripts/broken.py` | error |" in table and "Failing:" in table
    # one process with only passing checks passes
    for name in ("broken.py", "unnamed.py", "cited.py"):
        (lib / "processes" / "p-1" / "scripts" / name).unlink()
    assert rcs.main(["--library", str(lib), "--cheme", f'"{sys.executable}" "{fake}"']) == 0


def test_list_runs_nothing(tmp_path, capsys):
    lib = _library(tmp_path)
    assert rcs.main(["--library", str(lib), "--list", "--cheme", "no-such-cheme"]) == 0
    assert "5 check scripts declared" in capsys.readouterr().out


def test_ci_runs_the_check_scripts_of_the_touched_processes():
    """The balance-scripts job runs the declared check scripts with its props install, on the
    processes discover selects (all on a full check), and even when the balance check failed."""
    jobs = yaml.safe_load((KIT / ".github" / "workflows" / "validate.yml").read_text())["jobs"]
    steps = jobs["balance-scripts"]["steps"]
    install = next(s["run"] for s in steps if "uv tool install" in str(s.get("run", "")))
    assert "props" in install
    step = next(s for s in steps if "run_check_scripts.py" in str(s.get("run", "")))
    assert "--process" in step["run"] and "$FULL" in step["run"]
    assert step["env"]["PROCESSES"] == "${{ needs.discover.outputs.processes }}"
    assert "cancelled()" in str(step.get("if", ""))
    assert steps.index(step) > steps.index(next(s for s in steps if "check_balance_scripts.py" in str(s.get("run", ""))))
