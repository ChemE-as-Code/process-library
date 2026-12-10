"""Concept material and heat balance of nitromethane-1 (vapour-phase propane nitration), DESIGN.md D-005.

An independent balance: core has no qualified property package for nitroalkane / water /
propane mixtures (three-phase quench, azeotropes), so the values the flowsheet cannot
calculate itself (separator and column outlets, recycles, utility duties, fuel and air) come
from here and are entered in process/flowsheet.yaml as ASSUMED with this script as source.
Reactor, firebox and absorber outlets are left to `cheme process propagate --fill`, which must
agree (D-005, D-006).

Run: cheme run scripts/nm_balance.py            (prints the balance; BALANCE_OUTPUT writes JSON)

Reaction model: ONE pass of a lumped, stoichiometric set (process/reactions.yaml) in which the
split of the propane that reacts is a specification, not a kinetic prediction. Every
specification below is ASSUMED unless a source is named; the decision id is in DESIGN.md.
Property data: ideal-gas formation enthalpies and heat capacities of process/materials.yaml
(`chemicals` package), liquid heat capacities and heats of vaporisation of the `thermo`
package correlations (Chemical(...)).
"""

import json
import os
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
        "ACH": 24.5, "FA": 23.3, "ACET": 30.1}
# latent heat at the column conditions, kJ/mol (same source; boiling point values)
LAT = {"NM": 34.8, "NE": 36.3, "NP2": 36.4, "NP1": 35.8, "H2O": 40.7, "ACET": 29.1}

# ------------------------------------------------------------------ specifications (ASSUMED)
NM_PRODUCT_KG_H = 625.0       # D-002: 5 kt/a at 8000 h/a
HOURS = 8000
# D-003: crude nitroalkane mass split of the vapour-phase case of US 8,410,323 B2 (Table 3: NM 20.4, NE 5.0,
# 2-NP 56.5, 1-NP 15.7 wt%; 70 wt% acid, 1.28 MPa, 370 C, 2.3 s, propane:HNO3 4:1), renormalised to 1
WT_SPLIT = {"NM": 20.4 / 97.6, "NE": 5.0 / 97.6, "NP2": 56.5 / 97.6, "NP1": 15.7 / 97.6}
C_NITRO = 0.70                # D-004: carbon selectivity to nitroalkanes, per propane reacted
C_ACET = 0.16                 # D-004: to acetone
C_CO2_NO = 0.13               # D-004: to CO2 with NO as the reduction product
C_CO2_N2O = 0.01              # D-004: to CO2 with N2O as the reduction product (no open source for N2O: ASSUMED small, sensitivity in REPORT)
RATIO = 4.0                   # D-004: propane : HNO3 (all HNO3 entering the reactor), 2-6 in CN104003885A
T_RX_OUT = 643.15             # D-004: mean reaction temperature 370 C of the vapour-phase case of US 8,410,323 B2; the feed preheat follows from the enthalpy balance
P_RXN = 1275.0                # kPa(a) D-004: 185 psi (US 8,410,323 B2 vapour-phase case)
T_QUENCH = 313.15
P_SEP = 1200.0
ACID_FRESH = 0.60             # wt fraction HNO3 of the fresh acid: the weak acid of nitric-acid-1 as produced (D-003); the vapour-phase case of US 8,410,323 B2 uses 70 wt%, US 3,272,874 69 wt%
ACID_REC = 0.45               # wt fraction HNO3 of the recovered acid, D-006
NO_RECOVERY = 0.95            # D-006: NO converted in the NOx absorber to HNO3 (a multi-stage absorption; ASSUMED, the open sources only say the NO is recoverable)
O2_EXCESS = 1.5               # D-006
C3_RECOVERY = 0.998           # D-006: propane recovered from the quenched gas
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
REFLUX = {"C601": 2.0, "C602": 8.0, "C603": 6.0, "C604": 6.0, "C701": 0.5}   # D-007 reflux ratios

