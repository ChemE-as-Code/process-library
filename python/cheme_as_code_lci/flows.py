"""The elementary flow list of an Atlas database and the method it carries (process-library ADR 0060).

Every Atlas workbook and multifunctional file has the table ``elementary flows``: the crosswalk from the
biosphere3 flows the library uses to the US EPA's open Federal LCA Commons Elementary Flow List (FEDEFL),
with ``factor`` (FEDEFL units per biosphere3 unit). The open background variant (``-open``) exports its
elementary exchanges under their FEDEFL identity and also carries the table ``method``: the IPCC AR6
global warming potentials (GWP100, GWP20), the TRACI 2.2 factors and the cumulative energy
demand (fossil, nuclear, renewable, total; ADR 0074) keyed by those flows.

- ``flows="open"`` (the open variant's default): the FEDEFL flows are created in a biosphere database of
  their own (``fedefl-<version>``, codes = FEDEFL flow UUIDs; missing flows are added to an existing one
  of that name) and the method is written for them. No biosphere3 is needed.
- ``flows="biosphere3"``: every elementary exchange of the open variant is turned back into the
  biosphere3 flow it stands for (``atlas biosphere3 uuid``; the amount times ``atlas biosphere3
  factor``), so the open technosphere links to biosphere3 and an ecoinvent user's LCIA methods apply.
  The method is written for the biosphere3 flows too (each factor per biosphere3 unit). This is the
  default of a database that already names biosphere3 flows (the default build).
"""

from __future__ import annotations

import math
from pathlib import Path
from typing import Any

FLOW_LISTS = ("open", "biosphere3")
#: the sheets of the workbook (A1 = skip; then a note, the header, the rows)
FLOWS_SHEET = "elementary flows"
METHOD_SHEET = "method"


def read_workbook_tables(path: Path) -> dict[str, list[dict]]:
    """The ``elementary flows`` and ``method`` tables of an Atlas workbook (empty when absent)."""
    from openpyxl import load_workbook

    book = load_workbook(path, read_only=True, data_only=True)
    found: dict[str, list[dict]] = {}
    try:
        for key, sheet in (("elementary_flows", FLOWS_SHEET), ("method", METHOD_SHEET)):
            if sheet not in book.sheetnames:
                continue
            rows = list(book[sheet].iter_rows(values_only=True))
            if len(rows) < 3 or rows[0][0] != "skip":
                raise ValueError(f"{path}: sheet {sheet!r} is not an Atlas table (A1 = skip, a note, a header)")
            header = [str(c) for c in rows[2] if c is not None]
            found[key] = [dict(zip(header, (("" if v is None else v) for v in row), strict=False)) for row in rows[3:] if any(v is not None for v in row)]
    finally:
        book.close()
    return found


def flow_list_of(meta: dict, flows: str | None) -> str:
    """``open`` or ``biosphere3``: what the install links the elementary exchanges to."""
    named = str(meta.get("atlas flow list") or "biosphere3")
    if flows is None:
        return "biosphere3" if named == "biosphere3" else "open"
    if flows not in FLOW_LISTS:
        raise ValueError(f"flows: {flows!r} is not one of {', '.join(FLOW_LISTS)}")
    if flows == "open" and named == "biosphere3":
        raise ValueError("flows='open': this database names biosphere3 flows; the open flow list (FEDEFL) is the open variant's (-open, ADR 0060)")
    return flows


def _context(categories: str) -> tuple[str, ...]:
    return tuple(c for c in str(categories).split("::") if c)


