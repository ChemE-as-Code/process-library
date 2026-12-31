# /// script
# requires-python = ">=3.12"
# dependencies = ["pyyaml", "chemicals==1.5.2"]
# ///
"""Report-only screens for the open background. See docs/background.md section 6."""

import argparse
import csv
import json
import math
import re
from collections import defaultdict
from pathlib import Path
from statistics import median

import yaml
from chemicals.elements import mass_fractions, simple_formula_parser

ROOT = Path(__file__).resolve().parents[1]
# ASSUMED review triggers, not physical limits or fitted benchmarks.
MASS = (0.8, 5.0)  # allow omissions and several kg of rejects or solvent
CARBON = (0, 0.1)  # relative closure error, allowing rounding and minor losses
ENERGY = (0, 100)  # kWh/kg combined, catch gross scale errors even for intensive routes
MIN_GROUP = 5  # leave at least four peers
MAD_LIMIT = 5  # raw median absolute deviations, conservative for small groups
FUELS = {"diesel", "fuel-oil", "gas-oil", "hard-coal", "natural-gas", "natural-gas-m3"}
# Service amounts describe throughput, even when billed per kilogram.
SERVICES = {
    "wastewater-treatment",
    "textile-wet-processing-synthetic",
    "inert-waste-landfill",
}
CHECKS = ("mass", "carbon", "energy", "gwp100")


def read(path):
    return yaml.load(
        path.read_text(), Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader)
    )


def number(value):
    result = float(value)
    if not math.isfinite(result):
        raise ValueError(f"nonfinite value {value}")
    return result


def fractions(registry):
    result = {}
    for chemical in registry["chemicals"]:
        formula = chemical.get("formula", "")
        fraction = None
        if re.fullmatch(r"(?:[A-Z][a-z]?\d*)+", formula):
            try:
                fraction = mass_fractions(simple_formula_parser(formula)).get("C", 0)
            except KeyError:
                pass  # pseudo-elements
        for key in (chemical["slug"], chemical["name"].lower()):
            if result.setdefault(key, fraction) != fraction:
                result[key] = None
    return result


def results(build):
    files = list(build.rglob("*-lcia-results.csv"))
    if len(files) != 1:
        raise ValueError("expected one *-lcia-results.csv")
    scores = {}
    with files[0].open(encoding="utf-8-sig", newline="") as stream:
        for row in csv.DictReader(stream):
            if row["indicator"] != "IPCC AR6 GWP100":
                continue
            code = row["code"]
            if code in scores:
                raise ValueError(f"duplicate result {code}")
            if row["value unit"] != "kg CO2-Eq per " + row["unit"]:
                raise ValueError(f"unexpected GWP100 unit for {code}")
            scores[code] = row["unit"], number(row["value"])
    if not any(code.startswith("open:") for code in scores):
        raise ValueError("no open GWP100 results")
    return scores


def inventory(activity, mappings, carbon, scores):
    mass = energy = incoming = emitted = 0.0
    material = has_energy = False
    unknown = carbon_gap = fuel = ""
    product = carbon.get(activity["reference_product"].lower())
    for item in activity.get("inputs", []):
        amount = number(item["amount"])
        key = item.get("use")
        if key:
            entry = mappings["technosphere"][key]
            target = entry.get("activity") or mappings["proxies"][entry["proxy"]]
            unit = target["unit"]
        else:
            dataset = item["dataset"]
            process = dataset["path"].split("/")[1]
            matches = [
                u
                for code, (u, _) in scores.items()
                if code.startswith(process + ":")
                and code.endswith(":" + dataset["product"])
            ]
            if len(matches) != 1:
                unknown = "missing or ambiguous dataset " + process
                continue
            unit = matches[0]
            key = process
            amount /= number(item.get("content", {}).get("fraction", 1))
        if key.startswith(("electricity", "heat-", "steam-")) and unit in (
            "kilowatt hour",
            "megajoule",
        ):
            has_energy = True
            energy += amount if unit == "kilowatt hour" else amount / 3.6
        elif key in SERVICES:
            continue
        elif key in FUELS:
            fuel = "fuel or feedstock: " + key
        elif unit == "kilogram":
            material = True
            mass += amount
            fraction = carbon.get(key) if "use" in item else None
            if fraction is None:
                carbon_gap = "unknown composition: " + key
            else:
                incoming += amount * fraction
        elif unit not in ("ton kilometer", "ton kilometre", "kilometer", "unit"):
            unknown = "unclassified input: " + key

    emissions = activity.get("emissions", [])
    for item in emissions:
        flow = item["flow"]
        # Commas can be part of the chemical identity (e.g. HFC-32).
        name = re.sub(r", (?:non-)?fossil$", "", flow["name"].lower())
        if name == "dinitrogen monoxide":
            name = "nitrous oxide"
        fraction = carbon.get(name)
        if fraction is None or flow["unit"] != "kilogram":
            carbon_gap = "unknown emission: " + name
        else:
            emitted += number(item["amount"]) * fraction
    if emissions and re.search(
        r"co[2₂]\s*[- ]?\s*e(?:q\w*)?\b|co[2₂].{0,40}equiv",
        str(activity),
        re.IGNORECASE,
    ):
        carbon_gap = "CO2e proxy possible"
    gap = unknown or ("" if material else "no material inputs")
    yield "mass", mass, MASS, gap
    yield (
        "energy",
        energy,
        ENERGY,
        unknown or ("" if has_energy else "no direct electricity or heat"),
    )
    output = (product or 0) + emitted
    scale = max(incoming, output)
    reason = gap or carbon_gap or fuel
    if product is None:
        reason = reason or "unknown product composition"
    if not scale:
        reason = reason or "no carbon"
    yield "carbon", abs(incoming - output) / (scale or 1), CARBON, reason


