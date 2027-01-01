# /// script
# requires-python = ">=3.11,<3.13"
# dependencies = [
#     "idaes-pse==2.13.0",
#     "pyomo==6.11.0",
#     "pyyaml==6.0.3",
# ]
# ///
"""Run the IDAES HDA tutorial's base case and diagnose the gap to the cheme case (#302).

The flowsheet is built here from the specification in source.yaml. The property and reaction
modules are imported from a scratch checkout of IDAES/examples-pse at the commit pinned there;
none of that code is in this repository. Setup and command: README.md.

    uv run reference_run.py <examples-pse checkout> [--output reference-results.json] [--tables]

Cases solved (each changes only what it names; the later ones build on each other):

    base                    the reference as specified
    no_light_gas            H2 and CH4 kept out of the liquid
    psat                    base with the vapour pressures of benzene and toluene that cheme's backend uses
    psat_hvap               and with its heats of vaporisation
    psat_hvap_hrxn          and with its heat of reaction
    psat_hvap_hrxn_cpg      and with its heat capacities of hydrogen and methane (core v1.4.1)
    psat_hvap_hrxn_cpg_cpl  and with the liquid heat capacities of core v1.4.0 (a thousandth)

This is a diagnosis made after the frozen comparison: it gives no pass/fail verdict.
"""

from __future__ import annotations

import argparse
import datetime
import json
import logging
import math
import os
import platform
import subprocess
import sys
from importlib.metadata import version
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
COMPONENTS = ("benzene", "toluene", "hydrogen", "methane")
LIGHT = ("hydrogen", "methane")
HEAVY = ("benzene", "toluene")
CHEME_ID = {"benzene": "BZ", "toluene": "TOL", "hydrogen": "H2", "methane": "CH4"}
# Liquid fugacity balance target for the light gases in no_light_gas, as a mole fraction. Not
# zero: the module's phase flows have a lower bound of 1e-12 mol/s.
NO_LIGHT_GAS_FRACTION = 1e-11
SOLVER_OPTIONS = {"tol": 1e-8, "max_iter": 500}
# For a variant, which starts from a solution: stay close to it.
WARM_START = {"mu_init": 1e-8, "bound_push": 1e-10, "bound_frac": 1e-10}
# Variants in the order solved: case name -> (the case it starts from, the one thing changed).
VARIANTS = {
    "no_light_gas": ("base", "no_light_gas"),
    "psat": ("base", "psat"),
    "psat_hvap": ("psat", "hvap"),
    "psat_hvap_hrxn": ("psat_hvap", "hrxn"),
    "psat_hvap_hrxn_cpg": ("psat_hvap_hrxn", "cpg"),
    "psat_hvap_hrxn_cpg_cpl": ("psat_hvap_hrxn_cpg", "cpl"),
}


def number(text) -> float:
    """The leading number of a source.yaml value such as '600 K' or '0 W (adiabatic)'."""
    return float(str(text).split()[0])


def check_checkout(checkout: Path, commit: str) -> None:
    def git(*args: str) -> str:
        return subprocess.run(["git", "-C", str(checkout), *args], check=True, capture_output=True, text=True).stdout.strip()

    if git("rev-parse", "HEAD") != commit:
        sys.exit(f"{checkout} is not at the pinned commit {commit}")
    if git("status", "--porcelain", "--untracked-files=no"):
        sys.exit(f"{checkout} has local changes")


