# /// script
# requires-python = ">=3.12,<3.15"
# dependencies = ["openpyxl>=3.1", "numpy>=1.26", "scipy>=1.11", "bw2io>=0.9", "bw2data>=4.0", "bw2calc>=2.0"]
# ///
"""Check that the open background variant is complete: the database solves without licensed data (#1789).

    uv run scripts/build_lci.py --library . --out dist-open --background open
    uv run scripts/check_open_background.py --build dist-open [--json report.json] [--markdown report.md] [--strict]

Reads the workbook of a finished ``build_lci.py --background open`` (it changes nothing in the build)
and reports (docs/background.md, section 4):

- every exchange that does not resolve: ``gap`` (an ``atlas gap``: a mapping gap or an entry without an
  open target), ``route`` (a market's route without an Atlas process, ADR 0047, also an ``atlas gap``),
  ``background`` (it names an activity of a background outside the open database) or ``unlinked`` (it
  names an activity or an elementary flow the database does not have);
- the technosphere matrix, products by activities: whether it is square and non-singular, and the
  activities involved when it is not. Unresolved exchanges are not in the matrix;
- per activity and per dataset, the share of exchanges that resolve through the whole chain. Numerator:
  exchanges linked to an elementary flow, or to an activity whose own chain has no unresolved exchange
  at any depth. Denominator: every exchange but the reference product, each counted as 1 whatever its
  amount. A dataset's co-products carry the same exchanges, so per dataset each exchange key counts
  once, and resolves only when it does in every co-product;
- whether ``cheme_as_code_lci.install()`` writes the database into an empty temporary Brightway project
  with no background, and whether bw2calc solves it for one activity. The gaps left out for that are
  counted in the report.

Report only by default: exit 0 whatever is found; ``--strict`` exits 1 on any finding. An input that is
not a finished open build, or a crash, exits non-zero in both. No impact result is written.
"""

from __future__ import annotations

import argparse
import json
import math
import os
import subprocess
import sys
import tempfile
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path
from types import SimpleNamespace
from typing import Any

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "python")]

import lci_results  # noqa: E402

SCHEMA = "cheme-as-code/open-background-check/v1"
#: why an exchange does not resolve
KINDS = {
    "gap": "atlas gap: no mapping, or no open target",
    "route": "atlas gap of a market: a route without an Atlas process (ADR 0047)",
    "background": "names an activity of a background outside the open database",
    "unlinked": "names an activity or elementary flow the database does not have",
}
#: below this ratio of the smallest to the largest singular value (rows and columns scaled) a block is singular
SINGULAR = 1e-12


class CheckError(Exception):
    """The input is not a finished open background build."""


@dataclass
class Build:
    path: Path
    database: str
    activities: list[Any]
    #: UUIDs of the open flow list
    flows: set[str]


# --- the workbook ----------------------------------------------------------------------------


def _blocks(rows: list[tuple]) -> list[SimpleNamespace]:
    """The activities of a sheet (bw2io's layout): ``Activity``, metadata, ``Exchanges``, a header
    and the exchanges up to an empty row."""
    found: list[SimpleNamespace] = []
    columns: list[str] | None = None
    in_exchanges = False
    for row in rows:
        if not any(v is not None for v in row):
            in_exchanges = False
        elif in_exchanges:
            if columns is None:
                columns = [str(c) for c in row if c is not None]
            else:
                found[-1].exchanges.append({c: v for c, v in zip(columns, row, strict=False) if v is not None})
        elif row[0] == "Activity":
            found.append(SimpleNamespace(row={"name": row[1]}, exchanges=[]))
        elif row[0] == "Exchanges":
            in_exchanges, columns = True, None
        elif found and len(row) > 1:
            found[-1].row[str(row[0])] = row[1]
    return found


