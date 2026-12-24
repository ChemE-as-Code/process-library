#!/usr/bin/env python3
"""Mass balance of thiamine-1 (thiamine chloride hydrochloride, 2000 t/a, continuous year averages).

Run with `cheme run scripts/thiamine_balance.py` in the process folder (or python). It solves the
plant (conversions and recoveries of PARAMS, recycles by fixed-point iteration), scales it to the
capacity and writes process/materials.yaml, process/reactions.yaml, process/flowsheet.yaml and
lca/utilities.json. With BALANCE_OUTPUT set it writes the stream values the flowsheet cites
(ADR 0027 of the library). Every value in PARAMS is either SOURCED (patent example named) or
ASSUMED (reason given); DESIGN.md lists them as decisions D-NNN.
"""
from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent.parent
AW = {"H": 1.008, "C": 12.011, "N": 14.007, "O": 15.999, "Na": 22.990, "S": 32.06, "Cl": 35.45}  # IUPAC 2021 abridged

# id: (name, formula, cas or None, pmi_class or None)
COMP = {
    "ACN": ("Acrylonitrile", "C3H3N", "107-13-1", None),
    "NH3": ("Ammonia", "NH3", "7664-41-7", None),
    "APN": ("3-Aminopropionitrile", "C3H6N2", "151-18-8", None),
    "BIS": ("3,3'-Iminodipropionitrile (bis(2-cyanoethyl)amine)", "C6H9N3", "111-94-4", None),
    "MF": ("Methyl formate", "C2H4O2", "107-31-3", None),
    "MEOH": ("Methanol", "CH4O", "67-56-1", "solvent"),
    "NAOME": ("Sodium methoxide", "CH3NaO", "124-41-4", None),
    "FNA": ("Sodium salt of alpha-formyl-beta-formylaminopropionitrile", "C5H5N2O2Na", None, None),
    "OCA": ("2-Chloroaniline", "C6H6ClN", "95-51-2", None),
    "HCL": ("Hydrogen chloride", "HCl", "7647-01-0", None),
    "H2O": ("Water", "H2O", "7732-18-5", None),
    "EN": ("alpha-(2-Chlorophenyl)aminomethylene-beta-formylaminopropionitrile (enamine)", "C11H10ClN3O", None, None),
    "NACL": ("Sodium chloride", "NaCl", "7647-14-5", None),
    "AMDHCL": ("Acetamidine hydrochloride", "C2H7ClN2", "124-42-5", None),
    "AMD": ("Acetamidine", "C2H6N2", "143-37-3", None),
    "FAMP": ("2-Methyl-4-amino-5-formylaminomethylpyrimidine", "C7H10N4O", None, None),
    "DEK": ("3-Pentanone (diethyl ketone)", "C5H10O", "96-22-0", "solvent"),
    "NAOH": ("Sodium hydroxide", "NaOH", "1310-73-2", None),
    "HCOONA": ("Sodium formate", "CHNaO2", "141-53-7", None),
    "NBUOH": ("1-Butanol", "C4H10O", "71-36-3", "solvent"),
    "GDA": ("Grewe diamine (4-amino-5-aminomethyl-2-methylpyrimidine)", "C6H10N4", "95-02-3", None),
    "ABL": ("alpha-Acetyl-gamma-butyrolactone", "C6H8O3", "517-23-7", None),
    "CL2": ("Chlorine", "Cl2", "7782-50-5", None),
    "CLABL": ("alpha-Acetyl-alpha-chloro-gamma-butyrolactone", "C6H7ClO3", "2986-00-7", None),
    "HOAC": ("Acetic acid", "C2H4O2", "64-19-7", None),
    "CO2": ("Carbon dioxide", "CO2", "124-38-9", None),
    "CK": ("3-Chloro-4-oxopentyl acetate", "C7H11ClO3", None, None),
    "EA": ("Ethyl acetate", "C4H8O2", "141-78-6", "solvent"),
    "NAOAC": ("Sodium acetate", "C2H3NaO2", "127-09-3", None),
    "CS2": ("Carbon disulfide", "CS2", "75-15-0", None),
    "DTC": ("Keto dithiocarbamate hydrochloride (intermediate 4)", "C14H21ClN4O3S2", None, None),
    "TT": ("Thiothiamine", "C12H16N4OS2", "299-35-4", None),
    "H2O2": ("Hydrogen peroxide", "H2O2", "7722-84-1", None),
    "TSUL": ("Thiamine hydrogen sulfate", "C12H18N4O5S2", None, None),
    "ETOH": ("Ethanol", "C2H6O", "64-17-5", "solvent"),
    "NA2SO4": ("Sodium sulfate", "Na2SO4", "7757-82-6", None),
    "H2SO4": ("Sulfuric acid", "H2SO4", "7664-93-9", None),
    "THCL": ("Thiamine chloride hydrochloride", "C12H18Cl2N4OS", "67-03-8", None),
}


def mw(formula: str) -> float:
    tot = 0.0
    for el, n in re.findall(r"([A-Z][a-z]?)(\d*)", formula):
        tot += AW[el] * (int(n) if n else 1)
    return round(tot, 3)


MW = {k: mw(v[1]) for k, v in COMP.items()}


def elements(formula):
    d = {}
    for el, n in re.findall(r"([A-Z][a-z]?)(\d*)", formula):
        d[el] = d.get(el, 0) + (int(n) if n else 1)
    return d


