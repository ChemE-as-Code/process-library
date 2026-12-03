"""Compare the IWA replay and MLE traces, keeping the two published baselines explicit."""

import csv
import json

import matplotlib

matplotlib.use("Agg")
import numpy as np
from iwa_reference import GRID
from matplotlib import pyplot as plt

WEEK = slice(672, 1344)
LOCATIONS = {
    "reference": "IWA replay",
    "mixed": "MLE complete mixing",
    "bsm1-layered": "MLE 10 layers",
}
FIELDS = {"TN": "TN_mg_N_L", "NH": "NH_mg_N_L"}


def label_time(i):
    day, quarter = divmod(int(i), 96)
    return f"Day {day}, {quarter // 4:02}:{(quarter % 4) * 15:02}"


def load_rate(table):
    return table["flow_m3_d"] * table["TN_mg_N_L"] / 1000


def aggregates(table):
    q = table["flow_m3_d"][WEEK]
    result = {
        "flow_m3_d": float(q.mean()),
        "TN_load_kg_d": float(load_rate(table)[WEEK].mean()),
    }
    for column in ("COD_mg_L", "TN_mg_N_L", "NH_mg_N_L", "TSS_mg_L"):
        result[column] = float(np.average(table[column][WEEK], weights=q))
        if not column.startswith("COD"):
            prefix, rest = column.split("_", 1)
            result[f"{prefix}_P95_{rest}"] = float(
                np.percentile(table[column][WEEK], 95, method="hazen")
            )
    return result


def reference_checks(replay, reported, limits=None):
    table = {}
    for k, target in reported.items():
        error = 100 * (replay[k] / target - 1)
        row = {"reported": target, "replay": replay[k], "signed_error_percent": error}
        if limits is not None:
            name = (
                "effluent_flow_mean_abs_rel_error_percent"
                if k == "flow_m3_d"
                else "each_published_concentration_load_and_percentile_abs_rel_error_percent"
            )
            row |= {"limit_percent": limits[name], "passed": abs(error) <= limits[name]}
        table[k] = row
    return table


def candidate(table, reference):
    metrics, peaks = {}, {}
    for name, field in FIELDS.items():
        a, b = table[field][WEEK], reference[field][WEEK]
        i, j = int(a.argmax()), int(b.argmax())
        metrics[f"{name}_mae_mg_N_L"] = float(abs(a - b).mean())
        metrics[f"{name}_abs_peak_value_error_mg_N_L"] = float(abs(a[i] - b[j]))
        metrics[f"{name}_abs_peak_time_error_min"] = abs(i - j) * 15
        peaks[name] = {
            "value_mg_N_L": float(a[i]),
            "clock": label_time(i + WEEK.start),
            "signed_time_error_min": (i - j) * 15,
            "signed_value_error_mg_N_L": float(a[i] - b[j]),
            "rmse_mg_N_L": float(np.sqrt(np.mean((a - b) ** 2))),
        }
    mass = float(load_rate(table)[WEEK].sum() / 96)
    baseline = float(load_rate(reference)[WEEK].sum() / 96)
    relative = 100 * (mass / baseline - 1)
    metrics["TN_total_mass_abs_rel_error_percent"] = abs(relative)
    return metrics, peaks, mass, relative


