"""Heat, power and material balance of the autonomous sugarcane distillery (DESIGN.md D-004 to D-011).

What this script does that core's propagation does not:

- it solves the whole material balance a second time, on its own (mill, juice treatment, evaporator,
  fermentation with the yeast recycle, scrubber, columns, molecular sieve, boiler), from the same
  design choices, so that the propagated flowsheet can be compared with it (printed; the library's
  tests/test_bioethanol_sugarcane_1.py compares the two);
- it calculates the bagasse-fired steam cycle with IAPWS-95 (CoolProp): the live steam the bagasse
  raises, the steam taken from the turbine at 6 and 2.5 bar(a) for the process heat, the rest to the
  condenser, the generator's power and the surplus over the plant's own use;
- it supplies the duties of the flowsheet's energy streams (balance-output contract, library ADR 0027);
- it checks the sourced steam demand of the columns against the vapour-liquid equilibrium
  of ethanol and water (thermo's ChemSep NRTL, McCabe-Thiele pinches at constant molar overflow),
  and the fermentor's yeast concentration;
- it closes the heat balance over the mill, the evaporator and the condensate that returns hot from the
  one to the other: the condensate sets the temperature of the mixed juice and the bagasse, and every kW
  of vapour that neither drives the second effect nor heats the juice goes to the vapour condenser (Q19).

Run: cheme run scripts/balance.py (prints the tables; writes the balance-output JSON when the environment
variable BALANCE_OUTPUT names a file).

Not included: heats of mixing, heat losses other than the boiler's and the live steam's 5 %, the
heat of the mills' drives (taken as lost to the surroundings, D-005), the sensible heat of the bagasse
in the boiler, the scrubber pumps. It is a screening balance, not a process simulation.
"""

from __future__ import annotations

import json
import os
from pathlib import Path

# ---- sources: DESIGN.md, source register ------------------------------------------------------
CANE = 500_000.0  # kg/h of clean cane (SRC-2, 5.2.1: 500 t/h)
HOURS = 4000.0  # h/a (SRC-2: 4000 h per harvest)
MW = {
    "H2O": 18.015, "SUC": 342.297, "HEX": 180.156, "FIB": 162.141, "NSO": 162.141, "SALT": 74.548,
    "ASH": 60.083, "CAO": 56.077, "H2SO4": 98.072, "YST": 162.141, "ETOH": 46.069, "GLY": 92.094,
    "HAC": 60.052, "CO2B": 44.009, "O2": 31.998, "N2": 28.014, "NO2": 46.005,
}
# cane, mass fractions (D-004)
X_CANE = {"H2O": 0.70, "SUC": 0.1305, "HEX": 0.0145, "FIB": 0.1296, "ASH": 0.0054, "NSO": 0.015, "SALT": 0.005}
IMBIBITION = 0.30  # kg per kg cane (D-005)
EXTRACTION = 0.96  # of the sugars (SRC-4: 95 to 97 %)
FIB_TO_BAGASSE = 0.98  # ASSUMED (D-005)
BAG_WATER = 0.138894  # share of the mill's water that leaves with the bagasse: 50 wt% moisture (D-005)
LIME = 0.002  # kg CaO per kg juice (SRC-7, Table 9) (D-006)
SUGAR_LOSS_CAKE = 0.01  # ASSUMED (D-006)
CAKE_WATER = 0.0322  # share of the juice's water in the filter cake: 75 wt% moisture (D-006)
EVAP = 0.3240  # share of the clarified juice's water evaporated: must of 19 wt% sugars (D-007)
CONV = {"FERM": 0.88, "GLYC": 0.08, "GROW": 0.015}  # of the hexoses (D-008)
YEAST_RETURN = 0.925  # of the yeast (SRC-4: 90 to 95 %) (D-008)
CREAM_LIQ = 0.136  # share of the wine's liquid in the yeast cream (D-008)
ACID = 6.5  # kg H2SO4 per m3 of ethanol (SRC-6: 6 to 7 g/L, fed-batch) (D-008)
SCRUB_WATER = 20_000.0  # kg/h, ASSUMED (D-009)
VENT = {"ETOH": 0.01, "H2O": 0.030}  # shares of the scrubber's inlet that leave with the vented CO2 (D-009)
GAS = {"ETOH": 0.0205, "H2O": 0.00185}  # shares of the fermented wine's ethanol and water in the off-gas (D-009)
A_TOP = {"ETOH": 0.995, "H2O": 0.1305}  # beer column to the overhead vapour, 40 wt% ethanol (D-010)
B_TOP = {"ETOH": 0.995, "H2O": 0.057}  # rectifier to the hydrous ethanol vapour, 93 wt% (D-010)
SIEVE = {"ETOH": 0.816, "H2O": 0.05}  # sieve to the product: 95 % of the water adsorbed, regenerate 72 wt% (D-010)
AIR_EXCESS = 1.30  # ASSUMED (D-011)
NOX = 0.6e-3  # kg NO2 per kg wet bagasse (SRC-5: 1.2 lb/ton)
PM = 0.7e-3  # kg per kg wet bagasse after the wet scrubber (SRC-5: 1.4 lb/ton)
LHV_BAGASSE = 7565.0  # kJ/kg at 50 wt% moisture (SRC-3, Table 1)
LATENT_25 = 2442.0  # kJ/kg, water at 298 K (IAPWS-95)
LHV_SUC = 15_062.0  # kJ/kg, from formation enthalpies (D-011)
LHV_HEX = 14_133.0  # kJ/kg (D-011)

