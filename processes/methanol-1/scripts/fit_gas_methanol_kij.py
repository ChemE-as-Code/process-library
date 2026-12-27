"""Fit the Peng-Robinson kij of CH4, H2 and CO2 with methanol, and of CH4 and CO2 with water, to
measured solubilities in methanol and in methanol-water (D-025).

The measurements are read from the ThermoML files that NIST TRC publishes for the papers in
SOURCES. They are not copied into this repository: download each file once into
build/thermoml/ (ignored by git), "/" of the DOI written as "_" in the file name:

  curl -o build/thermoml/10.1021_je400684k.json https://trc.nist.gov/ThermoML/10.1021/je400684k.json

It needs those files, so this is no declared check script (library ADR 0069) and no CI job
runs it on the data; tests/test_methanol_1_kij.py tests its equation of state and its reader.

Model: Peng-Robinson (1976) with van der Waals mixing and the critical constants of DWSIM's
ChemSep database, because the kij go into DWSIM (process/simulation.yaml). At the temperature,
pressure and gas-free solvent of each point the gas mole fraction in the liquid is calculated.
1. kij gas/CH3OH: one constant minimises the sum of ln(x_calc / x_measured) squared over the
   data in pure methanol, each data set (one paper, one temperature) with the same weight.
2. kij gas/H2O: the same over the data in methanol-water with at least MIN_CH3OH methanol, with
   the kij of step 1 and DWSIM's own CH3OH/H2O kij held. It is a parameter for the crude
   methanol (0.81 CH3OH, gas-free), not for gases in water.

Run: cheme run scripts/fit_gas_methanol_kij.py [--data DIR]
"""

import argparse
import json
import math
from pathlib import Path

import numpy as np
from scipy.optimize import minimize_scalar

ROOT = Path(__file__).resolve().parents[1]
R = 8.314462618
MW = {"CH3OH": 32.0419, "H2O": 18.0153}
# Tc (K), Pc (Pa), acentric factor of DWSIM 9.0.5's ChemSep database, single facts; with them
# this script and a DWSIM flash give the same gas mole fraction within 0.03 % (D-025)
CRIT = {
    "CH4": (190.56, 4.599e6, 0.011),
    "H2": (33.19, 1.313e6, -0.215993),
    "CO2": (304.21, 7.383e6, 0.223621),
    "CH3OH": (512.64, 8.097e6, 0.565),
    "H2O": (647.14, 22.064e6, 0.344),
}
# The kij DWSIM 9.0.5 loads for the pairs used here, read from its property package (D-025).
# It has none (so 0) for CH4/CH3OH, H2/CH3OH and H2/H2O.
DWSIM_KIJ = {("CH3OH", "H2O"): -0.0778, ("CO2", "CH3OH"): 0.022,
             ("CO2", "H2O"): -0.12155, ("CH4", "H2O"): 0.5}
NAMES = {"methane": "CH4", "hydrogen": "H2", "carbon dioxide": "CO2", "methanol": "CH3OH", "water": "H2O"}

# gas -> fit window: T (K), highest pressure (kPa)
WINDOW = {"CH4": (290, 325, 10500), "H2": (290, 325, 3600), "CO2": (290, 325, 3200)}
MIN_CH3OH = 0.5  # gas-free mole fraction of methanol from which aqueous data are fitted
# Lowest pressure (kPa) taken from a paper. Wise 2016 below 4 MPa: x/P more than doubles from
# 4 to 0.5 MPa, where Henry's law needs it nearly constant; those points are left out (D-025).
MIN_P = {"Wise 2016": 4000}
SOURCES = {
    "10.1016/j.jct.2012.03.028": "Nourozieh 2012",
    "10.1021/je400684k": "Frost 2014",
    "10.1016/j.fluid.2015.07.009": "Frost 2015",
    "10.1021/je034138j": "Xia S. 2004",
    "10.1016/j.fluid.2016.03.021": "Oliveira 2016",
    "10.1021/acs.jced.6b00296": "Wise 2016",
    "10.1016/j.tca.2004.12.001": "Descamps 2005",
    "10.1021/acs.jced.9b00676": "Wu 2019",
    "10.1021/je049803i": "Xia J. 2004",
    "10.1021/je0498614": "Xie 2005",
    "10.1016/j.jct.2012.10.002": "Kariznovi 2013",
    "10.1016/j.fluid.2017.12.004": "Hohler 2018",
    "10.1021/je101344v": "Gui 2011",
    "10.1016/j.fluid.2008.05.002": "Naidoo 2008",
    "10.1016/j.jct.2019.05.003": "Decultot 2019",
    "10.1016/j.jct.2015.01.001": "Jalili 2015",
    "10.1016/j.jct.2016.10.030": "Qureshi 2017",
    "10.1016/j.fluid.2012.02.018": "Hamada 2012",
}


