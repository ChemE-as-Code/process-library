"""The region hierarchy of the Atlas LCI database (``lci/regions.yaml``, ADR 0059).

One tree: a country (ISO 3166-1 alpha-2) -> its region(s) -> ``GLO``. Every regional fallback
resolves through it: an Atlas input's market (``markets.choose``), an open background activity
that follows the site, and a background activity that follows the site (in the installer, which
reads the tree from the workbook's ``atlas regions``). docs/regionalisation.md, section 4.

- :func:`load` reads and checks the file: its schema, every country in one region only, every
  region but ``GLO`` with a known parent, no cycle;
- :meth:`Hierarchy.chain` is the path a link walks: the location, its parents, ``GLO``;
- :func:`resolve` picks the first region of the chain (then :data:`LAST_REGION`) that has a
  target, and says why when it is not the location asked for. ``cheme_as_code_lci.install``
  holds the same rule for the installer (the MIT package does not import the library's scripts);
  ``tests/test_regions.py`` checks that the two agree.

Every script imports it from beside itself (``scripts/`` is on ``sys.path`` when one runs).
"""

from __future__ import annotations

import functools
import json
from collections.abc import Iterable
from dataclasses import dataclass
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator

SCHEMA = "cheme-as-code/regions/v1"
TOP = "GLO"
#: Tried after the chain, as before the hierarchy (#1752): the library's first markets are
#: European, so a consumer whose chain finds none still takes the RER market, flagged.
LAST_REGION = "RER"
_KIT = Path(__file__).resolve().parents[1]


@dataclass(frozen=True)
class Hierarchy:
    #: region or country -> its parent (GLO has none)
    parents: dict[str, str]
    #: region code -> name
    names: dict[str, str]
    source: dict

    def parent(self, code: str) -> str | None:
        """The parent of *code*: its region; a subdivision (``CA-BC``) its country; GLO none."""
        if code in self.parents:
            return self.parents[code]
        if "-" in code:
            return code.split("-", 1)[0]
        return None

    def chain(self, location: str | None) -> list[str]:
        """The location, its parents up the tree, and ``GLO``: ``FR -> EU -> RER -> GLO``. A code
        the tree does not know (``RoW``, a typo) goes straight to ``GLO``; no location is ``[GLO]``."""
        found: list[str] = []
        code = location
        while code and code not in found:
            found.append(code)
            code = self.parent(code)
        if TOP not in found:
            found.append(TOP)
        return found

    def regions(self) -> set[str]:
        return set(self.names)

    def known(self, code: str) -> bool:
        return code in self.parents or code == TOP

    def to_json(self) -> str:
        """The tree as the workbook's ``atlas regions`` (code -> parent), for the installer."""
        return json.dumps(dict(sorted(self.parents.items())), separators=(",", ":"))


def resolve(available: Iterable[str], location: str | None, hierarchy: Hierarchy, anywhere: str | None = None, last: str | None = LAST_REGION) -> tuple[str | None, str | None]:
    """The region of the target a link at *location* takes among *available* regions: the first of
    the location's chain (``Hierarchy.chain``), else *last* (:data:`LAST_REGION` for a market;
    None for an activity that follows the site), else *anywhere* (a target any location may take:
    the product's only market, when it weights the Atlas's own producers; an open activity's
    stated fallback). Returns ``(region, reason)``: reason is None when the location itself has a
    target, else why the link fell back; region is None when nothing fits."""
    available = set(available)
    path = hierarchy.chain(location)
    for number, region in enumerate((*path, *([last] if last else []))):
        if region not in available:
            continue
        if region == location:
            return region, None
        inside = number < len(path)
        return region, fallback_reason(location, region, path[:number] if inside else path, inside)
    tried = _path(location, path, last)
    if anywhere and anywhere in available:
        return anywhere, f"none for {tried}: the stated fallback {anywhere}" if not last else (
            f"none for {tried}: the only one, of {anywhere}, which weights the Atlas's own producers and stands for no region's production")
    return None, f"none for {tried}"


def fallback_reason(location: str | None, region: str, missing: list[str], inside: bool = True) -> str:
    """Why a link at *location* took *region*: the regions of its chain that had none
    (*missing*), and whether *region* is on the chain (*inside*) or :data:`LAST_REGION` after it."""
    if not location:
        return f"no region asked for: {region}"
    if not inside:
        return f"none for {' -> '.join(missing)}: {region}, the last fallback outside the hierarchy (as before #1752)"
    if region == TOP:
        return f"none for {' -> '.join(missing)}: the world (GLO)"
    return f"none for {' -> '.join(missing)}: its region {region}"


def _path(location: str | None, path: list[str], last: str | None) -> str:
    """The regions a link tried: its chain, then *last* when the chain has not it."""
    tried = " -> ".join(path) if location else TOP
    return tried if not last or last in path else f"{tried} or {last}"


def problems(data: dict) -> list[str]:
    """The rules beyond the schema: a country in one region only, each region once, every
    region but GLO with a parent among the regions, and no cycle."""
    found: list[str] = []
    codes = [r["code"] for r in data["regions"]]
    doubled = sorted({c for c in codes if codes.count(c) > 1})
    if doubled:
        found.append(f"regions listed twice: {', '.join(doubled)}")
    if TOP not in codes:
        found.append(f"no {TOP} region: every chain ends there")
    where: dict[str, str] = {}
    for region in data["regions"]:
        code, parent = region["code"], region.get("parent")
        if code == TOP and parent:
            found.append(f"{TOP} has no parent")
        if code != TOP and parent not in codes:
            found.append(f"{code}: parent {parent!r} is not a region of the file")
        for country in region["countries"]:
            if country in codes:
                found.append(f"{country} is a region and a country of {code}")
            if country in where:
                found.append(f"{country} is in {where[country]} and in {code}: a country belongs to one region")
            where.setdefault(country, code)
    parents = {r["code"]: r.get("parent") for r in data["regions"]}
    for code in codes:
        seen = [code]
        while parents.get(seen[-1]):
            nxt = parents[seen[-1]]
            if nxt in seen:
                found.append(f"cycle: {' -> '.join([*seen, nxt])}")
                break
            seen.append(nxt)
    return found


def load(path: Path | None = None) -> Hierarchy:
    """The hierarchy of *path* (default: the kit's ``lci/regions.yaml``); ValueError with every
    problem when it fails its schema or :func:`problems`."""
    path = path or _KIT / "lci" / "regions.yaml"
    data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    schema = json.loads((_KIT / "schemas" / "regions.schema.json").read_text(encoding="utf-8"))
    errors = [f"{'/'.join(map(str, e.absolute_path)) or '(root)'}: {e.message}" for e in Draft202012Validator(schema).iter_errors(data)]
    errors = errors or problems(data)
    if errors:
        raise ValueError(f"{path}: " + "; ".join(errors))
    parents: dict[str, str] = {}
    for region in data["regions"]:
        if region.get("parent"):
            parents[region["code"]] = region["parent"]
        for country in region["countries"]:
            parents[country] = region["code"]
    return Hierarchy(parents, {r["code"]: r["name"] for r in data["regions"]}, dict(data["source"]))


@functools.cache
def default() -> Hierarchy:
    """The kit's hierarchy, loaded once."""
    return load()
