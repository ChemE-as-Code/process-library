"""Batch arithmetic of cyanocobalamin-1 (library ADR 0027): every figure the flowsheet cites
from a script is computed here, per batch of one 105 m3 fed-batch fermentation, and turned into
kg/h of the year average by (batches per year / operating hours). Read DESIGN.md for the
decisions D-NNN named in the comments and for what is ASSUMED.

Run: python scripts/b12_calc.py  (prints the numbers); scripts/b12_build.py writes the process
files from them. Needs numpy (the 4x4 element balances, as core's fermenter module does)."""
from __future__ import annotations

import math
import os
import re

import numpy as np

AW = {"H": 1.008, "C": 12.011, "N": 14.007, "O": 15.999, "Na": 22.990, "P": 30.974,
      "S": 32.06, "Cl": 35.45, "Co": 58.933}  # IUPAC 2021 abridged standard atomic weights


def atoms(formula: str) -> dict[str, float]:
    out: dict[str, float] = {}
    for el, n in re.findall(r"([A-Z][a-z]?)(\d*\.?\d*)", formula):
        out[el] = out.get(el, 0.0) + (float(n) if n else 1.0)
    return out


def mm(formula: str) -> float:
    return sum(AW[e] * n for e, n in atoms(formula).items())


# component id -> formula (None: a lump or spectator without one)
F = {
    "H2O": "H2O", "O2": "O2", "N2": "N2", "CO2": "CO2", "CH4": "CH4", "NH3": "H3N",
    "SUC": "C12H22O11", "BET": "C5H11NO2", "DMBI": "C9H10N2", "COCL": "Cl2CoH12O6",
    "DAP": "H9N2O4P", "NH4CL": "H4NCl", "X": "CH1.8O0.5N0.2",
    "H2SO4": "H2O4S", "NA2SO4": "Na2O4S", "HOCBL": "C62H89CoN13O15P", "B12": "C63H88CoN14O14P", "NACN": "CNNa", "NAOH": "HNaO",
    "NACNO": "CNNaO", "H2O2": "H2O2", "ACE": "C3H6O",
}
LUMPS = {  # ultimate analyses of the ash-free organic dry matter, ASSUMED (D-005)
    "NSM": {"C": 0.40, "H": 0.065, "O": 0.43, "N": 0.105},   # molasses non-sugar organics
    "CSLO": {"C": 0.45, "H": 0.07, "O": 0.40, "N": 0.08},    # corn steep liquor organics
}
for k, fr in LUMPS.items():  # per C-mol formula
    c = fr["C"] / AW["C"]
    F[k] = "C" + "".join(f"{e}{fr[e] / AW[e] / c:.3f}" for e in ("H", "O", "N"))
M = {k: mm(v) for k, v in F.items() if v}
M["NSM"] = mm(F["NSM"])   # per C-mol of the 3-decimal formula, so that reactions conserve mass
M["CSLO"] = mm(F["CSLO"])
M["ASH"] = 100.0  # mineral spectator lump, no formula


def solve_reaction(known: dict[str, float], unknown_in: list[str], unknown_out: list[str],
                   elements=("C", "H", "O", "N")) -> dict[str, float]:
    """Coefficients (kmol) of the unknown species so that the elements close. known: signed
    amounts (reactants negative)."""
    cols = [unknown_out_s for unknown_out_s in unknown_in + unknown_out]
    A = np.zeros((len(elements), len(cols)))
    b = np.zeros(len(elements))
    for i, e in enumerate(elements):
        b[i] = -sum(n * atoms(F[s]).get(e, 0.0) for s, n in known.items())
        for j, s in enumerate(cols):
            sign = -1.0 if s in unknown_in else 1.0
            A[i, j] = sign * atoms(F[s]).get(e, 0.0)
    x = np.linalg.solve(A, b)
    # signed: reactants negative, products positive
    return {s: (-float(v) if s in unknown_in else float(v)) for s, v in zip(cols, x)}