def check(root, build):
    scores = results(build)
    mappings = read(root / "lci/mappings.yaml")
    carbon = fractions(read(root / "chemicals/chemicals.yaml"))
    groups = defaultdict(list)
    records = {}
    for path in sorted((root / "lci/open").glob("*.yaml")):
        for a in read(path)["activities"]:
            code = "open:" + a["id"]
            if code not in scores:
                code += ":" + a["location"]
            if code in records:
                raise ValueError(f"duplicate activity {code}")
            records[code] = a
            if code in scores:
                unit, score = scores[code]
                if unit != a["unit"]:
                    raise ValueError(f"unit mismatch {code}")
                if unit == "kilogram":
                    groups[a["reference_product"]].append(score)
    if not records.keys() & scores.keys():
        raise ValueError("build does not match open activities")

    rows = []
    counts = {c: dict(assessed=0, flagged=0, **{"not assessed": 0}) for c in CHECKS}

    def add(check, value=None, limit=None, reason=""):
        status = "not assessed" if reason else "assessed"
        counts[check][status] += 1
        if not reason and not limit[0] <= value <= limit[1]:
            status = "flagged"
            counts[check][status] += 1
        rows.append(
            {
                "id": code,
                "check": check,
                "status": status,
                "reason": reason,
                "value": None if reason else value,
                "limit": limit,
            }
        )

    for code, a in records.items():
        if a["unit"] != "kilogram":
            for name in CHECKS:
                add(name, reason="non-kg product")
            continue
        for result in inventory(a, mappings, carbon, scores):
            add(*result)
        group = groups[a["reference_product"]]
        if code not in scores:
            add("gwp100", reason="missing build score")
        elif len(group) < MIN_GROUP:
            add("gwp100", reason=f"group size {len(group)} < {MIN_GROUP}")
        else:
            center = median(group)
            width = MAD_LIMIT * median(abs(x - center) for x in group)
            add("gwp100", scores[code][1], (center - width, center + width))
    return {"counts": counts, "rows": rows}


def markdown(report):
    lines = ["| Check | Assessed | Flagged | Not assessed |", "|---|---:|---:|---:|"]
    for name, counts in report["counts"].items():
        lines.append(
            f"| {name} | {counts['assessed']} | {counts['flagged']} | {counts['not assessed']} |"
        )
    lines += [
        "",
        "| Activity | Check | Status | Value | Limits | Reason |",
        "|---|---|---|---|---|---|",
    ]
    for row in report["rows"]:
        if row["status"] != "assessed":
            if row["reason"]:
                row = dict(row, value="", limit="")
            lines.append(
                "| {id} | {check} | {status} | {value} | {limit} | {reason} |".format(
                    **row
                )
            )
    return "\n".join(lines) + "\n"


def main(argv=None, root=ROOT):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--build", required=True, type=Path)
    parser.add_argument("--json", type=Path)
    parser.add_argument("--markdown", type=Path)
    parser.add_argument("--strict", action="store_true")
    args = parser.parse_args(argv)
    outputs = [p.resolve() for p in (args.json, args.markdown) if p]
    if len(set(outputs)) != len(outputs):
        parser.error("choose separate report paths")
    for path in outputs:
        if path.is_relative_to(args.build.resolve()):
            parser.error("write reports outside the build directory")
        if path.is_relative_to(root.resolve()) and path.suffix in (".yaml", ".yml"):
            parser.error("cannot overwrite library YAML")
    try:
        report = check(root, args.build)
        if args.json:
            args.json.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n")
        if args.markdown:
            args.markdown.write_text(markdown(report))
        if not args.json and not args.markdown:
            print(markdown(report), end="")
    except (
        OSError,
        ValueError,
        KeyError,
        TypeError,
        IndexError,
        yaml.YAMLError,
        csv.Error,
        ZeroDivisionError,
    ) as error:
        parser.error(str(error))
    return int(args.strict and any(c["flagged"] for c in report["counts"].values()))


if __name__ == "__main__":
    raise SystemExit(main())
