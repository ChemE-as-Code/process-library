"""Compare A2/O–ADM1 rain and storm recovery from the same dry baseline."""

import argparse
import hashlib
import json
from pathlib import Path

import numpy as np

from run import DAYS, FLOW, HERE, WEEK, check, compare, record_sources, simulate_blocks, verified_data

RAIN_CASES = {
    "initial_rain_only": ("rain", "dry"),
    "rain_sludge_only": ("dry", "rain"),
    "rain": ("rain", "rain"),
}
LABELS = {
    "dry": "Dry state + dry sludge",
    "initial_rain_only": "Rain state + dry sludge",
    "rain_sludge_only": "Dry state + rain sludge",
    "rain": "Rain state + rain sludge",
    "initial_only": "Storm state + dry sludge",
    "sludge_only": "Dry state + storm sludge",
    "storm": "Storm state + storm sludge",
}


def load_rain(spec, storm):
    path = HERE / "rain.npz"
    if hashlib.sha256(path.read_bytes()).hexdigest() != spec["fixture_sha256"]:
        raise ValueError(f"{path.name} SHA-256 differs from rain-source.json")
    with np.load(path, allow_pickle=False) as archive:
        rain = dict(archive)
    for key in ("day", "asm_components", "adm_components"):
        np.testing.assert_array_equal(rain[key], storm[key])
    state = rain["initial_rain"]
    assert state.shape == storm["initial_dry"].shape and np.isfinite(state).all()
    blocks = rain["was_rain_blocks"]
    assert blocks.shape == ((len(DAYS) - 1) // WEEK, WEEK + 1, len(rain["asm_components"]) + 1)
    assert np.isfinite(blocks).all() and blocks[:, :, :-1].min() >= -1e-8
    np.testing.assert_array_equal(blocks[:, :, -1], FLOW)
    np.testing.assert_allclose(blocks[:-1, -1], blocks[1:, 0], rtol=0, atol=1e-8)
    p = rain["adm_components"].tolist().index("S_IP")
    for case, (initial, _) in RAIN_CASES.items():
        trace = rain[f"dip_{case}"]
        assert trace.shape == DAYS.shape and np.isfinite(trace).all() and trace.min() >= 0
        initial_state = state if initial == "rain" else storm["initial_dry"]
        np.testing.assert_allclose(trace[0], initial_state[p] * 1000, rtol=0, atol=1e-10)
    return rain


def sustained_day(gap, threshold):
    above_later = np.maximum.accumulate(gap[::-1])[::-1]
    crossings = np.flatnonzero(
        (DAYS > DAYS[np.argmax(gap)]) & (DAYS <= DAYS[-1] - 7) & (above_later <= threshold)
    )
    return float(DAYS[crossings[0]]) if crossings.size else None


def check_rain(report, spec, tolerances):
    expected = spec["expected"]
    for case, metrics in expected["cases"].items():
        for key, target in metrics.items():
            value = report["cases"][case][key]
            if target is None or value is None:
                if target != value:
                    raise ValueError(f"{case}/{key}: sustained crossing differs from archive")
            else:
                np.testing.assert_allclose(value, target, rtol=0, atol=tolerances[key], err_msg=f"{case}/{key}")
    for case, target in expected["common_threshold_days"].items():
        np.testing.assert_allclose(report["common_threshold_days"][case], target, rtol=0,
                                   atol=tolerances["half_peak_day"], err_msg=f"{case} absolute threshold")
    for key, original in (("rain_sludge_share_at_peak_percent", "sludge_share_at_storm_peak_percent"),
                          ("rain_sludge_share_of_extra_out_percent", "sludge_share_of_extra_out_percent")):
        np.testing.assert_allclose(report[key], expected[key], rtol=0, atol=tolerances[original], err_msg=key)


def plot(path, gaps, amounts, report):
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, (a, b) = plt.subplots(2, 1, sharex=True, figsize=(9.5, 6.8), layout="constrained")
    fig.suptitle("A2/O–ADM1 recovery after rain and storm", fontsize=15, fontweight="bold")
    threshold = report["absolute_recovery_threshold_mgP_L"]
    for case, color, style in (("rain", "#0b6383", "-"), ("storm", "#ac4e18", "--")):
        metrics = report["cases"][case]
        a.plot(DAYS, gaps[case], label=f"{case.title()} ({metrics['trajectory_source']})",
               color=color, ls=style, lw=2)
        b.plot(DAYS, amounts[case], color=color, ls=style, lw=2)
        a.scatter(metrics["peak_day"], metrics["peak_gap_mgP_L"], color=color, s=30, zorder=3)
        day = report["common_threshold_days"][case]
        if day is not None:
            a.scatter(day, threshold, color=color, marker="v", s=34, zorder=3)
    a.axhline(threshold, color="#626a70", ls=":", lw=1.1, label=f"{threshold:g} mg P/L threshold")
    a.set(ylabel="Above dry (mg P/L)", title="Digestate dissolved inorganic phosphorus")
    b.set(xlabel="Simulation day", ylabel="Added outflow (kg P)", title="Cumulative excess from day 14",
          xlim=(13, 106))
    a.legend(frameon=False, loc="upper right")
    for axis in (a, b):
        axis.grid(axis="y", alpha=0.25)
        axis.spines[["top", "right"]].set_visible(False)
    fig.savefig(path, dpi=160)
    plt.close(fig)


def write_results(out, concentrations, gaps, amounts, report):
    data = {"day": DAYS}
    for case in LABELS:
        data[f"{case}_dissolved_p_mgP_L"] = concentrations[case]
        data[f"{case}_above_dry_mgP_L"] = gaps[case]
        data[f"{case}_cumulative_extra_out_kgP"] = amounts[case]
    np.savetxt(out / "comparison.csv", np.column_stack(tuple(data.values())), delimiter=",", comments="",
               header=",".join(data), fmt="%.16g")
    (out / "summary.json").write_text(json.dumps(report, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    threshold = report["absolute_recovery_threshold_mgP_L"]
    rows = [
        "# A2/O–ADM1 rain and storm recovery",
        "",
        f"| Day-14 state and subsequent sludge | Source | Peak excess (mg P/L) | Peak day | Half-peak day |"
        f" Sustained ≤{threshold:g} mg P/L day | Added outflow (kg P) |",
        "|---|---|---:|---:|---:|---:|---:|",
    ]
    for case, label in LABELS.items():
        values = report["cases"][case]
        numbers = (values.get("peak_gap_mgP_L"), values.get("peak_day"), values.get("half_peak_day"),
                   report["common_threshold_days"].get(case), values["extra_out_kgP"])
        display = " | ".join(f"{value:.2f}" if value is not None else "—" for value in numbers)
        rows.append(f"| {label} | {values['trajectory_source']} | {display} |")
    (out / "comparison.md").write_text("\n".join(rows) + "\n", encoding="utf-8")
    plot(out / "comparison.png", gaps, amounts, report)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True, help="new directory for the comparison")
    parser.add_argument("--replay", choices=RAIN_CASES, help="rerun one rain case through day 105")
    args = parser.parse_args()
    args.output.mkdir(parents=True)
    storm_spec = json.loads((HERE / "source.json").read_bytes())
    rain_spec = json.loads((HERE / "rain-source.json").read_bytes())
    storm = verified_data()
    rain = load_rain(rain_spec, storm)
    concentrations = {key[4:]: values for key, values in storm.items() if key.startswith("dip_")}
    _, _, storm_report = compare(concentrations)
    check(storm_report, storm_spec, "archive")
    concentrations.update({case: rain[f"dip_{case}"] for case in RAIN_CASES})
    errors = {}
    if args.replay:
        initial, feed = RAIN_CASES[args.replay]
        state = rain["initial_rain"] if initial == "rain" else storm["initial_dry"]
        dry = storm["was_dry"]
        blocks = (rain["was_rain_blocks"] if feed == "rain" else
                  (dry[a:a + WEEK + 1] for a in range(0, len(dry) - 1, WEEK)))
        replayed = simulate_blocks(blocks, state, storm)
        original = concentrations[args.replay]
        np.testing.assert_allclose(replayed, original, rtol=0,
                                   atol=storm_spec["checks"]["native_max_series_error_mgP_L"], err_msg=args.replay)
        errors[args.replay] = float(np.max(abs(replayed - original)))
        concentrations[args.replay] = replayed
    gaps, amounts, report = compare(concentrations)
    threshold = rain_spec["checks"]["absolute_recovery_threshold_mgP_L"]
    rain_peak = int(np.argmax(gaps["rain"]))
    report.update(
        absolute_recovery_threshold_mgP_L=threshold,
        common_threshold_days={case: sustained_day(gaps[case], threshold) for case in ("rain", "storm")},
        rain_sludge_share_at_peak_percent=float(100 * gaps["rain_sludge_only"][rain_peak] / gaps["rain"][rain_peak]),
        rain_sludge_share_of_extra_out_percent=float(100 * amounts["rain_sludge_only"][-1] / amounts["rain"][-1]),
        storm_fixture_sha256=storm_spec["fixture_sha256"],
    )
    check_rain(report, rain_spec, storm_spec["checks"]["native" if args.replay else "archive"])
    record_sources(report, (args.replay,) if args.replay else (), errors, rain_spec["fixture_sha256"])
    write_results(args.output, concentrations, gaps, amounts, report)


if __name__ == "__main__":
    main()