def backend_data() -> dict:
    """Pure-component data of the installed idaes-pse that cheme's backend reads."""
    from idaes.models.properties.modular_properties.examples.BT_ideal import configuration as bt
    from idaes.models.properties.modular_properties.examples.HC_PR import configuration as hc

    def value(entry):
        return entry[0] if isinstance(entry, tuple) else entry

    def psat(component: str, temperature: float) -> float:  # Reid et al. 4th ed., Wagner-type form
        data = bt["components"][component]["parameter_data"]
        a, b, c, d = (value(data["pressure_sat_comp_coeff"][k]) for k in "ABCD")
        x = 1 - temperature / value(data["temperature_crit"])
        return value(data["pressure_crit"]) * math.exp((a * x + b * x**1.5 + c * x**3 + d * x**6) / (1 - x))

    heat = {c: {p: value(bt["components"][c]["parameter_data"][f"enth_mol_form_{p}_comp_ref"]) for p in ("liq", "vap")} for c in HEAVY}
    light = {c: value(hc["components"][c]["parameter_data"]["enth_mol_form_vap_comp_ref"]) for c in LIGHT}
    gas_cp = {c: [value(hc["components"][c]["parameter_data"]["cp_mol_ig_comp_coeff"][k]) for k in "ABCD"] for c in LIGHT}
    return {
        "psat": psat,
        "dh_vap": {c: heat[c]["vap"] - heat[c]["liq"] for c in HEAVY},
        # The reference's enthalpies count from liquid benzene and toluene and gaseous hydrogen and
        # methane at 298.15 K, so its heat of reaction is on that basis (not all-gas).
        "dh_rxn": heat["benzene"]["liq"] + light["methane"] - heat["toluene"]["liq"] - light["hydrogen"],
        "gas_cp": gas_cp,
    }


def antoine_through(c: float, t1: float, p1: float, t2: float, p2: float) -> tuple[float, float]:
    """A and B of log10(P/bar) = A - B/(T + C) through two points, C given."""
    y1, y2 = math.log10(p1 / 1e5), math.log10(p2 / 1e5)
    b = (y2 - y1) / (1 / (t1 + c) - 1 / (t2 + c))
    return y1 + b / (t1 + c), b


def antoine(thermo, component: str, temperature: float) -> float:
    """Vapour pressure (Pa) of the reference's parameter block."""
    from pyomo.environ import value

    a, b, c = (value(getattr(thermo, f"pressure_sat_coeff_{k}")[component]) for k in "ABC")
    return 1e5 * 10 ** (a - b / (temperature + c))


def change_model(m, case: dict, change: str) -> None:
    """Change the named data of a converged model; everything else stays."""
    from pyomo.environ import value

    thermo, reaction = m.fs.thermo, m.fs.reaction
    flash_temperatures = [number(case["units"][u]["vapour_outlet_temperature"]) for u in ("F101", "F102")]
    data = backend_data()
    if change == "psat":  # exact at the two flash temperatures, the only ones where it is used at equilibrium
        fits = {c: antoine_through(value(thermo.pressure_sat_coeff_C[c]), *(x for t in flash_temperatures for x in (t, data["psat"](c, t)))) for c in HEAVY}
        for c, (a, b) in fits.items():
            thermo.pressure_sat_coeff_A[c] = a
            thermo.pressure_sat_coeff_B[c] = b
    if change == "hvap":
        for c, heat in data["dh_vap"].items():
            thermo.dh_vap[c] = heat
    if change == "hrxn":
        reaction.dh_rxn["R1"] = data["dh_rxn"]
    if change == "cpg":
        for c, coefficients in data["gas_cp"].items():
            for i, coefficient in enumerate(coefficients, 1):
                getattr(thermo, f"cp_ig_{i}")["Vap", c] = coefficient
    if change == "cpl":
        for i in range(1, 6):
            coefficient = getattr(thermo, f"cp_ig_{i}")
            for c in HEAVY:
                coefficient["Liq", c] = value(coefficient["Liq", c]) / 1000
    if change == "no_light_gas":
        # The module balances a constant against the liquid mole fraction of each light gas
        # (source.yaml light_gas_equilibrium); lower that constant in every state block.
        for expression in m.component_objects(descend_into=True):
            if expression.local_name == "fug_vap_comp":
                for gas in LIGHT:
                    expression[gas].set_value(NO_LIGHT_GAS_FRACTION)