# steam cycle (D-011)
P_LIVE, T_LIVE = 65e5, 773.15  # SRC-1: 65 bar, 500 C
ETA_BOILER = 0.80  # on the LHV, SRC-1
ETA_TURBINE = 0.80  # isentropic, SRC-1
ETA_GENERATOR = 0.95  # SRC-3
P_MP, P_LP, P_COND = 6e5, 2.5e5, 0.11e5  # SRC-2 (6 and 2.5 bar), SRC-1 (0.11 bar)
LATENT_EVAP = 2200.0  # kJ/kg, water evaporated at 0.7 to 2 bar(a) (IAPWS-95, rounded)
CP_JUICE = 3.7  # kJ/(kg K), juice and must of 14 to 19 wt% sugars (ASSUMED)
T_CANE, T_MAKEUP, T_CLEAR, T_STER, T_MUST = 303.15, 298.15, 378.15, 403.15, 305.15  # K: ambient (ASSUMED, D-002, D-005), SRC-7 (105 C), SRC-2 (130 and 32 C)
T_FW = 383.15  # K, SRC-3: 110 C
STEAM_LOSS = 0.05  # of the live steam for the process, SRC-2
DH_MP, DH_LP = 2090.0, 2180.0  # kJ/kg, SRC-2 Table 6
STEAM = {"sterilisation": (51.2, DH_MP), "dehydration": (33.4, DH_MP), "evaporation": (164.2, DH_LP),
         "column_a": (147.0, DH_LP), "column_b": (71.9, DH_LP)}  # kg per t cane, SRC-2 Table 6
POWER = {"mill": 16.0, "juice": 4.0, "fermentation": 4.0, "distillation": 1.0, "boiler": 3.0}  # kWh/t cane (D-011)


def kmol(kg: float, c: str) -> float:
    return kg / MW[c]


