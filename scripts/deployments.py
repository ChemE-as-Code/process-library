"""Deployment records: real plants per product or process (``deployments/<id>.yaml``, ADR 0045).

:func:`load` validates every file against ``schemas/deployments.schema.json`` and the rules the
schema cannot say, and :func:`build` turns them into the catalog's ``deployments.json``:

- every stated fact of a plant (operator, site, capacity, status, each date, ...) is listed in
  ``supports`` of at least one of its sources, so nothing stands without a citation;
- ``confidence`` may not exceed what the sources carry (:func:`ceiling`);
- each plant gets ``status_as_of`` and ``stale_after``, a year later. They are dates,
  not flags, so the build's output does not depend on the day it runs.

Imported from beside itself by ``build_catalog.py``.
"""

from __future__ import annotations

import datetime as dt
import json
from pathlib import Path
from typing import Any
from urllib.parse import urlsplit

import yaml
from jsonschema import Draft202012Validator

#: Source kinds that are a public record rather than somebody's announcement.
RECORDS = ("registry", "permit", "funding")
CONFIDENCE = ("low", "medium", "high")
#: A plant's fields that must each be supported by a source when stated.
FACTS = ("operator", "owner", "route", "licensor", "capacity", "status", "scale")
STALE_DAYS = 365


def domain(url: str) -> str:
    """The site a URL belongs to, subdomains folded: ``news.example.co.uk`` -> ``example.co.uk``."""
    labels = (urlsplit(url).hostname or "").split(".")
    second = len(labels) > 2 and len(labels[-1]) == 2 and labels[-2] in ("ac", "co", "com", "gov", "net", "org")
    return ".".join(labels[-3 if second else -2 :])


def ceiling(sources: list[dict]) -> str:
    """The highest ``confidence`` the sources allow: ``high`` with a public record, or with two
    sites of which one is press (the operator and its partners or licensor do not corroborate each
    other); ``medium`` with the operator's or licensor's own page; else ``low``."""
    independent = len({domain(s["url"]) for s in sources}) > 1 and any(s["kind"] == "press" for s in sources)
    if independent or any(s["kind"] in RECORDS for s in sources):
        return "high"
    return "medium" if any(s["kind"] in ("company", "licensor") for s in sources) else "low"


def stated(plant: dict) -> list[str]:
    """The facts a plant record states, by the names ``sources[].supports`` uses."""
    return [*(f for f in FACTS if f in plant), "site", *plant.get("dates", {})]


def status_as_of(sources: list[dict]) -> str:
    """The date the status holds as of: the newest publication among the sources that support it,
    or the retrieval date of an undated page. Re-reading an old article does not renew it."""
    dates = [s.get("published", s["retrieved"]) for s in sources if "status" in s["supports"]]
    return max(dates or [s["retrieved"] for s in sources])


def stale_after(sources: list[dict]) -> str:
    """A year after :func:`status_as_of` (a year or month counts from its first day)."""
    year, month, day = [*map(int, status_as_of(sources).split("-")), 1, 1][:3]
    return (dt.date(year, month, day) + dt.timedelta(days=STALE_DAYS)).isoformat()


