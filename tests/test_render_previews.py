"""Preview rendering: parallel runs and the cache (a fake cheme records its calls)."""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

KIT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(KIT / "scripts"))

import render_previews  # noqa: E402

LIBRARY = KIT / "tests" / "fixtures" / "library"
#: Stands in for cheme: records the render calls, writes the SVG.
FAKE_CLI = """
import json, os, sys
from pathlib import Path
if sys.argv[1:] == ["--version"]:
    print(os.environ.get("FAKE_CHEME_VERSION", "cheme-as-code 0.0.0"))
    sys.exit(0)
with open(os.environ["FAKE_CHEME_LOG"], "a") as log:
    log.write(json.dumps([os.getcwd(), *sys.argv[1:]]) + "\\n")
Path(sys.argv[sys.argv.index("-o") + 1]).write_text("<svg/>")
"""


def _git(repo: Path, *args: str) -> None:
    subprocess.run(["git", "-C", str(repo), "-c", "user.email=t@e", "-c", "user.name=t", *args], check=True, capture_output=True)


@pytest.fixture
def repo(tmp_path: Path) -> Path:
    copy = tmp_path / "library"
    shutil.copytree(LIBRARY, copy)
    shutil.copy(copy / "processes" / "fixture-electrolysis" / "plant.yaml", copy / "processes" / "fixture-ammonia" / "plant.yaml")
    _git(copy, "init", "-q", "-b", "main")
    _git(copy, "add", "-A")
    _git(copy, "commit", "-qm", "library")
    return copy


def _run(repo: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys, *extra: str) -> tuple[list[str], dict[str, str]]:
    """The processes rendered (by folder), and each process's report line."""
    fake = tmp_path / "fake_cheme.py"
    fake.write_text(FAKE_CLI)
    log = tmp_path / "calls.jsonl"
    log.unlink(missing_ok=True)
    monkeypatch.setenv("FAKE_CHEME_LOG", str(log))
    capsys.readouterr()
    assert render_previews.main(["--library", str(repo), "--out", str(tmp_path / "previews"), "--cli", f"{sys.executable} {fake}".replace(chr(92), "/"), *extra]) == 0
    calls = [json.loads(line) for line in log.read_text().splitlines()] if log.is_file() else []
    lines = [line.split(": ", 1) for line in capsys.readouterr().out.splitlines()]
    return sorted({Path(call[0]).name for call in calls}), {line[0]: line[1] for line in lines}


BOTH = ["fixture-ammonia", "fixture-electrolysis"]


def test_jobs_render_every_process(repo: Path, tmp_path: Path, monkeypatch, capsys) -> None:
    rendered, report = _run(repo, tmp_path, monkeypatch, capsys, "--jobs", "4")
    assert rendered == BOTH and set(report) == set(BOTH)
    for pid in BOTH:
        assert (tmp_path / "previews" / pid / "render.json").is_file()


def test_cache_renders_only_changed_folders_also_in_a_shallow_clone(repo: Path, tmp_path: Path, monkeypatch, capsys) -> None:
    cache = ("--cache", str(tmp_path / "cache"))
    assert _run(repo, tmp_path, monkeypatch, capsys, *cache)[0] == BOTH
    rendered, report = _run(repo, tmp_path, monkeypatch, capsys, *cache)
    assert rendered == [] and report == {pid: "cached" for pid in BOTH}
    assert (tmp_path / "previews" / "fixture-ammonia" / "render.json").is_file()
    plant = repo / "processes" / "fixture-electrolysis" / "plant.yaml"
    plant.write_text(plant.read_text() + "\n# changed\n")
    _git(repo, "commit", "-qam", "change electrolysis")
    clone = tmp_path / "shallow"
    subprocess.run(["git", "clone", "-q", "--depth", "1", f"file://{repo}", str(clone)], check=True, capture_output=True)
    rendered, report = _run(clone, tmp_path, monkeypatch, capsys, *cache)
    assert rendered == ["fixture-electrolysis"] and report["fixture-ammonia"] == "cached"


def test_cache_misses_when_the_tool_version_changes(repo: Path, tmp_path: Path, monkeypatch, capsys) -> None:
    cache = ("--cache", str(tmp_path / "cache"))
    _run(repo, tmp_path, monkeypatch, capsys, *cache)
    monkeypatch.setenv("FAKE_CHEME_VERSION", "cheme-as-code 0.0.1")
    assert _run(repo, tmp_path, monkeypatch, capsys, *cache)[0] == BOTH
