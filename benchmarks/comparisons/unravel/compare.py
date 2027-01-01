# /// script
# requires-python = ">=3.12"
# dependencies = [
#     "pyyaml==6.0.3",
#     "jsonschema",
# ]
# ///
"""Compare library LCI datasets with the UNRAVEL process datasheets (ADR 0080).

Run from the repository root, with core's units installed as in CI:

    uv run --with "$CORE" benchmarks/comparisons/unravel/compare.py          # writes the result
    uv run --with "$CORE" benchmarks/comparisons/unravel/compare.py --check  # stale stored result?

For every pair of pairs.yaml it computes each KPI on the library dataset
(processes/<id>/lca/dataset*.yaml, the exchanges) and on the workbook's extracted values
(reference.json), with the KPI registry's expression language and unit conversion
(scripts/benchmarks.py), takes the relative difference (library - external) / |external| and
places it in a band of bands.yaml. It writes comparison.json and comparison.md. A KPI in a band
that needs an explanation and has none in pairs.yaml is listed as unexplained; a `derived` KPI
and every KPI of a pair whose route differs are reported but not counted.

Exits 1 when a pair does not resolve (a dataset, exchange, stream or utility missing), and with
--check when the stored result differs from a fresh one.
"""

from __future__ import annotations

import argparse
import json
import math
import re
import subprocess
import sys
from pathlib import Path
from typing import Any

import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import benchmarks  # noqa: E402

KEY_CHARS = re.compile(r"[^A-Za-z0-9_.\-]+")  # as extract.py's slug
DIGITS = 4  # significant digits stored; --check compares at this precision


def slug(name: str) -> str:
    return KEY_CHARS.sub("_", name).strip("_")


def load_yaml(path: Path) -> Any:
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def library_datasets(root: Path) -> dict[tuple[str, str], dict]:
    found = {}
    for path in sorted((root / "processes").glob("*/lca/dataset*.yaml")):
        data = load_yaml(path)
        if isinstance(data, dict) and data.get("id"):
            found[(path.parents[1].name, data["id"])] = data
    return found


def library_amounts(dataset: dict) -> dict[str, tuple[float, str]]:
    return {e["key"]: (e["amount"], e["unit"]) for e in dataset.get("exchanges", []) if isinstance(e, dict) and "key" in e}


def external_amounts(workbook: dict) -> tuple[dict[str, tuple[float, str]], set[str]]:
    """Expression keys of one workbook: raw:/product:/waste: streams in kg, utility: net duties
    in MJ, indicator:direct-co2 in kg (all per year). A key two streams share is ambiguous."""
    amounts: dict[str, tuple[float, str]] = {}
    ambiguous: set[str] = set()
    for stream in workbook["streams"]:
        key = f"{stream['section']}:{slug(stream['name'])}"
        if key in amounts:
            ambiguous.add(key)
        amounts[key] = (stream["amount"], "kg")
    for utility in workbook["utilities"]:
        key = f"utility:{slug(utility['name'])}"
        if key in amounts:
            ambiguous.add(key)
        if utility["net"] is None:
            continue  # no net in the workbook: a KPI that uses it is reported as missing, never 0
        amounts[key] = (utility["net"], "MJ")
    co2 = next((v for k, v in workbook["indicators"].items() if k.lower().startswith("direct co2 emissions")), None)
    if co2 is not None:
        amounts["indicator:direct-co2"] = (co2 * 1.0e6, "kg")  # kt/a
    return amounts, ambiguous


def keys_of(expression: str) -> list[str]:
    return [value for kind, value in benchmarks.tokens(expression) if kind == "key"]


def evaluate(expression: str, amounts: dict[str, tuple[float, str]], unit: str) -> float:
    raw, units = benchmarks.compute(expression, amounts)
    value = benchmarks.convert(raw, units, unit)
    if value is None:
        raise benchmarks.ExpressionError(f"{benchmarks.unit_text(units)} to {unit} needs core's foundation.units")
    return value


