"""Concept material and heat balance of nitromethane-1 (vapour-phase propane nitration), DESIGN.md D-005.

An independent balance: core has no qualified property package for nitroalkane / water /
propane mixtures (three-phase quench, azeotropes), so the values the flowsheet cannot
calculate itself (separator and column outlets, recycles, utility duties, fuel and air) come
from here and are entered in process/flowsheet.yaml as ASSUMED with this script as source.
Reactor, firebox and absorber outlets are left to `cheme process propagate --fill`, which must
agree (D-005, D-006).

Run: cheme run scripts/nm_balance.py            (prints the balance; BALANCE_OUTPUT writes JSON)
Sensitivity: NM_N2O_SHARE=0.0015 cheme run scripts/nm_balance.py   (share of the reacted acid nitrogen to N2O)

Reaction model: ONE pass of a lumped, stoichiometric set (process/reactions.yaml) in which the
split of the propane molecules that react is a specification, not a kinetic prediction. Every
specification below is ASSUMED unless a source is named; the decision id is in DESIGN.md.
Property data: ideal-gas formation enthalpies and heat capacities of process/materials.yaml
(`chemicals` package), heats of vaporisation of the `thermo` package correlations (frozen below).
"""

import json
import math
import os
import re
from pathlib import Path

import yaml

R = 8.314462618e-3  # kJ/(mol K)
HERE = Path(__file__).resolve().parent.parent

# ------------------------------------------------------------------ components
MAT = yaml.safe_load((HERE / "process" / "materials.yaml").read_text(encoding="utf-8"))
COMP = {c["id"]: c for c in MAT["components"]}
MW = {k: v["molar_mass"] for k, v in COMP.items()}  # kg/kmol
HFG = {k: v["ideal_gas"]["dHf_298"] / 1000.0 for k, v in COMP.items() if "ideal_gas" in v}  # kJ/mol


def hg(c, T):
    """Ideal-gas enthalpy of c at T, kJ/mol, formation basis (H = dHf + int cp dT from 298.15)."""
    a = COMP[c]["ideal_gas"]["cp_R"]

    def prim(t):
        return sum(a[i] * t ** (i + 1) / (i + 1) for i in range(5))
    return HFG[c] + R * (prim(T) - prim(298.15))


# heats of vaporisation at 313 K, kJ/mol (thermo correlations, see docstring); frozen values
HVAP = {"C3H8": 13.5, "HNO3": 44.9, "H2O": 43.4, "NM": 37.6, "NE": 40.2, "NP2": 41.8, "NP1": 41.7,
        "ACH": 24.5, "FA": 20.0, "ACET": 30.1}
# latent heat at the column conditions, kJ/mol (same source; boiling point values)
LAT = {"NM": 34.8, "NE": 36.3, "NP2": 36.4, "NP1": 35.8, "H2O": 40.7, "ACET": 29.1}
# propane at 253.15 K: vapour pressure 244.5 kPa, heat of vaporisation 17.67 kJ/mol (thermo)
P_SAT_C3_253 = 244.5
HVAP_C3_253 = 17.67

