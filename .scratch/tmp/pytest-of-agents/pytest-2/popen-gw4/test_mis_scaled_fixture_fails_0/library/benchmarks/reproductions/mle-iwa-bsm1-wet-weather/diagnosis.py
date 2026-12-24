"""Compare the archived rain run and matched dry replay with ASM1 balances."""

import json
import warnings

import numpy as np
from iwa_reference import COMPONENTS, FLOWS, GRID
from scipy.integrate import simpson, solve_ivp
from scipy.interpolate import PchipInterpolator
from simulate_qsd import TANKS, mle_worker

Q_INT, Q_RAS, Q_WAS = FLOWS
ENGINE = "bsm1-layered"


def clock(i):
    day, quarter = divmod(int(i), 96)
    hour, minute = divmod(quarter * 15, 60)
    return f"{day} {hour:02}:{minute:02}"


def load_data(out, weather):
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", category=RuntimeWarning)
        system = mle_worker.build_system(
            {"model": "ASM1", "reactor": "CSTR", "clarifier_solubles": ENGINE}
        )
        _, ix, _ = system._load_state()
    units = {unit.ID: unit for unit in system.units}
    streams = mle_worker.process_streams(system)
    comp = units["A1"].components
    nh, no, o2, xba = [comp.index(key) for key in ("S_NH", "S_NO", "S_O", "X_BA")]
    nf = COMPONENTS.index("S_NH")
    tanks_v = np.array([units[k].V_max for k in TANKS])
    np.testing.assert_array_equal(tanks_v, [1000, 1000, 1333, 1333, 1333])
    settler = units["C1"]
    n_layer = settler.N_layer
    layer_volume = settler.A_settle * settler.h_layer
    feed_pos = settler.feed_layer - 1
    assert (n_layer, layer_volume, feed_pos) == (10, 600.0, 4)
    comp_count = len(comp)
    layer_indexes = ix["C1"][0] + np.arange(n_layer) * comp_count + nh
    tank_indexes = [ix[k][0] + nh for k in TANKS]
    asm = units["O3"].suspended_growth_model
    stoich = asm.stoichio_eval()
    n_auto = asm.IDs.index("aero_growth_auto")
    n_amm = asm.IDs.index("ammonification")
    stoich_nh = stoich[:, nh]
    assert stoich[n_auto, no] > 0 and stoich[n_auto, nh] < 0
    assert stoich[n_amm, nh] == 1
    assert not any(units[k].gas_stripping for k in TANKS)
    assert all(units[k].suspended_growth_model is asm for k in TANKS)
    feed_columns = [comp.index(key) for key in COMPONENTS]
    base_dae = system.DAE

    def collect(case):
        folder = out / case / ENGINE
        t = GRID
        influent = weather[case][:, [*range(13), 14]].copy()
        influent[:, 12] *= 12
        with np.load(folder / "states.npz") as archive:
            states = archive["states"].T
            np.testing.assert_array_equal(archive["day"], t)
        csv = np.genfromtxt(folder / "timeseries.csv", delimiter=",", names=True)
        np.testing.assert_allclose(csv["day"], t, atol=5e-14, rtol=0)
        np.testing.assert_allclose(
            csv["flow_m3_d"] + Q_WAS, influent[:, -1], atol=2e-8, rtol=0
        )
        np.testing.assert_allclose(
            csv["NH_mg_N_L"], states[:, layer_indexes[0]], atol=3e-13, rtol=0
        )
        nh_tanks = states[:, tank_indexes]
        clar = states[:, layer_indexes]
        rho = np.empty((len(t), len(TANKS), len(asm.IDs)))
        do = np.empty_like(nh_tanks)
        autotroph = np.empty_like(nh_tanks)
        for j, tank in enumerate(TANKS):
            start, stop = ix[tank]
            cells = states[:, start:stop]
            assert cells.shape[1] == comp_count + 1
            rho[:, j] = np.array(
                [asm.rate_function(row.copy()).copy() for row in cells]
            )
            do[:, j] = cells[:, o2]
            autotroph[:, j] = cells[:, xba]

        net_biology = rho @ stoich_nh
        q = influent[:, -1]
        q_tanks = q + Q_INT + Q_RAS
        mixing = np.empty_like(nh_tanks)
        mixing[:, 0] = (
            q * (influent[:, nf] - nh_tanks[:, 0])
            + Q_INT * (nh_tanks[:, -1] - nh_tanks[:, 0])
            + Q_RAS * (clar[:, -1] - nh_tanks[:, 0])
        ) / tanks_v[0]
        mixing[:, 1:] = (
            q_tanks[:, None] * (nh_tanks[:, :-1] - nh_tanks[:, 1:]) / tanks_v[1:]
        )

        # Check the decomposition directly against the actual model DAE.
        feed, internal, ras = (streams[k] for k in ("INFLUENT", "INTERNAL", "RAS"))
        max_error = 0.0
        for at in (0, 673, 804, 900, 1000, 1065, 1344):
            feed.state[feed_columns] = influent[at, :-1]
            feed.state[-1] = q[at]
            internal.state[-1] = Q_INT
            ras.state[-1] = Q_RAS
            units["O3"].split = [Q_INT, q[at] + Q_RAS]
            derivative = base_dae(t[at], states[at].copy())
            err = np.max(np.abs(derivative[tank_indexes] - (mixing + net_biology)[at]))
            max_error = max(max_error, float(err))
            np.testing.assert_allclose(
                streams["TO_CLARIFIER"].state[nh], nh_tanks[at, -1], atol=3e-13, rtol=0
            )
        assert max_error < 1e-7, max_error

        return {
            "t": t,
            "initial": states[0],
            "q": q,
            "upstream_nh": influent[:, nf],
            "nh": nh_tanks,
            "do": do,
            "autotroph": autotroph,
            "c1": clar,
            "net": net_biology,
            "mixing": mixing,
            "nitrif": rho[:, :, n_auto] * stoich[n_auto, no] * tanks_v / 1000,
            "nit_nh_used": -rho[:, :, n_auto] * stoich[n_auto, nh] * tanks_v / 1000,
            "amm": rho[:, :, n_amm] * tanks_v / 1000,
            "dae_max_error": max_error,
        }

    a, b = collect("dry"), collect("rain")
    np.testing.assert_array_equal(a["initial"], b["initial"])
    return a, b, layer_volume, feed_pos


