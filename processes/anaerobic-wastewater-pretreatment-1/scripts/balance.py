"""Mass, COD and heat balance of the UASB pretreatment plant, design case.

Run with `cheme run scripts/balance.py` in the process folder. It prints the balance and, with
the environment variable BALANCE_OUTPUT set, writes every value process/flowsheet.yaml cites from
it (library ADR 0027, contract balance-output/1).

Core has no anaerobic digestion model, so this script turns the measured influent of a brewery and
the COD removal of its full-scale UASB reactor (SRC-1) into what the flowsheet carries: model
components with a stated COD, the conversions of lumped reactions, the split of the reactor
outlet between biogas, effluent and excess sludge (Henry's law and the carbonate equilibrium), the
caustic soda and urea doses, the share of the biogas the boiler needs, and the power. Every input
is sourced (SRC-n, DESIGN.md) or ASSUMED.
"""

from __future__ import annotations

import json
import math
import os
from pathlib import Path

# --- molar masses, g/mol (IUPAC 2021 abridged standard atomic weights, as process/materials.yaml) ---
A = {"H": 1.008, "C": 12.011, "N": 14.007, "O": 15.999, "Na": 22.990, "P": 30.974, "S": 32.06, "Fe": 55.845, "Ar": 39.95}
F = {
    "H2O": {"H": 2, "O": 1},
    "SUB": {"C": 6, "H": 12, "O": 6},          # soluble organics other than protein, as glucose
    "XS": {"C": 6, "H": 10, "O": 5},           # particulate organics, as anhydroglucose
    "PROT": {"C": 5, "H": 7, "N": 1, "O": 2},  # protein
    "HAC": {"C": 2, "H": 4, "O": 2},           # volatile fatty acids, as acetic acid
    "NAAC": {"C": 2, "H": 3, "Na": 1, "O": 2},
    "BIO": {"C": 5, "H": 7, "N": 1, "O": 2},   # anaerobic biomass
    "NH3": {"N": 1, "H": 3},
    "UREA": {"C": 1, "H": 4, "N": 2, "O": 1},
    "H3PO4": {"H": 3, "P": 1, "O": 4},
    "ALK": {"Na": 1, "H": 1, "C": 1, "O": 3},  # bicarbonate alkalinity, as NaHCO3
    "NA2SO4": {"Na": 2, "S": 1, "O": 4},
    "NAOH": {"Na": 1, "O": 1, "H": 1},
    "CO2": {"C": 1, "O": 2},
    "CH4": {"C": 1, "H": 4},
    "H2S": {"H": 2, "S": 1},
    "SO2": {"S": 1, "O": 2},
    "O2": {"O": 2},
    "N2": {"N": 2},
    "AR": {"Ar": 1},
    "FEOOH": {"Fe": 1, "O": 2, "H": 1},
    "FE2S3": {"Fe": 2, "S": 3},
}
M = {c: sum(n * A[e] for e, n in f.items()) for c, f in F.items()}


def cod(c: str) -> float:
    """kg O2 per kg to CO2, H2O, NH3, and H2S to sulfate (the COD convention)."""
    f = F[c]
    n = f.get("C", 0) + f.get("H", 0) / 4 - f.get("O", 0) / 2 - 3 * f.get("N", 0) / 4
    return n * M["O2"] / M[c]


COD = {c: cod(c) for c in ("SUB", "XS", "PROT", "HAC", "BIO", "CH4")}
COD["NAAC"] = 2 * M["O2"] / M["NAAC"]
COD["H2S"] = 2 * M["O2"] / M["H2S"]
N_FRAC = A["N"] / M["BIO"]

# --- influent (SRC-1 Table I: means of 14 samples of a brewery's combined wastewater) --------------
Q = 125.0                 # m3/h, 3000 m3/d: ASSUMED, inside the 2720 to 5780 m3/d of a brewery (SRC-3 slide 14); D-002
RHO = 1000.0              # kg/m3, the LCI convention (1 m3 = 1000 kg), as utility-wwtp
COD_T, COD_S = 5340.97, 3902.28   # g/m3, total and soluble
PROTEIN = 273.47          # g/m3
NH3N = 8.62               # g N/m3
PO4 = 23.71               # g/m3, orthophosphate, read as PO4 (the source does not say; D-002)
T_IN = 273.15 + 27.90     # K
ALK_IN = 500.0            # g CaCO3/m3: the lowest value measured (range 500 to 10000, mean 2450 +- 3034); D-005
SO4 = 50.0                # g/m3, ASSUMED: not in the source (D-006)