# ---- design basis (D-002, D-003) ------------------------------------------------------------
HOURS = 8400.0                 # operating hours per year (ASSUMED 350 d)
N_FERM = 16                    # production fermenters of 120 m3 (the design basis, issue #1406)
T_FERM = 190.0                 # h of fed batch (CN102453740B examples 177-185 h, rounded up, ASSUMED)
T_CYCLE = 214.0                # h occupancy: SIP and charge 9.5, inoculation 1.5, fed batch 190, harvest 6, CIP 7 (D-003)
BATCHES = N_FERM * HOURS / T_CYCLE
F_YEAR = BATCHES / HOURS       # kg/h of flows = kg per batch x F_YEAR
V0, VF, V_SEED = 70.0, 105.0, 10.0
T_SEED2 = 71.0                 # h of the 10 m3 seed stage (CN102453740B examples, about 71 h; D-003)
RHO_BROTH = 1040.0             # kg/m3 ASSUMED
X0, XF = 1.0, 29.0             # kg dry cells/m3 (29 g/L: CN101748177B)
ASH_CELL = 0.05
YXS = 0.50                                          # kg cells/kg sucrose, ASSUMED
YPS = float(os.environ.get('B12_YPS', '0.010'))      # kg HOCbl/kg sucrose, ASSUMED (sensitivity runs override)
MS = float(os.environ.get('B12_MS', '0.020'))        # kg/(kg cells h), ASSUMED (sensitivity runs override)
# air compressor (D-005): discharge = 150 kPa(a) head space + about 75 kPa static head of a 7.4 m liquid column
# + about 25 kPa of sparger and sterile filter = 250 kPa(a); isentropic efficiency 0.75 (ASSUMED)
P_DISCH = float(os.environ.get('B12_P_DISCH', '250'))
ETA_C = float(os.environ.get('B12_ETA_C', '0.75'))
# site heat: all on the plant's own biogas where it covers it ('biogas') or purchased steam ('purchased', a sensitivity case)
STEAM = os.environ.get('B12_STEAM', 'biogas')
CH4_SLIP = float(os.environ.get('B12_CH4_SLIP', '0.015'))   # fugitive share of the digester methane (1-2 %, ASSUMED)
# acid release of the corrinoids (D-006): sources release at pH 3-4, 110 C, 10 min (US4657859A Ex. 1 and 3)
ORG_BUF = 2.0                # factor on the mineral buffer demand for the organic buffers of the broth, ASSUMED
ACID_MOL_KG = 0.00979 * 2 * ORG_BUF / 2   # mol H+ per kg of broth to pH 4: cheme chemistry speciation, NH3 0.0245 + phosphate 0.015 mol/kg gives 0.00979
BASE_MOL_KG = 0.0300 * ORG_BUF            # mol NaOH per kg of extract from pH 7.2 to 10.5, same call
# GMP and steam-in-place heat of the finishing suite and the fermenters (hand estimate, D-009)
GMP_AREA_M2, GMP_H_M, ACH, HDH = 800.0, 4.0, 20.0, 86400.0
AIR_M3S = GMP_AREA_M2 * GMP_H_M * ACH / 3600
GMP_HEAT_KWH_YEAR = 1.23 * AIR_M3S * 3600 * HDH * 0.5 / 3600
SIP_KWH_BATCH = 2800.0
PROFILE = [(24, 0.04), (36, 0.26), (40, 0.40), (30, 0.30), (60, 0.0)]   # h, share of growth
RES_SUGAR = 5.0                # kg/m3 sucrose left at harvest, ASSUMED
NH3_RES = 0.41                 # kg NH3/m3 (NH4+ 430 mg/L, CN101748177B holds 400-450)
BET_G, BET_USED = 2.5, 0.80    # kg/m3 betaine (CN102453740B 2.4-2.6), fraction metabolised ASSUMED
DMBI_G = 0.09                  # kg/m3 (CN102453740B 90-100 mg/L)
DAP_G = 2.0                    # kg/m3 ASSUMED
ASH_SALT = 1.5                 # kg/m3 mineral salts and trace metals other than Co, ASSUMED
CO_INC = 0.45                  # share of the cobalt fed that ends up in corrinoid, ASSUMED
CSL_KGM3 = 37.2                # 31 mL/L x 1.2 kg/L (CN102453740B 30-32 mL/L)
CSL_SOLIDS, CSL_ASH = 0.50, 0.175   # kg/kg CSL, kg/kg dry (core biomass-and-media ranges)
MOL = {"SUC": 0.50, "NSM": 0.17, "ASH": 0.10, "H2O": 0.23}   # beet molasses, ASSUMED
# downstream yields (D-007)
Y_CLAR_CAKE, Y_CLAR_UF = 0.96, 0.98
Y_CN = 0.99          # HOCbl -> CNCbl
Y_RESIN = 0.86       # US4657859A 77.7-88 % per stage
Y_ALU = 0.92         # ASSUMED
Y_CRYST = 0.92       # ASSUMED
Y_DRY = 0.99         # filter and dryer losses ASSUMED
_SC = float(os.environ.get('B12_DSP_SCALE', '1'))       # sensitivity runs only (scripts/sensitivity.py)
Y_RESIN, Y_ALU, Y_CRYST = (min(0.98, y * _SC) for y in (Y_RESIN, Y_ALU, Y_CRYST))
Y_DSP = Y_CLAR_CAKE * Y_CLAR_UF * Y_CN * Y_RESIN * Y_ALU * Y_CRYST * Y_DRY
# product as sold
PROD = {"B12": 0.945, "H2O": 0.052, "ACE": 0.003}
PROD_KG_YEAR = 10000.0
prod_batch = PROD_KG_YEAR / BATCHES
b12_prod = prod_batch * PROD["B12"]
b12_broth = b12_prod / Y_DSP            # kg CNCbl-equivalent in the broth
if os.environ.get('B12_TITRE'):          # sensitivity runs only: a titre in kg/m3, the product follows
    b12_broth = float(os.environ['B12_TITRE']) * VF
    b12_prod = b12_broth * Y_DSP
    prod_batch = b12_prod / PROD['B12']