# ------------------------------------------------------------------ specifications (ASSUMED)
NM_PRODUCT_KG_H = 625.0       # D-002: 5 kt/a at 8000 h/a
HOURS = 8000
# D-003: crude nitroalkane mass split of the vapour-phase case of US 8,410,323 B2 (Table 3: NM 20.4, NE 5.0,
# 2-NP 56.5, 1-NP 15.7 wt%, after the neutralisation and water wash; 70 wt% acid, 1.28 MPa, 370 C, 2.3 s,
# propane:HNO3 4:1), renormalised to 1
WT_SPLIT = {"NM": 20.4 / 97.6, "NE": 5.0 / 97.6, "NP2": 56.5 / 97.6, "NP1": 15.7 / 97.6}
F_NITRO = 0.70                # D-004: fraction of the reacting propane MOLECULES that go to the four nitration routes
C_ACET = 0.16                 # D-004: to acetone
N2O_SHARE = float(os.environ.get("NM_N2O_SHARE", "0.01"))   # D-004: N2O nitrogen as a share of the acid nitrogen consumed (range 0.0015-0.03)
N2_SHARE = float(os.environ.get("NM_N2_SHARE", "0.03"))     # D-004: N2 nitrogen share of the acid nitrogen consumed (ASSUMED)
RATIO = 4.0                   # D-004: propane : HNO3 (all HNO3 entering the reactor), 2-6 in CN104003885A
T_RX_OUT = 643.15             # D-004: mean reaction temperature 370 C of the vapour-phase case of US 8,410,323 B2
T_FEED = 440.0                # D-004/D-007: reactor feed after the acid has been injected into the hot propane, K
P_RXN = 1275.0                # kPa(a) D-004: 185 psi (US 8,410,323 B2 vapour-phase case)
T_QUENCH = 313.15
P_SEP = 1200.0
ACID_FRESH = 0.60             # wt fraction HNO3 of the fresh acid: the weak acid of nitric-acid-1 as produced (D-003)
ACID_REC = 0.45               # wt fraction HNO3 of the recovered acid, D-006
ACID_REACTOR = 0.70           # wt fraction HNO3 of the acid injected into the reactor feed (US 8,410,323 B2: 70; US 3,272,874: 69; US 2,418,241: 75-78), D-003
CONC_FACTOR = 1.5             # D-003: reboiler heat of the acid concentrator as a multiple of the latent heat of the water removed (extractive/azeotrope-breaking, lumped, ASSUMED)
NO_RECOVERY = 0.95            # D-006: NO converted in the NOx absorber to HNO3 (ASSUMED multi-stage absorption)
O2_EXCESS = 1.5               # D-006
C3_RECOVERY = 0.998           # D-006: propane recovered from the quenched gas (partial condensation plus absorption)
INERT_RECYCLE = 0.05          # D-006: fraction of the CO2, NO, N2O and N2 of the gas that leaves with the recovered propane (dissolved, entrained), ASSUMED
T_COND = 253.15               # D-006: partial condenser temperature, K (propane refrigerant)
COP_FRAC = 0.5                # D-006: refrigeration COP as a fraction of the Carnot COP between T_COND and 318 K
ABSORB_STRIP_FACTOR = 1.5     # D-006: stripper heat of the lean oil as a multiple of the latent heat of the propane absorbed (ASSUMED)
HEATER_EFF = 0.85             # D-007: fired heater thermal efficiency
# phase split of the quench separator: fraction of each component that goes to the organic layer
OIL_FRAC = {"NM": 0.68, "NE": 0.80, "NP2": 0.95, "NP1": 0.95, "ACH": 0.20, "FA": 0.05, "ACET": 0.40}
OIL_WATER_WT = 0.015          # D-005: water dissolved in the organic layer, wt fraction
# aqueous stripper overhead recoveries (D-005)
STRIP_TOP = {"NM": 0.99, "NE": 0.995, "NP2": 0.999, "NP1": 0.999, "ACH": 0.5, "FA": 0.2, "ACET": 0.90}
STRIP_WATER_PER_ORG = 0.25    # kg water in the overhead per kg organics
# light-ends / dehydration column C601 (D-005): fraction to the organic light ends, to the decanter water
LE_TOP = {"ACH": 0.99, "FA": 0.99, "ACET": 0.995, "NM": 0.004, "NE": 0.001, "NP2": 0.0, "NP1": 0.0, "H2O": 0.02}
LE_WATER = {"NM": 0.01, "NE": 0.002, "H2O": 0.97}
# product columns: fraction of each component to the top (D-005)
C602_TOP = {"NM": 0.995, "NE": 0.01, "NP2": 0.0, "NP1": 0.0, "ACH": 1.0, "FA": 1.0, "ACET": 0.95, "H2O": 0.95}
C603_TOP = {"NM": 1.0, "NE": 0.99, "NP2": 0.003, "NP1": 0.0, "ACH": 1.0, "FA": 1.0, "ACET": 1.0, "H2O": 1.0}
C604_TOP = {"NM": 1.0, "NE": 1.0, "NP2": 0.997, "NP1": 0.01, "ACH": 1.0, "FA": 1.0, "ACET": 1.0, "H2O": 1.0}
REFLUX = {"C601": 2.0, "C602": 8.0, "C603": 6.0, "C604": 6.0}   # D-007 reflux ratios