# ---- material balance -------------------------------------------------------------------------
def material() -> dict:
    s: dict[str, dict[str, float]] = {}
    cane = {c: CANE * x for c, x in X_CANE.items()}
    s["S1"] = cane
    imb = CANE * IMBIBITION
    lost = 1 - EXTRACTION
    to_bag = {"SUC": lost, "HEX": lost, "NSO": lost, "SALT": lost, "FIB": FIB_TO_BAGASSE, "ASH": FIB_TO_BAGASSE}
    bag = {c: cane[c] * f for c, f in to_bag.items()}
    water = cane["H2O"] + imb
    bag["H2O"] = water * BAG_WATER
    juice = {c: (cane[c] + (imb if c == "H2O" else 0.0)) - bag[c] for c in cane}
    s["bagasse"], s["juice"] = bag, juice
    lime = LIME * total(juice)
    cake = {"FIB": juice["FIB"], "ASH": juice["ASH"], "CAO": lime, "NSO": 0.2 * juice["NSO"], "SALT": 0.05 * juice["SALT"],
            "SUC": SUGAR_LOSS_CAKE * juice["SUC"], "HEX": SUGAR_LOSS_CAKE * juice["HEX"], "H2O": CAKE_WATER * juice["H2O"]}
    clear = {c: juice[c] - cake[c] for c in ("H2O", "SUC", "HEX", "NSO", "SALT")}
    s["cake"], s["clear"] = cake, clear
    evap = EVAP * clear["H2O"]
    s["evaporated"] = {"H2O": evap}
    s["makeup"] = {"H2O": imb - evap}
    must = dict(clear, H2O=clear["H2O"] - evap)
    s["must"] = must
    # fermentation with the yeast cream's recycle: successive substitution
    comps = ["H2O", "SUC", "HEX", "NSO", "SALT", "YST", "ETOH", "GLY", "HAC", "H2SO4"]
    cream = dict.fromkeys(comps, 0.0)
    acid = 271.3  # ACID times the litres of ethanol of the solution
    for _ in range(400):
        dil = sum(cream.values())  # SRC-4: the cream is diluted 1:1 with water
        f = {c: must.get(c, 0.0) + cream[c] for c in comps}
        f["H2O"] += dil
        f["H2SO4"] += acid
        hexose = kmol(f["HEX"], "HEX") + 2 * kmol(f["SUC"], "SUC")
        inv = kmol(f["SUC"], "SUC")
        w = dict(f, SUC=0.0)
        w["H2O"] -= inv * MW["H2O"]
        ferm, glyc, grow = (CONV[k] * hexose for k in ("FERM", "GLYC", "GROW"))
        w["HEX"] = (hexose - ferm - glyc - grow) * MW["HEX"]
        w["ETOH"] += (2 * ferm + 0.5 * glyc) * MW["ETOH"]
        w["GLY"] += glyc * MW["GLY"]
        w["HAC"] += 0.5 * glyc * MW["HAC"]
        w["H2O"] += (grow - 0.5 * glyc) * MW["H2O"]
        w["YST"] += grow * MW["YST"]
        co2 = (2 * ferm + glyc) * MW["CO2B"]
        gas = {"CO2B": co2, "ETOH": GAS["ETOH"] * w["ETOH"], "H2O": GAS["H2O"] * w["H2O"]}
        wine = {c: w[c] - gas.get(c, 0.0) for c in comps}
        new = {c: wine[c] * (YEAST_RETURN if c == "YST" else CREAM_LIQ) for c in comps}
        err = max(abs(new[c] - cream[c]) for c in comps)
        cream = new
        if err < 1e-7:
            break
    s["cream"], s["dilution"], s["wine"], s["gas"] = cream, {"H2O": dil}, wine, gas
    s["extents"] = {"INV": inv, "FERM": ferm, "GLYC": glyc, "GROW": grow}
    vent = {"CO2B": co2, "ETOH": VENT["ETOH"] * gas["ETOH"], "H2O": VENT["H2O"] * (gas["H2O"] + SCRUB_WATER)}
    liq = {"ETOH": gas["ETOH"] - vent["ETOH"], "H2O": gas["H2O"] + SCRUB_WATER - vent["H2O"]}
    s["vent"], s["scrub_liquor"] = vent, liq
    feed = {c: wine[c] - cream[c] + liq.get(c, 0.0) for c in comps}
    s["column_feed"] = feed
    top = {c: A_TOP[c] * feed[c] for c in A_TOP}
    vinasse = {c: feed[c] - top.get(c, 0.0) for c in comps}
    # rectifier and sieve with the regenerate's recycle: r = (1 - sieve) b (top + r)
    hyd = {c: B_TOP[c] * top[c] / (1 - B_TOP[c] * (1 - SIEVE[c])) for c in B_TOP}
    prod = {c: SIEVE[c] * hyd[c] for c in hyd}
    regen = {c: hyd[c] - prod[c] for c in hyd}
    flegm = {c: top[c] + regen[c] - hyd[c] for c in hyd}
    s.update(phlegm=top, hydrous=hyd, product=prod, regenerate=regen, phlegmasse=flegm)
    s["vinasse"] = {c: vinasse[c] + flegm.get(c, 0.0) for c in comps}
    # boiler
    fib, suc, hexo, nso = (kmol(bag[c], c) for c in ("FIB", "SUC", "HEX", "NSO"))
    o2 = 6 * (fib + nso + hexo) + 12 * suc
    bagt = sum(bag.values())
    no2 = NOX * bagt
    o2_in = AIR_EXCESS * o2
    n2_in = o2_in * 79.0 / 21.0
    s["air"] = {"O2": o2_in * MW["O2"], "N2": n2_in * MW["N2"]}
    dust = PM * bagt
    ash_total = bag["ASH"] + bag["SALT"]
    s["stack"] = {"CO2B": 6 * (fib + nso + hexo + 2 * suc) * MW["CO2B"],
                  "H2O": bag["H2O"] + (5 * (fib + nso) + 6 * hexo + 11 * suc) * MW["H2O"],
                  "O2": s["air"]["O2"] - o2 * MW["O2"] - no2 / MW["NO2"] * MW["O2"],
                  "N2": s["air"]["N2"] - no2 / MW["NO2"] / 2 * MW["N2"], "NO2": no2, "PM": dust}
    s["ash"] = {"ASH": ash_total - dust}
    return s