# reaction id: (equation text, stoichiometry, key, conversion, source)
RXN = {
    "APN": ("ACN + NH3 -> APN", {"ACN": -1, "NH3": -1, "APN": 1}, "ACN", 0.791,
            "US 5 434 291 A Example 2 (Amberlyst 15, 50 C, 180 bar, 99.4 % conversion; 81.0 wt% APN and 18.2 wt% bis-adduct in the product): moles give 79.6 % of the converted ACN to APN"),
    "BIS": ("2 ACN + NH3 -> BIS", {"ACN": -2, "NH3": -1, "BIS": 1}, "ACN", 0.203, "same example: 20.4 % of the converted ACN to bis(2-cyanoethyl)amine"),
    "FORM": ("APN + 2 MF + NAOME -> FNA + 3 MEOH", {"APN": -1, "MF": -2, "NAOME": -1, "FNA": 1, "MEOH": 3}, "APN", 0.65,
             "DERIVED from US 3 954 756 A Example 3 (no carbon monoxide: 300 parts methyl formate, 59.5 parts sodium methylate, 70 parts aminopropionitrile, 70 C, 4 h: 120 parts of salt at 80 % purity = 96 g of 148.1 g/mol from 0.999 mol, about 65 %); the patent's 92.5 % is the run under carbon monoxide (30 to 80 kg/cm2), not modelled"),
    "NEUT1": ("NAOME + HCL -> NACL + MEOH", {"NAOME": -1, "HCL": -1, "NACL": 1, "MEOH": 1}, "NAOME", 1.0, "unreacted methoxide neutralised by the acid of the enamine step (stoichiometry)"),
    "ENAM": ("FNA + OCA + HCL -> EN + NACL + H2O", {"FNA": -1, "OCA": -1, "HCL": -1, "EN": 1, "NACL": 1, "H2O": 1}, "FNA", 0.93,
             "US 4 716 243 A Examples 1a, 2a, 3 and 4a: 92.6 to 97.6 % of the sodium salt to the o-chlorophenyl enamine in water at pH 1.2 to 1.5, 25 to 40 C"),
    "PYR": ("EN + AMD -> FAMP + OCA", {"EN": -1, "AMD": -1, "FAMP": 1, "OCA": 1}, "EN", 0.90,
            "US 4 716 243 A Examples 1b to 4d: 83 to 95.5 % with 2 mol of acetamidine per mol of enamine at 50 C; 0.90 taken (ASSUMED mid-range)"),
    "LIB": ("AMDHCL + NAOME -> AMD + NACL + MEOH", {"AMDHCL": -1, "NAOME": -1, "AMD": 1, "NACL": 1, "MEOH": 1}, "AMDHCL", 1.0,
            "free base from the hydrochloride with sodium methoxide in methanol, NaCl filtered (US 8 658 793 B2, Example 3 uses the same imidate/NaOMe pairing; stoichiometry)"),
    "HYD": ("FAMP + NAOH -> GDA + HCOONA", {"FAMP": -1, "NAOH": -1, "GDA": 1, "HCOONA": 1}, "FAMP", 0.962,
            "EP 1 841 745 B1 Example 16: 1.05 mol NaOH per mol, 25.35 wt% aqueous NaOH, butan-1-ol, 100 C, 3.5 h, 96.2 % isolated (Table 10 gives 98.2 to 98.4 % in other runs)"),
    "CHL": ("ABL + CL2 -> CLABL + HCL", {"ABL": -1, "CL2": -1, "CLABL": 1, "HCL": 1}, "ABL", 0.97,
            "US 11 618 727 B2: chlorination of acetylbutyrolactone with chlorine gas, complete conversion in the examples; 0.97 of the ABL to the chloro lactone (ASSUMED split of the 93 % two-step yield of Example 1)"),
    "OPEN": ("CLABL + HOAC -> CK + CO2", {"CLABL": -1, "HOAC": -1, "CK": 1, "CO2": 1}, "CLABL", 0.96,
             "US 11 618 727 B2 Example 1: acid ring opening and decarboxylation in aqueous acetic acid at 140 C, 30 min, 2 MPa; 93 % isolated over both steps, 0.96 here (ASSUMED split)"),
    "DTC": ("GDA + CS2 + CK -> DTC", {"GDA": -1, "CS2": -1, "CK": -1, "DTC": 1}, "GDA", 0.97,
            "US 11 834 425 B2 Example 1: 100 % pyrimidine conversion at 50 C, 10 min; 0.97 isolated as cake (ASSUMED split of the overall 70.2 %)"),
    "CYC": ("DTC -> TT + HOAC + HCL", {"DTC": -1, "TT": 1, "HOAC": 1, "HCL": 1}, "DTC", 0.90,
            "US 11 834 425 B2 Example 1: HCl cyclisation 78 C, 15 min, then alkaline hydrolysis; 0.90 ASSUMED split of the overall 70.2 %"),
    "NEUT_HCL": ("HCL + NAOH -> NACL + H2O", {"HCL": -1, "NAOH": -1, "NACL": 1, "H2O": 1}, "HCL", 1.0, "pH adjusted to 6.5 to 7.5 (US 11 834 425 B2 Example 1): stoichiometry"),
    "NEUT_AC": ("HOAC + NAOH -> NAOAC + H2O", {"HOAC": -1, "NAOH": -1, "NAOAC": 1, "H2O": 1}, "HOAC", 1.0, "acetic acid as acetate at that pH: stoichiometry"),
    "OX": ("TT + 3 H2O2 -> TSUL + 2 H2O", {"TT": -1, "H2O2": -3, "TSUL": 1, "H2O": 2}, "TT", 0.98,
           "US 11 834 425 B2 Example 1: oxidation conversion above 98 % at 25 C, 30 min; the sulfur of the thione leaves as sulfate (element balance fixes 3 H2O2)"),
    "SALT": ("TSUL + 2 HCL -> THCL + H2SO4", {"TSUL": -1, "HCL": -2, "THCL": 1, "H2SO4": 1}, "TSUL", 0.82,
             "US 11 834 425 B2 Example 1: ethanolic HCl on the sulfate cake, 60 C, 15 min, filtration at 0 C; the 0.82 closes the sourced overall 70.2 % (ASSUMED split)"),
    "NEUT_Q": ("HOAC + NAOH -> NAOAC + H2O", {"HOAC": -1, "NAOH": -1, "NAOAC": 1, "H2O": 1}, "HOAC", 1.0, "residual acid of the chloroketone quench: stoichiometry"),
    "NEUT_QH": ("HCL + NAOH -> NACL + H2O", {"HCL": -1, "NAOH": -1, "NACL": 1, "H2O": 1}, "HCL", 1.0, "residual HCl of the chloroketone quench: stoichiometry"),
    "NEUT_W1": ("HCL + NAOH -> NACL + H2O", {"HCL": -1, "NAOH": -1, "NACL": 1, "H2O": 1}, "HCL", 1.0, "free HCl of the salt filtrate and the effluents neutralised: stoichiometry"),
    "NEUT_W2": ("H2SO4 + 2 NAOH -> NA2SO4 + 2 H2O", {"H2SO4": -1, "NAOH": -2, "NA2SO4": 1, "H2O": 2}, "H2SO4", 1.0, "the sulfuric acid of the salt step neutralised: stoichiometry"),
    "NEUT_F": ("HCL + NAOH -> NACL + H2O", {"HCL": -1, "NAOH": -1, "NACL": 1, "H2O": 1}, "HCL", 1.0, "free acid of the enamine filtrate before 2-chloroaniline recovery: stoichiometry"),
}

# --- ASSUMED / SOURCED operating parameters ---------------------------------------------------
P = dict(
    capacity_t_a=2000.0, hours=8000.0,                       # D-002
    nh3_per_acn=27.0, nh3_recovery=0.995,                    # D-005: US 5 434 291 A (ratio derived from volumes) / ASSUMED recovery
    apn_dist_recovery=0.98,
    mf_per_apn=4.8, naome_per_apn=1.05,                      # D-006 ASSUMED
    mf_recovery=0.90, meoh_recovery=0.97,
    oca_per_fna=1.10, hcl_per_fna=1.20, water_per_en=7.5,    # D-007: US 4 716 243 A Ex. 4a (derived)
    cake_en=0.995, filtrate_oca_recovery=0.90,
    amd_per_en=2.0, dek_per_en=2.5,                          # D-008: US 4 716 243 A (2 mol; DEK volumes derived)
    dek_recovery=0.95, oca_recovery=0.95, meoh_p_recovery=0.97,
    naoh_per_famp=1.05, naoh_wt=0.25, naoh_feed_wt=0.50, bu_per_famp=6.0,       # D-009: EP 1 841 745 B1 (15-28 wt%); butanol ASSUMED
    bu_recovery=0.998,
    cl2_per_abl=1.0, hoac_per_clabl=6.0, water_per_hoac=0.129, # D-010: US 11 618 727 B2 Ex. 1 (mol ratio read as 1:6)
    acid_recovery_hoac=0.95, acid_recovery_h2o=0.85, acid_recovery_hcl=0.90,
    ea_per_ck=3.0, ea_recovery=0.97, hcl_gas_absorb=0.98, hcl_acid_wt=0.33,
    ck_per_gda=1.2, cs2_per_gda=1.3, etoh_t_per_gda=4.0,    # D-011: US 11 834 425 B2 Ex. 1 ratios
    cs2_recovery=0.90, etoh_recovery=0.99, etoh_recovery_col=0.995,
    hcl_cyc_per_dtc=1.5, water_cyc_per_dtc=2.0,
    h2o2_per_tt=3.15, h2o2_wt=0.50, water_ox_per_tt=3.0, etoh_ppt_per_tt=3.0,
    etoh_x_per_crude=4.0, water_x_per_crude=0.8, xr_yield=0.90, ml_purge=0.05,      # D-012: stoichiometry 3 (the patent's 1.05 read as 5 % excess)
    hcl_salt_per_tsul=2.3, etoh_s_per_tsul=5.0,             # D-013: stoichiometry 2 (1.15 read as 15 % excess)
    dryer_etoh_removal=0.98,
)

PRICE = {"THCL": 28.0, "MEOH_R": 0.4}   # USD/kg ASSUMED (D-014): 200 RMB/kg within the 50-550 RMB range quoted for 2014-2018

# latent heat kJ/kg (ASSUMED handbook-order values, D-015)
LAT = {"ETOH": 840, "MEOH": 1100, "MF": 460, "NBUOH": 590, "DEK": 400, "HOAC": 395, "H2O": 2257, "EA": 395, "CS2": 360, "OCA": 400, "NH3": 1200}


class Flow(dict):
    def __missing__(self, k): return 0.0
    def mass(self): return sum(self.values())
    def add(self, o, f=1.0):
        for k, v in o.items(): self[k] = self.get(k, 0.0) + f * v
        return self


def mix(*flows):
    r = Flow()
    for f in flows: r.add(f)
    return r


def naoh_sol(kg):
    return Flow(NAOH=kg, H2O=kg * (1 - P["naoh_feed_wt"]) / P["naoh_feed_wt"])


def kmol(c, kg): return kg / MW[c]


def react(inflow, rxns):
    """conversion steps: every conversion is of the key's inlet flow (core semantics)."""
    out = Flow(inflow)
    extents = {}
    for rid in rxns:
        _, st, key, conv, _s = RXN[rid]
        nu = -st[key]
        ext = conv * kmol(key, inflow.get(key, 0.0)) / nu
        extents[rid] = ext
        for c, v in st.items():
            out[c] = out.get(c, 0.0) + v * ext * MW[c]
    for c in list(out):
        out[c] = max(out[c], 0.0)   # transient in the first passes of the recycle iteration
    return out, extents


def sep(inflow, outlets):
    """outlets: ordered dict name -> {comp: fraction} ; the last name with None gets the rest."""
    res = {k: Flow() for k in outlets}
    rest = Flow(inflow)
    rest_name = None
    for name, spec in outlets.items():
        if spec is None:
            rest_name = name
            continue
        for c, fr in spec.items():
            q = inflow.get(c, 0.0) * fr
            res[name][c] = res[name].get(c, 0.0) + q
            rest[c] = rest.get(c, 0.0) - q
    res[rest_name] = Flow({c: max(v, 0.0) for c, v in rest.items() if v > 1e-12})
    return res