def build(case: dict, modules):
    """The reference flowsheet, from the specification in source.yaml."""
    from idaes.core import FlowsheetBlock
    from idaes.models.unit_models import Flash, Heater, Mixer, PressureChanger, Separator, StoichiometricReactor
    from idaes.models.unit_models.pressure_changer import ThermodynamicAssumption
    from pyomo.environ import ConcreteModel, Constraint, TransformationFactory
    from pyomo.network import Arc

    thermo_module, reaction_module = modules
    spec = case["units"]
    m = ConcreteModel()
    fs = m.fs = FlowsheetBlock(dynamic=False)
    fs.thermo = thermo_module.HDAParameterBlock()
    fs.reaction = reaction_module.HDAReactionParameterBlock(property_package=fs.thermo)

    props = {"property_package": fs.thermo}
    fs.M101 = Mixer(**props, inlet_list=["toluene_feed", "hydrogen_feed", "recycle"])
    fs.H101 = Heater(**props, has_pressure_change=False, has_phase_equilibrium=True)
    fs.R101 = StoichiometricReactor(
        **props, reaction_package=fs.reaction, has_heat_of_reaction=True, has_heat_transfer=True, has_pressure_change=False
    )
    for name in ("F101", "F102"):
        setattr(fs, name, Flash(**props, has_heat_transfer=True, has_pressure_change=True))
    fs.S101 = Separator(**props, outlet_list=["purge", "recycle"])
    fs.C101 = PressureChanger(**props, compressor=True, thermodynamic_assumption=ThermodynamicAssumption.isothermal)

    links = [
        (fs.M101.outlet, fs.H101.inlet),
        (fs.H101.outlet, fs.R101.inlet),
        (fs.R101.outlet, fs.F101.inlet),
        (fs.F101.vap_outlet, fs.S101.inlet),
        (fs.S101.recycle, fs.C101.inlet),
        (fs.C101.outlet, fs.M101.recycle),
        (fs.F101.liq_outlet, fs.F102.inlet),
    ]
    for i, (source, destination) in enumerate(links):
        setattr(fs, f"link{i}", Arc(source=source, destination=destination))
    TransformationFactory("network.expand_arcs").apply_to(m)

    main_flows = {"liquid": "Liq", "vapour": "Vap"}
    for feed in ("toluene_feed", "hydrogen_feed"):
        given = case["feeds"][feed]
        port = getattr(fs.M101, feed)
        port.flow_mol_phase_comp[...].fix(number(given["every_other_phase_component"]))
        for key, text in given.items():
            phase, _, component = key.partition("_")
            if phase in main_flows:
                port.flow_mol_phase_comp[0, main_flows[phase], component].fix(number(text))
        port.temperature.fix(number(given["temperature"]))
        port.pressure.fix(number(given["pressure"]))

    fs.H101.outlet.temperature.fix(number(spec["H101"]["outlet_temperature"]))
    fs.R101.heat_duty.fix(number(spec["R101"]["heat_duty"]))
    key = (0, "Vap", "toluene")
    remaining = 1 - spec["R101"]["toluene_conversion"]
    fs.conversion = Constraint(expr=fs.R101.outlet.flow_mol_phase_comp[key] == remaining * fs.R101.inlet.flow_mol_phase_comp[key])
    for name in ("F101", "F102"):
        unit = getattr(fs, name)
        unit.vap_outlet.temperature.fix(number(spec[name]["vapour_outlet_temperature"]))
        unit.deltaP.fix(number(spec[name]["pressure_change"]))
    fs.S101.split_fraction[0, "purge"].fix(spec["S101"]["purge_fraction"])
    fs.C101.outlet.pressure.fix(number(spec["C101"]["outlet_pressure"]))
    return m


def initialise(m) -> list[str]:
    """Sequential start of the base case, torn at the H101 inlet; returns the units whose own
    initialisation routine failed (they are then solved as they stand)."""
    import idaes.logger as idaeslog
    from idaes.core.solvers import get_solver
    from idaes.core.util.exceptions import InitializationError
    from idaes.core.util.model_statistics import degrees_of_freedom
    from pyomo.network import SequentialDecomposition

    if degrees_of_freedom(m) != 0:
        sys.exit(f"degrees of freedom: {degrees_of_freedom(m)}, expected 0")
    fs = m.fs
    # First guess of the torn stream: the two fresh feeds, no recycle.
    feeds = [fs.M101.toluene_feed, fs.M101.hydrogen_feed]
    guess = {
        "flow_mol_phase_comp": {k: sum(f.flow_mol_phase_comp[k].value for f in feeds) for k in feeds[0].flow_mol_phase_comp},
        "temperature": {0: feeds[0].temperature[0].value},
        "pressure": {0: feeds[0].pressure[0].value},
    }
    failed = set()

    def start(unit) -> None:
        try:
            unit.initialize(outlvl=idaeslog.ERROR)
        except InitializationError:
            failed.add(unit.local_name)
            get_solver().solve(unit)

    sequence = SequentialDecomposition(tear_method="Wegstein", iterLim=3, select_tear_method="heuristic")
    sequence.set_guesses_for(fs.H101.inlet, guess)
    sequence.run(m, start)
    return sorted(failed)