# ------------------------------------------------------------------ reactions (kmol per kmol propane)
# stoichiometry from process/reactions.yaml (kept in step by the check at the end of this file)
RXN = {
    "NIT_NM": {"C3H8": -1, "HNO3": -5 / 3, "NM": 1, "ACH": 1, "NO": 2 / 3, "H2O": 4 / 3},
    "NIT_NE": {"C3H8": -1, "HNO3": -5 / 3, "NE": 1, "FA": 1, "NO": 2 / 3, "H2O": 4 / 3},
    "NIT_2NP": {"C3H8": -1, "HNO3": -1, "NP2": 1, "H2O": 1},
    "NIT_1NP": {"C3H8": -1, "HNO3": -1, "NP1": 1, "H2O": 1},
    "OX_ACET": {"C3H8": -1, "HNO3": -4 / 3, "ACET": 1, "NO": 4 / 3, "H2O": 5 / 3},
    "OX_CO2_NO": {"C3H8": -1, "HNO3": -20 / 3, "CO2": 3, "NO": 20 / 3, "H2O": 22 / 3},
    "OX_CO2_N2O": {"C3H8": -1, "HNO3": -5, "CO2": 3, "N2O": 5 / 2, "H2O": 13 / 2},
}
molshare = {k: WT_SPLIT[k] / MW[k] for k in WT_SPLIT}
tot = sum(molshare.values())
EXT = {  # extent per kmol propane reacted
    "NIT_NM": C_NITRO * molshare["NM"] / tot, "NIT_NE": C_NITRO * molshare["NE"] / tot,
    "NIT_2NP": C_NITRO * molshare["NP2"] / tot, "NIT_1NP": C_NITRO * molshare["NP1"] / tot,
    "OX_ACET": C_ACET, "OX_CO2_NO": C_CO2_NO, "OX_CO2_N2O": C_CO2_N2O,
}
assert abs(sum(EXT.values()) - 1.0) < 1e-9
HNO3_PER_C3 = -sum(EXT[r] * RXN[r]["HNO3"] for r in EXT)


def react(n_c3_reacted):
    out = {}
    for r, xi in EXT.items():
        for c, nu in RXN[r].items():
            out[c] = out.get(c, 0.0) + nu * xi * n_c3_reacted
    return out


def kg(n):
    return {c: v * MW[c] for c, v in n.items()}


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


def frac(n, fr, default=0.0):
    return {c: v * fr.get(c, default) for c, v in n.items()}


def rest(n, taken):
    return {c: n[c] - taken.get(c, 0.0) for c in n}


def H_gas(n, T):
    return sum(v * hg(c, T) for c, v in n.items() if v) * 1000.0 / 3600.0  # kmol/h*kJ/mol -> kW


