# check-script: DESIGN.md D-060
"""Peng-Robinson kij of H2, N2, CH4 and Ar with NH3 from measured solubilities (DESIGN.md D-060).

Run with `cheme run scripts/fit_gas_solubility.py` (numpy, scipy, chemicals and thermo are in the
interpreter of a cheme with the `props` extra).
Fits one constant kij per pair to the measured mole fraction of the gas in liquid ammonia, prints
the fit's deviation from the data, the kij each isotherm alone would give, three checks on data the
fit does not use, and the deviation with the ChemSep kij, DWSIM's own. It fails when the kij of
process/simulation.yaml `interaction_parameters` are not the fitted ones. Nothing is written.

Model: the equation of state DWSIM solves (Peng-Robinson 1976, classical mixing, one kij per
pair). No database value is copied into this file; both sets are read when it runs:
- critical temperature, critical pressure and acentric factor from the package chemicals (MIT),
  its method HEOS: the constants of the published reference equations of state. DWSIM's differ a
  little; DESIGN.md D-060 gives what that does to the solubility DWSIM calculates;
- the ChemSep kij, for the comparison and for the gas-gas pairs of the mixture check, from the
  package thermo, which ships them with their licence (Artistic License 2.0). A pair it does not
  hold counts as 0, as in DWSIM.
Objective: least squares of ln(x_calc / x_measured), each
isotherm of each source with the same total weight, so that a source with many points at one
temperature does not outvote the others.

Data: experimental values as compiled in the IUPAC Solubility Data Series (vol. 4, 5/6, 10 and
27/28), from the original papers named below; DESIGN.md section 5 has the full references.
Points at 248-304 K and up to 210 bar are fitted (the separator is at 263 K and 147 bar), colder
ones only checked. Three slips of the compiled sheets are corrected here:
- Moore and Otto, H2: the compiled mole fractions are ten times those that follow from the
  compiled solubilities in cm3(STP)/g; the solubilities are used (they agree with the authors'
  smoothed values at 1 atm on the sheet before).
- Matous et al., Ar: the compiled mole fractions are ten times those of Kaminishi at the same
  temperature and pressure, with which the evaluator finds them in good agreement; divided by ten.
- Cannon et al., N2: the column of -50 degF is 227.6 K, not the 244.3 K compiled; it is outside
  the fit range either way and not used.
Two choices:
- Wiebe and Tremearne 1933, N2: the pressures, compiled to 0.1 MPa, are taken as the 25, 50, 100
  and 200 atm they round (as in the authors' other tables).
- Cannon et al. at 283 K is checked, not fitted: it needs a kij of 0.27, against 0.21-0.23 from
  the isotherms on both sides (Cannon at 255 K, Wiebe at 273 and 298 K). Its sheet gives the
  pressures as those of nitrogen alone.
"""

import math
from pathlib import Path

import numpy as np
import yaml
from chemicals import Pc, Tc, omega
from scipy.optimize import brentq, least_squares
from thermo.interaction_parameters import IPDB

R = 8.314462618
ATM = 1.01325  # bar
CAS = {"NH3": "7664-41-7", "H2": "1333-74-0", "N2": "7727-37-9", "CH4": "74-82-8", "AR": "7440-37-1"}
CONST = {  # Tc K, Pc Pa, acentric factor
    c: (Tc(cas, method="HEOS"), Pc(cas, method="HEOS"), omega(cas, method="HEOS"))
    for c, cas in CAS.items()
}
_TABLE = IPDB.get_ip_asymmetric_matrix("ChemSep PR", list(CAS.values()), "kij")
CHEMSEP_KIJ = {
    (a, b): _TABLE[i][j] for i, a in enumerate(CAS) for j, b in enumerate(CAS) if i < j
}
T_FIT = (248.0, 304.0)  # K
P_FIT = 210.0  # bar


def mole_fraction(cm3_per_g):
    """Mole fraction from cm3 of gas (273.15 K, 1 atm, 22414 cm3/mol) per gram of ammonia."""
    n = cm3_per_g / 22414.0 * 17.0305
    return n / (1.0 + n)


def points(source, temperature, *pairs):
    return [(source, temperature, p, x) for p, x in pairs]


def partial(source, temperature, *pairs):
    """Points measured at a gas partial pressure: total = partial + NH3 vapour pressure (model)."""
    return [(source, temperature, p + psat(temperature), x) for p, x in pairs]


# ---- the equation of state


def _pure(c, t):
    tc, pc, w = CONST[c]
    m = 0.37464 + 1.54226 * w - 0.26992 * w * w
    a = 0.45724 * (R * tc) ** 2 / pc * (1 + m * (1 - math.sqrt(t / tc))) ** 2
    return a, 0.0778 * R * tc / pc


def ln_phi(comps, z, t, p, kij, liquid):
    """ln of the fugacity coefficients; *p* in bar; *kij* by (component, component)."""
    p = p * 1e5
    a, b = np.array([_pure(c, t) for c in comps]).T
    k = np.array([[kij.get((i, j), kij.get((j, i), 0.0)) for j in comps] for i in comps])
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
    f = lambda p: (ln_phi(["NH3"], one, t, p, {}, True) - ln_phi(["NH3"], one, t, p, {}, False))[0]
    return brentq(f, 0.6 * _edmister(t), 1.5 * _edmister(t))