def read_build(path: Path) -> Build:
    """The activities and the open flow list of a build folder, its ``lci/`` or its workbook."""
    from cheme_as_code_lci import flows as fl
    from cheme_as_code_lci.install import resolve
    from openpyxl import load_workbook

    try:
        path = resolve(path)
    except (FileNotFoundError, ValueError) as error:
        raise CheckError(str(error)) from error
    book = load_workbook(path, read_only=True, data_only=True)
    activities: list[SimpleNamespace] = []
    meta: dict[str, Any] = {}
    try:
        for sheet in book:
            rows = list(sheet.iter_rows(values_only=True))
            if not rows or rows[0][0] == "skip":
                continue
            if rows[0][0] == "Database":
                meta = {str(r[0]): r[1] for r in rows if len(r) > 1 and r[0] is not None}
            else:
                activities += _blocks(rows)
    finally:
        book.close()
    if meta.get("atlas background profile") != "open":
        raise CheckError(f"{path}: not an open background build (build_lci.py --background open)")
    if not activities:
        raise CheckError(f"{path}: no activities")
    table = fl.read_workbook_tables(path).get("elementary_flows") or []
    return Build(path, str(meta["Database"]), activities, {str(r["uuid"]) for r in table})


# --- links and the technosphere matrix ---------------------------------------------------------


def _productions(activity: Any) -> list[dict]:
    return [e for e in activity.exchanges if e.get("type") == "production"]


def _others(activity: Any) -> list[dict]:
    return [e for e in activity.exchanges if e.get("type") != "production"]


def classify(entry: dict, codes: dict[tuple, str], db_name: str, flows: set[str]) -> tuple[str, str]:
    """What an exchange links to: ("activity", code) or ("flow", uuid); else its kind of ``KINDS``
    and the reason. A market's route is told from another gap as ``lci_results.network`` does."""
    if entry.get("atlas gap"):
        route = str(entry.get("atlas key") or "").startswith("route:")
        return ("route" if route else "gap"), str(entry["atlas gap"])
    if entry.get("type") == "biosphere":
        uuid = str(entry.get("atlas flow uuid") or "")
        if uuid in flows:
            return "flow", uuid
        return "unlinked", f"elementary flow {uuid or '(no UUID)'} is not in the open flow list"
    try:
        code = lci_results.provider(entry, codes, db_name)
    except lci_results.NetworkError:
        wanted = entry.get("atlas activity") or entry.get("name")
        return "unlinked", f"no activity {wanted!r} of this product, location and unit in {db_name}"
    if code is None:
        where = entry.get("database") or "a background linked by name"
        return "background", f"{entry.get('name')!r} [{entry.get('location')}] of {where}"
    return "activity", code


def _components(count: int, edges: list[tuple[int, int]]) -> list[list[int]]:
    """Strongly connected components of the graph, as lists of indices."""
    import numpy as np
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import connected_components

    rows, cols = zip(*edges, strict=True) if edges else ((), ())
    graph = coo_matrix((np.ones(len(rows)), (rows, cols)), shape=(count, count))
    _, labels = connected_components(graph, directed=True, connection="strong")
    groups: dict[int, list[int]] = defaultdict(list)
    for index, label in enumerate(labels):
        groups[int(label)].append(index)
    return list(groups.values())


def _null_members(block: Any) -> list[int] | None:
    """None for a regular square block; for a singular one, the columns that take part in its null
    space. Rows and columns are scaled first: their units (kg, kWh, t km) differ by orders of magnitude."""
    import numpy as np

    scaled = block.astype(float).copy()
    for _ in range(5):
        for axis in (1, 0):
            top = np.abs(scaled).max(axis=axis, keepdims=True)
            scaled = scaled / np.sqrt(np.where(top > 0, top, 1.0))
    _, values, vh = np.linalg.svd(scaled)
    null = values <= SINGULAR * max(values[0], 1e-300)
    if not null.any():
        return None
    weight = np.abs(vh[null]).max(axis=0)
    return [int(i) for i in np.flatnonzero(weight > 1e-6 * weight.max())]