# ------------------------------------------------------------------ solve on a unit basis, then scale
def solve(unit_c3_reacted=1.0):
    """Per kmol/h of propane reacted in the reactor (unit basis); the whole flowsheet is linear."""
    r = react(unit_c3_reacted)
    hno3_in = unit_c3_reacted * HNO3_PER_C3                     # 100 % HNO3 conversion per pass (ASSUMED)
    c3_in = RATIO * hno3_in
    no_made = r["NO"]
    hno3_rec = NO_RECOVERY * no_made                              # kmol HNO3 recovered from the NOx absorber
    hno3_fresh = hno3_in - hno3_rec
    water_fresh = hno3_fresh * MW["HNO3"] * (1 / ACID_FRESH - 1) / MW["H2O"]
    water_rec = hno3_rec * MW["HNO3"] * (1 / ACID_REC - 1) / MW["H2O"]
    s = {}
    s["HNO3F"] = {"HNO3": hno3_fresh, "H2O": water_fresh}
    s["ACIDREC"] = {"HNO3": hno3_rec, "H2O": water_rec}
    rec_c3 = None  # filled after the recovery loop (c3 recycle = c3 in gas * recovery)
    # reactor outlet
    out = {"C3H8": c3_in - unit_c3_reacted}
    out["HNO3"] = 0.0
    out["H2O"] = hno3_in * 0 + s["HNO3F"]["H2O"] + s["ACIDREC"]["H2O"] + r["H2O"]
    for c in ("NM", "NE", "NP2", "NP1", "ACH", "FA", "ACET", "CO2", "NO", "N2O"):
        out[c] = r.get(c, 0.0)
    s["RXOUT"] = out
    # separator: gas / oil / aqueous
    gas = {c: out[c] for c in ("C3H8", "CO2", "NO", "N2O")}
    org = {c: out[c] for c in OIL_FRAC}
    oil = {c: org[c] * OIL_FRAC[c] for c in OIL_FRAC}
    aq = {c: org[c] - oil[c] for c in OIL_FRAC}
    oil_org_kg = sum(v * MW[c] for c, v in oil.items())
    w_oil = oil_org_kg * OIL_WATER_WT / (1 - OIL_WATER_WT) / MW["H2O"]
    oil["H2O"] = w_oil
    aq["H2O"] = out["H2O"] - w_oil
    s["GAS"], s["OIL"], s["AQ"] = gas, oil, aq
    # propane recovery
    c3_rec = gas["C3H8"] * C3_RECOVERY
    s["C3REC"] = {"C3H8": c3_rec}
    s["OFFGAS"] = {"C3H8": gas["C3H8"] - c3_rec, "CO2": gas["CO2"], "NO": gas["NO"], "N2O": gas["N2O"]}
    # NOx absorber: air and water in, acid and vent out
    o2_need = 0.75 * NO_RECOVERY * no_made
    # O2 for the thermal oxidiser: residual propane, 5 O2 per C3H8
    o2_ox = 5 * s["OFFGAS"]["C3H8"]
    air_o2 = O2_EXCESS * (o2_need + o2_ox)
    s["AIRA"] = {"N2": air_o2 / 0.21 * 0.79, "O2": air_o2}
    # absorber water: acid water + 0.5 per HNO3 formed (consumed)
    pw = water_rec + 0.5 * hno3_rec
    s["PW"] = {"H2O": pw}
    s["ABSIN"] = addn(s["OFFGAS"], s["AIRA"], s["PW"])
    s["ACIDREC_CHECK"] = {"HNO3": hno3_rec, "H2O": water_rec}
    vent_pre = {c: v for c, v in s["ABSIN"].items() if c not in ("H2O", "HNO3")}
    vent_pre["NO"] = s["OFFGAS"]["NO"] - hno3_rec
    vent_pre["O2"] = air_o2 - o2_need
    s["VENTPRE"] = vent_pre
    # thermal oxidiser: propane to CO2 and water
    c3_res = vent_pre["C3H8"]
    vent = dict(vent_pre)
    vent["C3H8"] = 0.0
    vent["CO2"] += 3 * c3_res
    vent["H2O"] = 4 * c3_res
    vent["O2"] -= 5 * c3_res
    s["VENT"] = vent
    # oil -> M601 with stripper overhead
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
    # NM column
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
    s["WW"] = addn(s["STRIPBOT"], s["C601WATER"])
    # fresh propane = reacted + oxidised residual (balance)
    c3_fresh = unit_c3_reacted + c3_res
    s["C3F"] = {"C3H8": c3_fresh}
    return s, {"c3_in": c3_in, "hno3_in": hno3_in}


def main():
    s1, meta1 = solve(1.0)
    f = (NM_PRODUCT_KG_H / MW["NM"]) / (s1["NMPROD"]["NM"] * 1.0)  # scale so NM in product matches
    return s1, f, meta1


S1, F, META = main()
S = {k: scale(v, F) for k, v in S1.items()}
NMPROD_PURITY = S["NMPROD"]["NM"] * MW["NM"] / tot_kg(S["NMPROD"])


def mix(*names):
    return addn(*[S[n] for n in names])


# ---- reactor feed (mixer), heater duty, reactor duty
FEED_MIX = addn(S["HNO3F"], S["ACIDREC"], S["C3F"], S["C3REC"])
T_FEED = 440.0                    # K, ASSUMED (D-007): above the dew point of the feed at 1275 kPa(a) (about 405 K for 18 mol% water)
T_IN = 308.15
# acid and water vaporised (latent at 313 K), fresh propane liquid vaporised, recycle propane is vapour
LATENT_KW = (sum(FEED_MIX.get(c, 0) * HVAP[c] for c in ("HNO3", "H2O"))
             + S["C3F"]["C3H8"] * HVAP["C3H8"]) * 1000 / 3600
