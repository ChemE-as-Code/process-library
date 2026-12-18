"""Heat and material balance of the naphtha steam cracker (concept stage).

Run with `cheme run scripts/balance.py` (needs thermo and CoolProp of cheme-as-code's
interpreter). Reads process/materials.yaml; prints the surrogate naphtha, the lumped cracking
stoichiometry, the converged ethane recycle balance, the duties and the energy indicators, and
writes scratch files to build/. The values are typed into process/flowsheet.yaml as ASSUMED with
this script as their source (DESIGN.md D-006): separators, columns and the recycle loop are
specified splits, not a rigorous simulation (no qualified property package for the cracked gas).

Every design parameter below names its decision in DESIGN.md; sourced numbers name the source
(the source register of DESIGN.md: BREF = EU LVOC BREF 2017, JRC109279; ROT = Tan et al. 2024,
4TU.ResearchData DOI 10.4121/2103f9fb-2030-44a9-96f3-93a46ba2d545, node O1, CC BY 4.0).
"""
import json
import re
from pathlib import Path

import yaml
from CoolProp.CoolProp import PropsSI
from thermo import Chemical

ROOT = Path(__file__).resolve().parents[1]
MAT = yaml.safe_load((ROOT / "process" / "materials.yaml").read_text())
COMP = {c["id"]: c for c in MAT["components"]}
MW = {k: c["molar_mass"] for k, c in COMP.items()}
R = 8.314462618  # kJ/(kmol K)
HOURS = 8000.0   # ROT: the node's flows are kt/a at 8000 h/a (D-002)

# ---------------------------------------------------------------- design parameters
NAPHTHA = 3000.0e6 / HOURS            # kg/h; ROT node O1, FS-NAP 3000 kt/a (D-002)
# ROT node O1, FS-NAP: mass fractions of the pseudo-cuts, grouped by the carbon number of the
# n-paraffin boiling nearest to each cut's normal boiling point (D-003); N-PMC (0.012, not
# characterised) left out and the rest renormalised.
CUTS = {"PC35C": 0.2779, "PC59C": 0.1326, "PC72C": 0.1164, "PC86C": 0.0922, "PC100C": 0.0793,
        "PC114C": 0.0710, "PC128C": 0.0625, "PC141C": 0.0523, "PC156C": 0.0284, "PC170C": 0.0291,
        "PC183C": 0.0298, "PC195C": 0.0163}
CUT_TO_PARAFFIN = {"PC35C": "NC5", "PC59C": "NC6", "PC72C": "NC6", "PC86C": "NC7", "PC100C": "NC7",
                   "PC114C": "NC8", "PC128C": "NC8", "PC141C": "NC9", "PC156C": "NC9",
                   "PC170C": "NC10", "PC183C": "NC10", "PC195C": "NC10"}
AROM_FEED = 0.10                      # wt fraction aromatics (as toluene) in the feed (D-003, ASSUMED)
S_FEED = 0.00018                      # wt fraction sulfur, BREF Table 3.2 naphtha average (D-003)
STEAM_RATIO = 0.50                    # kg/kg; ROT node O1, FS-STEAM 1500 kt/a over FS-NAP 3000 kt/a (D-004)
STEAM_RATIO_C2 = 0.30                 # kg/kg on the ethane recycle coil (D-004, ASSUMED)
COT, P_COIL = 1113.15, 200.0          # coil outlet 840 C, 200 kPa(a) (D-004, ASSUMED)
T_CROSSOVER = 873.15                  # feed and steam entering the radiant coils, 600 C (D-004, ASSUMED)
T_TLE_OUT = 673.15                    # TLE outlet 400 C (D-007, ASSUMED)
T_QO = 473.15                         # quench oil heat recovered down to 200 C (D-007, ASSUMED)
T_PF_OVHD = 378.15                    # primary fractionator overhead 105 C (D-007, ASSUMED)
T_QUENCH, P_QUENCH = 313.15, 150.0    # quench water tower overhead (D-007, ASSUMED)
P_CGC = 3600.0                        # CGC discharge kPa(a) (D-008, ASSUMED)
N_STAGES, ETA_IS = 5, 0.78            # stages, isentropic efficiency (D-008, ASSUMED)
NAOH_KG_H = 17.7878029e6 * 0.499917364 / HOURS   # ROT node O1, PS-NAOH from CL1 (D-009)
NAOH_WT = 0.50                        # wt fraction in the delivered caustic, ROT PS-NAOH (D-009)
C2H4_LOSS_DM = 0.003                  # ethylene to the demethaniser overhead (D-010, ASSUMED)
H2_PURITY = 0.95                      # mol H2 in the hydrogenation gas (D-010, ASSUMED)
H2_EXCESS = 1.5                       # mol H2 fed per mol alkyne (D-011, ASSUMED)
AH_SEL = {"to_C2H4": 0.80, "to_C2H6": 0.20}   # acetylene converter (D-011, ASSUMED)
MAPD_SEL = {"to_C3H6": 0.90, "to_C3H8": 0.10}  # MAPD converter (D-011, ASSUMED)
C2H4_LOSS_VENT = 0.002                # ethylene in the C2 splitter pasteurisation vent (D-010, ASSUMED)
Y_C2H6_PRODUCT = 0.0005               # mol ethane in polymer-grade ethylene (D-002, ASSUMED)
Y_C2H4_BOTTOMS = 0.01                 # mol ethylene in the ethane recycle (D-010, ASSUMED)
Y_C3H8_PRODUCT = 0.005                # mol propane in polymer-grade propylene (D-002, ASSUMED)
Y_C3H6_BOTTOMS = 0.05                 # mol propylene in the propane to fuel (D-010, ASSUMED)
BLOWDOWN = 0.03                       # fraction of process water purged (D-007, ASSUMED)
EXCESS_AIR = 0.15                     # about 3 vol% O2 dry in the flue gas (D-013, ASSUMED)
T_STACK = 393.15                      # stack temperature (D-013, ASSUMED)
CASING_LOSS = 0.015                   # fraction of the fired LHV (D-013, ASSUMED)
SHP_P, SHP_T, BFW_T = 11500e3, 793.15, 388.15   # SHP steam raised (Pa, K), BFW (D-007, ASSUMED)
DS_P, PW_T = 550e3, 363.15            # dilution steam 5.5 bar (ROT FS-STEAM), process water to the DSG (D-007)
CHILL_C3_SHARE = 0.70                 # share of the C2+ condensation at the propylene level (D-014, ASSUMED)
REFR_CARNOT = 0.60                    # refrigeration COP as a fraction of Carnot (D-014, ASSUMED)
T_AMB_COND = 313.15                   # refrigerant condensing against cooling water (D-014, ASSUMED)
REFLUX = {"T401": 0.5, "T501": 1.0, "T502": 4.0, "T601": 1.0, "T602": 15.0, "T603": 1.0}  # D-014, ASSUMED
T_CONDENSER = {"T401": 173.15, "T501": 258.15, "T502": 243.15, "T601": 318.15, "T602": 318.15, "T603": 318.15}

