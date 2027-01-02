"""Reproduce the chemical long-tail batch and check the ranking contract."""

import sys
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import open_long_tail as tail  # noqa: E402


def test_long_tail_batch():
    coverage = tail.OPEN / "coverage"
    rows = yaml.safe_load((coverage / "long-tail.yaml").read_text())["ranked"]
    climate = yaml.safe_load((coverage / "candidates.yaml").read_text())["candidates"]
    ids = {row[0] for row in rows}
    assert len(ids) == len(rows)
    assert ids.isdisjoint(item["id"] for item in climate)
    counts = [row[1] for row in rows]
    assert counts == sorted(counts, reverse=True)

    text = (tail.OPEN / "chemicals-long-tail.yaml").read_text()
    assert text == tail.build()
    batch = yaml.safe_load(text)["activities"]
    assert 30 <= len(batch) < len(rows)
    assert [a["id"] for a in batch] == [r[0] for r in rows[: len(batch)]]
    assert all(a["data_quality"]["status"] == "screening" for a in batch)


def test_solution_and_active_mass_bases():
    acts = {a["id"]: a for a in yaml.safe_load(tail.build())["activities"]}
    acid, oxide = acts["magnesium-nitrate"]["inputs"][:2]
    assert acid["amount"] == pytest.approx(2 * 63.012 / 148.313 / 0.60, rel=1e-4)
    assert oxide["amount"] == pytest.approx(40.304 / 148.313, rel=1e-4)
    lactate, alcohol = acts["ethyl-lactate"]["inputs"][:2]
    assert lactate["amount"] == pytest.approx(90.078 / 118.132 / 0.881030121, rel=1e-4)
    assert alcohol["amount"] == pytest.approx(46.069 / 118.132, rel=1e-4)
    assert alcohol["content"]["component"] == "ETOH"