def solve(m, name: str, options: dict) -> dict:
    from idaes.core.solvers import get_solver
    from pyomo.environ import check_optimal_termination

    result = get_solver(options=options).solve(m)
    if not check_optimal_termination(result):
        sys.exit(f"{name} did not converge: {result.solver.termination_condition}")
    return {"status": str(result.solver.status), "termination": str(result.solver.termination_condition)}


def stream(port) -> dict:
    from pyomo.environ import value

    return {
        "T_K": value(port.temperature[0]),
        "P_Pa": value(port.pressure[0]),
        "mol_s": {p: {c: value(port.flow_mol_phase_comp[0, p, c]) for c in COMPONENTS} for p in ("Liq", "Vap")},
    }


def total(s: dict, component: str | None = None) -> float:
    return sum(s["mol_s"][p][c] for p in ("Liq", "Vap") for c in ((component,) if component else COMPONENTS))


def results(m) -> dict:
    from pyomo.environ import value

    fs = m.fs
    ports = {
        "toluene_feed": fs.M101.toluene_feed,
        "hydrogen_feed": fs.M101.hydrogen_feed,
        "M101_out": fs.M101.outlet,
        "H101_out": fs.H101.outlet,
        "R101_out": fs.R101.outlet,
        "F101_vapour": fs.F101.vap_outlet,
        "F101_liquid": fs.F101.liq_outlet,
        "purge": fs.S101.purge,
        "recycle": fs.C101.outlet,
        "F102_vapour": fs.F102.vap_outlet,
        "F102_liquid": fs.F102.liq_outlet,
    }
    streams = {name: stream(port) for name, port in ports.items()}
    duties = {u: value(getattr(fs, u).heat_duty[0]) for u in ("H101", "R101", "F101", "F102")}
    extent = value(fs.R101.rate_reaction_extent[0, "R1"])
    product = streams["F102_vapour"]["mol_s"]["Vap"]
    cost = 3600 * 24 * 365 * (0.212e-7 * (-duties["F101"] - duties["R101"]) + 2.2e-7 * duties["H101"] + 1.9e-7 * duties["F102"])

    feeds = [streams[s] for s in ("toluene_feed", "hydrogen_feed")]
    products = [streams[s] for s in ("F102_vapour", "F102_liquid", "purge")]
    made = {"benzene": 1, "methane": 1, "toluene": -1, "hydrogen": -1}
    molar_mass = {c: value(fs.thermo.mw_comp[c]) for c in COMPONENTS}
    balance = {}
    for c in COMPONENTS:
        entering, leaving = sum(total(s, c) for s in feeds), sum(total(s, c) for s in products)
        scale = entering + max(made[c], 0) * extent
        balance[c] = (leaving - entering - made[c] * extent) / scale
    mass = [sum(molar_mass[c] * total(s, c) for s in group for c in COMPONENTS) for group in (feeds, products)]
    balance["total_mass"] = mass[1] / mass[0] - 1
    lowest = min(v for s in streams.values() for p in s["mol_s"].values() for v in p.values())
    inlet, outlet = (streams[s]["mol_s"]["Vap"]["toluene"] for s in ("H101_out", "R101_out"))
    return {
        "purity": product["benzene"] / (product["benzene"] + product["toluene"]),
        "operating_cost_per_a": cost,
        "duties_W": duties,
        "reaction_extent_mol_s": extent,
        "toluene_conversion": 1 - outlet / inlet,
        "relative_balance_errors": balance,
        "lowest_flow_mol_s": lowest,
        "streams": streams,
    }


