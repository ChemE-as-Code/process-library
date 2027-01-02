"""The phase-2 gate on a standalone discovery brief (ADR 0085)."""

import json
import subprocess
import sys
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import brief
import discovery

BODY = "# Synthetic brief\r\n\r\nOne tonne of product. gate: accepted\n---\nRoute é\n".encode()


@pytest.fixture
def case(tmp_path):
    path = tmp_path / "42-example.md"
    meta = discovery.initial(path) | {"author": "Alice", "items": dict.fromkeys(brief.ITEMS, "present")}
    path.write_bytes(f"---\n{yaml.safe_dump(meta, sort_keys=False)}---\n".encode() + BODY)
    findings = {
        "agent": "Bob",
        "items": {k: {"state": "present", "evidence": f"{t} stated"} for k, t in brief.ITEMS.items()},
        "consistency": {"confirmed": True, "evidence": "Same basis throughout"},
        "sources": {"confirmed": True, "evidence": "No source claims"},
        "open": [],
        "deferred": ["HAZOP"],
    }
    return path, findings


def header(path):
    return brief.split_standalone(path.read_bytes())[0]


def edit(path, **fields):
    meta, body = brief.split_standalone(path.read_bytes())
    path.write_bytes(f"---\n{yaml.safe_dump(meta | fields, sort_keys=False)}---\n".encode() + body)


def test_accept(case):
    path, data = case
    before = header(path)
    assert brief.evaluate_standalone(path) == (brief.NO, "standalone, no record")
    brief.evaluate_standalone(path, data)
    message = brief.evaluate_standalone(path)[0]
    assert message == (
        "Design brief accepted by agent Bob against the phase-2 checklist. Not a design review."
    )
    meta, body = brief.split_standalone(path.read_bytes())
    assert body == BODY
    assert meta["acceptance"]["findings"] == data
    assert meta["acceptance"]["brief"] == {"document": path.name, "issue": 42, "author": "Alice"}
    assert {k: v for k, v in meta.items() if k != "acceptance"} == before | {"gate": "accepted"}
    assert meta["reviewed"] is False
    assert list(path.parent.iterdir()) == [path]  # one carrier, no file beside the brief
    assert discovery.measure([path])[0]["carrier"] == "header"


@pytest.mark.parametrize("gap", ["open", "absent", "consistency", "sources"])
def test_hold(case, gap):
    path, data = case
    brief.evaluate_standalone(path, data)
    if gap == "open":
        data["open"] = ["Capacity needs a decision"]
    elif gap == "absent":
        data["items"]["target"]["state"] = "absent"
        edit(path, items=header(path)["items"] | {"target": "absent"})
    else:
        data[gap]["confirmed"] = False
    brief.evaluate_standalone(path, data)
    message, detail = brief.evaluate_standalone(path)
    assert message == brief.NO and header(path)["gate"] == "unaccepted"
    assert {"open": "Capacity needs", "absent": "target absent"}.get(gap, f"{gap} unconfirmed") in detail


def test_independent_reassessment_replaces_only_the_record_and_gate(case):
    path, data = case
    brief.evaluate_standalone(path, data | {"agent": "Carol", "open": ["Source missing"]})
    held = header(path)
    assert held["gate"] == "unaccepted"
    brief.evaluate_standalone(path, data)
    current, body = brief.split_standalone(path.read_bytes())
    assert body == BODY
    assert current == held | {
        "gate": "accepted",
        "acceptance": held["acceptance"] | {"findings": data},
    }
    assert brief.evaluate_standalone(path)[0] != brief.NO


def test_body_edit_invalidates_and_header_edit_does_not(case):
    path, data = case
    brief.evaluate_standalone(path, data)
    edit(path, process_id_reserved=True, process_id="example-1")
    assert brief.evaluate_standalone(path)[0] != brief.NO
    path.write_bytes(path.read_bytes() + b"\n")
    with pytest.raises(ValueError, match="brief changed"):
        brief.evaluate_standalone(path)
    with pytest.raises(ValueError, match="brief changed"):
        discovery.measure([path])


@pytest.mark.parametrize("fields, error", [
    ({"author": "Carol"}, "identity"), ({"issue": 43}, "issue mismatch"),
    ({"gate": "unaccepted"}, "header disagrees"), ({"acceptance": None}, "without a record"),
    ({"items": dict.fromkeys(brief.ITEMS, "unchecked")}, "header disagrees"),
])
def test_header_must_agree_with_record(case, fields, error):
    path, data = case
    brief.evaluate_standalone(path, data)
    edit(path, **fields)
    with pytest.raises(ValueError, match=error):
        brief.evaluate_standalone(path)


def test_rejected_findings_leave_the_brief(case):
    path, data = case
    before = path.read_bytes()
    with pytest.raises(ValueError, match="independent"):
        brief.evaluate_standalone(path, data | {"agent": "ALICE"})
    edit(path, author=None)
    with pytest.raises(ValueError, match="author"):
        brief.evaluate_standalone(path, data)
    edit(path, author="Alice")
    assert header(path) == yaml.safe_load(before.split(b"---\n")[1])


def test_command_line(case, tmp_path):
    path, data = case
    findings = tmp_path / "findings.json"
    findings.write_text(json.dumps(data))

    def run(*args):
        return subprocess.run([sys.executable, ROOT / "scripts/brief.py", *args], capture_output=True, text=True)

    assert run("check", path).returncode == 1
    assert run("write", path, findings).returncode == 0
    result = run("check", path)
    assert result.returncode == 0 and "accepted by agent Bob" in result.stdout


def test_library_records_are_current():
    for path in sorted((ROOT / "docs/discovery").glob("*.md")):
        if path.read_bytes().startswith(b"---\n") and "acceptance" in header(path):
            brief.evaluate_standalone(path)


def test_finished_batches_have_records():
    paths = list((ROOT / "docs/discovery").glob("*.md"))
    assert (ROOT / "docs/discovery" / discovery.RECORDED_THROUGH) in paths
    assert discovery.unrecorded(paths) == []


def test_missing_record_is_detected(case, monkeypatch):
    path, data = case
    later = path.with_name("43-later.md")
    later.write_bytes(path.read_bytes().replace(b"issue: 42", b"issue: 43"))
    monkeypatch.setattr(discovery, "RECORDED_THROUGH", path.name)
    assert discovery.unrecorded([later, path]) == [path.name]  # header but no record
    brief.evaluate_standalone(path, data)
    assert discovery.unrecorded([later, path]) == []
    assert discovery.gates([path, later]) == (
        {"accepted": [path.name], "held": [], "no record": [later.name]}, {})
    _, body = brief.split_standalone(path.read_bytes())
    path.write_bytes(body.replace(b"---\n", b""))  # header and record gone
    assert discovery.unrecorded([path]) == [path.name]


def test_hold_reasons_are_counted(case):
    path, data = case
    data["open"] = ["Capacity needs a decision"]
    data["sources"]["confirmed"] = False
    brief.evaluate_standalone(path, data)
    assert discovery.gates([path]) == (
        {"accepted": [], "held": [path.name], "no record": []},
        {"open entry": 1, "sources unconfirmed": 1})