# ------------------------------------------------------------------ reactions (kmol per kmol propane)
# stoichiometry from process/reactions.yaml (kept in step by scripts/gen_reactions.py)
RXN = {
    "NIT_NM": {"C3H8": -1, "HNO3": -5 / 3, "NM": 1, "ACH": 1, "NO": 2 / 3, "H2O": 4 / 3},
    "NIT_NE": {"C3H8": -1, "HNO3": -5 / 3, "NE": 1, "FA": 1, "NO": 2 / 3, "H2O": 4 / 3},
    "NIT_2NP": {"C3H8": -1, "HNO3": -1, "NP2": 1, "H2O": 1},
    "NIT_1NP": {"C3H8": -1, "HNO3": -1, "NP1": 1, "H2O": 1},
    "OX_ACET": {"C3H8": -1, "HNO3": -4 / 3, "ACET": 1, "NO": 4 / 3, "H2O": 5 / 3},
    "OX_CO2_NO": {"C3H8": -1, "HNO3": -20 / 3, "CO2": 3, "NO": 20 / 3, "H2O": 22 / 3},
    "OX_CO2_N2O": {"C3H8": -1, "HNO3": -5, "CO2": 3, "N2O": 5 / 2, "H2O": 13 / 2},
    "OX_CO2_N2": {"C3H8": -1, "HNO3": -4, "CO2": 3, "N2": 2, "H2O": 6},
}
molshare = {k: WT_SPLIT[k] / MW[k] for k in WT_SPLIT}
tot = sum(molshare.values())
EXT = {  # extent per kmol propane reacted
    "NIT_NM": F_NITRO * molshare["NM"] / tot, "NIT_NE": F_NITRO * molshare["NE"] / tot,
    "NIT_2NP": F_NITRO * molshare["NP2"] / tot, "NIT_1NP": F_NITRO * molshare["NP1"] / tot,
    "OX_ACET": C_ACET,
}
# the three CO2 routes share the remaining propane R_CO2; the N2O and N2 shares fix their extents (D-004):
#   N atoms to N2O = 5 c2 = N2O_SHARE * H, to N2 = 4 c3 = N2_SHARE * H, H = acid consumed per propane reacted
R_CO2 = 1.0 - F_NITRO - C_ACET
H0 = -sum(EXT[r] * RXN[r]["HNO3"] for r in EXT)
H_ACID = (H0 + 20.0 * R_CO2 / 3.0) / (1.0 + N2O_SHARE / 3.0 + 2.0 * N2_SHARE / 3.0)
c2 = N2O_SHARE * H_ACID / 5.0
c3 = N2_SHARE * H_ACID / 4.0
EXT["OX_CO2_NO"] = R_CO2 - c2 - c3
EXT["OX_CO2_N2O"] = c2
EXT["OX_CO2_N2"] = c3
assert abs(sum(EXT.values()) - 1.0) < 1e-9
HNO3_PER_C3 = -sum(EXT[r] * RXN[r]["HNO3"] for r in EXT)
assert abs(HNO3_PER_C3 - H_ACID) < 1e-9


def react(n_c3_reacted):
    out = {}
    for r, xi in EXT.items():
        for c, nu in RXN[r].items():
            out[c] = out.get(c, 0.0) + nu * xi * n_c3_reacted
    return out


def tot_kg(n):
    return sum(v * MW[c] for c, v in n.items())


def addn(*ns):
    out = {}
    for n in ns:
        for c, v in n.items():
            out[c] = out.get(c, 0.0) + v
    return out


def scale(n, f):
    return {c: v * f for c, v in n.items()}


def H_gas(n, T):
    return sum(v * hg(c, T) for c, v in n.items() if v) * 1000.0 / 3600.0  # kmol/h*kJ/mol -> kW


INERTS = ("CO2", "NO", "N2O", "N2")


