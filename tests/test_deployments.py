"""Deployment records (``deployments/<id>.yaml``, ADR 0045): the library's files pass, and the
rules refuse a fact without a source and a confidence the sources do not carry."""

from __future__ import annotations

import copy
import sys
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(KIT / "scripts"))
import deployments as dp  # noqa: E402

SCHEMA = KIT / "schemas" / "deployments.schema.json"

PLANT = {
    "id": "example-co-rotterdam",
    "operator": "Example Co",
    "site": {"name": "Rotterdam", "country": "NL"},
    "route": "alkaline water electrolysis",
    "status": "operating",
    "dates": {"startup": "2024-05"},
    "scale": "demonstration",
    "confidence": "medium",
    "sources": [{"url": "https://example.com/news", "kind": "company", "retrieved": "2026-12-08", "supports": ["operator", "site", "route", "status", "scale", "startup"]}],
}


def _library(tmp_path: Path, plant: dict, name: str = "hydrogen", **fields) -> Path:
    (tmp_path / "deployments").mkdir(exist_ok=True)
    data = {"schema": "cheme-as-code/deployments/v1", "id": name, "title": name, "issue": 1, "plants": [plant], **fields}
    (tmp_path / "deployments" / f"{name}.yaml").write_text(yaml.safe_dump(data), encoding="utf-8")
    return tmp_path


def _messages(library: Path) -> list[str]:
    return [message for _, message in dp.load(library, SCHEMA)[1]]


def test_the_library_records_pass() -> None:
    files, problems = dp.load(KIT, SCHEMA)
    assert problems == []
    assert len(files) >= 10


def test_a_complete_record_passes(tmp_path: Path) -> None:
    assert _messages(_library(tmp_path, PLANT)) == []


@pytest.mark.parametrize("fact", ["operator", "site", "status", "scale", "startup"])
def test_a_stated_fact_needs_a_source(tmp_path: Path, fact: str) -> None:
    plant = copy.deepcopy(PLANT)
    plant["sources"][0]["supports"].remove(fact)
    assert _messages(_library(tmp_path, plant)) == [f"{fact} is stated but no source supports it"]


def test_confidence_is_capped_by_the_sources(tmp_path: Path) -> None:
    plant = copy.deepcopy(PLANT)
    plant["confidence"] = "high"
    assert "above what its sources allow ('medium')" in _messages(_library(tmp_path, plant))[0]
    plant["sources"][0]["kind"] = "press"
    plant["confidence"] = "medium"
    assert "('low')" in _messages(_library(tmp_path, plant))[0]


def test_an_independent_second_site_or_a_record_allows_high() -> None:
    source = PLANT["sources"][0]
    press = {**source, "kind": "press"}
    assert dp.ceiling([source, {**press, "url": "https://other.org/a"}]) == "high"
    assert dp.ceiling([source, {**press, "url": "https://news.example.com/b"}]) == "medium"
    assert dp.ceiling([source, {**source, "url": "https://partner.org/a", "kind": "licensor"}]) == "medium"
    assert dp.ceiling([{**source, "kind": "funding"}]) == "high"


@pytest.mark.parametrize(
    ("fields", "expected"),
    [({"processes": ["nope-1"]}, "unknown process 'nope-1'"), ({"id": "other"}, "differs from the file name")],
)
def test_file_references_are_checked(tmp_path: Path, fields: dict, expected: str) -> None:
    assert expected in _messages(_library(tmp_path, PLANT, **fields))[0]


def test_plant_ids_are_unique_across_files(tmp_path: Path) -> None:
    _library(tmp_path, PLANT)
    assert "plant id already used" in _messages(_library(tmp_path, PLANT, name="ammonia"))[0]


def test_same_route_names_a_process_of_the_plants_files(tmp_path: Path) -> None:
    plant = {**PLANT, "same_route_as": ["hydrogen-1"]}
    assert "'hydrogen-1' is not a process of this plant's files" in _messages(_library(tmp_path, plant))[0]


def test_a_shared_plant_is_recorded_once_and_listed_in_both(tmp_path: Path) -> None:
    _library(tmp_path, {**PLANT, "also_processes": ["ammonia"]})
    other = copy.deepcopy(PLANT)
    other["id"] = "other-plant"
    files, problems = dp.load(_library(tmp_path, other, name="ammonia"), SCHEMA)
    assert problems == []
    ammonia, hydrogen = dp.build(files, set())
    assert [(p["id"], p.get("recorded_in")) for p in ammonia["plants"]] == [("other-plant", None), (PLANT["id"], "hydrogen")]
    assert [p["id"] for p in hydrogen["plants"]] == [PLANT["id"]]


def test_staleness_counts_from_the_publication_not_the_retrieval() -> None:
    old = {**PLANT["sources"][0], "published": "2021-07"}
    assert dp.status_as_of([old]) == "2021-07"
    assert dp.stale_after([old]) == "2022-07-01"


@pytest.mark.parametrize(("field", "value"), [("url", "https://"), ("url", "https://[abc"), ("retrieved", "9999-12-31")])
def test_bad_sources_are_reported_not_raised(tmp_path: Path, field: str, value: str) -> None:
    plant = copy.deepcopy(PLANT)
    plant["sources"][0][field] = value
    library = _library(tmp_path, plant)
    assert _messages(library)
    dp.build(dp.load(library, SCHEMA)[0], set())


def test_build_counts_and_dates_and_hides_unpublished_processes(tmp_path: Path) -> None:
    files, _ = dp.load(_library(tmp_path, PLANT), SCHEMA)
    files[0]["processes"] = ["shown-1", "hidden-1"]
    (entry,) = dp.build(files, {"shown-1"})
    assert entry["processes"] == ["shown-1"]
    assert entry["by_status"] == {"operating": 1}
    assert entry["plants"][0]["stale_after"] == "2027-12-08"
    assert dp.summary_line(entry).startswith("**Deployment evidence:** 1 sourced plant record (1 operating)")
