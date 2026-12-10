"""Writes process/materials.yaml, reactions.yaml and flowsheet.yaml of cyanocobalamin-1 from
the batch arithmetic of b12_calc.py (library ADR 0027: this script supplies the boundary feeds,
the reactions' conversions and the specified recoveries; `cheme process propagate --fill` solves
the rest). Run from the process folder:  python scripts/b12_build.py
BALANCE_OUTPUT=<file> writes the feed values it cites (contract balance-output/1)."""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).parent))
import b12_calc as c  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
FY = c.F_YEAR
SRC = "scripts/b12_build.py"


def wt(path, text):
    Path(path).write_bytes(text.replace("\r\n", "\n").encode("utf-8"))


class Dumper(yaml.SafeDumper):
    pass


def _rep(d, data):
    return d.represent_mapping("tag:yaml.org,2002:map", data.items())


Dumper.add_representer(dict, _rep)
Dumper.ignore_aliases = lambda self, data: True


def val(v, prov="assumed", src=None):
    out = {"value": float(f"{v:.6g}") if isinstance(v, float) else v, "provenance": prov}
    if src:
        out["source"] = src
    return out


# ---------------------------------------------------------------------------------------------
# materials
# ---------------------------------------------------------------------------------------------
NAMES = {
    "H2O": "Water", "O2": "Oxygen", "N2": "Nitrogen", "CO2": "Carbon dioxide", "CH4": "Methane",
    "NH3": "Ammonia (dissolved, with ammonium)", "SUC": "Sucrose (dissolved)",
    "BET": "Betaine (glycine betaine)", "DMBI": "5,6-Dimethylbenzimidazole",
    "COCL": "Cobalt(II) chloride hexahydrate (as supplied)", "DAP": "Diammonium hydrogen phosphate",
    "NH4CL": "Ammonium chloride", "X": "Microbial biomass (ash-free lump, per C-mol)",
    "HOCBL": "Hydroxocobalamin (the corrinoid pool of the broth, counted as HOCbl)",
    "B12": "Cyanocobalamin (dissolved)", "B12S": "Cyanocobalamin (crystal)",
    "NACN": "Sodium cyanide (dissolved)", "NAOH": "Sodium hydroxide (dissolved)",
    "NACNO": "Sodium cyanate (dissolved)", "H2SO4": "Sulfuric acid", "NA2SO4": "Sodium sulfate (dissolved)", "H2O2": "Hydrogen peroxide", "ACE": "Acetone",
    "NSM": "Molasses non-sugar organics (lump)", "CSLO": "Corn steep liquor organic solids (lump)",
    "ASH": "Mineral salts and ash of molasses, corn steep liquor and salts (lump, no formula)",
}
CAS = {"H2O": "7732-18-5", "O2": "7782-44-7", "N2": "7727-37-9", "CO2": "124-38-9",
       "CH4": "74-82-8", "NH3": "7664-41-7", "SUC": "57-50-1", "BET": "107-43-7",
       "DMBI": "582-60-5", "COCL": "7791-13-1", "DAP": "7783-28-0", "NH4CL": "12125-02-9",
       "HOCBL": "13422-51-0", "B12": "68-19-9", "NACN": "143-33-9",
       "NAOH": "1310-73-2", "NACNO": "917-61-3", "H2SO4": "7664-93-9", "NA2SO4": "7757-82-6", "H2O2": "7722-84-1", "ACE": "67-64-1"}
CP = {"H2O": 75.29}  # kJ/(kmol K); the liquids and solids water-like per kg, set below
# Ideal-gas data of the gases (`cheme chemistry thermo`, core 067587f with the props extra: chemicals,
# dHf_298 ATcT, S_298 CRC, cp_R Poling 5th ed.). The permanent gases carry no liquid heat capacity:
# core then warms them as ideal gases wherever they appear (a water-like 4.18 kJ/(kg K) overstated
# the boiler's flue-gas loss about fourfold, D-010).
_IG_SRC = "chemicals (via cheme chemistry thermo): dHf_298 ATCT_G, S_298 CRC, cp_R Poling (5th ed.)"
IDEAL_GAS = {
    "CH4": (-74534.0, 186.3, [4.568, -0.008975, 3.631e-05, -3.407e-08, 1.091e-11]),
    "O2": (0.0, 205.2, [3.63, -0.001794, 6.58e-06, -6e-09, 1.79e-12]),
    "N2": (0.0, 191.6, [3.539, -0.000261, 7e-08, 1.57e-09, -9.9e-13]),
    "CO2": (-393474.0, 213.8, [3.259, 0.001356, 1.502e-05, -2.374e-08, 1.056e-11]),
    "H2O": (-241822.0, 188.8, [4.395, -0.004186, 1.405e-05, -1.564e-08, 6.32e-12]),
}
GASES = ("O2", "N2", "CO2", "CH4")


def materials():
    comps = []
    for k in ["H2O", "SUC", "NSM", "CSLO", "ASH", "NH3", "BET", "DMBI", "COCL", "DAP", "NH4CL", "X",
              "HOCBL", "B12", "B12S", "NACN", "NAOH", "NACNO", "H2O2", "H2SO4", "NA2SO4", "ACE", "O2", "N2", "CO2", "CH4"]:
        e = {"id": k, "name": NAMES[k]}
        f = c.F.get("B12" if k == "B12S" else k)
        if k in ("NSM", "CSLO"):
            e["formula"] = f
            e["elemental_composition"] = {
                "mass_fractions": c.LUMPS[k], "ash": 0.0, "basis": "dry",
                "source": "ASSUMED ultimate analysis of the ash-free dry matter (D-005): typical "
                          "of a beet-molasses non-sugar fraction / corn steep liquor; replace with "
                          "the supplier's certificate of analysis"}
        elif k == "X":
            e["formula"] = f
            e["elemental_composition"] = {
                "ash": c.ASH_CELL,
                "source": "Roels 1983; Doran 2013 Section 4.6.1 (CH1.8O0.5N0.2); ash 5 % of the dry "
                          "cells ASSUMED (core chemistry/data/biomass-and-media.yaml)"}
        elif f:
            e["formula"] = f
        if k in CAS:
            e["cas"] = CAS[k]
        e["molar_mass"] = round(c.M["B12" if k == "B12S" else k], 4)
        if k == "B12S":
            e["phase"] = "solid"
        if k == "X":
            e["phase"] = "solid"
        if k == "H2O":
            e["vapour_pressure"] = {
                "a": 4.6543, "b": 1435.264, "c": -64.848, "temperature_range": [255.9, 373.0],
                "provenance": "given",
                "source": "NIST Chemistry WebBook, water, Antoine parameters of Stull (1947)"}
            e["normal_boiling_point"] = 373.12
        if k in ("ASH", "NAOH", "SUC"):
            e["pmi_class"] = "reagent"
        if k == "ACE":
            e["pmi_class"] = "solvent"
        if k not in GASES:
            e["liquid_heat_capacity"] = 75.29 if k == "H2O" else round(4.181 * e["molar_mass"], 3)
        if k in IDEAL_GAS:
            h, s, cp = IDEAL_GAS[k]
            e["ideal_gas"] = {"dHf_298": h, "S_298": s, "cp_R": cp, "temperature_range": [50.0, 1000.0],
                              "provenance": "given", "source": _IG_SRC}
        comps.append(e)
    return {"schema": "cheme/process/v1", "kind": "materials", "components": comps,
            "templates": [{"id": "process", "title": "Every component", "components": [x["id"] for x in comps]}],
            "property_method": {"adapter": "thermo", "status": "placeholder"}}


# ---------------------------------------------------------------------------------------------
# reactions
# ---------------------------------------------------------------------------------------------
HEAT_O2 = 460000.0  # kJ/kmol O2 (Luong and Volesky 1980, 0.461 MJ/mol; core's fermenter, whose code cites Cooney 1969)


def eqn(st):
    def part(items):
        return " + ".join(f"{abs(n):.6g} {s}" for s, n in items)
    return part([(s, n) for s, n in st.items() if n < 0]) + " -> " + part([(s, n) for s, n in st.items() if n > 0])


def buswell(s):
    a = c.atoms(c.F[s])
    C_, H, O, N = (a.get(e, 0.0) for e in "CHON")
    w = C_ - H / 4 - O / 2 + 3 * N / 4
    return {s: -1.0, "H2O": -w, "CH4": C_ / 2 + H / 8 - O / 4 - 3 * N / 8,
            "CO2": C_ / 2 - H / 8 + O / 4 + 3 * N / 8, "NH3": N}


# conversions (set below from the arithmetic)
seed_suc_use = c.X0 * c.V0 / c.YXS      # kg sucrose to the 10 m3 inoculum at the same Y_x/s
SUC_SEED_IN_SHARE = 0.10                # medium share to the seed train (by mass)
MED_KG = None