# ------------------------------------------------------------------ solve on a unit basis, then scale
def solve(u=1.0):
    """Per kmol/h of propane reacted in the reactor (unit basis); the whole flowsheet is linear."""
    r = react(u)
    hno3_in = u * HNO3_PER_C3                      # 100 % HNO3 conversion per pass (ASSUMED)
    c3_in = RATIO * hno3_in
    no_made = r["NO"]
    hno3_rec = NO_RECOVERY * no_made               # kmol HNO3 recovered from the NOx absorber
    hno3_fresh = hno3_in - hno3_rec
    s = {}
    s["HNO3F"] = {"HNO3": hno3_fresh, "H2O": hno3_fresh * MW["HNO3"] * (1 / ACID_FRESH - 1) / MW["H2O"]}
    s["ACIDREC"] = {"HNO3": hno3_rec, "H2O": hno3_rec * MW["HNO3"] * (1 / ACID_REC - 1) / MW["H2O"]}
    s["ACIDMIX"] = addn(s["HNO3F"], s["ACIDREC"])
    w70 = hno3_in * MW["HNO3"] * (1 / ACID_REACTOR - 1) / MW["H2O"]
    s["ACID70"] = {"HNO3": hno3_in, "H2O": w70}
    ovh = s["ACIDMIX"]["H2O"] - w70
    assert ovh > 0
    s["CONCWATER"] = {"H2O": ovh}
    # inert loop of the propane recovery: made = off-gas, recycle = f * gas
    f = INERT_RECYCLE
    gas = {"C3H8": c3_in - u}
    rec = {}
    for c in INERTS:
        made = r.get(c, 0.0)
        gas[c] = made / (1 - f)
        rec[c] = f * gas[c]
    c3_rec = gas["C3H8"] * C3_RECOVERY
    rec["C3H8"] = c3_rec
    s["C3REC"] = rec
    out = {"C3H8": c3_in - u, "HNO3": 0.0}
    out["H2O"] = s["ACID70"]["H2O"] + r["H2O"]
    for c in ("NM", "NE", "NP2", "NP1", "ACH", "FA", "ACET", "CO2", "NO", "N2O", "N2"):
        out[c] = r.get(c, 0.0) + rec.get(c, 0.0)       # recycled inerts pass the reactor unchanged (ASSUMED)
    s["RXOUT"] = out
    gas_s = {c: out[c] for c in ("C3H8", "CO2", "NO", "N2O", "N2")}
    org = {c: out[c] for c in OIL_FRAC}
    oil = {c: org[c] * OIL_FRAC[c] for c in OIL_FRAC}
    aq = {c: org[c] - oil[c] for c in OIL_FRAC}
    oil_org_kg = sum(v * MW[c] for c, v in oil.items())
    w_oil = oil_org_kg * OIL_WATER_WT / (1 - OIL_WATER_WT) / MW["H2O"]
    oil["H2O"] = w_oil
    aq["H2O"] = out["H2O"] - w_oil
    s["GAS"], s["OIL"], s["AQ"] = gas_s, oil, aq
    slip = gas_s["C3H8"] - c3_rec
    s["OFFGAS"] = {"C3H8": slip, **{c: gas_s[c] - rec[c] for c in INERTS}}
    # propane recovery duty bookkeeping (partial condensation at T_COND, then oil absorption)
    n_inert_gas = sum(gas_s[c] for c in INERTS)
    v_c3 = n_inert_gas * P_SAT_C3_253 / (P_SEP - P_SAT_C3_253)   # propane left in the gas at T_COND
    s["_cond"] = {"v_c3": v_c3, "condensed": gas_s["C3H8"] - v_c3, "absorbed": max(v_c3 - slip, 0.0)}
    assert s["_cond"]["condensed"] > 0
    # NOx absorber: air and water in, acid and vent out
    pw_need = s["ACIDREC"]["H2O"] + 0.5 * hno3_rec        # kmol water the absorber needs
    conc_to_abs = min(ovh, pw_need)
    s["SP501ABS"] = {"H2O": conc_to_abs}
    s["SP501WW"] = {"H2O": ovh - conc_to_abs}
    s["PW"] = {"H2O": pw_need - conc_to_abs}               # make-up process water
    # light ends / aqueous section
    top = {c: aq[c] * STRIP_TOP[c] for c in STRIP_TOP}
    org_top_kg = sum(v * MW[c] for c, v in top.items())
    top["H2O"] = org_top_kg * STRIP_WATER_PER_ORG / MW["H2O"]
    s["STRIPTOP"] = top
    s["STRIPBOT"] = {c: aq[c] - top[c] for c in aq}
    feed601 = addn(oil, top)
    s["C601FEED"] = feed601
    ltop = {c: feed601.get(c, 0) * LE_TOP.get(c, 0) for c in feed601}
    lwat = {c: feed601.get(c, 0) * LE_WATER.get(c, 0) for c in feed601 if LE_WATER.get(c, 0) > 0}
    s["LIGHT"] = {c: v for c, v in ltop.items() if v > 0}
    s["C601WATER"] = lwat
    bot601 = {c: feed601.get(c, 0) - ltop.get(c, 0) - lwat.get(c, 0) for c in feed601}
    s["C601BOT"] = bot601
    t602 = {c: bot601[c] * C602_TOP.get(c, 0) for c in bot601}
    s["NMPROD"] = {c: v for c, v in t602.items() if v > 0}
    b602 = {c: bot601[c] - t602[c] for c in bot601}
    s["C602BOT"] = b602
    t603 = {c: b602[c] * C603_TOP.get(c, 0) for c in b602}
    s["NEPROD"] = {c: v for c, v in t603.items() if v > 1e-12}
    b603 = {c: b602[c] - t603[c] for c in b602}
    s["C603BOT"] = b603
    t604 = {c: b603[c] * C604_TOP.get(c, 0) for c in b603}
    s["NP2PROD"] = {c: v for c, v in t604.items() if v > 1e-12}
    s["NP1PROD"] = {c: b603[c] - t604[c] for c in b603 if b603[c] - t604[c] > 1e-12}
    s["WW"] = addn(s["STRIPBOT"], s["C601WATER"], s["SP501WW"])
    s["C3F"] = {"C3H8": u + slip}
    return s, {"c3_in": c3_in, "hno3_in": hno3_in}


S1, META = solve(1.0)
F = (NM_PRODUCT_KG_H / MW["NM"]) / S1["NMPROD"]["NM"]
S = {k: (scale(v, F) if not k.startswith("_") else {a: b * F for a, b in v.items()}) for k, v in S1.items()}

# ---- reactor feed: propane loop heated, acid injected (D-007)
PROPANE_MIX = addn(S["C3F"], S["C3REC"])
ACID_IN = S["ACID70"]
FEED_MIX = addn(PROPANE_MIX, ACID_IN)
T_IN = 308.15
LAT_ACID = sum(ACID_IN.get(c, 0) * HVAP[c] for c in ("HNO3", "H2O")) * 1000 / 3600
LAT_C3F = S["C3F"]["C3H8"] * HVAP["C3H8"] * 1000 / 3600          # fresh propane arrives liquid
H_target = H_gas(FEED_MIX, T_FEED) - (H_gas(ACID_IN, 303.15) - LAT_ACID)   # enthalpy the hot propane carries
lo, hi = 380.0, 1000.0
for _ in range(80):
    mid = 0.5 * (lo + hi)
    if H_gas(PROPANE_MIX, mid) < H_target:
        lo = mid
    else:
        hi = mid
