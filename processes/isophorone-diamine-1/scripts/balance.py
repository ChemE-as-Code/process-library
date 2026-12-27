"""What core cannot calculate in the isophorone diamine plant (DESIGN.md D-006 to D-009).

`cheme process propagate --fill` solves the material balance of process/flowsheet.yaml (feeds,
conversions, component separators, six recycles), R101's duty from the heats of reaction, the
machines' power and the liquid and gas mixers' temperatures. This script reads the streams
propagate wrote and gives what core has no model for:

- the vapour-liquid equilibrium of hydrogen, nitrogen and ammonia at high pressure, by a
  Peng-Robinson flash with the hydrogen-ammonia and nitrogen-ammonia parameters that ammonia-1
  fitted to measured solubilities (its D-060); it checks the ASSUMED splits of V201 and V202;
- the adiabatic temperatures S20 (R-201), S24 (hydrogen into the liquid), S25 (R-202) and the
  heat exchange Q8, Q9 and Q10 of the effluent train with S26 and S43;
- the ammonia dissolved in the bottoms of C-201 and C-202, by a Henry's constant from the same
  equation of state (453 K is above ammonia's critical temperature); it checks their splits;
- the boiling points of the vacuum columns' bottoms at their pressures (Raoult's law) and their
  distance from the temperature of the steam or, for C-103, of the thermal oil, with the fuel and the
  power of the oil circuit;
- C-203's overhead loop on the gross overhead, reflux included: the splits of C203, V203 and X203 that
  close it, checked component by component; the condenser's equilibrium at 313 K and 11 kPa(a) (water,
  ammonia and an organic phase), the split of V204, and the vacuum pump's power and cooling;
- the duties of the seven columns from reflux ratios (sources in DESIGN.md D-004, D-006, D-007),
  the molar reflux of the five vacuum columns compared with Underwood's minimum for the key pair,
  with a margin of at least 10 %;
- the intercoolers, the product cooler and the other pumps' power.

Enthalpies, kJ/kmol from 298.15 K: liquids at the constant liquid_heat_capacity of
process/materials.yaml, liquid ammonia from the table below, gases as ideal gases, the
high-pressure gas with its Peng-Robinson departure. Reactions on the same basis (liquid ammonia
and water, hydrogen gas) as process/reactions.yaml.

Run: cheme run scripts/balance.py (prints the table; writes the balance-output JSON of the
library's ADR 0027 when BALANCE_OUTPUT names a file).
"""

from __future__ import annotations

import json
import math
import os
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
T0 = 298.15
R = 8.314462618  # kJ/(kmol K)

# Liquid ammonia, kJ/kmol above the saturated liquid at 298.15 K, K: at 23.2 MPa and (up to
# 336.7 K) at 1.8-2.85 MPa. Single values of the reference equation of state (CoolProp 6,
# "Ammonia"), DESIGN.md SRC-10. Ammonia gas: ideal, 21036 at 298.15 K.
NH3_HP = [(298.15, 193.0), (313.15, 1368.0), (330.0, 2714.0), (343.15, 3790.0), (353.15, 4627.0),
          (370.0, 6083.0), (380.0, 6984.0), (390.0, 7921.0), (400.0, 8906.0), (410.0, 9955.0)]
NH3_LP = [(240.15, -4529.0), (298.15, 6.0), (313.15, 1243.0), (318.53, 1698.0), (336.73, 3290.0)]
NH3_VAP = 21036.0        # kJ/kmol: ideal gas over saturated liquid at 298.15 K
NH3_DEW_1800 = 19988.0   # kJ/kmol: saturated vapour at 1800 kPa(a), 318.53 K
# ln(P/kPa) of saturated ammonia, linear in 1/T between points; only below the critical
# temperature (405.56 K), above which there is no saturation pressure
NH3_PSAT = [(248.15, 151.4), (298.15, 1002.7), (313.15, 1554.5), (323.0, 2025.1), (353.15, 4141.3),
            (400.0, 10297.2)]

# Heats of vaporization, kJ/kmol: isophorone at 373 K and methanol, water at their column tops
# (thermo 0.6.1); the nitrile and the diamine from the slopes of their two-point vapour pressures
# (D-009); the low boilers taken as the diamine's per kg.
HVAP = {"IPH": 50500.0, "MEOH": 37400.0, "H2O": 43000.0, "HCN": 26900.0,
        "IPN": 62440.0, "IPDA": 53920.0, "NH3": 19850.0, "MMA": 23900.0}
HVAP_KG_ORGANIC = 53920.0 / 170.300  # kJ/kg

# Peng-Robinson constants: `chemicals` 1.5.2 (reference equations for the gases, ammonia and
# water; Joback for the diamine, which stands for every heavy organic). kij: H2-NH3, N2-NH3
# ammonia-1 D-060; the others ASSUMED (water-ammonia attraction, gases hardly soluble).
PR_IDS = ["H2", "N2", "NH3", "H2O", "HVY"]
TC = [33.145, 126.192, 405.56, 647.096, 819.2]
PC = [1296.4, 3395.8, 11363.4, 22064.0, 2969.8]
P_SAT_WATER_453 = 1002.8  # kPa: water at 453.15 K (IAPWS-95), the bottoms of C-201 and C-202
# ln(P/kPa) of saturated water and methanol, single values of the reference equations (CoolProp 6)
WATER_PSAT = [(303.15, 4.247), (313.15, 7.385), (330.0, 17.213), (350.0, 41.68), (373.15, 101.42),
              (400.0, 245.8), (423.15, 476.2), (440.0, 733.7)]
METHANOL_PSAT = [(303.15, 21.91), (313.15, 35.52), (330.0, 74.45), (350.0, 161.7), (373.15, 353.7),
                 (400.0, 773.7), (423.15, 1393.3), (440.0, 2051.3)]
