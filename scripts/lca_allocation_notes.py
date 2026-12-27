#!/usr/bin/env python3
"""State the allocation of every multi-output process in its ``lca/README.md`` (#1903, ADR 0070).

``cheme assess lca --write`` (core) writes ``lca/inventory.csv`` per functional unit. For a plant
with co-products the ``quantity`` column holds two bases and says neither: every feed, utility,
emission and waste row is **allocated** (the physical flow per functional unit times the
functional unit's allocation share), while the co-product rows (``mapping`` ``coproduct``) are
**unallocated** (the physical amount that leaves with one functional unit). A reader of
methanol-1 then takes 1.2038 kg of syngas per kg as the physical use, which is 1.2679 kg (94.9 %
exergy share); mdi-1 seems to need 0.480 kg of aniline per kg of MDI, below the stoichiometric
0.744 (13.0 % mass share). Until core marks the rows itself, this script writes a section to the
``lca/README.md`` of every process with two or more co-product rows: the method, every
co-product's share, the functional unit's share and which rows carry which basis.

Read, never computed here: the method and the shares from the allocation line of
``lca/results.md`` (written by core), the functional unit from ``lca/lca.yaml``, the rows from
``lca/inventory.csv``. The functional unit's share is also recovered from the inventory itself
(each allocated per-hour row against its ``plant`` flow) and must agree with ``results.md``
within its rounding; otherwise the section is not written, since it would not describe the file.

    uv run --with pyyaml scripts/lca_allocation_notes.py            # check, exit 1 when stale
    uv run --with pyyaml scripts/lca_allocation_notes.py --write    # rewrite the sections

Run it with ``--write`` after ``cheme assess lca --write`` changes a multi-output process's
results; ``tests/test_lca_allocation_notes.py`` fails while a section is missing or stale.
"""

from __future__ import annotations

import argparse
import csv
import re
import statistics
import sys
from dataclasses import dataclass
from pathlib import Path

import yaml

KIT = Path(__file__).resolve().parents[1]
BEGIN = "<!-- allocation-note: begin -->"
END = "<!-- allocation-note: end -->"
SECTION = re.compile(rf"\n*{re.escape(BEGIN)}.*?{re.escape(END)}\n?", re.S)
ALLOCATION_LINE = re.compile(r"^- allocation: (\w+) \((.+)\)$", re.M)
#: results.md prints the shares to 0.1 percentage point
ROUNDING = 0.0005
#: inventory.csv prints six significant digits
TOLERANCE = 0.0005


class NoteError(ValueError):
    """The inventory does not follow the rule the note states."""


@dataclass(frozen=True)
class Allocation:
    process: str
    method: str
    #: co-product key -> share (fraction), in the order of results.md
    shares: dict[str, float]
    product: str
    amount: float
    unit: str
    #: the functional unit's share recovered from inventory.csv
    factor: float
    coproducts: list[str]
    #: allocated rows that the factor was recovered from
    checked_rows: int


def _number(value: float) -> str:
    return f"{value:g}"


def _parse_shares(text: str) -> dict[str, float]:
    shares = {}
    for item in text.split(", "):
        key, _, value = item.rpartition(" ")
        shares[key] = float(value.rstrip("%")) / 100
    return shares


def allocation(folder: Path) -> Allocation | None:
    """The allocation of the process in *folder*, or None when it has fewer than two co-product
    rows (or no LCA). Raises NoteError when the inventory does not follow the stated rule."""
    lca = folder / "lca"
    paths = [lca / name for name in ("lca.yaml", "results.md", "inventory.csv")]
    if not all(path.is_file() for path in paths):
        return None
    with (lca / "inventory.csv").open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    coproducts = [row["key"].split(":", 1)[1] for row in rows if row["mapping"] == "coproduct"]
    if len(coproducts) < 2:
        return None
    match = ALLOCATION_LINE.search((lca / "results.md").read_text(encoding="utf-8"))
    if not match:
        raise NoteError(f"{folder.name}: lca/results.md has no allocation line")
    method, shares = match.group(1), _parse_shares(match.group(2))
    unit = yaml.safe_load((lca / "lca.yaml").read_text(encoding="utf-8"))["functional_unit"]
    product = unit["product"]
    if product not in shares:
        raise NoteError(f"{folder.name}: the functional unit {product} has no share in results.md")
    reference = next(row for row in rows if row["key"] == f"product:{product}")
    # plant flow (per hour) of the functional unit's product per inventory unit of it
    per_unit = float(reference["plant"]) / float(reference["quantity"])
    ratios = []
    for row in rows:
        if row["mapping"] == "coproduct" or not row["plant_unit"].endswith("/h"):
            continue
        plant, quantity = float(row["plant"]), float(row["quantity"])
        if plant > 0 and quantity > 0:
            ratios.append(quantity * per_unit / plant)
    if not ratios:
        raise NoteError(f"{folder.name}: inventory.csv has no allocated per-hour row to check")
    factor = statistics.median(ratios)
    off = [r for r in ratios if abs(r - factor) > TOLERANCE * max(factor, 1e-9) + 1e-6]
    if off:
        raise NoteError(f"{folder.name}: {len(off)} allocated rows of inventory.csv disagree with "
                        f"the share {factor:.4f}")
    if abs(factor - shares[product]) > ROUNDING + TOLERANCE:
        raise NoteError(f"{folder.name}: inventory.csv gives {product} a share of {factor:.4f}, "
                        f"results.md {shares[product]:.3f}")
    for key in coproducts:
        row = next(row for row in rows if row["key"] == f"product:{key}")
        ratio = float(row["quantity"]) * per_unit / float(row["plant"]) if float(row["plant"]) else 1.0
        if abs(ratio - 1) > TOLERANCE:
            raise NoteError(f"{folder.name}: the co-product row {key} of inventory.csv is not unallocated")
    return Allocation(folder.name, method, shares, product, float(unit["amount"]), unit["unit"],
                      factor, coproducts, len(ratios))