def reactions(conv):
    R = []

    def add(id_, title, st, key, v, vsrc, heat, hsrc, cat="", kind=None, phase="liquid"):
        st = {k_: n_ for k_, n_ in st.items() if abs(n_) > 1e-9}
        r = {"id": id_, "title": title, "equation": eqn(st), "stoichiometry": {k: float(f"{v_:.12g}") for k, v_ in st.items()},
             "phase": phase,
             "conversion": {"key": key, "value": float(f"{v:.6g}"), "provenance": "assumed", "source": vsrc},
             "heat_of_reaction": {"value": float(f"{heat:.6g}"), "provenance": "assumed", "source": hsrc},
             "sources": ["DESIGN.md"]}
        if cat:
            r["catalyst"] = cat
        R.append(r)

    st = c.GR
    add("GROWS", "Growth of the inoculum in the 1 m3 and 10 m3 seed vessels (net, per kmol sucrose)", st, "SUC",
        conv["GROWS"], "D-005: sucrose to cells for the 10 m3 inoculum at X0 x V0 = 70 kg dry cells and Y_x/s 0.5 kg/kg (ASSUMED)",
        -HEAT_O2 * -st["O2"], "D-009: 460 kJ per mol O2 (Luong and Volesky 1980, as in core's fermenter model), per kmol sucrose",
        "Ensifer adhaerens / Pseudomonas denitrificans (aerobic), 303 K")
    add("GROW", "Growth of the production culture on sucrose and ammonia (net, per kmol sucrose)", st, "SUC",
        conv["GROW"], "D-005: sucrose to cells, (29 kg/m3 x 105 m3 - 70 kg) / Y_x/s 0.5 (ASSUMED)",
        -HEAT_O2 * -st["O2"], "D-009: 460 kJ per mol O2 (Luong and Volesky 1980), per kmol sucrose", "same strain")
    add("MAINT", "Maintenance: sucrose oxidised to CO2 and water (Pirt 1965, m_s 0.02 kg/kg/h ASSUMED)", c.MA, "SUC",
        conv["MAINT"], "D-005: m_s x integral(X V dt) over the 190 h profile (scripts/b12_calc.py)",
        -HEAT_O2 * 12, "D-009: 12 mol O2 per mol sucrose at 460 kJ/mol", "same strain")
    add("PROD", "Formation of the corrinoid pool (HOCbl) from sucrose, DMBI, phosphate, cobalt salt and ammonia, per kmol CoCl2.6H2O",
        c.PR, "COCL", conv["PROD"],
        "D-005: Co incorporation 45 % of the cobalt fed (ASSUMED; dossier range 30-50 %); the sucrose per product at Y_p/s 0.01 kg/kg (ASSUMED)",
        -HEAT_O2 * -c.PR["O2"], "D-009: 460 kJ per mol O2", "same strain")
    add("BETM", "Betaine metabolised as methyl donor and nitrogen source", c.BM, "BET", c.BET_USED,
        "D-005: 80 % of the betaine fed is metabolised (ASSUMED)", -HEAT_O2 * 6, "D-009: 6 mol O2 at 460 kJ/mol")
    add("CNC", "Cyanidation of hydroxocobalamin to cyanocobalamin", c.CN, "HOCBL", c.Y_CN,
        "D-006: conversion of the corrinoid pool 99 % at 1.25 mol NaCN per mol (US5026640A claims 1.1-2.0, 1.25 preferred; conversion ASSUMED)",
        0.0, "D-009: ASSUMED 0 (a ligand exchange; the neutralisation heat is small)", "pH 10.5, 303 K, 20 min")
    add("NEUT", "Neutralisation of the release acid with sodium hydroxide", c.NE, "H2SO4", 1.0,
        "D-006: the release acid is neutralised completely before the cyanidation (ASSUMED)", -1.0e5,
        "D-009: ASSUMED -100 MJ/kmol H2SO4 (strong acid with strong base, order of -57 kJ per mol of water formed; dilute)")
    add("CD", "Cyanide destruction: alkaline hydrogen peroxide oxidises cyanide to cyanate", c.CD, "NACN", 0.999,
        "D-006: 99.9 % conversion ASSUMED (detection limit target of the effluent)", -4.0e5,
        "D-009: ASSUMED -400 MJ/kmol (order of the CN- + H2O2 oxidation, not sourced)")
    for s, v, name in (("SUC", 0.95, "sucrose"), ("BET", 0.90, "betaine"), ("ACE", 0.90, "acetone"),
                       ("X", 0.50, "biomass"), ("NSM", 0.30, "molasses non-sugar organics"),
                       ("CSLO", 0.60, "corn steep liquor organics")):
        add(f"AN_{s}", f"Anaerobic digestion (Buswell stoichiometry) of {name}", buswell(s), s, v,
            f"D-010: {int(v*100)} % of the {name} converted to biogas in the high-rate digester (ASSUMED; the cells' volatile solids destruction of 40-50 % is a textbook range)",
            0.0, "D-009: ASSUMED 0 (mesophilic, near thermoneutral)", "mesophilic anaerobic granular sludge, 308 K")
    add("BOIL", "Combustion of biogas methane in the on-site boiler", {"CH4": -1.0, "O2": -2.0, "CO2": 1.0, "H2O": 2.0}, "CH4", 0.99,
        "D-010: 99 % burn-out ASSUMED", IDEAL_GAS["CO2"][0] + 2 * IDEAL_GAS["H2O"][0] - IDEAL_GAS["CH4"][0],
        "D-009: lower heating value of methane, -802.6 kJ/mol, from the ideal-gas formation enthalpies of the components (ATcT: CH4 -74.53, CO2 -393.47, H2O(g) -241.82 kJ/mol); "
        "core computes the boiler's duty from the ideal-gas formation data instead (a gas-phase step, D-010)", phase="vapor")
    return {"schema": "cheme/reactions/v1", "kind": "reactions", "reactions": R}


# ---------------------------------------------------------------------------------------------
# the batch ledger: component kg per batch through the flowsheet (mirrors what propagate solves)
# ---------------------------------------------------------------------------------------------
def mix(*ds):
    out = {}
    for d in ds:
        for k, v in d.items():
            out[k] = out.get(k, 0.0) + v
    return out


def scale(d, f):
    return {k: v * f for k, v in d.items()}


def react(d, st, key, conv, base=None):
    ext = conv * (base if base is not None else d).get(key, 0.0) / c.M[key] / abs(st[key])  # extent, kmol of the reaction as written
    out = dict(d)
    for s, n in st.items():
        out[s] = out.get(s, 0.0) + n * ext * c.M[s] if s not in ("B12S",) else out.get(s, 0.0)
    return out


def split(d, rec):
    """rec: component -> fraction to the first outlet; returns (first, rest)."""
    a = {k: v * rec.get(k, 0.0) for k, v in d.items() if rec.get(k, 0.0) > 0}
    b = {k: v * (1 - rec.get(k, 0.0)) for k, v in d.items()}
    return a, b


def total(d):
    return sum(d.values())


def air(kmol):
    kg = kmol * 28.96
    return {"O2": kg * c.Y_O2_AIR_MASS, "N2": kg * (1 - c.Y_O2_AIR_MASS)}


# recipe water-free feeds ---------------------------------------------------------------------
SEED_KMOL_SUC = seed_suc_use / c.M["SUC"]
SUC_TOT_IN = c.SUC_FERM + seed_suc_use
MOLF = {k: c.MOL_KG * SUC_TOT_IN / c.SUC_FERM * f for k, f in c.MOL.items()}
CSLF = {"CSLO": c.CSL_KG * c.CSL_SOLIDS * (1 - c.CSL_ASH), "ASH": c.CSL_KG * c.CSL_SOLIDS * c.CSL_ASH,
        "H2O": c.CSL_KG * (1 - c.CSL_SOLIDS)}
BETF = {"BET": c.BET_FEED}
DMBF = {"DMBI": c.DMBI_FEED}
COF = {"COCL": c.CO_FEED_KMOL * c.M["COCL"]}
DAPF = {"DAP": c.DAP_FEED}
SALF = {"ASH": c.ASH_SALT * c.VF}


def medium(w):
    return mix(MOLF, CSLF, BETF, DMBF, COF, DAPF, SALF, {"H2O": w})


NH3_SEED = SEED_KMOL_SUC * -c.GR["NH3"] * c.M["NH3"] * 1.02
AMHS = {"NH3": NH3_SEED, "H2O": NH3_SEED * 3}
AMHP = {"NH3": c.NH3_FED, "H2O": c.NH3_FED * 3}
AIR_S_KMOL = c.VVM * c.V_SEED * 60.0 / c.NORMAL_VOLUME * c.T_SEED2   # 0.4 vvm over the 10 m3 stage (71 h)
AIR_S = air(AIR_S_KMOL)
AIR_P = air(c.AIR_KMOL)
conv = {}