def total(x: dict) -> float:
    return sum(x.values())


# ---- steam cycle ------------------------------------------------------------------------------
def cycle(bagasse: float) -> dict:
    from CoolProp.CoolProp import PropsSI

    def h(**k):
        (a, av), (b, bv) = k.items()
        return PropsSI("H", a, av, b, bv, "Water") / 1000.0

    h1 = h(P=P_LIVE, T=T_LIVE)
    s1 = PropsSI("S", "P", P_LIVE, "T", T_LIVE, "Water")
    hfw = h(P=P_LIVE, T=T_FW)
    fuel = bagasse * LHV_BAGASSE / 3600.0  # kW
    q_boiler = ETA_BOILER * fuel
    live = q_boiler * 3600.0 / (h1 - hfw)  # kg/h
    he = {}
    for name, p in (("mp", P_MP), ("lp", P_LP), ("cond", P_COND)):
        he[name] = h1 - ETA_TURBINE * (h1 - PropsSI("H", "P", p, "S", s1, "Water") / 1000.0)
    t = CANE / 1000.0
    q = {k: v[0] * v[1] * t / 3600.0 for k, v in STEAM.items()}  # kW of process heat
    q_mp = q["sterilisation"] + q["dehydration"]
    q_lp = q["evaporation"] + q["column_a"] + q["column_b"]
    m_mp = q_mp * 3600.0 / (he["mp"] - h(P=P_MP, Q=0))
    m_lp = q_lp * 3600.0 / (he["lp"] - h(P=P_LP, Q=0))
    loss = STEAM_LOSS * (m_mp + m_lp)  # live steam lost before the turbine
    m_cond = live - loss - m_mp - m_lp
    shaft = (m_mp * (h1 - he["mp"]) + m_lp * (h1 - he["lp"]) + m_cond * (h1 - he["cond"])) / 3600.0
    gross = ETA_GENERATOR * shaft
    use = {k: v * t for k, v in POWER.items()}
    return {"fuel": fuel, "q_boiler": q_boiler, "live": live, "h1": h1, "hfw": hfw, "he": he, "q": q, "m_mp": m_mp,
            "m_lp": m_lp, "loss": loss, "m_cond": m_cond, "gross": gross, "use": use, "export": gross - sum(use.values()),
            "q_cond": m_cond * (he["cond"] - h(P=P_COND, Q=0)) / 3600.0}


# ---- ethanol-water equilibrium ------------------------------------------------------------------
_CACHE: dict = {}