# --- treatment ---------------------------------------------------------------------------------------
REMOVAL = 0.79            # total COD removal of the same brewery's UASB reactor (SRC-1 Table II)
PREACID = 0.40            # share of SUB fermented to acetic acid in the equalisation tank, ASSUMED (D-003)
X_VFA = 0.95              # conversion of acetate in the UASB reactor, ASSUMED (D-004)
Y_BIO = 0.05              # kg VSS per kg COD fed: 5 kg sludge per 100 kg COD (SRC-3 slide 6), D-004
VSS_EFF = 100.0           # g/m3 of biomass washed out with the effluent, ASSUMED (D-004)
SLUDGE_VSS = 0.040        # kg VSS per kg of excess sludge: 35 to 40 kg VSS/m3 average in the reactor (SRC-3 slide 23)
NH4_RES = 10.0            # g N/m3 left in the effluent, ASSUMED (D-005): sets the urea dose
PH = 6.8                  # reactor, ASSUMED inside the 6.5 to 7.5 of SRC-2 Table 3.109 (D-005)
T_R = 273.15 + 35.0       # K, inside 20 to 40 degC (SRC-2 Table 3.109), D-003
P_GAS = 103.0             # kPa(a) in the gas collectors, ASSUMED
NAOH_W = 0.50             # caustic soda 50 wt%

# --- gas-liquid equilibrium at 35 degC (D-006): Henry's constants at 298.15 K and temperature
# coefficients d ln kH / d(1/T), rounded values of Sander (2015), SRC-6 -----------------------------
KH = {"CH4": (1.4e-5, 1900.0), "CO2": (3.3e-4, 2400.0), "H2S": (1.0e-3, 2100.0)}   # mol/(m3 Pa), K
PK1 = 6.31                # CO2(aq)/HCO3- at 35 degC, zero ionic strength (USGS phreeqc.dat, SRC-7)
PKS = 6.82                # H2S/HS- at 35 degC, zero ionic strength (USGS phreeqc.dat, SRC-7)
S_CH4 = 1.5               # dissolved methane over its Henry equilibrium, ASSUMED (D-007)

# --- gas line and energy ----------------------------------------------------------------------------
LEAK = 0.05               # of the biogas: IPCC 2006 default for unintentional leakage of digesters (SRC-5), D-007
DESULF = 0.99             # H2S taken by the iron hydroxide bed, ASSUMED (D-008)
FE_USE = 0.50             # share of the iron hydroxide used up when the bed is changed, ASSUMED (D-008)
FLARE = 0.98              # destruction in the flare (US EPA AP-42 13.5, as utility-flare), D-008
X_BOILER = 0.99           # methane burnt in the boiler, ASSUMED (D-008; as cyanocobalamin-1's biogas boiler)
AIR = {"O2": 0.20946, "N2": 0.78084, "AR": 0.00934}   # mole fractions, dry air
EXC_B, EXC_F = 1.15, 1.5  # air over stoichiometric: boiler and flare, ASSUMED
T_FLUE, T_AMB = 423.15, 288.15   # K, ASSUMED
LOSS_B = 0.02             # boiler and hot-water circuit loss to the ambient, of the duty, ASSUMED
U_WALL, T_COLD = 0.35, 283.15    # W/(m2 K) insulated wall (as biogas-1 D-008) and annual mean ambient, ASSUMED
CP_W = 4.18               # kJ/(kg K), water
DHV = 2418.0              # kJ/kg, water at 35 degC (IAPWS-95)
PSAT35 = 5.629            # kPa, water at 35 degC (IAPWS-95)
R_GAS = 8.31446
# ideal-gas data as process/materials.yaml: dHf_298 J/mol and cp/R polynomial
IG = {
    "H2O": (-241822.0, (4.395, -0.004186, 1.405e-05, -1.564e-08, 6.32e-12)),
    "CH4": (-74534.0, (4.568, -0.008975, 3.631e-05, -3.407e-08, 1.091e-11)),
    "CO2": (-393474.0, (3.259, 0.001356, 1.502e-05, -2.374e-08, 1.056e-11)),
    "O2": (0.0, (3.63, -0.001794, 6.58e-06, -6e-09, 1.79e-12)),
    "N2": (0.0, (3.539, -0.000261, 7e-08, 1.57e-09, -9.9e-13)),
    "AR": (0.0, (2.5, 0.0, 0.0, 0.0, 0.0)),
    "H2S": (-20600.0, (4.266, -0.003438, 1.319e-05, -1.331e-08, 4.88e-12)),
    "SO2": (-296800.0, (4.417, -0.002234, 2.344e-05, -3.271e-08, 1.393e-11)),
}
LHV_CH4 = (IG["CO2"][0] + 2 * IG["H2O"][0] - IG["CH4"][0]) / -M["CH4"] / 1000   # MJ/kg

