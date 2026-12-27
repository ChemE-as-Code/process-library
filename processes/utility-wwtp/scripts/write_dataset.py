"""Write the Atlas LCI dataset of utility-wwtp from the flowsheet's design case.

Run with `cheme run scripts/write_dataset.py` in the process folder (`--check` compares and writes
nothing). It writes lca/datasets/wwtp-activated-sludge-per-m3.yaml: the treatment service per
1 m3 (1000 kg) of wastewater, the reference flow the library's consumers link
(`product:wastewater`, kg, as the Tier 1 dataset it replaces).

Why a script and not `cheme assess lca`: core's study LCI takes a product of the flowsheet as
its functional unit, and a treatment service's reference flow is the wastewater it takes in, a
feed (DESIGN.md L-1). Every amount is a formula of parameters: the influent composition (stream
S1), the reactions' conversions (process/reactions.yaml, as R101 applies them), the clarifier's
splits (S101) and the power (E1 to E3) of process/flowsheet.yaml, so the amounts are the
flowsheet's per m3, core's lci_dataset validator re-checks each, and the element balance closes
exactly (generation tier 2: flowsheet-derived).
"""

from __future__ import annotations

import sys
from pathlib import Path

import yaml

from chemeascode.domains.assessment.lca import balance as core_balance
from chemeascode.domains.assessment.lca import schemas

HERE = Path(__file__).resolve().parents[1]
OUT = HERE / "lca" / "datasets" / "wwtp-activated-sludge-per-m3.yaml"
FS = "process/flowsheet.yaml, design case"
XML = "ecoinvent elementary flows 3.9.xml as shipped with bw2io 0.9.17 (BSD-3-Clause, Copyright (c) 2016 Chris Mutel and Paul Scherrer Institut); identifiers only"
CROSSWALK = "core's elementary-flow crosswalk (data/elementary-flows.yaml: ecoinvent elementary exchanges 3.9 via bw2io 0.9.17, BSD-3-Clause)"
PEDIGREE = {
    "scores": [3, 3, 4, 4, 3],
    "reason": "derived from the concept flowsheet's balance on the IWA BSM1 benchmark plant's steady state and IPCC 2019 defaults (DESIGN.md): reliability 3 (a benchmark model's steady state, not measurements), completeness 3 (one defined influent for every consumer, sludge treatment outside), temporal 4 (BSM1 2008), geographical 4 (generic), technological 3 (MLE with simultaneous ferric chloride precipitation at the US EPA design manual's dose)",
}
IPCC = {"scores": [4, 3, 4, 4, 3], "reason": "IPCC 2019 Refinement Tier 1 default factors (wide ranges), applied to the flowsheet's nitrogen and COD"}
IUPAC = "IUPAC 2021 abridged standard atomic weights (Prohaska et al. 2022, Pure Appl. Chem. 94:573), as process/materials.yaml"


def load():
    fs = yaml.safe_load((HERE / "process" / "flowsheet.yaml").read_text(encoding="utf-8"))
    rx = yaml.safe_load((HERE / "process" / "reactions.yaml").read_text(encoding="utf-8"))
    streams = {s["id"]: s for s in fs["streams"]}
    steps = {s["id"]: s for s in fs["steps"]}
    return streams, steps, {r["id"]: r["conversion"]["value"] for r in rx["reactions"]}


def param(name, value, unit, description, source):
    return {"name": name, "value": value, "unit": unit, "description": description, "source": source}


