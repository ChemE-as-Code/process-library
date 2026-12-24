"""Screen the three NRTL sets of nrtl_sets.py against independent facts (DESIGN.md D-014):

  - ln gamma-infinity of ethyl acetate in water and of water in ethyl acetate, against the
    mutual solubility of the pair (ethyl acetate in water about 8 wt% at 25 C: PubChem/HSDB,
    8.0e4 mg/L at 25 C; 8.7 g per 100 ml at 20 C, ICSC);
  - the three binary azeotropes at 101.325 kPa against the experimental ones that Lai et al.
    (2007), Table 2, cite from Horsley (1973): EtOH/EtAc 71.81 C, x(EtOH) 0.462; EtOH/H2O
    78.174 C, x(EtOH) 0.9037; EtAc/H2O heteroazeotrope 70.38 C, vapour x(EtAc) 0.6885;
  - the binary liquid-liquid equilibrium of ester/water at 25, 40 and 70 C;
  - whether the stripper feed S8 (the decanter's aqueous phase, X-101) lies inside the three-
    component liquid-liquid gap of each set at the decanter's 313.15 K, and how far above the
    saturated aqueous phase of the same ethanol content it is.

Pure vapour pressures from thermo (Chemical.VaporPressure); ideal vapour. Run:
  uv run --project <core> python screen.py
"""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from nrtl_sets import NAMES, SETS, ln_gamma, ln_gamma_inf  # noqa: E402

from scipy.optimize import brentq, fsolve  # noqa: E402
from thermo import Chemical  # noqa: E402

CAS = {"ETOH": "64-17-5", "EAC": "141-78-6", "H2O": "7732-18-5"}
CHEM = {k: Chemical(v) for k, v in CAS.items()}
P0 = 101325.0


def psat(name, T):
    return CHEM[name].VaporPressure(T)


def gamma(setname, T, x):
    return [math.exp(v) for v in ln_gamma(setname, T, x)]


def bubble_T(setname, x, P=P0):
    """Bubble temperature and vapour composition of a homogeneous liquid x over NAMES."""

    def f(T):
        g = gamma(setname, T, x)
        return sum(x[i] * g[i] * psat(NAMES[i], T) for i in range(3)) - P

    T = brentq(f, 300.0, 420.0)
    g = gamma(setname, T, x)
    y = [x[i] * g[i] * psat(NAMES[i], T) / P for i in range(3)]
    return T, y


def azeotrope(setname, pair):
    """x of the first component and T of the homogeneous binary azeotrope at 101.325 kPa (the
    point where y = x), or None."""
    i, j = (NAMES.index(p) for p in pair)

    def comp(x1):
        x = [0.0, 0.0, 0.0]
        x[i], x[j] = x1, 1 - x1
        return x

    def f(x1):
        T, y = bubble_T(setname, comp(x1))
        return y[i] - x1

    grid = [k / 100 for k in range(2, 99)]
    vals = [f(x) for x in grid]
    for k in range(len(grid) - 1):
        if vals[k] * vals[k + 1] < 0:
            x1 = brentq(f, grid[k], grid[k + 1])
            return x1, bubble_T(setname, comp(x1))[0]
    return None


def binary_lle(setname, T):
    """Mutual solubility of ester and water at T: (x_EAC in the water-rich phase, x_EAC in the
    ester-rich phase), from equal activities."""
    iE, iW = NAMES.index("EAC"), NAMES.index("H2O")

    def comp(x):
        v = [0.0, 0.0, 0.0]
        v[iE], v[iW] = x, 1 - x
        return v

    def eq(p):
        xa, xo = p
        ga, go = gamma(setname, T, comp(xa)), gamma(setname, T, comp(xo))
        return [xa * ga[iE] - xo * go[iE], (1 - xa) * ga[iW] - (1 - xo) * go[iW]]

    sol, info, ier, _ = fsolve(eq, [0.02, 0.9], full_output=True)
    if ier != 1 or abs(sol[0] - sol[1]) < 1e-3:
        return None
    return float(sol[0]), float(sol[1])


def heteroazeotrope(setname):
    """T and the vapour ester mole fraction where the two liquid phases of the binary together
    boil at 101.325 kPa."""

    def total(T):
        lle = binary_lle(setname, T)
        if lle is None:
            return None
        xa = lle[0]
        x = [0.0, xa, 1 - xa]
        g = gamma(setname, T, x)
        return sum(x[i] * g[i] * psat(NAMES[i], T) for i in range(3)) - P0, lle

    lo, hi = 330.0, 360.0
    try:
        T = brentq(lambda t: total(t)[0], lo, hi)
    except Exception:
        return None
    lle = total(T)[1]
    x = [0.0, lle[0], 1 - lle[0]]
    g = gamma(setname, T, x)
    y = x[1] * g[1] * psat("EAC", T) / P0
    return T, y, lle