def c1_transport(t, concentration, q, start, initial, volume, inlet_layer):
    """Pass prescribed O3 concentration through the nonreactive 10-layer C1."""
    profile = PchipInterpolator(t, concentration)

    def rhs(time, layers):
        feed = float(profile(np.clip(time, t[0], t[-1])))
        qin = float(np.interp(time, t, q)) + Q_RAS
        qout = qin - Q_RAS - Q_WAS
        changes = np.empty_like(layers)
        k = inlet_layer
        changes[:k] = qout / volume * (layers[1 : k + 1] - layers[:k])
        changes[k] = qin / volume * (feed - layers[k])
        changes[k + 1 :] = (Q_RAS + Q_WAS) / volume * (layers[k:-1] - layers[k + 1 :])
        return changes

    run = solve_ivp(
        rhs,
        (t[start], t[-1]),
        initial,
        t_eval=t[start:],
        method="LSODA",
        rtol=2e-7,
        atol=2e-8,
        max_step=1 / 192,
    )
    assert run.success and run.y.shape == (10, t.size - start)
    return run.y[0]


def analyze(out, dry, rain, layer_volume, inlet_layer):
    peak_index = slice(7 * 96, 14 * 96)
    t = rain["t"]
    wet = np.flatnonzero(abs(rain["q"][:-1] - dry["q"][:-1]) > 0.01)
    start, end = int(wet[0]), int(wet[-1]) + 1
    peak = int(rain["c1"][peak_index, 0].argmax()) + peak_index.start
    assert start < end < peak
    np.testing.assert_allclose(rain["c1"][:start], dry["c1"][:start], atol=3e-6, rtol=0)

    channel = {}
    for feed_key, feed_case in (("D", dry), ("R", rain)):
        for flow_key, flow_case in (("D", dry), ("R", rain)):
            channel[feed_key + flow_key] = c1_transport(
                t,
                feed_case["nh"][:, -1],
                flow_case["q"],
                start,
                dry["c1"][start],
                layer_volume,
                inlet_layer,
            )
    i = peak - start
    modeled = float(rain["c1"][peak, 0] - dry["c1"][peak, 0])
    replay = float(channel["RR"][i] - channel["DD"][i])
    inlet_contribution = float(
        ((channel["RD"][i] - channel["DD"][i]) + (channel["RR"][i] - channel["DR"][i]))
        / 2
    )
    hydraulic_contribution = float(
        ((channel["DR"][i] - channel["DD"][i]) + (channel["RR"][i] - channel["RD"][i]))
        / 2
    )
    replay_check = {
        label: float(np.max(abs(channel[key] - data["c1"][start:, 0])))
        for label, key, data in (("dry", "DD", dry), ("rain", "RR", rain))
    }
    assert max(replay_check.values()) < 0.10, replay_check
    assert abs(replay - modeled) < 0.025
    np.testing.assert_allclose(
        inlet_contribution + hydraulic_contribution, replay, atol=2e-14
    )
    windows = {
        "high_flow": (start, end),
        "after_flow_recovery_to_peak": (end, peak),
        "last_2h_to_peak": (peak - 8, peak),
    }
    points = {
        "high_flow_start": start,
        "flow_recovery": end,
        "rain_peak": peak,
        "six_hours_before_recovery": end - 24,
        "two_hours_before_peak": peak - 8,
    }
    result = {
        "tank_DAE_max_closure_mg_N_L_per_day": {
            k: data["dae_max_error"] for k, data in (("dry", dry), ("rain", rain))
        },
        "points": {},
        "periods": {},
        "clarifier_channel_test": {
            "notes": "First letter chooses prescribed clarifier inlet NH history, second chooses flow history. R=rain, D=dry. Attribution averages the two substitution orders.",
            "peak_outlet_mg_N_L": {k: float(x[i]) for k, x in channel.items()},
            "modeled_increase_mg_N_L": modeled,
            "replayed_increase_mg_N_L": replay,
            "inlet_history_contribution_mg_N_L": inlet_contribution,
            "direct_hydraulic_history_contribution_mg_N_L": hydraulic_contribution,
            "replay_max_error_mg_N_L": replay_check,
        },
    }
    for label, k in points.items():
        result["points"][label] = {"clock": clock(k)}
        for case, data in (("dry", dry), ("rain", rain)):
            result["points"][label][case] = {
                "reactor_NH_mg_N_L": data["nh"][k].tolist(),
                "nitrif_kg_NOx_N_per_day": data["nitrif"][k].tolist(),
                "net_NH_bio_mg_N_L_per_day": data["net"][k].tolist(),
                "NH_mixing_mg_N_L_per_day": data["mixing"][k].tolist(),
                "DO_mg_L": data["do"][k].tolist(),
                "autotroph_mg_COD_L": data["autotroph"][k].tolist(),
                "nitrification_NH_used_kg_N_d": data["nit_nh_used"][k].tolist(),
                "eff_NH_mg_N_L": float(data["c1"][k, 0]),
            }
    for label, (lo, hi) in windows.items():
        selected = slice(lo, hi + 1)
        x = t[selected]

        def integral(data, window=selected, times=x):
            return simpson(data[window], x=times, axis=0)

        reaction = integral(rain["net"] - dry["net"])
        mix = integral(rain["mixing"] - dry["mixing"])
        delta = (rain["nh"][hi] - dry["nh"][hi]) - (rain["nh"][lo] - dry["nh"][lo])
        result["periods"][label] = {
            "start": clock(lo),
            "end": clock(hi),
            "nitrification_dry_kg_NOx_N": integral(dry["nitrif"]).tolist(),
            "nitrification_rain_kg_NOx_N": integral(rain["nitrif"]).tolist(),
            "net_bio_change_rain_minus_dry_mg_N_L": reaction.tolist(),
            "transport_change_rain_minus_dry_mg_N_L": mix.tolist(),
            "reactor_NH_change_rain_minus_dry_mg_N_L": delta.tolist(),
            "sampled_budget_residual_mg_N_L": (delta - reaction - mix).tolist(),
        }

    for case, data in (("dry", dry), ("rain", rain)):
        j = int(data["nh"][peak_index, -1].argmax()) + peak_index.start
        result.setdefault("weekly_clarifier_inlet_peaks", {})[case] = [
            clock(j),
            float(data["nh"][j, -1]),
        ]
    result["wet_effluent_peak_clock"] = clock(peak)
    result["unit_order"] = list(TANKS)
    (out / "rain-peak-diagnosis.json").write_text(
        json.dumps(result, indent=2, allow_nan=False) + "\n", encoding="utf-8"
    )
    fields = (
        ("nh", "NH_mg_N_L"),
        ("nitrif", "nitrification_kg_NOx_N_d"),
        ("net", "net_NH_biology_mg_N_L_d"),
        ("mixing", "NH_hydraulic_mixing_mg_N_L_d"),
        ("do", "DO_mg_L"),
        ("autotroph", "autotroph_mg_COD_L"),
    )
    names = ["day"]
    columns = [t]
    for case, data in (("dry", dry), ("rain", rain)):
        for key, dimension in fields:
            for tank, numbers in zip(TANKS, data[key].T, strict=True):
                names.append(f"{case}_{tank}_{dimension}")
                columns.append(numbers)
        for label, values in (
            ("plant_inflow_m3_d", data["q"]),
            ("plant_influent_NH_mg_N_L", data["upstream_nh"]),
            ("C1_inlet_NH_mg_N_L", data["nh"][:, -1]),
            ("C1_effluent_NH_mg_N_L", data["c1"][:, 0]),
            ("C1_layer5_NH_mg_N_L", data["c1"][:, inlet_layer]),
        ):
            names.append(f"{case}_{label}")
            columns.append(values)
    np.savetxt(
        out / "rain-reactor-and-clarifier.csv",
        np.column_stack(columns),
        delimiter=",",
        fmt="%.14g",
        header=",".join(names),
        comments="",
    )
    plot_peak(out, t, dry, rain, end, peak)


