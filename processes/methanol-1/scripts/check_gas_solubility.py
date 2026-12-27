# check-script: DESIGN.md D-027
"""Independent check of the PR kij of CH4, H2 and CO2 with CH3OH on measured solubilities (D-027).

Run with `cheme run scripts/check_gas_solubility.py` (numpy, scipy, chemicals and thermo are in
the interpreter of a cheme with the `props` extra). The plant's kij are those of
scripts/fit_gas_methanol_kij.py (DESIGN.md D-025), which needs downloaded data files. This script
carries its data, partly from other sources (IUPAC Solubility Data Series), and runs in CI: it
prints the deviation of the plant's kij from the data, one kij per pair fitted to these data for
comparison, checks on data that fit does not use, and one flash of the recorded V-101 feed. It
fails when a kij of process/simulation.yaml misses the data by more than MAX_DEVIATION on average.
Nothing is written.

Model: the equation of state DWSIM solves (Peng-Robinson 1976, classical mixing, one kij per
pair). No database value is copied into this file; both sets are read when it runs:
- critical temperature, critical pressure and acentric factor from the package chemicals (MIT),
  its method HEOS: the constants of the published reference equations of state;
- the ChemSep kij, for the comparison and for the pairs without a plant kij, from the package
  thermo, which ships them with their licence (Artistic License 2.0). A pair it does not hold
  counts as 0. DWSIM's own table differs from it for some pairs (D-025).
Objective of the comparison fit: least squares of ln(x_calc / x_measured), each isotherm of each
source with the same total weight, so that a source with many points at one temperature does not
outvote the others.

Data: single measured values, each group under its original paper; none of the papers was read.
They are taken from the compilations of the IUPAC Solubility Data Series (SDS; volume and page
below) and from the NIST ThermoML Archive (TML; the record of the paper's DOI). DESIGN.md
section 4 has the full references. Only data around the separators' 313-315 K are fitted, because
the kij that fits an isotherm rises with temperature: 290-340 K, and up to 155 bar (twice the
75 bar of V-101) for CH4 and H2. CO2 is fitted up to 30 bar (at most 0.2 CO2 in the liquid): its
partial pressure in V-101 is about 3 bar, and near its critical point the fit would serve another
purpose. Choices:
- Frolich 1931, H2: read off a graph and classified as doubtful by the SDS evaluator; checked only.
- Values at a gas partial pressure of 1 atm are checked, not fitted: the compilers calculated them
  with ideal gas and Henry's law.
- Wu 2019: the record gives the partial pressure of the gas (x is proportional to it at every
  temperature); the total is taken as that plus the model's vapour pressure of methanol.
- Xia 2004 (CO2): molality in the record, converted here to mole fraction.
No compiled value had to be corrected.
"""

import json
import math
from pathlib import Path

import numpy as np
import yaml
from chemicals import Pc, Tc, omega
from scipy.optimize import brentq, least_squares
from thermo.interaction_parameters import IPDB

R = 8.314462618
ATM = 1.01325  # bar
M_CH3OH = 0.0320419  # kg/mol
CAS = {
    "H2": "1333-74-0", "CO": "630-08-0", "CO2": "124-38-9", "CH4": "74-82-8", "N2": "7727-37-9",
    "CH3OH": "67-56-1", "H2O": "7732-18-5",
}
CONST = {  # Tc K, Pc Pa, acentric factor
    c: (Tc(cas, method="HEOS"), Pc(cas, method="HEOS"), omega(cas, method="HEOS"))
    for c, cas in CAS.items()
}
_TABLE = IPDB.get_ip_asymmetric_matrix("ChemSep PR", list(CAS.values()), "kij")
CHEMSEP_KIJ = {
    frozenset((a, b)): _TABLE[i][j]
    for i, a in enumerate(CAS) for j, b in enumerate(CAS) if i < j
}
T_FIT = (290.0, 340.0)  # K
P_FIT = {"CH4": 155.0, "H2": 155.0, "CO2": 30.0}  # bar
MAX_DEVIATION = 10.0  # %, mean |deviation| of x allowed for the plant's kij; ASSUMED (D-027)


# ---- the equation of state


def _pure(c, t):
    tc, pc, w = CONST[c]
    m = 0.37464 + 1.54226 * w - 0.26992 * w * w
    a = 0.45724 * (R * tc) ** 2 / pc * (1 + m * (1 - math.sqrt(t / tc))) ** 2
    return a, 0.0778 * R * tc / pc


