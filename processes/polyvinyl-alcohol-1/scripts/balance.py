"""Heat and material balance of polyvinyl-alcohol-1 (polyvinyl alcohol from vinyl acetate by
solution polymerisation in methanol and base-catalysed methanolysis, DESIGN.md D-001).

Run it with `cheme run scripts/balance.py` in the process folder. It solves the whole plant by
successive substitution and Newton on its four loops (vinyl acetate/methanol overhead, wash liquor, methanol,
extraction water), calculates the duties from liquid heat capacities and heats of vaporization, and
prints the closures. scripts/columns_check.py tests the column splits and refluxes assumed here
against a stage-by-stage model.

Data (DESIGN.md SRC-10, SRC-11):
- molar masses: IUPAC 2021 abridged atomic weights;
- vapour pressures, heats of vaporization at the normal boiling point and liquid heat capacities:
  thermo 0.6.1 / chemicals 1.5.2, single values and package functions, no table copied;
- activity coefficients: NRTL. The three binaries with a cited azeotrope are fitted here to its
  composition and temperature (two parameters from two equations; methyl acetate/water, which has
  no exact solution, by least squares); methanol/water uses the
  packaged ChemSep parameters read from thermo at run time; the others are ideal;
- heat capacities of the polymers and salts: ASSUMED (D-009).

With the environment variable BALANCE_OUTPUT set, it writes the values the flowsheet cites from
it (library ADR 0027, balance-output/1).
"""

from __future__ import annotations

import json
import math
import os
from functools import lru_cache
from pathlib import Path

import numpy as np
from scipy.optimize import brentq, least_squares

C = ["VAM", "MEOH", "PVAC", "PVOH", "MEOAC", "NAOME", "NAOAC", "HOAC", "ACH", "H2O"]
IX = {c: i for i, c in enumerate(C)}
MW = np.array([86.090, 32.042, 86.090, 44.053, 74.079, 54.024, 82.034, 60.052, 44.053, 18.015])
# liquid (or solid) heat capacity, kJ/(kmol K): volatile components near 330 K from thermo 0.6.1,
# polymers 1.5 kJ/(kg K) and the salts ASSUMED (D-009)
CP = np.array([172.8, 88.5, 129.1, 66.1, 148.7, 70.0, 100.0, 125.0, 89.0, 75.4])
HV = np.array([31565.0, 35281.0, 0, 0, 30471.0, 0, 0, 0, 25734.0, 40651.0])  # kJ/kmol at Tb
VOL = ["MEOAC", "MEOH", "H2O", "VAM", "ACH"]  # the volatile components of the VLE model
CAS = {"VAM": "108-05-4", "MEOH": "67-56-1", "MEOAC": "79-20-9", "H2O": "7732-18-5", "ACH": "75-07-0"}
P = 101.325  # kPa

# ---- design inputs (DESIGN.md D-002 to D-008)
RATE = 50_000_000 / 8000.0  # kg/h of dried polyvinyl alcohol
HYDROLYSIS = 0.985  # mol of vinyl acetate units methanolysed per mol (D-003)
MEOH_PER_VAM = 0.35  # kg of methanol per kg of vinyl acetate in the reactor feed (D-004)
X1, X2 = 0.30, 0.2857142857  # conversion per reactor, 0.50 together (D-004)
VAM_IN_PASTE = 0.0005  # mass fraction of vinyl acetate left in the stripped paste (D-005)
PASTE = 0.38  # mass fraction of polyvinyl acetate in the stripped paste (D-005)
RECYCLE_PURGE = 0.003  # share of the stripper condensate purged (D-005)
CAT = 0.015  # mol sodium methoxide per mol of vinyl acetate units (D-006)
CAT_WT = 0.30  # sodium methoxide in its methanol solution (sodium-methoxide-1)
CAKE = 0.50  # mass fraction of polymer in the centrifuge cakes (D-007)
VOLATILES = 0.015  # mass fraction of methanol, methyl acetate and water in the product (D-007)
DRYER_VENT = 0.002  # share of the evaporated liquid lost with the nitrogen purge (D-007)
D201_MEOAC = 0.75  # mass fraction of methyl acetate in the C-201 distillate (D-008)
B201_MEOAC = 0.00003  # mass fraction of methyl acetate in the C-201 bottoms, salt-free (D-008)
KETTLE = {"MEOH": 0.92, "MEOAC": 0.995, "H2O": 0.80, "ACH": 1.0}  # share evaporated in E-102 (D-005)
WATER_PER_MEOH = 6.0  # kg of extraction water per kg of methanol in the C-301 feed (D-008)
C301_LOSS = 0.002  # share of the methyl acetate leaving in the C-301 bottoms (D-008)
D301_MEOH, D301_H2O = 0.010, 0.045  # mass fractions in the C-301 distillate (D-008)
C302_LOSS = 0.001  # share of the methanol leaving in the C-302 bottoms (D-008)
D302_H2O = 0.001  # mass fraction of water in the C-302 distillate (D-008)
WATER_PURGE = 0.08  # share of the C-302 bottoms sent to the waste water plant (D-008)
R201, R301, R302 = 1.7, 0.7, 2.3  # reflux ratios, L/D molar (D-008)