TITRE = b12_broth / VF                  # kg/m3 as CNCbl
hocbl_kg = b12_broth * M["HOCBL"] / M["B12"]
HOC_TITRE = hocbl_kg / VF

# ---- fermenter (the black-box balance of core's fermenter module, ADR 0082) ------------------
grown = XF * VF - X0 * V0                        # kg dry cells incl. ash
s_growth = grown / YXS + hocbl_kg / YPS
integral, xv, cum = 0.0, X0 * V0, 0.0
for h, share in PROFILE:
    cum += share
    xv2 = X0 * V0 + cum * grown
    integral += h * (xv + xv2) / 2
    xv = xv2
s_maint = MS * integral
SUC_USED = s_growth + s_maint
SUC_FERM = SUC_USED + RES_SUGAR * VF            # sucrose to the fermenter via medium
# element-closed reactions (kmol per kmol of the key reactant) ------------------------------------
GR = solve_reaction({"SUC": -1.0, "X": (YXS * (1 - ASH_CELL) * M["SUC"] / M["X"])},
                    ["NH3", "O2"], ["CO2", "H2O"])      # per kmol sucrose to biomass
GR = {"SUC": -1.0, "X": YXS * (1 - ASH_CELL) * M["SUC"] / M["X"], **GR}
xs_prod = M["HOCBL"] / YPS / M["SUC"]                # kmol sucrose per kmol HOCbl
PR = solve_reaction({"SUC": -xs_prod, "DMBI": -1.0, "DAP": -1.0, "COCL": -1.0,
                     "HOCBL": 1.0, "NH4CL": 2.0}, ["NH3", "O2"], ["CO2", "H2O"])
PR = {"SUC": -xs_prod, "DMBI": -1.0, "DAP": -1.0, "COCL": -1.0, "HOCBL": 1.0, "NH4CL": 2.0, **PR}
MA = {"SUC": -1.0, "O2": -12.0, "CO2": 12.0, "H2O": 11.0}
BM = {"BET": -1.0, "O2": -6.0, "CO2": 5.0, "NH3": 1.0, "H2O": 4.0}
CN = {"HOCBL": -1.0, "NACN": -1.0, "B12": 1.0, "NAOH": 1.0}
CD = {"NACN": -1.0, "H2O2": -1.0, "NACNO": 1.0, "H2O": 1.0}   # cyanide destruction
NE = {"H2SO4": -1.0, "NAOH": -2.0, "NA2SO4": 1.0, "H2O": 2.0}   # neutralisation of the release acid
n_hoc = hocbl_kg / M["HOCBL"]                  # kmol HOCbl formed in the fermenter
ext_prod = n_hoc
ext_growth_kg_x = grown * (1 - ASH_CELL)       # kg ash-free cells formed overall
SUC_PROD = xs_prod * ext_prod * M["SUC"]
SUC_GROW = SUC_USED - SUC_PROD - s_maint        # sucrose to biomass by reaction GROW
CO_FEED_KMOL = ext_prod / CO_INC
DMBI_FEED = DMBI_G * VF
BET_FEED = BET_G * VF
DAP_FEED = DAP_G * VF


