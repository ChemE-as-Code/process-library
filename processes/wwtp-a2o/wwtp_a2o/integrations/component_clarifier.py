"""Nonreactive ten-layer transport of dissolved and particulate ASM2d components."""

import numpy as np
from numba import njit
from qsdsan.unit_operations import FlatBottomCircularClarifier
from qsdsan.unit_operations.static._clarifier import _settling_flux


# Core runs the worker in a temporary source tree.
@njit
def component_layer_rates(layers, inlet, flow, underflow, volume, area, feed, weights, settings):
    """Resolve the liquid transport and each component's share of the solids flux."""
    effluent = flow - underflow
    rates = np.empty_like(layers)
    rates[:feed] = effluent / volume * (layers[1 : feed + 1] - layers[:feed])
    rates[feed] = flow / volume * (inlet - layers[feed])
    rates[feed + 1 :] = underflow / volume * (layers[feed:-1] - layers[feed + 1 :])

    maximum, practical, rh, rp, fraction, maximum_floor, threshold = settings
    tss = layers @ weights
    floor = min((inlet @ weights) * fraction, maximum_floor)
    flux = _settling_flux(tss, maximum, practical, floor, rh, rp, np.zeros(tss.size))
    for i in range(tss.size - 1):
        if tss[i] <= 0:
            continue
        down = flux[i]
        if i >= feed or tss[i + 1] > threshold:
            down = min(down, flux[i + 1])
        scale = area * down / (volume * tss[i])
        for j in range(weights.size):
            if weights[j] > 0:
                transfer = scale * layers[i, j]
                rates[i, j] -= transfer
                rates[i + 1, j] += transfer
    return rates


class LayeredComponentClarifier(FlatBottomCircularClarifier):
    """Use explicit component inventories, deriving TSS rather than integrating it twice."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        n = len(self.components)
        labels = self._state_header[:n]
        self._state_header = [
            f"Layer {layer} {label}" for layer in range(1, self.N_layer + 1) for label in labels
        ] + [self._state_header[n]]
        self._tss_weights = self.components.x * self.components.i_mass

    def _init_state(self):
        super()._init_state()
        n = len(self.components)
        concentrations = np.tile(self._state[:n], (self.N_layer, 1))
        inlet = self._ins_QC[0, :-1]
        tss = inlet @ self._tss_weights
        if tss > 0:
            concentrations += np.outer(
                self._state[-self.N_layer :], inlet * self.components.x / tss
            )
        elif np.any(self._state[-self.N_layer :]):
            raise ValueError(
                "Cannot initialize clarifier solids without an inlet solids composition"
            )
        self._state = np.r_[concentrations.ravel(), self._state[n]]
        self._dstate = np.zeros_like(self._state)

    @property
    def layer_tss(self):
        return self._state[:-1].reshape(self.N_layer, -1) @ self._tss_weights

    def get_retained_mass(self, biomass_IDs):
        layers = self._state[:-1].reshape(self.N_layer, -1)
        indices = self.components.indices(biomass_IDs)
        return (
            self.A_settle
            * self.h_layer
            * (layers[:, indices] @ self.components.i_mass[indices]).sum()
        )

    def _update_state(self):
        flow = self._state[-1] = self._ins_QC[0, -1]
        self._write_outlets(
            "state",
            self._state,
            (flow - self.underflow - self.wastage, self.underflow, self.wastage),
        )

    def _update_dstate(self):
        self._write_outlets("dstate", self._dstate, (self._dstate[-1], 0.0, 0.0))

    def _write_outlets(self, attribute, vector, flows):
        layers = vector[:-1].reshape(self.N_layer, -1)
        for outlet, concentration, flow in zip(
            self.outs, (layers[0], layers[-1], layers[-1]), flows, strict=True
        ):
            value = getattr(outlet, attribute)
            if value is None:
                setattr(outlet, attribute, np.r_[concentration, flow])
            else:
                value[:-1] = concentration
                value[-1] = flow

    def _compile_ODE(self):
        volume = self.A_settle * self.h_layer
        feed = self.feed_layer - 1
        underflow = self.underflow + self.wastage
        settings = np.array(
            (
                self.v_max,
                self.v_max_p,
                self.rh,
                self.rp,
                self.fns,
                self.maximum_nonsettleable_solids or 1e6,
                self.X_t,
            )
        )

        def ode(t, inlet, state, inlet_rate):
            layers = np.ascontiguousarray(state[:-1]).reshape(self.N_layer, -1)
            out = self._dstate[:-1].reshape(layers.shape)
            out[:] = component_layer_rates(
                layers,
                inlet[0, :-1].copy(),
                inlet[0, -1],
                underflow,
                volume,
                self.A_settle,
                feed,
                self._tss_weights,
                settings,
            )
            self._dstate[-1] = 0.0
            self._update_dstate()

        self._ODE = ode

    def jacobian_pattern(self, units):
        from scipy.sparse import lil_matrix

        # BioSTEAM assembles the A2/O ODE state in process order. The last
        # variable in each tank and in C1 carries the corresponding flow.
        n = len(self.components)
        width = n + 1
        start = (len(units) - 1) * width
        size = start + self.N_layer * n + 1
        pattern = lil_matrix((size, size), dtype=bool)
        for j in range(len(units) - 1):
            row = slice(j * width, (j + 1) * width)
            pattern[row, row] = True
            if j:
                pattern[row, (j - 1) * width : j * width] = True
        # Bottom-layer return sludge enters A1, and O3 recycles to A3.
        pattern[:width, -n - 1 :] = True
        pattern[2 * width : 3 * width, start - width : start] = True
        for i in range(self.N_layer):
            rows = slice(start + i * n, start + (i + 1) * n)
            neighbors = slice(start + max(i - 1, 0) * n, start + min(i + 2, self.N_layer) * n)
            pattern[rows, neighbors] = True
            pattern[rows, start - width : start] = True
        return pattern.tocsr()