T0 = 298.15
T_CW = 313.15  # K, liquids condensed or cooled on cooling water
T_R = 333.15  # K, polymerisation at reflux (D-004)
T_BELT = 313.15  # K (D-006)
T_SOLV = 328.15  # K, extraction water to C-301, at the column's top temperature (D-008)
T_DRY = 378.15  # K, polymer leaving the dryer (D-007)
T_BOT = 338.15  # K, stripped paste (D-005)
DH_POL = -89100.0 + (129.1 - 172.8) * (298.15 - 349.95)  # kJ/kmol at 298.15 K, from 349.95 K (D-004, SRC-7)
P1_KW = 150.0  # agitators and paste pumps, booked on R-101 (D-009)
DH_MET = -6700.0  # kJ/kmol of acetate units, from the isopropyl acetate analogue (D-006)
DH_VAM = -50500.0  # kJ/kmol vinyl acetate methanolysed to acetaldehyde (D-006)
DH_NEU = -55800.0  # kJ/kmol sodium methoxide neutralised, ASSUMED (D-006)


# ---- vapour-liquid equilibrium
@lru_cache(maxsize=None)
def _vp(c: str):
    from thermo import VaporPressure

    ts = np.linspace(285.0, 395.0, 111)
    f = VaporPressure(CASRN=CAS[c])
    return ts, np.log([f(t) / 1000.0 for t in ts])


def psat(c: str, t):
    """Vapour pressure in kPa (thermo 0.6.1, interpolated in 1 K steps)."""
    ts, lp = _vp(c)
    return np.exp(np.interp(t, ts, lp))


def _pair(x1, t12, t21, a):
    x2, g12, g21 = 1 - x1, math.exp(-a * t12), math.exp(-a * t21)
    return (x2**2 * (t21 * (g21 / (x1 + x2 * g21)) ** 2 + t12 * g12 / (x2 + x1 * g12) ** 2),
            x1**2 * (t12 * (g12 / (x2 + x1 * g12)) ** 2 + t21 * g21 / (x1 + x2 * g21) ** 2))


# cited azeotropes at 1 atm: mass fraction of the first component, K, and the NRTL alpha (ASSUMED)
AZEOTROPES = {("VAM", "MEOH"): (0.634, 331.65, 0.30), ("MEOAC", "MEOH"): (0.813, 327.15, 0.30),
              ("MEOAC", "H2O"): (0.95, 329.25, 0.45)}


