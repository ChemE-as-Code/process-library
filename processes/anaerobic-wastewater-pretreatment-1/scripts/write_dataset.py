"""Write the Atlas LCI dataset of anaerobic-wastewater-pretreatment-1 from the flowsheet.

Run with `cheme run scripts/write_dataset.py` in the process folder (`--check` compares and writes
nothing). It writes lca/datasets/anaerobic-pretreatment-uasb-per-m3.yaml: the pretreatment service
per 1 m3 (1000 kg) of high-COD wastewater, reference flow `product:high-cod-wastewater`, kg.

Why a script and not `cheme assess lca`: core's study LCI takes a product of the flowsheet as its
functional unit, and a treatment service's reference flow is the wastewater it takes in, a feed
(DESIGN.md L-2, as utility-wwtp). Every amount is a formula of parameters read from
process/flowsheet.yaml and process/reactions.yaml, so core's validator re-checks each amount and
the element balance closes exactly (generation tier 2: flowsheet-derived).
"""

from __future__ import annotations

import sys
import uuid
from pathlib import Path

import yaml
from chemeascode.domains.assessment.lca import balance as core_balance
from chemeascode.domains.assessment.lca import schemas

HERE = Path(__file__).resolve().parents[1]
ID = "anaerobic-pretreatment-uasb-per-m3"
OUT = HERE / "lca" / "datasets" / f"{ID}.yaml"
FS = "process/flowsheet.yaml, design case"
BIO3 = "biosphere3 name and UUID as lci/mappings.yaml and utility-wwtp use them (ecoinvent elementary flows 3.9 as shipped with bw2io 0.9.17, BSD-3-Clause; identifiers only)"
PED = {"scores": [3, 3, 3, 4, 3], "reason": "derived from the concept flowsheet's balance on one brewery's measured influent and full-scale COD removal (DESIGN.md): reliability 3, completeness 3 (one influent), temporal 3 (2015), geographical 4 (generic plant, South African measurement), technological 3 (reagent doses, split and power ASSUMED or calculated)"}
PED_CH4 = {"scores": [4, 3, 5, 4, 4], "reason": "IPCC 2006 default leakage of solid-waste digesters and an ASSUMED supersaturation, no measurement of a UASB plant (DESIGN.md D-007)"}


def load():
    fs = yaml.safe_load((HERE / "process" / "flowsheet.yaml").read_text(encoding="utf-8"))
    rx = yaml.safe_load((HERE / "process" / "reactions.yaml").read_text(encoding="utf-8"))
    mat = yaml.safe_load((HERE / "process" / "materials.yaml").read_text(encoding="utf-8"))
    return ({s["id"]: s for s in fs["streams"]}, {s["id"]: s for s in fs["steps"]},
            {r["id"]: r for r in rx["reactions"]}, {c["id"]: c for c in mat["components"]})


class Amounts:
    """Amounts of the components as formulas, kmol per basis, carried through the steps."""

    def __init__(self, n: dict[str, str]):
        self.n = dict(n)

    def react(self, step: list[str], rx: dict) -> None:
        """The reactions of one conversion step, each on the step's inlet of its key."""
        inlet, terms = dict(self.n), {}
        for r in step:
            key, nu = rx[r]["conversion"]["key"], rx[r]["stoichiometry"]
            for c, v in nu.items():
                terms.setdefault(c, []).append(f"{v / -nu[key]!r} * x_{r} * {inlet[key]}")
        for c, t in terms.items():
            self.n[c] = "(" + " + ".join(([inlet[c]] if c in inlet else []) + t) + ")"


