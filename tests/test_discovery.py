"""Discovery measurement and migration invariants."""

import sys
from pathlib import Path

import pytest
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import discovery as d


def test_batch(tmp_path):
    paths = [tmp_path / f"{n}-example.md" for n in range(100, 151)]
    body = b"# Example\r\n## Sources\r\nTarget comparison\r\n"
    for path in paths:
        path.write_bytes(body)
    rows = d.measure(reversed(paths), 1)
    assert rows[-1]["carrier"] == "pending"
    assert paths[-1].read_bytes() == body
    assert paths[49].read_bytes().endswith(body)
    assert all(rows[0][key] == "unchecked" for key in d.ITEMS)
    assert rows[0]["deprecated_headings"] == "Sources -> Source register"
    path = paths[0]
    path.write_text(path.read_text().replace("target: unchecked", "target: absent")
                    .replace("comparison: unchecked", "comparison: present"))
    row = d.measure(paths, 1)[0]
    assert row["comparison"] == "present"
    assert row["target"] == "absent"


@pytest.mark.parametrize("change", [
    {"family": "materials"}, {"family": "out-of-taxonomy"}, {"family_note": "food"},
    {"issue": 43}, {"stage": "brief"}, {"gate": "accepted"}, {"reviewed": True},
    {"process_id_reserved": True}, {"process_id": "test-1"}, {"items": {}},
    {"items": dict.fromkeys(d.ITEMS, "missing")},
])
def test_invalid(tmp_path, change):
    path = tmp_path / "42-example.md"
    path.write_text("---\n" + yaml.safe_dump(d.initial(path) | change) + "---\n")
    with pytest.raises(ValueError, match=path.name):
        d.measure([path])


def test_report():
    paths = sorted((d.ROOT / "docs/discovery").glob("*.md"))
    rows = d.measure(paths)
    assert d.REPORT.read_text() == d.table(rows)
    assert all(row["carrier"] == "header" for row in rows[:250])
    assert all(row["family"] for row in rows[:250])
    assert all(not row["family"] and not row["family_note"] for row in rows[250:])
    assert not any(row[key] == "unchecked" for row in rows[:250] for key in d.ITEMS)


def test_reservation_and_duplicate(tmp_path):
    path = tmp_path / "42-example.md"
    meta = d.initial(path) | {"process_id_reserved": True, "process_id": "test-1"}
    path.write_text("---\n" + yaml.safe_dump(meta) + "---\n")
    row = d.measure([path])[0]
    assert row["reserved"] == "yes" and row["process_id"] == "test-1"
    path.write_text("---\nreviewed: true\n" + yaml.safe_dump(meta) + "---\n")
    with pytest.raises(ValueError, match="duplicate"):
        d.measure([path])


@pytest.mark.parametrize("heading, preferred", [
    ("Open questions", "Open points"), ("material balance", "Screening balance"),
    ("Mass balance", "Screening balance"), ("Product and boundary", "Boundary"),
    ("Next bounded deliverable", "Target"),
])
def test_aliases(heading, preferred):
    assert list(d.aliases(f"### {heading}\n## {preferred}")) == [f"{heading} -> {preferred}"]