def note(alloc: Allocation) -> str:
    """The README section for *alloc*."""
    fu = f"{_number(alloc.amount)} {alloc.unit} {alloc.product}"
    shares = ", ".join(f"{key} {share * 100:.1f} %" for key, share in alloc.shares.items())
    factor = f"{alloc.factor:.4g}"
    lines = [
        BEGIN,
        "## Allocation in inventory.csv",
        "",
        "<!-- written by scripts/lca_allocation_notes.py from lca/results.md, lca/lca.yaml and",
        "lca/inventory.csv; after cheme assess lca --write run it again, do not edit by hand -->",
        "",
        f"This plant has co-products. The burdens are allocated by **{alloc.method}** "
        f"(`lca.yaml`, `results.md`): {shares}. The functional unit, {fu}, carries "
        f"**{alloc.shares[alloc.product] * 100:.1f} %** (factor {factor} in `inventory.csv`).",
        "",
        f"The `quantity` column of `inventory.csv` (per {fu}) holds two bases:",
        "",
        f"- **allocated**: every row whose `mapping` is not `coproduct` (feeds, utilities, "
        f"emissions, wastes and, where present, construction, maintenance, transport and "
        f"end-of-life) is the plant's physical flow per {fu} times {factor}."
        + (f" Divide it by {factor} for the physical flow." if alloc.factor < 0.9995 else
           " With this share the allocated and the physical flow are the same."),
        f"- **unallocated**: the co-product rows ({', '.join(alloc.coproducts)}) are the physical "
        f"amounts that leave the plant with {fu}.",
        "",
        "The `plant` column (the plant's flow per hour, or over its life) and `dataset.yaml` (per hour "
        "of operation) are unallocated.",
        END,
    ]
    return "\n".join(lines) + "\n"


def updated(text: str, section: str | None) -> str:
    """*text* with its allocation section replaced by *section* (removed when None)."""
    body = SECTION.sub("\n", text).rstrip("\n") + "\n" if BEGIN in text else text
    if section is None:
        return body
    return (body.rstrip("\n") + "\n\n" if body.strip() else "# LCA\n\n") + section


def run(library: Path, write: bool, only: list[str] | None = None) -> list[str]:
    """Check (or rewrite) every process's lca/README.md; returns the problems found."""
    problems = []
    for folder in sorted((library / "processes").iterdir()):
        if not folder.is_dir() or (only and folder.name not in only):
            continue
        try:
            alloc = allocation(folder)
        except NoteError as exc:
            problems.append(str(exc))
            continue
        readme = folder / "lca" / "README.md"
        if alloc is None and not readme.is_file():
            continue
        text = readme.read_text(encoding="utf-8") if readme.is_file() else ""
        want = updated(text, note(alloc) if alloc else None)
        if want == text:
            continue
        if write:
            readme.write_text(want, encoding="utf-8")
        else:
            state = "missing" if alloc and BEGIN not in text else "stale"
            problems.append(f"{folder.name}: the allocation section of lca/README.md is {state}")
    return problems


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    parser.add_argument("--library", type=Path, default=KIT)
    parser.add_argument("--process", action="append", help="only this process (repeatable)")
    parser.add_argument("--write", action="store_true", help="rewrite the sections")
    args = parser.parse_args(argv)
    problems = run(args.library, args.write, args.process)
    for problem in problems:
        print(problem, file=sys.stderr)
    if problems and not args.write:
        print("run: uv run --with pyyaml scripts/lca_allocation_notes.py --write", file=sys.stderr)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
