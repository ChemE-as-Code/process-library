"""Run the library's MLE reactor and clarifier models with BSM1 weather inputs."""

import json
import sys
from pathlib import Path

import numpy as np
import yaml
from iwa_reference import (
    COMPONENTS,
    FLOWS,
    GRID,
    indicator_components,
    interpolate,
    write_case,
)
from scipy.integrate import solve_ivp

HERE = Path(__file__).resolve().parent
PROCESS = HERE.parents[2] / "processes" / "wwtp-mle"
sys.path.insert(0, str(PROCESS))
import mle_worker

TANKS = ("A1", "A2", "O1", "O2", "O3")
Q_INT, Q_RAS, Q_WAS = FLOWS
LAYERS = {
    "SI": "S_I",
    "SS": "S_S",
    "SO": "S_O",
    "SNO": "S_NO",
    "SNH": "S_NH",
    "SND": "S_ND",
    "SALK": "S_ALK",
}


def run_qsd(out, mode, init, cases):
    const, weather, tanks, layers, _ = init
    system = mle_worker.build_system(
        {"model": "ASM1", "reactor": "CSTR", "clarifier_solubles": mode}
    )
    units = {u.ID: u for u in system.units}
    streams = mle_worker.process_streams(system)
    mle_worker.verify_connections(
        yaml.safe_load((PROCESS / "process/flowsheet.yaml").read_text()), streams
    )
    feed, eff = streams["INFLUENT"], streams["EFFLUENT"]
    reactor = units["O3"]
    clarifier = units["C1"]
    indices = [feed.components.index(key) for key in COMPONENTS]
    np.testing.assert_allclose(
        np.r_[[feed.conc[i] for i in indices], feed.get_total_flow("m3/day")],
        np.r_[const[:13], const[-1]] * np.r_[[1.0] * 12, 12, 1],
        atol=2e-7,
        rtol=0,
    )
    np.testing.assert_array_equal(
        [units[k].V_max for k in TANKS], [1000, 1000, 1333, 1333, 1333]
    )
    np.testing.assert_array_equal(
        [units[k].aeration.KLa for k in TANKS[2:]], [240, 240, 84]
    )
    np.testing.assert_array_equal(
        [units[k].aeration.DOsat for k in TANKS[2:]], [8, 8, 8]
    )
    np.testing.assert_array_equal(
        [
            clarifier.A_settle,
            clarifier.height,
            clarifier.N_layer,
            clarifier.feed_layer,
            clarifier._Qras,
            clarifier._Qwas,
        ],
        [1500, 4, 10, 5, Q_RAS, Q_WAS],
    )
    for name, initial in zip(TANKS, tanks, strict=True):
        units[name].set_init_conc(**(initial | {"S_ALK": 12 * initial["S_ALK"]}))
    clarifier.set_init_solubles(
        **{
            name: layers[key][0] * (12 if key == "SALK" else 1)
            for key, name in LAYERS.items()
        }
    )
    clarifier.set_init_TSS(layers["TSS"])

    options = {"rtol": 1e-6, "atol": 1e-8}
    system.simulate(
        state_reset_hook="reset_cache",
        t_span=(0, 150),
        method="BDF",
        max_step=1.0,
        **options,
    )
    steady = system.scope.sol
    if not steady.success or steady.t[-1] != 150:
        raise RuntimeError(steady.message)
    base_dae = system.DAE
    seed = steady.y[:, -1].copy()
    base_dae(150.0, seed.copy())
    system._write_state()
    print(f"{mode}: 150-day stabilization complete", flush=True)

    active = np.ones(seed.size, dtype=bool)
    hydraulic = [system._state_idx[name][1] - 1 for name in TANKS]
    hydraulic.append(system._state_idx["C1"][1] - clarifier.N_layer - 1)
    active[hydraulic] = False

    def simulate(initial, key, grid=None):
        data = weather[key].copy()
        data[:, 12] *= 12
        inflow, slopes = interpolate(data)
        full = initial.copy()

        def rhs(t, state):
            k = min(max(0, int(t * 96)), len(slopes) - 1)
            point = inflow(t)
            flow = point[-1]
            feed.state[indices] = point[:13]
            feed.state[-1] = flow
            feed.dstate[indices] = slopes[k, :13]
            feed.dstate[-1] = slopes[k, -1]
            streams["INTERNAL"].state[-1] = Q_INT
            streams["RAS"].state[-1] = Q_RAS
            reactor.split = [Q_INT, flow + Q_RAS]
            return base_dae(t, state)

        def reduced(t, state):
            full[active] = state
            return rhs(t, full)[active]

        with np.errstate(invalid="ignore", divide="ignore"):
            result = solve_ivp(
                reduced,
                (0, 14),
                initial[active],
                method="RK45",
                max_step=1 / 96,
                t_eval=grid,
                **options,
            )
        if not result.success or result.t[-1] != 14 or not np.isfinite(result.y).all():
            raise RuntimeError(result.message)
        reconstructed = np.broadcast_to(
            initial[:, None], (initial.size, result.t.size)
        ).copy()
        reconstructed[active] = result.y
        return reconstructed, rhs

    warm, _ = simulate(seed, "dry")
    checkpoint = warm[:, -1].copy()
    print(f"{mode}: 14-day dry warm-up complete", flush=True)
    for key in cases:
        states, rhs = simulate(checkpoint, key, GRID)
        rows = []
        for t, state in zip(GRID, states.T, strict=True):
            rhs(t, state.copy())
            rows.append(indicator_components(eff.state[indices], eff.state[-1]))
        np.testing.assert_allclose(
            np.asarray(rows)[:, 0], weather[key][:, -1] - Q_WAS, atol=1e-7, rtol=0
        )
        write_case(out, key, mode, GRID, states, rows)
        print(f"{mode}: {key} evaluation complete", flush=True)

    if mode == "bsm1-layered":
        (out / "layered-layout.json").write_text(
            json.dumps(system._state_idx, indent=2) + "\n"
        )