def ln_phi(comps, z, t, p, kij, liquid):
    """ln of the fugacity coefficients; *p* in bar; *kij* by frozenset of two components."""
    p = p * 1e5
    a, b = np.array([_pure(c, t) for c in comps]).T
    k = np.array([[kij.get(frozenset((i, j)), 0.0) for j in comps] for i in comps])
    aij = np.sqrt(np.outer(a, a)) * (1 - k)
    am, bm = z @ aij @ z, z @ b
    A, B = am * p / (R * t) ** 2, bm * p / (R * t)
    roots = np.roots([1, B - 1, A - 3 * B * B - 2 * B, -(A * B - B * B - B**3)])
    real = roots[abs(roots.imag) < 1e-9].real
    real = real[real > B]
    zf = real.min() if liquid else real.max()
    s = math.sqrt(2)
    return (
        b / bm * (zf - 1)
        - math.log(zf - B)
        - A / (2 * s * B) * (2 * (aij @ z) / am - b / bm)
        * math.log((zf + (1 + s) * B) / (zf + (1 - s) * B))
    )


def psat(t):
    one = np.array([1.0])
    tc, pc, w = CONST["CH3OH"]
    guess = pc / 1e5 * 10 ** (7 / 3 * (1 + w) * (1 - tc / t))  # Edmister, only to bracket
    f = lambda p: (ln_phi(["CH3OH"], one, t, p, {}, True)
                   - ln_phi(["CH3OH"], one, t, p, {}, False))[0]
    return brentq(f, 0.6 * guess, 1.5 * guess)


def solubility(gases, dry, t, p, kij):
    """Mole fractions of *gases* in liquid methanol at *t*, *p*; *dry*: their fractions of the
    vapour's gas part (one gas: [1.0]). Each step goes half way in ln x, so it cannot oscillate."""
    comps = ["CH3OH", *gases]
    dry = np.array(dry)
    x, y_s = np.full(len(gases), 1e-3), min(0.9, psat(t) / p)
    for _ in range(500):
        lx = np.concatenate([[1 - x.sum()], x])
        vy = np.concatenate([[y_s], (1 - y_s) * dry])
        k = np.exp(ln_phi(comps, lx, t, p, kij, True) - ln_phi(comps, vy, t, p, kij, False))
        new_x, new_y = np.sqrt(x * vy[1:] / k[1:]), k[0] * lx[0]
        done = np.max(abs(new_x / x - 1)) < 1e-8 and abs(new_y - y_s) < 1e-10
        x, y_s = new_x, new_y
        if done:
            return x
    raise RuntimeError(f"no equilibrium at {t} K, {p} bar for {gases}")


def flash(z, t, p, kij):
    """Liquid composition and vapour fraction of the feed *z* {component: mole fraction}."""
    comps = list(z)
    zf = np.array([z[c] for c in comps])
    zf = zf / zf.sum()
    tc, pc, w = np.array([CONST[c] for c in comps]).T
    k = pc / 1e5 / p * np.exp(5.373 * (1 + w) * (1 - tc / t))  # Wilson, only to start
    for _ in range(2000):
        rr = lambda v: float((zf * (k - 1) / (1 + v * (k - 1))).sum())
        v = brentq(rr, 1e-9, 1 - 1e-9)
        x = zf / (1 + v * (k - 1))
        y = k * x
        x, y = x / x.sum(), y / y.sum()
        new = np.exp(ln_phi(comps, x, t, p, kij, True) - ln_phi(comps, y, t, p, kij, False))
        if np.max(abs(new / k - 1)) < 1e-9:
            return dict(zip(comps, x, strict=True)), v
        k = np.sqrt(k * new)
    raise RuntimeError(f"the flash at {t} K, {p} bar did not converge")


# ---- the data: source, T/K, total pressure/bar, mole fraction of the gas in the liquid


def points(source, temperature, *pairs):
    return [(source, temperature, p, x) for p, x in pairs]


def partial(source, temperature, *pairs):
    """Points at a gas partial pressure: total = partial + CH3OH vapour pressure (model)."""
    return [(source, temperature, p + psat(temperature), x) for p, x in pairs]


def molal(source, temperature, *pairs):
    """Points with the solubility in mol per kg of methanol."""
    return [(source, temperature, p, m * M_CH3OH / (1 + m * M_CH3OH)) for m, p in pairs]