def solve():
    # recycle guesses
    R = dict(nh3=Flow(NH3=0.0), mf=Flow(MF=0.0), oca=Flow(OCA=0.0), dek=Flow(DEK=0.0), bu=Flow(NBUOH=0.0),
             acid=Flow(), ea=Flow(EA=0.0), cs2=Flow(CS2=0.0), etoh=Flow(ETOH=0.0), hclint=Flow(), ml=Flow(), gda=1.0)
    S = {}
    for it in range(400):
        S = {}
        # ---- A: acrylonitrile to APN (basis 1 kmol/h acrylonitrile)
        acn = Flow(ACN=MW["ACN"] * 1.0)
        nh3_tot = P["nh3_per_acn"] * 1.0 * MW["NH3"]
        nh3_fresh = Flow(NH3=max(nh3_tot - R["nh3"].get("NH3", 0.0), 0.0))
        S["S1"] = acn; S["S2"] = nh3_fresh; S["S3"] = Flow(R["nh3"])
        feedA = mix(acn, nh3_fresh, R["nh3"])
        effA, _ = react(feedA, ["APN", "BIS"]); S["S4"] = effA
        sA = sep(effA, {"nh3": {"NH3": P["nh3_recovery"]}, "crude": None})
        S["S5"] = sA["nh3"]; S["S6"] = sA["crude"]; newR_nh3 = sA["nh3"]
        sA2 = sep(sA["crude"], {"apn": {"APN": P["apn_dist_recovery"]}, "lights": {"NH3": 1.0, "ACN": 1.0}, "res": None})
        S["S7"] = sA2["apn"]; S["S8"] = sA2["lights"]; S["S9"] = sA2["res"]
        # ---- B: formylation
        apn = S["S7"]["APN"]; napn = kmol("APN", apn)
        mf_tot = P["mf_per_apn"] * napn * MW["MF"]
        S["S10"] = Flow(MF=max(mf_tot - R["mf"].get("MF", 0.0), 0.0)); S["S11"] = Flow(R["mf"])
        naome_kg = P["naome_per_apn"] * napn * MW["NAOME"]
        S["S12"] = Flow(NAOME=naome_kg, MEOH=naome_kg * 7 / 3)       # 30 wt% solution in methanol
        effB, _ = react(mix(S["S7"], S["S10"], S["S11"], S["S12"]), ["FORM"]); S["S13"] = effB
        sB = sep(effB, {"mf": {"MF": P["mf_recovery"]}, "meoh": {"MEOH": P["meoh_recovery"]}, "fna": None})
        S["S14"] = sB["mf"]; S["S15"] = sB["meoh"]; S["S16"] = sB["fna"]; newR_mf = sB["mf"]
        # ---- C: enamine
        nfna = kmol("FNA", S["S16"]["FNA"])
        oca_tot = P["oca_per_fna"] * nfna * MW["OCA"]
        S["S17"] = Flow(OCA=max(oca_tot - R["oca"].get("OCA", 0.0), 0.0)); S["S18"] = Flow(R["oca"])
        hcl_need = P["hcl_per_fna"] * nfna + kmol("NAOME", S["S16"].get("NAOME", 0.0))   # mol HCl
        hcl_int_av = R["hclint"].get("HCL", 0.0)
        # internal HCl acid is shared between C and T; here C takes up to its need
        hcl_C_int = min(hcl_need * MW["HCL"], hcl_int_av * 0.55)
        hcl_C_buy = hcl_need * MW["HCL"] - hcl_C_int
        S["S19"] = Flow(HCL=hcl_C_buy, H2O=hcl_C_buy * (1 - P["hcl_acid_wt"]) / P["hcl_acid_wt"])
        S["S20"] = Flow(HCL=hcl_C_int, H2O=hcl_C_int * (1 - P["hcl_acid_wt"]) / P["hcl_acid_wt"])
        en_form = nfna * 0.93 * MW["EN"]
        S["S21"] = Flow(H2O=P["water_per_en"] * en_form)
        effC, _ = react(mix(S["S16"], S["S17"], S["S18"], S["S19"], S["S20"], S["S21"]), ["ENAM", "NEUT1"]); S["S22"] = effC
        sC = sep(effC, {"cake": {"EN": P["cake_en"], "H2O": 0.03, "OCA": 0.005, "NACL": 0.01}, "filtrate": None})
        S["S23"] = sC["cake"]; S["S24"] = sC["filtrate"]
        nhcl_f = kmol("HCL", S["S24"].get("HCL", 0.0))
        S["S25"] = naoh_sol(nhcl_f * MW["NAOH"])
        effF, _ = react(mix(S["S24"], S["S25"]), ["NEUT_F"]); S["S26"] = effF
        sF = sep(effF, {"oca": {"OCA": P["filtrate_oca_recovery"]}, "ww": None}); S["S27"] = sF["oca"]; S["S28"] = sF["ww"]
        newR_oca_C = sF["oca"]
        # ---- D: pyrimidine ring
        nen = kmol("EN", S["S23"]["EN"])
        amdhcl = P["amd_per_en"] * nen * MW["AMDHCL"]; S["S29"] = Flow(AMDHCL=amdhcl)
        nm = P["amd_per_en"] * nen * MW["NAOME"]; S["S30"] = Flow(NAOME=nm, MEOH=nm * 7 / 3)
        effL, _ = react(mix(S["S29"], S["S30"]), ["LIB"]); S["S31"] = effL
        sL = sep(effL, {"nacl": {"NACL": 1.0}, "amd": None}); S["S32"] = sL["nacl"]; S["S33"] = sL["amd"]
        dek_tot = P["dek_per_en"] * S["S23"]["EN"]
        S["S34"] = Flow(DEK=max(dek_tot - R["dek"].get("DEK", 0.0), 0.0)); S["S35"] = Flow(R["dek"])
        effD, _ = react(mix(S["S23"], S["S33"], S["S34"], S["S35"]), ["PYR"]); S["S36"] = effD
        sD = sep(effD, {"cake": {"FAMP": 0.995, "DEK": 0.03, "OCA": 0.01, "H2O": 0.10, "NACL": 0.02}, "filtrate": None})
        S["S37"] = sD["cake"]; S["S38"] = sD["filtrate"]
        sD2 = sep(S["S38"], {"meoh": {"MEOH": P["meoh_p_recovery"]}, "dek": {"DEK": P["dek_recovery"]},
                              "oca": {"OCA": P["oca_recovery"]}, "res": None})
        S["S39"] = sD2["meoh"]; S["S40"] = sD2["dek"]; S["S41"] = sD2["oca"]; S["S42"] = sD2["res"]
        newR_dek = sD2["dek"]; newR_oca_D = sD2["oca"]
        # ---- E: hydrolysis to GDA
        nfamp = kmol("FAMP", S["S37"]["FAMP"])
        naoh_kg = P["naoh_per_famp"] * nfamp * MW["NAOH"]
        S["S43"] = naoh_sol(naoh_kg); S["S108"] = Flow(H2O=naoh_kg * (1 - P["naoh_wt"]) / P["naoh_wt"] - S["S43"]["H2O"])
        bu_tot = P["bu_per_famp"] * S["S37"]["FAMP"]
        S["S44"] = Flow(NBUOH=max(bu_tot - R["bu"].get("NBUOH", 0.0), 0.0)); S["S45"] = Flow(R["bu"])
        effE, _ = react(mix(S["S37"], S["S43"], S["S108"], S["S44"], S["S45"]), ["HYD"]); S["S46"] = effE
        sE = sep(effE, {"org": {"GDA": 0.995, "NBUOH": 0.97, "DEK": 1.0, "OCA": 1.0, "MEOH": 1.0, "H2O": 0.02}, "aq": None})
        S["S47"] = sE["org"]; S["S48"] = sE["aq"]
        sE2 = sep(S["S47"], {"bu": {"NBUOH": P["bu_recovery"]}, "res": {"DEK": 1.0, "MEOH": 1.0, "OCA": 1.0, "H2O": 1.0}, "gda": None})
        S["S49"] = sE2["bu"]; S["S50"] = sE2["res"]; S["S51"] = sE2["gda"]; newR_bu = sE2["bu"]
        g = S["S51"]["GDA"]
        # ---- K: chloroketone (sized on 1.2 mol per mol GDA of the previous pass)
        ck_need = P["ck_per_gda"] * R["gda"] / MW["GDA"] if it else 0.0
        abl_kmol = ck_need / (0.97 * 0.96 * 0.99) if ck_need else 0.0
        S["S52"] = Flow(ABL=abl_kmol * MW["ABL"])
        S["S53"] = Flow(CL2=0.97 * abl_kmol * MW["CL2"] * P["cl2_per_abl"])
        effK1, _ = react(mix(S["S52"], S["S53"]), ["CHL"]); S["S54"] = effK1
        sK1 = sep(effK1, {"hcl": {"HCL": P["hcl_gas_absorb"]}, "liq": None}); S["S55"] = sK1["hcl"]; S["S56"] = sK1["liq"]
        nclabl = kmol("CLABL", S["S56"].get("CLABL", 0.0))
        hoac_tot = P["hoac_per_clabl"] * nclabl * MW["HOAC"]
        S["S57"] = Flow(HOAC=max(hoac_tot - R["acid"].get("HOAC", 0.0), 0.0))
        S["S109"] = Flow(H2O=max(hoac_tot * P["water_per_hoac"] - R["acid"].get("H2O", 0.0), 0.0)); S["S58"] = Flow(R["acid"])
        effK2, _ = react(mix(S["S56"], S["S57"], S["S58"], S["S109"]), ["OPEN"]); S["S59"] = effK2
        sK2 = sep(effK2, {"co2": {"CO2": 1.0}, "liq": None}); S["S60"] = sK2["co2"]; S["S61"] = sK2["liq"]
        sK3 = sep(S["S61"], {"acid": {"HOAC": P["acid_recovery_hoac"], "H2O": P["acid_recovery_h2o"], "HCL": P["acid_recovery_hcl"]}, "crude": None})
        S["S62"] = sK3["acid"]; S["S63"] = sK3["crude"]; newR_acid = sK3["acid"]
        n_q = kmol("HOAC", S["S63"].get("HOAC", 0.0)) + kmol("HCL", S["S63"].get("HCL", 0.0))
        S["S64"] = naoh_sol(n_q * MW["NAOH"])
        effQ, _ = react(mix(S["S63"], S["S64"]), ["NEUT_Q", "NEUT_QH"]); S["S65"] = effQ
        ea_tot = P["ea_per_ck"] * S["S65"]["CK"]
        S["S66"] = Flow(EA=max(ea_tot - R["ea"].get("EA", 0.0), 0.0)); S["S67"] = Flow(R["ea"])
        sK4 = sep(mix(S["S65"], S["S66"], S["S67"]), {"org": {"CK": 0.99, "EA": 0.99}, "aq": None}); S["S68"] = sK4["org"]; S["S69"] = sK4["aq"]
        sK5 = sep(S["S68"], {"ea": {"EA": P["ea_recovery"]}, "ck": None}); S["S70"] = sK5["ea"]; S["S71"] = sK5["ck"]; newR_ea = sK5["ea"]
        # HCl absorber (internal acid)
        hclg = S["S55"].get("HCL", 0.0)
        S["S72"] = Flow(H2O=hclg * (1 - P["hcl_acid_wt"]) / P["hcl_acid_wt"])
        S["S73"] = mix(S["S55"], S["S72"])         # internal HCl acid 31 wt%
        # ---- T: thiazole
        ngda = kmol("GDA", S["S51"]["GDA"])
        cs2_tot = P["cs2_per_gda"] * ngda * MW["CS2"]
        S["S74"] = Flow(CS2=max(cs2_tot - R["cs2"].get("CS2", 0.0), 0.0)); S["S75"] = Flow(R["cs2"])
        ck_fed = P["ck_per_gda"] * ngda * MW["CK"]
        S["S76"] = Flow(S["S71"])  # the chloroketone cut, sized on 1.2 mol per mol of GDA
        etoh_T = P["etoh_t_per_gda"] * S["S51"]["GDA"]
        S["S77"] = Flow(ETOH=etoh_T)
        effT1, _ = react(mix(S["S51"], S["S74"], S["S75"], S["S71"], S["S77"]), ["DTC"]); S["S78"] = effT1
        sT1 = sep(effT1, {"cake": {"DTC": 0.995, "ETOH": 0.05}, "filtrate": None}); S["S79"] = sT1["cake"]; S["S80"] = sT1["filtrate"]
        sT2 = sep(S["S80"], {"cs2": {"CS2": P["cs2_recovery"]}, "etoh": {"ETOH": P["etoh_recovery"]}, "res": None})
        S["S81"] = sT2["cs2"]; S["S82"] = sT2["etoh"]; S["S83"] = sT2["res"]; newR_cs2 = sT2["cs2"]
        ndtc = kmol("DTC", S["S79"]["DTC"])
        hcl_T = P["hcl_cyc_per_dtc"] * ndtc * MW["HCL"]
        hcl_T_int = min(hcl_T, hcl_int_av * 0.45); hcl_T_buy = hcl_T - hcl_T_int
        S["S84"] = Flow(HCL=hcl_T_buy, H2O=hcl_T_buy * (1 - P["hcl_acid_wt"]) / P["hcl_acid_wt"])
        S["S85"] = Flow(HCL=hcl_T_int, H2O=hcl_T_int * (1 - P["hcl_acid_wt"]) / P["hcl_acid_wt"])
        S["S86"] = Flow(H2O=P["water_cyc_per_dtc"] * S["S79"]["DTC"])
        effT3, ext3 = react(mix(S["S79"], S["S84"], S["S85"], S["S86"]), ["CYC"]); S["S87"] = effT3
        nneut = kmol("HCL", effT3.get("HCL", 0.0)) + kmol("HOAC", effT3.get("HOAC", 0.0))
        S["S88"] = naoh_sol(nneut * MW["NAOH"])
        effT4, _ = react(mix(S["S87"], S["S88"]), ["NEUT_HCL", "NEUT_AC"]); S["S89"] = effT4
        sT3 = sep(effT4, {"cake": {"TT": 0.99, "H2O": 0.10}, "filtrate": None}); S["S90"] = sT3["cake"]; S["S91"] = sT3["filtrate"]
        # ---- O: oxidation in water (Yoshida and Udoki 1952), alcohol only as antisolvent after the peroxide is spent
        ntt = kmol("TT", S["S90"]["TT"])
        h2o2_kg = P["h2o2_per_tt"] * ntt * MW["H2O2"]
        S["S92"] = Flow(H2O2=h2o2_kg, H2O=h2o2_kg * (1 - P["h2o2_wt"]) / P["h2o2_wt"])
        S["S110"] = Flow(H2O=P["water_ox_per_tt"] * S["S90"]["TT"])
        effO, _ = react(mix(S["S90"], S["S92"], S["S110"]), ["OX"]); S["S93"] = effO
        etoh_O = P["etoh_ppt_per_tt"] * S["S90"]["TT"]
        S["S105"] = Flow(ETOH=etoh_O)
        sO = sep(mix(effO, S["S105"]), {"cake": {"TSUL": 0.995, "ETOH": 0.03, "H2O": 0.03}, "filtrate": None}); S["S94"] = sO["cake"]; S["S95"] = sO["filtrate"]
        # ---- S: salt formation (the mother liquor of the recrystallisation returns here)
        ntsul = kmol("TSUL", S["S94"]["TSUL"])
        hcl_S = P["hcl_salt_per_tsul"] * ntsul * MW["HCL"]
        S["S96"] = Flow(HCL=hcl_S)
        etoh_S = P["etoh_s_per_tsul"] * S["S94"]["TSUL"]
        S["S119"] = Flow(R["ml"])
        S["S106"] = Flow(ETOH=max(etoh_S - S["S119"].get("ETOH", 0.0), 0.0))
        effS, _ = react(mix(S["S94"], S["S96"], S["S106"], S["S119"]), ["SALT"]); S["S97"] = effS
        sS = sep(effS, {"cake": {"THCL": 0.995, "ETOH": 0.02}, "filtrate": None}); S["S98"] = sS["cake"]; S["S99"] = sS["filtrate"]
        # ---- X: recrystallisation to the pharma grade (water/ethanol, carbon, cooling): ASSUMED
        S["S113"] = Flow(H2O=P["water_x_per_crude"] * S["S98"]["THCL"])
        etoh_X = P["etoh_x_per_crude"] * S["S98"]["THCL"]
        S["S114"] = Flow(ETOH=etoh_X)
        sX = sep(mix(S["S98"], S["S113"], S["S114"]), {"cake": {"THCL": P["xr_yield"], "ETOH": 0.02, "H2O": 0.02}, "ml": None})
        S["S115"] = sX["cake"]; S["S116"] = sX["ml"]
        S["S118"] = Flow({c: v * P["ml_purge"] for c, v in S["S116"].items()})
        newR_ml = Flow({c: v * (1 - P["ml_purge"]) for c, v in S["S116"].items()})
        sS2 = sep(S["S115"], {"vap": {"ETOH": P["dryer_etoh_removal"], "H2O": 0.9}, "prod": None}); S["S100"] = sS2["vap"]; S["S101"] = sS2["prod"]
        # ---- N: neutralise the sulfuric acid and HCl of the salt filtrate before the ethanol column
        nbase = kmol("HCL", S["S99"].get("HCL", 0.0)) + 2 * kmol("H2SO4", S["S99"].get("H2SO4", 0.0))
        S["S120"] = naoh_sol(nbase * MW["NAOH"])
        effN, _ = react(mix(S["S99"], S["S120"]), ["NEUT_W1", "NEUT_W2"]); S["S121"] = effN
        # ---- E: ethanol recovery
        sEt = sep(mix(S["S95"], S["S121"], S["S100"], S["S118"]), {"etoh": {"ETOH": P["etoh_recovery_col"]}, "ww": None}); S["S102"] = sEt["etoh"]; S["S103"] = sEt["ww"]
        etoh_dem = etoh_T + etoh_O + etoh_S - S["S119"].get("ETOH", 0.0) + etoh_X
        # ---- W: effluent neutralisation
        wmix = mix(S["S28"], S["S48"], S["S69"], S["S91"], S["S103"])
        net = kmol("HCL", wmix.get("HCL", 0.0)) + 2 * kmol("H2SO4", wmix.get("H2SO4", 0.0)) - kmol("NAOH", wmix.get("NAOH", 0.0))
        S["S122"] = naoh_sol(max(net, 0.0) * MW["NAOH"]) if net > 0 else Flow()
        hcl_need = max(-net, 0.0) * MW["HCL"]
        S["S123"] = Flow(HCL=hcl_need, H2O=hcl_need * (1 - P["hcl_acid_wt"]) / P["hcl_acid_wt"]) if net < 0 else Flow()
        effW, _ = react(mix(wmix, S["S122"], S["S123"]), ["NEUT_W1", "NEUT_W2"]); S["S124"] = effW
        # ethanol supply: recovered streams of T (S82) and E (S102), split to the four users; fresh makes up
        etoh_rec = mix(S["S82"], S["S102"]).get("ETOH", 0.0)
        tot_fresh = max(etoh_dem - etoh_rec, 0.0)
        S["S104"] = Flow(ETOH=tot_fresh)
        # (the ethanol put into the reactors above is the total; the recycle share is bookkeeping:
        #  the fresh feed is S104 and the recovered is S82+S102 into the same header)
        # convergence update
        new = dict(nh3=newR_nh3, mf=newR_mf, oca=mix(newR_oca_C, newR_oca_D), dek=newR_dek, bu=newR_bu, acid=newR_acid,
                   ea=newR_ea, cs2=newR_cs2, etoh=Flow(ETOH=etoh_rec), hclint=S["S73"], ml=newR_ml, gda=g)
        diff = 0.0
        for k in new:
            if k == "gda": diff += abs(new[k] - R[k]); continue
            for c in set(new[k]) | set(R[k]):
                diff += abs(new[k].get(c, 0.0) - R[k].get(c, 0.0))
        R.update({k: v for k, v in new.items()})
        if diff < 1e-10 and it > 5: break
    # internal HCl acid consumed / surplus: S73 total produced; consumers took S20 + S85
    used = S["S20"].get("HCL", 0.0) + S["S85"].get("HCL", 0.0)
    surplus = max(S["S73"]["HCL"] - used, 0.0)
    S["S77"] = Flow(ETOH=P["etoh_t_per_gda"] * S["S51"]["GDA"])
    return S, R, surplus, it