def run_upstream(w):
    med = medium(w)
    mseed, mprod = scale(med, SUC_SEED_IN_SHARE), scale(med, 1 - SUC_SEED_IN_SHARE)
    # seed
    conv["GROWS"] = seed_suc_use / mseed["SUC"]
    s_out = react(mix(mseed, AMHS, AIR_S), c.GR, "SUC", conv["GROWS"])
    # O2/CO2 dissolved in vent: all gases leave; water vapour fraction
    dry = AIR_S_KMOL - (-c.GR["O2"]) * SEED_KMOL_SUC + c.GR["CO2"] * SEED_KMOL_SUC
    vent_s = dry * c.RATIO_W * c.M["H2O"]
    rec_s = {"O2": 1, "N2": 1, "CO2": 1, "H2O": vent_s / s_out["H2O"]}
    gas_s, liq_s = split(s_out, rec_s)
    # production fermenter
    fin = mix(mprod, liq_s, AMHP, AIR_P)
    conv["GROW"] = c.SUC_GROW / fin["SUC"]
    conv["MAINT"] = c.s_maint / fin["SUC"]
    conv["PROD"] = c.CO_INC
    f1 = react(fin, c.GR, "SUC", conv["GROW"])
    f2 = react(f1, c.PR, "COCL", conv["PROD"], fin)
    f3 = react(f2, c.MA, "SUC", conv["MAINT"], fin)
    f4 = react(f3, c.BM, "BET", c.BET_USED, fin)
    rec_f = {"O2": 1, "N2": 1, "CO2": 1, "H2O": c.VENT_WATER_KG / f4["H2O"]}
    gas_f, broth = split(f4, rec_f)
    return med, mseed, s_out, gas_s, liq_s, fin, f4, gas_f, broth, rec_s, rec_f


_, _, _, _, _, _, _, _, b0, _, _ = run_upstream(0.0)
# the ledger's liquid stays liquid; process water W gives the broth mass of VF x rho
W_PROC = c.BROTH_KG - total({k: v for k, v in b0.items() if k not in ("O2", "N2", "CO2")} | {})
(MED, MSEED, S_OUT, GAS_S, LIQ_S, FIN, F4, GAS_F, BROTH, REC_S, REC_F) = run_upstream(W_PROC)
(MED, MSEED, S_OUT, GAS_S, LIQ_S, FIN, F4, GAS_F, BROTH, REC_S, REC_F) = run_upstream(W_PROC)
X_BROTH = BROTH["X"]


# ---------------------------------------------------------------------------------------------
# downstream ledger
# ---------------------------------------------------------------------------------------------
GASES = ("O2", "N2", "CO2", "CH4")
ALLC = [k for k in materials_ids] if False else None
COMP_IDS = [x["id"] for x in materials()["components"]]
DISSOLVED = [k for k in COMP_IDS if k not in GASES + ("X",)]
CF_RET = {k: 1 - c.Y_CLAR_CAKE for k in DISSOLVED} | {"X": 0.99}          # to the cake
UF_RET = {k: 1 - c.Y_CLAR_UF for k in DISSOLVED} | {"X": 1.0}
ACID_KMOL = c.ACID_MOL_KG * total(BROTH) / 1000 / 2          # kmol H2SO4 to pH 4 (speciation, D-006)
ACIDF = {"H2SO4": ACID_KMOL * c.M["H2SO4"] * 0.98 / 0.98, "H2O": ACID_KMOL * c.M["H2SO4"] * 0.02 / 0.98}
BROTH_A = mix(BROTH, ACIDF)
cake, centrate = split(BROTH_A, CF_RET)
ret, perm = split(centrate, UF_RET)
HOC_PERM = perm["HOCBL"]
NACN_KG = 1.25 * HOC_PERM / c.M["HOCBL"] * c.M["NACN"]
NAOH_KMOL = 2 * perm["H2SO4"] / c.M["H2SO4"] + c.BASE_MOL_KG * total(perm) / 1000   # neutralise the acid, then pH 10.5 (D-006)
NAOH_SOL = NAOH_KMOL * c.M["NAOH"] / 0.32            # kg of 32 wt% solution per batch
NAOH_F = {"NAOH": NAOH_SOL * 0.32, "H2O": NAOH_SOL * 0.68}
cy_in = mix(perm, {"NACN": NACN_KG}, NAOH_F)
cy_neut = react(cy_in, c.NE, "H2SO4", 1.0)
cy_out = react(cy_neut, c.CN, "HOCBL", c.Y_CN, cy_in)
# resin column AD201
AD = dict(DBC=10.0, LR=0.85, cycles=4, H=40.0, u=480.0, life=200, rho_b=0.65)
RHO_E70 = 860.0
b12_load = cy_out["B12"]
BED_AD = 1000.0 * b12_load / (AD["DBC"] * AD["LR"])          # L of bed per batch (all cycles)
AD_Y = {"B12": 0.86, "HOCBL": 0.86, "DMBI": 0.05, "NSM": 0.02, "CSLO": 0.02}
ad_eluate_load = {k: cy_out.get(k, 0.0) * y for k, y in AD_Y.items()}
E1_MASS = 4 * BED_AD / 1000 * RHO_E70
ELU_FRAC = 2.0 / 4.0
ad_cut = mix(ad_eluate_load, {"ACE": E1_MASS * ELU_FRAC * 0.7, "H2O": E1_MASS * ELU_FRAC * 0.3})
ad_tail = {"ACE": E1_MASS * (1 - ELU_FRAC) * 0.7, "H2O": E1_MASS * (1 - ELU_FRAC) * 0.3}
ad_ft = mix({k: v * (1 - AD_Y.get(k, 0.0)) for k, v in cy_out.items()}, {"H2O": 3 * BED_AD / 1000 * 1000.0})
# alumina column PL401
PL = dict(DBC=6.0, LR=0.8, cycles=8, H=30.0, u=150.0, life=100, rho_b=0.9)
BED_PL = 1000.0 * ad_cut["B12"] / (PL["DBC"] * PL["LR"])
PL_Y = {"B12": 0.92}
E2_MASS = 4 * BED_PL / 1000 * RHO_E70      # equilibrate and wash, 70 wt% acetone
WEL_FRAC = 0.8 / 3.0
pl_cut = {"B12": ad_cut["B12"] * 0.92, "H2O": 3 * BED_PL / 1000 * 1000.0 * WEL_FRAC}
RATIO_ANTI = 3.5   # kg acetone per kg water of the aqueous eluate, ASSUMED (US4657859A example: about 6 volumes of acetone to an aqueous concentrate; 3.5 kg/kg here)
anti_ace = RATIO_ANTI * pl_cut["H2O"]
# crystalliser, filter, dryer
cr_in = mix(pl_cut, {"ACE": anti_ace * 0.97, "H2O": anti_ace * 0.03})
b12_xt = pl_cut["B12"] * c.Y_CRYST
b12_cake = b12_xt * 0.99
CAKE_LIQ = 0.3   # kg liquor per kg crystal, ASSUMED
liq_ace_frac = (anti_ace * 0.97) / (anti_ace + pl_cut["H2O"])
RECOV_COL = float(os.environ.get('B12_RECOV_COL', '0.95'))     # acetone recovery of the solvent column incl. condenser and vent losses, ASSUMED
D1 = E1_MASS * 0.7
D2 = E2_MASS * 0.7
D3 = anti_ace
DT = D1 + D2 + D3
ACE_PROD_LOSS = 0.003 * c.prod_batch
REC_ACE = RECOV_COL * (DT - ACE_PROD_LOSS)
SPA = {"o1": D1 / DT, "o2": D2 / DT, "o3": D3 / DT}


# ---------------------------------------------------------------------------------------------
# the graph
# ---------------------------------------------------------------------------------------------
FEEDS, PRODUCTS, STEPS, BLOCKS = {}, {}, {}, {}
STREAMS = []
IDX = {}
BAL = {}   # balance-output contract: stream id -> {flow, composition}


def fid(n):
    return f"S{n}"


def step(id_, block, title, cls, extra=None):
    STEPS[id_] = {"id": id_, "block": block, "title": title, "class": cls, **(extra or {})}
    BLOCKS.setdefault(block, True)


def feed(id_, title, cat="raw_material", utility=None):
    FEEDS[id_] = {"id": id_, "title": title, "category": cat, **({"utility": utility} if utility else {})}


def product(id_, title, cat="product", utility=None):
    PRODUCTS[id_] = {"id": id_, "title": title, "category": cat, **({"utility": utility} if utility else {})}


def S(frm, to, title, kg=None, T=None, P=None, kind=None, duty=None, flow_kgh=None, comp=None, src="", nofl=False, vapour=False):
    n = len(STREAMS) + 1
    d = {"id": fid(n), "title": title, "from": frm, "to": to}
    if kind:
        d["kind"] = kind
    else:
        d["template"] = "process"
    state = {}
    if vapour:
        state["phase"] = {"value": "vapor", "provenance": "assumed", "source": "a gas at near-ambient pressure, its water as steam (D-010)"}
    if T:
        state["temperature"] = val(T, "assumed", "design basis, D-009")
    if P:
        state["pressure"] = val(P, "assumed", "design basis, D-009")
    if kg is not None:
        tot = total(kg)
        flow = tot * FY
        state["composition"] = {"basis": "mass_fraction",
                                "values": {k: float(f"{v / tot:.8g}") for k, v in kg.items() if v > 0},
                                "provenance": "assumed", "source": f"{SRC}: {src or title}, per batch x {FY:.7g} batches/h"}
        if not nofl:
            state["flow"] = val(flow, "assumed", f"{SRC}: {src or title}; {tot:.6g} kg per batch x {c.BATCHES:.6g} batches / {c.HOURS:g} h")
            BAL[d["id"]] = {"flow": flow, "composition": {k: v / tot for k, v in kg.items() if v > 0}}
    if duty is not None:
        state["duty"] = val(duty, "assumed", f"{SRC}: {src or title}")
        BAL[d["id"]] = {"duty": duty}
    if state:
        d["state"] = {"design": state}
    STREAMS.append(d)
    IDX[frm] = IDX[to] = d["id"]
    return d["id"]