# ---------------------------------------------------------------- furnace yields (sourced)
# BREF LVOC 2017, Table 3.3, 'once-through' yields, wt% of feed. Lumps (D-005): propadiene for
# MAPD, 1-butene for the butylenes, isoprene for the C5/C6 non-aromatics, methylcyclohexane for
# the C7+ non-aromatics, naphthalene for the cut boiling below 430 C, chrysene for the cut above.
# The aromatics (10.5 wt%) are split into benzene, toluene and C8 aromatics (as p-xylene) in the
# proportions node O1 of ROT makes them itself (D-005: outputs PS-BZ, FS-C7+, PS-C9+, PS-NA,
# WS-EFF, WS-WW2 less the imports FS-PYGAS and FS-REFOR).
AROM_SPLIT = {"C6H6": 233.65, "C7H8": 99.41, "C8H10": 90.47}   # kt/a, derived from ROT (D-005)
_a = sum(AROM_SPLIT.values())
YIELD_NAPHTHA = {"H2": 0.8, "CH4": 13.5, "C2H2": 0.7, "C2H4": 28.4, "C2H6": 3.9, "C3H4": 0.4,
                 "C3H6": 16.5, "C3H8": 0.5, "C4H6": 4.9, "C4H8": 5.2, "C4H10": 1.0, "C5H8": 3.9,
                 "MCH": 1.2, **{k: 10.5 * v / _a for k, v in AROM_SPLIT.items()},
                 "C10H8": 5.2, "C18H12": 3.4}
YIELD_ETHANE = {"H2": 4.3, "CH4": 4.2, "C2H2": 0.4, "C2H4": 56.0, "C2H6": 30.0, "C3H4": 0.1,
                "C3H6": 1.0, "C3H8": 0.2, "C4H6": 1.6, "C4H8": 0.2, "C4H10": 0.2, "C5H8": 1.8}


def atoms(k):
    out = {}
    for e, n in re.findall(r"([A-Z][a-z]?)(\d*)", COMP[k]["formula"]):
        out[e] = out.get(e, 0) + (int(n) if n else 1)
    return out


# ---------------------------------------------------------------- surrogate naphtha (D-003)
def surrogate():
    """Feed mass fractions: paraffins by carbon number from the ROT cuts, aromatics as toluene
    (AROM_FEED), naphthenes as methylcyclohexane with their share chosen so that the feed's H/C
    atom ratio equals that of the BREF light-naphtha slate (the lumped reaction then closes).

    The light-naphtha slate stands in for this full-range feed (ASSUMED, D-005), so the feed is
    fitted to the yields: the surrogate has 84.9 wt% C and 15.1 wt% H, while ROT's FS-NAP states
    83.9 wt% C (about 16 wt% H), D-003 and D-021."""
    par = {}
    tot = sum(CUTS.values())
    for cut, w in CUTS.items():
        p = CUT_TO_PARAFFIN[cut]
        par[p] = par.get(p, 0.0) + w / tot

    def hc(mass):
        c = sum(m / MW[k] * atoms(k).get("C", 0) for k, m in mass.items())
        h = sum(m / MW[k] * atoms(k).get("H", 0) for k, m in mass.items())
        return h / c

    target = hc(YIELD_NAPHTHA)
    lo, hi = 0.0, 0.8
    for _ in range(200):
        n = 0.5 * (lo + hi)
        feed = {**{k: (1 - AROM_FEED - n) * v for k, v in par.items()}, "MCH": n, "C7H8": AROM_FEED}
        lo, hi = (n, hi) if hc(feed) > target else (lo, n)
    return feed, target