def build() -> dict:
    st, steps, x = load()
    s1 = st["S1"]["state"]["design"]
    w = s1["composition"]["values"]
    split = steps["S101"]["recovery"]["outlets"]["was"]
    duty = {e: st[e]["state"]["design"]["duty"]["value"] for e in ("E1", "E2", "E3")}
    p = [
        param("ww", 1000.0, "kg", "Wastewater treated (the basis): 1 m3 at 1000 kg/m3.", "basis; 1000 kg/m3 is the LCI convention core's crosswalk uses for water, as the Tier 1 dataset"),
        param("q", s1["flow"]["value"], "kg/h", "Influent of the design case.", f"{FS}: stream S1, BSM1's 18 446 m3/d (SRC-1 Table 5), D-002"),
        param("f_FECL3", st["S10"]["state"]["design"]["flow"]["value"], "kg/h", "Ferric chloride dosed (FeCl3 without water).", f"{FS}: stream S10 (scripts/balance.py: 2.0 mol Fe per mol P precipitated, US EPA SRC-9 p. 3-6, for an effluent of 1 g P/m3, an ASSUMED design target (91/271/EEC: 2 mg/l for BSM1's about 59 500 p.e.; recast 2024/3019: 0.7 mg/l or 87.5 % reduction)), D-008"),
        param("r_FEP", 2.0, "mol/mol", "Iron dosed per mol of phosphorus precipitated (reaction PREC).", "process/reactions.yaml PREC: US EPA Nutrient Control Design Manual (2010) p. 3-6, a metal salt dose in the range of 2.0 for secondary dosing to 0.5 to 1.0 mg P/l; p. 3-4, 1.5 to 2.0 mol per mol initial soluble P for 80 to 98 % removal (SRC-9), D-008"),
    ]
    for c in ("SUB", "SI", "XI", "BIO", "NH3", "H3PO4", "ALK", "ALKN", "H2O"):
        p.append(param(f"w_{c}", w[c], "1", f"Mass fraction of {c} in the influent.", f"{FS}: stream S1 (scripts/balance.py on BSM1 Table 5 and EXPOsan's phosphorus, SRC-1, SRC-5), D-002" + ("; the alkalinity the precipitation consumes, as NaHCO3, D-012" if c == "ALK" else "; the alkalinity the nitrogen conversion consumes, as H2CO3, D-013" if c == "ALKN" else "")))
    for k in ("GROW", "DEN", "NDEN", "NIT", "METH", "OX"):
        p.append(param(f"x_{k}", x[k], "1", f"Conversion of reaction {k} (share of its key's inlet).", f"process/reactions.yaml {k}, as the bioreactor R101 applies it (scripts/balance.py: BSM1 steady state, SRC-1 Tables 6 to 8; IPCC defaults for NDEN and METH, SRC-3, SRC-4), D-003, D-005"))
    for c in ("SUB", "SI", "XI", "BIO", "NH3", "HNO3", "H3PO4", "H2O", "FEPO4", "FEOH3", "HCL", "NACL"):
        p.append(param(f"s_{c}", split[c], "1", f"Share of {c} to the waste sludge.", f"{FS}: clarifier S101's split (scripts/balance.py on BSM1's underflow and discharge, SRC-1 Table 8; phosphorus by ASM2d's default i_P, SRC-5; the iron precipitates all to the sludge, ASSUMED, D-008), D-003"))
    p += [
        param("e_lift", duty["E1"], "kW", "Influent lift pump power.", f"{FS}: energy stream E1: 5 m at 0.6, ASSUMED (D-006, D-007). TODO: the site's own head"),
        param("e_aer", duty["E2"], "kW", "Aeration blower power.", f"{FS}: energy stream E2: BSM1's aeration energy convention, 1.386 kg O2/kWh (SRC-1 section 6), D-007"),
        param("e_aux", duty["E3"], "kW", "Mixers, internal recycle, return and waste sludge pumps.", f"{FS}: energy stream E3: BSM1's pumping and mixing energy (SRC-1 section 6), D-007"),
        param("ef_eff", 0.005, "kg N2O-N/kg N", "N2O formed from the effluent's nitrogen in the receiving water.", "IPCC 2019 Refinement Vol. 5 ch. 6 Tier 1 default for wastewater discharged to aquatic environments, 0.005 kg N2O-N/kg N, as quoted by the US EPA GHG Inventory 2024 ch. 7 (Eq. 7-47), SRC-3; D-005"),
        param("ef_ch4", 0.028, "kg CH4/kg COD", "CH4 formed from the effluent's organics in the receiving water.", "IPCC 2019 Refinement Vol. 5 ch. 6 Tier 1 default for wastewater discharged to aquatic environments, 0.028 kg CH4/kg COD, as quoted by the US EPA GHG Inventory 2024 ch. 7 p. 7-37 (Eq. 7-25), SRC-3; D-005"),
        param("M_COD", 32.0, "g/mol", "Molar mass of O2 as the COD flow counts it.", "the per-unit factor 32/30.026 of the COD exchange"),
    ]
    for c, m in (("SUB", 30.026), ("BIO", 113.116), ("NH3", 17.031), ("HNO3", 63.012), ("H2O", 18.015), ("O2", 31.998),
                 ("CO2", 44.009), ("CH4", 16.043), ("N2", 28.014), ("N2O", 44.013), ("N", 14.007),
                 ("H3PO4", 97.994), ("FECL3", 162.195), ("FEPO4", 150.815), ("FEOH3", 106.866), ("HCL", 36.458),
                 ("ALK", 84.006), ("NACL", 58.44), ("ALKN", 62.024)):
        p.append(param(f"M_{c}", m, "g/mol", f"Molar mass of {c}{' (CH2O)' if c == 'SUB' else ' (C5H7NO2)' if c == 'BIO' else ' (NaHCO3)' if c == 'ALK' else ' (NaCl)' if c == 'NACL' else ' (H2CO3)' if c == 'ALKN' else ''}.", IUPAC))
    pv = {q["name"]: q["value"] for q in p}

    # reaction extents (kmol per basis) and the reactor outlet (kg per basis), as R101 computes them
    nsub, nnh3 = "(ww * w_SUB / M_SUB)", "(ww * w_NH3 / M_NH3)"
    G, D, ND, NI, ME, OX = (f"(x_GROW * {nsub} / 5)", f"(x_DEN * {nsub} / 5)", f"(x_NDEN * {nsub} / 4)",
                            f"(x_NIT * {nnh3})", f"(x_METH * {nsub} / 2)", f"(x_OX * {nsub})")
    PR = "(ww * f_FECL3 / q / M_FECL3 / r_FEP)"  # reaction PREC: 2 FeCl3 + H3PO4 + 3 H2O -> FePO4 + Fe(OH)3 + 6 HCl
    AK = "(ww * w_ALK / M_ALK)"  # reaction ALK: NaHCO3 + HCl -> NaCl + CO2 + H2O, all the alkalinity carried (D-012)
    AN = "(ww * w_ALKN / M_ALKN)"  # reaction ALKN: H2CO3 -> CO2 + H2O, all of it (D-013)
    out = {
        "SUB": "ww * w_SUB * (1 - x_GROW - x_DEN - x_NDEN - x_METH - x_OX)",
        "SI": "ww * w_SI", "XI": "ww * w_XI",
        "BIO": f"(ww * w_BIO + {G} * M_BIO)",
        "NH3": f"(ww * w_NH3 - ({NI} + {G}) * M_NH3)",
        "HNO3": f"(({NI} - 4 * {D} - 4 * {ND}) * M_HNO3)",
        "H3PO4": f"(ww * w_H3PO4 - {PR} * M_H3PO4)",
        "H2O": f"(ww * w_H2O + (3 * {G} + 7 * {D} + 6 * {ND} + {NI} + {OX} - 3 * (r_FEP - 1) * {PR} + {AK} + {AN}) * M_H2O)",
        "FEPO4": f"({PR} * M_FEPO4)",
        "FEOH3": f"((r_FEP - 1) * {PR} * M_FEOH3)",
        "HCL": f"((3 * r_FEP * {PR} - {AK}) * M_HCL)",
        "NACL": f"({AK} * M_NACL)",
    }
    eff = {c: f"{e} * (1 - s_{c})" for c, e in out.items()}
    was = {c: f"{e} * s_{c}" for c, e in out.items()}
    n_eff = f"({eff['NH3']} * M_N / M_NH3 + {eff['HNO3']} * M_N / M_HNO3 + {eff['BIO']} * M_N / M_BIO)"

    cod_eff = f"(({eff['SUB']} + {eff['SI']} + {eff['XI']}) * M_COD / M_SUB + {eff['BIO']} * 5 * M_O2 / M_BIO)"

    def ex(key, title, typ, formula, unit="kg", **kw):
        amount = eval(formula, {}, dict(pv))  # noqa: S307 (our own formulas)
        return {"key": key, "title": title, "type": typ, "amount": amount, "unit": unit, "formula": formula, **kw}

    def bio(name, uuid, comp, unit="kg", per_unit=None):
        flow = {"list": "biosphere3", "uuid": uuid, "name": name, "categories": comp, "unit": unit}
        if per_unit:
            flow["per_unit"] = per_unit
        return [{"list": "ef-3.1", "uuid": None}, flow]

    calc = {"provenance": "calculated", "origin": "estimate"}
    free = {"free": True, **calc}
    em = {"pedigree": PEDIGREE, "basic_uncertainty": 1.5}
    sludge_src = "waste activated sludge S9 to thickening, dewatering and incineration with energy recovery outside the boundary: burden-free under the cut-off model (docs/system-model.md section 3), no energy credit. The route is ASSUMED (D-009), TODO the site's route (landfill or incineration without recovery would carry a burden)"
    exchanges = [
        ex("product:wastewater", "Wastewater treated", "product", "ww", provenance="given"),
        ex("feed:water", "Water of the wastewater (from the consumer)", "input", "ww * w_H2O", source="the consumer's wastewater: no burden (stream S1)", **free),
        ex("feed:organics", "Organics of the wastewater, as CH2O (from the consumer)", "input", "ww * (w_SUB + w_SI + w_XI)", source="BSM1 influent COD less its biomass, as CH2O (stream S1): no burden", **free),
        ex("feed:biomass", "Biomass in the influent, as C5H7NO2 (from the consumer)", "input", "ww * w_BIO", source="BSM1 influent X_BH as C5H7NO2 (stream S1): no burden", **free),
        ex("feed:nitrogen", "Ammonium and organic nitrogen of the wastewater, as NH3 (from the consumer)", "input", "ww * w_NH3", source="BSM1 influent TKN less the biomass's nitrogen (stream S1): no burden", **free),
        ex("feed:phosphorus", "Phosphorus of the wastewater, as H3PO4 (from the consumer)", "input", "ww * w_H3PO4", source="EXPOsan's ASM2d influent TP (stream S1, SRC-5): no burden", **free),
        ex("feed:alkalinity", "Bicarbonate alkalinity of the wastewater that the precipitation consumes, as NaHCO3 (from the consumer)", "input", "ww * w_ALK", source="stream S1: 5 mol HCO3- per mol P precipitated (SRC-9 Eq. 3-2 and 3-6), of BSM1's 7.00 mol/m3 (SRC-1 Table 5); the cation ASSUMED sodium; no burden (D-012)", **free),
        ex("feed:alkalinity-nitrogen", "Bicarbonate alkalinity of the wastewater that the nitrogen conversion consumes, as H2CO3 (from the consumer)", "input", "ww * w_ALKN", source="stream S1: BSM1's alkalinity, 7.00 mol/m3 in the influent less 4.13 in the effluent (SRC-1 Tables 5 and 8); as H2CO3, HCO3- with the proton the model's neutral NH3 and HNO3 stand for; no burden (D-013)", **free),
        ex("feed:ferric-chloride", "Ferric chloride for phosphorus precipitation (FeCl3 without water)", "input", "ww * f_FECL3 / q", **calc,
           link={"factor": "ferric-chloride", "source": "iron(III) chloride, without water, in 40% solution state (lci/mappings.yaml ferric-chloride)"},
           source="stream S10 per m3: simultaneous precipitation in the bioreactor at 2.0 mol Fe per mol P precipitated (US EPA, SRC-9 p. 3-6) for an effluent of 1 g P/m3, an ASSUMED design target (91/271/EEC: 2 mg/l for BSM1's about 59 500 p.e.; recast 2024/3019: 0.7 mg/l or 87.5 % reduction), D-008; the library's ferric-chloride-1 makes the 40 wt-% solution (lca/mappings.yaml says how the builds link it)", pedigree=PEDIGREE, basic_uncertainty=1.5),
        ex("feed:O2", "Oxygen from aeration air", "input", f"({OX} + 2 * {NI}) * M_O2", source="oxygen taken by the reactions OX and NIT in R101 (the rest of the air leaves unchanged); ambient air is free", **free),
        ex("feed:electricity", "Influent pumps, aeration blowers, recycle pumps and mixers", "input", "(e_lift + e_aer + e_aux) * ww / q", unit="kWh", **calc,
           link={"factor": "electricity", "source": "grid electricity, medium voltage"}, carrier={"kind": "electricity"},
           source="energy streams E1 to E3 per m3 (D-007); sludge thickening and dewatering, screening, grit removal and buildings not counted (system_boundary)", pedigree=PEDIGREE, basic_uncertainty=1.1),
        ex("emission:H2O", "Treated effluent to surface water", "emission", eff["H2O"], cas="7732-18-5", **calc,
           flow=bio("Water", "db4566b1-bd88-427d-92da-2d25879063b9", ["water", "surface water"], unit="m3", per_unit=0.001),
           source=f"water of the effluent S8; biosphere3 UUID, name and categories read from {XML}", pedigree=PEDIGREE, basic_uncertainty=1.05),
        ex("emission:COD", "COD of the effluent's organics (CH2O)", "emission", f"{eff['SUB']} + {eff['SI']} + {eff['XI']}", **calc,
           flow=bio("COD, Chemical Oxygen Demand", "fc0b5c85-3b49-42c2-a3fd-db7e57b696e3", ["water", "surface water"], per_unit=32.0 / 30.026),
           source=f"organics (as CH2O, kg) in the effluent S8, counted as COD (32/30.026 kg per kg); with the biomass's COD 46.6 g per m3 of influent, BSM1's 47.6 g/m3 of effluent (SRC-1 Table 8); biosphere3 UUID, name and categories read from {XML}", **em),
        ex("emission:COD-biomass", "COD of the effluent's biomass (C5H7NO2)", "emission", eff["BIO"], **calc,
           flow=bio("COD, Chemical Oxygen Demand", "fc0b5c85-3b49-42c2-a3fd-db7e57b696e3", ["water", "surface water"], per_unit=5 * 31.998 / 113.116),
           source=f"biomass (as C5H7NO2, kg) in the effluent S8, counted as COD (159.99/113.116 kg per kg); its nitrogen is not counted as an emission of nitrogen (L-3); biosphere3 UUID, name and categories read from {XML}", **em),
        ex("emission:NH4", "Ammonium (and organic nitrogen) in the effluent", "emission", eff["NH3"], cas="14798-03-9", **calc,
           flow=bio("Ammonium", "13331e67-6006-48c4-bdb4-340c12010036", ["water", "surface water"], per_unit=18.038 / 17.031),
           source=f"NH3 (kg) in the effluent S8 as ammonium (18.038/17.031 kg per kg): BSM1's S_NH, S_ND and X_ND (SRC-1 Table 8); biosphere3 UUID, name and categories read from {XML}", **em),
        ex("emission:NO3", "Nitrate in the effluent", "emission", eff["HNO3"], cas="14797-55-8", **calc,
           flow=bio("Nitrate", "7ce56135-2ca5-4fba-ad52-d62a34bfeb35", ["water", "surface water"], per_unit=62.004 / 63.012),
           source=f"HNO3 (kg) in the effluent S8 as nitrate (62.004/63.012 kg per kg): BSM1's S_NO 10.4 g N/m3 (SRC-1 Table 8); biosphere3 UUID, name and categories read from {XML}", **em),
        ex("emission:PO4", "Phosphate in the effluent", "emission", eff["H3PO4"], cas="14265-44-2", **calc,
           flow=bio("Phosphate", "1727b41d-377e-43cd-bc01-9eaba946eccb", ["water", "surface water"], per_unit=94.971 / 97.994),
           source=f"H3PO4 (kg) in the effluent S8 as phosphate (94.971/97.994 kg per kg): the influent's phosphorus less the sludge's and the precipitated (ferric chloride precipitation to 1 g P/m3 of effluent, D-008); biosphere3 UUID, name and categories read from {XML}", **em),
        ex("emission:chloride", "Chloride from the ferric chloride, in the effluent", "emission", eff["HCL"], cas="16887-00-6", **calc,
           flow=bio("Dissolved solids", "cfecebe1-1e13-458d-85bc-d40a9f934927", ["water", "surface water"], per_unit=35.45 / 36.458),
           source=f"HCl (kg) the precipitation releases that the alkalinity does not neutralise (1 of 6 mol per mol P: the phosphate's own proton, D-012), in the effluent S8 as chloride (35.45/36.458 kg per kg), counted as dissolved solids as lci/mappings.yaml counts dissolved salts (the ions are not split); biosphere3 UUID, name and categories as lci/mappings.yaml NaCl, from {XML}", **em),
        ex("emission:chloride-alkalinity", "Chloride from the ferric chloride, neutralised by the alkalinity, in the effluent", "emission", eff["NACL"], cas="16887-00-6", **calc,
           flow=bio("Dissolved solids", "cfecebe1-1e13-458d-85bc-d40a9f934927", ["water", "surface water"], per_unit=35.45 / 58.44),
           source=f"NaCl (kg) of reaction ALK in the effluent S8, counted as its chloride (35.45/58.44 kg per kg): the sodium came with the influent's alkalinity and is not a new emission (D-012); dissolved solids as lci/mappings.yaml counts dissolved salts; biosphere3 UUID, name and categories as lci/mappings.yaml NaCl, from {XML}", **em),
        ex("emission:CO2", "CO2 from the oxidised and denitrified organics", "emission", f"(5 * {D} + 4 * {ND} + {ME} + {OX}) * M_CO2", cas="124-38-9", **calc,
           flow=bio("Carbon dioxide, fossil", "349b29d1-3e58-4c66-98b9-9d1a076efd2e", ["air"]),
           source=f"reactions DEN, NDEN, METH, OX in R101 (off-gas S6); fossil carbon ASSUMED for a chemical site (D-005; IPCC counts the CO2 of domestic wastewater as biogenic); biosphere3 UUID, name and categories from {CROSSWALK}", pedigree=PEDIGREE, basic_uncertainty=1.1),
        ex("emission:CO2-alkalinity", "CO2 released from the bicarbonate alkalinity by the ferric chloride", "emission", f"{AK} * M_CO2", cas="124-38-9", **calc,
           flow=bio("Carbon dioxide, fossil", "349b29d1-3e58-4c66-98b9-9d1a076efd2e", ["air"]),
           source=f"reaction ALK (off-gas S6): 5 mol CO2 per mol P precipitated at 2.0 mol Fe per mol P, 2 per mol FePO4 (US EPA SRC-9 Eq. 3-2) and 3 per mol Fe(OH)3 (Eq. 3-6), D-012; fossil ASSUMED: the bicarbonate of a water is in part carbonate rock (half its carbon when CaCO3 dissolves with CO2) and in part soil, sewer or urea CO2 (biogenic), counted fossil as the dataset's other CO2 (D-005); biosphere3 UUID, name and categories from {CROSSWALK}", pedigree=PEDIGREE, basic_uncertainty=1.2),
        ex("emission:CO2-nitrogen", "CO2 released from the bicarbonate alkalinity by the nitrogen conversion", "emission", f"{AN} * M_CO2", cas="124-38-9", **calc,
           flow=bio("Carbon dioxide, fossil", "349b29d1-3e58-4c66-98b9-9d1a076efd2e", ["air"]),
           source=f"reaction ALKN (off-gas S6): BSM1's alkalinity falls from 7.00 to 4.13 mol/m3 (SRC-1 Tables 5 and 8), the ammonium removed plus the nitrate formed, each HCO3- leaving as CO2 (D-013); fossil ASSUMED, as emission:CO2-alkalinity, the higher reading: in municipal sewage it is largely urea carbon (biogenic); biosphere3 UUID, name and categories from {CROSSWALK}", pedigree=PEDIGREE, basic_uncertainty=1.2),
        ex("emission:CH4", "Methane from the treatment", "emission", f"{ME} * M_CH4", cas="74-82-8", **calc,
           flow=bio("Methane, fossil", "0795345f-c7ae-410c-ad25-1845784c75f5", ["air"]),
           source=f"reaction METH (off-gas S6): IPCC Bo 0.25 kg CH4/kg COD x MCF 0.03 of a centralised aerobic plant on the influent COD less the sludge's (SRC-4, D-005); fossil ASSUMED as the CO2; biosphere3 UUID, name and categories from {CROSSWALK}", pedigree=IPCC, basic_uncertainty=2.0),
        ex("emission:CH4-effluent", "Methane formed from the effluent's organics in the receiving water", "emission", f"ef_ch4 * {cod_eff}", cas="74-82-8", **calc,
           flow=bio("Methane, fossil", "0795345f-c7ae-410c-ad25-1845784c75f5", ["air"]),
           source=f"IPCC 2019 Tier 1, 0.028 kg CH4 per kg COD discharged (SRC-3, D-005) on the effluent's COD (organics and biomass); BSM1's soluble inert COD is most of it, so the upper reading; outside the element balance: that COD also stays counted in the emissions to water; fossil ASSUMED as the CO2; biosphere3 UUID, name and categories from {CROSSWALK}", pedigree=IPCC, basic_uncertainty=2.0),
        ex("emission:N2O", "N2O from the treatment", "emission", f"2 * {ND} * M_N2O", cas="10024-97-2", **calc,
           flow=bio("Dinitrogen monoxide", "20185046-64bb-4c09-a8e7-e8a9e144ca98", ["air"]),
           source=f"reaction NDEN (off-gas S6): IPCC 2019 default 0.016 kg N2O-N per kg influent nitrogen, centralised aerobic plant (SRC-3, D-005); biosphere3 UUID, name and categories from {CROSSWALK}", pedigree=IPCC, basic_uncertainty=2.0),
        ex("emission:N2O-effluent", "N2O formed from the effluent's nitrogen in the receiving water", "emission", f"ef_eff * {n_eff} * M_N2O / (2 * M_N)", cas="10024-97-2", **calc,
           flow=bio("Dinitrogen monoxide", "20185046-64bb-4c09-a8e7-e8a9e144ca98", ["air"]),
           source=f"IPCC 2019 Tier 1, 0.005 kg N2O-N per kg nitrogen discharged (SRC-3, D-005) on the effluent's ammonium, nitrate and biomass nitrogen; outside the element balance: that nitrogen also stays counted in the emissions to water (as IPCC counts both); biosphere3 UUID, name and categories from {CROSSWALK}", pedigree=IPCC, basic_uncertainty=2.0),
        ex("emission:N2", "Nitrogen from denitrification", "emission", f"2 * {D} * M_N2", cas="7727-37-9", **calc,
           flow=bio("Nitrogen", "e5ea66ee-28e2-4e9b-9a25-4414551d821c", ["air"]),
           source=f"reaction DEN (off-gas S6); biosphere3 UUID, name and categories read from {XML}", pedigree=PEDIGREE, basic_uncertainty=1.1),
        ex("output:sludge", "Waste activated sludge, biomass (as C5H7NO2)", "output", was["BIO"], source=sludge_src, **free),
        ex("output:sludge-organics", "Waste activated sludge, inert and residual organics (as CH2O)", "output", f"{was['SUB']} + {was['SI']} + {was['XI']}", source=sludge_src, **free),
        ex("output:sludge-water", "Waste activated sludge, water", "output", was["H2O"], source=sludge_src + "; the water leaves with the thickening and dewatering (filtrate back to the influent, not modelled, L-2)", **free),
        ex("output:sludge-nitrogen", "Waste activated sludge, dissolved ammonium (as NH3)", "output", was["NH3"], source=sludge_src, **free),
        ex("output:sludge-nitrate", "Waste activated sludge, dissolved nitrate (as HNO3)", "output", was["HNO3"], source=sludge_src, **free),
        ex("output:sludge-iron-phosphate", "Chemical sludge, iron(III) phosphate (FePO4)", "output", was["FEPO4"], source=sludge_src + "; the precipitate of reaction PREC, all settled (ASSUMED, D-008)", **free),
        ex("output:sludge-iron-hydroxide", "Chemical sludge, iron(III) hydroxide (as FeH3O3)", "output", was["FEOH3"], source=sludge_src + "; the iron dosed above 1 mol per mol P, all settled (ASSUMED, D-008)", **free),
        ex("output:sludge-chloride", "Waste activated sludge, dissolved chloride (as HCl)", "output", was["HCL"], source=sludge_src, **free),
        ex("output:sludge-sodium-chloride", "Waste activated sludge, dissolved sodium chloride (as NaCl)", "output", was["NACL"], source=sludge_src + "; reaction ALK's salt in the sludge's water (D-012)", **free),
        ex("output:sludge-phosphorus", "Waste activated sludge, phosphorus taken up (as H3PO4)", "output", was["H3PO4"], source=sludge_src + "; ASM2d's default i_P of the particulates (SRC-5)", **free),
    ]
    comp = {"feed:water": "H2O", "feed:organics": "CH2O", "feed:biomass": "C5H7NO2", "feed:nitrogen": "NH3", "feed:phosphorus": "H3PO4",
            "feed:O2": "O2", "emission:H2O": "H2O", "emission:COD": "CH2O", "emission:COD-biomass": "C5H7NO2", "emission:NH4": "NH3",
            "emission:NO3": "HNO3", "emission:PO4": "H3PO4", "emission:CO2": "CO2", "emission:CH4": "CH4", "emission:N2O": "N2O",
            "emission:N2": "N2", "output:sludge": "C5H7NO2", "output:sludge-organics": "CH2O", "output:sludge-water": "H2O",
            "output:sludge-nitrogen": "NH3", "output:sludge-nitrate": "HNO3", "output:sludge-phosphorus": "H3PO4",
            "feed:ferric-chloride": "FeCl3", "emission:chloride": "HCl", "output:sludge-iron-phosphate": "FePO4",
            "output:sludge-iron-hydroxide": "FeH3O3", "output:sludge-chloride": "HCl",
            "feed:alkalinity": "NaHCO3", "emission:CO2-alkalinity": "CO2", "emission:chloride-alkalinity": "NaCl",
            "output:sludge-sodium-chloride": "NaCl",
            "feed:alkalinity-nitrogen": "CH2O3", "emission:CO2-nitrogen": "CO2"}
    data = {
        "schema": "cheme/lci_dataset/v2",
        "kind": "lci_dataset",
        "id": "wwtp-activated-sludge-per-m3",
        "title": "Industrial wastewater treatment, activated sludge, per m3",
        "description": "Per 1 m3 (1000 kg) of wastewater treated in an activated-sludge plant with pre-denitrification (the IWA BSM1 plant at its constant influent: COD 381 g/m3, TKN 54 g N/m3, TP 12.5 g P/m3) with simultaneous ferric chloride precipitation to 1 g P/m3, from the concept flowsheet: electricity of the influent pumps, aeration and recycles, ferric chloride, CO2 (of the organics, and of the alkalinity the ferric chloride and the nitrogen conversion consume), N2O and CH4 (IPCC 2019 defaults, plant and receiving water), the effluent's water, COD, ammonium, nitrate and phosphate and chloride, and the waste sludge with its chemical sludge.",
        "basis": "1 m3 (1000 kg) of wastewater treated",
        "boundary": "gate-to-gate: influent pumps, bioreactor (anoxic and aerobic zones), aeration, secondary clarifier; waste sludge leaves to treatment and incineration with energy recovery (cut-off)",
        "technology": "activated sludge with pre-denitrification (MLE), fine-pore diffused aeration, simultaneous chemical phosphorus precipitation with ferric chloride",
        "geography": {"description": "Generic: a benchmark plant (IWA BSM1), no site data."},
        "classification": {"isic": "3700"},
        "system_boundary": {
            "included": [
                "ferric chloride dosed into the bioreactor for phosphorus precipitation (2.0 mol Fe per mol P precipitated, US EPA design manual 2010)",
                "the CO2 the ferric chloride releases from the influent's bicarbonate alkalinity (5 mol per mol P precipitated, US EPA design manual 2010 Eq. 3-2 and 3-6; fossil ASSUMED, D-012)",
                "the CO2 the nitrogen conversion releases from the influent's bicarbonate alkalinity (BSM1, 7.00 to 4.13 mol/m3; fossil ASSUMED, D-013)",
                "electricity of the influent pumps (5 m lift, ASSUMED), aeration blowers, internal recycle, return and waste sludge pumps and anoxic mixers (BSM1's energy conventions)",
                "CO2, N2 and N2O (IPCC 2019, plant and effluent) and CH4 (IPCC 2019, plant and effluent) of the treatment",
                "the effluent's water, COD, ammonium, nitrate, phosphate and chloride to surface water",
                "waste activated sludge (dry solids with the iron phosphate and hydroxide, water, dissolved nitrogen, phosphorus and chloride) to sludge treatment, cut-off",
            ],
            "excluded": [
                "sludge thickening and dewatering (electricity, polymer) and the sludge's transport: outside the boundary with the sludge's route (ASSUMED incineration with energy recovery, cut-off); TODO an Atlas sludge treatment entry",
                "screening, grit removal, primary settling, buildings and odour control: not in the BSM1 plant",
                "biological phosphorus removal (the precipitation alone brings the effluent to 1 g P/m3, D-008); the ferric chloride's dosing pumps and storage; the water of its 40 wt-% solution",
                "the nitrogen of the effluent's biomass as an emission of nitrogen (about 1 g N/m3; counted as COD only, L-3)",
                "infrastructure",
            ],
            "cutoff": "none applied; the excluded flows are named above",
            "infrastructure": "excluded",
            "non_routine": "excluded",
        },
        "uuid": "e39e3a9f-0976-5521-9042-69f74cb0ef9b",
        "version": "0.5.0",
        "methodology_version": "1.0.0",
        "system_model": "cutoff",
        "location": "GLO",
        "year": 2026,
        "valid_until": 2031,
        "time": {"start": 2026, "description": "Concept design of 2026 on the BSM1 benchmark (2008) and the IPCC 2019 Refinement."},
        "technology_level": "current",
        "modelling": {"principle": "attributional", "multifunctionality": "single output (the treatment service): no allocation; the waste sludge leaves burden-free under cut-off"},
        "review": "unreviewed",
        "rights": "CC-BY-4.0",
        "data_generator": "ChemE-as-Code process library",
        "parameters": p,
        "exchanges": exchanges,
        "provenance": {
            "generator": "scripts/write_dataset.py from the design case of process/flowsheet.yaml (cheme process propagate) and process/reactions.yaml; amounts are the formulas of the parameters",
            "notes": "Every parameter is a flowsheet value, a reaction's conversion, an IPCC default or a molar mass, each with its source; the flowsheet's inputs are sourced (IWA BSM1, EXPOsan, IPCC 2019) or ASSUMED in DESIGN.md. No value from a licensed database.",
        },
        "generation": {
            "tier": 2,
            "method": "flowsheet-derived: the concept flowsheet's design case (process/flowsheet.yaml, solved by cheme process propagate) per m3 of influent",
            "components": comp,
            "formulas": dict(comp),
        },
    }
    found = core_balance.element_balance(schemas.LciDataset.model_validate(data))
    data["generation"]["balance"] = found.record().model_dump()
    schemas.LciDataset.model_validate(data)
    return data


def main() -> int:
    data = build()
    text = "# Atlas LCI dataset of utility-wwtp, written by scripts/write_dataset.py from the design case of\n# process/flowsheet.yaml (DESIGN.md L-1). Never edit by hand: change the flowsheet or the script\n# and rerun `cheme run scripts/write_dataset.py`; `--check` compares.\n" + yaml.safe_dump(data, sort_keys=False, allow_unicode=True, width=100)
    if "--check" in sys.argv:
        current = OUT.read_text(encoding="utf-8") if OUT.exists() else ""
        if current != text:
            print(f"{OUT.relative_to(HERE)}: out of date with the flowsheet; rerun cheme run scripts/write_dataset.py")
            return 1
        print(f"{OUT.relative_to(HERE)}: current")
        return 0
    OUT.write_text(text, encoding="utf-8")
    print(f"{OUT.relative_to(HERE)}: written")
    for e in data["exchanges"]:
        print(f"  {e['key']:>26}: {e['amount']:.6g} {e['unit']}")
    print("  balance:", data["generation"]["balance"]["closed"], data["generation"]["balance"]["outside"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