@lru_cache(maxsize=None)
def nrtl():
    """(B, alpha): tau_ij = B_ij / T, in K, over VOL."""
    n = len(VOL)
    b, a = np.zeros((n, n)), np.full((n, n), 0.3)
    for (i, j), (w, t, al) in AZEOTROPES.items():
        ni, nj = w / MW[IX[i]], (1 - w) / MW[IX[j]]
        x = ni / (ni + nj)
        goal = np.log([P / psat(i, t), P / psat(j, t)])
        start = [0.8, 1.5] if al < 0.4 else [2.5, 2.6]
        fit = least_squares(lambda p: np.array(_pair(x, p[0], p[1], al)) - goal, start, xtol=1e-14, ftol=1e-14)
        # methyl acetate/water has no exact solution: least squares, residual reported (D-008)
        if (i, j) != ("MEOAC", "H2O") and max(abs(fit.fun)) > 1e-6:
            raise RuntimeError(f"NRTL fit of {i}/{j} failed")
        sol = fit.x
        p, q = VOL.index(i), VOL.index(j)
        b[p, q], b[q, p] = sol * t
        a[p, q] = a[q, p] = al
    from thermo.interaction_parameters import IPDB

    pair = [CAS["MEOH"], CAS["H2O"]]
    m = IPDB.get_ip_asymmetric_matrix("ChemSep NRTL", pair, "bij")
    al = IPDB.get_ip_asymmetric_matrix("ChemSep NRTL", pair, "alphaij")[0][1]
    p, q = VOL.index("MEOH"), VOL.index("H2O")
    b[p, q], b[q, p] = m[0][1], m[1][0]
    a[p, q] = a[q, p] = al
    return b, a


def gammas(x: np.ndarray, t) -> np.ndarray:
    """Activity coefficients; x is (..., 5) in VOL's order, t a scalar or (...,)."""
    b, a = nrtl()
    tau = b / np.asarray(t, dtype=float)[..., None, None]
    g = np.exp(-a * tau)
    den = np.einsum("...ji,...j->...i", g, x)  # sum_j G_ji x_j
    num = np.einsum("...ji,...ji,...j->...i", tau, g, x)
    first = num / den
    second = np.einsum("...ij,...j->...i", g * (tau - first[..., None, :]), x / den)
    return np.exp(first + second)


def kvalues(x, t):
    ps = np.stack([psat(c, t) for c in VOL], axis=-1)
    return gammas(x, t) * ps / P


def bubble(x) -> tuple[float, np.ndarray]:
    x = np.asarray(x, dtype=float) / np.sum(x)
    t = brentq(lambda t: float(np.sum(x * kvalues(x, t)) - 1), 288.0, 392.0, xtol=1e-6)
    return t, x * kvalues(x, t)


def dew(y) -> float:
    y = np.asarray(y, dtype=float) / np.sum(y)
    x = y.copy()
    t = 335.0
    for _ in range(400):
        t = brentq(lambda t: float(np.sum(y / kvalues(x, t)) - 1), 288.0, 392.0, xtol=1e-7)
        new = y / kvalues(x, t)
        new /= new.sum()
        if np.max(abs(new - x)) < 1e-9:
            break
        x = 0.5 * x + 0.5 * new
    return t


def volx(n):
    return np.array([n[IX[c]] for c in VOL])


# ---- stream helpers (kmol/h vectors)
def st(**kw) -> np.ndarray:
    v = np.zeros(len(C))
    for k, x in kw.items():
        v[IX[k]] = x
    return v


def kg(n) -> float:
    return float(np.dot(n, MW))


def hl(n, t) -> float:
    """Liquid (and solid) enthalpy over 298.15 K, kW."""
    return float(np.dot(n, CP)) * (t - T0) / 3600


def hv(n, t) -> float:
    return hl(n, t) + float(np.dot(n, HV)) / 3600


def solve() -> tuple[dict, dict, dict]:
    """The converged plant: some direct substitution, then Newton on the torn streams."""
    x = np.concatenate([[RATE / 45.5, 110.0], st(MEOH=250, MEOAC=20), st(MEOH=130, H2O=0.3),
                        st(H2O=480, NAOAC=5), st(MEOH=900, H2O=2, NAOAC=5), st()])
    for _ in range(30):
        x = one_pass(x)[0]
    # Newton on the finite-difference Jacobian; streams a loop never carries stay at zero
    for _ in range(12):
        f = one_pass(x)[0] - x
        if np.max(abs(f)) < 1e-9:
            break
        jac = np.empty((len(x), len(x)))
        for k in range(len(x)):
            h = 1e-5 * max(abs(x[k]), 1.0)
            y = x.copy()
            y[k] += h
            jac[:, k] = (one_pass(y)[0] - y - f) / h
        x = x - np.linalg.lstsq(jac, f, rcond=None)[0]
    else:
        raise RuntimeError(f"balance not converged: {np.max(abs(f))}")
    s, t08 = one_pass(x)[1:]
    s = {k: np.where(np.abs(v) < 1e-7, 0.0, v) for k, v in s.items()}
    t, q = heat(s, t08)
    return s, t, q