# =========================================================================================
# Topology: every unit with its block, class, inlet and outlet streams (stream ids are the keys
# of S in solve()); recycles are the streams S5, S14, S27/S41, S40, S49, S62, S70, S81, S82/S102.
# =========================================================================================
BLOCKS = [
    ("APN", "Acrylonitrile amination to 3-aminopropionitrile"),
    ("FORM", "Formylation to the sodium enolate (methyl formate, methoxide)"),
    ("ENAM", "Enamine with 2-chloroaniline in water"),
    ("PYR", "Pyrimidine ring closure with acetamidine"),
    ("GDA", "Alkaline hydrolysis and Grewe diamine isolation"),
    ("CK", "3-Chloro-4-oxopentyl acetate from acetylbutyrolactone"),
    ("THIA", "Dithiocarbamate, cyclisation and thiothiamine"),
    ("OXID", "Hydrogen peroxide oxidation to thiamine sulfate"),
    ("SALT", "Chloride hydrochloride formation, filtration and drying"),
    ("SOLV", "Ethanol recovery and distribution"),
]
# id, block, class, title, ins, outs, kind, extra
U = [
    ("RA", "APN", "ReactingChemicals", "Amination reactor (liquid ammonia, acidic ion exchanger, 323 K, 18 MPa)", ["S1", "S2", "S5"], ["S4"], "react", {"reactions": ["APN", "BIS"]}),
    ("SA1", "APN", "SeparatingByFlash", "Ammonia flash and recycle", ["S4"], ["S5", "S6"], "sep", {"rec": {"S5": {"NH3": "nh3_recovery"}}}),
    ("SA2", "APN", "Distilling", "Aminopropionitrile distillation (lights, bis-adduct residue)", ["S6"], ["S7", "S8", "S9"], "sep", {"rec": {"S7": {"APN": "apn_dist_recovery"}, "S8": {"NH3": 1.0, "ACN": 1.0}}}),
    ("RB", "FORM", "ReactingChemicals", "Formylation reactor", ["S7", "S10", "S12", "S14"], ["S13"], "react", {"reactions": ["FORM"]}),
    ("SB", "FORM", "Distilling", "Methyl formate and methanol recovery", ["S13"], ["S14", "S15", "S16"], "sep", {"rec": {"S14": {"MF": "mf_recovery"}, "S15": {"MEOH": "meoh_recovery"}}}),
    ("RC", "ENAM", "ReactingChemicals", "Enamine reactor (aqueous HCl, pH 1.2 to 1.5)", ["S16", "S17", "S19", "S20", "S21", "S27", "S41"], ["S22"], "react", {"reactions": ["ENAM", "NEUT1"]}),
    ("FC", "ENAM", "SeparatingMechanically", "Enamine filter and wash", ["S22"], ["S23", "S24"], "sep", {"rec": {"S23": {"EN": "cake_en", "H2O": 0.03, "OCA": 0.005, "NACL": 0.01}}}),
    ("RF", "ENAM", "ReactingChemicals", "Filtrate neutralisation", ["S24", "S25"], ["S26"], "react", {"reactions": ["NEUT_F"]}),
    ("SF", "ENAM", "Separating", "2-Chloroaniline recovery from the filtrate", ["S26"], ["S27", "S28"], "sep", {"rec": {"S27": {"OCA": "filtrate_oca_recovery"}}}),
    ("RL", "PYR", "ReactingChemicals", "Acetamidine liberation (methoxide in methanol)", ["S29", "S30"], ["S31"], "react", {"reactions": ["LIB"]}),
    ("FL", "PYR", "SeparatingMechanically", "Sodium chloride filter", ["S31"], ["S32", "S33"], "sep", {"rec": {"S32": {"NACL": 1.0}}}),
    ("RD", "PYR", "ReactingChemicals", "Pyrimidine reactor (2 mol acetamidine per mol enamine, 323 K)", ["S23", "S33", "S34", "S40"], ["S36"], "react", {"reactions": ["PYR"]}),
    ("FD", "PYR", "SeparatingMechanically", "Formylaminomethylpyrimidine filter", ["S36"], ["S37", "S38"], "sep", {"rec": {"S37": {"FAMP": 0.995, "DEK": 0.03, "OCA": 0.01, "H2O": 0.10, "NACL": 0.02}}}),
    ("SD", "PYR", "Distilling", "Solvent and 2-chloroaniline recovery from the filtrate", ["S38"], ["S39", "S40", "S41", "S42"], "sep", {"rec": {"S39": {"MEOH": "meoh_p_recovery"}, "S40": {"DEK": "dek_recovery"}, "S41": {"OCA": "oca_recovery"}}}),
    ("RE", "GDA", "ReactingChemicals", "Hydrolysis reactor (20 wt% NaOH, butanol, 333 to 358 K)", ["S37", "S43", "S44", "S49", "S108"], ["S46"], "react", {"reactions": ["HYD"]}),
    ("SE", "GDA", "SeparatingByPhaseSeparation", "Phase separator (butanol phase / aqueous formate)", ["S46"], ["S47", "S48"], "sep", {"rec": {"S47": {"GDA": 0.995, "NBUOH": 0.97, "DEK": 1.0, "OCA": 1.0, "MEOH": 1.0, "H2O": 0.02}}}),
    ("SE2", "GDA", "Evaporating", "Butanol evaporation and Grewe diamine solid", ["S47"], ["S49", "S50", "S51"], "sep", {"rec": {"S49": {"NBUOH": "bu_recovery"}, "S50": {"DEK": 1.0, "MEOH": 1.0, "OCA": 1.0, "H2O": 1.0}}}),
    ("RK1", "CK", "ReactingChemicals", "Chlorination of acetylbutyrolactone", ["S52", "S53"], ["S54"], "react", {"reactions": ["CHL"]}),
    ("SK1", "CK", "SeparatingByFlash", "HCl gas separator", ["S54"], ["S55", "S56"], "sep", {"rec": {"S55": {"HCL": "hcl_gas_absorb"}}}),
    ("RK2", "CK", "ReactingChemicals", "Ring opening and decarboxylation in aqueous acetic acid (413 K, 2 MPa)", ["S56", "S57", "S62", "S109"], ["S59"], "react", {"reactions": ["OPEN"]}),
    ("SK2", "CK", "SeparatingByFlash", "CO2 let-down", ["S59"], ["S60", "S61"], "sep", {"rec": {"S60": {"CO2": 1.0}}}),
    ("SK3", "CK", "Distilling", "Acetic acid and water recovery", ["S61"], ["S62", "S63"], "sep", {"rec": {"S62": {"HOAC": "acid_recovery_hoac", "H2O": "acid_recovery_h2o", "HCL": "acid_recovery_hcl"}}}),
    ("RQ", "CK", "ReactingChemicals", "Quench with sodium hydroxide", ["S63", "S64"], ["S65"], "react", {"reactions": ["NEUT_Q", "NEUT_QH"]}),
    ("XK", "CK", "SeparatingByContact", "Ethyl acetate extraction", ["S65", "S66", "S70"], ["S68", "S69"], "sep", {"rec": {"S68": {"CK": 0.99, "EA": 0.99}}}),
    ("SK5", "CK", "Distilling", "Ethyl acetate recovery, chloroketone cut", ["S68"], ["S70", "S71"], "sep", {"rec": {"S70": {"EA": "ea_recovery"}}}),
    ("AH", "CK", "Absorbing", "HCl absorber (33 wt% acid)", ["S55", "S72"], ["S73"], "mix", {}),
    ("SPH", "CK", "SplittingMaterial", "Internal HCl acid distribution", ["S73"], ["S20", "S85"], "split", {}),
    ("RT1", "THIA", "ReactingChemicals", "Dithiocarbamate reactor (323 K, 10 min)", ["S51", "S71", "S74", "S77", "S81"], ["S78"], "react", {"reactions": ["DTC"]}),
    ("FT1", "THIA", "SeparatingMechanically", "Dithiocarbamate filter", ["S78"], ["S79", "S80"], "sep", {"rec": {"S79": {"DTC": 0.995, "ETOH": 0.05}}}),
    ("ST", "THIA", "Distilling", "CS2 and ethanol recovery, residue", ["S80"], ["S81", "S82", "S83"], "sep", {"rec": {"S81": {"CS2": "cs2_recovery"}, "S82": {"ETOH": "etoh_recovery"}}}),
    ("RT2", "THIA", "ReactingChemicals", "Cyclisation with HCl (351 K)", ["S79", "S84", "S85", "S86"], ["S87"], "react", {"reactions": ["CYC"]}),
    ("RT3", "THIA", "ReactingChemicals", "Neutralisation to pH 7", ["S87", "S88"], ["S89"], "react", {"reactions": ["NEUT_HCL", "NEUT_AC"]}),
    ("FT2", "THIA", "SeparatingMechanically", "Thiothiamine filter", ["S89"], ["S90", "S91"], "sep", {"rec": {"S90": {"TT": 0.99, "H2O": 0.10}}}),
    ("RO", "OXID", "ReactingChemicals", "Oxidation reactor (hydrogen peroxide, 298 K)", ["S90", "S92", "S110"], ["S93"], "react", {"reactions": ["OX"]}),
    ("FO", "OXID", "SeparatingMechanically", "Alcohol precipitation and thiamine sulfate filter (273 K)", ["S93", "S105"], ["S94", "S95"], "sep", {"rec": {"S94": {"TSUL": 0.995, "ETOH": 0.03, "H2O": 0.03}}}),
    ("RS", "SALT", "ReactingChemicals", "Chloride hydrochloride reactor (ethanolic HCl, 333 K)", ["S94", "S96", "S106", "S119"], ["S97"], "react", {"reactions": ["SALT"]}),
    ("FS", "SALT", "SeparatingMechanically", "Product filter (273 K)", ["S97"], ["S98", "S99"], "sep", {"rec": {"S98": {"THCL": 0.995, "ETOH": 0.02}}}),
    ("XR", "SALT", "Separating", "Recrystallisation (water and ethanol, carbon, 353 K to 278 K), filter", ["S98", "S113", "S114"], ["S115", "S116"], "sep", {"rec": {"S115": {"THCL": "xr_yield", "ETOH": 0.02, "H2O": 0.02}}}),
    ("SPM", "SALT", "SplittingMaterial", "Mother liquor split (95 % to the salt reactor, 5 % purge)", ["S116"], ["S119", "S118"], "split", {}),
    ("DS", "SALT", "Drying", "Vacuum dryer", ["S115"], ["S100", "S101"], "sep", {"rec": {"S100": {"ETOH": "dryer_etoh_removal", "H2O": 0.9}}}),
    ("RN", "SOLV", "ReactingChemicals", "Neutralisation of the salt filtrate (H2SO4, HCl) before the ethanol column", ["S99", "S120"], ["S121"], "react", {"reactions": ["NEUT_W1", "NEUT_W2"]}),
    ("RW", "SOLV", "ReactingChemicals", "Effluent neutralisation", ["S28", "S48", "S69", "S91", "S103", "S123"], ["S124"], "react", {"reactions": ["NEUT_W1", "NEUT_W2"]}),
    ("SE3", "SOLV", "Distilling", "Ethanol column (filtrates and dryer vapour)", ["S95", "S121", "S100", "S118"], ["S102", "S103"], "sep", {"rec": {"S102": {"ETOH": "etoh_recovery"}}}),
    ("SPE", "SOLV", "SplittingMaterial", "Ethanol header (recovered and fresh, to the three users)", ["S82", "S102", "S104"], ["S77", "S105", "S106", "S114"], "split", {}),
]
# feeds: id -> (title, [(stream, port)])
FEEDS = {
    "ACNF": ("Acrylonitrile (acrylonitrile-1)", [("S1", "out")]),
    "NH3F": ("Ammonia make-up (ammonia-1)", [("S2", "out")]),
    "MFF": ("Methyl formate make-up", [("S10", "out")]),
    "NAOMEF": ("Sodium methoxide 30 wt% in methanol", [("S12", "o1"), ("S30", "o2")]),
    "OCAF": ("2-Chloroaniline make-up", [("S17", "out")]),
    "HCLAQF": ("Hydrochloric acid 33 wt% make-up (hydrogen-chloride-1)", [("S19", "o1"), ("S84", "o2"), ("S123", "o3")]),
    "HCLGF": ("Hydrogen chloride, anhydrous", [("S96", "out")]),
    "WATERF": ("Process water", [("S21", "o1"), ("S72", "o2"), ("S86", "o3"), ("S108", "o4"), ("S109", "o5"), ("S110", "o6"), ("S113", "o7")]),
    "AMDHCLF": ("Acetamidine hydrochloride", [("S29", "out")]),
    "DEKF": ("3-Pentanone make-up", [("S34", "out")]),
    "NAOHF": ("Sodium hydroxide 50 wt% solution (chlor-alkali-1)", [("S25", "o1"), ("S64", "o2"), ("S88", "o3"), ("S43", "o4"), ("S120", "o5")]),
    "BUF": ("1-Butanol make-up", [("S44", "out")]),
    "ABLF": ("alpha-Acetyl-gamma-butyrolactone", [("S52", "out")]),
    "CL2F": ("Chlorine (chlor-alkali-1)", [("S53", "out")]),
    "HOACF": ("Acetic acid make-up (acetic-acid-1)", [("S57", "out")]),
    "EAF": ("Ethyl acetate make-up", [("S66", "out")]),
    "CS2F": ("Carbon disulfide make-up", [("S74", "out")]),
    "H2O2F": ("Hydrogen peroxide 50 wt% (hydrogen-peroxide-1)", [("S92", "out")]),
    "ETOHF": ("Ethanol make-up", [("S104", "out")]),
}
PRODUCTS = {  # id: (title, category, [(stream, port)])
    "THCL": ("Thiamine chloride hydrochloride, dried, to packing", "product", [("S101", "in")]),
    "MEOHR": ("Recovered methanol (co-product, 95+ wt%)", "by_product", [("S15", "o1"), ("S39", "o2")]),
    "OFFG": ("Ammonia and acrylonitrile lights to scrubber and thermal oxidiser", "off_gas", [("S8", "in")]),
    "CO2V": ("Carbon dioxide vent of the ring opening", "off_gas", [("S60", "in")]),
    "RESID": ("Organic residues to incineration", "solid_waste", [("S9", "o1"), ("S42", "o2"), ("S50", "o3"), ("S83", "o4")]),
    "SOLIDW": ("Sodium chloride cake to landfill", "solid_waste", [("S32", "in")]),
    "WW": ("Aqueous effluents to wastewater treatment", "wastewater", [("S124", "in")]),
}
STREAM_TITLES = {}


