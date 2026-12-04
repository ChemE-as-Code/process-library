"""Reproduce the A2/O–ADM1 post-storm recovery comparison."""

import argparse
import hashlib
from importlib.metadata import version
import json
from pathlib import Path
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
SAMPLES_PER_DAY = 96
WEEK = 7 * SAMPLES_PER_DAY
FLOW = 385.0
DAYS = np.arange(14 * SAMPLES_PER_DAY, 105 * SAMPLES_PER_DAY + 1) / SAMPLES_PER_DAY
CASES = {
    "dry": ("dry", "dry"),
    "initial_only": ("storm", "dry"),
    "sludge_only": ("dry", "storm"),
    "storm": ("storm", "storm"),
}
LABELS = {
    "dry": "Dry state + dry sludge",
    "initial_only": "Storm state + dry sludge",
    "sludge_only": "Dry state + storm sludge",
    "storm": "Storm state + storm sludge",
}
COLORS = {
    "dry": "#68737b",
    "initial_only": "#ac5b29",
    "sludge_only": "#25759a",
    "storm": "#236d51",
}


def verified_data():
    spec = json.loads((HERE / "source.json").read_bytes())
    path = HERE / "recovery.npz"
    if hashlib.sha256(path.read_bytes()).hexdigest() != spec["fixture_sha256"]:
        raise ValueError(f"{path.name} SHA-256 differs from source.json")
    with np.load(path, allow_pickle=False) as archive:
        data = dict(archive)
    np.testing.assert_array_equal(data["day"], DAYS)
    p = data["adm_components"].tolist().index("S_IP")
    for case, (state, feed) in CASES.items():
        was = data[f"was_{feed}"]
        assert was.shape == (len(DAYS), len(data["asm_components"]) + 1)
        assert np.isfinite(was).all() and was[:, :-1].min() >= -1e-8
        np.testing.assert_array_equal(was[:, -1], FLOW)
        dip = data[f"dip_{case}"]
        assert dip.shape == DAYS.shape and np.isfinite(dip).all() and dip.min() >= 0
        np.testing.assert_allclose(dip[0], data[f"initial_{state}"][p] * 1000, rtol=0, atol=1e-10)
    return data


def simulate(case, data):
    """Run native coupling, holding each inlet sample for one 15-minute interval."""
    initial, feed = CASES[case]
    rows = data[f"was_{feed}"]
    blocks = (rows[a:a + WEEK + 1] for a in range(0, len(rows) - 1, WEEK))
    return simulate_blocks(blocks, data[f"initial_{initial}"], data)


def simulate_blocks(blocks, state, data):
    """Carry the full native ADM1 state between seven-day inlet blocks."""
    sys.path.insert(0, str(HERE.parent))
    from model import Coupling, fixture

    fixture_digests = json.loads((HERE.parent / "fixture-digests.json").read_bytes())
    bases = fixture("a2o", fixture_digests)
    np.testing.assert_array_equal(bases["components"], data["asm_components"])
    bases = {k: bases[k] for k in ("components", "i_N", "i_P", "i_COD", "i_C")}
    clips = []
    for inlet in blocks:
        coupling = Coupling("a2o", bases | {"dry": inlet, "initial_25": state}, 25)
        np.testing.assert_array_equal(coupling.adm.IDs, data["adm_components"])
        states, mapped = coupling.replay(inlet, state)
        np.testing.assert_array_equal(states[0], state)
        result = coupling.diagnostics(inlet, states, mapped)
        clips.append(result["dissolved_P_mgP_L"][1:] if clips else result["dissolved_P_mgP_L"])
        state = states[-1].copy()
    return np.concatenate(clips)


def compare(concentrations):
    gaps = {case: values - concentrations["dry"] for case, values in concentrations.items()}
    amounts = {}
    metrics = {}
    for case, gap in gaps.items():
        intervals = DAYS[1:] - DAYS[:-1]
        amounts[case] = np.r_[0.0, np.cumsum((gap[1:] + gap[:-1]) * 0.5 * FLOW / 1000 * intervals)]
        info = {"extra_out_kgP": float(amounts[case][-1]), "day105_gap_mgP_L": float(gap[-1])}
        if case != "dry":
            p = int(np.argmax(gap))
            info |= {"peak_day": float(DAYS[p]), "peak_gap_mgP_L": float(gap[p])}
            for fraction, name in ((0.5, "half_peak_day"), (0.1, "tenth_peak_day")):
                larger_later = np.maximum.accumulate(gap[::-1])[::-1]
                crossings = np.flatnonzero(
                    (DAYS > DAYS[p]) & (DAYS <= DAYS[-1] - 7) & (larger_later <= gap[p] * fraction)
                )
                info[name] = float(DAYS[crossings[0]]) if crossings.size else None
        metrics[case] = info
    storm_peak = int(np.argmax(gaps["storm"]))
    report = {
        "cases": metrics,
        "sludge_share_at_storm_peak_percent": float(100 * gaps["sludge_only"][storm_peak] / gaps["storm"][storm_peak]),
        "sludge_share_of_extra_out_percent": float(100 * amounts["sludge_only"][-1] / amounts["storm"][-1]),
        "max_concentration_interaction_mgP_L": float(
            np.max(abs(gaps["storm"] - gaps["initial_only"] - gaps["sludge_only"]))
        ),
    }
    return gaps, amounts, report