def kij_of(kij, a, b):
    return kij.get((a, b), kij.get((b, a), 0.0))


def ln_phi(t, p, comps, z, kij, liquid):
    """Fugacity coefficients of Peng-Robinson (1976); p in Pa."""
    tc, pc, w = np.array([CRIT[c] for c in comps]).T
    m = 0.37464 + 1.54226 * w - 0.26992 * w**2
    a = 0.45724 * (R * tc) ** 2 / pc * (1 + m * (1 - np.sqrt(t / tc))) ** 2
    b = 0.0778 * R * tc / pc
    k = np.array([[kij_of(kij, i, j) if i != j else 0.0 for j in comps] for i in comps])
    aij = np.sqrt(np.outer(a, a)) * (1 - k)
    am, bm = z @ aij @ z, z @ b
    A, B = am * p / (R * t) ** 2, bm * p / (R * t)
    roots = np.roots([1, B - 1, A - 3 * B**2 - 2 * B, -(A * B - B**2 - B**3)])
    real = roots[abs(roots.imag) < 1e-9].real
    real = real[real > B]
    zf = real.min() if liquid else real.max()
    s2 = math.sqrt(2)
    return (b / bm * (zf - 1) - math.log(zf - B)
            - A / (2 * s2 * B) * (2 * aij @ z / am - b / bm)
            * math.log((zf + (1 + s2) * B) / (zf + (1 - s2) * B)))


def solubility(gas, t, solvent, kij, p=None, p_gas=None):
    """Mole fraction of *gas* in the liquid at t (K) and p (Pa), the total pressure, or at
    p_gas, its partial pressure (y P). *solvent*: gas-free liquid mole fractions."""
    comps = [gas, *solvent]
    ws = np.array(list(solvent.values()))
    x, y = np.array([1e-3, *(ws * 0.999)]), np.array([0.98, *(ws * 0.02)])
    total = p or p_gas / 0.95
    g = x[0]
    for _ in range(500):
        k = np.exp(ln_phi(t, total, comps, x, kij, True) - ln_phi(t, total, comps, y, kij, False))
        ks = ws @ k[1:]
        if k[0] == ks:  # both phases have become the same: no vapour-liquid solution
            break
        new = min(max((1 - ks) / (k[0] - ks), 1e-9), 0.95)
        x = np.array([new, *((1 - new) * ws)])
        y = k * x / (k @ x)
        target = p or p_gas / y[0]
        done = abs(new / g - 1) < 1e-10 and abs(target / total - 1) < 1e-10
        g, total = new, target
        if done:
            return g
    raise RuntimeError(f"no convergence: {gas} {t} K {total} Pa")


def _kind(node):
    """(kind, component number) of a ThermoML property, variable or constraint."""
    ident = node.get("Property-MethodID") or node.get("VariableID") or node.get("ConstraintID")
    comp = (ident.get("RegNum") or {}).get("nOrgNum")
    if "PropertyGroup" in ident:
        group = next(v for k, v in ident["PropertyGroup"].items() if k != "tml_elements")
        text, phase = group["ePropName"], (node.get("PropPhaseID") or {}).get("ePropPhase", "")
        if text == "Mole fraction" and phase != "Liquid":
            text = "other"
    else:
        types = ident.get("VariableType") or ident.get("ConstraintType")
        text = next(v for k, v in types.items() if k != "tml_elements")
        phase = (node.get("VarPhaseID") or node.get("ConstraintPhaseID") or {})
        if text == "Mole fraction" and "Gas" in phase.values():
            text = "other"
    return text, comp