UT = lambda kind, **k: {"kind": kind, **k}
for f_, t_ in [("MOLF", "Beet molasses 80 Brix (no library process)"), ("CSLF", "Corn steep liquor (no library process)"),
               ("WATP", "Process water (demineralised, demineralised-water-1 proxy)"), ("BETF", "Betaine (no library process)"),
               ("DMBF", "5,6-Dimethylbenzimidazole (no library process)"), ("COF", "Cobalt(II) chloride hexahydrate (no library process)"),
               ("DAPF", "Diammonium hydrogen phosphate (no library process)"), ("SALF", "Mineral salts and trace metals (no library process)"),
               ("AMHF", "Ammonium hydroxide 25 wt% (ammonium-hydroxide-1), nitrogen source and pH control"),
               
               ("NACNF", "Sodium cyanide (sodium-cyanide-1)"), ("NAOHF", "Sodium hydroxide 32 wt% (chlor-alkali-1), cyanidation pH"),
               ("CIPNF", "Sodium hydroxide 1 wt% cleaning solution for the resin bed (made up from chlor-alkali-1)"),
               ("H2O2F", "Hydrogen peroxide 50 wt% (hydrogen-peroxide-1), cyanide destruction"),
               ("ACEF", "Acetone make-up (acetone-1)"), ("ACIDF", "Sulfuric acid 98 wt% (sulfuric-acid-1), release acid"), ("PLACEHOLDER", "x")]:
    feed(f_, t_)
feed("LPS", "LP steam 450 kPa(a), purchased (utility-steam-ng-boiler)", "utility",
     UT("steam", level="LP", pressure=val(450, "assumed", "design basis, D-009"),
        supply_temperature=val(421.1, "assumed", "saturation at 450 kPa(a)"), min_approach=val(10, "assumed", "D-009")))
feed("BGS", "Steam from the on-site biogas boiler (internal, D-010)", "utility",
     UT("steam", level="LP", pressure=val(450, "assumed", "D-009"), supply_temperature=val(421.1, "assumed", "saturation at 450 kPa(a)"),
        min_approach=val(10, "assumed", "D-009")))
feed("POWER", "Electric power (grid)", "utility", UT("electricity"))
feed("AIRF", "Sterile-filtered compressed air (fermenters; ambient air, left out of the PMI)", "utility", UT("other"))
feed("AIRB", "Combustion air of the biogas boiler (ambient air)", "utility", UT("other"))
del FEEDS["PLACEHOLDER"]
product("B12P", "Cyanocobalamin crystals, dried (product)")
product("VENT", "Fermenter and seed off-gas through the exhaust filters", "off_gas")
product("STACK", "Boiler flue gas", "off_gas")
product("BGX", "Surplus biogas (fired for the finishing-suite air heating and the steam-in-place, D-010)", "off_gas")
product("EFF", "Digester effluent to activated-sludge treatment and discharge", "wastewater")
product("FUG", "Fugitive biogas (1.5 % of the digester methane, ASSUMED)", "off_gas")
product("BGSTEAM", "Heat of the biogas boiler to the sterilisers and extraction heater (internal)", "utility",
        UT("steam", level="LP"))
product("CW", "Cooling water return", "utility",
        UT("cooling_water", supply_temperature=val(298.15, "assumed", "D-009"), return_temperature=val(308.15, "assumed", "D-009"), min_approach=val(5, "assumed", "D-009")))
product("CHW", "Chilled water return (crystalliser)", "utility",
        UT("cooling_water", supply_temperature=val(275.15, "assumed", "D-009"), return_temperature=val(280.15, "assumed", "D-009"), min_approach=val(3, "assumed", "D-009")))

# ---- medium (D-004)
step("MX101", "MED", "Medium make-up tank (molasses, corn steep liquor, nutrients, water)", "Mixing")
step("ST101", "MED", "Continuous medium steriliser (hold 394 K, regenerative heat exchange) and cooler", "ExchangingThermalEnergy")
step("SP101", "MED", "Medium to the seed train and the production fermenter", "SplittingMaterial", {"split": {"seed": SUC_SEED_IN_SHARE}})
T0, P0 = 303.15, 150.0
S("MOLF.out", "MX101.mol", "Beet molasses", MOLF, 303.15, 101.325, src="molasses carrying the sucrose of the fed batch at 50 wt% sucrose (D-004)")
S("CSLF.out", "MX101.csl", "Corn steep liquor", CSLF, 303.15, 101.325, src="31 mL/L x 1.2 kg/L of final broth volume (CN102453740B), 50 wt% solids (D-004)")
S("WATP.med", "MX101.water", "Process water to the medium", {"H2O": W_PROC}, 293.15, 300.0, src="water that brings the final broth to 105 m3 at 1040 kg/m3 (D-004)")
S("BETF.out", "MX101.bet", "Betaine", BETF, 293.15, 101.325, src="2.5 g/L of final broth (CN102453740B)")
S("DMBF.out", "MX101.dmbi", "DMBI", DMBF, 293.15, 101.325, src="90 mg/L of final broth (CN102453740B)")
S("COF.out", "MX101.co", "Cobalt chloride hexahydrate", COF, 293.15, 101.325, src="cobalt for 45 % incorporation into the corrinoid pool (D-005)")
S("DAPF.out", "MX101.dap", "Diammonium phosphate", DAPF, 293.15, 101.325, src="2 g/L ASSUMED (D-004)")
S("SALF.out", "MX101.salts", "Mineral salts lump", SALF, 293.15, 101.325, src="1.5 g/L ASSUMED (D-004)")
S("MX101.out", "ST101.in", "Cold medium", T=293.15, P=300.0)
S("ST101.out", "SP101.in", "Sterile medium", T=303.15, P=300.0)
S("SP101.seed", "SD101.med", "Medium to the seed train", T=303.15, P=300.0)
S("SP101.prod", "F101.med", "Medium to the production fermenter (basal charge and feed)", T=303.15, P=300.0)
# ---- seed train and fermenter (D-005)
step("SD101", "SEED", "Seed fermenters, 1 m3 and 10 m3 (lumped)", "ReactingChemicals", {"reactions": ["GROWS"], "energy_port": "cw"})
step("SV101", "SEED", "Seed off-gas through the exhaust filter", "SeparatingByPhaseSeparation",
     {"recovery": {"outlets": {"gas": REC_S}, "provenance": "assumed",
                   "source": f"{SRC}: gases leave, water vapour as the saturated off-gas of the dry gas at 303 K and 150 kPa(a) (D-005)"}})
step("F101", "FERM", "Production fermenter, 120 m3 (16 in parallel), fed batch", "ReactingChemicals",
     {"reactions": ["GROW", "PROD", "MAINT", "BETM"], "energy_port": "cw"})
step("FV101", "FERM", "Fermenter off-gas through the exhaust filter", "SeparatingByPhaseSeparation",
     {"recovery": {"outlets": {"gas": REC_F}, "provenance": "assumed",
                   "source": f"{SRC}: gases leave, vent water {c.VENT_WATER_KG:.5g} kg per batch = dry gas x p_w/(P - p_w) at 303.15 K, 150 kPa(a) (core fermenter report, D-005)"}})
S("AMHF.seed", "SD101.nh3", "Ammonium hydroxide to the seed train", AMHS, 293.15, 200.0, src="nitrogen for the inoculum (D-005)")
S("AIRF.seed", "SD101.air", "Air to the seed train", AIR_S, 303.15, 200.0, src="0.4 vvm over the 71 h of the 10 m3 stage, ASSUMED (D-003, D-005)")
S("SD101.out", "SV101.in", "Seed broth with its gas", T=303.15, P=P0)
S("SV101.gas", "VENT.seed", "Seed off-gas", T=303.15, P=P0)
S("SV101.liq", "F101.inoc", "Inoculum (10 m3 seed broth)", T=303.15, P=P0)
S("AMHF.prod", "F101.nh3", "Ammonium hydroxide to the fermenter", AMHP, 293.15, 200.0, src="nitrogen of growth and product plus 0.41 g/L residual (D-005)")
S("AIRF.prod", "F101.air", "Air to the fermenter", AIR_P, 303.15, c.P_DISCH, src="0.4 vvm on 105 m3 over 190 h (D-005)")
S("F101.out", "FV101.in", "Broth with its gas", T=303.15, P=P0)
S("FV101.gas", "VENT.prod", "Fermenter off-gas", T=303.15, P=P0)
S("FV101.liq", "AC101.broth", "Fermentation broth", T=303.15, P=P0)
# ---- extraction heat treatment, clarification (D-006)
step("AC101", "EXT", "Release acid mixer (sulfuric acid to pH 4)", "Mixing")
step("HT101", "EXT", "Extraction at pH 4: broth heated to 383 K (hold tube 10 min) with regenerative heat exchange", "ExchangingThermalEnergy")
step("E101", "EXT", "Broth cooler", "Cooling")
step("CF101", "CLAR", "Decanter centrifuge (cell removal)", "SeparatingMechanically",
     {"recovery": {"outlets": {"cake": CF_RET}, "provenance": "assumed",
                   "source": f"{SRC}: cell cake takes 99 % of the cells and 4 % of the liquor with the dissolved corrinoids (D-006)"}})