# Henry's law in water, Sander (2023), DESIGN.md SRC-11: solubility at 298.15 K, mol/(m3 Pa), and
# its temperature coefficient, K. Methylamine: the recommended solubility with the coefficient of
# another entry, 2600 K.
HENRY = {"NH3": (0.59, 4200.0), "HCN": (0.11, 5000.0), "MMA": (0.89, 2600.0)}
WATER_KMOL_M3 = 992.2 / 18.015  # at 313.15 K
OMEGA = [-0.219, 0.0372, 0.256, 0.3443, 0.0935]
KIJ = {(0, 2): 0.249, (1, 2): 0.218, (2, 3): -0.25, (0, 3): 0.25, (1, 3): 0.2, (0, 4): 0.25,
       (1, 4): 0.2}

# Design choices (DESIGN.md D-004 to D-009), ASSUMED unless a source is named
R_C101 = 3.0                 # on the small distillate, over the calculated minimum of 1.9
REFLUX_MARGIN = 1.1          # least reflux over Underwood's minimum, ASSUMED
ETA_VACUUM = 0.3             # K-206, isothermal efficiency of a liquid-ring pump, ASSUMED
P_K206 = 110.0               # kPa(a), delivery of K-206 into the decanter
R_C102 = 0.3
R_C103 = 0.3
R_C201 = 0.2
T_CW_C201 = 311.15           # K: the inert gas leaves C-201's water-cooled condenser
REFLUX_FEED_C203 = 1.1       # US 10 343 975 B2, reflux to feed, kg/kg, wet organic phase of V-203
R_C204 = 1.8                 # US 12 829 525 B2, Example 6
T_TOP = {"C101": 351.7, "C102": 373.15, "C103": 429.5, "C204": 432.15}  # K; C-103: 1 kPa(a)
ALPHA_C103 = 10.0            # nitrile over diisophorone, ASSUMED (no boiling point found)
ETA_PUMP = 0.6
IPN_DENSITY = 950.0          # kg/m3, ASSUMED
OTHER_PUMPS_KW = 60.0        # the vacuum systems but K-206, column and metering pumps, ASSUMED
STEAM_T = 485.5              # K
STEAM_APPROACH = 15.0        # K, least distance of a bottoms from its heating medium, ASSUMED

# C-103's reboiler on thermal oil from the natural-gas-fired heater H-101 (D-004), all ASSUMED
OIL_SUPPLY, OIL_RETURN = 573.15, 553.15  # K
OIL_CP, OIL_DENSITY = 2.4, 800.0         # kJ/(kg K), kg/m3
OIL_HEAD = 400.0                         # kPa, circulation pump
ETA_HEATER = 0.87            # on the LHV: the efficiency inside the library's heat-natural-gas entry
LHV_GAS = 50.0               # MJ/kg, natural gas as methane
AIR_PER_GAS = 19.8           # kg/kg, combustion air: 17.2 stoichiometric with 15 % excess
FAN_HEAD, AIR_DENSITY = 3.0, 1.2         # kPa, kg/m3
REBOILERS = {"S9": "steam", "S11": "steam", "S12": "oil", "S52": "steam"}  # bottoms: medium

# C-203, net of the reflux: the share of the feed (S48) that leaves overhead for good, and the share
# of that which leaves in the organic phase (S50), ASSUMED (D-007). With the reflux ratio they give
# the splits of C203, V203 and X203 on the gross overhead (gross_splits).
NET_TOP_C203 = {"NH3": 1.0, "MMA": 1.0, "H2O": 0.9999, "HCN": 1.0, "TMCA": 0.99, "BIC": 0.95, "IPDA": 0.002}
NET_ORGANIC_V203 = {"TMCA": 0.97, "BIC": 0.95, "IPDA": 0.3, "H2O": 0.01}
P_REFLUX = 300.0             # kPa(a), delivery of C-203's reflux pump, ASSUMED
OVERHEAD_DENSITY = 900.0     # kg/m3, C-203's condensate and reflux, ASSUMED


def load():
    flowsheet = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))
    materials = yaml.safe_load((ROOT / "process/materials.yaml").read_text(encoding="utf-8"))
    reactions = yaml.safe_load((ROOT / "process/reactions.yaml").read_text(encoding="utf-8"))
    comps = {c["id"]: c for c in materials["components"]}
    return flowsheet, comps, {r["id"]: r for r in reactions["reactions"]}


def kmol(stream, comps):
    """Component flows, kmol/h, of a stream as propagate wrote it."""
    st = stream["state"]["design"]
    flow, x = st["flow"]["value"], st["composition"]["values"]
    if st["composition"]["basis"] == "mole_fraction":
        total = flow / sum(x[c] * comps[c]["molar_mass"] for c in x)
        return {c: total * x[c] for c in x if x[c] > 0}
    return {c: flow * x[c] / comps[c]["molar_mass"] for c in x if x[c] > 0}


def interp(table, x):
    """Piecewise linear, the end segments extended."""
    i = 1
    while i < len(table) - 1 and x > table[i][0]:
        i += 1
    (x0, y0), (x1, y1) = table[i - 1], table[i]
    return y0 + (y1 - y0) * (x - x0) / (x1 - x0)


def psat_nh3(t):
    """Saturation pressure of ammonia, kPa; none exists above the critical temperature."""
    if t >= TC[2]:
        raise ValueError(f"ammonia has no saturation pressure at {t} K (critical {TC[2]} K)")
    return math.exp(interp([(-1 / tt, math.log(p)) for tt, p in NH3_PSAT], -1 / t))


def psat_table(table, t):
    return math.exp(interp([(-1 / tt, math.log(p)) for tt, p in table], -1 / t))


def psat_boiling(comp, hvap, t):
    """kPa, Clausius-Clapeyron from the normal boiling point; *hvap* in kJ/kmol."""
    return 101.325 * math.exp(-hvap / R * (1 / t - 1 / comp["normal_boiling_point"]))


def psat_isophorone(t):
    """kPa, through C-102's top, 3 kPa(a) at 373.15 K."""
    return 3.0 * math.exp(-HVAP["IPH"] / R * (1 / t - 1 / 373.15))


def psat(comp, t):
    v = comp["vapour_pressure"]
    return 10 ** (v["a"] - v["b"] / t)