FEED_W, HC_SLATE = surrogate()


def feed_moles():
    """Fresh naphtha, kmol/h: the hydrocarbon surrogate plus its sulfur as methanethiol."""
    hc_mass = NAPHTHA * (1 - S_FEED * MW["CH3SH"] / 32.06)
    s = {k: hc_mass * w / MW[k] for k, w in FEED_W.items()}
    s["CH3SH"] = NAPHTHA * S_FEED / 32.06
    return s


# lumped cracking reaction NCRK: the hydrocarbon lumps in the feed's molar proportions -> the slate
def cracking_stoichiometry(feed):
    hc_feed = {k: v for k, v in feed.items() if k != "CH3SH"}
    key = "NC6"
    nu = {k: -v / hc_feed[key] for k, v in hc_feed.items()}       # per kmol of key
    m_feed = sum(-n * MW[k] for k, n in nu.items())                  # kg per kmol of key
    prod = {k: m_feed * y / 100.0 / MW[k] for k, y in YIELD_NAPHTHA.items()}
    c_in = sum(-n * atoms(k).get("C", 0) for k, n in nu.items())
    c_out = sum(n * atoms(k).get("C", 0) for k, n in prod.items())
    prod = {k: v * c_in / c_out for k, v in prod.items()}            # exact carbon closure
    for k, v in prod.items():
        nu[k] = nu.get(k, 0.0) + v
    return nu


FEED0 = feed_moles()
NU_NCRK = cracking_stoichiometry(FEED0)

RXN = {
    "NCRK": NU_NCRK,
    "THIOL_HDS": {"CH3SH": -1, "H2": -1, "CH4": 1, "H2S": 1},
    "C2H6_DH":   {"C2H6": -1, "C2H4": 1, "H2": 1},
    "C2H6_C2H2": {"C2H6": -1, "C2H2": 1, "H2": 2},
    "C2H6_HGL":  {"C2H6": -1, "H2": -1, "CH4": 2},
    "C2H6_C3H4": {"C2H6": -3, "C3H4": 2, "H2": 5},
    "C2H6_C3H6": {"C2H6": -3, "C3H6": 2, "H2": 3},
    "C2H6_C3H8": {"C2H6": -3, "C3H8": 2, "H2": 1},
    "C2H6_C4H6": {"C2H6": -2, "C4H6": 1, "H2": 3},
    "C2H6_C4H8": {"C2H6": -2, "C4H8": 1, "H2": 2},
    "C2H6_C4H10": {"C2H6": -2, "C4H10": 1, "H2": 1},
    "C2H6_C5H8": {"C2H6": -5, "C5H8": 2, "H2": 7},
    "AH_C2H4":   {"C2H2": -1, "H2": -1, "C2H4": 1},
    "AH_C2H6":   {"C2H2": -1, "H2": -2, "C2H6": 1},
    "MAPD_C3H6": {"C3H4": -1, "H2": -1, "C3H6": 1},
    "MAPD_C3H8": {"C3H4": -1, "H2": -2, "C3H8": 1},
    "CAUSTIC":   {"H2S": -1, "NAOH": -2, "NA2S": 1, "H2O": 2},
    "COMB_H2":   {"H2": -1, "O2": -0.5, "H2O": 1},
    "COMB_CH4":  {"CH4": -1, "O2": -2, "H2O": 2, "CO2": 1},
    "COMB_C2H4": {"C2H4": -1, "O2": -3, "H2O": 2, "CO2": 2},
    "COMB_C2H6": {"C2H6": -1, "O2": -3.5, "H2O": 3, "CO2": 2},
    "COMB_C3H6": {"C3H6": -1, "O2": -4.5, "H2O": 3, "CO2": 3},
    "COMB_C3H8": {"C3H8": -1, "O2": -5, "H2O": 4, "CO2": 3},
}
KEY = {"NCRK": "NC8", "THIOL_HDS": "CH3SH", "CAUSTIC": "H2S"}
for _r, _s in RXN.items():
    if _r not in KEY:
        KEY[_r] = next(k for k, v in _s.items() if v < 0 and k not in ("H2", "O2")) if _r != "COMB_H2" else "H2"


def ethane_conversions():
    """Conversions (fraction of inlet C2H6) that reproduce the Table 3.3 ethane column."""
    n0 = 100.0 / MW["C2H6"]
    prod = {"C2H6_DH": "C2H4", "C2H6_C2H2": "C2H2", "C2H6_HGL": "CH4", "C2H6_C3H4": "C3H4",
            "C2H6_C3H6": "C3H6", "C2H6_C3H8": "C3H8", "C2H6_C4H6": "C4H6", "C2H6_C4H8": "C4H8",
            "C2H6_C4H10": "C4H10", "C2H6_C5H8": "C5H8"}
    x = {}
    for r, p in prod.items():
        xi = YIELD_ETHANE[p] / MW[p] / RXN[r][p]
        x[r] = -RXN[r]["C2H6"] * xi / n0
    return x


