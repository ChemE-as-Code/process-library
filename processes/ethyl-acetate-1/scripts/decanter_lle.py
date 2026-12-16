"""Liquid-liquid split of the decanter D-101 of ethyl-acetate-1 (DESIGN.md D-007).

DWSIM's flash here is vapour-liquid only, so the decanter is a specified component split
(process/simulation.yaml, specs.D101.recoveries). This script gives the split from an NRTL
calculation with the parameters of Lai et al. (2007), Chem. Eng. Sci. 62, 878-898, Table 1
(EtAc system), tau = a + b / T, G = exp(-c tau), components acetic acid, ethanol, ethyl acetate,
water; acetic acid is taken as absent from the calculation (it is a trace in the decanter feed
and is assigned to the aqueous phase by the caller).

Run: cheme run scripts/decanter_lle.py [--T 313.15] [--stream S11]
  --stream S11 reads the molar composition and flow of that stream from process/flowsheet.yaml
  (a simulated stream), else the default feed of the first trial run is used.
It prints the phase compositions, the share of each component in the organic phase (the
recoveries of the simulation spec) and, with --check, the azeotropes of the same parameter set
against Lai et al.'s Table 2 (a check of the transcription, using the vapour pressures of
the `chemicals` package).
"""
import argparse
import sys

import numpy as np
from scipy.optimize import brentq

NAMES = ["HAC", "ETOH", "EAC", "H2O"]
# Table 1 of Lai et al. (2007), EtAc system. Pairs (i, j) in the order of NAMES.
PAIRS = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
A_IJ = [0, 0, -1.9763, 1.817306, 0.806535, -2.34561]
A_JI = [0, 0, 3.3293, -4.41293, 0.514285, 3.853826]
B_IJ = [-252.482, -235.279, 609.8886, -421.289, -266.533, 1290.464]
B_JI = [225.4756, 515.8212, -723.888, 1614.287, 444.8857, -4.42868]
C_IJ = [0.3, 0.3, 0.3, 0.1, 0.4, 0.3643]


def tau_g(T):
    tau = np.zeros((4, 4))
    g = np.ones((4, 4))
    for k, (i, j) in enumerate(PAIRS):
        tau[i, j] = A_IJ[k] + B_IJ[k] / T
        tau[j, i] = A_JI[k] + B_JI[k] / T
        g[i, j] = np.exp(-C_IJ[k] * tau[i, j])
        g[j, i] = np.exp(-C_IJ[k] * tau[j, i])
    return tau, g


def gamma(x, T):
    tau, g = tau_g(T)
    x = np.asarray(x, float)
    s = g.T @ x
    c = (tau * g).T @ x
    ln = np.zeros(len(x))
    for i in range(len(x)):
        ln[i] = c[i] / s[i] + sum(x[j] * g[i, j] / s[j] * (tau[i, j] - c[j] / s[j]) for j in range(len(x)))
    return np.exp(ln)


def lle(z, T):
    """Two-liquid split of the feed z (mole amounts, NAMES order, HAC ignored) at T.
    Returns (beta_org, x_org, x_aq) or None when the feed is one liquid."""
    z = np.asarray(z, float).copy()
    z[0] = 0.0
    z = z / z.sum()
    for xo0, xa0 in (
        ([0, .03, .9, .07], [0, .08, .05, .87]),
        ([0, .1, .7, .2], [0, .1, .02, .88]),
        ([0, .01, .95, .04], [0, .02, .03, .95]),
    ):
        xo = np.array(xo0, float)
        xa = np.array(xa0, float)
        for _ in range(500):
            k = gamma(xa, T) / gamma(xo, T)

            def f(b):
                return np.sum(z * (k - 1) / (1 + b * (k - 1)))

            if f(0.0) * f(1.0) > 0:
                break
            beta = brentq(f, 0.0, 1.0)
            xa_n = z / (1 + beta * (k - 1))
            xo_n = k * xa_n
            xa_n /= xa_n.sum()
            xo_n /= xo_n.sum()
            done = np.max(abs(xa_n - xa)) + np.max(abs(xo_n - xo)) < 1e-12
            xa, xo = xa_n, xo_n
            if done:
                break
        if np.max(abs(xa - xo)) > 1e-3:
            return beta, xo, xa
    return None