DATA = {
    "CH4": [
        # SDS 27/28 p. 631
        *points("Yarym-Agaev 1985", 298.2, (25, 0.02277), (50, 0.04404), (75, 0.06615),
                (100, 0.08080), (125, 0.09437)),
        *points("Yarym-Agaev 1985", 313.2, (25, 0.02279), (50, 0.04164), (75, 0.06043),
                (100, 0.07793), (125, 0.09200)),
        *points("Yarym-Agaev 1985", 338.2, (25, 0.02211), (50, 0.03934), (75, 0.05771),
                (100, 0.07239), (125, 0.08650)),
        # TML 10.1021/je400684k
        *points("Frost 2014", 298.87, (52.4, 0.04126), (61.4, 0.04747), (64.7, 0.04995),
                (81.0, 0.06329), (100.5, 0.08032), (120.7, 0.09749), (150.7, 0.11941)),
        # TML 10.1021/je034138j
        *points("Xia 2004 (CH4)", 298.15, (54.5, 0.04418), (120.0, 0.09121)),
    ],
    "H2": [
        # SDS 5/6 p. 437, 438, 439
        *points("Krichevskii 1937", 294.0, (76 * ATM, 0.0114)),
        *points("Krichevskii 1951", 298.2, (48.2 * ATM, 0.00748), (91.7 * ATM, 0.0142),
                (113 * ATM, 0.0175), (129 * ATM, 0.0198), (147 * ATM, 0.0227)),
        *points("Michels 1953", 297.55, (152, 0.0253)),
        # TML 10.1016/j.tca.2004.12.001
        *points("Descamps 2005", 291.20, (4.327, 0.00070), (12.92, 0.00196), (25.14, 0.00375),
                (31.04, 0.00477)),
        *points("Descamps 2005", 308.20, (7.52, 0.00134), (13.83, 0.00260), (26.35, 0.00484),
                (34.27, 0.00619)),
        # TML 10.1021/acs.jced.9b00676
        *partial("Wu 2019", 296.87, (2.368, 0.00040), (6.166, 0.00106), (11.027, 0.00190),
                 (16.07, 0.00273), (21.269, 0.00361), (26.491, 0.00453), (31.739, 0.00537)),
        *partial("Wu 2019", 320.34, (2.621, 0.00050), (6.209, 0.00115), (11.021, 0.00208),
                 (16.137, 0.00306), (21.165, 0.00400), (26.47, 0.00498)),
    ],
    "CO2": [
        # TML 10.1016/j.fluid.2017.12.004: sampled liquid, then the static measurements
        *points("Hohler 2018 (sampled)", 298.2, (5.08, 0.0291), (10.91, 0.0662),
                (16.66, 0.1187), (22.29, 0.1604), (28.38, 0.2088)),
        *points("Hohler 2018 (static)", 298.3, (1.88, 0.0112), (3.79, 0.0236), (6.90, 0.0444)),
        # TML 10.1016/j.jct.2012.10.002
        *points("Kariznovi 2013", 303.2, (10.2, 0.071), (19.8, 0.144)),
        *points("Kariznovi 2013", 323.2, (11.1, 0.054), (20.1, 0.104)),
        # TML 10.1021/acs.jced.9b00676
        *partial("Wu 2019", 300.78, (2.477, 0.0160), (4.856, 0.0315), (8.526, 0.0551),
                 (12.915, 0.0843), (17.528, 0.1164), (22.281, 0.1506), (27.119, 0.1847)),
        *partial("Wu 2019", 322.91, (3.192, 0.0147), (5.276, 0.0244), (9.124, 0.0414),
                 (13.56, 0.0614), (18.353, 0.0839), (23.308, 0.1081), (28.268, 0.1338)),
        # TML 10.1021/je049803i
        *molal("Xia 2004 (CO2)", 313.75, (0.4403, 2.96), (1.201, 7.24), (2.127, 12.24),
               (4.591, 23.85)),
        # TML 10.1021/je0498614
        *points("Xie 2005", 313.2, (9.3, 0.051)),
    ],
}
# Not fitted, printed as checks: pair, what, rows
CHECKS = [
    # SDS 27/28 p. 598, 599
    ("CH4", "at a partial pressure of 1 atm, 291-310 K", [
        *partial("Lannung 1960", 291.15, (ATM, 9.01e-4)),
        *partial("Lannung 1960", 298.15, (ATM, 8.71e-4)),
        *partial("Lannung 1960", 310.15, (ATM, 8.10e-4), (ATM, 8.30e-4)),
        *partial("Ben-Naim 1974", 298.15, (ATM, 8.62e-4)),
        *partial("Ben-Naim 1974", 303.15, (ATM, 8.34e-4))]),
    # SDS 5/6 p. 192
    ("H2", "at a partial pressure of 1 atm, 298 K", partial("Katayama 1976", 298.15,
                                                          (ATM, 1.62e-4))),
    # SDS 5/6 p. 436
    ("H2", "doubtful data of Frolich 1931, 298 K", points(
        "Frolich 1931", 298.15, (20, 0.0030), (50, 0.0069), (80, 0.0110), (100, 0.0136),
        (150, 0.0200))),
    # TML 10.1021/acs.jced.9b00676: warmer than the fit
    ("H2", "at 348 K", partial("Wu 2019", 348.26, (2.754, 0.00059), (10.462, 0.00223),
                               (26.082, 0.00560))),
]
# Not fitted: H2 and CO2 together over methanol at 298 K, liquid up to 0.2 CO2, up to 130 bar.
# T/K, p/bar, CO2 and H2 in the liquid, H2 and CO2 in the vapour; Bezanehtak et al. 2004,
# TML 10.1021/je0301491. The vapour's gas part is taken in the ratio of its H2 and CO2. The H2 of
# these points is high against the binary data too: at 15 bar H2 and only 0.04 CO2 in the liquid it
# is about 1.6 times what Descamps, Wu and Krichevskii give without CO2.
MIXTURE_DATA = [
    (298.0, 20, 0.0391, 0.0039, 0.7354, 0.2469), (298.0, 40, 0.0657, 0.0079, 0.7041, 0.2400),
    (298.0, 60, 0.1153, 0.0152, 0.7345, 0.2655), (298.0, 70, 0.1093, 0.0151, 0.7107, 0.2600),
    (298.0, 90, 0.1191, 0.0211, 0.6740, 0.3077), (298.0, 110, 0.1556, 0.0260, 0.6299, 0.2760),
    (298.0, 130, 0.1897, 0.0311, 0.6358, 0.3043),
]