X_ETHANE = ethane_conversions()
X_NAPHTHA = {"NCRK": 1.0, "THIOL_HDS": 1.0}
X_AH = {"AH_C2H4": AH_SEL["to_C2H4"], "AH_C2H6": AH_SEL["to_C2H6"]}
X_MAPD = {"MAPD_C3H6": MAPD_SEL["to_C3H6"], "MAPD_C3H8": MAPD_SEL["to_C3H8"]}
X_COMB = {r: 1.0 for r in RXN if r.startswith("COMB_")}


# ---------------------------------------------------------------- helpers
def add(*ss):
    out = {}
    for s in ss:
        for k, v in s.items():
            out[k] = out.get(k, 0.0) + v
    return {k: v for k, v in out.items() if abs(v) > 1e-12}


def scale(s, f):
    return {k: v * f for k, v in s.items()}


def total(s):
    return sum(s.values())


def mass(s):
    return sum(v * MW[k] for k, v in s.items())


def react(inlet, conv):
    """Conversion reactor: each reaction converts its fraction of the key's inlet flow."""
    out = dict(inlet)
    for r, x in conv.items():
        key = KEY[r]
        xi = x * inlet.get(key, 0.0) / -RXN[r][key]
        for k, nu in RXN[r].items():
            out[k] = out.get(k, 0.0) + nu * xi
    for k, v in out.items():
        assert v > -1e-6, (k, v, conv)
    return {k: max(v, 0.0) for k, v in out.items() if v > 1e-9}


def h_ig(k, T):
    """Ideal-gas molar enthalpy incl. formation, kJ/kmol."""
    ig = COMP[k]["ideal_gas"]
    a = ig["cp_R"]
    t0 = 298.15
    integ = sum(a[i] / (i + 1) * (T ** (i + 1) - t0 ** (i + 1)) for i in range(len(a)))
    return ig["dHf_298"] + R * integ


def H(s, T):
    return sum(v * h_ig(k, T) for k, v in s.items())  # kJ/h


def cp_mix(s, T):
    n = total(s)
    cp = 0.0
    for k, v in s.items():
        a = COMP[k]["ideal_gas"]["cp_R"]
        cp += v * R * sum(a[i] * T ** i for i in range(len(a)))
    return cp / n


def hvap(k, T):
    """Enthalpy of vaporisation, kJ/kmol, thermo 0.6.1 (THERMO in DESIGN.md)."""
    return Chemical(COMP[k]["cas"], T=T).Hvapm  # J/mol = kJ/kmol


def lhv(k):
    """Lower heating value, kJ/kmol, from the formation enthalpies (water as vapour)."""
    r = next((r for r in X_COMB if KEY[r] == k), None)
    if r is None:
        return 0.0
    return -sum(nu * COMP[c]["ideal_gas"]["dHf_298"] for c, nu in RXN[r].items())


def psat_w(T):
    return PropsSI("P", "T", T, "Q", 0, "Water") / 1000.0  # kPa


def pick(s, keys):
    return {k: v for k, v in s.items() if k in keys}


def drop(s, keys):
    return {k: v for k, v in s.items() if k not in keys}


def t_mix(s, h, lo=250.0, hi=900.0):
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if H(s, mid) < h else (lo, mid)
    return mid


C2 = {"C2H2", "C2H4", "C2H6"}
C3 = {"C3H4", "C3H6", "C3H8"}
C4 = {"C4H6", "C4H8", "C4H10"}
PFO = {"C10H8", "C18H12"}                   # pyrolysis fuel oil lumps (D-005)
HEAVY_GASOLINE = {"MCH", "C7H8", "C8H10"}   # condensed in the quench water tower (D-007)