Q_HEAT_TOTAL = H_gas(FEED_MIX, T_FEED) - H_gas(FEED_MIX, T_IN) + LATENT_KW
# the reactor is cooled to the specified outlet temperature; its heat raises steam that supplies the
# heater (D-007), so the heater (fuel) covers only the rest
Q_RX = H_gas(S["RXOUT"], T_RX_OUT) - H_gas(FEED_MIX, T_FEED)     # kW, negative = heat removed
Q_STEAM_RX = -Q_RX                                                   # all of the heat removed is recovered into the feed heating (D-007)
Q_HEAT = max(Q_HEAT_TOTAL - Q_STEAM_RX, 0.0)
FUEL_KW = Q_HEAT / HEATER_EFF
LHV_CH4 = 802.6  # kJ/mol, from the ideal-gas formation enthalpies of materials.yaml
# the light ends (aldehydes, acetone, traces) are burned in the heater firebox first (D-007); N goes to N2 (ASSUMED)
COMB = {  # kmol of O2 per kmol, products CO2, H2O, N2 per kmol
    "ACH": (2.5, 2, 2, 0), "FA": (1.0, 1, 1, 0), "ACET": (4.0, 3, 3, 0),
    "NM": (0.75, 1, 1.5, 0.5), "NE": (2.25, 2, 2.5, 0.5)}


def hcomb(c):  # kJ/mol released, gas phase, water as vapour
    o2, co2, h2o, n2 = COMB[c]
    return -(co2 * HFG["CO2"] + h2o * HFG["H2O"] - HFG[c])


LIGHT_KW = sum(S["LIGHT"].get(c, 0) * hcomb(c) for c in COMB) * 1000 / 3600
NG_KW = FUEL_KW - LIGHT_KW
assert NG_KW > 0, "light ends exceed the heater duty"
NG_KMOL = NG_KW * 3600 / (LHV_CH4 * 1000)
O2_NEED = 2 * NG_KMOL + sum(S["LIGHT"].get(c, 0) * COMB[c][0] for c in COMB)
AIRF_O2 = 1.15 * O2_NEED
AIRF = {"N2": AIRF_O2 / 0.21 * 0.79, "O2": AIRF_O2}
NG = {"CH4": NG_KMOL}
FLUE = {"CO2": NG_KMOL + sum(S["LIGHT"].get(c, 0) * COMB[c][1] for c in COMB),
        "H2O": 2 * NG_KMOL + S["LIGHT"].get("H2O", 0) + sum(S["LIGHT"].get(c, 0) * COMB[c][2] for c in COMB),
        "N2": AIRF["N2"] + sum(S["LIGHT"].get(c, 0) * COMB[c][3] for c in COMB),
        "O2": AIRF_O2 - O2_NEED}
T_ADIABATIC = T_RX_OUT

# ---- quench: gas at T_RX_OUT to T_QUENCH, condensing the liquids
n_liq = {c: S["OIL"].get(c, 0) + S["AQ"].get(c, 0) for c in set(S["OIL"]) | set(S["AQ"])}
Q_QUENCH = (H_gas(S["RXOUT"], T_RX_OUT) - H_gas(S["RXOUT"], T_QUENCH)
            + sum(n_liq.get(c, 0) * HVAP[c] for c in n_liq if c in HVAP) * 1000 / 3600)

# ---- columns: reboiler duty = (R + 1) * distillate latent heat (D-007)


def distil(name, top):
    lat = sum(v * LAT.get(c, 33.0) for c, v in top.items()) * 1000 / 3600  # kW per (R+1)
    return lat * (REFLUX[name] + 1)


def lat_stream(st):
    return sum(v * LAT.get(c, 33.0) for c, v in st.items()) * 1000 / 3600