step("UF101", "CLAR", "Ceramic ultrafiltration of the centrate", "SeparatingMechanically",
     {"recovery": {"outlets": {"ret": UF_RET}, "provenance": "assumed",
                   "source": f"{SRC}: retentate takes the remaining cells and 2 % of the liquor (D-006)"}})
S("HT101.out", "E101.in", "Heated broth", T=383.15, P=P0)
S("E101.out", "CF101.in", "Cooled broth", T=303.15, P=P0)
S("CF101.cake", "MX401.cake", "Cell cake", T=303.15, P=101.325)
S("CF101.centrate", "UF101.in", "Centrate", T=303.15, P=P0)
S("UF101.ret", "MX401.ret", "UF retentate", T=303.15, P=101.325)
S("UF101.perm", "R201.in", "Clarified extract", T=303.15, P=P0)
# ---- cyanidation
step("R201", "CYAN", "Neutralisation and cyanidation tank (closed, vented through the caustic scrubber)", "ReactingChemicals", {"reactions": ["NEUT", "CNC"]})
S("NACNF.out", "R201.cn", "Sodium cyanide", {"NACN": NACN_KG}, 293.15, 101.325, src="1.25 mol per mol of corrinoid (US5026640A claim 1.1-2.0, 1.25 preferred) (D-006)")
S("NAOHF.out", "R201.oh", "Sodium hydroxide 32 wt%", NAOH_F, 293.15, 101.325, src="neutralises the release acid and takes the extract to pH 10.5 (D-006)")
S("R201.out", "AD201.load", "Cyanidated extract", T=303.15, P=P0)
# ---- resin adsorption and elution (D-007)
step("AD201", "RES", "Macroporous-resin adsorption column (2 in parallel): load, wash, elute with 70 wt% acetone", "Adsorbing", {"column": {
    "capacity": {"component": "B12", "value": AD["DBC"], "residence_time": 60 * AD["H"] / AD["u"], "provenance": "assumed",
                 "source": "D-007: dynamic binding capacity 10 g of corrinoid per L of bed at a 5 min residence time, ASSUMED (no open measurement found)"},
    "load_ratio": AD["LR"], "cycles": AD["cycles"], "bed_height": AD["H"], "velocity": AD["u"],
    "resin": {"name": "non-ionic macroporous adsorbent (HP-20 / XAD type, US4657859A)", "lifetime": AD["life"], "bulk_density": AD["rho_b"],
              "provenance": "assumed", "source": "D-007: 200 cycles and 0.65 kg/L ASSUMED"},
    "phases": [
        {"id": "equilibrate", "kind": "equilibrate", "inlet": "eq", "outlet": "eqw", "volumes": 2, "composition": {"H2O": 1.0}, "density": 1000},
        {"id": "load", "kind": "load", "inlet": "load", "outlet": "ft", "density": 1040},
        {"id": "wash", "kind": "wash", "inlet": "eq", "outlet": "ft", "volumes": 3, "composition": {"H2O": 1.0}, "density": 1000},
        {"id": "elute", "kind": "elute", "inlet": "el", "outlet": "tail", "volumes": 4, "composition": {"ACE": 0.7, "H2O": 0.3}, "density": RHO_E70,
         "cuts": [{"outlet": "eluate", "start": 0.5, "end": 2.5, "yields": AD_Y}]},
        {"id": "cip", "kind": "cip", "inlet": "cip", "outlet": "cipw", "volumes": 2, "composition": {"NAOH": 0.01, "H2O": 0.99}, "density": 1010}],
    "provenance": "assumed",
    "source": "D-007: 86 % of the corrinoid to the eluate, ASSUMED (US4657859A's 77.7-88 % are overall yields from the broth, not resin step yields); 70 wt% aqueous acetone, ASSUMED (US4657859A elutes with methanol, 70 % aqueous methanol or 60 % aqueous acetone), 4 CV; the other volumes ASSUMED"}})
step("PM101", "RES", "Eluent pump", "Pumping")
step("MXS1", "RES", "Eluent make-up: fresh acetone, recovered acetone and water to 70 wt%", "Mixing")
S("WATP.adeq", "AD201.eq", "Water for equilibration and wash of the resin", T=293.15, P=300.0)
S("CIPNF.out", "AD201.cip", "1 wt% NaOH for the resin bed", T=293.15, P=300.0)
S("ACEF.mxs1", "MXS1.fresh", "Fresh acetone to the eluent", {"ACE": D1 - SPA["o1"] * REC_ACE}, 293.15, 200.0, src="make-up = acetone demand of the eluent less the recovered acetone it takes (D-008)")
S("WATP.mxs1", "MXS1.water", "Water to the eluent", {"H2O": 3.0 / 7.0 * D1 - SPA["o1"] * REC_ACE * 0.03 / 0.97}, 293.15, 200.0, src="water to 30 wt% of the eluent less the water of the recovered acetone (D-008)")
S("SPA.o1", "MXS1.rec", "Recovered acetone to the eluent", T=303.15, P=200.0)
S("MXS1.out", "PM101.in", "70 wt% acetone eluent (mixer outlet)", T=293.15, P=200.0)
S("PM101.out", "AD201.el", "70 wt% acetone eluent", T=293.15, P=200.0)
S("AD201.ft", "R301.in", "Flow-through and wash (cyanide, sugars, salts)", T=303.15, P=101.325)
S("AD201.eqw", "MX401.eqw", "Equilibration water", T=303.15, P=101.325)
S("AD201.cipw", "MX401.cipw", "Spent cleaning solution", T=303.15, P=101.325)
S("AD201.tail", "COL601.in1", "Elution tail (acetone-water)", T=293.15, P=101.325)
S("AD201.eluate", "PL401.load", "Resin eluate cut", T=293.15, P=101.325)
# ---- alumina polish
step("PL401", "POL", "Alumina column (8 cycles per batch): load in 70 wt% acetone, elute with water", "Adsorbing", {"column": {
    "capacity": {"component": "B12", "value": PL["DBC"], "residence_time": 60 * PL["H"] / PL["u"], "provenance": "assumed",
                 "source": "D-007: 6 g of cyanocobalamin per L of alumina at a 12 min residence time, ASSUMED (no open data)"},
    "load_ratio": PL["LR"], "cycles": PL["cycles"], "bed_height": PL["H"], "velocity": PL["u"],
    "resin": {"name": "chromatographic alumina", "lifetime": PL["life"], "bulk_density": PL["rho_b"], "provenance": "assumed",
              "source": "D-007: 100 cycles and 0.9 kg/L ASSUMED"},
    "phases": [
        {"id": "equilibrate", "kind": "equilibrate", "inlet": "eq", "outlet": "ft", "volumes": 2, "composition": {"ACE": 0.7, "H2O": 0.3}, "density": RHO_E70},
        {"id": "load", "kind": "load", "inlet": "load", "outlet": "ft", "density": RHO_E70},
        {"id": "wash", "kind": "wash", "inlet": "eq", "outlet": "ft", "volumes": 2, "composition": {"ACE": 0.7, "H2O": 0.3}, "density": RHO_E70},
        {"id": "elute", "kind": "elute", "inlet": "el", "outlet": "tail", "volumes": 3, "composition": {"H2O": 1.0}, "density": 1000,
         "cuts": [{"outlet": "eluate", "start": 0.8, "end": 1.6, "yields": PL_Y}]}],
    "provenance": "assumed",
    "source": "D-007: alumina adsorption chromatography is the industrial polish (CN103665077A, prior-art list); every figure ASSUMED, no open data on capacity or yield"}})