def check(report, spec, mode):
    expected = spec["expected"]
    tolerances = spec["checks"][mode]
    for case in CASES:
        for key, value in expected["cases"][case].items():
            actual = report["cases"][case][key]
            if value is None:
                if actual is not None:
                    raise ValueError(f"{case}/{key}: expected an unconfirmed crossing")
            else:
                np.testing.assert_allclose(
                    actual, value, rtol=0, atol=tolerances[key], err_msg=f"{case}/{key}"
                )
    for key in ("sludge_share_at_storm_peak_percent", "sludge_share_of_extra_out_percent"):
        np.testing.assert_allclose(report[key], expected[key], rtol=0, atol=tolerances[key], err_msg=key)


def plot(path, gaps, amounts, sources):
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, (a, b) = plt.subplots(2, 1, sharex=True, figsize=(10.2, 6.5), layout="constrained")
    fig.suptitle("Post-storm dissolved phosphorus in A2/O–ADM1", fontweight="bold", fontsize=15)
    for case in CASES:
        line = {"color": COLORS[case], "ls": "--" if case == "dry" else "-", "lw": 1.6}
        a.plot(DAYS, gaps[case], label=f"{LABELS[case]} ({sources[case]})", **line)
        b.plot(DAYS, amounts[case], **line)
        if case != "dry":
            p = int(np.argmax(gaps[case]))
            a.scatter(DAYS[p], gaps[case][p], color=COLORS[case], s=22, zorder=3)
    a.set(ylabel="Above dry (mg P/L)", title="Digestate dissolved inorganic P")
    b.set(xlabel="Simulation day", ylabel="Added outflow (kg P)", title="Cumulative excess from day 14", xlim=(13, 106))
    a.legend(loc="upper right", frameon=False, fontsize=8)
    for axis in (a, b):
        axis.grid(axis="y", alpha=0.25)
        axis.spines[["top", "right"]].set_visible(False)
    fig.savefig(path, dpi=160)
    plt.close(fig)


def write_results(out, concentrations, gaps, amounts, report):
    data = {"day": DAYS}
    for case in CASES:
        data[f"{case}_dissolved_p_mgP_L"] = concentrations[case]
        data[f"{case}_above_dry_mgP_L"] = gaps[case]
        data[f"{case}_cumulative_extra_out_kgP"] = amounts[case]
    np.savetxt(out / "comparison.csv", np.column_stack(tuple(data.values())), delimiter=",", comments="",
               header=",".join(data), fmt="%.16g")
    (out / "summary.json").write_text(json.dumps(report, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    rows = [
        "# Post-storm recovery",
        "",
        "| Day-14 state and subsequent sludge | Trajectory source | Peak excess (mg P/L) | Peak day | Half-peak day | Additional outflow (kg P) |",
        "|---|---|---:|---:|---:|---:|",
    ]
    sources = {}
    for case, values in report["cases"].items():
        sources[case] = values["trajectory_source"]
        display = [f'{values[key]:.2f}' if values.get(key) is not None else "—"
                   for key in ("peak_gap_mgP_L", "peak_day", "half_peak_day", "extra_out_kgP")]
        rows.append(f"| {LABELS[case]} | {sources[case]} | " + " | ".join(display) + " |")
    (out / "comparison.md").write_text("\n".join(rows) + "\n", encoding="utf-8")
    plot(out / "comparison.png", gaps, amounts, sources)


def record_sources(report, native, errors, fixture_sha256):
    packages = ("numpy", "matplotlib")
    if native:
        packages += ("qsdsan", "scipy", "biosteam", "thermosteam", "numba")
    for case, values in report["cases"].items():
        values["trajectory_source"] = "replayed ADM1" if case in native else "archived"
    report.update(
        freshly_replayed_cases=list(native),
        native_series_max_error_mgP_L=errors,
        samples_per_case=len(DAYS),
        fixture_sha256=fixture_sha256,
        runtime_versions={package: version(package) for package in packages},
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True, help="new directory for the regenerated comparison")
    parser.add_argument("--replay", choices=("all", *CASES), help="rerun native ADM1 in one case or all four")
    args = parser.parse_args()
    args.output.mkdir(parents=True)
    spec = json.loads((HERE / "source.json").read_bytes())
    data = verified_data()
    concentrations = {case: data[f"dip_{case}"] for case in CASES}
    native = tuple(CASES) if args.replay == "all" else (args.replay,) if args.replay else ()
    errors = {}
    for case in native:
        original = concentrations[case]
        concentrations[case] = simulate(case, data)
        errors[case] = float(np.max(abs(concentrations[case] - original)))
        np.testing.assert_allclose(concentrations[case], original, rtol=0,
                                   atol=spec["checks"]["native_max_series_error_mgP_L"], err_msg=case)
    gaps, amounts, report = compare(concentrations)
    check(report, spec, "native" if native else "archive")
    record_sources(report, native, errors, spec["fixture_sha256"])
    write_results(args.output, concentrations, gaps, amounts, report)


if __name__ == "__main__":
    main()