def cheme_run(path: Path) -> dict:
    """Stream table and duties of a committed cheme run record, in the units used here."""
    run = json.loads(path.read_text(encoding="utf-8"))["cases"]["design"]
    molar_mass = {c["id"]: c["molar_mass"] for c in yaml.safe_load((HERE / "case/process/materials.yaml").read_text(encoding="utf-8"))["components"]}
    names = {"S3": "M101_out", "S4": "H101_out", "S5": "R101_out", "S7": "F101_vapour", "S8": "F101_liquid", "S9": "purge", "S10": "recycle", "S11": "F102_vapour", "S12": "F102_liquid"}
    streams = {}
    for entry in run["streams"]:
        if entry["id"] in names:
            v = entry["values"]
            x = v["composition"]["values"]
            flow = v["flow"]["value"] / 3.6 / sum(x[i] * molar_mass[i] for i in x)  # kg/h -> mol/s
            streams[names[entry["id"]]] = {
                "T_K": v["temperature"]["value"],
                "P_Pa": v["pressure"]["value"] * 1000,
                "mol_s": {c: flow * x[i] for c, i in CHEME_ID.items()},
            }
    units = {u["id"]: u["results"] for u in run["units"]}
    duty = {u: 1000 * units[u]["duty_kW"] for u in ("H1", "R1", "E1", "F1", "F2")}
    product = streams["F102_vapour"]["mol_s"]
    inlet, outlet = (streams[s]["mol_s"]["toluene"] for s in ("H101_out", "R101_out"))
    return {
        "purity": product["benzene"] / (product["benzene"] + product["toluene"]),
        "duties_W": {"H101": duty["H1"], "R101": duty["R1"], "F101": duty["E1"] + duty["F1"], "F102": duty["F2"]},
        "toluene_conversion": 1 - outlet / inlet,
        "streams": streams,
    }


