"""Every multi-output process states its allocation in lca/README.md (#1903, ADR 0070).

lca/inventory.csv mixes allocated rows (feeds, utilities, emissions, wastes) with unallocated
co-product rows and marks neither. scripts/lca_allocation_notes.py writes a section to the
lca/README.md of every process with two or more co-product rows; this test fails while one is
missing or stale (rerun the script with --write after cheme assess lca --write) or when an
inventory does not follow the rule the section states.
"""

from __future__ import annotations

import shutil
import sys
from pathlib import Path

import pytest

pytest.importorskip("yaml")

KIT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(KIT / "scripts"))

import lca_allocation_notes as notes  # noqa: E402


def test_every_multi_output_process_states_its_allocation():
    assert notes.run(KIT, write=False) == []


def test_the_issue_examples_are_covered():
    """The entries named in #1903, with the shares results.md gives."""
    for process, method, share in [
        ("methanol-1", "exergy", "94.9 %"),
        ("hydrogen-1", "exergy", "90.1 %"),
        ("mdi-1", "mass", "13.0 %"),
        ("btx-1", "mass", "0.9 %"),
    ]:
        text = (KIT / "processes" / process / "lca" / "README.md").read_text(encoding="utf-8")
        assert notes.BEGIN in text and f"**{method}**" in text and f"**{share}**" in text, process
        assert "**allocated**" in text and "**unallocated**" in text, process


def _copy(tmp_path: Path, process: str) -> Path:
    target = tmp_path / "processes" / process / "lca"
    target.mkdir(parents=True)
    for name in ("lca.yaml", "results.md", "inventory.csv", "README.md"):
        shutil.copy(KIT / "processes" / process / "lca" / name, target / name)
    return tmp_path


def test_a_stale_share_is_found_and_rewritten(tmp_path):
    lib = _copy(tmp_path, "hydrogen-1")
    readme = lib / "processes" / "hydrogen-1" / "lca" / "README.md"
    readme.write_text(readme.read_text(encoding="utf-8").replace("90.1 %", "88.0 %"), encoding="utf-8")
    assert notes.run(lib, write=False) == ["hydrogen-1: the allocation section of lca/README.md is stale"]
    assert notes.run(lib, write=True) == []
    assert notes.run(lib, write=False) == []
    assert readme.read_text(encoding="utf-8").count(notes.BEGIN) == 1


def test_an_inventory_that_disagrees_with_results_is_refused(tmp_path):
    lib = _copy(tmp_path, "hydrogen-1")
    results = lib / "processes" / "hydrogen-1" / "lca" / "results.md"
    results.write_text(results.read_text(encoding="utf-8").replace("H2 90.1%", "H2 80.0%"), encoding="utf-8")
    problems = notes.run(lib, write=True)
    assert len(problems) == 1 and "results.md 0.800" in problems[0]


def test_a_single_output_process_gets_no_section(tmp_path):
    lib = _copy(tmp_path, "acetic-acid-1")
    readme = lib / "processes" / "acetic-acid-1" / "lca" / "README.md"
    before = readme.read_text(encoding="utf-8")
    assert notes.BEGIN not in before
    assert notes.run(lib, write=True) == []
    assert readme.read_text(encoding="utf-8") == before