def check_matrix(activities: list[Any], links: dict[str, list[tuple[dict, str, str]]]) -> dict:
    """The technosphere matrix: a row per product (the distinct identities of the production
    exchanges), a column per activity. Square: every activity makes exactly one product no other
    makes. Singular: a loop of activities (a strongly connected block of the matrix) that can net to
    nothing, or an activity that makes nothing. The activities involved are named. Read from the
    workbook, not from Brightway, which assumes a production of 1 for an activity that states none."""
    import numpy as np

    codes = [a.row["code"] for a in activities]
    makers: dict[tuple, list[str]] = defaultdict(list)
    problems = []
    for activity in activities:
        code, made = activity.row["code"], _productions(activity)
        for entry in made:
            makers[lci_results.identity(entry)].append(code)
        if len(made) != 1:
            problems.append({"activity": code, "problem": f"{len(made)} production exchanges, not 1"})
        elif lci_results.identity(made[0]) != lci_results.identity(activity.row):
            problems.append({"activity": code, "problem": "its production exchange names another product than the activity"})
    for product, by in makers.items():
        if len(by) > 1:
            problems += [{"activity": c, "problem": f"makes {product[1]!r} [{product[2]}] as {len(by) - 1} other production exchange(s) do"} for c in by]
    result: dict[str, Any] = {"products": len(makers), "activities": len(codes), "square": not problems, "not_square": problems, "singular": None, "singular_blocks": []}
    if problems:
        return result  # without one product per activity there is no square matrix to test

    index = {c: i for i, c in enumerate(codes)}
    column: list[dict[int, float]] = []
    for activity in activities:
        amounts: dict[int, float] = defaultdict(float)
        amounts[index[activity.row["code"]]] += float(_productions(activity)[0]["amount"])
        for entry, kind, target in links[activity.row["code"]]:
            if kind == "activity":
                amounts[index[target]] -= float(entry["amount"])
        column.append(amounts)
    # block triangular over the strongly connected components: singular exactly when a diagonal block is
    edges = [(i, j) for j, amounts in enumerate(column) for i, value in amounts.items() if value and i != j]
    for members in _components(len(codes), edges):
        place = {i: n for n, i in enumerate(members)}
        block = np.zeros((len(members), len(members)))
        for i, n in place.items():
            for row, value in column[i].items():
                if row in place:
                    block[place[row], n] = value
        if len(members) == 1:
            # 1 x 1: zero against what the activity makes and takes of its own product
            own = abs(float(_productions(activities[members[0]])[0]["amount"]))
            null = [0] if abs(block[0, 0]) <= SINGULAR * own else None
        else:
            null = _null_members(block)
        if null is not None:
            result["singular_blocks"].append(sorted(codes[members[n]] for n in null))
    result["singular"] = bool(result["singular_blocks"])
    result["singular_blocks"].sort()
    return result


# --- shares ------------------------------------------------------------------------------------


def unresolved_chains(links: dict[str, list[tuple[dict, str, str]]]) -> dict[str, set[str]]:
    """Per activity with an unresolved exchange of its own, the activities whose supply chain reaches
    it, itself included. Their union is every activity that does not resolve fully."""
    consumers: dict[str, set[str]] = defaultdict(set)
    for code, found in links.items():
        for _, kind, target in found:
            if kind == "activity":
                consumers[target].add(code)
    reached: dict[str, set[str]] = {}
    for code, found in links.items():
        if any(kind in KINDS for _, kind, _ in found):
            reached[code], todo = {code}, [code]
            while todo:
                new = consumers[todo.pop()] - reached[code]
                reached[code] |= new
                todo += new
    return reached


def _share(resolved: int, total: int) -> float:
    return resolved / total if total else 1.0


def _kind_of(activity: Any) -> str:
    """dataset, or market, proxy, open: the prefix of the code."""
    head = activity.row["code"].split(":", 1)[0]
    return head if head in ("market", "proxy", "open") and not activity.row.get("atlas dataset") else "dataset"


def _dataset_of(activity: Any) -> str:
    """``<process>:<dataset>`` of a plant dataset's activity; another activity stands for itself."""
    row = activity.row
    return f"{row['atlas process']}:{row['atlas dataset']}" if row.get("atlas dataset") else row["code"]