# --- reactor and pumps -------------------------------------------------------------------------------
HRT = 12.0                # h, the upper end of 4 to 12 h (SRC-2 Table 3.107), D-004
H_LIQ = 7.0               # m liquid depth, ASSUMED (D-004)
N_R = 2                   # reactors in parallel, ASSUMED
HRT_EQ, H_EQ = 6.0, 6.0   # h and m, equalisation and preacidification tank, ASSUMED (D-003)
HEAD_1, HEAD_2, ETA, G = 8.0, 14.0, 0.60, 9.80665   # m, influent and reactor feed pumps with the heater; ASSUMED (D-009)
MIX = 5.0                 # W/m3 in the equalisation tank, ASSUMED
DP_GAS, ETA_FAN = 8.0, 0.5       # kPa over the biogas blower, ASSUMED
P_AUX = 4.0               # kW: boiler fan, hot-water and dosing pumps, instruments, ASSUMED


def h_ig(c: str, t: float) -> float:
    dh, a = IG[c]
    f = lambda x: sum(k * x ** (i + 1) / (i + 1) for i, k in enumerate(a))  # noqa: E731
    return dh + R_GAS * (f(t) - f(298.15))


def henry(gas: str, t: float) -> float:
    k, b = KH[gas]
    return k * math.exp(b * (1 / t - 1 / 298.15))


def react(n: dict, key: str, x_mol: float, nu: dict) -> None:
    """Advance a reaction by x_mol of its key (kmol)."""
    for c, v in nu.items():
        n[c] = n.get(c, 0.0) + v * x_mol / -nu[key]


R = {
    "ACID": {"SUB": -1, "HAC": 3},
    "NEUT": {"NAOH": -1, "HAC": -1, "NAAC": 1, "H2O": 1},
    "CARB": {"NAOH": -1, "CO2": -1, "ALK": 1},   # caustic beyond the acid; none in the design case (D-005)
    "HYDR": {"UREA": -1, "H2O": -1, "NH3": 2, "CO2": 1},
    "METS": {"SUB": -1, "CH4": 3, "CO2": 3},
    "GROW": {"SUB": -5, "NH3": -6, "BIO": 6, "H2O": 18},
    "METX": {"XS": -1, "H2O": -1, "CH4": 3, "CO2": 3},
    "METP": {"PROT": -2, "H2O": -6, "CH4": 5, "CO2": 5, "NH3": 2},
    "METH": {"HAC": -1, "CH4": 1, "CO2": 1},
    "METN": {"NAAC": -1, "H2O": -1, "CH4": 1, "ALK": 1},
    "SRED": {"NA2SO4": -1, "HAC": -1, "ALK": 2, "H2S": 1},
    "DSUL": {"FEOOH": -2, "H2S": -3, "FE2S3": 1, "H2O": 4},
    "COMB": {"CH4": -1, "O2": -2, "CO2": 1, "H2O": 2},
    "OXS": {"H2S": -2, "O2": -3, "SO2": 2, "H2O": 2},
}


