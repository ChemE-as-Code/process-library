"""Measure discovery front matter (ADR 0083). The acceptance gate is brief.py (ADR 0085)."""

import argparse
import csv
import io
import re
from collections import Counter
from math import ceil
from pathlib import Path

import yaml

from brief import ITEMS, NO, STAGE, HeaderLoader, evaluate_standalone, require

ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "reports/discovery.csv"
FAMILIES = {entry["slug"] for entry in yaml.safe_load(
    (ROOT / "taxonomy/families.yaml").read_text(encoding="utf-8")
)["families"]}
STATES = ("present", "absent", "unchecked")
BATCH_SIZE = 50
# Last file of the last finished acceptance batch (ADR 0085): every brief up to it has a record.
RECORDED_THROUGH = "1157-sodium-chloride.md"
ALIASES = {
    "Source register": ("Sources", "Open source register"),
    "Open points": ("Open questions",),
    "Screening balance": ("Material balance", "Mass balance"),
    ITEMS["capacity_basis"]: ("Functional unit", "Proposed basis", "Basis"),
    ITEMS["product_grade_state"]: ("Product", "Product and functional unit"),
    ITEMS["route"]: ("Routes", "Route choice", "Route decision", "Route selection", "Route screen"),
    ITEMS["boundary"]: ("Product and boundary", "Battery limits", "Boundary and basis",
                        "Basis and boundary", "Boundary and process chain"),
    ITEMS["target"]: ("Next deliverable", "Next bounded deliverable"),
}
HEADINGS = {alias.casefold(): title for title, aliases in ALIASES.items() for alias in aliases}


def number(path):
    match = re.fullmatch(r"([1-9][0-9]*)-.+\.md", path.name)
    require(match, "expected <issue>-<slug>.md")
    return int(match[1])


def initial(path):
    return {
        "stage": STAGE,
        "issue": number(path),
        "gate": "unaccepted",
        "reviewed": False,
        "process_id_reserved": None,
        "process_id": None,
        "family": "",
        "family_note": "",
        "items": dict.fromkeys(ITEMS, "unchecked"),
    }


def inspect(path):
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        require(not re.search(r"(?m)^(stage|items|gate):", text), "broken front matter")
        return None, text
    header, separator, body = text[4:].partition("\n---\n")
    require(separator, "unterminated front matter")
    meta = yaml.load(header, Loader=HeaderLoader)
    require(isinstance(meta, dict) and meta.keys() - {"author", "acceptance"} == initial(path).keys(),
            "invalid fields")
    require(type(meta["issue"]) is int and meta["issue"] == number(path), "wrong issue")
    require(meta["stage"] == STAGE and meta["gate"] in ("unaccepted", "accepted"),
            "invalid stage or gate")
    if meta["gate"] == "accepted":
        require(evaluate_standalone(path)[0] != NO, "accepted without a passing record")
    require(meta["reviewed"] is False, "expected reviewed: false")
    reserved, pid = meta["process_id_reserved"], meta["process_id"]
    require(reserved is None or type(reserved) is bool, "invalid reservation")
    if reserved:
        require(isinstance(pid, str) and re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", pid),
                "expected reserved process ID")
    else:
        require(pid is None, "unexpected process ID")
    family, note = meta["family"], meta["family_note"]
    require(isinstance(note, str), "invalid family note")
    if family == "out-of-taxonomy":
        require(note.strip(), "missing sector")
    else:
        require(isinstance(family, str) and (family in FAMILIES or family == note == ""),
                "invalid family")
    items = meta["items"]
    require(isinstance(items, dict) and items.keys() == ITEMS.keys(), "invalid checklist")
    for key, state in items.items():
        require(state in STATES, f"invalid state for {key}")
    return meta, body


def aliases(body):
    body = re.sub(r"<!--.*?-->", "", body, flags=re.S)
    body = re.sub(r"^(`{3,}|~{3,}).*?^\1 *$", "", body, flags=re.M | re.S)
    for heading in re.findall(r"(?m)^#{2,6} +(.+)$", body):
        title = HEADINGS.get(heading.strip().casefold())
        if title:
            yield f"{heading} -> {title}"


def gates(paths):
    """Split recorded briefs into accepted and held, count the hold reasons, list what has no record."""
    split = {"accepted": [], "held": [], "no record": []}
    reasons = Counter()
    for path in sorted(paths):
        meta, _ = inspect(path)
        if not meta or "acceptance" not in meta:
            split["no record"].append(path.name)
            continue
        passed = evaluate_standalone(path)[0] != NO
        split["accepted" if passed else "held"].append(path.name)
        findings = meta["acceptance"]["findings"]
        reasons.update(f"{key} {state}" for key, state in meta["items"].items() if state != "present")
        reasons.update(f"{key} unconfirmed" for key in ("consistency", "sources")
                       if not findings[key]["confirmed"])
        reasons["open entry"] += bool(findings["open"])
    return split, +reasons


def unrecorded(paths):
    """Briefs of a finished acceptance batch without a record."""
    return gates(path for path in paths if path.name <= RECORDED_THROUGH)[0]["no record"]


RESERVATION = {None: "unknown", False: "no", True: "yes"}
COLUMNS = ["filename", "batch", "issue", "carrier", "reserved", "process_id",
           "family", "family_note", *ITEMS, "deprecated_headings"]


def measure(paths, batch=None):
    rows = []
    for index, path in enumerate(sorted(paths)):
        try:
            meta, body = inspect(path)
            group = index // BATCH_SIZE + 1
            if meta is None and group == batch:
                meta = initial(path)
                header = yaml.safe_dump(meta, sort_keys=False)
                path.write_bytes(f"---\n{header}---\n".encode() + path.read_bytes())
            record = meta or initial(path)
            rows.append({
                "filename": path.name,
                "batch": group,
                "issue": record["issue"],
                "carrier": "header" if meta else "pending",
                "reserved": RESERVATION[record["process_id_reserved"]],
                "process_id": record["process_id"],
                "family": record["family"],
                "family_note": record["family_note"],
                **record["items"],
                "deprecated_headings": " | ".join(aliases(body)),
            })
        except (ValueError, yaml.YAMLError) as exc:
            raise ValueError(f"{path}: {exc}") from exc
    return rows


def table(rows):
    stream = io.StringIO()
    writer = csv.DictWriter(stream, COLUMNS, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return stream.getvalue()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    paths = sorted((ROOT / "docs/discovery").glob("*.md"))
    parser.add_argument("--batch", type=int, choices=range(1, ceil(len(paths) / BATCH_SIZE) + 1),
                        help="prepend unchecked headers to pending files in this batch")
    args = parser.parse_args()
    try:
        rows = measure(paths, args.batch)
        split, reasons = gates(paths)
    except ValueError as exc:
        parser.error(str(exc))
    REPORT.write_text(table(rows), encoding="utf-8")
    print("item", *STATES)
    for key in ITEMS:
        counts = Counter(row[key] for row in rows)
        print(key, *(counts[state] for state in STATES))
    print("gate:", ", ".join(f"{len(names)} {name}" for name, names in split.items()))
    for reason, count in reasons.most_common():
        print(" ", reason, count)


if __name__ == "__main__":
    main()