def group(t):
    """The group of isotherms a point is printed with, to 5 K."""
    return 5 * round(t / 5)


def log_ratio(gas, rows, kij):
    k = {frozenset(("CH3OH", gas)): kij}
    return np.array([math.log(solubility([gas], [1.0], t, p, k)[0] / x) for _, t, p, x in rows])


def fit(gas, rows):
    keys = [(source, t) for source, t, _, _ in rows]
    weight = np.array([1 / math.sqrt(keys.count(k)) for k in keys])
    return float(least_squares(lambda k: weight * log_ratio(gas, rows, k[0]), [0.0]).x[0])


def summary(ratio):
    d = 100 * (np.exp(ratio) - 1)
    return (f"mean |dev| {np.mean(abs(d)):5.1f} %, bias {np.mean(d):+6.1f} %, "
            f"range {d.min():+.1f} to {d.max():+.1f} %")


def fit_all(plant):
    fitted = {}
    for gas, rows in DATA.items():
        outside = [r for r in rows if not (T_FIT[0] <= r[1] <= T_FIT[1] and r[2] <= P_FIT[gas])]
        if outside:
            raise SystemExit(f"points outside the fit range: {outside}")
        fitted[gas] = k = round(fit(gas, rows), 3) + 0.0
        print(f"\nCH3OH-{gas}: these data alone give kij = {k:.3f}, from {len(rows)} points, "
              f"{min(r[1] for r in rows):.1f}-{max(r[1] for r in rows):.1f} K, "
              f"{min(r[2] for r in rows):.0f}-{max(r[2] for r in rows):.0f} bar")
        used = plant[frozenset(("CH3OH", gas))]
        print(f"  this fit              {summary(log_ratio(gas, rows, k))}")
        print(f"  plant's kij {used:+.3f}    {summary(log_ratio(gas, rows, used))}")
        own = CHEMSEP_KIJ[frozenset(("CH3OH", gas))]
        note = " (none held: 0)" if own == 0 else ""
        print(f"  ChemSep kij           {summary(log_ratio(gas, rows, own))}{note}")
        for t in sorted({group(r[1]) for r in rows}):
            iso = [r for r in rows if group(r[1]) == t]
            low, high = min(r[1] for r in iso), max(r[1] for r in iso)
            span = f"{low:.1f}" if low == high else f"{low:.1f}-{high:.1f}"
            print(f"  plant's kij, {span} K, {len(iso):2d} points: {summary(log_ratio(gas, iso, used))}; "
                  f"alone kij = {fit(gas, iso):+.3f}")
        for source in dict.fromkeys(r[0] for r in rows):
            iso = [r for r in rows if r[0] == source]
            print(f"  plant's kij, {source}, {len(iso)} points: {summary(log_ratio(gas, iso, used))}")
    return fitted


