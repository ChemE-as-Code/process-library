"""Synthetic briefs only. No library process acquires a gate."""

import json
import re
import shutil
import sys
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import brief
import build_catalog


@pytest.fixture
def case(tmp_path):
    library = tmp_path / "library"
    shutil.copytree(ROOT / "tests/fixtures/library", library)
    folder = library / "processes/fixture-electrolysis"
    path = folder / "process.yaml"
    path.write_text(path.read_text() + "\nbrief: {issue: 42, author: Alice}\n")
    (folder / "DESIGN.md").write_text("# Proposed design basis\nSynthetic scope")
    findings = {
        "agent": "Bob",
        "open": [],
        "deferred": ["HAZOP"],
        "consistency": {"confirmed": True, "evidence": "Same basis throughout"},
        "sources": {"confirmed": True, "evidence": "No source claims"},
        "items": {
            k: {"state": "present", "evidence": title + " in scope paragraph"}
            for k, title in brief.ITEMS.items()
        },
    }
    return folder, yaml.safe_load(path.read_text()), findings


def test_catalog_revocation(case, tmp_path):
    folder, manifest, data = case
    before = (folder / "process.yaml").read_bytes()
    assert brief.evaluate(folder, manifest, data)[1] == "free-form"
    assert (folder / "process.yaml").read_bytes() == before
    assert json.loads((folder / brief.RECORD).read_text())["findings"] == data
    for stale in (False, True):
        out = tmp_path / str(stale)
        report = build_catalog.build(folder.parents[1], out, None, commit="fixture", public=True)
        assert not report.errors
        message = json.loads((out / "catalog.json").read_text())["processes"][0]["brief"]
        assert message == json.loads((out / "processes/fixture-electrolysis.json").read_text())["brief"]
        assert message == (
            brief.NO
            if stale
            else "Design brief accepted by agent Bob against the phase-2 checklist. Not a design review."
        )
        (folder / "DESIGN.md").write_text("Changed capacity")


def test_invalid(case):
    folder, manifest, data = case
    for invalid in ({"agent": "ALICE"}, dict(data, agent="alice"), dict(data, sources=" ")):
        with pytest.raises(ValueError):
            brief.evaluate(folder, manifest, invalid)
    data["items"]["route"]["evidence"] = ""
    with pytest.raises(ValueError):
        brief.evaluate(folder, manifest, data)
    assert not (folder / brief.RECORD).exists()


@pytest.mark.parametrize("gap", ["absent", "unchecked", "licence", "consistency", "sources"])
def test_open(case, gap):
    folder, manifest, data = case
    if gap in ("consistency", "sources"):
        data[gap]["confirmed"] = False
    elif gap == "licence":
        data["open"].append(gap)
    else:
        data["items"]["feeds"]["state"] = gap
    brief.evaluate(folder, manifest, data)
    message, detail = brief.evaluate(folder, manifest)
    assert message == brief.NO and gap in detail


def filled_template():
    template = (ROOT / "templates/process/DESIGN.md").read_text()
    assert brief.inspect_design(template)[1] == list(brief.ITEMS)
    template = template.replace("null", "42").replace(": unchecked", ": present")
    return re.sub(r"<!-- .*? -->", "Synthetic statement", template)


def test_stale_template_reports_current_gaps(case, monkeypatch, capsys):
    folder, manifest, data = case
    path = folder / "DESIGN.md"
    path.write_text(filled_template())
    brief.evaluate(folder, manifest, data)
    assert brief.label(folder, manifest) != brief.NO
    edited = path.read_text().replace("## Route", "## Other").replace("feeds: present", "feeds: unchecked")
    path.write_text(edited)
    assert brief.label(folder, manifest) == brief.NO
    monkeypatch.setattr(sys, "argv", ["brief.py", "check", str(folder)])
    assert brief.main() == 1
    output = capsys.readouterr().out
    assert "brief changed or record invalid" in output
    assert "missing sections route" in output
    assert "feeds unchecked" in output


def test_template(case):
    folder, manifest, data = case
    path = folder / "DESIGN.md"
    template = filled_template()
    path.write_text(template.replace("## Route", "## Other"))
    assert "missing sections route" in brief.evaluate(folder, manifest, data)[1]
    path.write_text(template)
    brief.evaluate(folder, manifest, data)
    assert "gate: accepted" in path.read_text()
    assert brief.label(folder, manifest) != brief.NO
    data["open"] = ["Capacity needs a decision"]
    brief.evaluate(folder, manifest, data)
    assert "gate: unaccepted" in path.read_text()
    assert brief.label(folder, manifest) == brief.NO