def y_eq(x: float, p: float = 101_325.0) -> tuple[float, float]:
    """(mole fraction of ethanol in the vapour, bubble point K) over a liquid x of ethanol in water."""
    from scipy.optimize import brentq
    from thermo import Chemical
    from thermo.interaction_parameters import IPDB
    from thermo.nrtl import NRTL

    if not _CACHE:
        ids = ["64-17-5", "7732-18-5"]
        _CACHE["tau"] = IPDB.get_ip_asymmetric_matrix("ChemSep NRTL", ids, "bij")
        _CACHE["alpha"] = IPDB.get_ip_symmetric_matrix("ChemSep NRTL", ids, "alphaij")
        _CACHE["psat"] = [Chemical(i).VaporPressure for i in ids]
    pe, pw = _CACHE["psat"]

    def part(t):
        g = NRTL(T=t, xs=[x, 1 - x], tau_bs=_CACHE["tau"], alpha_cs=_CACHE["alpha"]).gammas()
        return x * g[0] * pe(t), (1 - x) * g[1] * pw(t)

    t = brentq(lambda t: sum(part(t)) - p, 300.0, 400.0)
    e, _ = part(t)
    return e / p, t


def partial_pressures(x: float, t: float) -> tuple[float, float]:
    from thermo.nrtl import NRTL

    y_eq(0.1)
    g = NRTL(T=t, xs=[x, 1 - x], tau_bs=_CACHE["tau"], alpha_cs=_CACHE["alpha"]).gammas()
    pe, pw = _CACHE["psat"]
    return x * g[0] * pe(t), (1 - x) * g[1] * pw(t)


def columns(s: dict, c: dict) -> dict:
    """The least vapour the two columns need (constant molar overflow) against the sourced steam."""
    lam = 40.65e3  # kJ/kmol, latent heat of water at 373 K; ethanol's molar latent heat is 5 % lower
    f = s["column_feed"]
    n = {k: kmol(f[k], k) for k in ("ETOH", "H2O")}
    x_f = n["ETOH"] / sum(n.values())
    y_max, t_f = y_eq(x_f)
    top = {k: kmol(v, k) for k, v in s["phlegm"].items()}
    d_a = sum(top.values())
    y_a = top["ETOH"] / d_a
    q_a_min = top["ETOH"] / y_max * lam / 3600.0  # the vapour cannot be richer than the feed's equilibrium
    q_a = d_a * lam / 3600.0  # the vapour of the design at its 40 wt%
    hyd = {k: kmol(v, k) for k, v in s["hydrous"].items()}
    d_b = sum(hyd.values())
    x_d = hyd["ETOH"] / d_b
    # least reflux: the steepest line from (x_d, x_d) to the equilibrium curve above the vapour feed's pinch
    best, x_p = 0.0, 0.0
    k = 400
    for i in range(1, k):
        x = x_d * i / k
        y, _ = y_eq(x)
        if y < y_a:
            continue
        slope = (x_d - y) / (x_d - x)
        if slope > best:
            best, x_p = slope, x
    r_min = best / (1 - best)
    v_avail = d_a + c["q"]["column_b"] * 3600.0 / lam  # overhead of A as vapour feed, plus B's own boil-up
    r = v_avail / d_b - 1
    return {"x_f": x_f, "t_f": t_f, "y_max": y_max, "y_a": y_a, "q_a_min": q_a_min, "q_a": q_a, "x_d": x_d, "r_min": r_min,
            "x_pinch": x_p, "r": r, "d_b": d_b, "q_b_min": max(0.0, ((r_min + 1) * d_b - d_a) * lam / 3600.0)}


def mill_temperature(s: dict) -> float:
    """K, juice and bagasse leaving the mill: cane, make-up water and the condensate at the clarified juice's
    temperature (where the evaporator's latent balance leaves it), mixed without loss at one heat capacity."""
    streams = ((s["S1"], T_CANE), (s["makeup"], T_MAKEUP), (s["evaporated"], T_CLEAR))
    return sum(total(x) * t for x, t in streams) / sum(total(x) for x, _ in streams)