def points(path, label):
    """Every solubility of one ThermoML file: dicts gas, t, p or p_gas (kPa), x, solvent, set."""
    data = json.loads(Path(path).read_text())
    names = {c["RegNum"]["nOrgNum"]: NAMES.get(c["sCommonName"][0]) for c in data["Compound"]}
    for block in data.get("PureOrMixtureData", []):
        comps = [names[c["RegNum"]["nOrgNum"]] for c in block["Component"]]
        gases = [c for c in comps if c in WINDOW]
        if None in comps or "CH3OH" not in comps or len(gases) != 1:
            continue
        gas = gases[0]
        fixed = [(_kind(c), c["nConstraintValue"]) for c in block.get("Constraint", [])]
        var = {v["nVarNumber"]: _kind(v) for v in block.get("Variable", [])}
        prop = {q["nPropNumber"]: _kind(q) for q in block["Property"]}
        for row in block["NumValues"]:
            vals = fixed + [(var[v["nVarNumber"]], v["nVarValue"]) for v in row["VariableValue"]]
            vals += [(prop[q["nPropNumber"]], q["nPropValue"]) for q in row["PropertyValue"]]
            pt = {"gas": gas, "p": None, "p_gas": None, "x": None, "set": label}
            meoh, molality, x_water = (None if "H2O" in comps else 1.0), None, None
            for (text, comp), v in vals:
                who = names.get(comp)
                if text == "Temperature, K":
                    pt["t"] = v
                elif text == "Pressure, kPa":
                    pt["p_gas" if who == gas else "p"] = v
                elif text.startswith("Vapor or sublimation pressure"):
                    pt["p"] = v
                elif text == "Mole fraction" and who == gas:
                    pt["x"] = v
                elif text == "Mole fraction" and who == "CH3OH" and "H2O" not in comps:
                    pt["x"] = 1 - v
                elif text == "Mole fraction" and who == "H2O":
                    x_water = v
                elif text == "Molality, mol/kg" and who == gas:
                    molality = v
                elif text == "Solvent: Mole fraction" and who == "CH3OH":
                    meoh = v
                elif text.startswith("Solvent: Amount ratio") and who in MW:
                    meoh = v / (1 + v) if who == "CH3OH" else 1 / (1 + v)
                elif text == "Solvent: Mass fraction" and who == "CH3OH":
                    n = v / MW["CH3OH"]
                    meoh = n / (n + (1 - v) / MW["H2O"])
            if x_water is not None and pt["x"] is not None:
                meoh = 1 - x_water / (1 - pt["x"])
            if meoh is None or "t" not in pt or not (pt["p"] or pt["p_gas"]):
                continue
            if molality is not None:
                n = 1000 / (meoh * MW["CH3OH"] + (1 - meoh) * MW["H2O"])
                pt["x"] = molality / (molality + n)
            if not pt["x"]:
                continue
            pt["solvent"] = {"CH3OH": meoh} if meoh > 0.99999 else {"CH3OH": meoh, "H2O": 1 - meoh}
            yield pt


def calc(pt, kij):
    p, pg = ((v * 1e3 if v else None) for v in (pt["p"], pt["p_gas"]))
    return solubility(pt["gas"], pt["t"], pt["solvent"], kij, p=p, p_gas=pg)


def groups(pts):
    """Data sets: (paper, methanol in the solvent, mean T) -> points of one isotherm; a new one
    starts where the temperature rises by more than 1 K."""
    out, last = [], None
    for q in sorted(pts, key=lambda q: (q["set"], round(q["solvent"]["CH3OH"], 2), q["t"])):
        key = (q["set"], round(q["solvent"]["CH3OH"], 2))
        if key != last or q["t"] - out[-1][1][-1]["t"] > 1:
            out.append((key, []))
        out[-1][1].append(q)
        last = key
    return {(*key, round(float(np.mean([q["t"] for q in g])), 1)): g for key, g in out}