def analyse(activities: list[Any], db_name: str, flows: set[str]) -> dict:
    """Everything but the Brightway install (``report`` keys ``findings``, ``matrix``, ``shares``)."""
    counted = Counter(a.row["code"] for a in activities)
    if doubles := sorted(c for c, n in counted.items() if n > 1):
        raise CheckError(f"activity code(s) used twice: {', '.join(doubles)}")
    codes = {lci_results.identity(a.row): a.row["code"] for a in activities}
    links = {a.row["code"]: [(e, *classify(e, codes, db_name, flows)) for e in _others(a)] for a in activities}
    reached = unresolved_chains(links)
    broken = set().union(*reached.values())

    findings, by_activity = [], []
    datasets: dict[str, dict] = {}
    distinct: set[tuple] = set()  # (kind, dataset, exchange) of the findings
    for activity in activities:
        code, group, kind = activity.row["code"], _dataset_of(activity), _kind_of(activity)
        entry = datasets.setdefault(group, {"kind": kind, "activities": 0, "keys": {}})
        entry["activities"] += 1
        resolved = 0
        seen: Counter = Counter()
        for exchange, link, target in links[code]:
            key = str(exchange.get("atlas key") or exchange.get("name") or "")
            good = link == "flow" or (link == "activity" and target not in broken)
            resolved += good
            seen[key] += 1  # a key used twice in one activity is two exchanges
            slot = (key, seen[key])
            entry["keys"][slot] = entry["keys"].get(slot, True) and good
            if link in KINDS:
                distinct.add((link, group, slot))
                findings.append({
                    "activity": code, "dataset": group, "key": key, "kind": link, "reason": target,
                    "type": exchange.get("type"), "amount": exchange.get("amount"), "unit": exchange.get("unit"),
                })
        total = len(links[code])
        by_activity.append({
            "activity": code, "kind": kind, "exchanges": total, "resolved": resolved, "share": _share(resolved, total),
            "direct_findings": sum(link in KINDS for _, link, _ in links[code]), "chain_resolves": code not in broken,
        })
    by_dataset = []
    for group, entry in datasets.items():
        total, resolved = len(entry["keys"]), sum(entry["keys"].values())
        by_dataset.append({"dataset": group, "kind": entry["kind"], "activities": entry["activities"], "exchanges": total, "resolved": resolved, "share": _share(resolved, total)})
    order = list(KINDS)
    findings.sort(key=lambda f: (order.index(f["kind"]), f["activity"], f["key"]))
    by_activity.sort(key=lambda r: (r["share"], r["activity"]))
    by_dataset.sort(key=lambda r: (r["share"], r["dataset"]))
    return {
        "findings": findings,
        "counts": {
            "activities": len(activities),
            "exchanges": sum(len(v) for v in links.values()),
            "unresolved": {k: sum(f["kind"] == k for f in findings) for k in KINDS},
            # a gap of a multi-output dataset is in the activity of every co-product
            "unresolved_dataset_exchanges": {k: sum(d[0] == k for d in distinct) for k in KINDS},
            "activities_with_unresolved_exchanges": len(reached),
            "activities_resolving_fully": len(activities) - len(broken),
        },
        # how many activities' chains each activity with an unresolved exchange breaks, most first
        "sources": sorted(({"activity": c, "breaks": len(r)} for c, r in reached.items()), key=lambda s: (-s["breaks"], s["activity"])),
        "matrix": check_matrix(activities, links),
        "shares": {"datasets": by_dataset, "activities": by_activity},
    }


# --- the install into an empty Brightway project -------------------------------------------------


def _solve_target(analysis: dict) -> str:
    """The activity to solve for: a plant dataset's whose chain resolves fully, with the most
    exchanges; else one of another kind; else whatever has the highest share."""
    rows = analysis["shares"]["activities"]
    return max(rows, key=lambda r: (r["chain_resolves"], r["kind"] == "dataset", r["share"], r["exchanges"], r["activity"]))["activity"]