def liquid(naoh: float, urea: float, x: float) -> dict:
    """The equalisation tank and the UASB reactor, kmol/h, for a caustic and urea dose (kmol/h)
    and a conversion x of the organics SUB, XS and PROT in the reactor."""
    inf = {
        "PROT": PROTEIN,
        "SUB": (COD_S - PROTEIN * COD["PROT"]) / COD["SUB"],
        "XS": (COD_T - COD_S) / COD["XS"],
        "NH3": NH3N * M["NH3"] / A["N"],
        "H3PO4": PO4 * M["H3PO4"] / (A["P"] + 4 * A["O"]),
        "ALK": ALK_IN / 100.086 * 2 * M["ALK"],
        "NA2SO4": SO4 * M["NA2SO4"] / (A["S"] + 4 * A["O"]),
    }
    inf["H2O"] = RHO * 1000 - sum(inf.values())
    n = {c: g * Q / 1000 / M[c] for c, g in inf.items()}
    n["NAOH"], n["UREA"] = naoh, urea
    n["H2O"] += naoh * M["NAOH"] * (1 / NAOH_W - 1) / M["H2O"]
    react(n, "SUB", PREACID * n["SUB"], R["ACID"])
    # caustic neutralises the acid, except what the sulfate reduction takes within X_VFA; any caustic
    # beyond that stays NAOH in the tank and becomes bicarbonate with the reactor's CO2 (CARB below)
    react(n, "NAOH", min(n["NAOH"], n["HAC"] - n["NA2SO4"] / X_VFA), R["NEUT"])
    react(n, "UREA", n["UREA"], R["HYDR"])
    tank = dict(n)
    bio = Y_BIO * COD_T * Q / 1000 / M["BIO"]              # kmol/h of biomass formed
    x_grow = bio * 5 / 6 / tank["SUB"]                     # share of SUB to biomass
    x_sred = tank["NA2SO4"] / tank["HAC"]                  # all sulfate reduced
    conv = {"METS": x - x_grow, "GROW": x_grow, "METX": x, "METP": x, "METH": X_VFA - x_sred, "SRED": 1.0, "METN": X_VFA}
    key = {"METS": "SUB", "GROW": "SUB", "METX": "XS", "METP": "PROT", "METH": "HAC", "SRED": "NA2SO4", "METN": "NAAC"}
    for k, v in conv.items():
        react(n, key[k], v * tank[key[k]], R[k])
    react(n, "NAOH", n["NAOH"], R["CARB"])
    return {"inf": inf, "tank": tank, "out": n, "conv": conv}


def flash(out: dict) -> dict:
    """Biogas at P_GAS, saturated with water, in equilibrium with the effluent at PH and T_R."""
    vol = Q                                                # m3/h of liquid (sludge draw-off included)
    p_dry = (P_GAS - PSAT35) * 1000
    y = {"CH4": 0.7, "CO2": 0.299, "H2S": 0.001}
    hs = 10 ** (PH - PKS)
    for _ in range(200):
        aq = {g: henry(g, T_R) * y[g] * p_dry for g in y}  # mol/m3
        liq = {
            "CH4": S_CH4 * aq["CH4"],
            "H2S": aq["H2S"] * (1 + hs),
            # free CO2; the bicarbonate paired with ammonium, less what acetic acid and HS- take (D-005)
            "CO2": aq["CO2"] + (out["NH3"] - out["HAC"]) * 1000 / vol - aq["H2S"] * hs,
        }
        gas = {g: out[g] - liq[g] * vol / 1000 for g in y}
        s = sum(gas.values())
        y = {g: 0.5 * y[g] + 0.5 * gas[g] / s for g in y}
    # charge balance: bicarbonate at PH against the sodium alkalinity and the ammonium
    hco3 = aq["CO2"] * 10 ** (PH - PK1)
    have = (out["ALK"] + out["NH3"] - out["HAC"]) * 1000 / vol - aq["H2S"] * hs
    return {"y": y, "liq": liq, "gas": gas, "water": s * PSAT35 / (P_GAS - PSAT35), "hco3": hco3, "short": hco3 - have}


def total_cod(n: dict, only=None) -> float:
    return sum(n.get(c, 0.0) * M[c] * COD[c] for c in COD if only is None or c in only)


def check_flows(r: dict) -> None:
    """Refuse a solved balance with a negative (or undefined) component flow, kmol/h."""
    bad = [f"{part} {c} {v:.4g}" for part in ("inf", "tank", "out", "liq", "gas")
           for c, v in r[part].items() if not v >= -1e-9]   # -1e-9: rounding of a flow used up
    if bad:
        raise ValueError(f"negative component flow at pH {PH}, alkalinity {ALK_IN} g CaCO3/m3: {', '.join(bad)}")