def deviations(pts, kij):
    """Bias, mean and largest absolute deviation of the calculated gas mole fraction, percent."""
    r = [calc(q, kij) / q["x"] - 1 for q in pts]
    return 100 * float(np.mean(r)), 100 * float(np.mean(np.abs(r))), 100 * float(np.max(np.abs(r)))


def fit(pair, pts, held, near=None):
    """The kij of *pair* that fits *pts* best, every isotherm with the same weight; *held*: the
    other kij; *near*: search only within 0.15 of this value instead of scanning first."""
    sets = list(groups(pts).values())

    def error(q, kij):
        try:
            return math.log(calc(q, kij) / q["x"]) ** 2
        except (RuntimeError, ValueError):  # no vapour-liquid solution at this trial kij
            return 25.0

    def cost(k, data=sets):
        return sum(np.mean([error(q, {**held, pair: k}) for q in s]) for s in data)

    if near is None:
        # a scan first, on two points per isotherm: far from the solution the cost is flat
        grid, few = np.arange(-0.6, 0.61, 0.1), [[s[0], s[-1]] for s in sets]
        near = grid[int(np.argmin([cost(k, few) for k in grid]))]
    return float(minimize_scalar(cost, bounds=(near - 0.15, near + 0.15), method="bounded",
                                 options={"xatol": 1e-4}).x)


def in_window(q):
    lo, hi, pmax = WINDOW[q["gas"]]
    return lo <= q["t"] <= hi and MIN_P.get(q["set"], 0) <= (q["p"] or q["p_gas"]) <= pmax


def report(pair, pts, held, kij, title):
    print(f"\n{title} {'/'.join(pair)}: kij {kij[pair]:.3f}, {len(pts)} points,",
          "bias / AAD / max of x %.1f / %.1f / %.1f %%" % deviations(pts, kij),
          "; with DWSIM's own kij %.1f / %.1f / %.1f %%" % deviations(pts, DWSIM_KIJ))
    print("  set, CH3OH in the solvent, K: points, kPa, bias / AAD / max %, kij of the set alone")
    for (s, w, t), g in sorted(groups(pts).items(), key=lambda i: (-i[0][1], i[0][2])):
        ps = [q["p"] or q["p_gas"] for q in g]
        print(f"  {s}, {w}, {t}: {len(g)}, {min(ps):.0f}-{max(ps):.0f},",
              "%.1f / %.1f / %.1f" % deviations(g, kij), f", {fit(pair, g, held, near=kij[pair]):.3f}")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--data", type=Path, default=ROOT / "build/thermoml")
    args = ap.parse_args()
    allpts = []
    for doi, label in SOURCES.items():
        path = args.data / (doi.replace("/", "_") + ".json")
        if not path.exists():
            ap.error(f"{path} is missing: https://trc.nist.gov/ThermoML/{doi}.json (see the docstring)")
        allpts += points(path, label)
    for gas in WINDOW:
        mine = [q for q in allpts if q["gas"] == gas and in_window(q)]
        dry = [q for q in mine if "H2O" not in q["solvent"]]
        wet = [q for q in mine if "H2O" in q["solvent"] and q["solvent"]["CH3OH"] >= MIN_CH3OH]
        lean = [q for q in mine if "H2O" in q["solvent"] and 0.3 <= q["solvent"]["CH3OH"] < MIN_CH3OH]
        held, pair = dict(DWSIM_KIJ), (gas, "CH3OH")
        kij = {**held, pair: round(fit(pair, dry, held), 3)}
        report(pair, dry, held, kij, "Pure methanol,")
        if not wet:
            continue
        held, pair = dict(kij), (gas, "H2O")
        kij = {**held, pair: round(fit(pair, wet, held), 3)}
        report(pair, wet, held, kij, "Methanol-water,")
        if lean:
            print("  not fitted, below", MIN_CH3OH, "CH3OH: bias / AAD / max",
                  "%.1f / %.1f / %.1f %%" % deviations(lean, kij), f"({len(lean)} points)")


if __name__ == "__main__":
    main()