T_PROP = 0.5 * (lo + hi)           # K, hot propane leaving the heater (US 2,153,065: propane preheated, acid vaporised in it)
assert T_PROP < 773.15, "propane preheat above the 500 C of US 2,153,065"
Q_HEAT_TOTAL = H_gas(PROPANE_MIX, T_PROP) - H_gas(PROPANE_MIX, T_IN) + LAT_C3F
H_out_rx = H_gas(S["RXOUT"], T_RX_OUT)
Q_RX = H_out_rx - H_gas(FEED_MIX, T_FEED)                       # kW, negative = heat removed
Q_STEAM_RX = -Q_RX                                               # recovered into the propane heating (D-007)
Q_HEAT = max(Q_HEAT_TOTAL - Q_STEAM_RX, 0.0)
FUEL_KW = Q_HEAT / HEATER_EFF
LHV_CH4 = 802.6  # kJ/mol, from the ideal-gas formation enthalpies of materials.yaml
COMB = {  # kmol of O2 per kmol, products CO2, H2O, N2 per kmol (N to N2, ASSUMED)
    "ACH": (2.5, 2, 2, 0), "FA": (1.0, 1, 1, 0), "ACET": (4.0, 3, 3, 0),
    "NM": (0.75, 1, 1.5, 0.5), "NE": (2.25, 2, 2.5, 0.5)}


def hcomb(c):  # kJ/mol released, gas phase, water as vapour
    o2, co2, h2o, n2 = COMB[c]
    return -(co2 * HFG["CO2"] + h2o * HFG["H2O"] - HFG[c])


LIGHT_KW = sum(S["LIGHT"].get(c, 0) * hcomb(c) for c in COMB) * 1000 / 3600
X_HEATER = min(1.0, FUEL_KW / LIGHT_KW)                          # share of the light ends fired in the heater
LIGHT_H = scale(S["LIGHT"], X_HEATER)
LIGHT_OX = scale(S["LIGHT"], 1.0 - X_HEATER)                     # the rest burned in the vent oxidiser (no heat credit)
NG_KW = max(FUEL_KW - LIGHT_KW * X_HEATER, 0.0)
NG_KMOL = NG_KW * 3600 / (LHV_CH4 * 1000)
O2_NEED_H = 2 * NG_KMOL + sum(LIGHT_H.get(c, 0) * COMB[c][0] for c in COMB)
AIRF_O2 = 1.15 * O2_NEED_H
AIRF = {"N2": AIRF_O2 / 0.21 * 0.79, "O2": AIRF_O2}
NG = {"CH4": NG_KMOL}
FLUE = {"CO2": NG_KMOL + sum(LIGHT_H.get(c, 0) * COMB[c][1] for c in COMB),
        "H2O": 2 * NG_KMOL + LIGHT_H.get("H2O", 0) + sum(LIGHT_H.get(c, 0) * COMB[c][2] for c in COMB),
        "N2": AIRF["N2"] + sum(LIGHT_H.get(c, 0) * COMB[c][3] for c in COMB),
        "O2": AIRF_O2 - O2_NEED_H}
if NG_KMOL < 1e-9:
    NG, FLUE["CH4"] = {}, 0.0

# ---- NOx absorber and vent oxidiser
N_O2_ABS = 0.75 * S["ACIDREC"]["HNO3"]
O2_OX_C3 = 5 * S["OFFGAS"]["C3H8"]
O2_OX_LIGHT = sum(LIGHT_OX.get(c, 0) * COMB[c][0] for c in COMB)
air_o2_abs = O2_EXCESS * N_O2_ABS + 1.15 * O2_OX_C3                 # absorber air also carries the oxygen of the propane slip
extra_o2 = max(1.15 * (O2_OX_C3 + O2_OX_LIGHT) - (air_o2_abs - N_O2_ABS), 0.0)   # oxidiser air for the light ends
S["AIRA"] = {"N2": air_o2_abs / 0.21 * 0.79, "O2": air_o2_abs}
S["AIRO"] = {"N2": extra_o2 / 0.21 * 0.79, "O2": extra_o2} if extra_o2 > 1e-9 else {}
S["ABSIN"] = addn(S["OFFGAS"], S["AIRA"], S["SP501ABS"], S["PW"])
ABSOUT = dict(S["ABSIN"])
ABSOUT["NO"] -= S["ACIDREC"]["HNO3"]
ABSOUT["O2"] -= N_O2_ABS
ABSOUT["H2O"] -= 0.5 * S["ACIDREC"]["HNO3"]
ABSOUT["HNO3"] = S["ACIDREC"]["HNO3"]
S["ABSOUT"] = ABSOUT
S["VENTPRE"] = {c: v for c, v in ABSOUT.items() if c not in ("H2O", "HNO3")}
S["OXIN"] = addn(S["VENTPRE"], LIGHT_OX, S["AIRO"])
vent = dict(S["OXIN"])
c3_res = vent.pop("C3H8", 0.0)
vent["C3H8"] = 0.0
vent["CO2"] = vent.get("CO2", 0.0) + 3 * c3_res
vent["H2O"] = vent.get("H2O", 0.0) + 4 * c3_res
vent["O2"] = vent["O2"] - 5 * c3_res
for c in COMB:
    n = vent.pop(c, 0.0)
    if n:
        o2, co2, h2o, n2 = COMB[c]
        vent["O2"] -= o2 * n
        vent["CO2"] += co2 * n
        vent["H2O"] = vent.get("H2O", 0.0) + h2o * n
        vent["N2"] += n2 * n
