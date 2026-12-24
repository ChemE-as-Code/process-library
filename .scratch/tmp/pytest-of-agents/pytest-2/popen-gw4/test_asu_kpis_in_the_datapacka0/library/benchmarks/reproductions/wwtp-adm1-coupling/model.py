"""Replay the three saved MLE/A2/O-to-ADM1 scenarios with native QSDsan equations."""

import json
from hashlib import sha256
from math import exp
from pathlib import Path

import numpy as np
import qsdsan as qs
from scipy.integrate import odeint

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parents[2]
STEP = 1 / 96
RTOL, ATOL = 1e-6, 1e-9
VFA = ("S_va", "S_bu", "S_pro", "S_ac")


def fixture(name, manifest):
    path = HERE / "fixtures" / f"{name}.npz"
    if sha256(path.read_bytes()).hexdigest() != manifest[name]:
        raise ValueError(f"{path.name} checksum differs")
    with np.load(path, allow_pickle=False) as archive:
        data = dict(archive)
    np.testing.assert_array_equal(data["day"], np.arange(1345) / 96)
    for weather in ("dry", "rain"):
        arr = data[weather]
        assert arr.shape == (1345, len(data["components"]) + 1)
        assert np.isfinite(arr).all() and arr[:, :-1].min() >= -1e-8
        np.testing.assert_array_equal(arr[:, -1], 385)
    np.testing.assert_allclose(data["dry"][:769], data["rain"][:769], rtol=0, atol=1e-8)
    return data


def mass_in(asm, row, a2o):
    oxygen, nitrate, nitrogen = (
        ("S_O2", "S_NO3", "S_N2") if a2o else ("S_O", "S_NO", "S_N2")
    )
    o, no, n2 = asm.indices((oxygen, nitrate, nitrogen))
    organic = np.maximum(0, asm.i_COD)
    nitrate_demand = asm.i_COD[n2] - asm.i_COD[no] if a2o else 40 / 14
    net_cod = organic @ row - row[o] - nitrate_demand * row[no]
    tkn = asm.i_N @ row - asm.i_N[[no, n2]] @ row[[no, n2]]
    return np.array([net_cod, tkn, asm.i_P @ row])


class A2OJunction(qs.unit_operations.ASM2dtomADM1):
    """Check nitrate demand on the reduction-to-N2 basis before any rescaling."""

    def balance_cod_tkn_tp(self, asm_vals, adm_vals):
        asm, adm = self.ins[0].components, self.outs[0].components
        incoming = mass_in(asm, asm_vals, a2o=True)
        outgoing = np.array(
            [adm.i_COD @ adm_vals, adm.i_N @ adm_vals, adm.i_P @ adm_vals]
        )
        np.testing.assert_allclose(incoming, outgoing, rtol=0, atol=1e-8)
        return adm_vals