# ---------------------------------------------------------------- balance
def solve(rec2):
    st = {}
    st["S101"] = dict(FEED0)
    st["S102"] = rec2
    st["S104"] = {"H2O": STEAM_RATIO * NAPHTHA / MW["H2O"]}
    st["S105"] = add(st["S101"], st["S104"])
    st["S106"] = react(st["S105"], X_NAPHTHA)
    st["S108"] = {"H2O": STEAM_RATIO_C2 * mass(rec2) / MW["H2O"]}
    st["S109"] = add(rec2, st["S108"])
    st["S110"] = react(st["S109"], X_ETHANE)
    st["S107"] = add(st["S106"], st["S110"])
    st["S111"] = dict(st["S107"])
    # primary fractionator: the fuel oil lumps leave as bottoms (sharp split, D-007)
    st["S206"] = pick(st["S111"], PFO)
    st["S112"] = drop(st["S111"], PFO)
    # quench water tower: heavy gasoline and water condense; gas water-saturated at 40 C
    gas = st["S112"]
    st["S205"] = pick(gas, HEAVY_GASOLINE)
    dry = drop(gas, HEAVY_GASOLINE | {"H2O"})
    yw = psat_w(T_QUENCH) / P_QUENCH
    w_gas = yw / (1 - yw) * total(dry)
    st["S201"] = add(dry, {"H2O": w_gas})
    st["S202"] = {"H2O": gas["H2O"] - w_gas}
    r = (P_CGC / P_QUENCH) ** (1.0 / N_STAGES)
    p3 = P_QUENCH * r ** 3
    st["S301"] = dict(st["S201"])
    yw3 = psat_w(T_QUENCH) / p3
    w3 = yw3 / (1 - yw3) * total(dry)
    st["S302"] = {"H2O": st["S201"]["H2O"] - w3}
    st["S303"] = add(dry, {"H2O": w3})
    # caustic tower: H2S + 2 NaOH -> Na2S + 2 H2O; the caustic dose is ROT's (D-009)
    h2s = st["S303"].get("H2S", 0.0)
    naoh = NAOH_KG_H / MW["NAOH"]
    water_c = NAOH_KG_H * (1 - NAOH_WT) / NAOH_WT / MW["H2O"]
    st["S304"] = {"NAOH": naoh, "H2O": water_c}
    st["S305"] = {"NAOH": naoh - 2 * h2s, "NA2S": h2s, "H2O": water_c + 2 * h2s}
    st["S306"] = drop(st["S303"], {"H2S"})
    st["S307"] = dict(st["S306"])
    yw5 = psat_w(T_QUENCH) / P_CGC
    dry2 = drop(st["S306"], {"H2O"})
    w5 = yw5 / (1 - yw5) * total(dry2)
    st["S308"] = {"H2O": st["S306"]["H2O"] - w5}
    st["S309"] = add(dry2, {"H2O": w5})
    st["S310"] = {"H2O": w5}
    st["S311"] = dry2
    # demethaniser: H2, CH4 and an ethylene loss overhead
    d = st["S311"]
    ovhd = add(pick(d, {"H2", "CH4"}), {"C2H4": C2H4_LOSS_DM * d["C2H4"]})
    st["S401"] = ovhd
    st["S402"] = add(drop(d, {"H2", "CH4"}), {"C2H4": -C2H4_LOSS_DM * d["C2H4"]})
    # deethaniser, depropaniser: sharp splits (D-010)
    st["S501"] = pick(st["S402"], C2)
    st["S502"] = drop(st["S402"], C2)
    st["S601"] = pick(st["S502"], C3)
    st["S602"] = drop(st["S502"], C3)
    # hydrogenation gas from the cold box (D-010, D-011)
    h2a = H2_EXCESS * st["S501"].get("C2H2", 0.0)
    h2m = H2_EXCESS * st["S601"].get("C3H4", 0.0)
    ch4f = (1 - H2_PURITY) / H2_PURITY
    st["S403"] = {"H2": h2a, "CH4": h2a * ch4f}
    st["S404"] = {"H2": h2m, "CH4": h2m * ch4f}
    st["S405"] = add(ovhd, scale(st["S403"], -1), scale(st["S404"], -1))
    # acetylene converter and C2 splitter
    st["S503"] = react(add(st["S501"], st["S403"]), X_AH)
    f = st["S503"]
    vent_e = C2H4_LOSS_VENT * f["C2H4"]
    st["S504"] = add(pick(f, {"H2", "CH4"}), {"C2H4": vent_e})
    e_avail = f["C2H4"] - vent_e
    a_tot = f["C2H6"]
    ya, yb = Y_C2H6_PRODUCT / (1 - Y_C2H6_PRODUCT), Y_C2H4_BOTTOMS / (1 - Y_C2H4_BOTTOMS)
    pe = (e_avail - yb * a_tot) / (1 - yb * ya)
    st["S505"] = {"C2H4": pe, "C2H6": ya * pe}
    st["S102_new"] = {"C2H6": a_tot - ya * pe, "C2H4": e_avail - pe}
    # MAPD converter and C3 splitter; the propane leaves to the fuel header (D-010)
    st["S603"] = react(add(st["S601"], st["S404"]), X_MAPD)
    g = st["S603"]
    st["S604"] = pick(g, {"H2", "CH4"})
    ya3, yb3 = Y_C3H8_PRODUCT / (1 - Y_C3H8_PRODUCT), Y_C3H6_BOTTOMS / (1 - Y_C3H6_BOTTOMS)
    pp = (g["C3H6"] - yb3 * g["C3H8"]) / (1 - yb3 * ya3)
    st["S605"] = {"C3H6": pp, "C3H8": ya3 * pp}
    st["S609"] = {"C3H8": g["C3H8"] - ya3 * pp, "C3H6": g["C3H6"] - pp}
    # debutaniser: crude C4 overhead, C5/C6 bottoms; pyrolysis gasoline = bottoms + heavy gasoline
    st["S606"] = pick(st["S602"], C4)
    st["S607"] = drop(st["S602"], C4)
    st["S608"] = add(st["S607"], st["S205"])
    # process water and dilution steam generation
    pw = add(st["S202"], st["S302"], st["S308"], st["S310"])["H2O"]
    st["S204"] = {"H2O": BLOWDOWN * pw}
    st["S203"] = {"H2O": st["S104"]["H2O"] + st["S108"]["H2O"] - (1 - BLOWDOWN) * pw}
    return st, r


