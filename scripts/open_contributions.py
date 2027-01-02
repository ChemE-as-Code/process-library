# /// script
# requires-python = ">=3.12"
# dependencies = ["openpyxl>=3.1", "scipy>=1.11"]
# ///
"""Rank open background activities by GWP100 across Atlas functional units."""

import argparse
import json
import math
from pathlib import Path

from scipy.sparse import eye, lil_matrix
from scipy.sparse.linalg import spsolve

from check_open_background import read_build
import lci_results
from cheme_as_code_lci.flows import read_workbook_tables


def rank(nodes, method):
    factors = {r["flow uuid"]: float(r["factor"]) for r in method if r["indicator"] == "gwp100"}
    plants = {c: n.activity.row["atlas process"] for c, n in nodes.items() if "atlas process" in n.activity.row}
    if not factors or not plants:
        raise ValueError("Expected GWP100 factors and Atlas process activities")

    # Dual of lci_results.scores: solve once for the combined demand. Charging each
    # supplier only its own flows keeps upstream emissions from counting twice.
    index = {c: i for i, c in enumerate(nodes)}
    inputs = lil_matrix((len(nodes), len(nodes)))
    for code, node in nodes.items():
        if node.background:
            raise ValueError(f"{code}: external background in open build")
        for provider, amount in node.inputs.items():
            inputs[index[provider], index[code]] = amount
    supply = spsolve(eye(len(nodes), format="csc") - inputs.tocsc(), [float(c in plants) for c in nodes])
    impacts = {}
    reached = {c: set() for c, n in nodes.items() if "atlas open" in n.activity.row}
    for code, node in nodes.items():
        direct = math.fsum(factors.get(flow, 0) * amount for flow, amount in node.flows.items())
        impacts[code] = float(supply[index[code]]) * direct

    # Reach is structural, even when a purchase and credit cancel.
    for root, process in plants.items():
        seen, stack = set(), [root]
        while stack:
            code = stack.pop()
            if code in seen:
                continue
            seen.add(code)
            if code in reached:
                reached[code].add(process)
            stack.extend(c for c, amounts in nodes[code].input_amounts.items() if any(amounts))

    # Sparse elimination may leave roundoff on structurally unreachable rows.
    for code, processes in reached.items():
        if not processes:
            impacts[code] = 0.0

    total = math.fsum(impacts.values())
    if not math.isfinite(total) or not total:
        raise ValueError("Cumulative shares need a finite, nonzero total GWP100")
    rows = []
    cumulative = 0.0
    for code in sorted(reached, key=lambda c: (-impacts[c], c)):
        value = impacts[code]
        cumulative += value
        rows.append(dict(code=code, gwp100_kg_co2e=float(f"{value:.6g}"), processes=len(reached[code]),
                         cumulative_share=round(cumulative / total, 4)))
    return dict(total_gwp100_kg_co2e=round(total, 3), activities=rows)


def markdown(report):
    lines = ["| Open activity | GWP100 (kg CO2e) | Processes | Cumulative share |", "|---|---:|---:|---:|"]
    for row in report["activities"]:
        lines.append(f"| `{row['code']}` | {row['gwp100_kg_co2e']:.6g} | {row['processes']} | {row['cumulative_share']:.2%} |")
    return "\n".join(lines) + "\n"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--build", required=True, type=Path)
    parser.add_argument("--json", type=Path)
    parser.add_argument("--markdown", type=Path)
    args = parser.parse_args(argv)
    build = read_build(args.build)
    nodes = lci_results.network(build.activities, build.database)
    report = rank(nodes, read_workbook_tables(build.path)["method"])
    if args.json:
        args.json.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    if args.markdown:
        args.markdown.write_text(markdown(report), encoding="utf-8")
    elif not args.json:
        print(markdown(report), end="")


if __name__ == "__main__":
    main()
