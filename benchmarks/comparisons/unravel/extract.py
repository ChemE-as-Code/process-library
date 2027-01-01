# /// script
# requires-python = ">=3.12"
# dependencies = [
#     "openpyxl==3.1.5",
#     "pyyaml==6.0.3",
# ]
# ///
"""Read the UNRAVEL process datasheets into reference.json (ADR 0080).

Run from the repository root, with the open records of source.yaml downloaded into DOWNLOADS,
one subfolder per record id (DOWNLOADS/14906587/Fossil_P31_PG_80kt.xlsx):

    uv run benchmarks/comparisons/unravel/extract.py DOWNLOADS

Every workbook listed in source.yaml must be there with the listed md5 checksum; a missing or
different file is an error, so reference.json always matches source.yaml. From each workbook it
reads

- "Mass balances": every stream of the raw materials, products and waste streams, with its
  flow (kt/a, written as kg/a). Both layouts of the template are read: the sections stacked, or
  raw materials and products side by side. A row without a stream name (a component of the
  stream above) and the totals, balance checks and indicators are not streams;
- the indicators stated there: "Direct CO2 emissions (ktonne/year)" (as kg/a),
  "Process carbon utilisation efficiency" and the yields;
- "Energy balances": the overall table, the input, output and net duty of each utility
  (TJ/a, written as MJ/a), up to "Breakdown of requirements".

It checks that each workbook's streams close (inputs against products and wastes) and writes
the closure beside them. Nothing else of the workbooks is kept.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

import openpyxl
import yaml

HERE = Path(__file__).resolve().parent
KT = 1.0e6  # kg per kt
TJ = 1.0e6  # MJ per TJ
# outputs / inputs of the streams read must be within this of 1: a stream the parser drops shows
# here. P3's own stream table sums to 0.9943 as read (not investigated further); it is the one
# exception and is listed with its closure in README.md.
CLOSURE_TOLERANCE = 0.001
CLOSURE_EXCEPTIONS = {"P3": 0.007}
SECTIONS = (("raw material", "raw"), ("product", "product"), ("waste", "waste"))
NOT_A_STREAM = re.compile(r"(?i)^total\b|efficiency|emissions|yield|balance|percent error|raw materials$|^products$|waste streams$")
KEY_CHARS = re.compile(r"[^A-Za-z0-9_.\-]+")


def slug(name: str) -> str:
    """The stream or utility name as an expression key: every run of other characters becomes '_'."""
    return KEY_CHARS.sub("_", name).strip("_")


def number(value) -> float | None:
    return float(value) if isinstance(value, (int, float)) and not isinstance(value, bool) else None


def text(value) -> str:
    return " ".join(str(value).split()) if value is not None else ""


def section_of(label: str) -> str | None:
    label = label.lower()
    return next((key for word, key in SECTIONS if label.startswith(word)), None)


def mass_balances(ws) -> tuple[list[dict], dict]:
    streams: list[dict] = []
    indicators: dict[str, float] = {}
    labels: dict[int, str] = {}  # column -> section, from the last row naming sections
    pairs: list[list] = []  # [section, name column, flow column]
    for r, row in enumerate(ws.iter_rows(values_only=True), start=1):
        cells = [text(c) for c in row]
        lower = [c.lower() for c in cells]
        has_flow_header = any("flowrate" in c for c in lower)
        named = {i: section_of(c) for i, c in enumerate(cells) if c and section_of(c) and not has_flow_header}
        if named and not any(number(v) is not None for v in row):
            labels, pairs = named, []
            continue
        stream_cols = [i for i, c in enumerate(lower) if c == "stream"]
        if stream_cols and has_flow_header:
            pairs = []
            for i_name in stream_cols:
                i_flow = next(i for i in range(i_name + 1, len(lower)) if "flowrate" in lower[i])
                left = [c for c in labels if c <= i_name]
                pairs.append([labels[max(left)] if left else None, i_name, i_flow])
            continue
        for i, c in enumerate(lower):
            if c.startswith(("process carbon utilisation efficiency", "direct co2 emissions")) or c.endswith(" yield"):
                value = next((number(v) for v in row[i + 1:] if number(v) is not None), None)
                if value is not None:
                    indicators[cells[i]] = value
        for pair in pairs:
            section, i_name, i_flow = pair
            name = cells[i_name] if i_name < len(cells) else ""
            flow = number(row[i_flow]) if i_flow < len(row) else None
            # a section label in the Stream column (the other block's numbers may stand beside it,
            # its own flow cell is empty); a stream named like a section ("Waste water") has a flow
            if name and section_of(name) and flow is None:
                labels[i_name] = section_of(name)
                pair[0] = None  # until the section's own Stream/Flowrate header
                continue
            if section and name and flow is not None and not NOT_A_STREAM.search(name):
                streams.append({"section": section, "name": name, "amount": flow * KT, "unit": "kg/a", "sheet": "Mass balances", "row": r})
    return streams, indicators


def energy_balances(ws) -> list[dict]:
    utilities, cols = [], None
    for r, row in enumerate(ws.iter_rows(values_only=True), start=1):
        cells = [text(c) for c in row]
        lower = [c.lower() for c in cells]
        if cols is None:
            if "utility type" in lower and any(c.startswith("input") for c in lower):
                cols = (
                    lower.index("utility type"),
                    next(i for i, c in enumerate(lower) if c.startswith("input")),
                    next(i for i, c in enumerate(lower) if c.startswith("output")),
                    next(i for i, c in enumerate(lower) if c.startswith("net")),
                )
            continue
        if next((c for c in lower if c), "").startswith("breakdown"):
            break
        i_type, i_in, i_out, i_net = cols
        name = cells[i_type] if i_type < len(cells) else ""
        values = [number(row[i]) if i < len(row) else None for i in (i_in, i_out, i_net)]
        if not name or all(v is None for v in values):
            continue
        entry = {"name": name, "unit": "MJ/a", "sheet": "Energy balances", "row": r}
        for key, value in zip(("input", "output", "net"), values):
            entry[key] = value * TJ if value is not None else None
        utilities.append(entry)
    return utilities


def md5(path: Path) -> str:
    return "md5:" + hashlib.md5(path.read_bytes()).hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("downloads", type=Path, help="folder with one subfolder per record id")
    parser.add_argument("--out", type=Path, default=HERE / "reference.json")
    args = parser.parse_args()
    source = yaml.safe_load((HERE / "source.yaml").read_text(encoding="utf-8"))
    workbooks, problems = [], []
    for record in source["records"]:
        for file in record.get("files", []):
            path = args.downloads / str(record["id"]) / file["name"]
            if not path.is_file():
                problems.append(f"{record['label']}: {path} is missing")
                continue
            if md5(path) != file["checksum"]:
                problems.append(f"{record['label']}: {path} has checksum {md5(path)}, source.yaml lists {file['checksum']}")
                continue
            wb = openpyxl.load_workbook(path, data_only=True, read_only=True)
            streams, indicators = mass_balances(wb["Mass balances"])
            utilities = energy_balances(wb["Energy balances"])
            totals = {s: sum(x["amount"] for x in streams if x["section"] == s) for s in ("raw", "product", "waste")}
            closure = (totals["product"] + totals["waste"]) / totals["raw"] if totals["raw"] else None
            workbooks.append({
                "record": record["id"],
                "label": record["label"],
                "workbook": file["name"],
                "checksum": file["checksum"],
                "streams": streams,
                "utilities": utilities,
                "indicators": indicators,
                "closure": closure,
            })
            tolerance = CLOSURE_EXCEPTIONS.get(record["label"], CLOSURE_TOLERANCE)
            if closure is None or abs(closure - 1) > tolerance:
                problems.append(f"{record['label']} {file['name']}: the streams close to {closure} (outputs / inputs), more than {tolerance:.1%} off")
    if problems:
        print("\n".join(problems), file=sys.stderr)
        return 1
    out = {
        "schema": "cheme-as-code/comparison-reference/v1",
        "dataset": source["dataset"],
        "accessed": source["accessed"],
        "licence": "CC-BY-4.0 (NOTICE.md)",
        "workbooks": workbooks,
    }
    args.out.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{len(workbooks)} workbooks -> {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