step("PM102", "POL", "Eluent pump", "Pumping")
step("MXS2", "POL", "Alumina eluent make-up (70 wt% acetone)", "Mixing")
S("ACEF.mxs2", "MXS2.fresh", "Fresh acetone to the alumina solvent", {"ACE": D2 - SPA["o2"] * REC_ACE}, 293.15, 200.0, src="make-up = acetone demand less the recovered acetone it takes (D-008)")
S("WATP.mxs2", "MXS2.water", "Water to the alumina solvent", {"H2O": 3.0 / 7.0 * D2 - SPA["o2"] * REC_ACE * 0.03 / 0.97}, 293.15, 200.0, src="water to 30 wt% less the water of the recovered acetone (D-008)")
S("SPA.o2", "MXS2.rec", "Recovered acetone to the alumina solvent", T=303.15, P=200.0)
S("MXS2.out", "PM102.in", "70 wt% acetone for equilibration and wash (mixer outlet)", T=293.15, P=200.0)
S("PM102.out", "PL401.eq", "70 wt% acetone for equilibration and wash", T=293.15, P=200.0)
S("WATP.plel", "PL401.el", "Water for the alumina elution", T=293.15, P=200.0)
S("PL401.ft", "COL601.in2", "Alumina flow-through and washes (acetone-water)", T=293.15, P=101.325)
S("PL401.tail", "COL601.in3", "Alumina elution tail", T=293.15, P=101.325)
S("PL401.eluate", "CR501.in", "Aqueous cyanocobalamin eluate", T=293.15, P=101.325)
# ---- crystallisation, filtration and drying (D-008)
step("MXA", "CRYS", "Antisolvent acetone: recovered and fresh", "Mixing")
step("CR501", "CRYS", "Antisolvent crystalliser with filter (acetone added to the aqueous eluate, 278 K)", "Crystallizing", {
    "crystallizer": {"solute": "B12", "solvent": "H2O", "crystal": "B12S", "basis": "yield", "temperature": 278.15, "spectators": ["ACE"],
                     "yield": {"value": c.Y_CRYST, "provenance": "assumed",
                               "source": "D-008: 92 % of the dissolved cyanocobalamin crystallises, ASSUMED (the only open figure, 48 % of theory at 90 % purity, is a 1980s phenol-chloroform process)"},
                     "separation": {"solid_recovery": 0.99, "cake_liquid": {"value": CAKE_LIQ, "basis": "per_kg_solid"}, "provenance": "assumed"},
                     "outlets": {"cake": "cake", "mother_liquor": "ml"},
                     "energy": {"heat_capacity": 2.2, "heat_of_crystallization": 0.0, "provenance": "assumed", "source": "D-009: ASSUMED 2.2 kJ/(kg K) of the aqueous acetone, crystallisation heat 0 (not sourced)"}}})
step("DR501", "CRYS", "Vacuum dryer (323 K) and packing", "Drying", {"dryer": {
    "volatiles": ["H2O", "ACE"], "selectivity": "raoult", "temperature": 323.15,
    "residual_moisture": {"value": 0.038, "basis": "mass_fraction", "provenance": "assumed", "source": "D-008: loss on drying 3.8 %, the low end of EFSA 2023 (batches 3.8-7.3 %, limit 12 %), so that the Raoult-weighted acetone residue is near its 0.5 % limit"},
    "energy": {"heat_capacity": 1.6, "latent_heat": {"H2O": 2358.0, "ACE": 520.0}, "inlet_temperature": 278.15, "efficiency": 0.6, "port": "heat",
               "provenance": "assumed"},
    "outlets": {"product": "product", "vapour": "vapour"}}})
S("ACEF.mxa", "MXA.fresh", "Fresh acetone to the antisolvent", {"ACE": D3 - SPA["o3"] * REC_ACE}, 293.15, 200.0, src="make-up = antisolvent demand (3.5 kg per kg of eluate water) less the recovered acetone (D-008)")
S("SPA.o3", "MXA.rec", "Recovered acetone to the antisolvent", T=303.15, P=200.0)
S("MXA.out", "CR501.anti", "Antisolvent acetone", T=278.15, P=200.0)
S("CR501.cake", "DR501.in", "Wet crystals", T=278.15, P=101.325)
S("CR501.ml", "COL601.in4", "Mother liquor (acetone-water)", T=278.15, P=101.325)
S("DR501.product", "B12P.in", "Dried cyanocobalamin", T=323.15, P=101.325)
S("DR501.vapour", "COL601.in5", "Dryer vapour (acetone, water)", T=323.15, P=10.0)
# ---- solvent recovery
step("COL601", "SOLV", "Acetone recovery column (distillate 97 wt% acetone)", "Distilling")
step("SPA", "SOLV", "Recovered acetone to its three uses", "SplittingMaterial", {"split": {"o1": SPA["o1"], "o2": SPA["o2"]}})
S("COL601.dist", "SPA.in", "Recovered acetone", T=329.0, P=101.325)
S("COL601.btm", "MX401.btm", "Column bottoms (water, residual acetone, corrinoids)", T=372.0, P=101.325)
# ---- waste treatment (D-010)
step("R301", "CND", "Cyanide destruction (alkaline hydrogen peroxide, 2 tanks)", "ReactingChemicals", {"reactions": ["CD"]})
step("MX401", "WWT", "Equalisation of the organic waste streams", "Mixing")
step("AN401", "WWT", "High-rate anaerobic digester (mesophilic)", "ReactingChemicals", {"reactions": [f"AN_{s}" for s in ("SUC", "BET", "ACE", "X", "NSM", "CSLO")]})
step("GS401", "WWT", "Biogas separation", "SeparatingByPhaseSeparation",
     {"recovery": {"outlets": {"gas": {"CH4": 1.0, "CO2": 0.9}}, "provenance": "assumed", "source": f"{SRC}: all methane and 90 % of the carbon dioxide leave as biogas, the rest stays dissolved (ASSUMED, D-010)"}})
step("SPB", "WWT", "Biogas to the boiler or the surplus", "SplittingMaterial", {"split": {"bg": 0.5}})
step("BG101", "BLR", "Biogas boiler", "ReactingChemicals", {"reactions": ["BOIL"], "energy_port": "q"})
# amounts the ledger needs for the waste block ----------------------------------------------------
cn_left = cy_out["NACN"] / c.M["NACN"]
H2O2_KG = 1.5 * cn_left * c.M["H2O2"] / 0.5
ch4 = 0.0
AN_IN = {"SUC": BROTH["SUC"], "BET": BROTH["BET"], "ACE": (DT - ACE_PROD_LOSS - REC_ACE) , "X": cake["X"] + ret["X"],
         "NSM": BROTH["NSM"], "CSLO": BROTH["CSLO"]}
AN_CONV = {"SUC": 0.95, "BET": 0.90, "ACE": 0.90, "X": 0.50, "NSM": 0.30, "CSLO": 0.60}
for k_, kg_ in AN_IN.items():
    ch4 += AN_CONV[k_] * kg_ / c.M[k_] * buswell(k_)["CH4"]          # kmol CH4 per batch
# MJ/kmol, CH4 + 2 O2 -> CO2 + 2 H2O(g) from the ideal-gas formation enthalpies above (802.6)
LHV = -(IDEAL_GAS["CO2"][0] + 2 * IDEAL_GAS["H2O"][0] - IDEAL_GAS["CH4"][0]) / 1000.0
BOILER_EFF = 0.9
CP_BROTH = 3.8
mass_med = total(MED)
Q_ST = mass_med * 3.9 * (394.15 - 303.15) * 0.10 / 1000     # MJ per batch (90 % regenerative recovery, ASSUMED)
Q_HT = c.BROTH_KG * CP_BROTH * (383.15 - 303.15) * 0.40 / 1000   # 60 % recovery
Q_E101 = Q_HT
DIST_KG = REC_ACE / 0.97
Q_REB = DIST_KG * 1500.0 / 1000                               # 1500 kJ/kg distillate ASSUMED (reflux 1.5 + water boil-up)
Q_CON = DIST_KG * 2.5 * 520.0 / 1000
Q_DR = 0.1391 * 3.6 / FY                                      # MJ per batch, the dryer model's duty
Q_GMPSIP = (c.GMP_HEAT_KWH_YEAR / c.BATCHES + c.SIP_KWH_BATCH) * 3.6   # MJ per batch: finishing-suite air and steam-in-place (D-009)
HEAT = "BGS" if c.STEAM == "biogas" else "LPS"          # where the site heat comes from (D-010)
Q_CR = total(cr_in) * 2.2 * (293.15 - 278.15) / 1000
if c.STEAM == "biogas":
    CH4_BG = (Q_ST + Q_HT + Q_REB + Q_DR + Q_GMPSIP) / BOILER_EFF / LHV      # kmol CH4 a batch fired for all site heat
    FB = min(1.0 - c.CH4_SLIP - 0.005, CH4_BG / ch4)
else:
    FB = 1e-4                                                                  # purchased-steam case: the boiler idles
    CH4_BG = FB * ch4
BG_O2 = 1.3 * 2.0 * CH4_BG * c.M["O2"]
AIRB_KG = {"O2": BG_O2, "N2": BG_O2 / c.Y_O2_AIR_MASS * (1 - c.Y_O2_AIR_MASS)}
# gassed shaft power from the required kLa (D-005): core's fermenter report gives the required kLa
# of 125.1 1/h (0.0348 1/s) at 0.4 vvm and 5 % DO; van 't Riet's non-coalescing correlation
# kLa = 0.002 (P/V)^0.7 vs^0.2 (1/s, W/m3, m/s; Ind. Eng. Chem. Process Des. Dev. 18 (1979) 357,
# constants recalled and NOT checked against the paper: ASSUMED) needs about 0.16 kW/m3; a factor 3
# for the correlation's scatter, the broth's viscosity and the blending of a 7 m deep vessel (ASSUMED)
# gives the 0.5 kW/m3 used, which is declared with the kLa the correlation then gives
KLA_REQUIRED_1H = 125.1
PV_KW_M3 = 0.5
_area = 3.14159 * (4 * 120.0 / (3.14159 * 2)) ** (2 / 3) / 4 * 1.0     # 120 m3 vessel, H/D 2, m2
_h_liq = c.VF / _area
_p_mid = 150.0 + 0.5 * 1040 * 9.81 * _h_liq / 1000
_vs = (c.VVM * c.VF / 60.0) * (303.15 / 273.15) * (101.325 / _p_mid) / _area
KLA_DECLARED_1H = 3600 * 0.002 * (PV_KW_M3 * 1000) ** 0.7 * _vs ** 0.2
DRIVE = 0.9
R_GAS = 8.314
ETA_C, KAPPA = c.ETA_C, 1.4
W_COMP = R_GAS * 298.15 / ((KAPPA - 1) / KAPPA) * ((c.P_DISCH / 101.325) ** ((KAPPA - 1) / KAPPA) - 1) / ETA_C   # kJ/kmol
KWH_COMP = W_COMP * (c.AIR_KMOL + AIR_S_KMOL) / 3600
KWH_AGIT = PV_KW_M3 * c.VF * c.T_FERM / DRIVE + 1.0 * c.V_SEED * c.T_SEED2 / DRIVE
KWH_USP = KWH_COMP + KWH_AGIT
KWH_DSP = 470.0   # decanter, UF and column pumps, mixers, vacuum pump, ASSUMED (D-009); with the four small drives below 650 kWh per batch