def one_pass(x: np.ndarray) -> tuple[np.ndarray, dict, float]:
    """One pass round the plant. x: vinyl acetate polymerised and fresh methanol (kmol/h), then
    the torn streams S17, S36, S39, S29 and the light traces of the stripper's overhead."""
    i = IX
    units, fresh = x[0], x[1]
    s17, s36, s39, s29, rec_other = x[2:].reshape(5, len(C))
    s42 = st(MEOH=fresh)
    # ---- polymerisation
    vam_in = units / (1 - (1 - X1) * (1 - X2))
    meoh_in = vam_in * MW[0] * MEOH_PER_VAM / MW[1]
    # recycle S02 carries all the reactor's methanol; the stripper's vapour supplies the purge's
    xp = 1 - RECYCLE_PURGE
    s05vam = vam_in - units
    paste_kg = units * MW[i["PVAC"]] / PASTE
    s11vam = VAM_IN_PASTE * paste_kg / MW[0]
    ovh_vam = s05vam - s11vam
    s08 = rec_other + st(VAM=ovh_vam, MEOH=meoh_in / xp)
    s10 = s08 * RECYCLE_PURGE
    s02 = s08 - s10
    s01 = st(VAM=vam_in - s02[0])
    s03 = s01 + s02
    s04 = s03 + st(VAM=-X1 * s03[0], PVAC=X1 * s03[0])
    s05 = s04 + st(VAM=-X2 * s04[0], PVAC=X2 * s04[0])
    # ---- stripper: the bottoms carry PASTE of polymer, liquid from S07 (composition of S29)
    t08 = dew(volx(s08))
    z = s29 / s29[i["MEOH"]]
    t07 = bubble(volx(s29))[0]
    evap = np.array([KETTLE.get(c, 0.0) for c in C])

    # unknowns: methanol in the kettle feed a and in the dilution d (kmol/h)
    def bottoms(a, d):
        s06 = z * a * evap
        s07 = z * d
        tot = s05 + s06 + s07 - st(VAM=ovh_vam, MEOH=meoh_in / xp)
        # light traces: methyl acetate and acetaldehyde of the paste feed and the vapour go
        # overhead in full; water (K about 0.4 in methanol) and the dilution stay in the paste
        light = np.zeros(len(C))
        for c in ("MEOAC", "ACH"):
            light[i[c]] = s05[i[c]] + s06[i[c]]
        return s06, s07, tot - light, light

    def res(v):
        s06, s07, s11, light = bottoms(*v)
        s08x = st(VAM=ovh_vam, MEOH=meoh_in / xp) + light
        e = hl(s05, T_R) + hv(s06, T_VAP) + hl(s07, t07) - hv(s08x, t08) - hl(s11, T_BOT)
        return [e / 100, kg(s11) / paste_kg - 1]

    # both residuals are linear in a and d
    r0 = np.array(res([0.0, 0.0]))
    a, d = np.linalg.solve(np.column_stack([np.array(res([1.0, 0.0])) - r0,
                                            np.array(res([0.0, 1.0])) - r0]), -r0)
    s06, s07, s11, light = bottoms(a, d)
    s30 = z * a
    s31 = s30 - s06
    # ---- methanolysis and neutralisation
    n_cat = CAT * units
    s13 = st(NAOME=n_cat, MEOH=n_cat * MW[i["NAOME"]] * (1 - CAT_WT) / CAT_WT / MW[1])
    conv = HYDROLYSIS * s11[i["PVAC"]]
    v = s11[0]
    s14 = s11 + s13 + st(PVAC=-conv, PVOH=conv, MEOH=-conv - v, MEOAC=conv + v, VAM=-v, ACH=v)
    s15 = st(HOAC=n_cat)
    s16 = s14 + s15 + st(NAOME=-n_cat, HOAC=-n_cat, NAOAC=n_cat, MEOH=n_cat)
    # ---- washing: two counter-current reslurry stages, each cake CAKE polymer
    pol = np.zeros(len(C), bool)
    pol[[i["PVAC"], i["PVOH"]]] = True

    def centrifuge(s):
        solid, liq = np.where(pol, s, 0.0), np.where(pol, 0.0, s)
        keep = kg(solid) * (1 - CAKE) / CAKE / kg(liq)
        return solid + keep * liq, (1 - keep) * liq

    s18 = s16 + s17
    s20, s19 = centrifuge(s18)
    s21 = s36 + s42
    s22 = s20 + s21
    s23, s17n = centrifuge(s22)
    # ---- dryer
    volat = np.array([c in VOL for c in C])
    wet = np.where(volat, s23, 0.0)
    dry = s23 - wet
    left = kg(dry) * VOLATILES / (1 - VOLATILES) / kg(wet)
    s24 = dry + left * wet
    s26 = (1 - left) * DRYER_VENT * wet
    s25 = (1 - left) * (1 - DRYER_VENT) * wet
    # ---- C-201
    s27 = s19 + s25
    ma, me = s27[i["MEOAC"]] * MW[4], s27[i["MEOH"]] * MW[1]
    k = B201_MEOAC / (1 - B201_MEOAC)
    r = (1 - D201_MEOAC) / D201_MEOAC
    d_ma = (ma - k * me) / (1 - k * r)
    s28 = st(MEOAC=d_ma / MW[4], MEOH=d_ma * r / MW[1], ACH=s27[i["ACH"]])
    s29n = s27 - s28
    # ---- C-301 and C-302
    sol_kg = WATER_PER_MEOH * s28[1] * MW[1]
    s40 = st(H2O=max(0.0, (sol_kg - s39[i["H2O"]] * MW[9]) / MW[9]))
    s41 = s39 + s40
    d_ma = s28[4] * (1 - C301_LOSS)
    lights = d_ma * MW[4] + s28[i["ACH"]] * MW[i["ACH"]]
    tot = lights / (1 - D301_MEOH - D301_H2O)
    s34 = st(MEOAC=d_ma, ACH=s28[i["ACH"]], MEOH=tot * D301_MEOH / MW[1], H2O=tot * D301_H2O / MW[9])
    s35 = s28 + s41 - s34
    f = s35 + s31
    dm = f[1] * (1 - C302_LOSS)
    s36n = st(MEOH=dm, MEOAC=f[4], ACH=f[i["ACH"]], VAM=f[0])
    s36n[i["H2O"]] = kg(s36n) * D302_H2O / (1 - D302_H2O) / MW[9]
    s37 = f - s36n
    s38 = WATER_PURGE * s37
    s39n = s37 - s38
    # fresh methanol closes the methanol inventory: the C-201 bottoms must cover S30 + S07
    need, have = a + d, s29n[1]
    fresh_n = fresh + 0.5 * (need - have)
    units_n = units * RATE / kg(s24)
    out = np.concatenate([[units_n, fresh_n], s17n, s36n, s39n, s29n, light])
    s09 = s08
    s = {f"S{n:02d}": v for n, v in {
        1: s01, 2: s02, 3: s03, 4: s04, 5: s05, 6: s06, 7: s07, 8: s08, 9: s09, 10: s10, 11: s11, 12: s11,
        13: s13, 14: s14, 15: s15, 16: s16, 17: s17, 18: s18, 19: s19, 20: s20, 21: s21, 22: s22, 23: s23,
        24: s24, 25: s25, 26: s26, 27: s27, 28: s28, 29: s29, 30: s30, 31: s31, 33: s41, 34: s34, 35: s35,
        36: s36, 37: s37, 38: s38, 39: s39, 40: s40, 41: s41, 42: s42}.items()}
    return out, s, t08