def band_of(difference: float | None, bands: dict) -> str:
    if difference is None:
        return "external-zero"
    for band in bands["bands"]:
        if "max" not in band or abs(difference) <= band["max"]:
            return band["id"]
    raise ValueError("bands.yaml has no open last band")


def rounded(value: float | None) -> float | None:
    if value is None or value == 0 or not math.isfinite(value):
        return value
    return round(value, DIGITS - 1 - int(math.floor(math.log10(abs(value)))))


def resolve(root: Path = ROOT) -> tuple[list[dict], list[str]]:
    """The comparison rows and the problems that stop it (missing datasets and keys)."""
    pairs = load_yaml(HERE / "pairs.yaml")
    bands = load_yaml(HERE / "bands.yaml")
    reference = json.loads((HERE / "reference.json").read_text(encoding="utf-8"))
    workbooks = {(w["record"], w["workbook"]): w for w in reference["workbooks"]}
    datasets = library_datasets(root)
    explanations = pairs.get("explanations") or {}
    rows, problems = [], []
    for pair in pairs["pairs"]:
        at = f"pairs.yaml {pair['id']}"
        workbook = workbooks.get((pair["record"], pair["workbook"]))
        dataset = datasets.get((pair["process"], pair["dataset"]))
        if workbook is None:
            problems.append(f"{at}: no workbook {pair['workbook']} of record {pair['record']} in reference.json")
        if dataset is None:
            problems.append(f"{at}: no dataset {pair['dataset']} in processes/{pair['process']}/lca/")
        if workbook is None or dataset is None:
            continue
        lib = library_amounts(dataset)
        ext, ambiguous = external_amounts(workbook)
        for kid, kpi in pair["kpis"].items():
            missing = [k for k in keys_of(kpi["library"]) if k not in lib] + [k for k in keys_of(kpi["external"]) if k not in ext]
            used_ambiguous = [k for k in keys_of(kpi["external"]) if k in ambiguous]
            if missing or used_ambiguous:
                problems.append(f"{at} kpis.{kid}: " + "; ".join(
                    ([f"missing {', '.join(missing)}"] if missing else []) + ([f"ambiguous {', '.join(used_ambiguous)}"] if used_ambiguous else [])))
                continue
            try:
                library_value = evaluate(kpi["library"], lib, kpi["unit"])
                external_value = evaluate(kpi["external"], ext, kpi["unit"])
            except (benchmarks.ExpressionError, ZeroDivisionError) as failure:
                problems.append(f"{at} kpis.{kid}: {failure}")
                continue
            difference = None if external_value == 0 else (library_value - external_value) / abs(external_value)
            band = band_of(difference, bands)
            # a derived pair takes some compared results from the node: those KPIs say so
            # themselves (derived: true), the rest of the pair is the library's own. A KPI whose
            # external value is zero has no relative difference (often a value the datasheet does
            # not report) and is listed, not counted.
            counted = pair["route"] == "same" and not kpi.get("derived", False) and difference is not None
            explanation = " ".join(str((explanations.get(pair["id"]) or {}).get(kid, "")).split()) or None
            rows.append({
                "pair": pair["id"],
                "process": pair["process"],
                "record": pair["record"],
                "label": workbook["label"],
                "independence": pair["independence"],
                "route": pair["route"],
                "kpi": kid,
                "title": kpi["title"],
                "unit": kpi["unit"],
                "library": rounded(library_value),
                "external": rounded(external_value),
                "difference": rounded(difference),
                "band": band,
                "counted": counted,
                "needs_explanation": band in bands["explain"] and counted,
                "explanation": explanation,
            })
    problems += same_mto_balance(reference)
    return rows, problems


def same_mto_balance(reference: dict) -> list[str]:
    """pairs.yaml says MO1's three workbooks carry one MTO balance; check it."""
    mo1 = [w for w in reference["workbooks"] if w["label"] == "MO1"]
    flows = [sorted((s["section"], s["name"], round(s["amount"])) for s in w["streams"]) for w in mo1]
    return [] if all(f == flows[0] for f in flows) else ["reference.json: the MO1 workbooks do not carry the same MTO balance (pairs.yaml mo1-methanol-to-olefins)"]