HEAT_UP = {"RB": 343.15, "RD": 323.15, "RE": 373.15, "RK2": 413.15, "RT2": 351.15, "RS": 333.15, "RT1": 323.15}
OVER = {"SA1": ["S5"], "SA2": ["S8"], "SB": ["S14", "S15"], "SD": ["S39", "S40", "S41"], "SE2": ["S49"], "SK3": ["S62"],
        "SK5": ["S70"], "ST": ["S81", "S82"], "SE3": ["S102"], "DS": ["S100"]}
DH_NEUT = 57.1      # kJ/mol of NaOH neutralised by a strong acid (textbook value, 298 K)
DH_OX = 907.0       # kJ/mol of thiothiamine: S0 + 3 H2O2 -> H2SO4 + 2 H2O from formation enthalpies (DESIGN.md L-2)
NEUT_STEPS = {"RF": ("S25", "NAOH"), "RQ": ("S64", "NAOH"), "RT3": ("S88", "NAOH"), "RN": ("S120", "NAOH"), "RW": ("S123", "HCL")}


def energy(S, scale):
    """ASSUMED utility duties per step (kW): (utility, step, kind, kW). Steam only where a column or evaporator boils;
    hot water at 353 K (not steam) on every step that holds carbon disulfide (RT1, ST)."""
    out = []
    reflux = 1.0   # ASSUMED: boil-up at twice the overhead's latent heat
    for u, lst in OVER.items():
        rf = 0.0 if u == "SA1" else reflux     # the ammonia flash has no reflux
        q = sum(m * scale * LAT.get(c, 400) * (1 + rf) / 3600.0 for sid in lst for c, m in S[sid].items())
        ut = "HWT" if u == "ST" else "MPS"
        out.append((ut, u, "heat", q))
        out.append(("CW", u, "cooling", 0.95 * q))
    for u, T in HEAT_UP.items():
        feed = sum(sum(S[i].values()) for un in U if un[0] == u for i in un[4]) * scale
        q = feed * 2.5 * (T - 298.15) * 0.5 / 3600.0      # cp 2.5 kJ/(kg K) ASSUMED, half recovered
        out.append(("HWT" if u == "RT1" else "MPS", u, "heat", q))
    for u, (sid, comp) in NEUT_STEPS.items():
        n = S[sid][comp] * scale / MW[comp]
        out.append(("CW", u, "cooling", n * DH_NEUT * 1000.0 / 3600.0))
    nox = 0.98 * S["S90"]["TT"] * scale / MW["TT"]
    out.append(("CW", "RO", "cooling", nox * DH_OX * 1000.0 / 3600.0))
    return out


