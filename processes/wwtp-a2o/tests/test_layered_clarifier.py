"""Checks for the opt-in soluble transport and its published result metadata."""

import json

import numpy as np
import pytest

from wwtp_a2o.domains.process.model import REACTORS, clarifier_solubles, validate_inputs
from wwtp_a2o.domains.process.simulation import calculate
from wwtp_a2o.foundation.runtime import ROOT
from wwtp_a2o.integrations.qsdsan import build_model, integrate
from wwtp_a2o.project.design_review import design_snapshot


@pytest.fixture
def data():
    return json.loads((ROOT / "inputs/baseline.json").read_bytes())


def test_clarifier_solubles_opt_in(data):
    assert clarifier_solubles(data) == "mixed"
    data["clarifier_solubles"] = "bsm1-layered"
    validate_inputs(data)
    with pytest.raises(ValueError, match="unmodified upstream reference"):
        build_model(data, REACTORS, upstream_reference=True)
    data["clarifier_solubles"] = "unknown"
    with pytest.raises(ValueError, match="clarifier_solubles"):
        validate_inputs(data)


def test_layered_clarifier_soluble_balance_and_outlet_mapping(data):
    data["clarifier_solubles"] = "bsm1-layered"
    data["solver"]["days"] = 0.2
    system, units, streams = build_model(data, REACTORS)
    solution = integrate(system, data["solver"])
    assert solution.success

    system.DAE(solution.t[-1], solution.y[:, -1].copy())
    system._write_state()
    c1 = units["C1"]
    components = c1.components
    phosphorus = components.index("S_PO4")
    layers = c1._state[: c1.N_layer * len(components)].reshape(c1.N_layer, -1)
    derivatives = c1._dstate[: layers.size].reshape(layers.shape)
    assert layers.shape[0] == 10
    assert "TSS10 [mg/L]" in c1._state_header
    assert abs(layers[0, phosphorus] - layers[-1, phosphorus]) > 1e-5
    assert streams["EFFLUENT"].state[phosphorus] == pytest.approx(layers[0, phosphorus])
    for key in ("RAS", "WAS"):
        assert streams[key].state[phosphorus] == pytest.approx(layers[-1, phosphorus])

    feed = streams["TO_CLARIFIER"].state
    emitted = sum(
        streams[key].state[-1] * streams[key].state[phosphorus]
        for key in ("EFFLUENT", "RAS", "WAS")
    )
    accumulated = c1.A_settle * c1.h_layer * derivatives[:, phosphorus].sum()
    np.testing.assert_allclose(feed[-1] * feed[phosphorus] - emitted, accumulated, atol=1e-8)


def test_layered_solids_require_layered_solubles(data):
    data["clarifier_solids"] = "bsm1-layered"
    with pytest.raises(ValueError, match="requires bsm1-layered clarifier_solubles"):
        validate_inputs(data)
    data["clarifier_solubles"] = "bsm1-layered"
    validate_inputs(data)
    data["clarifier_solids"] = "unknown"
    with pytest.raises(ValueError, match="clarifier_solids"):
        validate_inputs(data)


def test_component_layers_conserve_solutes_and_solids():
    from wwtp_a2o.integrations.component_clarifier import component_layer_rates

    # The same total solids load can contain different amounts of each component.
    layers = np.array([[1.0, 20.0, 30.0], [2.0, 33.0, 80.0], [8.0, 550.0, 1600.0]])
    inlet = np.array([3.0, 40.0, 90.0])
    weights = np.array([0.0, 1.5, 1.0])
    settings = np.array([474.0, 250.0, 0.000576, 0.00286, 0.00228, 1e6, 3000.0])
    flow, underflow, volume, area = 25000.0, 8000.0, 600.0, 1500.0
    rates = component_layer_rates(
        layers, inlet, flow, underflow, volume, area, 1, weights, settings
    )
    np.testing.assert_allclose(
        volume * rates.sum(axis=0),
        flow * inlet - (flow - underflow) * layers[0] - underflow * layers[-1],
        rtol=1e-12,
        atol=1e-8,
    )
    no_settling = settings.copy()
    no_settling[1] = 0.0
    advective = component_layer_rates(
        layers, inlet, flow, underflow, volume, area, 1, weights, no_settling
    )
    np.testing.assert_array_equal(rates[:, 0], advective[:, 0])
    assert np.all(rates[0, 1:] < advective[0, 1:])
    assert np.all(rates[-1, 1:] > advective[-1, 1:])


def test_layered_solids_are_published_and_available_for_design_review(data):
    data.update(clarifier_solubles="bsm1-layered", clarifier_solids="bsm1-layered")
    data["solver"]["days"] = 0.2
    calculation = calculate(data)
    assert calculation.result["status"] == "completed"
    assert calculation.result["verification"]["clarifier_solids"] == "bsm1-layered"
    snapshot = design_snapshot(data, calculation, "component-test")
    profile = snapshot["clarifier"]["layer_tss_mg_L"]
    assert len(profile) == 10
    assert profile[0] == pytest.approx(snapshot["streams"]["EFFLUENT"]["tss_mg_L"])
    for key in ("RAS", "WAS"):
        assert profile[-1] == pytest.approx(snapshot["streams"][key]["tss_mg_L"])
    assert profile[-1] > profile[0]


def test_layered_solids_kinetics_clear_inactive_metal_rates(data):
    data.update(clarifier_solubles="bsm1-layered", clarifier_solids="bsm1-layered")
    _, units, streams = build_model(data, REACTORS)
    model = units["O3"].suspended_growth_model
    components = streams["INFLUENT"].components
    metals = components.indices(("X_MeOH", "X_MeP"))
    reactions = model.indices(("precipitation", "redissolution"))
    state = np.zeros(len(components) + 1)
    state[components.indices(("S_PO4", "S_ALK"))] = [5, 60]
    state[metals] = 1.0
    assert np.all(model.rate_function(state)[reactions] > 0)
    state[metals] = 0.0
    np.testing.assert_array_equal(model.rate_function(state)[reactions], [0.0, 0.0])
