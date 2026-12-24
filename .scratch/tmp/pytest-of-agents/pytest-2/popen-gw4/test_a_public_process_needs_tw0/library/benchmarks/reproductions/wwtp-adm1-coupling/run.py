"""Run the downstream comparison offline from generated WAS fixtures."""

import argparse
import json
from importlib.metadata import version
from pathlib import Path

import numpy as np
from model import HERE, Coupling, fixture
from scipy.integrate import cumulative_trapezoid, trapezoid

CASES = {"mle": ("mle", 0), "a2o-unbuffered": ("a2o", 0), "a2o-buffer25": ("a2o", 25)}
COMMON = ("methane_kg", "mean_pH", "mean_wet_biogas_m3_d")
P_ENDPOINTS = ("mean_dissolved_P_mgP_L",)
TOLERANCES = {
    "methane_kg": 0.05,
    "mean_pH": 1e-4,
    "mean_wet_biogas_m3_d": 0.02,
    "mean_dissolved_P_mgP_L": 0.02,
    "extra_acetate_methane_formation_kg": 0.05,
    "extra_polyP_PHA_release_kgP": 0.05,
}


def summarize(day, curve, start):
    last = day >= start
    t = day[last]
    result = {"methane_kg": float(trapezoid(curve["methane_kg_d"][last], t))}
    for key in ("pH", "wet_biogas_m3_d", "dissolved_P_mgP_L"):
        if key in curve:
            result[f"mean_{key}"] = float(
                trapezoid(curve[key][last], t) / (t[-1] - t[0])
            )
    return result


def compare(name, output, manifest, check):
    process, buffer = CASES[name]
    data = fixture(process, manifest)
    day = data["day"]
    coupling = Coupling(process, data, buffer)
    initial = data[f"initial_{buffer}"]
    curves = {}
    for weather in ("dry", "rain"):
        solution, inlet = coupling.replay(data[weather], initial)
        curve = coupling.diagnostics(data[weather], solution, inlet)
        np.testing.assert_array_equal(solution[0], initial)
        curve["cumulative_methane_kg"] = cumulative_trapezoid(
            curve["methane_kg_d"], day, initial=0
        )
        curves[weather] = curve
        print(f"{name} {weather}: completed day {day[-1]:g}", flush=True)

    result = {
        "bicarbonate_mmol_L": buffer,
        "rain_event_days": data["event"].tolist(),
        "time_points": len(day),
    }
    for start in (0, 7):
        a, b = (summarize(day, curves[w], start) for w in ("dry", "rain"))
        result[f"days_{start}_14"] = {
            "dry": a,
            "rain": b,
            "rain_minus_dry": {k: b[k] - a[k] for k in a},
        }
    if process == "a2o":
        result["extra_acetate_methane_formation_kg"] = float(
            trapezoid(
                curves["rain"]["acetate_methane_formation_kg_d"]
                - curves["dry"]["acetate_methane_formation_kg_d"],
                day,
            )
        )
        result["extra_polyP_PHA_release_kgP"] = float(
            trapezoid(
                curves["rain"]["polyP_PHA_release_kgP_d"]
                - curves["dry"]["polyP_PHA_release_kgP_d"],
                day,
            )
        )
    original = json.loads(
        (HERE / "archived-summary.json").read_text(encoding="utf-8-sig")
    )[name]
    differences = {}
    for weather in ("dry", "rain"):
        differences[weather] = {}
        for key in COMMON + (P_ENDPOINTS if process == "a2o" else ()):
            diff = (
                result["days_0_14"][weather][key] - original["days_0_14"][weather][key]
            )
            differences[weather][key] = diff
            if check and abs(diff) > TOLERANCES[key]:
                raise ValueError(
                    f"{name} {weather} {key}: replay-archive difference {diff:g}"
                )
    for key in ("extra_acetate_methane_formation_kg", "extra_polyP_PHA_release_kgP"):
        if key in original:
            differences[key] = result[key] - original[key]
            if check and abs(differences[key]) > TOLERANCES[key]:
                raise ValueError(
                    f"{name} {key}: replay-archive difference {differences[key]:g}"
                )
    result["difference_from_archived_replay"] = differences
    columns = {"day": day}
    for key in curves["dry"]:
        a, b = [curves[w][key] for w in ("dry", "rain")]
        columns.update(
            {f"dry_{key}": a, f"rain_{key}": b, f"rain_minus_dry_{key}": b - a}
        )
    np.savetxt(
        output / f"{name}.csv",
        np.column_stack(tuple(columns.values())),
        header=",".join(columns),
        comments="",
        delimiter=",",
        fmt="%.16g",
    )
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        type=Path,
        required=True,
        help="new directory outside the repository",
    )
    parser.add_argument(
        "--case",
        choices=CASES,
        action="append",
        help="repeat to select more than one case",
    )
    parser.add_argument(
        "--check-archived",
        action="store_true",
        help="check retrospective software replay tolerances",
    )
    args = parser.parse_args()
    output = args.output.resolve()
    repo = HERE.parents[2].resolve()
    if output == repo or repo in output.parents:
        parser.error("--output must be outside the repository")
    if version("qsdsan") != "1.5.3":
        parser.error("this replay requires QSDsan 1.5.3")
    output.mkdir(parents=True)
    manifest = json.loads(
        (HERE / "fixture-digests.json").read_text(encoding="utf-8-sig")
    )
    chosen = dict.fromkeys(args.case or CASES)
    result = {
        "versions": {p: version(p) for p in ("qsdsan", "numpy", "scipy")},
        "cases": {
            name: compare(name, output, manifest, args.check_archived)
            for name in chosen
        },
    }
    (output / "replay-summary.json").write_text(
        json.dumps(result, indent=2) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