def throughput(S, scale):
    inl = {"APN": ["S4"], "FORM": ["S13"], "ENAM": ["S22"], "PYR": ["S36"], "GDA": ["S46"], "CK": ["S54", "S59"],
           "THIA": ["S78", "S87"], "OXID": ["S93"], "SALT": ["S97"], "SOLV": ["S102"]}
    return {b: sum(sum(S[s].values()) for s in lst) * scale for b, lst in inl.items()}


def rec_value(v):
    return P[v] if isinstance(v, str) else v


def comp_of(flow):
    t = sum(flow.values())
    return {c: v / t for c, v in flow.items() if v / t > 1e-9}


def build():
    S, R, surplus, it = solve()
    scale = P["capacity_t_a"] * 1000.0 / P["hours"] / S["S101"]["THCL"]
    return S, R, surplus, it, scale


def write_files(S, scale, it):
    # ---- materials
    comps = []
    for k, (name, f, cas, pmi) in COMP.items():
        d = {"id": k, "name": name, "formula": f, "molar_mass": MW[k]}
        if cas: d["cas"] = cas
        if pmi: d["pmi_class"] = pmi
        comps.append(d)
    mat = {"schema": "cheme/process/v1", "kind": "materials", "components": comps,
           "templates": [{"id": "all", "title": "Every component of the plant (each stream carries its own)", "components": list(COMP)},
                         {"id": "co2", "title": "The CO2 vent (an emission to air)", "components": ["CO2"]}],
           "property_method": {"adapter": "thermo", "status": "placeholder"}}
    hdr_m = ("# Components of thiamine-1. Schema cheme/process/v1 (`cheme schema process-materials`). Molar masses in\n"
             "# kg/kmol from IUPAC 2021 abridged standard atomic weights applied to the formula; CAS numbers where one is\n"
             "# registered for the species, otherwise none (intermediates named for this route only). GENERATED by\n"
             "# scripts/thiamine_balance.py: edit the script. No thermodynamic data are given: the balances are\n"
             "# mass, component and element balances only (DESIGN.md L-1).\n")
    (HERE / "process" / "materials.yaml").write_text(hdr_m + yaml.safe_dump(mat, sort_keys=False, width=200), encoding="utf-8", newline="\n")
    # ---- reactions
    used = {r for u in U for r in u[7].get("reactions", [])}
    rx = []
    for rid, (eq, st, key, conv, src) in RXN.items():
        if rid not in used: continue
        rx.append({"id": rid, "title": eq, "equation": eq.replace("->", "->"),
                   "stoichiometry": st, "phase": "liquid",
                   "conversion": {"key": key, "value": conv, "provenance": "assumed" if "ASSUMED" in src or conv in (1.0,) else "given", "source": src},
                   "sources": [src]})
    # reactions list: conversions are carried by the steps (conversion: {...}); keep reaction-level info lean
    for r in rx:
        r["conversion"] = {"key": r["conversion"]["key"], "value": r["conversion"]["value"], "provenance": r["conversion"]["provenance"], "source": r["conversion"]["source"]}
    rxdoc = {"schema": "cheme/reactions/v1", "kind": "reactions", "reactions": rx}
    hdr_r = ("# Reactions of thiamine-1. Schema cheme/reactions/v1. GENERATED by scripts/thiamine_balance.py.\n"
             "# Stoichiometry is checked against the components' formulas by `cheme validate`. The conversions are\n"
             "# the steps' (process/flowsheet.yaml, `conversion:`); their sources are the patents named in each\n"
             "# reaction's `sources` (DESIGN.md SRC-1..SRC-9). No heats of reaction are given (no open data read;\n"
             "# DESIGN.md L-2): `cheme process reactor-hazards` is therefore not run.\n")
    (HERE / "process" / "reactions.yaml").write_text(hdr_r + yaml.safe_dump(rxdoc, sort_keys=False, width=250), encoding="utf-8", newline="\n")
    # ---- flowsheet
    blkof = {u[0]: u[1] for u in U}
    stream_from, stream_to = {}, {}
    for u in U:
        for s in u[5]: stream_from[s] = f"{u[0]}.{s.lower()}"
        for s in u[4]: stream_to[s] = f"{u[0]}.{s.lower()}"
    for fid, (t, pl) in FEEDS.items():
        for s, p in pl: stream_from[s] = f"{fid}.{p}"
    for pid, (t, cat, pl) in PRODUCTS.items():
        for s, p in pl: stream_to[s] = f"{pid}.{p}"
    # duplicates of recycle streams (a stream consumed by one unit is produced by one)
    streams = []
    allids = sorted({s for u in U for s in u[4] + u[5]}, key=lambda x: int(x[1:]))
    thr = throughput(S, scale)
    steps, blocks_ports = [], {b: [] for b, _ in BLOCKS}
    Tmap = {"S1": (323.15, 18000.0), "S2": (323.15, 18000.0), "S4": (323.15, 18000.0), "S5": (323.15, 18000.0)}
    flows = {}
    out_streams = []
    for sid in allids:
        fl = S[sid]
        m = fl.mass() * scale
        flows[sid] = {"flow": m, "composition": comp_of(fl)}
    # block ports for crossing streams
    for sid in allids:
        a = stream_from[sid].split(".")[0]; b = stream_to[sid].split(".")[0]
        ba = blkof.get(a); bb = blkof.get(b)
        if ba and bb and ba == bb: continue
        if ba: blocks_ports[ba].append({"id": sid.lower(), "direction": "out"})
        if bb: blocks_ports[bb].append({"id": sid.lower(), "direction": "in"})
    # energy
    ENERGY = energy(S, scale)
    thr = throughput(S, scale)
    for blk, _ in BLOCKS:
        step = next((u[0] for u in U if u[1] == blk and u[6] == "react"), next(u[0] for u in U if u[1] == blk))
        p = P_POWER * thr[blk]
        if blk == "APN":
            nh3 = S["S2"]["NH3"] * scale + S["S5"]["NH3"] * scale
            p += nh3 * 18.0e6 / 600.0 / 0.6 / 3.6e6   # kW: pumping liquid NH3 to 18 MPa, 600 kg/m3, eta 0.6
        ENERGY.append(("POWER", step, "power", p))
    dur = {}
    # steps
    for u in U:
        uid, blk, cls, title, ins, outs, kind, extra = u
        st = {"id": uid, "block": blk, "title": title, "class": cls}
        if "reactions" in extra:
            st["reactions"] = extra["reactions"]; st["reactor"] = "conversion"
        if "rec" in extra:
            st["recovery"] = {"outlets": {o.lower(): {c: rec_value(v) for c, v in spec.items()} for o, spec in extra["rec"].items()},
                              "provenance": "assumed",
                              "source": "recoveries ASSUMED (DESIGN.md D-016); cuts of what the patents' work-ups name, no separation data read"}
        if kind == "split":
            frac = {o: round(sum(S[o].values()) / max(sum(sum(S[i].values()) for i in ins), 1e-12), 6) for o in outs[:-1]}
            st["split"] = frac
        ports = []
        for s in ins:
            d = {"id": s.lower(), "direction": "in"}
            if blocks_ports_has(blocks_ports, blk, s, "in"): d["delegates"] = s.lower()
            ports.append(d)
        for s in outs:
            d = {"id": s.lower(), "direction": "out"}
            if blocks_ports_has(blocks_ports, blk, s, "out"): d["delegates"] = s.lower()
            ports.append(d)
        for (ut, stp, kind_e, q) in ENERGY:
            if stp == uid:
                ports.append({"id": f"q_{kind_e}", "direction": "in" if ut != "CW" else "out", "kind": "energy", "delegates": f"q_{uid.lower()}_{kind_e}"})
        st["ports"] = ports
        steps.append(st)
    blocks = []
    for b, title in BLOCKS:
        bp = list(blocks_ports[b])
        for (ut, stp, kind_e, q) in ENERGY:
            if blkof[stp] == b: bp.append({"id": f"q_{stp.lower()}_{kind_e}", "direction": "in" if ut != "CW" else "out", "kind": "energy"})
        blocks.append({"id": b, "title": title, "class": "ReactingChemicals" if b not in ("SOLV",) else "Distilling", "ports": bp})
    # feeds / products
    feeds = [{"id": fid, "title": t, "category": "raw_material", "ports": [{"id": p, "direction": "out"} for _, p in pl]} for fid, (t, pl) in FEEDS.items()]
    UT = {"POWER": ("Electric power", {"kind": "electricity"}, "in"), "MPS": ("MP steam 1100 kPa(a)", {"kind": "steam", "level": "MP"}, "in"),
          "HWT": ("Tempered hot water 353 K (for the CS2 steps)", {"kind": "steam", "level": "LP"}, "in"),
          "CW": ("Cooling water return", {"kind": "cooling_water"}, "out")}
    uts, prods_cw = [], []
    for ut, (t, uk, _d) in UT.items():
        ports = [{"id": f"{stp.lower()}_{ke}", "direction": "out" if ut != "CW" else "in", "kind": "energy"} for (u2, stp, ke, q) in ENERGY if u2 == ut]
        (prods_cw if ut == "CW" else uts).append({"id": ut, "title": t, "category": "utility", "utility": uk, "ports": [dict(p, direction="in") if ut == "CW" else p for p in ports]})
    prods = [{"id": pid, "title": t, "category": cat, "ports": [{"id": p, "direction": "in"} for _, p in pl]} for pid, (t, cat, pl) in PRODUCTS.items()] + prods_cw
    # streams
    src_prefix = "scripts/thiamine_balance.py: "
    for sid in allids:
        f = flows[sid]
        T, Pr = Tmap.get(sid, (298.15, 101.325))
        sd = {"id": sid, "from": stream_from[sid], "to": stream_to[sid], "template": "co2" if sid == "S60" else "all",
              "state": {"design": {
                  "temperature": {"value": T, "provenance": "assumed", "source": ("amination loop condition of US 5 434 291 A Example 2 (50 C), a reactor condition, not ambient" if sid in Tmap else "ambient default; operating temperatures of the reactors are in DESIGN.md (not modelled)")},
                  "pressure": {"value": Pr, "provenance": "assumed", "source": ("amination loop condition (US 5 434 291 A: 15 to 23 MPa; 18 MPa(a) ASSUMED)" if sid in Tmap else "ambient default")},
                  "flow": {"value": round(f["flow"], 6), "provenance": "assumed", "source": src_prefix + "mass balance, conversions and recoveries of PARAMS, scaled to 2000 t/a (D-002)"},
                  "composition": {"basis": "mass_fraction", "values": {c: round(v, 8) for c, v in f["composition"].items()}, "provenance": "assumed",
                                  "source": src_prefix + "mass balance"}}}}
        streams.append(sd)
    for (ut, stp, kind_e, q) in ENERGY:
        src = f"{ut}.{stp.lower()}_{kind_e}"; dst = f"{stp}.q_{kind_e}"
        if ut == "CW": src, dst = f"{stp}.q_{kind_e}", f"CW.{stp.lower()}_{kind_e}"
        streams.append({"id": f"Q_{ut}_{stp}_{kind_e}", "title": f"{kind_e} of {stp}", "kind": "energy", "from": src, "to": dst,
                        "state": {"design": {"duty": {"value": round(q, 4), "provenance": "assumed",
                                                      "source": src_prefix + "ASSUMED utility duty (D-015)"}}}})
    # spec-free flowsheet
    fs = {"schema": "cheme/process/v1", "kind": "flowsheet",
          "title": "Thiamine chloride hydrochloride by the Grewe diamine route (2000 t/a)",
          "units": {"pressure": "kPa(a)", "temperature": "K", "flow": "kg/h", "duty": "kW", "enthalpy": "kJ/kmol"},
          "cases": [{"id": "design", "description": "Design case: 2000 t/a of dried thiamine chloride hydrochloride, continuous year averages in 8000 h (D-002)", "default": True}],
          "tolerance": {"abs": 0.05, "rel": 0.002},
          "feeds": feeds + uts, "products": prods, "blocks": blocks, "steps": steps, "streams": streams}
    hdr_f = ("# The flowsheet: the source of the BFD and PFD (`cheme process build`). Schema cheme/process/v1.\n"
             "# GENERATED by scripts/thiamine_balance.py (do not edit by hand; DESIGN.md D-003): the stream values are\n"
             "# the script's mass balance (ADR 0027), every one ASSUMED or derived from patent examples named in\n"
             "# reactions.yaml and DESIGN.md. 10 blocks, 8 recycles (NH3, methyl formate, 2-chloroaniline, 3-pentanone,\n"
             "# butanol, acetic acid/water, ethyl acetate, CS2) and the ethanol header, converged by fixed-point iteration.\n")
    (HERE / "process" / "flowsheet.yaml").write_text(hdr_f + yaml.safe_dump(fs, sort_keys=False, width=400), encoding="utf-8", newline="\n")
    return flows, dur, thr, ENERGY


