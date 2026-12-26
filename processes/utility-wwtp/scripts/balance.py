"""Design balance of utility-wwtp: an activated-sludge plant with pre-denitrification (MLE).

Run with `cheme run scripts/balance.py` in the process folder. It prints the design case and,
with the environment variable BALANCE_OUTPUT set, writes every value process/flowsheet.yaml
cites from it (library ADR 0027, contract balance-output/1).

The plant is the IWA Benchmark Simulation Model no. 1 (BSM1, SRC-1): its constant influent,
its five-tank MLE layout and its steady state (SRC-1 Tables 5 to 8), which the library's own
processes/wwtp-mle reproduces with EXPOsan/QSDsan (its inputs/reference-streams.json). Core
has no activated-sludge model, so this script turns BSM1's steady state into what the
flowsheet carries (DESIGN.md D-003, L-2): lumped components (organics as CH2O, biomass as
C5H7NO2, ammonia, nitric acid, phosphoric acid), the conversions of six lumped reactions that
reproduce BSM1's effluent and waste sludge, the IPCC default N2O and CH4 (SRC-3, SRC-4), the
clarifier's splits, the aeration air and the electricity of BSM1's energy conventions
(SRC-1 section 6). Every input is sourced (SRC-n, DESIGN.md) or ASSUMED.
"""

from __future__ import annotations

import json
import os
from pathlib import Path

# --- molar masses, g/mol (IUPAC 2021 standard atomic weights; as process/materials.yaml) ----
M = {"H2O": 18.015, "CH2O": 30.026, "C5H7NO2": 113.116, "NH3": 17.031, "HNO3": 63.012, "H3PO4": 97.994,
     "O2": 31.998, "N2": 28.014, "AR": 39.948, "CO2": 44.009, "CH4": 16.043, "N2O": 44.013, "N": 14.007, "P": 30.974,
     "FeCl3": 162.195, "FePO4": 150.815, "FeH3O3": 106.866, "HCl": 36.458, "NaHCO3": 84.006, "NaCl": 58.44,
     "H2CO3": 62.024}
COD_ORG = M["O2"] / M["CH2O"]          # g COD per g CH2O (CH2O + O2 -> CO2 + H2O)
COD_BIO = 5 * M["O2"] / M["C5H7NO2"]   # g COD per g C5H7NO2 (C5H7NO2 + 5 O2 -> 5 CO2 + NH3 + 2 H2O)
N_BIO = M["N"] / M["C5H7NO2"]          # g N per g C5H7NO2

# --- BSM1 (SRC-1): plant, constant influent and steady state, g/m3 unless stated ---------------
Q_IN, Q_EFF, Q_WAS = 18446.0, 18061.0, 385.0          # m3/d (Tables 5 and 8)
Q_A, Q_R = 55338.0, 18446.0                          # internal recycle and RAS, m3/d (section 2)
V_ANOX, V_AER = (1000.0, 1000.0), (1333.0, 1333.0, 1333.0)
KLA = (240.0, 240.0, 84.0)                           # 1/d, aerated tanks 3 to 5 (section 2)
SO_SAT = 8.0                                         # g O2/m3 (section 2)
SO = (1.72, 2.43, 0.491)                             # g O2/m3 in tanks 3 to 5 (Table 6)
INF = {"SI": 30.0, "SS": 69.5, "XI": 51.2, "XS": 202.32, "XBH": 28.17, "SNH": 31.56, "SND": 6.95, "XND": 10.59}  # Table 5
EFF = {"SI": 30.0, "SS": 0.889, "XI": 4.39, "XS": 0.188, "XBH": 9.78, "XBA": 0.573, "XP": 1.73,
       "SNO": 10.4, "SNH": 1.73, "SND": 0.688, "XND": 0.0135}   # Table 8, discharge
WAS = {"SI": 30.0, "SS": 0.889, "XI": 2247.0, "XS": 96.4, "XBH": 5005.0, "XBA": 293.0, "XP": 884.0,
       "SNO": 10.4, "SNH": 1.73, "SND": 0.688, "XND": 6.90}      # Table 8, underflow
I_XB, I_XP = 0.08, 0.06                              # g N/g COD of biomass and of particulate products, BSM1 Table 2 (influent TKN)
# influent phosphorus: EXPOsan 1.5.3's ASM2d translation of the same influent (S_PO4 9.01 g P/m3
# and ASM2d's default i_P of the particulates), total 12.5256 g P/m3 (SRC-5, D-002)
TP_IN = 12.5256
I_P_BIO, I_P_INERT = 0.02, 0.01                      # g P/g COD: ASM2d defaults in QSDsan 1.5.3 (SRC-5)