class Coupling:
    def __init__(self, process, data, bicarbonate):
        self.a2o = process == "a2o"
        self.bicarbonate = bicarbonate
        self.conditions = json.loads(
            (PROJECT / "processes/wwtp-adm1/inputs/baseline.json").read_text(
                encoding="utf-8"
            )
        )["conditions"]
        parameters = self.conditions
        self.temperature = parameters["temperature_C"] + 273.15
        self.P = parameters["external_bar"]
        self.volume = 20 * data["dry"][0, -1]
        self.headspace = (
            self.volume * parameters["headspace_m3"] / parameters["liquid_m3"]
        )
        vapor = parameters["water_vapor_base_bar"] * exp(
            5290 * (1 / parameters["base_temperature_K"] - 1 / self.temperature)
        )
        self.vapor = vapor

        class Digester(qs.unit_operations.AnaerobicCSTR):
            def p_vapor(self, convert_to_bar=True):
                return vapor if convert_to_bar else 1e5 * vapor

        qs.main_flowsheet.set_flowsheet(
            qs.Flowsheet(f"coupling_{process}_{bicarbonate}")
        )
        pc = qs.process_models
        self.asm = asm = (pc.create_asm2d_cmps if self.a2o else pc.create_asm1_cmps)(
            set_thermo=False
        )
        np.testing.assert_array_equal(asm.IDs, data["components"])
        for attr in ("i_N", "i_COD", "i_C", "i_P"):
            if attr in data:
                for i in np.flatnonzero(data[attr] != getattr(asm, attr)):
                    setattr(asm[asm.IDs[i]], attr, data[attr][i])
        asm.refresh_constants()
        self.adm = adm = (
            pc.create_adm1_p_extension_cmps if self.a2o else pc.create_adm1_cmps
        )()
        if self.a2o:
            for name in ("X_PAO", "X_PP", "X_PHA", "S_I", "X_I"):
                for attr in ("i_C", "i_N", "i_P", "i_COD"):
                    value = getattr(asm[name], attr)
                    if getattr(adm[name], attr) != value:
                        setattr(adm[name], attr, value)
            adm.refresh_constants()
        thermo = qs.settings.get_thermo()
        was = qs.WasteStream("WAS", thermo=asm, T=self.temperature)
        self.feed = qs.WasteStream("AD_FEED", thermo=thermo, T=self.temperature)
        if self.a2o:
            self.model = model = pc.ADM1_p_extension(components=adm)
            self.link = A2OJunction(
                "JUNCTION",
                upstream=was,
                downstream=self.feed,
                thermo=thermo,
                adm1_model=model,
                asm2d_model=pc.ASM2d(components=asm),
                T=self.temperature,
                pH=7,
            )
        else:
            self.model = model = pc.ADM1(components=adm, kLa=parameters["kLa_per_day"])
            self.link = qs.unit_operations.ASMtoADM(
                "JUNCTION",
                upstream=was,
                downstream=self.feed,
                thermo=thermo,
                adm1_model=model,
                T=self.temperature,
                pH=7.2,
            )
        np.testing.assert_array_equal(asm.i_N, data["i_N"])
        if self.a2o:
            np.testing.assert_array_equal(asm.i_P, data["i_P"])
        self.conversion = pc.mass2mol_conversion(adm)
        self.IC, self.Cat, self.CH4 = adm.indices(("S_IC", "S_cat", "S_ch4"))
        self.alk = asm.index("S_ALK")
        initial = data[f"initial_{bicarbonate}"]
        np.testing.assert_equal(initial.shape, (len(adm) + 4,))
        row = self.map_feed(data["dry"][0], self.pH(initial))
        self.feed.set_flow_by_concentration(
            row[-1],
            dict(zip(adm.IDs[:-1], row[:-2], strict=True)),
            units=("m3/d", "mg/L"),
        )
        self.reactor = unit = Digester(
            "AD",
            ins=self.feed,
            outs=("GAS", "DIGESTATE"),
            thermo=thermo,
            model=model,
            T=self.temperature,
            V_liq=self.volume,
            V_gas=self.headspace,
            external_P=self.P,
            pipe_resistance=parameters["pipe_coefficient_m3_d_bar"],
        )
        unit.set_init_conc(
            **dict(zip(adm.IDs[:-1], initial[: len(adm) - 1] * 1000, strict=True))
        )
        unit._run()
        self.feed._init_state()
        unit._init_state()
        unit._state[:] = initial
        unit._update_state()
        self.native_ode = unit.ODE
        self.state_buffer = np.empty_like(initial)
        self.zero_inlet_derivative = np.zeros((1, len(adm) + 1))
        assert tuple(model._biogas_IDs) == ("S_h2", "S_ch4", "S_IC")

    def pH(self, state):
        self.model.rate_function(np.r_[state, self.temperature])
        return float(self.model.rate_function.params["root"].data["pH"])

    def map_feed(self, was, reactor_pH):
        raw = was[:-1].copy()
        if self.a2o:
            # Carbon-measured alkalinity is provided in mg C/L. The ASM2d
            # junction's charge equation consumes mol HCO3 equivalents/m3.
            raw[self.alk] /= 12
        self.link.pH = 7 if self.a2o else reactor_pH
        mapped = self.link.reactions(raw)
        for i in (self.IC, self.Cat):
            mapped[i] += self.bicarbonate / self.conversion[i]
        return np.r_[mapped, was[-1]]

    def rhs(self, time, state, inlet):
        self.state_buffer[:] = state
        self.state_buffer[-1] = inlet[0, -1]
        self.native_ode(time, inlet, self.state_buffer, self.zero_inlet_derivative)
        return self.reactor._dstate.copy()

    def jacobian(self, state, inlet):
        step = np.maximum(1e-10, np.sqrt(np.finfo(float).eps) * np.abs(state))
        base = self.rhs(0, state, inlet)
        work = state.copy()
        jac = np.empty((len(state), len(state)))
        for i, size in enumerate(step):
            work[i] += size
            jac[:, i] = (self.rhs(0, work, inlet) - base) / (work[i] - state[i])
            work[i] = state[i]
        return jac

    def replay(self, rows, initial):
        states = np.empty((len(rows), len(initial)))
        incoming = np.empty((len(rows), len(self.adm) + 1))
        states[0] = initial
        for i, (state, was) in enumerate(zip(states, rows, strict=True)):
            incoming[i] = self.map_feed(was, self.pH(state))
            if i + 1 == len(rows):
                break
            inlet = incoming[i : i + 1]
            if i % 24 == 0:
                jac = self.jacobian(state, inlet)
            options = {
                "args": (inlet,),
                "rtol": RTOL,
                "atol": ATOL,
                "tfirst": True,
                "tcrit": [STEP],
                "mxstep": 2000,
                "full_output": True,
            }
            result, info = odeint(
                self.rhs, state, [0, STEP], Dfun=lambda t, y, q, jac=jac: jac, **options
            )
            if (
                info["message"] != "Integration successful."
                or not np.isfinite(result[-1]).all()
            ):
                result, info = odeint(self.rhs, state, [0, STEP], **options)
            if (
                info["message"] != "Integration successful."
                or not np.isfinite(result[-1]).all()
            ):
                raise RuntimeError(
                    f"ADM1 did not complete interval {i}: {info['message']}"
                )
            states[i + 1] = result[-1]
        assert np.isfinite(states).all() and states[:, :-1].min() > -1e-7
        return states, incoming

    def diagnostics(self, rows, states, incoming):
        q = rows[:, -1]
        n = len(self.adm)
        liquid = states[:, :n]
        np.testing.assert_array_equal(q, incoming[:, -1])
        # The solver state retains a dummy Q coordinate. rhs uses the actual inlet Q.
        src = (
            np.array([mass_in(self.asm, row, self.a2o) for row in rows[:, :-1]])
            * q[:, None]
            / 1000
        )
        dst = (
            incoming[:, :-1]
            @ np.stack((self.adm.i_COD, self.adm.i_N, self.adm.i_P)).T
            * q[:, None]
            / 1000
        )
        count = 3 if self.a2o else 2
        np.testing.assert_allclose(src[:, :count], dst[:, :count], rtol=0, atol=1e-8)
        partial = (
            states[:, n : n + 3]
            * self.conditions["gas_constant_bar_m3_kmol_K"]
            * self.temperature
        )
        assert partial.min() > -1e-8
        partial = np.maximum(0, partial)
        wet_p = self.vapor + partial.sum(axis=1)
        gas = (
            np.maximum(
                0, self.conditions["pipe_coefficient_m3_d_bar"] * (wet_p - self.P)
            )
            * wet_p
            / self.P
        )
        methane = partial[:, 1] / wet_p
        values = {
            "net_COD_kg_d": dst[:, 0],
            "TKN_kgN_d": dst[:, 1],
            "wet_biogas_m3_d": gas,
            "methane_wet_mol_pct": 100 * methane,
            "pH": np.array([self.pH(s) for s in states]),
            "methane_kg_d": gas
            * methane
            * self.P
            * 16
            / (self.conditions["gas_constant_bar_m3_kmol_K"] * self.temperature),
        }
        if self.a2o:
            p, pp = self.adm.indices(("S_IP", "X_PP"))
            assert self.adm.i_P[p] == self.adm.i_P[pp] == 1
            total_p = liquid @ self.adm.i_P
            factor = np.exp(-STEP * q[:-1] / self.volume)
            np.testing.assert_allclose(
                total_p[1:],
                total_p[:-1] * factor + (dst[:-1, 2] / q[:-1]) * (1 - factor),
                rtol=0,
                atol=1e-7,
            )
            kinetics = self.model.rate_function.params
            ka = kinetics["Ka_base"] * qs.process_models.T_correction_factor(
                kinetics["T_base"], self.temperature, kinetics["Ka_dH"]
            )
            hyd = 10 ** (-values["pH"])
            stoich = self.model.stoichio_eval()
            ids = self.model.IDs
            acetate = ids.index("uptake_acetate")
            h2 = ids.index("uptake_h2")
            storage = [i for i, name in enumerate(ids) if name.startswith("storage_")]
            lysis = ids.index("lysis_XPP")
            rates = np.array(
                [
                    self.model.rate_function(np.r_[s, self.temperature]).copy()
                    for s in states
                ]
            )
            values.update(
                TP_kgP_d=dst[:, 2],
                dissolved_P_mgP_L=liquid[:, p] * 1000,
                polyP_mgP_L=liquid[:, pp] * 1000,
                VFA_mgCOD_L=liquid[:, self.adm.indices(VFA)].sum(axis=1) * 1000,
                carbonate_alkalinity_mgCaCO3_L=50000
                * liquid[:, self.IC]
                * self.conversion[self.IC]
                * ka[3]
                / (ka[3] + hyd),
                acetate_methane_formation_kg_d=rates[:, acetate]
                * stoich[acetate, self.CH4]
                * self.volume
                / 4,
                hydrogen_methane_formation_kg_d=rates[:, h2]
                * stoich[h2, self.CH4]
                * self.volume
                / 4,
                polyP_PHA_release_kgP_d=(rates[:, storage] @ stoich[storage, p])
                * self.volume,
                polyP_lysis_release_kgP_d=rates[:, lysis]
                * stoich[lysis, p]
                * self.volume,
            )
        assert all(np.isfinite(v).all() for v in values.values())
        return values