def solve_t(fun, target, lo=240.0, hi=600.0):
    for _ in range(80):
        mid = (lo + hi) / 2
        if fun(mid) > target:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


class Plant:
    def __init__(self, comps):
        self.c = comps

    def h_ig(self, name, t):
        """Ideal-gas sensible enthalpy from 298.15 K, kJ/kmol."""
        a = self.c[name]["ideal_gas"]["cp_R"]
        return R * sum(a[i] * (t ** (i + 1) - T0 ** (i + 1)) / (i + 1) for i in range(len(a)))

    def liquid(self, flows, t, nh3=NH3_LP):
        """kW; dissolved hydrogen and nitrogen as ideal gases."""
        h = 0.0
        for name, n in flows.items():
            if name == "NH3":
                h += n * interp(nh3, t)
            elif name in ("H2", "N2"):
                h += n * self.h_ig(name, t)
            else:
                h += n * self.c[name]["liquid_heat_capacity"] * (t - T0)
        return h / 3600.0

    def gas(self, flows, t, p=0.0):
        """kW, over the liquids (H2 and N2 over the gases) at 298.15 K; with *p* (kPa) the
        Peng-Robinson departure."""
        latent = {"NH3": NH3_VAP, "H2O": 43990.0, "MMA": 23900.0}
        h = 0.0
        for name, n in flows.items():
            if "ideal_gas" in self.c[name]:
                h += n * (self.h_ig(name, t) + latent.get(name, 0.0))
            else:  # traces: the liquid evaporated at t
                hvap = HVAP["HCN"] if name == "HCN" else HVAP_KG_ORGANIC * self.c[name]["molar_mass"]
                h += n * (self.c[name]["liquid_heat_capacity"] * (t - T0) + hvap)
        if p:
            total = sum(flows.values())
            y = [flows.get(i, 0.0) / total for i in PR_IDS]
            h += total * pr_departure(y, t, p)
        return h / 3600.0


def pr_mixture(x, t):
    """am, d(am)/dT, bm, the sums S_i = sum_j x_j a_ij and b_i (kPa, m3/kmol)."""
    a, da, b = [], [], []
    for tc, pc, om in zip(TC, PC, OMEGA):
        m = 0.37464 + 1.54226 * om - 0.26992 * om * om
        s = 1 + m * (1 - math.sqrt(t / tc))
        ac = 0.45723553 * (R * tc) ** 2 / pc
        a.append(ac * s * s)
        da.append(-ac * s * m / math.sqrt(t * tc))
        b.append(0.07779607 * R * tc / pc)
    n = range(len(x))
    k = [[KIJ.get((min(i, j), max(i, j)), 0.0) for j in n] for i in n]
    aij = [[math.sqrt(a[i] * a[j]) * (1 - k[i][j]) for j in n] for i in n]
    sums = [sum(x[j] * aij[i][j] for j in n) for i in n]
    am = sum(x[i] * sums[i] for i in n)
    dam = sum(x[i] * x[j] * aij[i][j] * (da[i] / a[i] + da[j] / a[j]) / 2 for i in n for j in n)
    return am, dam, sum(x[i] * b[i] for i in n), sums, b


def pr_z(big_a, big_b, vapour):
    """The largest or smallest compressibility factor over B."""
    c2, c1 = -(1 - big_b), big_a - 3 * big_b ** 2 - 2 * big_b
    c0 = -(big_a * big_b - big_b ** 2 - big_b ** 3)
    q, r = (3 * c1 - c2 ** 2) / 9, (9 * c2 * c1 - 27 * c0 - 2 * c2 ** 3) / 54
    disc = q ** 3 + r ** 2
    if disc > 0:
        roots = [math.cbrt(r + math.sqrt(disc)) + math.cbrt(r - math.sqrt(disc)) - c2 / 3]
    else:
        th = math.acos(max(-1.0, min(1.0, r / math.sqrt(-q ** 3))))
        roots = [2 * math.sqrt(-q) * math.cos((th + 2 * math.pi * i) / 3) - c2 / 3 for i in range(3)]
    roots = [z for z in roots if z > big_b]
    return max(roots) if vapour else min(roots)


def pr_lnphi(x, t, p, vapour):
    am, _, bm, sums, b = pr_mixture(x, t)
    big_a, big_b = am * p / (R * t) ** 2, bm * p / (R * t)
    z = pr_z(big_a, big_b, vapour)
    log = math.log((z + 2.414213562 * big_b) / (z - 0.414213562 * big_b))
    return [bi / bm * (z - 1) - math.log(z - big_b)
            - big_a / (2.828427125 * big_b) * (2 * si / am - bi / bm) * log
            for si, bi in zip(sums, b)]


def pr_departure(y, t, p):
    """H - H(ideal gas) of the vapour, kJ/kmol."""
    am, dam, bm, _, _ = pr_mixture(y, t)
    big_a, big_b = am * p / (R * t) ** 2, bm * p / (R * t)
    z = pr_z(big_a, big_b, True)
    log = math.log((z + 2.414213562 * big_b) / (z - 0.414213562 * big_b))
    return R * t * (z - 1) + (t * dam - am) / (2.828427125 * bm) * log


def flash(flows, t, p):
    """kmol/h of (gas, liquid) by component from an isothermal Peng-Robinson flash; everything
    but H2, N2, NH3 and H2O is counted as the heavy component and stays liquid."""
    light = PR_IDS[:4]
    n = [flows.get(i, 0.0) for i in light]
    n.append(sum(v for k, v in flows.items() if k not in light))
    total = sum(n)
    z = [v / total for v in n]
    k = [80.0, 40.0, psat_nh3(t) * 1.2 / p, 8.0 / p, 0.02 / p]
    vf = 0.3
    for _ in range(3000):
        lo, hi = 0.0, 1.0
        if sum(zi * (ki - 1) for zi, ki in zip(z, k)) <= 0:
            vf = 0.0
        else:
            for _ in range(60):
                vf = (lo + hi) / 2
                if sum(zi * (ki - 1) / (1 + vf * (ki - 1)) for zi, ki in zip(z, k)) > 0:
                    lo = vf
                else:
                    hi = vf
        x = [zi / (1 + vf * (ki - 1)) for zi, ki in zip(z, k)]
        y = [ki * xi for ki, xi in zip(k, x)]
        x, y = [v / sum(x) for v in x], [v / sum(y) for v in y]
        new = [math.exp(a - b) for a, b in zip(pr_lnphi(x, t, p, False), pr_lnphi(y, t, p, True))]
        done = max(abs(math.log(a / b)) for a, b in zip(new, k)) < 1e-9
        k = new
        if done:
            break
    gas = {c: vf * total * y[i] for i, c in enumerate(light)}
    liq = {c: max(v - gas.get(c, 0.0), 0.0) for c, v in flows.items()}
    return gas, liq