# --- chemical phosphorus precipitation (D-008): ferric chloride dosed into the bioreactor ------
# (simultaneous precipitation): 2 FeCl3 + H3PO4 + 3 H2O -> FePO4 + Fe(OH)3 + 6 HCl
P_EFF_LIMIT = 1.0        # g total P per m3 of effluent, an ASSUMED design target: 91/271/EEC Annex I Table 2 asks
                         # 2 mg/l of BSM1's about 59 500 p.e. (1 mg/l above 100 000), the 2024/3019 recast 0.7 mg/l
                         # below 150 000 p.e. or 87.5 % reduction (SRC-7, SRC-8; annual means), D-008
FE_P = 2.0               # mol Fe dosed per mol P precipitated: the US EPA's dose "in the range of 2.0" for metal salt
                         # added to the secondary stage for 0.5 to 1.0 mg P/l (SRC-9 p. 3-6), the top of its 1.5 to 2.0
                         # mol Fe per mol initial soluble P for 80 to 98 % removal (p. 3-4; this plant precipitates 96 %);
                         # fixed in reaction PREC, D-008
S_PREC = 1.0             # share of the precipitates (FePO4, Fe(OH)3) settling to the waste sludge, ASSUMED
# alkalinity the precipitation consumes (D-012): 2 mol HCO3- per mol FePO4 (SRC-9 Eq. 3-2: Fe(III) + H2PO4- +
# 2 HCO3- -> FePO4 + 2 CO2) and 3 per mol Fe(OH)3 (Eq. 3-6: Fe(III) + 3 H2O -> Fe(OH)3 + 3 H+); each HCO3- leaves
# as CO2. Carried as NaHCO3 (the cation ASSUMED, it changes no CO2): only the part consumed, of BSM1's 7.00 mol/m3
# (SRC-1 Table 5); reaction ALK, NaHCO3 + HCl -> NaCl + CO2 + H2O
ALK_P = 2.0 + 3.0 * (FE_P - 1.0)   # mol HCO3- (and CO2) per mol P precipitated
# alkalinity the nitrogen conversion consumes (D-013): BSM1's own, 7.00 mol/m3 in the influent (SRC-1 Table 5) less
# 4.13 in the discharge and the underflow (Table 8); it equals the ammonium removed plus the nitrate formed, 1/14 mol
# per g N each (cross-checked in design()). Each HCO3- leaves as CO2. Carried as H2CO3, the bicarbonate with the proton
# that the model's neutral NH3 and HNO3 stand for; reaction ALKN, H2CO3 -> CO2 + H2O
S_ALK_IN, S_ALK_OUT = 7.00, 4.13

# --- IPCC defaults (SRC-3, SRC-4) ------------------------------------------------------------
EF_N2O_PLANT = 0.016     # kg N2O-N per kg N in the influent, centralised aerobic plant (IPCC 2019, SRC-3)
B0 = 0.25                # kg CH4 per kg COD (IPCC 2019 industrial default, SRC-4)
MCF = 0.03               # centralised aerobic treatment (IPCC 2019 Table 6.3, SRC-4), D-005

# --- energy (SRC-1 section 6 and ASSUMED) ----------------------------------------------------
OTE = 0.15               # oxygen transfer efficiency of the diffusers in process water, ASSUMED (D-004): sets the air only (free)
AIR = {"O2": 0.20946, "N2": 0.78084, "AR": 0.00934}  # mole fractions of dry air, ASSUMED
HEAD, ETA_PUMP, G = 5.0, 0.6, 9.80665                # influent lift (m) and pump efficiency, ASSUMED (D-006); g, CGPM 1901
RHO = 1000.0             # kg/m3: the LCI convention (1 m3 = 1000 kg), as the Tier 1 dataset