# ---- duties -------------------------------------------------------------------------------------
def duties(s: dict, c: dict) -> dict:
    from CoolProp.CoolProp import PropsSI

    e = s["extents"]
    dh = {"INV": -19_275.0, "FERM": -75_408.0, "GLYC": -69_733.0 / 2, "GROW": 0.0}  # kJ/kmol extent of hexose or sucrose (D-008)
    q_inv = -e["INV"] * dh["INV"] / 3600.0
    q_ferm = -sum(e[k] * dh[k] for k in e) / 3600.0 - q_inv
    must = total(s["must"]) * CP_JUICE / 3600.0  # kW/K
    q_must = must * (T_STER - T_MUST)  # SRC-2: 130 to 32 C, all to cooling water
    p = s["product"]
    dh_e = (PropsSI("H", "P", 101325, "Q", 1, "Ethanol") - PropsSI("H", "P", 101325, "T", 308.15, "Ethanol")) / 1000.0
    dh_w = (PropsSI("H", "P", 101325, "Q", 1, "Water") - PropsSI("H", "P", 101325, "T", 308.15, "Water")) / 1000.0
    q_prod = (p["ETOH"] * dh_e + p["H2O"] * dh_w) / 3600.0
    heat_in = c["q"]["column_a"] + c["q"]["column_b"] + c["q"]["dehydration"]
    q_juice = total(s["juice"]) * CP_JUICE * (T_CLEAR - mill_temperature(s)) / 3600.0  # to 105 C
    # evaporator, two effects. The first makes vapour with all the heat of its steam, the second evaporates the rest.
    # The steriliser's steam fixes the temperature at which the must leaves the evaporator; between the juice's 105 C
    # and that temperature the must gives up heat as flash vapour, which spares first-effect vapour.
    q_first = c["q"]["evaporation"]
    q_last = s["evaporated"]["H2O"] * LATENT_EVAP / 3600.0 - q_first
    t_evap = T_STER - c["q"]["sterilisation"] / must
    q_flash = must * (T_CLEAR - t_evap)
    q_bleed = q_first - (q_last - q_flash)  # first-effect vapour the second effect does not condense
    q_vap_cw = q_last + q_bleed - q_juice  # to the vapour condenser
    if min(q_last, q_flash, q_bleed, q_vap_cw) < 0:
        raise ValueError("the evaporator's vapours do not cover the juice heating, or two effects are not enough")
    return {"q_first": q_first, "q_last": q_last, "t_evap": t_evap, "q_flash": q_flash, "q_bleed": q_bleed, "q_vap_cw": q_vap_cw, "q_ferm": q_ferm, "q_inv": q_inv, "q_must": q_must, "q_prod": q_prod, "q_columns": heat_in - q_prod, "q_juice": q_juice}


def lhv_fibre(bag: dict) -> float:
    """kJ/kg of the fibre and organic non-sugars, so that the wet bagasse has SRC-3's heating value."""
    return ((LHV_BAGASSE * total(bag) + bag["H2O"] * LATENT_25 - bag["SUC"] * LHV_SUC - bag["HEX"] * LHV_HEX)
            / (bag["FIB"] + bag["NSO"]))


