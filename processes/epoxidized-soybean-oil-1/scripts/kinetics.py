# check-script: DESIGN.md D-005 (lumped rate constants of the epoxidation)
"""Fit the lumped one-liquid rate constants of process/reactions.yaml to open test results.

Source of the data: Olivieri, de Quadros and Giudici, "Epoxidation Reaction of Soybean Oil:
Experimental Study and Comprehensive Kinetic Modeling" (University of Sao Paulo repository
copy, SRC-1 in DESIGN.md): 250 g of soybean oil of iodine value 129, formic acid 85 wt% and
hydrogen peroxide 60 wt% added at once, 4 h in a bath, no mineral acid. Used here as facts:

- Test 17 (15 g acid, 100 g peroxide, bath 333 K): the oxirane oxygen at 2, 3 and 4 h and the
  iodine value at 4 h. Its temperature is only drawn in the paper, so it is taken as isothermal
  at the bath's 333.15 K: if it ran hotter, the constants fitted here are too high at 333 K,
  the unsafe direction for the accumulation (DESIGN.md D-011 therefore screens slower rates).
- Tests 01 to 08 (1000 rpm): final oxirane oxygen and iodine value and the highest temperature,
  with one overall heat transfer coefficient fitted (the paper's own average is 251 W/(m2 K)).

The model is the plant's: PFAF (reversible), EPOX, PDEC and ROPN on concentrations in the whole
liquid. The paper resolves two phases and their mass transfer; this lump does not. Activation
energies, the equilibrium constant and the first-order performic acid decomposition are the
paper's fitted or cited values (Tables 3 and 4). Fitted: k of PFAF, EPOX and ROPN at 343.15 K.

Run: `cheme run scripts/kinetics.py`. Exit 1 when reactions.yaml no longer holds the fit.
"""

import math
import sys
from pathlib import Path

import numpy as np
import yaml
from scipy.integrate import solve_ivp
from scipy.optimize import least_squares

ROOT = Path(__file__).resolve().parent.parent
R = 8.314462618
T_REF = 343.15
IODINE = 253.81
IV0 = 129.0
OIL = 250.0  # g
EA = {"PFAF": 50900.0, "EPOX": 38000.0, "PDEC": 97500.0, "ROPN": 47500.0}  # J/mol, Table 4
K_PDEC = 2.0e-4  # 1/s at 343.15 K, Table 4
K_EQ, DH_EQ = 0.95, -10781.0  # at 343.15 K, Table 3
DH = {"PFAF": -10.781, "EPOX": -174.723, "PDEC": -235.478, "ROPN": 37.71}  # kJ/mol, Table 3
AREA = 0.0201  # m2, Table 3
M = {"FA": 46.025, "HP": 34.014, "H2O": 18.015, "O": 15.999}

# test: acid solution g, peroxide solution g, bath K, oxirane oxygen %, iodine value, T max C
TESTS = {
    "01": (20, 100, 333.15, 6.29, 0.34, 90.7),
    "02": (20, 100, 313.15, 6.91, 3.77, 46.0),
    "03": (20, 80, 333.15, 6.17, 0.21, 92.8),
    "04": (20, 80, 313.15, 6.54, 4.12, 47.8),
    "05": (10, 100, 333.15, 5.85, 9.76, 62.9),
    "06": (10, 100, 313.15, 6.10, 4.71, 41.0),
    "07": (10, 80, 333.15, 5.56, 10.50, 65.4),
    "08": (10, 80, 313.15, 6.34, 4.51, 41.4),
}