def design() -> dict:
    load = COD_T * Q / 1000                                # kg COD/h
    naoh, urea, x = 1.0, 0.02, 0.8
    for _ in range(300):
        r = liquid(naoh, urea, x)
        o = r["out"]
        fl = flash(o)
        naoh = max(0.0, naoh + 0.5 * fl["short"] * Q / 1000 / X_VFA)
        urea = max(0.0, urea + 0.5 * (NH4_RES * Q / 1000 / A["N"] - o["NH3"]) / 2)
        eff = total_cod(o, ("SUB", "XS", "PROT", "HAC", "NAAC")) + VSS_EFF * COD["BIO"] * Q / 1000
        x += 0.5 * (eff / load - (1 - REMOVAL)) / 0.7
    r.update(fl, naoh=naoh, urea=urea, x=x, load=load, eff_org=eff)
    check_flows(r)                                         # the solved state; iterates may pass through others
    # reactor outlet: gas, effluent and excess sludge
    bio = o["BIO"] * M["BIO"]
    r["bio"], r["vss_sludge"] = bio, bio - VSS_EFF * Q / 1000
    s_bio = r["vss_sludge"] / bio
    sludge = r["vss_sludge"] / SLUDGE_VSS
    s_gas = {g: fl["gas"][g] / o[g] for g in ("CH4", "CO2", "H2S")}
    s_gas["H2O"] = fl["water"] / o["H2O"]
    water = o["H2O"] * M["H2O"] * (1 - s_gas["H2O"])
    s_w = (sludge - r["vss_sludge"]) / water               # share of the liquid leaving with the sludge
    solutes = [c for c in o if c not in ("BIO", "H2O", "CH4", "CO2", "H2S", "NAOH", "UREA", "NA2SO4")]
    s_sl = {"BIO": s_bio, "H2O": s_w * (1 - s_gas["H2O"]), **{c: s_w for c in solutes},
            **{g: s_w * (1 - s_gas[g]) for g in ("CH4", "CO2", "H2S")}}
    r["split_gas"], r["split_sludge"], r["sludge"] = s_gas, s_sl, sludge
    # biogas line, kmol/h
    raw = {**fl["gas"], "H2O": fl["water"]}
    leak = {c: LEAK * v for c, v in raw.items()}
    g = {c: v - leak[c] for c, v in raw.items()}
    feooh = DESULF * g["H2S"] * 2 / 3 / FE_USE             # kmol/h charged
    r["feooh"] = feooh * M["FEOOH"]
    r["raw"], r["leak"] = raw, leak
    clean = dict(g)
    react(clean, "H2S", DESULF * g["H2S"], {"H2S": -3, "H2O": 4})
    r["clean"] = clean
    # heat: feed from the tank to the reactor, wall losses, water evaporated into the biogas
    v_eq, v_r = Q * HRT_EQ, Q * HRT
    area = 0.0
    for v, h, k in ((v_eq, H_EQ, 1), (v_r / N_R, H_LIQ, N_R)):
        a = v / h
        area += k * (2 * a + math.pi * math.sqrt(4 * a / math.pi) * h)
    m_feed = sum(v * M[c] for c, v in r["tank"].items())
    r["q_feed"] = m_feed * CP_W * (T_R - T_IN) / 3600
    r["q_wall"] = area * U_WALL * (T_R - T_COLD) / 1000
    r["q_evap"] = raw["H2O"] * M["H2O"] * DHV / 3600
    r["q_heat"] = r["q_feed"] + r["q_wall"] + r["q_evap"]
    duty = r["q_heat"] / (1 - LOSS_B)
    # combustion of 1 kmol/h of clean biogas
    tot = sum(clean.values())
    zf = {c: v / tot for c, v in clean.items()}

    def burn(x_comb: float, exc: float):
        o2 = exc * (2 * zf["CH4"] + 1.5 * zf["H2S"])
        n = {**zf, "O2": o2, "N2": o2 * AIR["N2"] / AIR["O2"], "AR": o2 * AIR["AR"] / AIR["O2"], "SO2": 0.0}
        air = {c: n[c] for c in ("O2", "N2", "AR")}
        react(n, "CH4", x_comb * zf["CH4"], R["COMB"])
        react(n, "H2S", zf["H2S"], R["OXS"])
        return air, n

    air, flue = burn(X_BOILER, EXC_B)
    hin = sum(v * h_ig(c, T_R) for c, v in zf.items()) + sum(v * h_ig(c, T_AMB) for c, v in air.items())
    hout = sum(v * h_ig(c, T_FLUE) for c, v in flue.items())
    q1 = (hin - hout) / 3600                               # kW per kmol/h
    r["share"] = duty / (q1 * tot)                         # of the clean biogas to the boiler
    assert 0 < r["share"] < 1, "the biogas does not cover the heat"
    r["duty_boiler"], r["loss_boiler"] = duty, duty - r["q_heat"]
    r["eta_boiler"] = q1 / (zf["CH4"] * M["CH4"] * LHV_CH4 / 3.6)
    airf = burn(FLARE, EXC_F)[0]
    kg = lambda d, k: sum(v * M[c] for c, v in d.items()) * k  # noqa: E731
    r["air_boiler"], r["air_flare"] = kg(air, r["share"] * tot), kg(airf, (1 - r["share"]) * tot)
    s = sum(v * M[c] for c, v in AIR.items())
    r["air_w"] = {c: v * M[c] / s for c, v in AIR.items()}
    # power, kW
    r["p_101"] = Q * RHO * G * HEAD_1 / ETA / 3.6e6
    r["p_102"] = Q * RHO * G * HEAD_2 / ETA / 3.6e6
    r["p_mix"] = MIX * v_eq / 1000
    vg = sum(g.values()) * R_GAS * T_R / P_GAS             # m3/h
    r["p_gas"] = vg * DP_GAS / 3600 / ETA_FAN
    r["p_aux"] = P_AUX
    # sizes and checks
    r["v_eq"], r["v_r"], r["area_r"] = v_eq, v_r, v_r / H_LIQ
    r["olr"] = load * 24 / v_r
    r["v_up"] = Q / r["area_r"]
    r["gas_load"] = sum(raw.values()) * R_GAS * T_R / P_GAS / r["area_r"]
    r["ch4_dry"] = fl["y"]["CH4"]
    r["biogas_nm3"] = sum(fl["gas"].values()) * 22.414
    r["ch4_made"] = o["CH4"] * M["CH4"]
    removed = REMOVAL * load
    r["removed"] = removed
    r["ch4_per_cod"] = r["ch4_made"] / removed
    r["ch4_gas_nm3_per_cod"] = fl["gas"]["CH4"] * 22.414 / removed
    # COD balance, kg/h: fed = effluent organics and washed-out biomass + excess sludge biomass +
    # methane (gas, dissolved) + sulfide (sludge liquor inside the effluent term, s_w 0.4 %)
    r["cod"] = {
        "fed": load,
        "effluent": eff,
        "sludge": r["vss_sludge"] * COD["BIO"],
        "methane_gas": fl["gas"]["CH4"] * M["CH4"] * COD["CH4"],
        "methane_dissolved": fl["liq"]["CH4"] * Q / 1000 * M["CH4"] * COD["CH4"],
        "sulfide": o["H2S"] * M["H2S"] * COD["H2S"],
    }
    r["cod"]["residual"] = 2 * r["cod"]["fed"] - sum(r["cod"].values())
    return r