def ensure_open_flows(bd, name: str, rows: list[dict]) -> int:
    """Create the biosphere database *name* with the FEDEFL flows of *rows* (code = flow UUID), or
    add the ones it lacks. Returns the number of flows added."""
    if name not in bd.databases:
        bd.Database(name).register(
            description="FEDEFL elementary flows of the ChemE-as-Code Atlas (US EPA Federal LCA Commons Elementary Flow List, MIT), "
            "the subset the Atlas uses (process-library ADR 0060), and the library's own flows where FEDEFL has none "
            "('atlas flow list' atlas-<version>, ADR 0075)",
            atlas_flow_list=name,
        )
    db = bd.Database(name)
    have = {node["code"] for node in db}
    added = 0
    seen = set()
    for row in rows:
        code = str(row["uuid"])
        if code in have or code in seen:
            continue
        seen.add(code)
        categories = _context(row["categories"])
        node = db.new_node(
            code=code, name=row["name"], categories=categories, unit=row["unit"],
            type="natural resource" if categories[0] == "resource" else "emission",
            **({"atlas flow list": row["list"]} if row.get("list") else {}),
            **({"CAS number": row["cas"]} if row.get("cas") else {}),
        )
        node.save()
        added += 1
    return added


def to_biosphere3(exchanges: list[dict], rows: list[dict]) -> int:
    """Turn the open variant's elementary exchanges back into their biosphere3 flows (in place):
    UUID, name, categories and unit of the crosswalk row, the amount and its lognormal times
    ``atlas biosphere3 factor``. Returns the number changed."""
    by_uuid = {str(r["biosphere3 uuid"]): r for r in rows if r.get("biosphere3 uuid")}
    changed = 0
    for exc in exchanges:
        uuid = exc.get("atlas biosphere3 uuid")
        if exc.get("type") != "biosphere" or not uuid or exc.get("input"):
            continue
        row = by_uuid.get(str(uuid))
        factor = float(exc.get("atlas biosphere3 factor") or 1.0)
        exc["atlas flow uuid"] = uuid
        if row:
            exc.update({"name": row["biosphere3 name"], "categories": _context(row["biosphere3 categories"]), "unit": row["biosphere3 unit"]})
        if factor != 1.0:
            exc["amount"] = exc["amount"] * factor
            if exc.get("uncertainty type") == 2 and exc.get("loc") is not None:
                exc["loc"] = float(exc["loc"]) + math.log(factor)
        changed += 1
    return changed


def write_methods(bd, bio: str, flows: str, tables: dict[str, list[dict]]) -> list[str]:
    """Write the database's methods (table ``method``) for the flows of *bio*: by FEDEFL UUID for
    ``flows="open"``, by the biosphere3 UUIDs of the crosswalk (factor per biosphere3 unit) for
    ``flows="biosphere3"``. Factors for other biosphere databases in an existing method of the same
    name are kept. Returns the method names written."""
    rows = tables.get("method") or []
    if not rows:
        return []
    crosswalk: dict[str, list[tuple[str, float]]] = {}
    for row in tables.get("elementary_flows") or []:
        if row.get("biosphere3 uuid"):
            crosswalk.setdefault(str(row["uuid"]), []).append((str(row["biosphere3 uuid"]), float(row.get("factor") or 1.0)))
    known = {node["code"] for node in bd.Database(bio)}
    by_method: dict[tuple, dict[str, Any]] = {}
    for row in rows:
        name = tuple(str(row["method"]).split("::"))
        entry = by_method.setdefault(name, {"unit": row["unit"], "factors": {}})
        if flows == "open":
            targets = [(str(row["flow uuid"]), 1.0)]
        else:  # per biosphere3 unit: the factor per FEDEFL unit times FEDEFL units per biosphere3 unit
            targets = crosswalk.get(str(row["flow uuid"]), [])
        for code, per in targets:
            if code in known:
                entry["factors"][(bio, code)] = float(row["factor"]) * per
    written = []
    for name, entry in sorted(by_method.items()):
        method = bd.Method(name)
        kept: list[tuple[Any, float]] = []
        if name in bd.methods:
            for flow, value in method.load():
                key = flow if isinstance(flow, (tuple, list)) else bd.get_node(id=flow).key
                if next(iter(key)) != bio:
                    kept.append((tuple(key), value))
        else:
            method.register(unit=entry["unit"], description=f"{', '.join(name[1:])}, of the ChemE-as-Code Atlas (process-library, ADR 0060)")
        method.write(kept + sorted(entry["factors"].items()))
        written.append(" | ".join(name))
    return written