def main() -> None:
    from CoolProp.CoolProp import PropsSI

    s = material()
    bag = total(s["bagasse"])
    c = cycle(bag)
    d = duties(s, c)
    k = columns(s, c)
    t = CANE / 1000.0
    rho = PropsSI("D", "P", 101325, "T", 293.15, "Ethanol")
    eth = s["product"]["ETOH"]
    litres = eth / rho * 1000.0

    print("material balance, kg/h")
    for name, x in s.items():
        if name != "extents":
            tt = total(x)
            print(f"  {name:13s}{tt:12.1f}  " + " ".join(f"{q} {100 * v / tt:.3g}" for q, v in x.items() if v > 1e-9 * tt) + " wt%")
    trs = s["S1"]["SUC"] * 2 * MW["HEX"] / MW["SUC"] + s["S1"]["HEX"]
    wine = s["wine"]
    print(f"yield: {litres / t:.2f} L of pure ethanol per t cane ({rho:.1f} kg/m3 at 293.15 K), {eth / t:.2f} kg/t; "
          f"{100 * eth / (trs * 2 * MW['ETOH'] / MW['HEX']):.2f} % of the theoretical yield of the cane's {trs / t:.1f} kg/t of reducing sugars")
    print(f"fermentation: {CONV['FERM'] + CONV['GLYC'] / 4:.3f} of the theoretical 0.511 g/g; wine {100 * wine['ETOH'] / total(wine):.2f} wt% ethanol; "
          f"yeast {100 * wine['YST'] / total(wine):.2f} wt% dry, {400 * wine['YST'] / total(wine):.1f} % as wet cells of 25 wt% dry matter; "
          f"cream {100 * s['cream']['YST'] / total(s['cream']):.1f} wt% dry; residual sugar {100 * wine['HEX'] / total(wine):.2f} wt%")
    print(f"acid {ACID * litres / 1000.0:.1f} kg/h H2SO4 needed ({ACID} g/L); vinasse {total(s['vinasse']) / litres:.2f} kg per L of ethanol; "
          f"bagasse {bag / t:.1f} kg/t; filter cake {total(s['cake']) / t:.1f} kg/t")
    print("steam cycle")
    print(f"  fuel {c['fuel']:.0f} kW (LHV), boiler {c['q_boiler']:.0f} kW, live steam {c['live'] / t:.1f} kg/t; extraction 6 bar "
          f"{c['m_mp'] / t:.1f}, 2.5 bar {c['m_lp'] / t:.1f}, condenser {c['m_cond'] / t:.1f}, lost {c['loss'] / t:.1f} kg/t; "
          f"users and losses {100 * (c['m_mp'] + c['m_lp'] + c['loss']) / c['live']:.1f} % of the live steam")
    print(f"  gross {c['gross']:.0f} kW ({c['gross'] / t:.1f} kWh/t), own use {sum(c['use'].values()):.0f} kW, export {c['export']:.0f} kW "
          f"({c['export'] / t:.1f} kWh/t); condenser {c['q_cond']:.0f} kW")
    print(f"  fibre LHV {lhv_fibre(s['bagasse']):.0f} kJ/kg, {lhv_fibre(s['bagasse']) * MW['FIB']:.0f} kJ/kmol; formed water: HHV of the wet bagasse "
          f"{(LHV_BAGASSE * bag + s['stack']['H2O'] * LATENT_25) / bag:.0f} kJ/kg")
    print("  " + ", ".join(f"{n} {v:.0f}" for n, v in c["q"].items()) + " kW")
    print("  " + ", ".join(f"{n} {v:.0f}" for n, v in d.items() if n != "t_evap") + " kW")
    ev = s["evaporated"]["H2O"]
    first = c["q"]["evaporation"] * 3600.0 / LATENT_EVAP
    print(f"checks\n  evaporator: {ev / t:.0f} kg/t evaporated by {STEAM['evaporation'][0]:.0f} kg/t of steam ({ev / first:.2f} effects)")
    print(f"    first-effect vapour {d['q_first']:.0f} kW less the second effect's need {d['q_last'] - d['q_flash']:.0f} kW (last-effect vapour {d['q_last']:.0f}, of it "
          f"{d['q_flash']:.0f} flashed as the must cools to {d['t_evap'] - 273.15:.1f} C) leaves {d['q_bleed']:.0f} kW")
    print(f"    vapour for use {d['q_last'] + d['q_bleed']:.0f} kW = juice heating {d['q_juice']:.0f} + vapour condenser {d['q_vap_cw']:.0f} kW")
    # envelope of mill and juice section, the condensate inside it: steam in = cooling water + what the must, the filter
    # cake and the bagasse carry out above the cane's temperature, less what the cold make-up water takes up
    t_mix = mill_temperature(s)
    cond = s["evaporated"]["H2O"] * CP_JUICE * (T_CLEAR - T_CANE) / 3600.0
    print(f"    mill: condensate at {T_CLEAR - 273.15:.0f} C brings {cond:.0f} kW above the cane's temperature; juice and bagasse leave at {t_mix - 273.15:.1f} C, "
          f"{total(s['juice']) * CP_JUICE * (t_mix - T_CANE) / 3600.0:.0f} kW in the juice and {bag * CP_JUICE * (t_mix - T_CANE) / 3600.0:.0f} kW in the bagasse")
    warm = (total(s["must"]) * (T_MUST - T_CANE) + (total(s["cake"]) - s["cake"]["CAO"]) * (T_CLEAR - T_CANE) + bag * (t_mix - T_CANE)
            + total(s["makeup"]) * (T_CANE - T_MAKEUP)) * CP_JUICE / 3600.0
    q_in = c["q"]["evaporation"] + c["q"]["sterilisation"]
    print(f"    mill and juice section: steam {q_in:.0f} kW = must cooler {d['q_must']:.0f} + vapour condenser {d['q_vap_cw']:.0f} + sensible heat out {warm:.0f} kW, "
          f"residual {q_in - d['q_must'] - d['q_vap_cw'] - warm:.1f} kW")
    print(f"  beer column: feed x {k['x_f']:.4f}, bubble point {k['t_f']:.1f} K, y* {k['y_max']:.3f}, vapour y {k['y_a']:.3f}: least {k['q_a_min']:.0f} kW, "
          f"at the design vapour {k['q_a']:.0f} kW, sourced {c['q']['column_a']:.0f} kW")
    print(f"  rectifier: x_D {k['x_d']:.4f}, least reflux {k['r_min']:.2f} (pinch x {k['x_pinch']:.2f}), least own heat {k['q_b_min']:.0f} kW, sourced "
          f"{c['q']['column_b']:.0f} kW, reflux it gives {k['r']:.2f} ({k['r'] / k['r_min']:.2f} x the least)")
    pe, pw = partial_pressures(k["x_f"], 306.15)
    n_co2 = kmol(s["gas"]["CO2B"], "CO2B")
    dry = 101_325.0 - pe - pw
    print(f"  off-gas saturated at 306.15 K: {n_co2 * pe / dry * MW['ETOH'] / (wine['ETOH'] + s['gas']['ETOH']):.5f} of the ethanol, "
          f"{n_co2 * pw / dry * MW['H2O'] / (wine['H2O'] + s['gas']['H2O']):.5f} of the water; the vent at 305.15 K holds "
          f"{n_co2 * 4760.0 / (101_325 - 4760.0) * MW['H2O'] / (s['gas']['H2O'] + SCRUB_WATER):.4f} of the scrubber's water")
    q = {"Q0": c["fuel"], "Q1": c["q_boiler"], "Q2": c["q"]["evaporation"], "Q3": c["q"]["sterilisation"], "Q4": c["q"]["column_a"], "Q5": c["q"]["column_b"],
         "Q6": c["q"]["dehydration"], "Q7": c["use"]["mill"], "Q8": c["use"]["juice"], "Q9": c["use"]["fermentation"],
         "Q10": c["use"]["distillation"], "Q11": c["use"]["boiler"], "Q12": c["export"], "Q13": d["q_must"], "Q14": d["q_ferm"],
         "Q15": d["q_columns"], "Q16": d["q_prod"], "Q17": c["q_cond"], "Q18": d["q_inv"], "Q19": d["q_vap_cw"]}
    streams = {n: {"duty": round(v, 1)} for n, v in q.items()}
    streams["S1"] = {"flow": CANE}
    air = s["air"]
    mk, ev = total(s["makeup"]), s["evaporated"]["H2O"]
    streams["S4"] = {"temperature": round((mk * T_MAKEUP + ev * T_CLEAR) / (mk + ev), 2)}
    streams["S5"] = streams["S6"] = {"temperature": round(t_mix, 2)}
    streams["S35"] = {"flow": round(total(air), 1), "composition": {"O2": round(air["O2"] / total(air), 6), "N2": round(air["N2"] / total(air), 6)}}
    streams["S7"] = {"flow": round(s["cake"]["CAO"], 1)}
    streams["S23"] = {"flow": round(ACID * litres / 1000.0, 1)}
    streams["S40"] = streams["S41"] = {"flow": round(c["loss"], 1)}
    print("duties, kW: " + ", ".join(f"{n} {v['duty']}" for n, v in streams.items() if "duty" in v))
    out = os.environ.get("BALANCE_OUTPUT")
    if out:
        Path(out).write_text(json.dumps({"contract": "balance-output/1", "script": "scripts/balance.py", "cases": {"design": streams}}, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