def kw(mj):
    return mj * FY / 3.6


def kwh_to_kw(kwh):
    return kwh * FY


S("R301.out", "MX401.cn", "Cyanide-free flow-through", T=303.15, P=101.325)
S("H2O2F.out", "R301.ox", "Hydrogen peroxide 50 wt%", {"H2O2": H2O2_KG * 0.5, "H2O": H2O2_KG * 0.5}, 293.15, 101.325,
  src="1.5 mol H2O2 per mol of cyanide left after the cyanidation (D-006)")
S("MX401.out", "AN401.in", "Digester feed", T=308.15, P=101.325)
S("AN401.out", "GS401.in", "Digester contents", T=308.15, P=101.325)
S("GS401.gas", "SPB.in", "Biogas", T=308.15, P=101.325)
S("GS401.liq", "EFF.in", "Digester effluent", T=308.15, P=101.325)
S("SPB.bg", "BG101.in", "Biogas to the boiler", T=308.15, P=101.325, vapour=True)
S("SPB.ex", "BGX.in", "Surplus biogas", T=308.15, P=101.325)
S("AIRB.out", "BG101.air", "Boiler combustion air", AIRB_KG, 293.15, 101.325, src="30 % excess air on the methane burned for the steriliser and extraction heat (D-010)", vapour=True)
S("BG101.out", "STACK.in", "Flue gas", T=420.0, P=101.325, vapour=True)
# energy streams
S("BG101.q", "BGSTEAM.in", "Boiler heat (calculated from the combustion)", kind="energy")
S(f"{HEAT}.st101", "ST101.heat", "Steriliser heat", kind="energy", duty=kw(Q_ST), src=f"medium {mass_med:.6g} kg per batch x 3.9 kJ/(kg K) x 91 K x 10 % (90 % regenerative recovery ASSUMED), year average (D-009)")
S(f"{HEAT}.ht101", "HT101.heat", "Extraction heat", kind="energy", duty=kw(Q_HT), src=f"broth {c.BROTH_KG:.6g} kg per batch x 3.8 kJ/(kg K) x 80 K x 40 % (60 % recovery ASSUMED) (D-009)")
S("E101.cw", "CW.e101", "Broth cooler", kind="energy", duty=kw(Q_E101), src="equal to the extraction heat (D-009)")
S("SD101.cw", "CW.sd101", "Seed fermenter cooling (calculated)", kind="energy")
S("F101.cw", "CW.f101", "Fermenter cooling (calculated)", kind="energy")
S("POWER.usp", "F101.power", "Fermenter agitators and air compressors", kind="energy", duty=kwh_to_kw(KWH_USP), src=f"{KWH_USP:.6g} kWh per batch: agitation {PV_KW_M3} kW/m3 at 105 m3 over 190 h / 0.9 plus the compressors (D-005, D-009)")
S("POWER.r201", "R201.power", "Cyanidation tank agitator", kind="energy", duty=kwh_to_kw(20.0), src="20 kWh per batch ASSUMED (D-009)")
S("POWER.dsp", "CF101.power", "Downstream drives, pumps and vacuum", kind="energy", duty=kwh_to_kw(KWH_DSP), src="470 kWh per batch ASSUMED, lumped on the decanter (D-009)")
for _n, _k in (("PM101", 10.0), ("PM102", 10.0), ("R301", 10.0), ("AN401", 150.0)):
    S(f"POWER.{_n.lower()}", f"{_n}.power", f"{_n} drive", kind="energy", duty=kwh_to_kw(_k), src=f"{_k:g} kWh per batch ASSUMED (D-009)")
S(f"{HEAT}.col601", "COL601.reb", "Acetone column reboiler", kind="energy", duty=kw(Q_REB), src=f"{DIST_KG:.6g} kg of distillate per batch x 1500 kJ/kg ASSUMED (D-009)")
S("COL601.con", "CW.col601", "Acetone column condenser", kind="energy", duty=kw(Q_CON), src="distillate x (1 + 1.5) x 520 kJ/kg latent heat of acetone, reflux 1.5 ASSUMED (D-009)")
S(f"{HEAT}.dr501", "DR501.heat", "Dryer heat", kind="energy", duty=0.1391, src="the dryer model's own duty from `cheme process crystallizers` (cheme.process-dryer-duty): sensible, evaporation, efficiency 0.6 (D-009)")
S("CR501.chw", "CHW.cr501", "Crystalliser cooling (calculated)", kind="energy")
# release acid and the fugitive methane (appended so that the stream numbers above stay)
S("ACIDF.out", "AC101.acid", "Sulfuric acid 98 wt%", ACIDF, 293.15, 101.325, src=f"{ACID_KMOL:.4g} kmol H2SO4 a batch: pH 4 for 109 t of broth at {c.ACID_MOL_KG:.4f} mol H+/kg (mineral buffers by cheme chemistry speciation x 2 for the organic buffers, ASSUMED) (D-006)")
S("AC101.out", "HT101.in", "Acidified broth", T=303.15, P=P0)
S("SPB.fug", "FUG.in", "Fugitive biogas of the digester and the gas system", T=308.15, P=101.325)
for _hn in (("LPS" if HEAT == "BGS" else "BGS"),):
    FEEDS.pop(_hn, None)

# design specifications and tears ----------------------------------------------------------------
LOADID = IDX["R201.out"]
SPECS = [
    {"id": "ace-eluent-1", "vary": {"stream": IDX["ACEF.mxs1"], "initial": (D1 - SPA["o1"] * REC_ACE) * FY},
     "target": {"stream": IDX["MXS1.out"], "component": "ACE", "quantity": "ratio", "per": {"stream": LOADID, "component": "B12"}, "basis": "mass", "value": D1 / b12_load},
     "provenance": "assumed", "source": f"{SRC}: acetone of the eluent = 4 CV x bed per kg of corrinoid x 0.86 kg/L x 0.7 (D-007)"},
    {"id": "water-eluent-1", "vary": {"stream": IDX["WATP.mxs1"], "initial": 3000 * FY},
     "target": {"stream": IDX["MXS1.out"], "component": "H2O", "quantity": "ratio", "per": {"stream": IDX["MXS1.out"], "component": "ACE"}, "basis": "mass", "value": 3.0 / 7.0},
     "provenance": "assumed", "source": f"{SRC}: 70/30 wt% acetone/water (D-007)"},
    {"id": "ace-alumina", "vary": {"stream": IDX["ACEF.mxs2"], "initial": (D2 - SPA["o2"] * REC_ACE) * FY},
     "target": {"stream": IDX["MXS2.out"], "component": "ACE", "quantity": "ratio", "per": {"stream": IDX["AD201.eluate"], "component": "B12"}, "basis": "mass", "value": D2 / ad_cut["B12"]},
     "provenance": "assumed", "source": f"{SRC}: acetone of the alumina solvent = 4 CV (D-007)"},
    {"id": "water-alumina", "vary": {"stream": IDX["WATP.mxs2"], "initial": 3000 * FY},
     "target": {"stream": IDX["MXS2.out"], "component": "H2O", "quantity": "ratio", "per": {"stream": IDX["MXS2.out"], "component": "ACE"}, "basis": "mass", "value": 3.0 / 7.0},
     "provenance": "assumed", "source": f"{SRC}: 70/30 wt% (D-007)"},
    {"id": "ace-antisolvent", "vary": {"stream": IDX["ACEF.mxa"], "initial": (D3 - SPA["o3"] * REC_ACE) * FY},
     "target": {"stream": IDX["MXA.out"], "component": "ACE", "quantity": "ratio", "per": {"stream": IDX["PL401.eluate"], "component": "H2O"}, "basis": "mass", "value": RATIO_ANTI},
     "provenance": "assumed", "source": f"{SRC}: {RATIO_ANTI} kg acetone per kg of aqueous eluate water (D-008)"},
]
TEARS = [{"stream": IDX["COL601.dist"], "initial": {"flow": REC_ACE / 0.97 * FY, "unit": "kg/h", "basis": "mass_fraction", "composition": {"ACE": 0.97, "H2O": 0.03}}}]