vent["H2O"] = vent.get("H2O", 0.0)
assert vent["O2"] > 0, "oxidiser short of oxygen"
S["VENT"] = vent
BURN = addn(NG, AIRF, LIGHT_H)

# ---- quench: gas at T_RX_OUT to T_QUENCH, condensing the liquids
n_liq = {c: S["OIL"].get(c, 0) + S["AQ"].get(c, 0) for c in set(S["OIL"]) | set(S["AQ"])}
Q_QUENCH = (H_gas(S["RXOUT"], T_RX_OUT) - H_gas(S["RXOUT"], T_QUENCH)
            + sum(n_liq.get(c, 0) * HVAP[c] for c in n_liq if c in HVAP) * 1000 / 3600)


# ---- columns: reboiler duty = (R + 1) * distillate latent heat; the condenser equals it (D-007)
def distil(name, top):
    lat = sum(v * LAT.get(c, 33.0) for c, v in top.items()) * 1000 / 3600  # kW per (R+1)
    return lat * (REFLUX[name] + 1)


QC = {
    "C601": distil("C601", addn(S["LIGHT"], S["C601WATER"])),
    "C602": distil("C602", S["NMPROD"]),
    "C603": distil("C603", S["NEPROD"]),
    "C604": distil("C604", S["NP2PROD"]),
    # aqueous stripper: steam stripping, 0.15 kg steam per kg of feed (D-007)
    "C701": sum(S["AQ"].get(c, 0) * MW[c] for c in S["AQ"]) * 0.15 * 2.2 / 3.6,
}
Q_C501 = S["CONCWATER"]["H2O"] * LAT["H2O"] * 1000 / 3600 * CONC_FACTOR     # kW reboiler of the acid concentrator
# ---- propane recovery: partial condensation at T_COND plus oil absorption (D-006)
COLD = S["_cond"]
gas_in = S["GAS"]
Q_COLD = (H_gas(gas_in, T_QUENCH) - H_gas(gas_in, T_COND) + COLD["condensed"] * HVAP_C3_253 * 1000 / 3600)
COP = COP_FRAC * T_COND / (318.15 - T_COND)
W_REFRIG = Q_COLD / COP
Q_S301_CW = Q_COLD + W_REFRIG
Q_S301_STEAM = COLD["absorbed"] * HVAP_C3_253 * ABSORB_STRIP_FACTOR * 1000 / 3600
# recycle compressor K-301: 100 kPa loop pressure drop, isothermal, 70 % efficiency (D-007)
P_K_IN, P_K_OUT = 1195.0, 1300.0
n_rec = sum(S["C3REC"].values())
W_K301 = n_rec * 8.314462618 * 313.15 * math.log(P_K_OUT / P_K_IN) / 0.70 / 3600.0
W_PUMPS = 5.0 / 1000.0 * (tot_kg(S["OIL"]) + tot_kg(S["AQ"]))          # kW, 5 kWh per t of liquid (ASSUMED, D-007)
N_AIR_A = sum(S["AIRA"].values())
W_AIR = N_AIR_A * 8.314462618 * 298.15 * math.log(1195.0 / 101.3) / 0.70 / 3600.0   # kW, isothermal, 70 %
Q_ABS = S["ACIDREC"]["HNO3"] * (hg("NO", 298.15) + 0.5 * hg("H2O", 298.15) - hg("HNO3", 298.15)) * 1000 / 3600

FLOWS = {}


def put(sid, n, T, P):
    n = {c: v for c, v in n.items() if v > 0}
    FLOWS[sid] = {"flow": {"value": tot_kg(n), "basis": "mass"},
                  "composition": {"values": {c: v / sum(n.values()) for c, v in n.items()},
                                  "basis": "mole_fraction"},
                  "temperature": T, "pressure": P}


ACID52 = S["ACIDMIX"]
# stream ids follow process/flowsheet.yaml (D-006)
put("S1", S["HNO3F"], 303.15, 700.0)
put("S28", S["ACIDREC"], 313.15, 300.0)
put("S52", ACID52, 308.0, 300.0)
put("S53", ACID_IN, 395.0, 300.0)
put("S54", S["CONCWATER"], 373.15, 110.0)
put("S57", S["SP501ABS"], 313.15, 110.0)
if S["SP501WW"]["H2O"] > 1e-9:
    put("S58", S["SP501WW"], 313.15, 110.0)