def library_commit() -> str | None:
    try:
        return subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return None


def summary(rows: list[dict]) -> dict:
    counted = [r for r in rows if r["counted"]]
    bands: dict[str, int] = {}
    for row in counted:
        bands[row["band"]] = bands.get(row["band"], 0) + 1
    return {
        "kpis": len(rows),
        "counted": len(counted),
        "bands": dict(sorted(bands.items())),
        "unexplained": sum(1 for r in rows if r["needs_explanation"] and not r["explanation"]),
    }


def percent(value: float | None) -> str:
    return "n/a" if value is None else f"{value * 100:+.0f} %"


def number(value: float | None) -> str:
    if value is None:
        return "n/a"
    return f"{value:.4g}"


def markdown(rows: list[dict], result: dict) -> str:
    s = result["summary"]
    lines = [
        "# UNRAVEL comparison: result",
        "",
        "Generated by `compare.py` (ADR 0080); do not edit. Library commit "
        f"`{(result['library_commit'] or 'unknown')[:9]}`, bands of `bands.yaml` (frozen {result['bands_frozen']}).",
        "",
        f"{s['kpis']} KPIs on {len({r['pair'] for r in rows})} pairs; {s['counted']} counted (same route, not derived): "
        + ", ".join(f"{n} {b}" for b, n in s["bands"].items())
        + f"; {s['unexplained']} in a band that needs an explanation without one.",
        "",
        "Difference = (library - UNRAVEL) / |UNRAVEL|. Not counted: a derived KPI or a pair whose route differs.",
        "",
    ]
    for pair in dict.fromkeys(r["pair"] for r in rows):
        group = [r for r in rows if r["pair"] == pair]
        head = group[0]
        lines += [
            f"## {head['process']} vs {head['label']} ({head['independence']}, route {head['route']})",
            "",
            "| KPI | unit | library | UNRAVEL | difference | band | counted | explanation |",
            "|---|---|---:|---:|---:|---|---|---|",
        ]
        for r in group:
            note = r["explanation"] or ("**needed**" if r["needs_explanation"] else "")
            lines.append(f"| {r['title']} | {r['unit']} | {number(r['library'])} | {number(r['external'])} | {percent(r['difference'])} | {r['band']} | {'yes' if r['counted'] else 'no'} | {note} |")
        lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--check", action="store_true", help="compare the stored result with a fresh one, write nothing")
    args = parser.parse_args()
    rows, problems = resolve()
    if problems:
        print("\n".join(problems), file=sys.stderr)
        return 1
    bands = load_yaml(HERE / "bands.yaml")
    result = {
        "schema": "cheme-as-code/comparison-result/v1",
        "dataset": "unravel",
        "library_commit": library_commit(),
        "bands_frozen": bands["frozen"],
        "summary": summary(rows),
        "rows": rows,
    }
    stored_path = HERE / "comparison.json"
    if args.check:
        stored = json.loads(stored_path.read_text(encoding="utf-8")) if stored_path.is_file() else {"rows": []}
        fresh = {(r["pair"], r["kpi"]): r for r in rows}
        old = {(r["pair"], r["kpi"]): r for r in stored["rows"]}
        stale = sorted(k for k in fresh.keys() | old.keys() if fresh.get(k) != old.get(k))
        for pair, kpi in stale:
            print(f"stale: {pair} {kpi}: stored {old.get((pair, kpi), {}).get('library')}, now {fresh.get((pair, kpi), {}).get('library')}")
        return 1 if stale else 0
    stored_path.write_text(json.dumps(result, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    (HERE / "comparison.md").write_text(markdown(rows, result) + "\n", encoding="utf-8")
    s = result["summary"]
    print(f"{s['kpis']} KPIs, {s['counted']} counted: {s['bands']}, {s['unexplained']} unexplained -> {stored_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