def converge():
    rec2 = {"C2H6": 1000.0}
    for _ in range(300):
        st, r = solve(rec2)
        err = abs(total(st["S102_new"]) - total(rec2)) / total(rec2)
        rec2 = st["S102_new"]
        if err < 1e-12:
            break
    st, r = solve(rec2)
    return st, r


def naphtha_liquid_enthalpy(s, T):
    """Liquid feed: ideal-gas enthalpy less the enthalpy of vaporisation (THERMO), kJ/h."""
    return H(s, T) - sum(v * hvap(k, T) for k, v in s.items())


def fuel_and_firing(st):
    """Firebox: the own fuel gas is burnt; what the coils and casing do not take raises steam."""
    tsat_ds = PropsSI("T", "P", DS_P, "Q", 1, "Water")
    h_in = naphtha_liquid_enthalpy(st["S101"], 313.15) + H(st["S104"], tsat_ds)
    q_coil = H(st["S106"], COT) - h_in                           # kJ/h, convection preheat incl.
    h_in2 = H(st["S102"], 313.15) + H(st["S108"], tsat_ds)
    q_coil2 = H(st["S110"], COT) - h_in2
    t109 = t_mix(st["S109"], h_in2)
    q_tle = H(st["S107"], COT) - H(st["S107"], T_TLE_OUT)
    hs = PropsSI("H", "P", SHP_P, "T", SHP_T, "Water")
    hb = PropsSI("H", "P", SHP_P, "T", BFW_T, "Water")
    fuel = add(st["S405"], st["S504"], st["S604"], st["S609"])
    o2 = sum(-RXN[r]["O2"] * fuel.get(KEY[r], 0.0) for r in X_COMB)
    air = scale({"N2": 0.79 / 0.21, "O2": 1.0}, o2 * (1 + EXCESS_AIR))
    flue = react(add(fuel, air), X_COMB)
    fired = sum(v * lhv(k) for k, v in fuel.items())
    q_model = H(fuel, 313.15) + H(air, 298.15) - H(flue, T_STACK)   # the firebox's heat release
    q_loss = CASING_LOSS * fired
    q_conv = q_model - q_loss - q_coil - q_coil2                    # to SHP steam (core writes it)
    m_shp = (q_tle + q_conv) / ((hs - hb) / 1000.0)
    return dict(fuel=fuel, air=air, flue=flue, fired=fired, q_coil=q_coil, q_coil2=q_coil2,
                q_tle=q_tle, q_conv=q_conv, q_loss=q_loss, m_shp=m_shp, t109=t109,
                dh_shp=(hs - hb) / 1000.0)