put("S2", S["C3F"], 303.15, 800.0)
put("S4", S["C3REC"], 313.15, P_K_OUT)
put("S5", PROPANE_MIX, 310.0, P_K_OUT)
put("S6", PROPANE_MIX, T_PROP, 1290.0)
put("S9", FEED_MIX, T_FEED, P_RXN + 15.0)
put("S7", S["RXOUT"], T_RX_OUT, P_RXN)
put("S8", S["RXOUT"], T_QUENCH, P_RXN - 25.0)
put("S20", S["GAS"], T_QUENCH, P_SEP)
put("S21", S["OIL"], T_QUENCH, P_SEP)
put("S22", S["AQ"], T_QUENCH, P_SEP)
put("S23", S["C3REC"], T_QUENCH, P_SEP - 5.0)
put("S24", S["OFFGAS"], T_QUENCH, P_SEP - 5.0)
put("S25", S["AIRA"], 298.15, 105.0)
if S["PW"]["H2O"] > 1e-9:
    put("S26", S["PW"], 298.15, 300.0)
put("S27", S["ABSIN"], T_QUENCH, 1195.0)
put("S29", S["ABSOUT"], 318.15, 1190.0)
put("S50", S["VENTPRE"], 318.15, 130.0)       # after pressure letdown (energy recovery not modelled)
if S["AIRO"]:
    put("S60", S["AIRO"], 298.15, 130.0)
if sum(LIGHT_OX.values()) > 1e-9:
    put("S59", LIGHT_OX, 330.0, 130.0)
put("S61", S["OXIN"], 318.15, 130.0)
put("S51", S["VENT"], 600.0, 101.3)
put("S30", S["STRIPTOP"], 363.15, 150.0)
put("S31", S["STRIPBOT"], 378.15, 150.0)
put("S32", S["C601FEED"], 330.0, 150.0)
put("S33", S["LIGHT"], 330.0, 110.0)
put("S62", LIGHT_H, 330.0, 110.0)
put("S34", S["C601WATER"], 330.0, 110.0)
put("S35", S["C601BOT"], 380.0, 110.0)
put("S36", S["NMPROD"], 313.15, 110.0)
put("S37", S["C602BOT"], 390.0, 110.0)
put("S38", S["NEPROD"], 313.15, 110.0)
put("S39", S["C603BOT"], 400.0, 110.0)
put("S40", S["NP2PROD"], 313.15, 110.0)
put("S41", S["NP1PROD"], 313.15, 110.0)
put("S42", S["WW"], 313.15, 120.0)
if NG:
    put("S45", NG, 303.15, 300.0)
put("S46", AIRF, 298.15, 105.0)
put("S47", BURN, 300.0, 101.3)
put("S48", FLUE, 443.15, 101.3)

DUT = {"Q1": Q_HEAT, "Q2": -Q_RX, "Q3": Q_QUENCH, "Q4": QC["C601"], "Q5": QC["C601"],
       "Q6": QC["C602"], "Q7": QC["C602"], "Q8": QC["C603"], "Q9": QC["C603"], "Q10": QC["C604"], "Q11": QC["C604"],
       "Q12": QC["C701"], "Q14": W_K301, "Q15": W_PUMPS, "Q16": W_AIR,
       "Q17": Q_C501, "Q18": Q_C501 * 0.9, "Q19": Q_S301_CW, "Q20": W_REFRIG, "Q21": Q_S301_STEAM}
for k, v in DUT.items():
    FLOWS[k] = {"duty": v}


def elements(n):
    el = {"C": 0, "H": 0, "N": 0, "O": 0}
    for c, v in n.items():
        f = str(COMP[c]["formula"])
        for m, k in re.findall(r"([A-Z][a-z]?)(\d*)", f):
            if m in el:
                el[m] += v * (int(k) if k else 1)
    return el


def cod_g_per_kg(st):
    """Theoretical oxygen demand (complete oxidation to CO2, H2O; N as N2) of the wastewater, g O2 per kg."""
    t = tot_kg(st)
    d = 0.0
    for c in st:
        if c in COMB:
            d += st[c] * COMB[c][0] * 31.999
    return d / t * 1000