def henry_nh3(x_water, t, p):
    """Henry's constant of ammonia, kPa (partial pressure over liquid mole fraction), in a liquid
    of water (mole fraction *x_water*, ammonia-free) and heavy organics: the infinite-dilution
    fugacities of the Peng-Robinson model in either solvent, averaged in the logarithm."""
    pure = []
    for solvent in (3, 4):
        x = [0.0] * len(PR_IDS)
        x[solvent] = 1.0
        pure.append(math.log(p) + pr_lnphi(x, t, p, False)[2])
    return math.exp(x_water * pure[0] + (1 - x_water) * pure[1])


def ammonia_held(flows, t, p, p_water):
    """kmol/h of ammonia dissolved in a column's bottoms at *t*, *p*, and the Henry's constant:
    water by Raoult's law (vapour pressure *p_water*), ammonia by Henry's law, ideal vapour."""
    rest = sum(n for c, n in flows.items() if c != "NH3")
    water = flows["H2O"]
    henry = henry_nh3(water / rest, t, p_water)
    n = 0.0
    for _ in range(100):
        x = max(p - water / (rest + n) * p_water, 0.0) / henry
        n = x / (1 - x) * rest
    return n, henry


def vapour_pressures(comps, t):
    """kPa at *t* of the vacuum columns' volatile components. Diisophorone by its ASSUMED volatility
    against the nitrile, the bicyclic amine as the trimethylcyclohexylamine. Not listed, so taken as
    involatile: polymer, salt, acid, base, and the aminonitrile and amidine (unknown)."""
    low = psat_boiling(comps["TMCA"], HVAP_KG_ORGANIC * comps["TMCA"]["molar_mass"], t)
    nitrile = psat(comps["IPN"], t)
    return {"H2O": psat_table(WATER_PSAT, t), "HCN": psat_boiling(comps["HCN"], HVAP["HCN"], t),
            "IPH": psat_isophorone(t), "IPN": nitrile, "DIP": nitrile / ALPHA_C103,
            "IPDA": psat(comps["IPDA"], t), "TMCA": low, "BIC": low,
            "IPAA": psat_boiling(comps["IPAA"], HVAP["IPDA"], t)}


def bubble_pressure(flows, comps, t):
    """kPa over a liquid (kmol/h) by Raoult's law; the involatile components, salt included, lower
    it by their mole fraction (ASSUMED dissolved, the unfavourable case)."""
    ps = vapour_pressures(comps, t)
    return sum(n * ps.get(c, 0.0) for c, n in flows.items()) / sum(flows.values())


def boiling_point(flows, comps, p):
    return solve_t(lambda t: bubble_pressure(flows, comps, t), p, 300.0, 700.0)


def dew_point(flows, comps, p):
    """K at which the organics of a vapour (kmol/h) begin to condense."""
    total = sum(flows.values())

    def saturation(t):
        ps = vapour_pressures(comps, t)
        return -sum(n / total * p / ps[c] for c, n in flows.items() if c in ("TMCA", "BIC", "IPDA"))
    return solve_t(saturation, -1.0, 300.0, 500.0)


def overhead_pressures(comps, t):
    """{component: (phase, kPa)} over C-203's condensate: the partial pressure over the mole
    fraction in its liquid phase. Aqueous: water by Raoult's law, the gases by Henry's law.
    Organic: Raoult's law, the bicyclic amine taken as the trimethylcyclohexylamine."""
    out = {"H2O": ("aq", psat_table(WATER_PSAT, t))}
    for c, (h298, slope) in HENRY.items():
        out[c] = ("aq", WATER_KMOL_M3 / (h298 * math.exp(slope * (1 / t - 1 / T0))))
    low = psat_boiling(comps["TMCA"], HVAP_KG_ORGANIC * comps["TMCA"]["molar_mass"], t)
    out.update({"TMCA": ("org", low), "BIC": ("org", low), "IPDA": ("org", psat(comps["IPDA"], t))})
    return out


def gross_splits(feed, comps):
    """C-203's overhead loop closed on the gross overhead. *feed* (S48, kmol/h) and the net splits
    give the organic phase's composition; the reflux is that organic phase, 1.1 kg per kg of feed.
    Returns the gross overhead and the reflux (kmol/h) and the fractions of C203 (top), V203
    (organic) and X203 (reflux)."""
    net = {c: NET_TOP_C203[c] * n for c, n in feed.items() if c in NET_TOP_C203}
    organic = {c: NET_ORGANIC_V203.get(c, 0.0) * n for c, n in net.items()}

    def mass(flows):
        return sum(n * comps[c]["molar_mass"] for c, n in flows.items())
    k = REFLUX_FEED_C203 * mass(feed) / mass(organic)
    reflux = {c: k * n for c, n in organic.items()}
    gross = {c: n + reflux[c] for c, n in net.items()}
    return (gross, reflux, {c: gross[c] / (feed[c] + reflux[c]) for c in net},
            {c: (organic[c] + reflux[c]) / gross[c] for c in net}, k / (1 + k))