def duties(st, r, fb):
    kw = 1 / 3600.0
    q = {}
    q["Q101"] = fb["q_coil"] * kw
    q["Q104"] = fb["q_coil2"] * kw
    q["Q102"] = fb["q_conv"] * kw          # written by cheme from H102's model (D-019)
    q["Q105"] = fb["q_loss"] * kw
    q["Q103"] = fb["q_tle"] * kw
    # primary fractionator: quench oil takes the cracked gas from the TLE outlet to T_QO and the
    # fuel oil's condensation (to the DSG), then cooling to the overhead temperature (to CW)
    pfo = st["S206"]
    q_pfo = sum(v * hvap(k, 473.15) for k, v in pfo.items())
    q["Q206"] = (H(st["S111"], T_TLE_OUT) - H(st["S111"], T_QO) + q_pfo) * kw
    q["Q207"] = (H(st["S112"], T_QO) - H(st["S112"], T_PF_OVHD)) * kw
    # quench water tower: cooling to 40 C, condensation of the steam and the heavy gasoline
    cond = st["S202"]["H2O"]
    hg = st["S205"]
    q["Q201"] = (H(st["S112"], T_PF_OVHD) - H(st["S112"], T_QUENCH) + cond * hvap("H2O", T_QUENCH)
                 + sum(v * hvap(k, T_QUENCH) for k, v in hg.items())) * kw
    # DSG: process water 90 C and BFW to saturated steam at 5.5 bar; quench oil first, MP steam
    # for the rest
    hsat = PropsSI("H", "P", DS_P, "Q", 1, "Water")
    pw = (1 - BLOWDOWN) * add(st["S202"], st["S302"], st["S308"], st["S310"])["H2O"] * MW["H2O"]
    need = (pw * (hsat - PropsSI("H", "P", DS_P, "T", PW_T, "Water"))
            + st["S203"]["H2O"] * MW["H2O"] * (hsat - PropsSI("H", "P", DS_P, "T", BFW_T, "Water"))) / 1000.0 * kw
    q["DSG_need"] = need
    q["Q210"] = need - q["Q206"]

    def comp_power(s, n_st):
        n = total(s)
        cp = cp_mix(s, 350.0)
        k_exp = R / cp
        return n_st * n * cp * T_QUENCH * (r ** k_exp - 1) / ETA_IS * kw

    q["Q301"] = comp_power(st["S201"], 3)
    q["Q302"] = q["Q301"] + st["S302"]["H2O"] * hvap("H2O", T_QUENCH) * kw
    q["Q303"] = comp_power(st["S306"], 2)
    q["Q304"] = q["Q303"] + st["S308"]["H2O"] * hvap("H2O", T_QUENCH) * kw
    c2p = drop(st["S311"], {"H2", "CH4"})
    latent = sum(v * hvap(k, 200.0) for k, v in c2p.items())
    q_c3 = (H(c2p, T_QUENCH) - H(c2p, 238.15)) + CHILL_C3_SHARE * latent
    q_c2 = (H(c2p, 238.15) - H(c2p, 173.15)) + (1 - CHILL_C3_SHARE) * latent
    q_dm_cond = REFLUX["T401"] * st["S401"]["CH4"] * hvap("CH4", 140.0)
    q["Q401"] = (q_c3 + q_c2 + q_dm_cond) * kw
    q["Q401_ethylene_level"] = (q_c2 + q_dm_cond) * kw

    def column(top, key, tag):
        n = total(top)
        return (REFLUX[tag] + 1) * n * hvap(key, T_CONDENSER[tag]) * kw

    q["Q501"] = column(st["S501"], "C2H6", "T501")
    q["Q502"] = q["Q501"]
    # the C2 splitter's and the demethaniser's reboilers (equal to their condensers, about 54.8 and
    # 3.2 MW, sub-ambient) are not modelled: on a cracker they condense propylene refrigerant or
    # chill the feed, which would lower Q403 and Q402; both stay upper estimates (D-014)
    q["Q503"] = column(st["S505"], "C2H4", "T502")
    q["Q601"] = column(st["S601"], "C3H6", "T601")
    q["Q602"] = q["Q601"]
    q["Q603"] = column(st["S605"], "C3H6", "T602")
    q["Q604"] = q["Q603"]
    q["Q605"] = column(st["S606"], "C4H6", "T603")
    q["Q606"] = q["Q605"]

    def cop(tc):
        return REFR_CARNOT * tc / (T_AMB_COND - tc)

    q["Q402"] = (q["Q401_ethylene_level"] / cop(168.15) + (q["Q401"] - q["Q401_ethylene_level"]) / cop(233.15)
                 + q["Q501"] / cop(T_CONDENSER["T501"] - 5) + q["Q503"] / cop(T_CONDENSER["T502"] - 5))
    q["Q403"] = q["Q401"] + q["Q501"] + q["Q503"] + q["Q402"]
    q["HPS_kg_h"] = fb["m_shp"]
    return q


def element_count(s, el):
    return sum(v * atoms(k).get(el, 0) for k, v in s.items())