def run(acid, peroxide, bath, k, u):
    """The test's (oxirane oxygen %, iodine value) at a time and its highest temperature; u in
    W/(m2 K), None: isothermal at the bath's temperature."""
    k1, k3, k5 = k
    volume = (OIL / 0.894 + acid / 1.17 + peroxide / 1.21) / 1000  # L
    heat = OIL * 2.07 + acid * 2.2 + peroxide * 3.3  # J/K
    double_bonds = OIL * IV0 / IODINE / 100
    t0 = bath if u is None else bath - peroxide * 3.3 * (bath - 298.15) / heat
    y0 = [
        acid * 0.85 / M["FA"],
        peroxide * 0.60 / M["HP"],
        0.0,
        (acid * 0.15 + peroxide * 0.40) / M["H2O"],
        double_bonds,
        0.0,
        0.0,
        t0,
    ]

    def rhs(_, y):
        fa, hp, pfa, w, db, ep = (max(v, 0.0) for v in y[:6])
        t = y[7]

        def a(e):
            return math.exp(-e / R * (1 / t - 1 / T_REF))

        k_eq = K_EQ * math.exp(-DH_EQ / R * (1 / t - 1 / T_REF))
        r1 = k1 * a(EA["PFAF"]) * (fa * hp - pfa * w / k_eq) / volume
        r3 = k3 * a(EA["EPOX"]) * pfa * db / volume
        r4 = K_PDEC * a(EA["PDEC"]) * pfa
        r5 = k5 * a(EA["ROPN"]) * ep * fa / volume
        q = -1000 * (r1 * DH["PFAF"] + r3 * DH["EPOX"] + r4 * DH["PDEC"] + r5 * DH["ROPN"])
        dt = 0.0 if u is None else (q - u * AREA * (t - bath)) / heat
        return [-r1 + r3 - r5, -r1, r1 - r3 - r4, r1 + r4, -r3, r3 - r5, r5, dt]

    def peak(t, y):
        return rhs(t, y)[7]

    # the peak temperature from the root of dT/dt, not from the solver's own steps: those jump with
    # the constants and make the residuals rough
    events = None if u is None else peak
    s = solve_ivp(rhs, (0, 14400), y0, method="LSODA", rtol=1e-9, atol=1e-11, dense_output=True, events=events)
    highest = max([y0[7], float(s.y[7, -1]), *(float(y[7]) for y in (s.y_events[0] if events else ()))])

    def quality(hours):
        y = s.sol(3600 * hours)
        mass = OIL + y[5] * M["O"] + y[6] * (M["FA"] + M["O"])
        return 100 * y[5] * M["O"] / mass, 100 * y[4] * IODINE / mass

    return quality, highest - 273.15


def residuals(p):
    k, u = np.exp(p[:3]), math.exp(p[3])
    quality, _ = run(15, 100, 333.15, k, None)
    out = [(quality(h)[0] - oo) / 0.1 for h, oo in ((2, 6.72), (3, 7.09), (4, 7.05))]
    out.append(quality(4)[1] - 0.08)
    for acid, peroxide, bath, oo, iv, t_max in TESTS.values():
        weight = 1.0 if bath > 330 else 3.0
        quality, t = run(acid, peroxide, bath, k, u)
        got = quality(4)
        out += [
            (got[0] - oo) / 0.5 / weight,
            (got[1] - iv) / 3.0 / weight,
            (t - t_max) / 5.0 / weight,
        ]
    return np.array(out)


def main() -> int:
    # Central differences with a step far above the solver's error (rtol 1e-9): scipy's default step
    # (about 1e-8) differentiates that error, and the fit then stops where the CPU's rounding takes it.
    fit = least_squares(
        residuals, np.log([3e-3, 5e-3, 1.5e-5, 600.0]), jac="3-point", diff_step=1e-3, xtol=1e-6, ftol=1e-10, gtol=1e-8
    )
    k = np.exp(fit.x[:3])
    u = math.exp(fit.x[3])
    print("k at 343.15 K, m3/(kmol s): PFAF %.4g, EPOX %.4g, ROPN %.4g; U %.0f W/(m2 K)" % (*k, u))
    quality, _ = run(15, 100, 333.15, k, None)
    for h, oo, iv in ((2, 6.72, None), (3, 7.09, None), (4, 7.05, 0.08)):
        got = quality(h)
        print(f"Test 17 at {h} h: oxirane oxygen {got[0]:.2f} (measured {oo}), iodine value {got[1]:.2f} ({iv})")
    for name, (acid, peroxide, bath, oo, iv, t_max) in TESTS.items():
        quality, t = run(acid, peroxide, bath, k, u)
        got = quality(4)
        print(
            f"Test {name}: oxirane oxygen {got[0]:.2f} ({oo}), iodine value {got[1]:.1f} ({iv}), "
            f"highest temperature {t:.0f} C ({t_max})"
        )
    held = {r["id"]: r for r in yaml.safe_load((ROOT / "process/reactions.yaml").read_text())["reactions"]}
    bad = 0
    for rid, value in (*zip(("PFAF", "EPOX", "ROPN"), k, strict=True), ("PDEC", K_PDEC)):
        law = held[rid]["rate"]["k"]
        plant = law["A"] * math.exp(-law["Ea"] / (R * T_REF))
        print(f"{rid}: A {value * math.exp(EA[rid] / (R * T_REF)):.4g} fitted, {law['A']:.4g} in reactions.yaml")
        bad += abs(plant / value - 1) > 0.02 or law["Ea"] != EA[rid]
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
