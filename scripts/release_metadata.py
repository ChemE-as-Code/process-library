# /// script
# requires-python = ">=3.12"
# dependencies = []
# ///
"""Draft the archive metadata of an Atlas LCI release: ``.zenodo.json`` and ``CITATION.cff`` with
the release's version and date, and the release notes (``RELEASE_NOTES.md``: the variants, where
each is in the draft, the user guide and the checksums, ADR 0067), written into the release folder
for the owner to check. With ``--compare`` also the comparison of two open builds: ``GWP100.csv``,
``dataset-changes.json`` and a ``README.md`` naming both commits by SHA. The drafts describe the
same work, the LCI database (the title of ``.zenodo.json``), not the whole library.

Nothing is uploaded, tagged or published: the release decision is the owner's
(docs/governance.md, "Releases and DOIs"). The repository's own files are not changed; the DOI
is added to them after the owner has deposited the archive.

    uv run scripts/release_metadata.py --version 0.2.0 --out release [--date 2026-11-01]
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GUIDE = "https://docs.cheme-as-code.org/process-library/using-the-lci-database/"
SEMVER = re.compile(r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)(-[0-9A-Za-z.-]+)?$")


def zenodo(source: Path, version: str, released: str) -> dict:
    data = json.loads(source.read_text(encoding="utf-8"))
    data["version"] = version
    data["publication_date"] = released
    return data


def citation(source: Path, version: str, released: str, title: str) -> str:
    """The repository's CITATION.cff turned into the citation of the LCI database release: its
    ``title`` and ``message`` name the database (the root file cites the whole library, code
    included, which the release's version does not describe), with ``version`` and
    ``date-released`` set. A text edit, so the file keeps its comments and layout."""
    lines, skipping = [], False
    for line in source.read_text(encoding="utf-8").splitlines():
        if re.match(r"^[A-Za-z-]+:", line):
            skipping = bool(re.match(r"^(version|date-released|message):", line))
        elif skipping and (line.startswith(" ") or not line.strip()):
            continue
        if not skipping:
            lines.append(line)
    at = next(i for i, line in enumerate(lines) if line.startswith("title:"))
    lines[at:at + 1] = [
        "message: >-",
        f"  If you use the {title}, please cite this release as below.",
        "  It is licensed under CC BY 4.0 (LICENSE-DATA of the ChemE-as-Code process library).",
        f"title: {title}",
        f"version: {version}",
        f"date-released: '{released}'",
    ]
    return "\n".join(lines) + "\n"


def release_notes(version: str, released: str, title: str) -> str:
    """The draft release notes: which variant is in which folder of the draft (release.yml writes
    them there), the user guide (docs/using-the-lci-database.md) that says which file to take, and
    the checksums. The owner adds the changes and the DOI by hand."""
    return f"""# {title} {version}

Released {released}. Data under CC BY 4.0; cite the Process Atlas paper and this version
(`archive/CITATION.cff`).

**Which file to take:** [Using the LCI database]({GUIDE}) says which variant and which format
fits your tool (Brightway, openLCA, SimaPro, Excel).

| variant | folder | background | impact method and results |
|---|---|---|---|
| default (cut-off) | `lci/` | yours: linked by name to ecoinvent 3.11 cut-off (licence needed) | none: use your own |
| substitution | `substitution/lci/` | yours, as the default; co-products by substitution | none: use your own |
| open | `open/lci/` | the library's own open background, screening level (no licence needed) | IPCC AR6 GWP100 and GWP20, and the results table (`-open-lcia-results.csv`) |

Only processes with `publication.status: public` are in this release. Each variant's
`lci/index.json` lists its files with size and SHA-256; `SHA256SUMS` covers every file of the
release (`sha256sum -c SHA256SUMS`).

## Changes

<!-- the owner: summarise the change report (`lci/CHANGES.md`, when built against the previous
release) and add the DOI once the archive is deposited -->
"""


REVIEW_PERCENT = 5


def gwp_results(folder: Path) -> dict:
    path, = folder.glob("*-open-lcia-results.csv")
    results = {}
    with path.open(encoding="utf-8-sig", newline="") as stream:
        for row in csv.DictReader(stream):
            if row["indicator"] != "IPCC AR6 GWP100":
                continue
            code = row["code"]
            if code in results or not math.isfinite(float(row["value"])):
                raise ValueError(f"{path}: duplicate or invalid GWP100 for {code}")
            results[code] = row
    if not results:
        raise ValueError(f"{path}: missing GWP100")
    return results


SHA = re.compile(r"[0-9a-f]{40}")


def comparison_readme(log: dict, rows: list[dict]) -> str:
    """The README of a comparison, from ``dataset-changes.json`` (``log``) and the rows of
    ``GWP100.csv`` only, so its text cannot differ from them. It names the base and the candidate
    commit by full SHA; a build without one is refused, and one from a tree with uncommitted
    changes is marked, since its SHA does not identify it."""
    table = []
    for label, side in (("base", log["from"]), ("candidate", log["to"])):
        commit = side["library_commit"]
        if not SHA.fullmatch(commit or ""):
            raise ValueError(f"The {label} build records no full commit SHA ({commit!r}): build it from a git checkout")
        # None: the build did not record it
        tree = {False: "clean", True: "**uncommitted changes: the SHA does not reproduce this build**"}.get(side.get("dirty"), "not recorded")
        table.append(f"| {label} | `{commit}` | {side['version']} | {tree} | `{side['results_sha256']}` |")
    threshold = log["review_above_percent"]
    products = [row for row in rows if not row["code"].startswith("open:") and ":product:" in row["code"]]
    moved = sum(row["status"] == "review" for row in products)
    flagged = [row for row in rows if row["status"] == "review"]
    electricity = [row for row in flagged if row["code"].startswith("open:electricity-")]
    other = [row for row in flagged if row not in electricity]
    count = {status: sum(row["status"] == status for row in rows) for status in ("added", "removed", "incomparable")}
    datasets = [d["status"] for d in log["datasets"]]
    lines = [
        "# GWP100 comparison of two open builds",
        "",
        "Written by `scripts/release_metadata.py --compare`; every figure is from the two files beside it.",
        "See [the review procedure](https://docs.cheme-as-code.org/process-library/lci/#annual-open-data-review).",
        "",
        "| build | library commit | version | working tree | SHA-256 of the results table |",
        "|---|---|---|---|---|",
        *table,
        "",
        f"- [Dataset log](dataset-changes.json): {len(datasets)} foreground datasets ("
        + ", ".join(f"{datasets.count(s)} {s}" for s in sorted(set(datasets)))
        + f"); exchanges differ in {len(log['activities'].get('changed', []))} activities.",
        f"- [GWP100 comparison](GWP100.csv): {len(rows)} activities, {len(products)} of them foreground products; "
        + ", ".join(f"{n} {status}" for status, n in count.items()) + ".",
        f"- Foreground products flagged for review (moved by more than {threshold}% or from zero): {moved}.",
        f"- All activities flagged for review: {len(flagged)}, of which {len(electricity)} open electricity activities "
        f"in {len({row['location'] for row in electricity})} locations and {len(other)} others"
        + (", listed here." if other else "."),
    ]
    if other:
        lines += ["", "| activity | location | unit | old | new | change |", "|---|---|---|---|---|---|"]
        for row in other:
            change = f"{float(row['percent']):+.1f}%" if row["percent"] else "from zero"
            lines.append(f"| `{row['code']}` | {row['location']} | {row['unit']} | {row['old']} | {row['new']} | {change} |")
    return "\n".join(lines) + "\n"


def release_diff(previous: Path, current: Path, archive: Path) -> None:
    """Compare every activity, including all foreground products and regional backgrounds, and
    write ``GWP100.csv``, ``dataset-changes.json`` and the ``README.md`` naming both commits."""
    changes = json.loads((current / "changes.json").read_text(encoding="utf-8"))
    old, new = gwp_results(previous), gwp_results(current)
    if changes["from"].get("system_model") != changes["to"].get("system_model"):
        raise ValueError("Compare the same system model")
    for folder, side in ((previous, "from"), (current, "to")):
        package = json.loads((folder / "datapackage.json").read_text(encoding="utf-8"))
        if package["name"] != changes[side]["database"] or package["library"]["commit"] != changes[side]["library_commit"]:
            raise ValueError(f"{folder} does not match changes.json")
        changes[side]["dirty"] = package["library"].get("dirty")
        # Development snapshots may share a version and HEAD.
        results, = folder.glob("*-open-lcia-results.csv")
        changes[side]["results_sha256"] = hashlib.sha256(results.read_bytes()).hexdigest()
    rows = []
    for code in sorted(old.keys() | new.keys()):
        a, b = old.get(code, {}), new.get(code, {})
        percent = ""
        if not a:
            status = "added"
        elif not b:
            status = "removed"
        elif a["value unit"] != b["value unit"] or a["reference product"] != b["reference product"]:
            status = "incomparable"
        else:
            base, value = float(a["value"]), float(b["value"])
            delta = 100 * (value - base) / abs(base) if base else None
            if delta is not None:
                percent = f"{delta:.8g}"
            review = value != base if delta is None else abs(delta) > REVIEW_PERCENT
            status = "review" if review else ""
        rows.append([code, (b or a)["reference product"], (b or a)["location"], (b or a)["value unit"],
                     a.get("reference year"), b.get("reference year"), a.get("value"), b.get("value"), percent, status])
    log = {key: changes[key] for key in ("from", "to", "datasets")}
    log["activities"] = {key: sorted(values) for key, values in changes["activities"].items()}
    log["review_above_percent"] = REVIEW_PERCENT
    log["review"] = [row[0] for row in rows if row[-1] == "review"]
    header = ["code", "product", "location", "unit", "old_year", "new_year", "old", "new", "percent", "status"]
    readme = comparison_readme(log, [dict(zip(header, row)) for row in rows])  # refuses before anything is written
    with (archive / "GWP100.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(header)
        writer.writerows(rows)
    (archive / "README.md").write_text(readme, encoding="utf-8")
    (archive / "dataset-changes.json").write_text(json.dumps(log, indent=2) + "\n", encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--version", required=True, help="the release's semantic version, e.g. 0.2.0")
    parser.add_argument("--out", type=Path, required=True, help="release folder (the drafts go to <out>/archive/)")
    parser.add_argument("--date", default=date.today().isoformat(), help="release date (default: today)")
    parser.add_argument("--root", type=Path, default=ROOT, help="repository root holding .zenodo.json and CITATION.cff")
    parser.add_argument("--compare", nargs=2, type=Path, metavar=("OLD_LCI", "NEW_LCI"),
                        help="open lci directories, new built with --previous")
    args = parser.parse_args(argv)
    if not SEMVER.match(args.version):
        print(f"error: --version {args.version!r} is not a semantic version (MAJOR.MINOR.PATCH)", file=sys.stderr)
        return 1
    archive = args.out / "archive"
    archive.mkdir(parents=True, exist_ok=True)
    if args.compare:
        release_diff(*args.compare, archive)
    data = zenodo(args.root / ".zenodo.json", args.version, args.date)
    (archive / ".zenodo.json").write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (archive / "CITATION.cff").write_text(citation(args.root / "CITATION.cff", args.version, args.date, data["title"]), encoding="utf-8")
    (archive / "RELEASE_NOTES.md").write_text(release_notes(args.version, args.date, data["title"]), encoding="utf-8")
    print(f"drafted {archive / '.zenodo.json'}, {archive / 'CITATION.cff'} and {archive / 'RELEASE_NOTES.md'} for {args.version}: nothing was published")
    return 0


if __name__ == "__main__":
    sys.exit(main())