def _edmister(t):
    """Edmister's estimate of the vapour pressure (bar), only to bracket the model's own."""
    tc, pc, w = CONST["NH3"]
    return pc / 1e5 * 10 ** (7 / 3 * (1 + w) * (1 - tc / t))


def solubility(gases, dry, t, p, kij):
    """Mole fractions of *gases* in the liquid at *t*, *p*; *dry*: their fractions of the vapour's
    gas part (one gas: [1.0])."""
    comps = ["NH3", *gases]
    dry = np.array(dry)
    x, y_nh3 = np.full(len(gases), 1e-3), min(0.9, psat(t) / p)
    for _ in range(500):
        lx = np.concatenate([[1 - x.sum()], x])
        vy = np.concatenate([[y_nh3], (1 - y_nh3) * dry])
        k = np.exp(ln_phi(comps, lx, t, p, kij, True) - ln_phi(comps, vy, t, p, kij, False))
        new_x, new_y = vy[1:] / k[1:], k[0] * lx[0]
        done = np.max(abs(new_x / x - 1)) < 1e-10 and abs(new_y - y_nh3) < 1e-12
        x, y_nh3 = new_x, new_y
        if done:
            return x
    raise RuntimeError(f"no equilibrium at {t} K, {p} bar for {gases}")


# ---- the data: source, T/K, total pressure/bar, mole fraction of the gas in the liquid
MO = "Moore 1972"
MATOUS_T = (253.15, 263.15, 273.15, 283.15, 293.15, 303.15)
DATA = {
    "H2": [
        *points("Wiebe 1937", 273.15, (101.32, 0.00506), (202.65, 0.00986)),
        *points("Wiebe 1934", 298.15, (50.7, 0.00338), (101.3, 0.00745), (202.7, 0.01503)),
        *points("Heise 1972", 298.15, (28.90, 0.00166), (53.45, 0.00370), (100.7, 0.00769),
                (202.15, 0.01555)),
        *[(MO, t, p * ATM, mole_fraction(s)) for t, p, s in (
            (248.14, 7.55, 0.2837), (248.65, 7.54, 0.2843), (248.62, 7.59, 0.2756),
            (248.84, 16.36, 0.6669), (248.20, 16.35, 0.6935), (248.48, 14.42, 0.5907),
            (248.76, 14.64, 0.5996), (249.04, 14.57, 0.5977), (249.32, 14.51, 0.5857),
            (248.76, 16.60, 0.7101), (248.76, 16.58, 0.6885),
            (273.34, 15.76, 0.8378), (273.34, 21.52, 1.2692), (273.34, 21.52, 1.2625),
            (273.28, 18.93, 1.0732), (273.26, 18.93, 1.0725),
            (293.04, 15.66, 0.7634), (293.04, 15.66, 0.7621),
            (295.11, 17.74, 0.9450), (295.11, 17.74, 0.9595))],
    ],
    "N2": [
        *points("Wiebe 1937", 273.15, (101.32, 0.00597), (202.65, 0.01032)),
        *points("Wiebe 1933", 298.15, (25 * ATM, 0.00168), (50 * ATM, 0.00434),
                (100 * ATM, 0.00907), (200 * ATM, 0.01679)),
        *points("Heise 1972", 298.15, (29.5, 0.00209), (58.4, 0.00515), (85.45, 0.00800),
                (205.1, 0.01780)),
        *partial("Cannon 1968", 255.4, *[(20.7, x) for x in (0.00104, 0.00094, 0.00102, 0.00100)],
                 *[(48.3, x) for x in (0.00236, 0.00222, 0.00220, 0.00222)]),
    ],
    "CH4": [
        *points("Kaminishi 1965", 273.15, (50.8, 0.0128), (101.8, 0.0238), (150.9, 0.0315),
                (199.9, 0.0366)),
        *points("Kaminishi 1965", 298.15, (50.8, 0.0152), (101.8, 0.0322), (150.9, 0.0468),
                (199.9, 0.0583)),
    ],
    "AR": [
        *points("Kaminishi 1965", 273.15, (50.8, 0.00561), (101.8, 0.01084), (150.9, 0.01509),
                (199.9, 0.01845)),
        *points("Kaminishi 1965", 298.15, (50.8, 0.00717), (101.8, 0.01535), (150.9, 0.02245),
                (199.9, 0.02859)),
        *points("Michels 1961", 298.48, (25.447, 0.00307), (50.741, 0.0078), (76.091, 0.0119),
                (101.396, 0.0161), (202.175, 0.0291)),
        *points("Heise 1972", 298.15, (105.05, 0.01664)),
        *[("Matous 1970", t, 27.7, x) for t, x in zip(
            MATOUS_T, (0.00274, 0.00295, 0.00309, 0.00324, 0.00334, 0.00316), strict=True)],
        *[("Matous 1970", t, 47.1, x) for t, x in zip(
            MATOUS_T, (0.00416, 0.00491, 0.00533, 0.00573, 0.00614, 0.00674), strict=True)],
    ],
}
# Not fitted. H2 below the fit range, at about the product flash's 239 K: Moore and Otto
COLD_H2 = [(MO, t, p * ATM, mole_fraction(s)) for t, p, s in (
    (237.54, 13.99, 0.4820), (237.54, 13.99, 0.4777), (235.08, 18.07, 0.5904),
    (235.08, 18.07, 0.6053))]