def ternary_lle(setname, T, z):
    """Two-liquid flash of z at T by successive substitution on the K values; (beta, x_aq, x_org)
    or None when the composition is one phase (or the two phases merge)."""
    # start from an ester-rich and a water-rich guess
    xa = [z[0], 0.02, 0.97]
    xo = [0.1, 0.85, 0.05]
    xa = [v / sum(xa) for v in xa]
    xo = [v / sum(xo) for v in xo]
    beta = 0.05
    for _ in range(2000):
        ga, go = gamma(setname, T, xa), gamma(setname, T, xo)
        K = [ga[i] / go[i] for i in range(3)]  # x_org / x_aq = gamma_aq / gamma_org
        # Rachford-Rice for the organic phase fraction beta: x_aq = z / (1 + beta (K - 1))
        def rr(b):
            return sum(z[i] * (K[i] - 1) / (1 + b * (K[i] - 1)) for i in range(3))

        try:
            beta = brentq(rr, 1e-9, 1 - 1e-9)
        except ValueError:
            return None
        nxa = [z[i] / (1 + beta * (K[i] - 1)) for i in range(3)]
        nxo = [K[i] * nxa[i] for i in range(3)]
        if max(abs(nxa[i] - xa[i]) + abs(nxo[i] - xo[i]) for i in range(3)) < 1e-12:
            xa, xo = nxa, nxo
            break
        xa, xo = nxa, nxo
    if max(abs(xa[i] - xo[i]) for i in range(3)) < 1e-4:
        return None
    return beta, xa, xo


def main():
    print("ln gamma-infinity (Aspen convention, ideal where the set has no pair)")
    print(f"{'set':6} {'T/K':>6} {'EAC in H2O':>11} {'H2O in EAC':>11} {'ETOH in H2O':>12} {'EAC in ETOH':>12}")
    for s in SETS:
        for T in (298.15, 343.15, 363.15):
            print(
                f"{s:6} {T:6.1f} {ln_gamma_inf(s, T, 'EAC', 'H2O'):11.2f} {ln_gamma_inf(s, T, 'H2O', 'EAC'):11.2f}"
                f" {ln_gamma_inf(s, T, 'ETOH', 'H2O'):12.2f} {ln_gamma_inf(s, T, 'EAC', 'ETOH'):12.2f}"
            )
    print("\nbinary azeotropes at 101.325 kPa (experiment: Horsley 1973 via Lai et al. 2007 Table 2)")
    print("  EtOH/EtAc: 71.81 C, x(EtOH) 0.462;  EtOH/H2O: 78.174 C, x(EtOH) 0.9037;  EtAc/H2O (hetero): 70.38 C, y(EtAc) 0.6885")
    for s in SETS:
        for pair in (("ETOH", "EAC"), ("ETOH", "H2O")):
            a = azeotrope(s, pair)
            print(f"  {s:6} {pair[0]}/{pair[1]}: " + (f"x({pair[0]}) {a[0]:.4f} at {a[1] - 273.15:.2f} C" if a else "no azeotrope"))
        h = heteroazeotrope(s)
        print(f"  {s:6} EAC/H2O: " + (f"y(EAC) {h[1]:.4f} at {h[0] - 273.15:.2f} C, liquids x(EAC) {h[2][0]:.4f} and {h[2][1]:.4f}" if h else "no heteroazeotrope (one liquid)"))
    print("\nbinary liquid-liquid equilibrium of ethyl acetate / water: x(EAC) in the water-rich and the ester-rich phase")
    print("  experiment: ethyl acetate in water about 8 wt% = x 0.0162 at 25 C (PubChem/HSDB 8.0e4 mg/L)")
    for s in SETS:
        for T in (298.15, 313.15, 343.15):
            r = binary_lle(s, T)
            if r:
                wt = r[0] * 88.105 / (r[0] * 88.105 + (1 - r[0]) * 18.015)
                print(f"  {s:6} {T - 273.15:5.1f} C: x_aq {r[0]:.4f} ({100 * wt:.1f} wt%), x_org {r[1]:.4f}")
            else:
                print(f"  {s:6} {T - 273.15:5.1f} C: one liquid phase")
    # the stripper feed S8: ETOH 0.00387, EAC 0.019835, H2O 0.976295 (flowsheet.yaml), at 313.15 K
    z = [0.00387, 0.019835, 0.976295]
    print("\nS8 (the decanter's aqueous phase, x ETOH 0.00387, EAC 0.019835, H2O 0.976295) at 313.15 K: two liquids if it lies inside the gap")
    for s in SETS:
        r = ternary_lle(s, 313.15, z)
        if r is None:
            print(f"  {s:6} one liquid phase (undersaturated in ester)")
        else:
            print(f"  {s:6} two liquids: organic {r[0]:.4f} of the moles; aqueous x {['%.4f' % v for v in r[1]]}, organic x {['%.4f' % v for v in r[2]]}"
                  f"  -> S8 holds {z[1] / r[1][1]:.2f} times the ester the aqueous phase can (the same split by Aspen's FLASH3: lle-probe-*.inp)")


if __name__ == "__main__":
    main()