def tables(cases: dict, cheme: dict) -> str:
    """The Markdown tables of comparison.md."""

    def change(new: float, old: float) -> str:
        return f"{round(100 * (new / old - 1), 2) + 0.0:+.2f} %" if abs(old) > 1e-4 else "-"

    def flow(x: float) -> str:
        return f"{x:.5f}" if x >= 1e-4 else f"{x:.1e}"

    reference = cases["base"]
    lines = ["| Stream | Quantity | Reference | cheme v1.4.0 | Difference |", "| --- | --- | --- | --- | --- |"]
    for name, theirs in cheme["v1.4.0"]["streams"].items():
        ours = reference["streams"][name]
        lines.append(f"| {name} | T, K | {ours['T_K']:.2f} | {theirs['T_K']:.2f} | {theirs['T_K'] - ours['T_K']:+.2f} |")
        lines.append(f"| | P, kPa | {ours['P_Pa'] / 1000:.3f} | {theirs['P_Pa'] / 1000:.3f} | {(theirs['P_Pa'] - ours['P_Pa']) / 1000:+.3f} |")
        sum_a, sum_b = total(ours), sum(theirs["mol_s"].values())
        lines.append(f"| | total, mol/s | {sum_a:.5f} | {sum_b:.5f} | {change(sum_b, sum_a)} |")
        for c in COMPONENTS:
            a, b = total(ours, c), theirs["mol_s"][c]
            lines.append(f"| | {c}, mol/s (mol %) | {flow(a)} ({100 * a / sum_a:.2f}) | {flow(b)} ({100 * b / sum_b:.2f}) | {change(b, a)} |")
    lines += ["", "| Quantity | Reference | cheme v1.4.0 | Difference | cheme v1.4.1 | Difference |", "| --- | --- | --- | --- | --- | --- |"]

    def row(label: str, get, digits: int) -> None:
        a, b, c = get(reference), get(cheme["v1.4.0"]), get(cheme["v1.4.1"])
        lines.append(f"| {label} | {a:.{digits}f} | {b:.{digits}f} | {change(b, a)} | {c:.{digits}f} | {change(c, a)} |")

    def flow_of(run: dict, name: str, c: str) -> float:
        flows = run["streams"][name]["mol_s"]
        return sum(p[c] for p in flows.values()) if "Vap" in flows else flows[c]

    row("R101 toluene conversion", lambda r: r["toluene_conversion"], 5)
    for flash in ("F101", "F102"):
        for c in HEAVY:
            row(f"{flash} {c} to vapour, fraction", lambda r: flow_of(r, f"{flash}_vapour", c) / (flow_of(r, f"{flash}_vapour", c) + flow_of(r, f"{flash}_liquid", c)), 5)
    for unit in ("H101", "R101", "F101", "F102"):
        row(f"{unit} duty, W", lambda r: r["duties_W"][unit], 1)
    lines += ["", "| Model | Purity | F102 duty, W | H101 duty, W | F101 duty, W | R101 outlet, K |", "| --- | --- | --- | --- | --- | --- |"]
    for name, r in (cases | {f"cheme {k}": v for k, v in cheme.items()}).items():
        d = r["duties_W"]
        lines.append(f"| {name} | {r['purity']:.6f} | {d['F102']:.2f} | {d['H101']:.1f} | {d['F101']:.1f} | {r['streams']['R101_out']['T_K']:.2f} |")
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("checkout", type=Path, help="scratch checkout of IDAES/examples-pse at the pinned commit")
    parser.add_argument("--output", type=Path, default=HERE / "reference-results.json")
    parser.add_argument("--tables", action="store_true", help="print the tables of comparison.md")
    args = parser.parse_args()

    source = yaml.safe_load((HERE / "source.yaml").read_text(encoding="utf-8"))
    commit = source["reference"]["commit"]
    check_checkout(args.checkout, commit)
    sys.path.insert(0, str(args.checkout.resolve() / "pkg"))
    sys.dont_write_bytecode = True
    os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")  # the model is small: more threads only add load
    from idaes.core.solvers import get_solver
    from idaes_examples.common.hda import hda_ideal_VLE, hda_reaction

    for logger in ("idaes", "pyomo"):
        logging.getLogger(logger).setLevel(logging.ERROR)
    status = {}
    models = {"base": build(source["case"], (hda_ideal_VLE, hda_reaction))}
    failed = initialise(models["base"])
    status["base"] = solve(models["base"], "base", SOLVER_OPTIONS)
    for name, (parent, change) in VARIANTS.items():
        models[name] = models[parent].clone()
        change_model(models[name], source["case"], change)
        status[name] = solve(models[name], name, SOLVER_OPTIONS | WARM_START)
    cases = {name: results(m) for name, m in models.items()}

    reported = source["reported_results"]["base_case"]
    base = cases["base"]
    computed = {
        "purity": base["purity"],
        "F102_heat_duty": base["duties_W"]["F102"],
        "F102_vapour_pressure": base["streams"]["F102_vapour"]["P_Pa"],
        "operating_cost": base["operating_cost_per_a"],
    }
    data = backend_data()
    base_thermo = models["base"].fs.thermo
    flash_t = [number(source["case"]["units"][u]["vapour_outlet_temperature"]) for u in ("F101", "F102")]
    record = {
        "about": "IDAES HDA tutorial base case, rerun by reference_run.py; a model result, not plant data. Flows in mol/s by phase, T in K, P in Pa, duties in W (positive into the unit).",
        "date": datetime.date.today().isoformat(),
        "reference_commit": commit,
        "versions": {
            "python": platform.python_version(),
            "idaes-pse": version("idaes-pse"),
            "pyomo": version("pyomo"),
            "ipopt": ".".join(map(str, get_solver().version()[:3])),
        },
        "solver": {"options": SOLVER_OPTIONS, "options_added_for_variants": WARM_START, "units_solved_after_failed_initialisation": failed, "cases": status},
        "reported_vs_rerun": {
            k: {"reported": reported[k]["value"], "rerun": v, "relative_deviation": v / reported[k]["value"] - 1} for k, v in computed.items()
        },
        "substituted_data": {
            "source": "idaes-pse example configurations BT_ideal (benzene, toluene) and HC_PR (hydrogen, methane)",
            "reference_vapour_pressure_Pa": {c: {f"{t:g} K": antoine(base_thermo, c, t) for t in flash_t} for c in HEAVY},
            "vapour_pressure_Pa": {c: {f"{t:g} K": data["psat"](c, t) for t in flash_t} for c in HEAVY},
            "heat_of_vaporisation_J_mol": data["dh_vap"],
            "heat_of_reaction_J_mol": data["dh_rxn"],
            "gas_heat_capacity_coefficients_J_mol_K": data["gas_cp"],
        },
        "cases": cases,
    }
    args.output.write_text(json.dumps(record, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(record["reported_vs_rerun"], indent=1))
    if args.tables:
        runs = {"v1.4.0": "2026-11-02-core-v1.4.0", "v1.4.1": "2026-11-02-core-v1.4.1"}
        print(tables(cases, {k: cheme_run(HERE / f"reruns/{v}-simulation-run.json") for k, v in runs.items()}))


if __name__ == "__main__":
    main()