# extents: GR is per kmol sucrose -> multiply by kmol sucrose in growth
EXT = {"GROW": SUC_GROW / M["SUC"], "PROD": ext_prod, "MAINT": s_maint / M["SUC"],
       "BETM": BET_FEED * BET_USED / M["BET"]}
RX = {"GROW": GR, "PROD": PR, "MAINT": MA, "BETM": BM}
TOT: dict[str, float] = {}
for r, e in EXT.items():
    for s, n in RX[r].items():
        TOT[s] = TOT.get(s, 0.0) + n * e          # kmol (sign: negative consumed)
O2_KMOL = -TOT["O2"]
CO2_KMOL = TOT["CO2"]
NH3_USED = -TOT["NH3"]                            # net, betaine returns some
# air and vent
VVM = float(os.environ.get('B12_VVM', '0.40'))
NORMAL_VOLUME = 22.414
AIR_KMOL = VVM * VF * 60.0 / NORMAL_VOLUME * T_FERM
Y_O2_AIR_MASS = 0.2329
AIR_KG = AIR_KMOL * 28.96
PW_KPA, P_HEAD = 4.246, 150.0                     # water vapour at 303.15 K (Antoine, NIST WebBook), head space
RATIO_W = PW_KPA / (P_HEAD - PW_KPA)
DRY_OUT = AIR_KMOL - O2_KMOL + CO2_KMOL
VENT_WATER_KG = DRY_OUT * RATIO_W * M["H2O"]
# nitrogen source: ammonia solution 25 wt% (ammonium-hydroxide-1)
NH3_FED = NH3_USED * M["NH3"] + NH3_RES * VF   # kg NH3 (net of the betaine's return)
AMH_KG = NH3_FED / 0.25

# media masses per batch (kg): sucrose through molasses
MOL_KG = SUC_FERM / MOL["SUC"]
CSL_KG = CSL_KGM3 * VF
SOL = dict(MOL_KG=MOL_KG, CSL_KG=CSL_KG)
# liquid mass in: molasses, CSL, betaine, DMBI, CoCl2, DAP, salts, NH4OH, water W, seed water folded in
fixed_in = (MOL_KG + CSL_KG + BET_FEED + DMBI_FEED + CO_FEED_KMOL * M["COCL"] + DAP_FEED
            + ASH_SALT * VF + AMH_KG)
O2_KG, CO2_KG = O2_KMOL * M["O2"], CO2_KMOL * M["CO2"]
BROTH_KG = VF * RHO_BROTH + 0.0
WATER_PROC = BROTH_KG - (fixed_in + O2_KG - CO2_KG - VENT_WATER_KG)

if __name__ == "__main__":
    for k in ("BATCHES", "F_YEAR", "prod_batch", "b12_prod", "b12_broth", "TITRE", "hocbl_kg", "Y_DSP",
              "SUC_USED", "SUC_FERM", "SUC_GROW", "SUC_PROD", "s_maint", "MOL_KG", "CSL_KG", "AMH_KG",
              "O2_KG", "CO2_KG", "AIR_KG", "VENT_WATER_KG", "WATER_PROC", "BROTH_KG", "CO_FEED_KMOL"):
        print(f"{k:16s} {globals()[k]:.6g}")
    print("per kg product: molasses", MOL_KG / prod_batch, "CSL", CSL_KG / prod_batch,
          "O2 uptake kmol/h peak-ish mean", O2_KMOL / T_FERM)
    print("GR", GR); print("PR", PR)
