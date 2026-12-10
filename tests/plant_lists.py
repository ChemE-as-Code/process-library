"""A plant's lists and design-basis values for the tests, in either format.

cheme-as-code's equipment, line, instrument and special-item lists may be in its own format or
in the shared one (core ADR 0095, `cheme migrate --to plant-formats`); the tests read them
through core's one list reader, as cheme-as-code's fields. A design-basis value is read by its
key in cheme-as-code's notation (``batch_kg: 1710.65``) or by the key the migration writes in
the shared notation (``batch: {value: 1710.65, unit: kg}``, ADR 0080 of core).
"""

from __future__ import annotations

import os
from pathlib import Path
from typing import Any

import pytest


def entries(root: Path, kind: str) -> list[dict[str, Any]]:
    """The entries of the list of *kind* (``equipment``, ``lines``, ``instruments``,
    ``piping_items``) of the plant at *root*, as dicts of cheme-as-code's fields (what a list in
    cheme-as-code's format gives, its default values left out)."""
    try:
        from chemeascode.foundation.workspace import Workspace
    except ImportError:
        if os.environ.get("ATLAS_REQUIRE_CORE"):
            raise
        pytest.skip("needs cheme-as-code (core) to read the plant lists")
    found = Workspace(root).parsed_lists((kind,)).get(kind)
    assert found is not None, f"{root.name}: the {kind} list does not read (cheme validate says why)"
    return [e.model_dump(by_alias=True, exclude_defaults=True) for e in getattr(found, kind)]


def _strings(value: Any):
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for v in value.values():
            yield from _strings(v)
    elif isinstance(value, list):
        for v in value:
            yield from _strings(v)


def text(root: Path, kind: str, rel: str) -> str:
    """The list file *rel* as text with its whitespace collapsed (its comments included), and
    after it the text values of its entries as read (a shared list quotes and folds them as YAML
    writes them)."""
    raw = (root / rel).read_text(encoding="utf-8")
    return " ".join(" ".join([raw, *_strings(entries(root, kind))]).split())


def basis_value(mapping: dict[str, Any], key: str, shared_key: str) -> Any:
    """A design-basis value: *key* in cheme-as-code's notation, else the value of *shared_key*
    in the shared notation."""
    if key in mapping:
        return mapping[key]
    return mapping[shared_key]["value"]
