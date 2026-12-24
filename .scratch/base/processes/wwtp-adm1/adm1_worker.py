"""Run the constant-feed IWA BSM2 ADM1 digester through the shared worker."""

from importlib.metadata import version
import json
from math import exp
from pathlib import Path
import sys


def solve(config):
    import numpy as np
    import qsdsan as qs

    parameters = config["conditions"]
    temperature = parameters["temperature_C"] + 273.15
    vapor = parameters["water_vapor_base_bar"] * exp(
        5290 * (1 / parameters["base_temperature_K"] - 1 / temperature)
    )
    external_pressure = parameters["external_bar"]
    pipe_coefficient = parameters["pipe_coefficient_m3_d_bar"]
    inlet_flow = parameters["Q_m3_d"]
    solver = config["solver"]

    class BSM2Digester(qs.unit_operations.AnaerobicCSTR):
        """Use the benchmark vapor pressure and its measured-basis gas initialization."""

        def p_vapor(self, convert_to_bar=True):
            return vapor if convert_to_bar else vapor * 1e5

        def _init_state(self):
            super()._init_state()
            start = len(self.components)
            gas = config["gas_initial_kmol_m3"]
            ids = self.model._biogas_IDs
            self._state[start : start + len(ids)] = [gas[key] for key in ids]

    class StandaloneSystem(qs.System):
        def _load_state(self):
            # BioSTEAM updates the unit state in-place during solver trial steps.
            state, indexes, rotation = super()._load_state()
            return state.copy(), indexes, rotation

    pc = qs.process_models
    qs.main_flowsheet.set_flowsheet(qs.Flowsheet("wwtp_adm1"))
    components = pc.create_adm1_cmps()
    conversion = pc.mass2mol_conversion(components)

    def convert_liquid(values):
        return {
            key: value
            if config["liquid_units"][key] == "kg COD/m3"
            else value / conversion[components.index(key)]
            for key, value in values.items()
        }

    feed = qs.WasteStream("SLUDGE_FEED", T=temperature)
    feed_mass = convert_liquid(config["liquid_feed"])
    feed.set_flow_by_concentration(inlet_flow, feed_mass, units=("m3/d", "kg/m3"))
    model = pc.ADM1(kLa=parameters["kLa_per_day"])
    reactor = BSM2Digester(
        "AD1",
        ins=feed,
        outs=("BIOGAS", "DIGESTATE"),
        model=model,
        T=temperature,
        V_liq=parameters["liquid_m3"],
        V_gas=parameters["headspace_m3"],
        external_P=external_pressure,
        pipe_resistance=pipe_coefficient,
    )
    initial_mass = convert_liquid(config["liquid_initial"])
    reactor.set_init_conc(**{key: 1e3 * value for key, value in initial_mass.items()})
    system = StandaloneSystem("digester", path=(reactor,))
    system.set_dynamic_tracker(reactor)
    days = solver["days"]
    system.simulate(
        t_span=(0, days),
        method=solver["method"],
        rtol=solver["rtol"],
        atol=solver["atol"],
        design_and_cost=False,
    )
    solution = system.scope.sol
    if (
        not solution.success
        or solution.t[-1] != days
        or not np.isfinite(solution.y).all()
    ):
        raise ValueError(f"ADM1 did not complete day {days}: {solution.message}")
    if solution.y.min() < -1e-8:
        raise ValueError("ADM1 integration produced negative concentrations")

    gas_ids = model._biogas_IDs
    n_liquid = len(components)
    np.testing.assert_allclose(
        solution.y[[components.index(key) for key in initial_mass], 0],
        list(initial_mass.values()),
        rtol=1e-10,
        atol=1e-14,
    )
    np.testing.assert_allclose(
        solution.y[n_liquid : n_liquid + len(gas_ids), 0],
        [config["gas_initial_kmol_m3"][key] for key in gas_ids],
        rtol=1e-12,
        atol=1e-14,
    )
    np.testing.assert_allclose(
        feed.state[[components.index(key) for key in feed_mass]] * 1e-3,
        list(feed_mass.values()),
        rtol=1e-8,
        atol=1e-13,
    )
    np.testing.assert_allclose(
        [feed.state[-1], solution.y[-1, -1]], inlet_flow, rtol=1e-8
    )

    final = solution.y[:, -1]
    partial = (
        final[n_liquid : n_liquid + len(gas_ids)]
        * parameters["gas_constant_bar_m3_kmol_K"]
        * temperature
    )
    dry_pressure = partial.sum()
    wet_pressure = dry_pressure + vapor
    methane = partial[gas_ids.index("S_ch4")]
    # The gas outflow in the balance is at headspace pressure. Normalize at constant T.
    vent = max(0, pipe_coefficient * (wet_pressure - external_pressure))
    model.rate_function(np.r_[final, temperature])
    ph = model.rate_function.params["root"].data["pH"]

    def cell(value, unit):
        return {"value": float(value), "unit": unit}

    streams = [
        {"id": "SLUDGE_FEED", "values": {"flow": cell(feed.state[-1], "m3/day")}},
        {
            "id": "BIOGAS",
            "values": {
                "flow": cell(vent * wet_pressure / external_pressure, "m3/day"),
                "methane_wet": cell(100 * methane / wet_pressure, "mol%"),
                "methane_dry": cell(100 * methane / dry_pressure, "mol%"),
            },
        },
        {
            "id": "DIGESTATE",
            "values": {"flow": cell(final[-1], "m3/day"), "pH": cell(ph, "1")},
        },
    ]
    return float(solution.t[-1]), streams


def main(request, response):
    if (request["schema"], request["mode"]) != ("cheme/worker-request/v1", "dynamic"):
        raise ValueError("ADM1 requires a dynamic v1 worker request")
    config = json.loads(Path(request["input"]).read_bytes())
    if (config["schema"], config["case"], config["model"]) != (
        "wwtp-adm1/input/v1",
        request["case"],
        "ADM1",
    ):
        raise ValueError("The configured input does not match the requested ADM1 case")
    qsdsan_version = version("qsdsan")
    if qsdsan_version != "1.5.3":
        raise ValueError(f"This benchmark uses QSDsan 1.5.3, found {qsdsan_version}")
    achieved, streams = solve(config)
    result = {
        "schema": "cheme/adapter-result/v2",
        "case": request["case"],
        "status": "completed",
        "outcome": {
            "mode": "dynamic",
            "convergence": "not-applicable",
            "integration": {
                "start": 0.0,
                "requested_end": config["solver"]["days"],
                "achieved_end": achieved,
                "time_unit": "day",
                "completed": True,
            },
            "steady_state": {"state": "not-evaluated"},
        },
        "solver": {
            "name": "QSDsan",
            "version": qsdsan_version,
            "method": "ADM1 / " + config["solver"]["method"],
        },
        "streams": streams,
        "units": [{"id": "AD1", "status": "simulated"}],
        "verification": {
            "gas_flow_basis": {
                "temperature_C": config["conditions"]["temperature_C"],
                "pressure_bar": config["conditions"]["external_bar"],
                "wet": True,
            },
            "digestate_pH_basis": "dimensionless",
        },
    }
    response.write_text(
        json.dumps(result, indent=2, allow_nan=False) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main(json.loads(Path(sys.argv[1]).read_bytes()), Path(sys.argv[2]))