def install_and_solve(workbook: Path, code: str) -> dict:
    """Runs in a process of its own with an empty BRIGHTWAY2_DIR (``brightway``): install with the
    gaps left out, then solve one unit of *code*. Only an error of the solve is a finding; an error of
    the installer other than unlinked exchanges is a crash."""
    import bw2calc as bc
    import bw2data as bd
    from cheme_as_code_lci import install

    bd.projects.set_current("open-background-check")
    if before := sorted(bd.databases):
        raise RuntimeError(f"the temporary Brightway project is not empty: {before}")
    report = install(workbook, leave_out_gaps=True)
    result: dict[str, Any] = {
        "installed": report.written, "databases": sorted(bd.databases), "gaps_left_out": len(report.gaps_left_out),
        "routes_left_out": len(report.route_gaps), "unlinked": [{k: u.get(k) for k in ("activity", "atlas key", "name", "type")} for u in report.unlinked],
        "solved_for": code, "solved": False, "error": None,
    }
    if not report.written:
        result["error"] = f"not installed: {len(report.unlinked)} unlinked exchange(s)"
        return result
    try:
        lca = bc.LCA({bd.get_node(database=report.database, code=code): 1.0})
        lca.lci()
        supply = [float(v) for v in lca.supply_array]
        # a singular matrix may give a warning and a useless vector instead of an error
        residual = float(abs(lca.technosphere_matrix @ lca.supply_array - lca.demand_array).max())
        if not all(map(math.isfinite, supply)) or not residual <= 1e-6 * max(1.0, *map(abs, supply)):
            raise ArithmeticError(f"no finite solution (residual {residual:.3g})")
        result["solved"] = True
    except Exception as error:  # bw2calc and the sparse solver raise their own errors
        result["error"] = f"{type(error).__name__}: {error}"
    return result


def brightway(workbook: Path, code: str) -> dict:
    """``install_and_solve`` in a new process: bw2data reads BRIGHTWAY2_DIR when it is imported, and the
    user's own projects are never touched."""
    with tempfile.TemporaryDirectory(prefix="atlas-open-check-") as folder:
        out, projects = Path(folder) / "result.json", Path(folder) / "brightway"
        projects.mkdir()
        done = subprocess.run(
            [sys.executable, str(Path(__file__).resolve()), "--build", str(workbook), "--brightway-worker", str(out), code],
            env={**os.environ, "BRIGHTWAY2_DIR": str(projects)}, capture_output=True, text=True, check=False,
        )
        if done.returncode or not out.is_file():
            raise RuntimeError(f"the Brightway install crashed (exit {done.returncode}):\n{done.stdout[-2000:]}\n{done.stderr[-6000:]}")
        return json.loads(out.read_text(encoding="utf-8"))


# --- the report --------------------------------------------------------------------------------


def check(path: Path) -> dict:
    build = read_build(path)
    analysis = analyse(build.activities, build.database, build.flows)
    analysis["brightway"] = brightway(build.path, _solve_target(analysis))
    return {"schema": SCHEMA, "database": build.database, "complete": complete(analysis), **analysis}


def complete(report: dict) -> bool:
    """No finding of any kind: what ``--strict`` asks."""
    matrix, installed = report["matrix"], report["brightway"]
    return not report["findings"] and matrix["square"] and matrix["singular"] is False and installed["installed"] and installed["solved"]


def _table(header: list[str], rows: list[list[Any]]) -> list[str]:
    def cell(value: Any) -> str:
        return " ".join(str(value).split()).replace("|", "\\|")

    return ["| " + " | ".join(header) + " |", "|" + "---|" * len(header), *("| " + " | ".join(map(cell, r)) + " |" for r in rows)]