T_VAP = 339.0  # K, methanol vapour from E-102 at 110 kPa(a), just superheated at the column


def heat(s: dict, t08: float) -> tuple[dict, dict]:
    """Stream temperatures, K, and duties, kW (all positive in their port's direction)."""
    cpf = {k: float(np.dot(v, CP)) / 3600 for k, v in s.items()}
    b28, b34, b36 = (bubble(volx(s[k]))[0] for k in ("S28", "S34", "S36"))
    b29, b35, b37 = (bubble(volx(s[k]))[0] for k in ("S29", "S35", "S37"))
    t = {"S01": T0, "S02": T_CW, "S04": T_R, "S05": T_R, "S06": T_VAP, "S07": b29, "S08": t08,
         "S09": T_CW, "S10": T_CW, "S11": T_BOT, "S12": T_BELT, "S13": T0, "S15": T0, "S24": 323.15,
         "S25": T_CW, "S26": T_CW, "S28": b28, "S29": b29, "S30": b29, "S31": T_VAP, "S33": T_SOLV,
         "S34": T_CW, "S35": b35, "S36": T_CW, "S37": b37, "S38": b37, "S39": b37, "S40": T0, "S42": T0}
    t["S03"] = T0 + cpf["S02"] * (T_CW - T0) / cpf["S03"]
    ext = s["S14"][IX["PVOH"]]
    r201 = -(DH_MET * ext + DH_VAM * s["S14"][IX["ACH"]]) / 3600
    neu = -DH_NEU * s["S15"][IX["HOAC"]] / 3600
    # the belt and the mill are adiabatic: the gel warms by the small heats of reaction
    t["S14"] = T0 + (cpf["S12"] * (T_BELT - T0) + r201) / cpf["S14"]
    t["S16"] = T0 + (cpf["S14"] * (t["S14"] - T0) + neu) / cpf["S16"]
    t["S21"] = T0 + cpf["S36"] * (T_CW - T0) / cpf["S21"]
    # wash loop (adiabatic): S18 = S16 + S17(T22), S22 = S20(T18) + S21
    t22 = 310.0
    for _ in range(200):
        t18 = T0 + (cpf["S16"] * (t["S16"] - T0) + cpf["S17"] * (t22 - T0)) / cpf["S18"]
        t22 = T0 + (cpf["S20"] * (t18 - T0) + cpf["S21"] * (t["S21"] - T0)) / cpf["S22"]
    t.update(S18=t18, S19=t18, S20=t18, S22=t22, S23=t22, S17=t22)
    t["S27"] = T0 + (cpf["S19"] * (t18 - T0) + cpf["S25"] * (T_CW - T0)) / cpf["S27"]
    t["S41"] = T0 + cpf["S39"] * (b37 - T0) / cpf["S41"]

    q = {}
    # Q1 and Q2 are core's conversion duties in the flowsheet: printed here as a cross-check only
    q["Q1"] = P1_KW + X1 * s["S03"][0] * -DH_POL / 3600 + hl(s["S03"], t["S03"]) - hl(s["S04"], T_R)
    q["Q2"] = X2 * s["S04"][0] * -DH_POL / 3600 + hl(s["S04"], T_R) - hl(s["S05"], T_R)
    q["Q3"] = hv(s["S06"], T_VAP) + hl(s["S31"], T_VAP) - hl(s["S30"], b29)
    q["Q4"] = hv(s["S08"], t08) - hl(s["S09"], T_CW)
    q["Q5"] = hl(s["S11"], T_BOT) - hl(s["S12"], T_BELT)
    evaporated = s["S25"] + s["S26"]
    # dryer: evaporate the liquid and take the polymer to T_DRY; the nitrogen loop's own losses 20 %
    q["Q6"] = 1.2 * (hv(evaporated, T_DRY - 25) + hl(s["S24"], T_DRY) - hl(s["S23"], t22))
    q["Q7"] = q["Q6"] - (hl(s["S24"], 323.15) + hl(evaporated, T_CW) - hl(s["S23"], t22))
    for name, dist, r, prod_t, bub in (("8", "S28", R201, b28, b28), ("10", "S34", R301, T_CW, b34),
                                       ("12", "S36", R302, T_CW, b36)):
        d = s[dist]
        q[f"Qc{name}"] = (1 + r) * float(np.dot(d, HV)) / 3600 + hl(d, bub) - hl(d, prod_t)
    q["Q8"] = q.pop("Qc8")
    q["Q9"] = q["Q8"] + hl(s["S28"], b28) + hl(s["S29"], b29) - hl(s["S27"], t["S27"])
    q["Q10"] = q.pop("Qc10")
    q["Q11"] = q["Q10"] + hl(s["S34"], T_CW) + hl(s["S35"], b35) - hl(s["S28"], b28) - hl(s["S33"], T_SOLV)
    q["Q12"] = q.pop("Qc12")
    q["Q13"] = q["Q12"] + hl(s["S36"], T_CW) + hl(s["S37"], b37) - hl(s["S35"], b35) - hl(s["S31"], T_VAP)
    q["Q14"] = hl(s["S41"], t["S41"]) - hl(s["S33"], T_SOLV)
    return t, q