def main():
    st, r = converge()
    fb = fuel_and_firing(st)
    q = duties(st, r, fb)
    st["S802"], st["S803"], st["S804"] = fb["fuel"], fb["air"], fb["flue"]
    out = {}
    for sid, s in sorted(st.items()):
        if sid.endswith("_new"):
            continue
        n = total(s)
        out[sid] = {"kmol_h": n, "kg_h": mass(s), "y": {k: v / n for k, v in s.items()}}
    print("surrogate naphtha, wt fractions (D-003):")
    for k, v in FEED_W.items():
        print(f"  {k}: {v:.6f}")
    print(f"slate H/C atom ratio {HC_SLATE:.6f}; feed H wt% "
          f"{100 * sum(FEED_W[k] / MW[k] * atoms(k)['H'] * 1.00794 for k in FEED_W):.3f}")
    print("NCRK stoichiometry (per kmol NC6):")
    for k, v in NU_NCRK.items():
        print(f"  {k}: {v:.10g}")
    el = {}
    for e in ("C", "H"):
        el[e] = sum(v * atoms(k).get(e, 0) for k, v in NU_NCRK.items())
    print(f"NCRK element residuals C {el['C']:.2e} H {el['H']:.2e}; mass residual "
          f"{sum(v * MW[k] for k, v in NU_NCRK.items()):.3e} kg/kmol")
    dh = sum(v * COMP[k]["ideal_gas"]["dHf_298"] for k, v in NU_NCRK.items())
    print(f"NCRK heat of reaction {dh:.1f} kJ/kmol NC6 = "
          f"{dh / sum(-v * MW[k] for k, v in NU_NCRK.items() if v < 0 and k not in ('C7H8', 'MCH')):.1f} kJ/kg")
    print("ethane coil conversions (fraction of inlet C2H6):")
    for k, v in X_ETHANE.items():
        print(f"  {k}: {v:.6f}")
    print(f"total ethane conversion {sum(X_ETHANE.values()):.4f}")
    print(f"stage pressure ratio {r:.4f}; stage 3 discharge {P_QUENCH * r ** 3:.1f} kPa(a)")
    print(f"S109 mixing temperature {fb['t109']:.2f} K")
    for sid in sorted(out):
        o = out[sid]
        ys = ", ".join(f"{k}: {v:.6g}" for k, v in sorted(o["y"].items(), key=lambda kv: -kv[1]))
        print(f"{sid}: {o['kg_h']:.1f} kg/h  {o['kmol_h']:.2f} kmol/h  {{{ys}}}")
    eth = mass(st["S505"]) / 1000.0
    hvc = (mass(st["S505"]) + mass(st["S605"]) + mass(pick(st["S606"], {"C4H6"}))
           + mass(pick(st["S608"], {"C6H6", "C7H8", "C8H10"}))) / 1000.0
    print(f"ethylene {eth:.3f} t/h = {eth * HOURS / 1000:.1f} kt/a; yield {eth / NAPHTHA * 1e5:.2f} wt% of naphtha")
    print(f"propylene {mass(st['S605']) / 1000:.3f} t/h ({mass(st['S605']) / NAPHTHA * 100:.2f} wt%)")
    # the BREF's HVC (LVOC 2017 section 3.3.4) also counts the butylenes (and a small amount of
    # C5+, left out here): D-018
    hvc_bref = hvc + mass(pick(st["S606"], {"C4H8"})) / 1000.0
    print(f"HVC (ethylene, propylene, butadiene, BTX) {hvc:.2f} t/h; with the butylenes "
          f"(BREF definition) {hvc_bref:.2f} t/h")
    print(f"fired duty (LHV) {fb['fired'] / 3.6e6:.2f} MW; coils {fb['q_coil'] / 3.6e6:.2f} + "
          f"{fb['q_coil2'] / 3.6e6:.2f} MW; TLE {fb['q_tle'] / 3.6e6:.2f} MW; convection to SHP "
          f"{fb['q_conv'] / 3.6e6:.2f} MW; SHP steam {fb['m_shp'] / 1000:.2f} t/h")
    print(f"fired GJ/t ethylene {fb['fired'] / 1e6 / eth:.2f}; per t HVC {fb['fired'] / 1e6 / hvc:.2f}"
          f" (BREF definition {fb['fired'] / 1e6 / hvc_bref:.2f})")
    for k in sorted(q):
        print(f"  {k}: {q[k]:.1f}")
    pw = q["Q301"] + q["Q303"] + q["Q402"]
    print(f"shaft power {pw / 1000:.2f} MW = {pw * 3.6 / 1000 / eth:.3f} GJ/t ethylene (cracked gas "
          f"compressor {(q['Q301'] + q['Q303']) * 3.6 / 1000 / eth:.3f}, refrigeration "
          f"{q['Q402'] * 3.6 / 1000 / eth:.3f})")
    co2 = st["S804"].get("CO2", 0) * MW["CO2"]
    print(f"flue CO2 {co2 / 1000:.2f} t/h = {co2 / 1000 / eth:.3f} t/t ethylene = "
          f"{co2 / 1000 * HOURS / 1000:.0f} kt/a")
    fl = st["S804"]
    dry = total(fl) - fl.get("H2O", 0)
    print(f"flue O2 dry {fl.get('O2', 0) / dry * 100:.2f} vol%; flue {mass(fl) / 1000:.1f} t/h")
    feeds = ["S101", "S203", "S304", "S803"]
    prods = ["S505", "S605", "S606", "S608", "S206", "S204", "S305", "S804"]
    for e in ["C", "H", "O", "N", "Na", "S"]:
        i = sum(element_count(st[s], e) for s in feeds)
        o = sum(element_count(st[s], e) for s in prods)
        print(f"element {e}: in {i:.4f} out {o:.4f} kmol/h")
    mi = sum(mass(st[s]) for s in feeds)
    mo = sum(mass(st[s]) for s in prods)
    print(f"mass in {mi:.1f} out {mo:.1f} kg/h")
    Path(ROOT / "build").mkdir(exist_ok=True)
    flowsheet = {sid: {"flow": {"value": o["kg_h"], "basis": "mass"},
                       "composition": {"values": o["y"], "basis": "mole_fraction"}}
                 for sid, o in out.items()}
    # Q102 is written by cheme (H102's conversion-step duty less Q101, Q104, Q105, D-019)
    for k, v in q.items():
        if k in ("Q102", "HPS_kg_h", "DSG_need", "Q401_ethylene_level"):
            continue
        flowsheet.setdefault(k, {})["duty"] = v
    write_balance_output({"design": flowsheet})
    (ROOT / "build" / "balance.json").write_text(json.dumps({
        "streams": out, "duties_kW": q, "ethane_conversions": X_ETHANE, "ncrk": NU_NCRK,
        "feed_w": FEED_W, "fired_kW": fb["fired"] / 3600, "t109": fb["t109"]}, indent=1))


def write_balance_output(cases):
    """With BALANCE_OUTPUT set, write the values the flowsheet cites from this script as JSON.

    The process library's balance-output contract (docs/adr/0027 of the library): case ->
    stream id -> quantity, in the flowsheet's units and basis. The library's
    scripts/check_balance_scripts.py re-runs this script and compares them with
    process/flowsheet.yaml.
    """
    import os

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": cases}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