def markdown(report: dict, limit: int | None = None) -> str:
    """The readable summary. *limit*: the most rows per list (None: all); a cut list says so."""
    counts, matrix, installed = report["counts"], report["matrix"], report["brightway"]

    def cut(rows: list) -> tuple[list, list[str]]:
        if limit is None or len(rows) <= limit:
            return rows, []
        return rows[:limit], ["", f"{len(rows) - limit} more in the JSON report."]

    datasets = [r for r in report["shares"]["datasets"] if r["kind"] == "dataset"]
    total, resolved = sum(r["exchanges"] for r in datasets), sum(r["resolved"] for r in datasets)
    if matrix["square"]:
        state = "square, " + ("**singular**" if matrix["singular"] else "non-singular")
    else:
        state = "**not square**; singularity not tested"
    lines = [
        f"## Open background completeness: {'complete' if report['complete'] else 'not complete'}", "",
        f"Database `{report['database']}`: {counts['activities']} activities, {counts['exchanges']} exchanges without the reference products.", "",
        *_table(["unresolved exchanges", "in activities", "distinct in datasets"],
                [[f"{k}: {text}", counts["unresolved"][k], counts["unresolved_dataset_exchanges"][k]] for k, text in KINDS.items()]), "",
        f"- Technosphere matrix: {matrix['products']} products x {matrix['activities']} activities, {state}.",
        f"- Empty Brightway project, no background: {'installed' if installed['installed'] else '**not installed**'}"
        f" ({', '.join(installed['databases']) or 'no database'}), with {installed['gaps_left_out']} gap(s) and {installed['routes_left_out']} market route(s) left out;"
        f" {'solved' if installed['solved'] else '**not solved**'} for `{installed['solved_for']}`" + (f" ({installed['error']})" if installed["error"] else "") + ".",
        f"- Supply chains without an unresolved exchange: {counts['activities_resolving_fully']} of {counts['activities']} activities.",
        f"- Plant datasets: {resolved} of {total} exchanges ({100 * _share(resolved, total):.1f} %) resolve through the whole chain;"
        f" {sum(r['resolved'] == r['exchanges'] for r in datasets)} of {len(datasets)} datasets fully.",
    ]
    if matrix["not_square"]:
        rows, more = cut(matrix["not_square"])
        lines += ["", "### Matrix not square", "", *_table(["activity", "problem"], [[r["activity"], r["problem"]] for r in rows]), *more]
    if matrix["singular_blocks"]:
        rows, more = cut(matrix["singular_blocks"])
        lines += ["", "### Matrix singular", "", "Activities that together can net to nothing:", "", *(f"- {', '.join(f'`{c}`' for c in block)}" for block in rows), *more]
    if installed["unlinked"]:
        rows, more = cut(installed["unlinked"])
        lines += ["", "### Unlinked at install", "", *_table(["activity", "key", "name"], [[u["activity"], u["atlas key"], u["name"]] for u in rows]), *more]
    if report["sources"]:
        rows, more = cut(report["sources"])
        lines += ["", "### Activities whose unresolved exchanges break the most chains", "",
                  *_table(["activity", "chains that reach it"], [[r["activity"], r["breaks"]] for r in rows]), *more]
    if report["findings"]:
        rows, more = cut(report["findings"])
        lines += ["", "### Unresolved exchanges", "", *_table(["kind", "activity", "exchange", "reason"], [[f["kind"], f["activity"], f["key"], f["reason"]] for f in rows]), *more]
    partial = [r for r in datasets if r["resolved"] < r["exchanges"]]
    if partial:
        rows, more = cut(partial)
        lines += ["", "### Share per plant dataset, lowest first", "",
                  *_table(["dataset", "resolved", "exchanges", "share"], [[r["dataset"], r["resolved"], r["exchanges"], f"{100 * r['share']:.0f} %"] for r in rows]), *more]
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check that the open background variant is complete (docs/background.md, section 4).")
    parser.add_argument("--build", type=Path, required=True, help="the --out folder of build_lci.py --background open (or its lci/, or the workbook)")
    parser.add_argument("--json", type=Path, help="write the whole report here")
    parser.add_argument("--markdown", type=Path, help="write the readable report, every row, here")
    parser.add_argument("--limit", type=int, default=20, help="rows per list in the printed summary (default 20)")
    parser.add_argument("--strict", action="store_true", help="exit 1 on any finding (default: report only)")
    parser.add_argument("--brightway-worker", nargs=2, metavar=("OUT", "CODE"), help=argparse.SUPPRESS)
    args = parser.parse_args(argv)
    if args.brightway_worker:
        out, code = args.brightway_worker
        Path(out).write_text(json.dumps(install_and_solve(args.build, code)), encoding="utf-8")
        return 0
    try:
        report = check(args.build)
    except CheckError as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    if args.json:
        args.json.write_text(json.dumps(report, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    if args.markdown:
        args.markdown.write_text(markdown(report), encoding="utf-8")
    print(markdown(report, args.limit))
    return 1 if args.strict and not report["complete"] else 0


if __name__ == "__main__":
    sys.exit(main())