P_POWER = 0.0  # set below


def blocks_ports_has(bp, blk, sid, direction):
    return any(p["id"] == sid.lower() and p["direction"] == direction for p in bp[blk])


P_POWER = 0.03 / 1.0  # kW per kg/h of block throughput = 0.03 kWh/kg (ASSUMED, D-015)

if __name__ == "__main__":
    S, R, surplus, it, scale = build()
    flows, dur, thr, ENERGY = write_files(S, scale, it)
    prod = S["S101"]["THCL"] * scale
    print(f"iterations {it}; product {prod:.3f} kg/h; surplus internal HCl {surplus*scale:.3f} kg/h (basis)")
    cases = {"design": {sid: {"flow": round(f["flow"], 6), "composition": {c: round(v, 8) for c, v in f["composition"].items()}} for sid, f in flows.items()}}
    for (ut, stp, kind_e, q) in ENERGY:
        cases["design"][f"Q_{ut}_{stp}_{kind_e}"] = {"duty": round(q, 4)}
    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        Path(target).write_text(json.dumps({"contract": "balance-output/1", "script": "scripts/thiamine_balance.py", "cases": cases}, indent=1), encoding="utf-8", newline="\n")
    (HERE / "lca").mkdir(exist_ok=True)
    (HERE / "lca" / "utilities.json").write_text(json.dumps({"duties_kW": [list(e) for e in ENERGY], "throughput_kg_h": thr}, indent=1) + "\n", encoding="utf-8", newline="\n")