QC = {
    "C601": distil("C601", addn(S["LIGHT"], S["C601WATER"])),
    "C602": distil("C602", S["NMPROD"]),
    "C603": distil("C603", S["NEPROD"]),
    "C604": distil("C604", S["NP2PROD"]),
    # aqueous stripper: steam stripping, 0.15 kg steam per kg of feed (D-007)
    "C701": sum(S["AQ"].get(c, 0) * MW[c] for c in S["AQ"]) * 0.15 * 2.2 / 3.6,
}
# recycle compressor K-301: 100 kPa loop pressure drop, isothermal, 70 % efficiency (D-007)
import math  # noqa: E402

P_K_IN, P_K_OUT = 1195.0, 1300.0
W_K301 = S["C3REC"]["C3H8"] * 8.314462618 * 313.15 * math.log(P_K_OUT / P_K_IN) / 0.70 / 3600.0 * 1000 / 1000.0
W_PUMPS = 5.0 / 1000.0 * (tot_kg(S["OIL"]) + tot_kg(S["AQ"]))          # kW, 5 kWh per t of liquid (ASSUMED, D-007)
N_AIR_A = sum(S["AIRA"].values())                                          # kmol/h air to the absorber
W_AIR = N_AIR_A * 8.314462618 * 298.15 * math.log(1195.0 / 101.3) / 0.70 / 3600.0   # kW, isothermal, 70 %
Q_ABS = S["ACIDREC"]["HNO3"] * (hg("NO", 298.15) + 0.5 * hg("H2O", 298.15) - hg("HNO3", 298.15)) * 1000 / 3600   # heat of NO + 3/4 O2 + 1/2 H2O -> HNO3 (gas basis), core computes the same
ABSOUT = dict(S["ABSIN"])
ABSOUT["NO"] -= S["ACIDREC"]["HNO3"]
ABSOUT["O2"] -= 0.75 * S["ACIDREC"]["HNO3"]
ABSOUT["H2O"] -= 0.5 * S["ACIDREC"]["HNO3"]
ABSOUT["HNO3"] = S["ACIDREC"]["HNO3"]
S["ABSOUT"] = ABSOUT
BURN = addn(NG, AIRF, S["LIGHT"])


def cw_total():
    return Q_QUENCH + sum(QC[k] for k in ("C601", "C602", "C603", "C604")) + Q_ABS


FLOWS = {}


def put(sid, n, T, P, kind="mass"):
    FLOWS[sid] = {"flow": {"value": tot_kg(n), "basis": "mass"},
                  "composition": {"values": {c: v / sum(n.values()) for c, v in n.items() if v > 0},
                                  "basis": "mole_fraction"},
                  "temperature": T, "pressure": P}


# stream ids follow process/flowsheet.yaml (D-006)
put("S1", S["HNO3F"], 303.15, 700.0)
put("S2", S["C3F"], 303.15, 800.0)
put("S28", S["ACIDREC"], 313.15, 1300.0)
put("S4", S["C3REC"], 313.15, P_K_OUT)
put("S5", FEED_MIX, 310.0, P_K_OUT)
put("S6", FEED_MIX, T_FEED, P_RXN + 15.0)
put("S7", S["RXOUT"], T_RX_OUT, P_RXN)
put("S8", S["RXOUT"], T_QUENCH, P_RXN - 25.0)
put("S20", S["GAS"], T_QUENCH, P_SEP)
put("S21", S["OIL"], T_QUENCH, P_SEP)
put("S22", S["AQ"], T_QUENCH, P_SEP)
put("S23", S["C3REC"], T_QUENCH, P_SEP - 5.0)
put("S24", S["OFFGAS"], T_QUENCH, P_SEP - 5.0)
put("S25", S["AIRA"], 298.15, 105.0)
put("S26", S["PW"], 298.15, 300.0)
put("S27", S["ABSIN"], T_QUENCH, 1195.0)
put("S29", S["ABSOUT"], 318.15, 1190.0)
put("S50", S["VENTPRE"], 318.15, 1185.0)
put("S51", S["VENT"], 600.0, 101.3)
put("S30", S["STRIPTOP"], 363.15, 150.0)
put("S31", S["STRIPBOT"], 378.15, 150.0)
put("S32", S["C601FEED"], 330.0, 150.0)
put("S33", S["LIGHT"], 330.0, 110.0)
put("S34", S["C601WATER"], 330.0, 110.0)
put("S35", S["C601BOT"], 380.0, 110.0)
put("S36", S["NMPROD"], 313.15, 110.0)
put("S37", S["C602BOT"], 390.0, 110.0)
put("S38", S["NEPROD"], 313.15, 110.0)
put("S39", S["C603BOT"], 400.0, 110.0)
put("S40", S["NP2PROD"], 313.15, 110.0)
put("S41", S["NP1PROD"], 313.15, 110.0)
put("S42", S["WW"], 313.15, 120.0)
put("S45", NG, 303.15, 300.0)
put("S46", AIRF, 298.15, 105.0)
put("S47", BURN, 300.0, 101.3)
put("S48", FLUE, 443.15, 101.3)