def condense(gross, comps, t, p, dissolved=0.0):
    """Vapour left, kmol/h by component, when C-203's gross overhead *gross* reaches equilibrium with
    an aqueous and an organic liquid at *t*, *p*; and the pressure of complete condensation, kPa.
    *dissolved* kmol/h of the water stays in the organic phase; the amines' mole fractions there are
    taken water-free (ASSUMED, the higher vapour pressure)."""
    k = overhead_pressures(comps, t)
    flows = {c: n - (dissolved if c == "H2O" else 0.0) for c, n in gross.items()}

    def liquids(vap):
        left = {"aq": 0.0, "org": 0.0}
        for c, n in flows.items():
            left[k[c][0]] += n - vap.get(c, 0.0)
        return left

    full = liquids({})
    bubble = sum(n / full[k[c][0]] * k[c][1] for c, n in flows.items())
    if bubble <= p:
        return {c: 0.0 for c in flows}, bubble

    def split(total):
        vap = {c: 0.0 for c in flows}
        for _ in range(200):
            left = liquids(vap)
            vap = {c: n * k[c][1] / p * total / (left[k[c][0]] + k[c][1] / p * total) for c, n in flows.items()}
        return vap

    lo, hi = 1e-6, sum(flows.values())
    for _ in range(60):
        mid = (lo + hi) / 2
        if sum(split(mid).values()) > mid:
            lo = mid
        else:
            hi = mid
    return split(lo), bubble


def molar_reflux(reflux, distillate):
    """Reflux ratio, kmol/kmol, of the organics of *reflux* to the net *distillate* (both kmol/h): the
    basis of Underwood's minimum. The reflux's water flashes off at the top and is not counted."""
    return sum(n for c, n in reflux.items() if c not in ("H2O", "NH3", "MMA", "HCN")) / sum(distillate.values())


def thermal_oil(duty):
    """kW of fuel (LHV) and of electricity (oil pump, burner fan), and kg/h of natural gas, that
    *duty* kW in C-103's reboiler takes."""
    fuel = duty / ETA_HEATER
    pump = duty / (OIL_CP * (OIL_SUPPLY - OIL_RETURN)) / OIL_DENSITY * OIL_HEAD / ETA_PUMP
    gas = fuel / (LHV_GAS * 1000.0)  # kg/s
    fan = gas * AIR_PER_GAS / AIR_DENSITY * FAN_HEAD / ETA_PUMP
    return fuel, pump + fan, gas * 3600.0


def rmin(feed, dist, lk, hk, a):
    """Underwood's minimum reflux, kmol/kmol, for a saturated-liquid feed, on the key pair."""
    f, d = sum(feed.values()), sum(dist.values())
    return (dist[lk] / d / (feed[lk] / f) - a * dist.get(hk, 0.0) / d / (feed[hk] / f)) / (a - 1)