def design() -> dict:
    r: dict = {}
    q_in = Q_IN / 24.0                               # m3/h
    r["q_in"] = q_in
    fe, fw = Q_EFF / Q_IN, Q_WAS / Q_IN              # m3 effluent and waste sludge per m3 influent
    r["fe"], r["fw"] = fe, fw
    # influent per m3, g, in the flowsheet's components
    tkn = INF["SNH"] + INF["SND"] + INF["XND"] + I_XB * INF["XBH"] + I_XP * INF["XI"]
    inf = {
        "SUB": (INF["SS"] + INF["XS"]) / COD_ORG,
        "SI": INF["SI"] / COD_ORG,
        "XI": INF["XI"] / COD_ORG,
        "BIO": INF["XBH"] / COD_BIO,
    }
    inf["NH3"] = (tkn - inf["BIO"] * N_BIO) * M["NH3"] / M["N"]
    inf["H3PO4"] = TP_IN * M["H3PO4"] / M["P"]
    inf["ALK"] = 0.0                                  # set below with the precipitation (D-012)
    inf["ALKN"] = (S_ALK_IN - S_ALK_OUT) * M["H2CO3"]  # the bicarbonate the nitrogen conversion consumes (D-013)
    inf["H2O"] = RHO * 1000 - sum(inf.values())      # g: the rest of 1000 kg
    r["inf"], r["tkn"], r["cod_in"] = inf, tkn, sum(INF[k] for k in ("SI", "SS", "XI", "XS", "XBH"))
    # out per m3 influent, g: BSM1 effluent and underflow
    bio_cod = lambda s: s["XBH"] + s["XBA"] + s["XP"]  # noqa: E731
    out_bio = (fe * bio_cod(EFF) + fw * bio_cod(WAS)) / COD_BIO
    out_sub = (fe * (EFF["SS"] + EFF["XS"]) + fw * (WAS["SS"] + WAS["XS"])) / COD_ORG
    nh3_n = fe * (EFF["SNH"] + EFF["SND"] + EFF["XND"]) + fw * (WAS["SNH"] + WAS["SND"] + WAS["XND"])
    no3_n = fe * EFF["SNO"] + fw * WAS["SNO"]
    cod_was = fw * sum(WAS[k] for k in ("SI", "SS", "XI", "XS", "XBH", "XBA", "XP"))
    r["cod_was"] = cod_was
    # reaction extents, mol per m3 influent
    n2o_n = EF_N2O_PLANT * tkn
    n2_n = tkn - out_bio * N_BIO - no3_n - nh3_n - n2o_n
    ext = {
        "GROW": (out_bio - inf["BIO"]) / M["C5H7NO2"],     # 5 CH2O + NH3 -> C5H7NO2 + 3 H2O
        "DEN": n2_n / M["N2"] / 2,                          # 5 CH2O + 4 HNO3 -> 2 N2 + 5 CO2 + 7 H2O
        "NDEN": n2o_n / M["N2"] / 2,                        # 4 CH2O + 4 HNO3 -> 2 N2O + 4 CO2 + 6 H2O
        "NIT": (no3_n + n2_n + n2o_n) / M["N"],             # NH3 + 2 O2 -> HNO3 + H2O
        "METH": B0 * MCF * (r["cod_in"] - cod_was) / M["CH4"],  # 2 CH2O -> CH4 + CO2
    }
    sub_in = inf["SUB"] / M["CH2O"]
    sub_used = sub_in - out_sub / M["CH2O"]
    ext["OX"] = sub_used - 5 * ext["GROW"] - 5 * ext["DEN"] - 4 * ext["NDEN"] - 2 * ext["METH"]  # CH2O + O2 -> CO2 + H2O
    r["ext"] = ext
    # conversion = the share of the key's inlet a reaction consumes: |coefficient| x extent / inlet
    nu_sub = {"GROW": 5, "DEN": 5, "NDEN": 4, "METH": 2, "OX": 1}
    r["x"] = {k: nu_sub[k] * v / sub_in for k, v in ext.items() if k != "NIT"}
    r["x"]["NIT"] = ext["NIT"] / (inf["NH3"] / M["NH3"])
    r["o2"] = (ext["OX"] + 2 * ext["NIT"]) * M["O2"]          # g O2 per m3 transferred
    r["n2o_n"], r["n2_n"], r["no3_n"], r["nh3_n"] = n2o_n, n2_n, no3_n, nh3_n
    # clarifier: fraction of each component to the waste sludge
    p_was = fw * (I_P_BIO * (WAS["XBH"] + WAS["XBA"]) + I_P_INERT * (WAS["XP"] + WAS["XI"] + WAS["XS"]))
    r["p_was"] = p_was
    r["split_was"] = {
        "BIO": fw * bio_cod(WAS) / (fe * bio_cod(EFF) + fw * bio_cod(WAS)),
        "XI": fw * WAS["XI"] / (fe * EFF["XI"] + fw * WAS["XI"]),
        "SUB": fw * (WAS["SS"] + WAS["XS"]) / (fe * (EFF["SS"] + EFF["XS"]) + fw * (WAS["SS"] + WAS["XS"])),
        "SI": fw, "NH3": fw, "HNO3": fw, "H2O": fw,
    }
    # phosphorus precipitation (D-008): the ferric chloride that brings the effluent to P_EFF_LIMIT,
    # after the phosphorus the biomass takes into the waste sludge
    p_eff = P_EFF_LIMIT * fe                          # g P per m3 influent
    p_prec = (TP_IN - p_was - p_eff) / S_PREC         # g P precipitated
    r["p_eff"], r["p_prec"] = p_eff, p_prec
    r["fecl3"] = FE_P * p_prec / M["P"] * M["FeCl3"]  # g FeCl3 (without water) per m3
    r["fepo4"] = p_prec / M["P"] * M["FePO4"]         # g chemical sludge per m3
    r["feoh3"] = (FE_P - 1) * p_prec / M["P"] * M["FeH3O3"]
    r["alk_mol"] = ALK_P * p_prec / M["P"]           # mol HCO3- consumed per m3
    r["alk"] = r["alk_mol"] * M["NaHCO3"]             # g NaHCO3 per m3 (influent, the part consumed)
    r["co2_alk"] = r["alk_mol"] * M["CO2"]            # g CO2 per m3
    r["hcl"] = (3 * FE_P - ALK_P) * p_prec / M["P"] * M["HCl"]   # g HCl left: the phosphate's own proton (H3PO4 vs H2PO4-)
    r["nacl"] = r["alk_mol"] * M["NaCl"]
    r["co2_nitrogen"] = (S_ALK_IN - S_ALK_OUT) * M["CO2"]   # g CO2 per m3 (D-013)
    # cross-check: ammonium removed plus nitrate formed, mol/m3 of influent (BSM1's S_NH and S_NO)
    r["alk_from_n"] = (INF["SNH"] - EFF["SNH"] + EFF["SNO"]) / M["N"]
    r["split_was"]["H3PO4"] = p_was / (TP_IN - p_prec)
    r["split_was"]["FEPO4"] = r["split_was"]["FEOH3"] = S_PREC
    r["split_was"]["HCL"] = r["split_was"]["NACL"] = r["split_was"]["ALK"] = r["split_was"]["ALKN"] = fw
    inf["ALK"] = r["alk"]
    inf["H2O"] = RHO * 1000 - sum(v for k, v in inf.items() if k != "H2O")
    # aeration: BSM1's aeration energy (SRC-1 section 6: valid for Degremont DP230 porous disks at
    # 4 m immersion) per kg O2 its steady state transfers gives the field efficiency
    otr_bsm1 = sum(k * v * (SO_SAT - so) for k, v, so in zip(KLA, V_AER, SO)) / 1000      # kg O2/d
    ae_bsm1 = SO_SAT / (1.8 * 1000) * sum(v * k for v, k in zip(V_AER, KLA))              # kWh/d
    r["otr_bsm1_per_m3"] = otr_bsm1 / Q_IN * 1000                                        # g/m3
    r["sae_field"] = otr_bsm1 / ae_bsm1                                                   # kg O2/kWh
    r["e_aer"] = r["o2"] / 1000 / r["sae_field"]                                         # kWh/m3
    r["e_pump"] = (0.004 * Q_A + 0.008 * Q_R + 0.05 * Q_WAS) / Q_IN                       # kWh/m3 (SRC-1 PE)
    r["e_mix"] = 24 * 0.005 * sum(V_ANOX) / Q_IN                                          # kWh/m3 (SRC-1 ME)
    r["e_lift"] = RHO * G * HEAD / ETA_PUMP / 3.6e6                                       # kWh/m3
    r["e_total"] = r["e_aer"] + r["e_pump"] + r["e_mix"] + r["e_lift"]
    o2_air = r["o2"] / OTE
    air_kmol = o2_air / M["O2"] / AIR["O2"]
    air_mass = {c: air_kmol * x * M[c] for c, x in AIR.items()}
    r["air"] = sum(air_mass.values())                                                    # g per m3
    r["air_frac"] = {c: m / r["air"] for c, m in air_mass.items()}
    return r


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
        print(f"{k:>16}: {({a: float(f'{b:.6g}') for a, b in v.items()} if isinstance(v, dict) else f'{v:.6g}')}")
    q = r["q_in"]
    inf_kg = q * RHO                                   # kg/h of wastewater
    w = lambda x: float(f"{x:.6g}")  # noqa: E731
    write_balance_output({"design": {
        "S1": {"flow": round(inf_kg, 1), "composition": {c: w(g / 1000 / RHO) for c, g in r["inf"].items()}},
        "S3": {"flow": round(r["air"] / 1000 * q, 1), "composition": {c: w(x) for c, x in r["air_frac"].items()}},
        "S10": {"flow": round(r["fecl3"] / 1000 * q, 2)},
        "E1": {"duty": round(r["e_lift"] * q, 3)},
        "E2": {"duty": round(r["e_aer"] * q, 3)},
        "E3": {"duty": round((r["e_pump"] + r["e_mix"]) * q, 3)},
    }})


if __name__ == "__main__":
    main()