def make_plot(path, weather, feed, tables):
    fig, axes = plt.subplots(2, 2, sharex=True, figsize=(10, 7), layout="constrained")
    fig.suptitle(f"IWA BSM1 — {weather}", fontweight="bold", fontsize=16)
    dry_flow, flow = feed["dry"][:, -1], feed[weather][:, -1]
    delta = np.flatnonzero(abs(flow[:-1] - dry_flow[:-1]) > 0.01)
    if delta.size:
        for event in np.split(delta, np.flatnonzero(np.diff(delta) > 1) + 1):
            for ax in axes.flat:
                ax.axvspan(
                    GRID[event[0]], GRID[event[-1] + 1], color="#62a4c5", alpha=0.25
                )
    q, tn, nh, mass = axes.flat
    q.plot(GRID, dry_flow / 1000, ls="--", color="#777777", label="Dry input")
    q.plot(GRID, flow / 1000, color="#2274a0", label=f"{weather.title()} input")
    q.set(title="Influent flow", ylabel="1000 m³/d")
    for key, color, style in (
        ("mixed", "#65727b", ":"),
        ("bsm1-layered", "#2274a0", "-"),
        ("reference", "#b3542d", "--"),
    ):
        a = tables[key]
        for ax, field in ((tn, FIELDS["TN"]), (nh, FIELDS["NH"])):
            ax.plot(GRID, a[field], c=color, ls=style, label=LOCATIONS[key])
            p = np.argmax(a[field][WEEK]) + WEEK.start
            ax.scatter(GRID[p], a[field][p], c=color, s=15)
        mass.plot(
            GRID[672:1345],
            np.r_[0, np.cumsum(load_rate(a)[WEEK]) / 96],
            c=color,
            ls=style,
        )
    tn.set(title="Total nitrogen", ylabel="mg N/L")
    nh.set(title="Ammonium nitrogen", ylabel="mg N/L")
    mass.set(title="Cumulative total nitrogen", ylabel="kg N")
    for ax in (q, tn):
        ax.legend(frameon=False, fontsize=8)
    for ax in (nh, mass):
        ax.set_xlabel("Day since scenario start")
    for ax in axes.flat:
        ax.set_xlim(7, 14)
        ax.grid(alpha=0.2)
    fig.savefig(path, dpi=150)
    plt.close(fig)


def analyze(out, feed, manifest, protocol, cases):
    results = {}
    rows = []
    for key in cases:
        tables = {
            k: np.genfromtxt(
                out / key / k / "timeseries.csv", delimiter=",", names=True
            )
            for k in LOCATIONS
        }
        for k, data in tables.items():
            np.testing.assert_allclose(data["day"], GRID, atol=5e-14, rtol=0)
            values = np.column_stack([data[f] for f in data.dtype.names[1:]])
            if not np.isfinite(values).all() or (values < 0).any():
                raise ValueError(f"Unexpected simulation outputs in {key}/{k}")
        reference = tables["reference"]
        replay = aggregates(reference)
        appendix = manifest["reference"]["appendix_4"].get(key)
        release = manifest["reference"]["release_2009"].get(key)
        checks = (
            reference_checks(
                replay, appendix, protocol["reference_gate"] if key == "storm" else None
            )
            if appendix
            else {}
        )
        gate = all(row["passed"] for row in checks.values()) if key == "storm" else None
        data = {
            "appendix_4": checks,
            "original_reference_gate_passed": gate,
            "models": {},
        }
        if release:
            data["release_2009_retrospective"] = reference_checks(replay, release)
        for engine, table in tables.items():
            metrics, peaks, mass, rel = candidate(table, reference)
            m = {
                "metrics": metrics,
                "peaks": peaks,
                "TN_total_kg": mass,
                "TN_signed_error_percent": rel,
            }
            if key == "storm" and engine != "reference":
                decisions = {
                    k: metrics[k] <= v for k, v in protocol["primary_limits"].items()
                }
                m["passes_vs_replay"] = decisions
                m["original_verdict"] = (
                    "inconclusive against Appendix 4"
                    if not gate
                    else "pass"
                    if all(decisions.values())
                    else "fail"
                )
            data["models"][engine] = m
            rows.extend((key, engine, name, value) for name, value in metrics.items())
        results[key] = data
        if key != "dry":
            make_plot(out / f"{key}-comparison.png", key, feed, tables)
    with (out / "comparison.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(("case", "engine", "metric", "value"))
        writer.writerows(rows)
    (out / "comparison.json").write_text(
        json.dumps(results, indent=2, allow_nan=False) + "\n"
    )