def main() -> None:
    fs, comps, rx = load()
    pl = Plant(comps)
    streams = {s["id"]: s for s in fs["streams"] if s.get("kind") != "energy"}
    energy = {s["id"]: s for s in fs["streams"] if s.get("kind") == "energy"}
    f = {sid: kmol(s, comps) for sid, s in streams.items()}
    t = {sid: s["state"]["design"]["temperature"]["value"] for sid, s in streams.items()}
    p = {sid: s["state"]["design"]["pressure"]["value"] for sid, s in streams.items()}
    kg = {sid: s["state"]["design"]["flow"]["value"] for sid, s in streams.items()}
    out: dict[str, dict] = {}

    def two_phase(sid, temp, table=NH3_HP):
        """kW of stream *sid* at *temp* with its Peng-Robinson flash; and the gas."""
        gas, liq = flash(f[sid], temp, p[sid])
        return pl.gas(gas, temp, p[sid]) + pl.liquid(liq, temp, table), gas

    # ---- check of the separators' ASSUMED splits
    steps = {s["id"]: s for s in fs["steps"]}
    for node, inlet, temp, press in (("V201", "S28", t["S29"], p["S29"]),
                                     ("V202", "S33", t["S34"], p["S34"])):
        gas, _ = flash(f[inlet], temp, press)
        given = steps[node]["recovery"]["outlets"]["gas"]
        print(node, "gas fraction, Peng-Robinson against the flowsheet:", ", ".join(
            f"{c} {gas[c] / f[inlet][c]:.4f}/{given[c]}" for c in given))

    # ---- the vacuum columns' bottoms boil at their pressure
    for sid, medium in REBOILERS.items():
        t_given, p_given = t[sid], bubble_pressure(f[sid], comps, t[sid])
        t[sid] = round(boiling_point(f[sid], comps, p[sid]), 2)
        out[sid] = {"temperature": t[sid]}
        coldest = OIL_RETURN if medium == "oil" else STEAM_T
        print(f"{sid}: boils at {t[sid]:.1f} K at {p[sid]} kPa(a), {coldest - t[sid]:.1f} K below the {medium}; "
              f"flowsheet {t_given} K, {p_given:.2f} kPa(a)")
        assert t[sid] <= coldest - STEAM_APPROACH, f"{sid}: the {medium} cannot boil it"
    # C-204's bottoms hold the aminonitrile and the amidine, less volatile than the diamine
    least = bubble_pressure(f["S55"], comps, t["S55"])
    most = least + (f["S55"]["IPAN"] + f["S55"]["AMD"]) / sum(f["S55"].values()) * psat(comps["IPDA"], t["S55"])
    print(f"S55: bubble pressure at {t['S55']} K between {least:.1f} and {most:.1f} kPa(a), flowsheet {p['S55']}")
    assert least < p["S55"] < most

    # ---- R-201: adiabatic imination
    h19 = pl.liquid(f["S19"], t["S19"], NH3_HP)
    xi = f["S19"]["IPN"] - f["S20"]["IPN"]
    q_imi = -rx["IMI"]["heat_of_reaction"]["value"] * xi / 3600.0
    t20 = solve_t(lambda x: pl.liquid(f["S20"], x, NH3_HP), h19 + q_imi)
    out["S20"] = {"temperature": round(t20, 2)}

    # ---- M202: hydrogen into the liquid, adiabatic, ammonia evaporating into it
    h24 = (pl.liquid(f["S20"], t20, NH3_HP) + pl.gas(f["S23"], t["S23"], p["S23"])
           + pl.liquid(f["S21"], t["S21"]) + pl.liquid(f["S22"], t["S22"]))
    t24 = solve_t(lambda x: two_phase("S24", x)[0], h24, 280.0, 400.0)
    out["S24"] = {"temperature": round(t24, 2)}
    _, gas24 = two_phase("S24", t24)

    # ---- R-202: adiabatic hydrogenation
    n0 = f["S24"]
    ipn = n0["IPN"]
    extent = {r: rx[r]["conversion"]["value"] * (n0["IPNI"] if r == "HYD" else ipn)
              for r in ("HYD", "AMN", "ALC", "HALF", "CYC", "AMI", "SPL", "RET")}
    q_hyd = -sum(rx[r]["heat_of_reaction"]["value"] * e for r, e in extent.items()) / 3600.0
    h25 = h24 + q_hyd
    t25 = solve_t(lambda x: two_phase("S25", x)[0], h25, 320.0, 405.0)
    out["S25"] = {"temperature": round(t25, 2)}

    # ---- effluent train: E-201, E-202, E-203
    q8 = pl.liquid(f["S18"], t["S18"], NH3_HP) - pl.liquid(f["S17"], t["S17"], NH3_HP)
    t26 = solve_t(lambda x: two_phase("S26", x)[0], h25 - q8, 310.0, 405.0)
    h27, h28 = two_phase("S27", t["S27"])[0], two_phase("S28", t["S28"])[0]
    q9, q10 = h25 - q8 - h27, h27 - h28
    out["S26"] = {"temperature": round(t26, 2)}
    out["Q8"], out["Q9"], out["Q10"] = ({"duty": round(q, 1)} for q in (q8, q9, q10))
    h43 = pl.liquid(f["S35"], t["S35"]) + q9

    def feed43(x):
        gas, liq = flash(f["S43"], x, p["S43"])
        return pl.gas(gas, x) + pl.liquid(liq, x)
    t43 = solve_t(feed43, h43, 300.0, 360.0)
    out["S43"] = {"temperature": round(t43, 2)}
    gas43, _ = flash(f["S43"], t43, p["S43"])

    # ---- intercoolers
    out["Q11"] = {"duty": round(pl.gas(f["S38"], t["S38"]) - pl.gas(f["S39"], t["S39"]), 1)}
    out["Q12"] = {"duty": round(pl.gas(f["S40"], t["S40"]) - pl.gas(f["S41"], t["S41"]), 1)}

    # ---- nitrile section columns: condenser from the reflux ratio, reboiler closes the balance
    def column(top, refl, t_top, feeds, bottoms):
        d = f[top]
        v = {c: n * (refl + 1) for c, n in d.items()}
        q_c = (sum(n * HVAP[c] for c, n in v.items()) / 3600.0
               + (refl + 1) * (pl.liquid(d, t_top) - pl.liquid(d, t[top])))
        q_r = (q_c + pl.liquid(d, t[top]) + sum(pl.liquid(f[b], t[b]) for b in bottoms)
               - sum(pl.liquid(f[a], t[a]) for a in feeds))
        return q_r, q_c

    q2, q3 = column("S8", R_C101, T_TOP["C101"], ["S7"], ["S9"])
    q4, q5 = column("S10", R_C102, T_TOP["C102"], ["S9"], ["S11"])
    # C-103's reflux returns at the condensing temperature; the distillate alone is cooled
    d = f["S13"]
    q7 = (d["IPN"] * (R_C103 + 1) * HVAP["IPN"] / 3600.0
          + pl.liquid(d, T_TOP["C103"]) - pl.liquid(d, t["S13"]))
    q6 = q7 + pl.liquid(d, t["S13"]) + pl.liquid(f["S12"], t["S12"]) - pl.liquid(f["S11"], t["S11"])
    for k, q in (("Q2", q2), ("Q3", q3), ("Q4", q4), ("Q5", q5), ("Q6", q6), ("Q7", q7)):
        out[k] = {"duty": round(q, 1)}
    fuel, p9, gas_kg = thermal_oil(q6)
    out["P9"] = {"duty": round(p9, 1)}
    print(f"H-101: {q6:.1f} kW into C-103 take {fuel:.1f} kW of natural gas (LHV, {gas_kg:.1f} kg/h) and "
          f"{p9:.1f} kW of power; per kg of diamine {fuel / kg['S54']:.4f} kWh, {gas_kg / kg['S54']:.4f} kg "
          f"and {p9 / kg['S54']:.4f} kWh")

    # ---- C-201: ammonia column
    d = f["S15"]
    lam = NH3_DEW_1800 - 1698.0
    q14 = (sum(d.values()) * (1 + R_C201) * (lam + 1698.0) / 3600.0
           - (1 + R_C201) * pl.liquid(d, t["S15"]))
    inert = f["S44"]["H2"] + f["S44"]["N2"]
    y = psat_nh3(T_CW_C201) / p["S44"]
    condensed = inert * y / (1 - y) - f["S44"]["NH3"]
    q15 = condensed * (NH3_DEW_1800 - interp(NH3_LP, t["S44"])) / 3600.0
    q13 = (q14 + q15 + pl.liquid(d, t["S15"]) + pl.gas(f["S44"], t["S44"])
           + pl.liquid(f["S45"], t["S45"]) - h43 - pl.gas(f["S47"], t["S47"]))
    # ---- C-202: stripper; the vapour from the stages holds water at its partial pressure over
    # the bottoms, condensed as reflux in the partial condenser
    n48 = sum(f["S48"].values())
    p_w = f["S48"]["H2O"] / n48 * P_SAT_WATER_453  # kPa, ideal
    q17 = sum(f["S46"].values()) * p_w / (p["S48"] - p_w) * HVAP["H2O"] / 3600.0
    q16 = (q17 + pl.gas(f["S46"], t["S46"]) + pl.liquid(f["S48"], t["S48"])
           - pl.liquid(f["S45"], t["S45"]))
    for k, q in (("Q13", q13), ("Q14", q14), ("Q15", q15), ("Q16", q16), ("Q17", q17)):
        out[k] = {"duty": round(q, 1)}
    for sid in ("S45", "S48"):
        n = f[sid]
        held, henry = ammonia_held(n, t[sid], p[sid], P_SAT_WATER_453)
        print(f"{sid}: ammonia dissolved at {p[sid]} kPa(a), {t[sid]} K by Henry's constant "
              f"{henry / 1000:.2f} MPa {held:.2f} kmol/h, in the flowsheet {n['NH3']:.2f}")
        assert abs(n["NH3"] / held - 1) < 0.03, f"{sid}: the split does not hold the dissolved ammonia"

    # ---- C-203: low boilers and water. S49 is the gross overhead: the net overhead and the reflux
    # S61, 1.1 kg per kg of feed, which X203 takes off V-203's organic phase S60, as it does S50
    d, reflux = f["S49"], f["S61"]
    gross, refl, top, organic, share = gross_splits(f["S48"], comps)
    for node, port, want in (("C203", "top", top), ("V203", "org", organic)):
        given = steps[node]["recovery"]["outlets"][port]
        print(f"{node} {port} on the gross overhead: " + ", ".join(f"{k} {v:.8f}" for k, v in want.items()))
        for k, v in want.items():
            # within 1 % of the smaller of the two outlets
            assert abs(given.get(k, 0.0) - v) < 0.01 * min(v, 1 - v) + 1e-7, f"{node}: split of {k}"
    print(f"X203 reflux {share:.6f}")
    assert p["S61"] == P_REFLUX, "S61: not at the reflux pump's delivery pressure"
    for k in gross:
        assert abs(d[k] - gross[k]) < 2e-3 * gross[k] + 1e-5, f"S49: {k}"
        assert abs(reflux.get(k, 0.0) - refl[k]) < 2e-3 * refl[k] + 1e-5, f"S61: {k}"
        net = f["S50"].get(k, 0.0) + f["S51"].get(k, 0.0)
        assert abs(d[k] - net - reflux.get(k, 0.0)) < 1e-4 * d[k] + 1e-5, f"C-203's overhead does not close: {k}"
    # the condenser's outlet: vapour S57 and liquid S59, checked against the split of V204
    held = f["S60"]["H2O"]
    vap, bubble = condense(d, comps, t["S49"], p["S49"], held)
    print(f"C-203 gross overhead {kg['S49']:.0f} kg/h: complete condensation at {t['S49']} K needs {bubble:.1f} "
          f"kPa(a), the condenser has {p['S49']}; vapour left {sum(vap.values()):.3f} kmol/h, recoveries "
          + ", ".join(f"{k} {n / d[k]:.6f}" for k, n in vap.items()))
    for k, n in vap.items():
        assert abs(f["S57"].get(k, 0.0) - n) < 0.01 * sum(vap.values()), f"V204: split of {k}"
    after = condense(d, comps, t["S51"], P_K206, held)[1]
    print(f"decanter V-203: complete condensation needs {after:.1f} kPa(a), it has {P_K206}")
    assert after < P_K206
    h49 = pl.gas(f["S57"], t["S57"]) + pl.liquid(f["S59"], t["S59"])
    p8 = sum(f["S57"].values()) / 3600.0 * R * t["S57"] * math.log(P_K206 / p["S57"]) / ETA_VACUUM
    out["P8"] = {"duty": round(p8, 1)}
    out["Q23"] = {"duty": round(pl.gas(f["S57"], t["S57"]) + p8 - pl.liquid(f["S58"], t["S58"]), 1)}
    t_top = dew_point(d, comps, p["S49"])
    print(f"C-203 top: the vapour's dew point {t_top:.1f} K at {p['S49']} kPa(a)")
    latent = {k: HVAP[k] if k in ("H2O", "NH3", "MMA", "HCN") else HVAP_KG_ORGANIC * comps[k]["molar_mass"] for k in d}
    h_top = sum(n * latent[k] for k, n in d.items()) / 3600.0 + pl.liquid(d, t_top)
    q19 = h_top - h49
    q18 = h_top + pl.liquid(f["S52"], t["S52"]) - pl.liquid(f["S48"], t["S48"]) - pl.liquid(reflux, t["S61"])
    # ---- C-204: diamine
    q21 = kg["S53"] * (1 + R_C204) * HVAP_KG_ORGANIC / 3600.0
    q20 = q21 + pl.liquid(f["S53"], t["S53"]) + pl.liquid(f["S55"], t["S55"]) - pl.liquid(f["S52"], t["S52"])
    q22 = pl.liquid(f["S53"], t["S53"]) - pl.liquid(f["S54"], t["S54"])
    for k, q in (("Q18", q18), ("Q19", q19), ("Q20", q20), ("Q21", q21), ("Q22", q22)):
        out[k] = {"duty": round(q, 1)}

    p_ipn = kg["S13"] / IPN_DENSITY / 3600.0 * (p["S13"] - 1.0) / ETA_PUMP
    # C-203's condensate from V-204 to V-203 and its reflux
    p_203 = (kg["S59"] * (p["S59"] - p["S49"]) + kg["S61"] * (p["S61"] - p["S60"])) / OVERHEAD_DENSITY / 3600.0 / ETA_PUMP
    print(f"C-203 condensate and reflux pumps {p_203:.2f} kW")
    out["P7"] = {"duty": round(p_ipn + p_203 + OTHER_PUMPS_KW, 1)}

    # ---- minimum reflux of the vacuum columns
    c = comps
    # C-101: water, the least volatile of the light ends, over isophorone at the feed's temperature,
    # where the volatility is lower than at the top; ideal, water in isophorone is more volatile
    a101 = psat_table(WATER_PSAT, t["S7"]) / psat_isophorone(t["S7"])
    n8, t8 = sum(f["S8"].values()), t["S8"]
    p8_bubble = (f["S8"]["MEOH"] * psat_table(METHANOL_PSAT, t8) + f["S8"]["H2O"] * psat_table(WATER_PSAT, t8)
                 + f["S8"]["HCN"] * psat_boiling(c["HCN"], HVAP["HCN"], t8)
                 + f["S8"]["IPH"] * psat_isophorone(t8)) / n8
    print(f"C-101 overhead: complete condensation at {t8} K needs {p8_bubble:.1f} kPa(a), it has {p['S8']}")
    assert p8_bubble < p["S8"]
    t_mid = (t["S10"] + t["S11"]) / 2
    a102 = psat_isophorone(t_mid) / psat(c["IPN"], t_mid)
    a203 = math.exp(HVAP["IPDA"] / R * (1 / c["TMCA"]["normal_boiling_point"] - 1 / c["IPDA"]["normal_boiling_point"]))
    a204 = math.exp(HVAP["IPDA"] / R * (1 / c["IPDA"]["normal_boiling_point"] - 1 / c["IPAA"]["normal_boiling_point"]))
    net203 = {k: f["S50"].get(k, 0.0) + f["S51"].get(k, 0.0) for k in d}
    r203 = molar_reflux(reflux, net203)
    print(f"C-203 reflux: {kg['S61']:.0f} kg/h, {100 * reflux['H2O'] * c['H2O']['molar_mass'] / kg['S61']:.0f} wt% "
          f"water, {kg['S61'] / (kg['S50'] + kg['S51']):.2f} kg/kg or, water-free, {r203:.2f} kmol/kmol of the net overhead")
    for name, a, m, used in (
            ("C-101 water/isophorone", a101, rmin(f["S7"], f["S8"], "H2O", "IPH", a101), R_C101),
            ("C-102 isophorone/nitrile", a102, rmin(f["S9"], f["S10"], "IPH", "IPN", a102), R_C102),
            ("C-103 nitrile/diisophorone", ALPHA_C103, rmin(f["S11"], f["S13"], "IPN", "DIP", ALPHA_C103), R_C103),
            ("C-203 trimethylcyclohexylamine/diamine", a203, rmin(f["S48"], net203, "TMCA", "IPDA", a203), r203),
            ("C-204 diamine/amino alcohol", a204, rmin(f["S52"], f["S53"], "IPDA", "IPAA", a204), R_C204)):
        print(f"{name}: relative volatility {a:.2f}, minimum reflux {m:.2f}, used {used:.2f} kmol/kmol, "
              f"{used / m:.2f} times the minimum")
        assert used >= REFLUX_MARGIN * m, f"{name}: reflux without the margin over the minimum"
    for sid in ("S45", "S48", "S55"):
        assert t[sid] <= STEAM_T - STEAM_APPROACH, sid

    # ---- report
    feed = f["S18"]["NH3"] / f["S13"]["IPN"], f["S23"]["H2"] / f["S13"]["IPN"]
    print(f"R-201 {t['S19']:.1f} -> {t20:.1f} K; R-202 {t24:.1f} -> {t25:.1f} K, "
          f"{q_hyd:.0f} kW released; per nitrile NH3 {feed[0]:.1f}, H2 {feed[1]:.1f} mol/mol")
    print(f"R-202 inlet gas {sum(gas24.values()):.1f} kmol/h; column feed vapour {sum(gas43.values()):.1f} kmol/h")
    product = kg["S54"]
    en = {k: v["state"]["design"].get("duty", {}).get("value", 0.0) for k, v in energy.items()}
    en.update({k: v["duty"] for k, v in out.items() if "duty" in v})
    steam = sum(en[k] for k in ("Q2", "Q4", "Q13", "Q16", "Q18", "Q20"))
    cw = sum(en[k] for k in ("Q1", "Q3", "Q5", "Q7", "Q10", "Q11", "Q14", "Q17", "Q19", "Q21", "Q22", "Q12", "Q23"))
    power = sum(v for k, v in en.items() if k.startswith("P"))
    print(f"per kg diamine: HP steam {steam / product:.3f} kWh, thermal oil {en['Q6'] / product:.4f} kWh, "
          f"cooling water {cw / product:.3f} kWh, "
          f"power {power / product:.4f} kWh, brine {en['Q15'] / product:.4f} kWh")
    print(f"C-203 and C-204: {(q18 + q20) / kg['S48']:.3f} kWh per kg of crude, "
          f"{(q18 + q20) / product:.3f} kWh per kg of diamine")
    # ---- the whole plant: feeds, reaction heats, steam, thermal oil and power against products and
    # coolants; the power of the oil circuit, C-203's pumps and the allowance is not in the streams
    liquid_in = sum(pl.liquid(f[s], t[s]) for s in ("S1", "S3", "S4", "S6", "S14", "S21", "S22"))
    h_in = (liquid_in + pl.gas(f["S36"], t["S36"]) + steam + en["Q6"] + power
            - OTHER_PUMPS_KW - p_203 - en["P9"])
    r1 = {"ADD": f["S3"]["HCN"], "POL": f["S3"]["HCN"], "DIM": f["S2"]["IPH"], "NEU": f["S4"]["NAOME"]}
    q_1 = -sum(rx[r]["heat_of_reaction"]["value"] * rx[r]["conversion"]["value"] * n
               / -rx[r]["stoichiometry"][rx[r]["conversion"]["key"]] for r, n in r1.items()) / 3600.0
    h_out = (sum(pl.liquid(f[s], t[s]) for s in ("S8", "S12", "S50", "S51", "S54", "S55"))
             + pl.gas(f["S56"], t["S56"]) + cw + en["Q15"])
    total = h_in + q_1 + q_imi + q_hyd
    print(f"whole plant: in {total:.0f} kW (reactions {q_1 + q_imi + q_hyd:.0f}), out {h_out:.0f} kW, "
          f"closure {100 * (h_out / total - 1):+.1f} %")
    assert abs(h_out / total - 1) < 0.05
    hcn = f["S51"]["HCN"] * comps["HCN"]["molar_mass"]
    print(f"residual cyanide in the aqueous phase {hcn * 1000:.0f} g/h, {1e6 * hcn / kg['S51']:.0f} ppm(wt)")
    for k in sorted(out, key=lambda s: (s[0], int(s[1:]))):
        print(k, out[k])

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": {"design": out}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