def azeotrope_check():
    from chemicals import vapor_pressure  # noqa: F401  (import check)
    from thermo import VaporPressure

    cas = {"HAC": "64-19-7", "ETOH": "64-17-5", "EAC": "141-78-6", "H2O": "7732-18-5"}
    vp = {n: VaporPressure(CASRN=cas[n]) for n in NAMES}

    def bubble(x, p=101325.0):
        x = np.asarray(x, float) / np.sum(x)

        def f(t):
            return np.sum(x * gamma(x, t) * np.array([vp[n](t) for n in NAMES])) - p

        t = brentq(f, 300, 420)
        return t, x * gamma(x, t) * np.array([vp[n](t) for n in NAMES]) / p

    def az(i, j):
        def g(xi):
            x = np.zeros(4)
            x[i], x[j] = xi, 1 - xi
            return bubble(x)[1][i] - xi

        xs = np.linspace(0.02, 0.98, 49)
        vals = [g(v) for v in xs]
        out = []
        for a, b, fa, fb in zip(xs[:-1], xs[1:], vals[:-1], vals[1:]):
            if fa * fb < 0:
                r = brentq(g, a, b)
                x = np.zeros(4)
                x[i], x[j] = r, 1 - r
                out.append((round(r, 4), round(bubble(x)[0] - 273.15, 2)))
        return out

    print("binary azeotropes at 101.325 kPa (x of the first component, degC); Lai et al. Table 2, computed:")
    print("  EtOH/EtAc (0.4572, 71.81):", az(1, 2))
    print("  EtOH/H2O  (0.9016, 78.18):", az(1, 3))
    print("  EtAc/H2O  (0.6869, 70.37):", az(2, 3))


def stream_composition(name):
    import yaml

    doc = yaml.safe_load(open("process/flowsheet.yaml", encoding="utf-8"))
    for s in doc["streams"]:
        if s["id"] == name:
            st = s["state"]["design"]
            comp = st["composition"]["values"]
            mw = {"HAC": 60.052, "ETOH": 46.068, "EAC": 88.105, "H2O": 18.015}
            mean = sum(comp.get(n, 0.0) * mw[n] for n in NAMES)
            return [comp.get(n, 0.0) for n in NAMES], st["flow"]["value"] / mean
    sys.exit(f"stream {name} not found")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--T", type=float, default=313.15)
    ap.add_argument("--stream", default=None)
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    if a.check:
        azeotrope_check()
    if a.stream:
        x, kmol = stream_composition(a.stream)
        z = np.array(x) * kmol
        print(f"stream {a.stream}: {kmol:.1f} kmol/h, mole fractions", {n: float(v) for n, v in zip(NAMES, np.round(x, 4))})
    else:
        z = np.array([0.0, 0.09, 0.55, 0.36]) * 100.0
        print("default feed (mol%): ethanol 9, ethyl acetate 55, water 36")
    r = lle(z, a.T)
    if r is None:
        print(f"single liquid phase at {a.T} K: no split")
        return
    beta, xo, xa = r
    org = beta * z.sum() * xo
    print(f"T = {a.T} K, organic share of the moles {beta:.4f}")
    print("organic phase  x:", {n: float(v) for n, v in zip(NAMES, np.round(xo, 4))})
    print("aqueous phase  x:", {n: float(v) for n, v in zip(NAMES, np.round(xa, 4))})
    rec = {n: round(float(org[i] / z[i]), 4) if z[i] > 0 else None for i, n in enumerate(NAMES) if n != "HAC"}
    print("share of each component in the organic phase (specs.D101.recoveries):", rec)


if __name__ == "__main__":
    main()
