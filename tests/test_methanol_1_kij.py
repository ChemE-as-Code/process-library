"""methanol-1 (#1923, D-025): the kij fit of CH4, H2 and CO2 in methanol and methanol-water.

The measurements are not in the library (scripts/fit_gas_methanol_kij.py reads NIST TRC's files),
so the fit itself is not repeated here. Tested are its equation of state against DWSIM 9.0.5
flashes, its ThermoML reader and its fit on made-up data, and the kij in process/simulation.yaml
against two measured values the fit did not use.
"""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path

import pytest

yaml = pytest.importorskip("yaml")
pytest.importorskip("scipy")

PLANT = Path(__file__).resolve().parents[1] / "processes" / "methanol-1"
SCRIPT = PLANT / "scripts" / "fit_gas_methanol_kij.py"


@pytest.fixture(scope="module")
def fit():
    spec = importlib.util.spec_from_file_location("fit_gas_methanol_kij", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.fixture(scope="module")
def entries():
    return yaml.safe_load((PLANT / "process" / "simulation.yaml").read_text(encoding="utf-8"))[
        "interaction_parameters"
    ]


@pytest.fixture(scope="module")
def kij(fit, entries):
    """DWSIM's own values with the plant's in their place, as the simulation uses them."""
    return {**fit.DWSIM_KIJ, **{tuple(e["components"]): e["kij"]["value"] for e in entries}}


def test_every_fitted_pair_is_recorded_with_its_source(entries):
    pairs = {tuple(e["components"]) for e in entries}
    assert pairs == {
        ("CH4", "CH3OH"), ("CH4", "H2O"), ("H2", "CH3OH"), ("CO2", "CH3OH"), ("CO2", "H2O"),
    }
    for e in entries:
        source = e["kij"]["source"]
        assert source.startswith("D-025: fitted to")
        assert " K, " in source and " MPa " in source and "deviation" in source


@pytest.mark.parametrize(
    ("gas", "p", "water", "x_dwsim"),
    # DWSIM 9.0.5, Peng-Robinson with the kij of simulation.yaml, flashes at 313.15 K (D-025);
    # water: its mole fraction in the gas-free liquid
    [
        ("CH4", 5e6, 0.0, 0.044787),
        ("CH4", 5e6, 0.196056 / (1 - 0.027394), 0.027394),
        ("H2", 3e6, 0.0, 0.005791),
        ("H2", 3e6, 0.201028 / (1 - 0.003163), 0.003163),
        ("CO2", 1e6, 0.0, 0.05409),
        ("CO2", 1e6, 0.198107 / (1 - 0.030752), 0.030752),
    ],
)
def test_the_equation_of_state_is_dwsims(fit, kij, gas, p, water, x_dwsim):
    solvent = {"CH3OH": 1 - water, "H2O": water} if water else {"CH3OH": 1.0}
    assert fit.solubility(gas, 313.15, solvent, kij, p=p) == pytest.approx(x_dwsim, rel=1e-3)


@pytest.mark.parametrize(("p", "measured"), [(4.88e6, 0.00748), (9.29e6, 0.0142)])
def test_hydrogen_agrees_with_a_measurement_outside_the_fit(fit, kij, p, measured):
    """Krichevskii and Efremova (1951) at 298.2 K, in IUPAC Solubility Data Series 5/6."""
    x = fit.solubility("H2", 298.2, {"CH3OH": 1.0}, kij, p=p)
    assert x == pytest.approx(measured, rel=0.06)
    without = fit.solubility("H2", 298.2, {"CH3OH": 1.0}, fit.DWSIM_KIJ, p=p)
    assert without < 0.65 * measured


def _var(number, kind, name, comp=None, phase="Liquid"):
    ident = {"VariableType": {kind: name, "tml_elements": [kind]}, "tml_elements": ["VariableType"]}
    if comp:
        ident["RegNum"] = {"nOrgNum": comp}
    return {"nVarNumber": number, "VariableID": ident, "VarPhaseID": {"eVarPhase": phase}}


def _x(number, comp, phase="Liquid"):
    group = {"CompositionAtPhaseEquilibrium": {"ePropName": "Mole fraction"}}
    return {
        "nPropNumber": number,
        "Property-MethodID": {"RegNum": {"nOrgNum": comp}, "PropertyGroup": group},
        "PropPhaseID": {"ePropPhase": phase},
    }


def _row(variables, properties):
    return {
        "VariableValue": [{"nVarNumber": i, "nVarValue": v} for i, v in enumerate(variables, 1)],
        "PropertyValue": [{"nPropNumber": i, "nPropValue": v} for i, v in enumerate(properties, 1)],
    }


def test_the_reader_takes_the_solvent_and_the_liquid_only(fit, tmp_path):
    temperature = _var(1, "eTemperature", "Temperature, K")
    total = _var(2, "ePressure", "Pressure, kPa")
    ratio = "Solvent: Amount ratio of component to other component of binary solvent"
    comps = [{"RegNum": {"nOrgNum": n}} for n in (1, 2, 3)]
    document = {
        "Compound": [
            {"RegNum": {"nOrgNum": n}, "sCommonName": [name]}
            for n, name in enumerate(("carbon dioxide", "methanol", "water", "acetone"), 1)
        ],
        "PureOrMixtureData": [
            {   # pure methanol; the gas phase's mole fraction is not a solubility
                "Component": comps[:2], "Variable": [temperature, total],
                "Property": [_x(1, 1), _x(2, 1, "Gas")],
                "NumValues": [_row([300.0, 1000.0], [0.05, 0.98])],
            },
            {   # 1 mol water per 4 mol methanol, and 64 wt% methanol (exactly 0.5 mol/mol)
                "Component": comps, "Variable": [temperature, total, _var(3, "eSolventComposition", ratio, 3)],
                "Property": [_x(1, 1)], "NumValues": [_row([300.0, 1000.0, 0.25], [0.03])],
            },
            {
                "Component": comps,
                "Variable": [temperature, _var(2, "ePressure", "Pressure, kPa", 1),
                             _var(3, "eSolventComposition", "Solvent: Mass fraction", 2)],
                "Property": [_x(1, 1)],
                "NumValues": [_row([300.0, 900.0, 32.0419 / (32.0419 + 18.0153)], [0.01])],
            },
            {   # another solvent: not read
                "Component": [comps[0], {"RegNum": {"nOrgNum": 4}}], "Variable": [temperature, total],
                "Property": [_x(1, 1)], "NumValues": [_row([300.0, 1000.0], [0.2])],
            },
        ],
    }
    path = tmp_path / "paper.json"
    path.write_text(json.dumps(document), encoding="utf-8")
    dry, wet, partial = fit.points(path, "made up")
    assert (dry["x"], dry["p"], dry["solvent"]) == (0.05, 1000.0, {"CH3OH": 1.0})
    assert wet["solvent"] == pytest.approx({"CH3OH": 0.8, "H2O": 0.2})
    assert partial["solvent"] == pytest.approx({"CH3OH": 0.5, "H2O": 0.5})
    assert (partial["p"], partial["p_gas"]) == (None, 900.0)


def test_the_fit_finds_the_kij_behind_made_up_data(fit):
    solvent, pair, held = {"CH3OH": 0.8, "H2O": 0.2}, ("CH4", "H2O"), {("CH4", "CH3OH"): -0.03}
    pts = [
        {"set": "made up", "gas": "CH4", "t": t, "p": p, "p_gas": None, "solvent": solvent,
         "x": fit.solubility("CH4", t, solvent, {**held, pair: -0.14}, p=p * 1e3)}
        for t in (300.0, 313.0) for p in (2000.0, 6000.0)
    ]
    assert len(fit.groups(pts)) == 2
    assert fit.fit(pair, pts, held) == pytest.approx(-0.14, abs=1e-3)