def report():
    print(f"N shares of the acid consumed: nitroalkanes {F_NITRO / HNO3_PER_C3:.3f}, N2O {N2O_SHARE:.4f}, N2 {N2_SHARE:.4f}, NO {1 - F_NITRO / HNO3_PER_C3 - N2O_SHARE - N2_SHARE:.3f}")
    print("extents per propane:", {k: round(v, 5) for k, v in EXT.items()}, "acid per propane", round(HNO3_PER_C3, 4))
    cn = sum(EXT[k] * c for k, c in (("NIT_NM", 1), ("NIT_NE", 2), ("NIT_2NP", 3), ("NIT_1NP", 3))) / 3
    ca = EXT["NIT_NM"] * 2 / 3 + EXT["NIT_NE"] * 1 / 3
    print(f"carbon basis: nitroalkanes {cn:.3f}, aldehydes {ca:.3f}, acetone {EXT['OX_ACET']:.3f}, CO2 {3 * (EXT['OX_CO2_NO'] + c2 + c3) / 3:.3f}")
    print(f"propane reacted {F:.2f} kmol/h = {F * MW['C3H8']:.0f} kg/h; into reactor {META['c3_in'] * F:.1f} kmol/h; per pass {1 / META['c3_in']:.3f}")
    print(f"acid fed to reactor {ACID_REACTOR:.2f} wt, fresh {S['HNO3F']['HNO3'] * MW['HNO3']:.0f} kg/h HNO3; concentrator water {tot_kg(S['CONCWATER']):.0f} kg/h, make-up water {tot_kg(S['PW']):.0f} kg/h, surplus to WW {tot_kg(S['SP501WW']):.0f}")
    print(f"hot propane {T_PROP:.0f} K; reactor duty {Q_RX:.0f} kW; heater total {Q_HEAT_TOTAL:.0f}, fired {Q_HEAT:.0f} kW, fuel {FUEL_KW:.0f} kW; light ends {LIGHT_KW:.0f} kW of which {X_HEATER:.2f} to the heater; NG {NG_KMOL * 16.04:.1f} kg/h")
    print(f"propane recovery: cold duty {Q_COLD:.0f} kW at {T_COND:.0f} K, COP {COP:.2f}, power {W_REFRIG:.0f} kW, stripper steam {Q_S301_STEAM:.0f} kW; condensed {COLD['condensed']:.1f} absorbed {COLD['absorbed']:.1f} kmol/h")
    ex = {k: S["RXOUT"][k] * MW[k] for k in ("NM", "NE", "NP2", "NP1")}
    print("nitroalkanes made kg/h:", {k: round(v, 1) for k, v in ex.items()}, "total", round(sum(ex.values()), 1))
    for k in ("NMPROD", "NEPROD", "NP2PROD", "NP1PROD"):
        t = tot_kg(S[k])
        print(k, round(t, 1), "kg/h", {c: round(v * MW[c] / t, 4) for c, v in S[k].items() if v * MW[c] / t > 5e-4})
    ww = S["WW"]
    print(f"LIGHT {tot_kg(S['LIGHT']):.0f} WW {tot_kg(ww):.0f} kg/h, organics wt% {sum(ww[c] * MW[c] for c in COMB) / tot_kg(ww) * 100:.2f}, COD(theoretical) {cod_g_per_kg(ww):.1f} g O2/kg; VENT {tot_kg(S['VENT']):.0f}")
    aqm = tot_kg(S["AQ"])
    print("aqueous NM wt%:", round(S["AQ"]["NM"] * MW["NM"] / aqm * 100, 2), " aq kg/h", round(aqm))
    prods = {k: tot_kg(S[k]) for k in ("NMPROD", "NEPROD", "NP2PROD", "NP1PROD")}
    tp = sum(prods.values())
    nmol = {"NM": S["NMPROD"]["NM"], "NE": S["NEPROD"]["NE"], "NP2": S["NP2PROD"]["NP2"], "NP1": S["NP1PROD"]["NP1"]}
    print("mass shares", {k: round(v / tp, 4) for k, v in prods.items()}, "N-mole shares", {k: round(v / sum(nmol.values()), 4) for k, v in nmol.items()})
    print("ratio co-products / NM:", round((tp - prods["NMPROD"]) / prods["NMPROD"], 3))
    print("N2O kg/h", round(S["VENT"].get("N2O", 0) * MW["N2O"], 1), "per kg product", round(S["VENT"].get("N2O", 0) * MW["N2O"] / tp, 5), "NO kg/h", round(S["VENT"].get("NO", 0) * MW["NO"], 1))
    for k, v in DUT.items():
        print(k, round(v, 1), "kW")
    inn = addn(S["HNO3F"], S["C3F"], S["AIRA"], S["PW"], S["AIRO"], NG, AIRF)
    outn = addn(S["NMPROD"], S["NEPROD"], S["NP2PROD"], S["NP1PROD"], S["WW"], S["VENT"], FLUE)
    print("mass in", round(tot_kg(inn), 2), "out", round(tot_kg(outn), 2))
    ei, eo = elements(inn), elements(outn)
    print("elements in ", {k: round(v, 2) for k, v in ei.items()})
    print("elements out", {k: round(v, 2) for k, v in eo.items()})


def write_balance_output(cases):
    """With BALANCE_OUTPUT set, write the values the flowsheet cites from this script as JSON
    (balance-output contract, library ADR 0027)."""
    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}", "cases": cases}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    report()
write_balance_output({"design": FLOWS})