def load(library: Path, schema: Path) -> tuple[list[dict], list[tuple[str, str]]]:
    """The library's deployment files, and the problems found as ``(where, message)``. A file the
    schema refuses is left out."""
    validator = Draft202012Validator(json.loads(schema.read_text(encoding="utf-8")))
    files: list[dict] = []
    problems: list[tuple[str, str]] = []
    plant_ids: dict[str, str] = {}
    for path in sorted((library / "deployments").glob("*.yaml")):
        where = f"deployments/{path.name}"
        try:
            data = yaml.safe_load(path.read_text(encoding="utf-8"))
        except (yaml.YAMLError, ValueError) as error:
            problems.append((where, f"not valid YAML: {error}"))
            continue
        errors = sorted(validator.iter_errors(data), key=lambda e: list(map(str, e.absolute_path)))
        if errors:
            problems += [(where, f"{'/'.join(map(str, e.absolute_path)) or '(root)'}: {e.message}") for e in errors]
            continue
        if data["id"] != path.stem:
            problems.append((where, f"id {data['id']!r} differs from the file name"))
        for process in data.get("processes", []):
            if not (library / "processes" / process / "process.yaml").is_file():
                problems.append((where, f"processes: unknown process {process!r}"))
        for plant in data["plants"]:
            at = f"{where} {plant['id']}"
            if plant["id"] in plant_ids:
                problems.append((at, f"plant id already used in {plant_ids[plant['id']]}"))
            plant_ids[plant["id"]] = where
            supported = {fact for source in plant["sources"] for fact in source["supports"]}
            for fact in stated(plant):
                if fact not in supported:
                    problems.append((at, f"{fact} is stated but no source supports it"))
            for source in plant["sources"]:
                if not _is_date(source["retrieved"]):
                    problems.append((at, f"retrieved {source['retrieved']!r} is not a past date"))
                    break
            else:
                if CONFIDENCE.index(plant["confidence"]) > CONFIDENCE.index(ceiling(plant["sources"])):
                    problems.append((at, f"confidence {plant['confidence']!r} is above what its sources allow ({ceiling(plant['sources'])!r})"))
        files.append(data)
    known = {f["id"]: f for f in files}
    for data in files:
        for plant in data["plants"]:
            at = f"deployments/{data['id']}.yaml {plant['id']}"
            linked = set(data.get("processes", []))
            for other in plant.get("also_processes", []):
                if other not in known or other == data["id"]:
                    problems.append((at, f"also_processes: no other file deployments/{other}.yaml"))
                else:
                    linked |= set(known[other].get("processes", []))
            for process in plant.get("same_route_as", []):
                if process not in linked:
                    problems.append((at, f"same_route_as: {process!r} is not a process of this plant's files"))
    return files, problems


def build(files: list[dict], published: set[str]) -> list[dict]:
    """The entries of ``deployments.json``. A plant recorded once is repeated, marked
    ``recorded_in``, in each file its ``also_processes`` names. ``processes`` and
    ``same_route_as`` keep only the processes in this build (a public build does not name
    unpublished ones); the plants are public facts either way."""

    def entry_plant(plant: dict) -> dict:
        usable = all(_is_date(s["retrieved"]) for s in plant["sources"])
        out = {**plant, "status_as_of": None, "stale_after": None}
        if usable:
            try:
                out |= {"status_as_of": status_as_of(plant["sources"]), "stale_after": stale_after(plant["sources"])}
            except (ValueError, OverflowError):  # an impossible publication date such as 2026-02-30
                pass
        if "same_route_as" in out:
            out["same_route_as"] = [p for p in out["same_route_as"] if p in published]
        return out

    entries = []
    for data in files:
        plants = [entry_plant(plant) for plant in data["plants"]]
        plants += [
            {**entry_plant(plant), "recorded_in": other["id"]}
            for other in files
            for plant in other["plants"]
            if data["id"] in plant.get("also_processes", [])
        ]
        by_status: dict[str, int] = {}
        for plant in plants:
            by_status[plant["status"]] = by_status.get(plant["status"], 0) + 1
        entries.append(
            {
                "id": data["id"],
                "title": data["title"],
                "processes": [p for p in data.get("processes", []) if p in published],
                "issue": data.get("issue"),
                "by_status": dict(sorted(by_status.items())),
                "plants": plants,
            }
        )
    return entries


def _is_date(text: str) -> bool:
    """A calendar date that is not in the future (a day's slack for time zones)."""
    try:
        return dt.date.fromisoformat(text) <= dt.date.today() + dt.timedelta(days=1)
    except ValueError:
        return False


def summary_line(entry: dict) -> str:
    """The "Deployment evidence" line of a process or candidate issue."""
    counts = ", ".join(f"{n} {status}" for status, n in entry["by_status"].items())
    total = len(entry["plants"])
    return f"**Deployment evidence:** {total} sourced plant record{'s' if total != 1 else ''} ({counts}) in `deployments/{entry['id']}.yaml`. A sample, not a census."
