# /// script
# requires-python = ">=3.12"
# dependencies = ["pyyaml==6.0.3", "jsonschema"]
# ///
"""Recompute the FOSSEE feed intensities from the cited ratios and plant exchanges."""

import argparse
import csv
import json
from pathlib import Path
import sys

import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import benchmarks


def compare():
    bands = yaml.safe_load((HERE / "bands.yaml").read_text())["bands"]
    pairs = yaml.safe_load((HERE / "pairs.yaml").read_text())
    rows = []
    for pair in pairs["pairs"]:
        path = ROOT / "processes" / pair["process"] / "lca/inventory.csv"
        with path.open(newline="") as stream:
            # Plant rates precede allocation to co-products.
            rates = {r["key"]: (float(r["plant"]), "kg/h") for r in csv.DictReader(stream)
                     if r["plant_unit"] == "kg/h"}
        value, units = benchmarks.compute(pair["library"], rates)
        if units:
            raise ValueError(pair["library"])
        external = pair["kg_per_kg"]
        delta = (value - external) / abs(external)
        band = next(b["id"] for b in bands if abs(delta) <= b.get("max", float("inf")))
        rows.append(dict(fossee=pair["fossee"], process=pair["process"], expression=pair["library"],
                         library=value, external=external, difference=delta, band=band,
                         explanation=pairs.get("explanations", {}).get(pair["fossee"], "")))
    return rows


def markdown(rows):
    lines = ["# Fresh feed per kg of product", "",
             "Plant rates before allocation, kg/kg. Difference is relative to FOSSEE. "
             "See [pairs](pairs.yaml) for feed bases, stream tags and sources and "
             "[screening](README.md) for exclusions. These are model comparisons.", "",
             "| No. | Process | Library expression | Library | FOSSEE | Difference | Band |",
             "|---:|---|---|---:|---:|---:|---|"]
    for r in rows:
        lines.append("| {fossee} | {process} | {expression} | {library:.4g} | {external:.4g} "
                     "| {difference:+.1%} | {band} |".format(**r))
    lines.extend(["", "## Large differences", ""])
    for r in rows:
        if r["band"] == "large":
            lines.append(f"- **{r['fossee']}** {r['explanation'] or 'Unexplained'}")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    rows = compare()
    for suffix, data in [("md", markdown(rows)), ("json", json.dumps(rows, indent=2) + "\n")]:
        path = HERE / f"comparison.{suffix}"
        if args.check:
            if not path.exists() or path.read_text() != data:
                sys.exit(f"Stale {path}")
        else:
            path.write_text(data)