# ---- remaining step parameters --------------------------------------------------------------
H2O_COL = (ad_tail["H2O"] + ad_cut["H2O"] + E2_MASS * 0.3 + 3 * BED_PL + anti_ace * 0.03 - 0.052 * c.prod_batch)
DIST_H2O = 0.95 * (DT - ACE_PROD_LOSS) * 0.03 / 0.97 / H2O_COL
STEPS["COL601"]["recovery"] = {"outlets": {"dist": {"ACE": RECOV_COL, "H2O": float(f"{DIST_H2O:.5g}")}}, "provenance": "assumed",
                               "source": f"{SRC}: 95 % of the acetone to the distillate with 3 wt% water, nothing else (D-008, ASSUMED recovery)"}
STEPS["SPB"]["split"] = {"bg": float(f"{FB:.5g}"), "fug": c.CH4_SLIP}
STEPS["F101"]["fermenter"] = {
    "organism": "Ensifer adhaerens (Pseudomonas denitrificans), aerobic corrinoid producer",
    "mode": "fed-batch", "duration": c.T_FERM, "volume": {"initial": c.V0, "final": c.VF}, "temperature": 303.15, "pressure": P0,
    "components": {"substrate": "SUC", "nitrogen": "NH3", "biomass": "X", "product": "HOCBL"},
    "biomass": {"initial": c.X0, "final": c.XF}, "titre": c.HOC_TITRE,
    "yields": {"biomass": c.YXS, "product": c.YPS, "maintenance": c.MS, "provenance": "assumed",
               "source": "D-005: Y_x/s 0.5 kg/kg, Y_p/s 0.01 kg/kg and m_s 0.02 kg/(kg h) ASSUMED: no kinetic or yield parameter set of this strain is published (dossier section 9); the titre and the 29 g/L cells are sourced (Li 2008; CN101748177B)"},
    "profile": [[h, s] for h, s in c.PROFILE], "trace_elements": ["Co", "P", "Cl"],
    "oxygen": {"saturation": 0.05, "provenance": "assumed", "source": "D-005: dissolved oxygen held at 5 % of air saturation, between the 8-10 % growth and the < 2 % production stages of the 120 m3 staging (Li et al. 2012 as quoted by the dossier)"},
    "air": {"vvm": c.VVM, "discharge_pressure": c.P_DISCH, "efficiency": ETA_C, "provenance": "assumed", "source": "D-005: 0.4 vvm ASSUMED (the patents' aeration is unusable; core fermenter reports the oxygen transfer)"},
    "agitation": {"power_per_volume": PV_KW_M3, "drive_efficiency": DRIVE, "provenance": "assumed", "source": "D-005: derived from the required kLa, see DESIGN.md"},
    "cooling": {"ua": 150.0, "delta_t": 12.0, "provenance": "assumed", "source": "D-005: jacket and internal coils, ASSUMED"},
    "provenance": "assumed", "source": "D-005"}
STEPS["F101"]["fermenter"]["kla"] = {"value": float(f"{KLA_DECLARED_1H:.4g}"), "provenance": "assumed", "source": f"D-005: kLa = 0.002 (P/V)^0.7 vs^0.2 at P/V {PV_KW_M3} kW/m3 and a superficial gas velocity of {_vs:.4f} m/s (van 't Riet 1979, constants recalled, not verified)"}


def build_flowsheet():
    nodes = {}
    for k in FEEDS:
        nodes[k] = ("feed", None)
    for k in PRODUCTS:
        nodes[k] = ("product", None)
    for k, s in STEPS.items():
        nodes[k] = ("step", s["block"])
    ports = {k: [] for k in nodes}
    bports = {b: [] for b in BLOCKS}
    streams = []
    for st_ in STREAMS:
        (fn, fp), (tn, tp) = st_["from"].split("."), st_["to"].split(".")
        kind = st_.get("kind")
        pid = st_["id"].lower()
        d_out = {"id": fp, "direction": "out", **({"kind": kind} if kind else {})}
        d_in = {"id": tp, "direction": "in", **({"kind": kind} if kind else {})}
        fb, tb = nodes[fn][1], nodes[tn][1]
        cross = fb != tb
        for (n, b, d) in ((fn, fb, d_out), (tn, tb, d_in)):
            p = dict(d)
            if nodes[n][0] == "step" and cross:
                p["delegates"] = pid
                bports[b].append({k: v for k, v in d.items() if k != "delegates"} | {"id": pid})
            if p not in ports[n]:
                ports[n].append(p)
        streams.append(st_)
    feeds, prods = [], []
    for k, f_ in FEEDS.items():
        e = dict(f_)
        e["ports"] = ports[k]
        feeds.append(e)
    for k, f_ in PRODUCTS.items():
        e = dict(f_)
        e["ports"] = ports[k]
        prods.append(e)
    blocks = [{"id": b, "title": BTITLE[b], "class": BCLASS.get(b, "ReactingChemicals"), "ports": bports[b]} for b in BLOCKS]
    steps = []
    for k, s in STEPS.items():
        e = dict(s)
        e["ports"] = ports[k]
        steps.append(e)
    return feeds, prods, blocks, steps, streams


BTITLE = {"MED": "Medium preparation and continuous sterilisation", "SEED": "Seed train (1 m3 and 10 m3)", "FERM": "Production fermenter (120 m3)",
          "EXT": "Heat extraction and cooling", "CLAR": "Clarification (decanter and ceramic UF)", "CYAN": "Cyanidation",
          "RES": "Resin adsorption and elution", "POL": "Alumina polish", "CRYS": "Antisolvent crystallisation, filtration and drying",
          "SOLV": "Solvent recovery", "CND": "Cyanide destruction", "WWT": "Anaerobic treatment (digester and biogas separation)", "BLR": "Biogas boiler"}
BCLASS = {"MED": "Mixing", "CLAR": "SeparatingMechanically", "RES": "Adsorbing", "POL": "Adsorbing", "CRYS": "Crystallizing", "SOLV": "Distilling"}


def write_all():
    mats = materials()
    # Antoine of acetone for the dryer's Raoult selectivity (NIST WebBook form; constants recalled, ASSUMED)
    for e in mats["components"]:
        if e["id"] == "ACE":
            e["vapour_pressure"] = {"a": 4.42448, "b": 1312.253, "c": -32.445, "temperature_range": [259.16, 507.6], "provenance": "assumed",
                                    "source": "Antoine form of the NIST Chemistry WebBook for acetone (Ambrose et al. 1974); constants recalled and NOT checked against the page: ASSUMED"}
            e["normal_boiling_point"] = 329.2
    wt(ROOT / "process/materials.yaml", 
        "# Components of cyanocobalamin-1 (GENERATED by scripts/b12_build.py; edit the script, DESIGN.md D-004/D-005).\n"
        + yaml.dump(mats, Dumper=Dumper, sort_keys=False, width=200, allow_unicode=True))
    wt(ROOT / "process/reactions.yaml", 
        "# Reactions of cyanocobalamin-1 (GENERATED by scripts/b12_build.py, element-closed by b12_calc.solve_reaction; DESIGN.md D-005).\n"
        + yaml.dump(reactions(conv), Dumper=Dumper, sort_keys=False, width=200, allow_unicode=True))
    feeds, prods, blocks, steps, streams = build_flowsheet()
    fs = {"schema": "cheme/process/v1", "kind": "flowsheet",
          "title": "Cyanocobalamin (vitamin B12) by aerobic fed-batch fermentation, 10 t/a",
          "units": {"pressure": "kPa(a)", "temperature": "K", "flow": "kg/h", "duty": "kW"},
          "cases": [{"id": "design", "description": "Design case: 16 x 120 m3 fed-batch fermenters, 628 batches a year, year-average flows", "default": True}],
          "tolerance": {"abs": 0.2, "rel": 0.005},
          "tears": TEARS, "convergence": {"method": "wegstein", "max_iterations": 300, "tolerance": {"abs": 1.0e-6, "rel": 1.0e-8}},
          "feeds": feeds, "products": prods, "blocks": blocks, "steps": steps, "streams": streams}
    wt(ROOT / "process/flowsheet.yaml", 
        "# GENERATED by scripts/b12_build.py (library ADR 0027): the boundary feeds, the reactions' conversions and the specified recoveries\n"
        "# are the script's batch arithmetic; `cheme process propagate --fill` solves the rest. See DESIGN.md.\n"
        + yaml.dump(fs, Dumper=Dumper, sort_keys=False, width=200, allow_unicode=True))


def write_balance_output():
    out = os.environ.get("BALANCE_OUTPUT")
    if out:
        wt(out, json.dumps({"contract": "balance-output/1", "script": "scripts/b12_build.py",
                            "cases": {"design": BAL}}, indent=1))


if __name__ == "__main__":
    if os.environ.get("BALANCE_OUTPUT"):
        write_balance_output()          # the library's checker re-runs the script: write nothing else
        raise SystemExit(0)
    write_all()
    print("written; batches/a", c.BATCHES, "boiler share", FB, "CH4 kmol", ch4, "Q_ST,Q_HT,Q_REB MJ", Q_ST, Q_HT, Q_REB)