# Not fitted. N2 at 283 K: Cannon et al.
WARM_N2 = partial("Cannon 1968", 283.2, *[(20.7, x) for x in (0.00136, 0.00130, 0.00131, 0.00122)],
                  *[(48.3, x) for x in (0.00353, 0.00342, 0.00334, 0.00352)])
# Not fitted. A gas of 60.6 % N2, 26.5 % CH4 and 12.9 % Ar over liquid ammonia: total mole
# fraction dissolved, Matous et al. The composition is taken as that of the vapour without NH3.
MIXTURE = (("N2", "CH4", "AR"), (0.606, 0.265, 0.129))
MIXTURE_DATA = [
    (243.15, 47.1, 0.00409), (273.15, 47.1, 0.00627), (283.15, 47.1, 0.00673),
    (303.15, 47.1, 0.00748), (243.15, 27.7, 0.00269), (253.15, 27.7, 0.00303),
    (263.15, 27.7, 0.00330), (273.15, 27.7, 0.00356), (283.15, 27.7, 0.00360),
    (293.15, 27.7, 0.00364), (303.15, 27.7, 0.00353),
]


def group(t):
    """The isotherm a point belongs to, to 5 K."""
    return 5 * round(t / 5)


def log_ratio(gas, rows, kij):
    k = {("NH3", gas): kij}
    return np.array([math.log(solubility([gas], [1.0], t, p, k)[0] / x) for _, t, p, x in rows])


def fit(gas, rows):
    keys = [(source, group(t)) for source, t, _, _ in rows]
    weight = np.array([1 / math.sqrt(keys.count(k)) for k in keys])
    return float(least_squares(lambda k: weight * log_ratio(gas, rows, k[0]), [0.1]).x[0])


def summary(ratio):
    d = 100 * (np.exp(ratio) - 1)
    return f"mean |dev| {np.mean(abs(d)):5.1f} %, bias {np.mean(d):+6.1f} %, range {d.min():+.1f} to {d.max():+.1f} %"


def main():
    fitted = {}
    for gas, rows in DATA.items():
        used = [r for r in rows if T_FIT[0] <= r[1] <= T_FIT[1] and r[2] <= P_FIT]
        fitted[gas] = k = round(fit(gas, used), 3)
        print(f"\nNH3-{gas}: kij = {k:.3f} from {len(used)} points, "
              f"{min(r[1] for r in used):.1f}-{max(r[1] for r in used):.1f} K, "
              f"{min(r[2] for r in used):.0f}-{max(r[2] for r in used):.0f} bar")
        print(f"  fitted kij            {summary(log_ratio(gas, used, k))}")
        print(f"  ChemSep kij (DWSIM's) {summary(log_ratio(gas, used, CHEMSEP_KIJ['NH3', gas]))}")
        for t in sorted({group(r[1]) for r in used}):
            iso = [r for r in used if group(r[1]) == t]
            print(f"  {t} K, {len(iso):2d} points: {summary(log_ratio(gas, iso, k))}; "
                  f"alone kij = {fit(gas, iso):.3f}")

    print("\nChecks on data not fitted")
    print(f"  H2 at 235-238 K: {summary(log_ratio('H2', COLD_H2, fitted['H2']))}")
    print(f"  N2 at 283 K: {summary(log_ratio('N2', WARM_N2, fitted['N2']))}")
    gases, dry = MIXTURE
    kij = {**CHEMSEP_KIJ, **{("NH3", g): fitted[g] for g in gases}}
    ratio = [math.log(solubility(gases, dry, t, p, kij).sum() / x) for t, p, x in MIXTURE_DATA]
    print(f"  N2/CH4/Ar mixture, 243-303 K: {summary(np.array(ratio))}")
    for (t, p, _), r in zip(MIXTURE_DATA, ratio, strict=True):
        print(f"    {t} K, {p} bar: {100 * (math.exp(r) - 1):+.1f} %")

    path = Path(__file__).resolve().parents[1] / "process" / "simulation.yaml"
    plant = {}
    for p in yaml.safe_load(path.read_text(encoding="utf-8")).get("interaction_parameters", []):
        gas = next((c for c in p["components"] if c != "NH3"), None)
        if "NH3" in p["components"]:
            plant[gas] = p["kij"]["value"]
    if plant != fitted:
        raise SystemExit(f"\nprocess/simulation.yaml has kij {plant}, the fit gives {fitted}")
    print("\nprocess/simulation.yaml interaction_parameters: the fitted kij")


if __name__ == "__main__":
    main()