def build() -> dict:
    st, steps, rx, comps = load()
    des = lambda s: st[s]["state"]["design"]  # noqa: E731
    p: list[dict] = []

    def param(name, value, unit, description, source):
        p.append({"name": name, "value": value, "unit": unit, "description": description, "source": source})

    q = des("S1")["flow"]["value"]
    param("ww", 1000.0, "kg", "Wastewater treated (the basis): 1 m3 at 1000 kg/m3.", "basis; the LCI convention for water, as utility-wwtp")
    param("q", q, "kg/h", "Wastewater of the design case.", f"{FS}: stream S1, 125 m3/h ASSUMED (D-002)")
    param("f_NAOH", des("S2")["flow"]["value"] * des("S2")["composition"]["values"]["NAOH"], "kg/h", "Sodium hydroxide dosed, without its water.", f"{FS}: stream S2 (scripts/balance.py: pH 6.8 on an influent alkalinity of 500 g CaCO3/m3), D-005")
    param("w_NAOH", des("S2")["composition"]["values"]["NAOH"], "1", "NaOH in the caustic soda.", f"{FS}: stream S2, commercial 50 wt%")
    param("f_UREA", des("S3")["flow"]["value"], "kg/h", "Urea dosed.", f"{FS}: stream S3 (scripts/balance.py: 10 g N/m3 left in the effluent), D-005")
    param("f_FEOOH", des("S13")["flow"]["value"], "kg/h", "Iron hydroxide used by the desulfurisation bed, as FeOOH.", f"{FS}: stream S13 (scripts/balance.py: half used up, ASSUMED), D-008")
    w = des("S1")["composition"]["values"]
    for c, v in w.items():
        param(f"w_{c}", v, "1", f"Mass fraction of {c} in the wastewater.", f"{FS}: stream S1 (scripts/balance.py on SRC-1 Table I; alkalinity D-005, sulfate D-006 ASSUMED), D-002")
    for r in rx.values():
        param(f"x_{r['id']}", r["conversion"]["value"], "1", f"Conversion of {r['conversion']['key']} by reaction {r['id']}.", f"process/reactions.yaml {r['id']}: {r['conversion']['source']}")
    gas, sludge = steps["V101"]["recovery"]["outlets"]["gas"], steps["V101"]["recovery"]["outlets"]["sludge"]
    for c, v in gas.items():
        param(f"g_{c}", v, "1", f"Share of {c} to the biogas.", f"{FS}: separator V101 (scripts/balance.py: Henry's law, carbonate equilibrium), D-006, D-007")
    for c in ("BIO", "SUB", "H2O"):
        param(f"s_{c}", sludge[c], "1", f"Share of {'the dissolved and particulate organics and salts' if c == 'SUB' else c} to the excess sludge.", f"{FS}: separator V101 (scripts/balance.py), D-004")
    param("leak", steps["X101"]["split"]["leak"], "1", "Share of the biogas lost by leakage.", f"{FS}: splitter X101, IPCC 2006 Vol. 5 ch. 4 p. 4.4 default for digesters, D-007")
    param("boil", steps["X302"]["split"]["boiler"], "1", "Share of the desulfurised biogas to the boiler, the rest to the flare.", f"{FS}: splitter X302 (scripts/balance.py: the plant's heat demand), D-009")
    param("e_el", sum(des(f"W{i}")["duty"]["value"] for i in range(1, 6)), "kW", "Electric power of the plant.", f"{FS}: energy streams W1 to W5, ASSUMED heads and efficiencies, D-009")
    param("lhv", 50.03, "MJ/kg", "Lower heating value of methane.", "formation enthalpies of process/materials.yaml, water as vapour")
    param("hhv", 55.52, "MJ/kg", "Higher heating value of methane.", "the lower value plus the condensation of 2 mol water, 44.0 kJ/mol")
    param("ef_n2o", 1e-7, "kg/MJ", "N2O of burnt biogas, per MJ (LHV).", "IPCC 2006 Guidelines Vol. 2 ch. 2 Table 2.3, other biogas, 0.1 kg/TJ (range 0.03 to 0.3); taken for the flare too, ASSUMED (D-008)")
    param("ef_nox_b", 4.215e-5, "kg/MJ", "NOx of the boiler, as NO2, per MJ (HHV).", "US EPA AP-42 section 1.4 Table 1.4-1, small uncontrolled boilers on natural gas, 100 lb per 10^6 scf at 1020 Btu/scf; a proxy for biogas (D-008)")
    param("ef_co_b", 3.541e-5, "kg/MJ", "CO of the boiler, per MJ (HHV).", "US EPA AP-42 section 1.4 Table 1.4-1, 84 lb per 10^6 scf at 1020 Btu/scf; a proxy for biogas (D-008)")
    param("ef_nox_f", 2.923e-5, "kg/MJ", "NOx of the flare, as NO2, per MJ (HHV).", "US EPA AP-42 section 13.5 Table 13.5-1, 0.068 lb per 10^6 Btu, as utility-flare (D-008)")
    param("ef_co_f", 1.3327e-4, "kg/MJ", "CO of the flare, per MJ (LHV).", "US EPA AP-42 section 13.5 Table 13.5-2, 0.31 lb per 10^6 Btu, as utility-flare (D-008)")
    for c, m in comps.items():
        param(f"M_{c}", m["molar_mass"], "g/mol", f"Molar mass of {c} ({m['formula']}).", "IUPAC 2021 abridged standard atomic weights, as process/materials.yaml")

    # exact molar masses, so that the elements close to the rounding of the amounts
    pv = {x["name"]: x["value"] for x in p}
    a = Amounts({c: f"(ww * w_{c} / M_{c})" for c in w}
                | {"NAOH": "(ww * f_NAOH / q / M_NAOH)", "UREA": "(ww * f_UREA / q / M_UREA)"})
    caustic_water = "(ww * f_NAOH / q * (1 / w_NAOH - 1))"
    a.n["H2O"] = f"({a.n['H2O']} + {caustic_water} / M_H2O)"
    co2_urea = f"x_HYDR * {a.n['UREA']}"
    a.react(steps["T101"]["reactions"], rx)
    a.react(steps["R101"]["reactions"], rx)
    o = a.n
    raw = {c: f"(g_{c} * {o[c]})" for c in ("CH4", "CO2", "H2S", "H2O")}
    line = Amounts({c: f"((1 - leak) * {v})" for c, v in raw.items()} | {"FEOOH": "(ww * f_FEOOH / q / M_FEOOH)"})
    line.react(steps["A301"]["reactions"], rx)
    b, f = line.n, "(1 - boil)"
    burnt = f"(boil * x_COMB + {f} * x_COMF) * {b['CH4']}"
    oxs = f"(boil * x_OXSB + {f} * x_OXSF) * {b['H2S']}"
    fired_b, fired_f = f"boil * {b['CH4']} * M_CH4", f"{f} * {b['CH4']} * M_CH4"

    def ex(key, title, typ, formula, unit="kg", **kw):
        amount = eval(formula, {}, dict(pv))  # noqa: S307 (our own formulas)
        return {"key": key, "title": title, "type": typ, "amount": amount, "unit": unit, "formula": formula, **kw}

    def bio(name, ident, *sub):
        flow = {"list": "biosphere3", "uuid": ident, "name": name, "categories": ["air", *sub], "unit": "kg"}
        return [{"list": "ef-3.1", "uuid": None}, flow]

    calc = {"provenance": "calculated", "origin": "estimate"}
    free = {"free": True, **calc}
    est = {**calc, "pedigree": PED, "basic_uncertainty": 1.2}
    ch4 = bio("Methane, non-fossil", "da1157e2-7593-4dfd-80dd-a3449b37a4d8")
    co2 = bio("Carbon dioxide, non-fossil", "eba59fd6-f37e-41dc-9ca3-c7ea22d602c7")
    his = "the producing plant's wastewater: no burden (stream S1, D-002)"
    pol = "in the effluent S10 to aerobic polishing: its burden is that of the polishing service output:effluent links (D-010)"
    cut = "in the excess sludge S11 to digestion or incineration with energy recovery, or to seeding: burden-free under the cut-off model (docs/system-model.md section 3), no credit; the route is ASSUMED (D-010)"
    eff = lambda c: f"(1 - s_SUB) * {o[c]} * M_{c}"  # noqa: E731
    slu = lambda c: f"s_SUB * {o[c]} * M_{c}"  # noqa: E731
    dis = lambda c: f"(1 - g_{c}) * {o[c]} * M_{c}"  # noqa: E731
    names = {"SUB": ("soluble organics", "organics"), "XS": ("particulate organics", "particulates"), "PROT": ("protein", "protein"),
             "NH3": ("ammonia nitrogen", "ammonia"), "H3PO4": ("phosphorus", "phosphorus"), "ALK": ("bicarbonate alkalinity", "alkalinity"),
             "NA2SO4": ("sulfate", "sulfate"), "HAC": ("volatile fatty acids", "vfa"), "NAAC": ("acetate", "acetate")}
    form = lambda c: comps[c]["formula"]  # noqa: E731
    comp: dict[str, str] = {}
    exchanges = [ex("product:high-cod-wastewater", "High-COD wastewater pretreated", "product", "ww", provenance="given")]

    def add(c, *args, **kw):
        exchanges.append(ex(*args, **kw))
        if c:
            comp[args[0]] = form(c)

    add("H2O", "feed:water", "Water of the wastewater (from the consumer)", "input", "ww * w_H2O", source=his, **free)
    for c in w:
        if c != "H2O":
            add(c, f"feed:{names[c][1]}", f"{names[c][0].capitalize()} of the wastewater, as {form(c)} (from the consumer)", "input", f"ww * w_{c}", source=his, **free)
    add("NAOH", "feed:sodium-hydroxide", "Sodium hydroxide for pH control (counted without its water)", "input", "ww * f_NAOH / q",
        source="stream S2: dosed as 50 wt% caustic soda for pH 6.8 on an influent alkalinity of 500 g CaCO3/m3, the lowest measured in SRC-1: an upper estimate, zero for an influent of about 1.7 kg CaCO3/m3 (D-005); linked to chlor-alkali-1 at its NaOH content (lca/mappings.yaml)", **{**est, "basic_uncertainty": 2.0})
    add("H2O", "feed:caustic-water", "Water of the caustic soda solution", "input", caustic_water, source="stream S2: it comes with the caustic soda and carries no burden of its own", **free)
    add("UREA", "feed:urea", "Urea for nitrogen dosing", "input", "ww * f_UREA / q", source="stream S3: 10 g N/m3 left in the effluent, ASSUMED (D-005); linked to urea-1 (lca/mappings.yaml)", **{**est, "basic_uncertainty": 2.0})
    add("FEOOH", "feed:iron-hydroxide", "Iron hydroxide desulfurisation medium (as FeOOH)", "input", "ww * f_FEOOH / q", source="stream S13: half of the iron used up when the bed is changed, ASSUMED (D-008). No library producer or background entry: a gap", **{**est, "basic_uncertainty": 2.0})
    add("O2", "feed:O2", "Oxygen from the combustion air", "input", f"(2 * {burnt} + 1.5 * {oxs}) * M_O2", source="oxygen the boiler and the flare take (the rest of the air leaves unchanged); ambient air is free", **free)
    add(None, "feed:electricity", "Influent and feed pumps, mixers, biogas blower, boiler auxiliaries", "input", "e_el * ww / q", unit="kWh", link={"factor": "electricity", "source": "grid electricity, medium voltage"}, carrier={"kind": "electricity"},
        source="energy streams W1 to W5 per m3 (D-009)", **est)
    add("CH4", "emission:CH4-leakage", "Methane of the biogas leakage", "emission", f"leak * {raw['CH4']} * M_CH4", cas="74-82-8", flow=ch4, source=f"stream S12: 5 % of the biogas (IPCC 2006 default, range 0 to 10 %), biogenic (D-007); {BIO3}", **{**calc, "pedigree": PED_CH4, "basic_uncertainty": 2.0})
    add("CH4", "emission:CH4-dissolved", "Dissolved methane released from the effluent and the sludge", "emission", dis("CH4"), cas="74-82-8", flow=ch4, source=f"streams S10 and S11: 1.5 times the Henry equilibrium (ASSUMED), all counted as released to air in the polishing stage, whose dataset does not count it (D-007); {BIO3}", **{**calc, "pedigree": PED_CH4, "basic_uncertainty": 2.0})
    add("CH4", "emission:CH4-flare", "Methane slip of the flare", "emission", f"(1 - x_COMF) * {fired_f}", cas="74-82-8", flow=ch4, source=f"stream S24: 2 % of the methane flared (US EPA AP-42 section 13.5), D-008; {BIO3}", **{**est, "basic_uncertainty": 1.5})
    add("CH4", "emission:CH4-boiler", "Methane slip of the boiler", "emission", f"(1 - x_COMB) * {fired_b}", cas="74-82-8", flow=ch4, source=f"stream S23: 1 % of the methane fired, ASSUMED (D-008); {BIO3}", **{**est, "basic_uncertainty": 2.0})
    add("CO2", "emission:CO2", "CO2 of the biogas, its combustion and the effluent, biogenic", "emission", f"({o['CO2']} + {burnt} - {co2_urea}) * M_CO2", cas="124-38-9", flow=co2, source=f"streams S10, S11, S12, S23, S24: carbon of the wastewater's food organics, biogenic (D-007); the dissolved CO2 counted as released; {BIO3}", **{**est, "basic_uncertainty": 1.1})
    add("CO2", "emission:CO2-urea", "CO2 of the urea dosed, fossil", "emission", f"{co2_urea} * M_CO2", cas="124-38-9", flow=bio("Carbon dioxide, fossil", "349b29d1-3e58-4c66-98b9-9d1a076efd2e"), source=f"reaction HYDR: the urea's carbon, from fossil synthesis gas, all counted as released (D-005); {BIO3}", **{**est, "basic_uncertainty": 1.1})
    add("H2O", "emission:H2O", "Water vapour of the leakage and the flue gases", "emission", f"({raw['H2O']} * leak + {b['H2O']} + 2 * {burnt} + {oxs}) * M_H2O", cas="7732-18-5", source="streams S12, S23, S24: evaporated from the wastewater or formed by combustion; no burden", **free)
    add("H2S", "emission:H2S", "Hydrogen sulfide of the biogas leakage", "emission", f"leak * {raw['H2S']} * M_H2S", cas="7783-06-4", flow=bio("Hydrogen sulfide", "20d4d821-f4f7-4017-8810-f822fcdf619e"), source=f"stream S12, before the desulfurisation (D-007, D-008); {BIO3}", **{**est, "basic_uncertainty": 2.0})
    add("SO2", "emission:SO2", "Sulfur dioxide of the boiler and the flare", "emission", f"{oxs} * M_SO2", cas="7446-09-5", flow=bio("Sulfur dioxide", "fd7aa71c-508c-480d-81a6-8052aad92646"), source=f"streams S23, S24: the 1 % of the H2S the bed leaves (D-008); {BIO3}", **{**est, "basic_uncertainty": 1.5})
    add(None, "emission:N2O", "N2O of the biogas combustion", "emission", f"ef_n2o * lhv * ({fired_b} + {fired_f})", cas="10024-97-2", flow=bio("Dinitrogen monoxide", "20185046-64bb-4c09-a8e7-e8a9e144ca98"), source=f"IPCC 2006 default for biogas on the methane fired; outside the element balance (D-008); {BIO3}", **{**est, "basic_uncertainty": 2.0})
    add(None, "emission:NOx", "Nitrogen oxides of the biogas combustion", "emission", f"hhv * (ef_nox_b * {fired_b} + ef_nox_f * {fired_f})", flow=bio("Nitrogen oxides", "c1b91234-6f24-417b-8309-46111d09c457"), source=f"US EPA AP-42 sections 1.4 (natural gas as a proxy) and 13.5; outside the element balance (D-008); {BIO3}", **{**est, "basic_uncertainty": 1.5})
    add(None, "emission:CO", "Carbon monoxide of the biogas combustion", "emission", f"hhv * ef_co_b * {fired_b} + lhv * ef_co_f * {fired_f}", cas="630-08-0", flow=bio("Carbon monoxide, non-fossil", "b821ad93-ba6a-4d74-b6ae-ca12cd9563d7", "non-urban air or from high stacks"), source=f"US EPA AP-42 sections 1.4 (natural gas as a proxy) and 13.5; outside the element balance, its carbon counted as CO2 (D-008); {BIO3}", **{**est, "basic_uncertainty": 5.0})
    add("H2O", "output:effluent", "Pretreated effluent to aerobic polishing (its water; what it carries is listed below)", "output", f"(1 - g_H2O - s_H2O) * {o['H2O']} * M_H2O", link={"factor": "wastewater", "source": "aerobic polishing, linked per kg to the library's wastewater treatment (lci/mappings.yaml wastewater)"},
        source="stream S10, 1.12 kg COD per m3: polished in an activated-sludge plant. utility-wwtp's influent carries 0.38 kg COD per m3, so the link understates the polishing of this effluent about 2.9-fold in COD (D-010)", **{**est, "basic_uncertainty": 1.5})
    for c in ("SUB", "XS", "PROT", "HAC", "NAAC", "NH3", "H3PO4", "ALK"):
        add(c, f"output:effluent-{names[c][1]}", f"Effluent, {names[c][0]} (as {form(c)})", "output", eff(c), source=pol, **free)
    add("BIO", "output:effluent-biomass", "Effluent, biomass washed out (as C5H7NO2)", "output", f"(1 - s_BIO) * {o['BIO']} * M_BIO", source=pol, **free)
    add("H2S", "output:effluent-sulfide", "Effluent and sludge, dissolved sulfide (as H2S)", "output", dis("H2S"), source=pol + "; taken as oxidised to sulfate there", **free)
    add("BIO", "output:sludge", "Excess sludge, biomass (as C5H7NO2)", "output", f"s_BIO * {o['BIO']} * M_BIO", source=cut, **free)
    add("H2O", "output:sludge-water", "Excess sludge, water", "output", f"s_H2O * {o['H2O']} * M_H2O", source=cut, **free)
    for c in ("SUB", "XS", "PROT", "HAC", "NAAC", "NH3", "H3PO4", "ALK"):
        add(c, f"output:sludge-{names[c][1]}", f"Excess sludge, {names[c][0]} (as {form(c)})", "output", slu(c), source=cut, **free)
    spent = "stream S16, year average: landfill as hazardous waste ASSUMED (it can self-heat in air); regeneration or sulfur recovery not taken (D-008)"
    add("FE2S3", "output:spent-bed-sulfide", "Spent desulfurisation bed, iron sulfide (as Fe2S3)", "output", f"{b['FE2S3']} * M_FE2S3", source=spent, **{**est, "basic_uncertainty": 2.0})
    add("FEOOH", "output:spent-bed-hydroxide", "Spent desulfurisation bed, unused iron hydroxide (as FeOOH)", "output", f"{b['FEOOH']} * M_FEOOH", source=spent, **{**est, "basic_uncertainty": 2.0})

    data = {
        "schema": "cheme/lci_dataset/v2",
        "kind": "lci_dataset",
        "id": ID,
        "title": "High-rate anaerobic pretreatment of industrial wastewater, UASB, per m3",
        "description": "Per 1 m3 (1000 kg) of concentrated, mainly soluble organic wastewater (brewery type: COD 5.34 kg/m3) pretreated in UASB reactors at 35 degC to 79 % COD removal (4.22 kg COD removed per m3; divide by it for the inventory per kg of COD removed), from the concept flowsheet: caustic soda, urea, iron hydroxide, electricity, methane leakage, dissolved methane, flare and boiler slip, combustion emissions, the effluent to aerobic polishing and the excess sludge. The biogas heats the plant itself; the surplus is flared, nothing is exported and no credit is given. Methane follows from a closed COD balance (0.32 Nm3 in the biogas per kg COD removed), an upper value: a brewery's UASB plant measured 0.14 to 0.16.",
        "basis": "1 m3 (1000 kg) of high-COD wastewater pretreated",
        "boundary": "gate-to-gate: influent pumping, equalisation and preacidification, dosing, heating, UASB reactors, biogas desulfurisation, boiler and flare; the effluent leaves to aerobic polishing (linked), the excess sludge to energy recovery or seeding (cut-off)",
        "technology": "UASB reactors with granular sludge, mesophilic, 10.7 kg COD/(m3 d), 12 h; biogas boiler for the plant's own heat, enclosed flare",
        "geography": {"description": "Generic: a concept design on the measured influent and COD removal of one South African brewery, no site data."},
        "classification": {"isic": "3700"},
        "system_boundary": {
            "included": [
                "electricity of the influent and feed pumps, mixers, biogas blower and boiler auxiliaries (ASSUMED heads and efficiencies)",
                "caustic soda for the reactor's pH at a low influent alkalinity (an upper estimate), urea for nitrogen, iron hydroxide for desulfurisation",
                "biogas leakage (IPCC 2006 default 5 %), dissolved methane (all released), flare slip and boiler slip",
                "CO2 (biogenic; the urea's fossil), SO2, H2S, N2O, NOx and CO",
                "aerobic polishing of the effluent, linked per kg of its water to the library's wastewater treatment",
                "landfill of the spent desulfurisation bed",
            ],
            "excluded": [
                "the difference in strength between this effluent (1.12 kg COD/m3) and the influent of the linked polishing service (0.38 kg COD/m3): its aeration and sludge are understated",
                "treatment of the excess sludge (cut-off at energy recovery or reuse as seed)",
                "screening, odour control of the equalisation tank and its ventilation air",
                "trace elements (iron, nickel, cobalt), antifoam and phosphorus dosing: not needed by the balance or not quantified",
                "start-up fuel and seed sludge, water for dissolving the urea, infrastructure",
            ],
            "cutoff": "none applied; the excluded flows are named above",
            "infrastructure": "excluded",
            "non_routine": "excluded",
        },
        "uuid": str(uuid.uuid5(uuid.NAMESPACE_URL, f"https://github.com/ChemE-as-Code/process-library/{HERE.name}/{ID}")),
        "version": "0.1.0",
        "methodology_version": "1.0.0",
        "system_model": "cutoff",
        "location": "GLO",
        "year": 2026,
        "valid_until": 2031,
        "time": {"start": 2026, "description": "Concept design of 2026 on wastewater data published in 2015."},
        "technology_level": "current",
        "modelling": {"principle": "attributional", "multifunctionality": "single output (the treatment service): all biogas is used on site or flared, so no allocation and no credit"},
        "review": "unreviewed",
        "rights": "CC-BY-4.0",
        "data_generator": "ChemE-as-Code process library",
        "parameters": p,
        "exchanges": exchanges,
        "provenance": {
            "generator": "scripts/write_dataset.py from the design case of process/flowsheet.yaml (cheme process propagate) and process/reactions.yaml; amounts are the formulas of the parameters",
            "notes": "Every parameter is a flowsheet value, a reaction's conversion, an emission factor or a molar mass, each with its source; the flowsheet's inputs are sourced or ASSUMED in DESIGN.md. No value from a licensed database.",
        },
        "generation": {
            "tier": 2,
            "method": "flowsheet-derived: the concept flowsheet's design case (process/flowsheet.yaml, solved by cheme process propagate) per m3 of wastewater",
            "components": comp,
            "formulas": dict(comp),
        },
    }
    found = core_balance.element_balance(schemas.LciDataset.model_validate(data), tolerance=2e-5)
    data["generation"]["balance"] = found.record().model_dump()
    schemas.LciDataset.model_validate(data)
    return data


def main() -> int:
    data = build()
    text = f"# Atlas LCI dataset of {HERE.name}, written by scripts/write_dataset.py from the\n# design case of process/flowsheet.yaml (DESIGN.md L-2). Never edit by hand: change the flowsheet\n# or the script and rerun `cheme run scripts/write_dataset.py`; `--check` compares.\n" + yaml.safe_dump(data, sort_keys=False, allow_unicode=True, width=100)
    if "--check" in sys.argv:
        current = OUT.read_text(encoding="utf-8") if OUT.exists() else ""
        if current != text:
            print(f"{OUT.relative_to(HERE)}: out of date with the flowsheet; rerun cheme run scripts/write_dataset.py")
            return 1
        print(f"{OUT.relative_to(HERE)}: current")
        return 0
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(text, encoding="utf-8")
    print(f"{OUT.relative_to(HERE)}: written")
    for e in data["exchanges"]:
        print(f"  {e['key']:>28}: {e['amount']:.6g} {e['unit']}")
    print("  balance:", data["generation"]["balance"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