def check_mixture(kij):
    ratio = []
    for t, p, x_co2, x_h2, y_h2, y_co2 in MIXTURE_DATA:
        dry = [y_h2 / (y_h2 + y_co2), y_co2 / (y_h2 + y_co2)]
        calc = solubility(["H2", "CO2"], dry, t, p, kij)
        ratio.append([math.log(calc[0] / x_h2), math.log(calc[1] / x_co2)])
    ratio = np.array(ratio)
    print(f"    H2  {summary(ratio[:, 0])}")
    print(f"    CO2 {summary(ratio[:, 1])}")


def flash_v101(process, sets):
    """One flash of the recorded V-101 feed S9 with each kij set, against the recorded S13."""
    run = json.loads((process / "simulation-run.json").read_text(encoding="utf-8"))
    case = run["cases"]["design"]
    s9, s13 = (next(s["values"] for s in case["streams"] if s["id"] == i) for i in ("S9", "S13"))
    aspen = {}

    def collect(node):
        if isinstance(node, dict):
            if node.get("stream") == "S13" and node.get("quantity") == "composition":
                aspen[node["component"]] = node["crosscheck"]
            for value in node.values():
                collect(value)
        elif isinstance(node, list):
            for value in node:
                collect(value)

    collect(json.loads((process / "simulation-run.aspen-plus.json").read_text(encoding="utf-8")))
    t, p = s9["temperature"]["value"], s9["pressure"]["value"] / 100
    print(f"\nOne flash of the recorded V-101 feed S9 at {t} K, {p:.0f} bar (not a plant result: the "
          "loop is not solved again)")
    print("  mole fraction in the liquid S13       CH4       H2      CO2  liquid, mol/mol feed")
    rows = {}
    for name, kij in sets.items():
        x, v = flash(s9["composition"]["values"], t, p, kij)
        rows[name] = (x, f"{1 - v:.4f}")
    rows["recorded DWSIM run"] = (s13["composition"]["values"], "")
    rows["recorded Aspen run (its own feed)"] = (aspen, "")
    for name, (x, liquid) in rows.items():
        print(f"  {name:34s}{x['CH4']:.5f}  {x['H2']:.5f}  {x['CO2']:.5f}  {liquid}")


def main():
    process = Path(__file__).resolve().parents[1] / "process"
    simulation = yaml.safe_load((process / "simulation.yaml").read_text(encoding="utf-8"))
    plant = {
        frozenset(p["components"]): p["kij"]["value"]
        for p in simulation.get("interaction_parameters", [])
    }
    missing = [g for g in DATA if frozenset(("CH3OH", g)) not in plant]
    if missing:
        raise SystemExit(f"process/simulation.yaml has no kij of CH3OH with {missing}")
    fitted = fit_all(plant)
    both = {**CHEMSEP_KIJ, **plant}

    print("\nChecks on other data (the plant's kij)")
    for gas, what, rows in CHECKS:
        print(f"  {gas} {what}: {summary(log_ratio(gas, rows, plant[frozenset(('CH3OH', gas))]))}")
    print(f"  H2 and CO2 together, 298 K, {MIXTURE_DATA[0][1]}-{MIXTURE_DATA[-1][1]} bar:")
    check_mixture(both)

    here = {**both, **{frozenset(("CH3OH", g)): k for g, k in fitted.items()}}
    flash_v101(process, {"plant's kij": both, "methanol pairs of this fit": here})

    failed = []
    for gas, rows in DATA.items():
        ratio = log_ratio(gas, rows, plant[frozenset(("CH3OH", gas))])
        mean = 100 * float(np.mean(abs(np.exp(ratio) - 1)))
        if mean > MAX_DEVIATION:
            failed.append(f"CH3OH-{gas} {mean:.1f} %")
    if failed:
        raise SystemExit(f"\nmean deviation above {MAX_DEVIATION:.0f} %: {', '.join(failed)}")
    print(f"\nthe plant's kij meet these data within {MAX_DEVIATION:.0f} % on average")


if __name__ == "__main__":
    main()