def plot_peak(out, t, dry, rain, end, peak):
    import matplotlib

    matplotlib.use("Agg")
    from matplotlib import pyplot as plt

    fig, axes = plt.subplots(3, 2, sharex=True, figsize=(11, 8), layout="constrained")
    fig.suptitle("MLE rain — reactor and clarifier response")
    colors = ("#2274a0", "#a05431", "#477748")
    for col, indices in enumerate(((0, 1), (2, 3, 4))):
        for r, var, ylabel in (
            (0, "nh", "Ammonium [mg N/L]"),
            (1, "nitrif", "Nitrification [kg NOx-N/d]"),
        ):
            ax = axes[r, col]
            for c, i in zip(colors, indices):
                ax.plot(t, dry[var][:, i], c=c, ls="--")
                ax.plot(t, rain[var][:, i], c=c, label=TANKS[i])
            ax.set(title="Anoxic tanks" if col == 0 else "Aerobic tanks", ylabel=ylabel)
            ax.legend(frameon=False, fontsize=8)
    for ax, key, col, label in (
        (axes[2, 0], "nh", -1, "Clarifier feed"),
        (axes[2, 1], "c1", 0, "Final effluent"),
    ):
        ax.plot(t, dry[key][:, col], c=colors[0], ls="--", label="Dry")
        ax.plot(t, rain[key][:, col], c=colors[0], label="Rain")
        ax.set(
            title=label, ylabel="Ammonium [mg N/L]", xlabel="Day since scenario start"
        )
        ax.legend(frameon=False, fontsize=8)
    for ax in axes.flat:
        ax.set_xlim(t[end] - 0.42, t[peak] + 0.38)
        ax.axvspan(t[end] - 0.42, t[end], color="#a8d6e9", alpha=0.4)
        ax.axvline(t[peak], c="#788693", ls=":")
        ax.grid(alpha=0.2)
    fig.savefig(out / "rain-peak-diagnosis.png", dpi=150)
    plt.close(fig)


def diagnose(out, weather):
    analyze(out, *load_data(out, weather))