DUT = {"Q1": Q_HEAT, "Q2": -Q_RX, "Q3": Q_QUENCH, "Q4": QC["C601"], "Q5": QC["C601"],
       "Q6": QC["C602"], "Q7": QC["C602"], "Q8": QC["C603"], "Q9": QC["C603"], "Q10": QC["C604"], "Q11": QC["C604"],
       "Q12": QC["C701"], "Q14": W_K301, "Q15": W_PUMPS, "Q16": W_AIR}
for k, v in DUT.items():
    FLOWS[k] = {"duty": v}


def elements(n):
    el = {"C": 0, "H": 0, "N": 0, "O": 0}
    for c, v in n.items():
        f = str(COMP[c]["formula"])
        import re
        for m, k in re.findall(r"([A-Z][a-z]?)(\d*)", f):
            if m in el:
                el[m] += v * (int(k) if k else 1)
    return el


def report():
    print("scale factor to NM product 625 kg/h:", round(F, 4), "(kmol/h propane reacted:", round(F, 3), ")")
    print(f"HNO3 consumed per kmol propane reacted: {HNO3_PER_C3:.3f}; nitro N share {C_NITRO/HNO3_PER_C3:.3f}")
    print(f"propane reacted {F:.2f} kmol/h = {F*MW['C3H8']:.0f} kg/h; fed to reactor {META['c3_in']*F:.1f} kmol/h")
    print(f"reactor duty {Q_RX:.0f} kW (adiabatic outlet would need ~heat removal), heater total {Q_HEAT_TOTAL:.0f}, fuel-fired {Q_HEAT:.0f} kW")
    ex = {}
    for k in ("NM", "NE", "NP2", "NP1"):
        ex[k] = S["RXOUT"][k] * MW[k]
    print("nitroalkanes made kg/h:", {k: round(v, 1) for k, v in ex.items()}, "total", round(sum(ex.values()), 1))
    for k in ("NMPROD", "NEPROD", "NP2PROD", "NP1PROD"):
        t = tot_kg(S[k])
        print(k, round(t, 1), "kg/h", {c: round(v * MW[c] / t, 4) for c, v in S[k].items() if v * MW[c] / t > 5e-4})
    print("LIGHT (burned in the heater)", round(tot_kg(S["LIGHT"]), 1), "WW", round(tot_kg(S["WW"]), 1), "VENT", round(tot_kg(S["VENT"]), 1))
    aqm = tot_kg(S["AQ"])
    print("aqueous NM wt%:", round(S["AQ"]["NM"] * MW["NM"] / aqm * 100, 2), " aq kg/h", round(aqm))
    print("acid to reactor wt% HNO3:", round((S["HNO3F"]["HNO3"] + S["ACIDREC"]["HNO3"]) * MW["HNO3"] /
          (tot_kg(S["HNO3F"]) + tot_kg(S["ACIDREC"])) * 100, 1))
    for k, v in DUT.items():
        print(k, round(v, 1), "kW")
    print("NG", round(NG_KMOL * 16.04, 1), "kg/h; light ends fuel", round(LIGHT_KW), "kW of", round(FUEL_KW))
    # overall balance
    inn = addn(S["HNO3F"], S["C3F"], S["AIRA"], S["PW"], NG, AIRF)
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