def write_balance_output(cases) -> None:
    """Write the values the flowsheet cites from this script (library ADR 0027)."""
    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}", "cases": cases}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


def fractions(n) -> dict:
    """Mass fractions to 8 decimals; the largest one closes the sum to 1."""
    w = n * MW / kg(n)
    out = {c: round(float(x), 8) for c, x in zip(C, w)}
    big = max(out, key=out.get)
    out[big] = round(1 - sum(v for c, v in out.items() if c != big), 8)
    return out


def output(s, t, q) -> dict:
    d: dict = {}
    for sid, n in s.items():
        d[sid] = {"flow": round(kg(n), 4), "temperature": round(float(t[sid]), 2),
                  "composition": fractions(n)}
    for qid, v in q.items():
        if qid in ("Q1", "Q2"):
            continue  # written by cheme process propagate --fill
        d[qid] = {"duty": round(float(v), 2)}
    return {"design": d}


def main() -> None:
    s, t, q = solve()
    print("stream   kg/h      K      " + " ".join(f"{c:>8}" for c in C))
    for sid, n in s.items():
        print(f"{sid} {kg(n):10.2f} {t[sid]:7.2f}  " + " ".join(f"{100 * x:8.3f}" for x in n * MW / kg(n)))
    for k, v in q.items():
        print(f"{k} {v:9.1f} kW  {v / RATE:.4f} kWh/kg")
    m = {k: kg(v) for k, v in s.items()}
    feeds, outs = ("S01", "S13", "S15", "S40", "S42"), ("S10", "S24", "S26", "S34", "S38")
    print(f"feeds {sum(m[k] for k in feeds):.3f} kg/h, outlets {sum(m[k] for k in outs):.3f} kg/h")
    for k in feeds + outs:
        print(f"  {k} {m[k] / m['S24']:.5f} kg/kg")
    print("NRTL B, K:", np.round(nrtl()[0], 1).tolist())
    steam = sum(q[k] for k in ("Q3", "Q6", "Q9", "Q11", "Q13"))
    released = (-DH_POL * (s["S05"][IX["PVAC"]]) - DH_MET * s["S14"][IX["PVOH"]]
                - DH_VAM * s["S14"][IX["ACH"]] - DH_NEU * s["S15"][IX["HOAC"]]) / 3600
    cooling = sum(q[k] for k in ("Q1", "Q2", "Q4", "Q5", "Q7", "Q8", "Q10", "Q12", "Q14"))
    sens = sum(hl(s[k], t[k]) for k in outs) - sum(hl(s[k], t[k]) for k in feeds)
    print(f"steam {steam:.1f} kW ({steam / RATE:.3f} kWh/kg), reactions {released:.1f} kW, cooling "
          f"{cooling:.1f} kW ({cooling / RATE:.3f} kWh/kg), outlets above feeds {sens:.1f} kW, "
          f"residual {steam + P1_KW + released - cooling - sens:.2f} kW (with {P1_KW:.0f} kW of agitation)")
    write_balance_output(output(s, t, q))


if __name__ == "__main__":
    main()