def sig(x: float) -> float:
    return float(f"{x:.7g}")


def outputs(r: dict) -> dict:
    """The values process/flowsheet.yaml cites (streams) in its units and basis."""
    comp = lambda d: {c: sig(v) for c, v in d.items()}  # noqa: E731
    return {
        "S1": {"flow": Q * RHO, "composition": comp({c: g / 1000 / RHO for c, g in r["inf"].items()})},
        "S2": {"flow": sig(r["naoh"] * M["NAOH"] / NAOH_W)},
        "S3": {"flow": sig(r["urea"] * M["UREA"])},
        "S13": {"flow": sig(r["feooh"])},
        "S19": {"flow": sig(r["air_boiler"]), "composition": comp(r["air_w"])},
        "S21": {"flow": sig(r["air_flare"]), "composition": comp(r["air_w"])},
        "Q1": {"duty": sig(r["q_heat"])},
        "Q3": {"duty": sig(r["loss_boiler"])},
        "W1": {"duty": sig(r["p_101"])},
        "W2": {"duty": sig(r["p_mix"])},
        "W3": {"duty": sig(r["p_102"])},
        "W4": {"duty": sig(r["p_gas"])},
        "W5": {"duty": sig(r["p_aux"])},
    }


def write_balance_output(cases):
    """With BALANCE_OUTPUT set, write the values the flowsheet cites from this script as JSON
    (the library's balance-output contract, ADR 0027)."""
    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}", "cases": cases}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


def main() -> None:
    r = design()
    for k, v in r.items():
        print(f"{k:>20}: {({a: float(f'{b:.6g}') for a, b in v.items()} if isinstance(v, dict) else f'{v:.6g}')}")
    write_balance_output({"design": outputs(r)})


if __name__ == "__main__":
    main()
