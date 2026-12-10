"""Writes lca/lca.yaml and lca/factors.yaml of cyanocobalamin-1 (DESIGN.md D-011, D-012). The
foreground comes from the flowsheet; what the flowsheet does not carry (GMP facility utilities,
the aerobic polishing of the effluent, the steam-in-place, resins) is computed here per year or
per batch from ASSUMED parameters. Every background factor is a PROXY or ESTIMATE with its basis:
no licensed database is used. Run from the process folder: python scripts/b12_lca.py"""
from __future__ import annotations

import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).parent))
import b12_build as b  # noqa: E402
import b12_calc as c  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
BATCHES, HOURS, PROD_YEAR = c.BATCHES, c.HOURS, 1.16947 * c.HOURS     # kg/a of dried product (flowsheet S58)


class D(yaml.SafeDumper):
    pass


D.add_representer(dict, lambda d, data: d.represent_mapping("tag:yaml.org,2002:map", data.items()))
D.ignore_aliases = lambda self, data: True

# ---- what the flowsheet does not carry ---------------------------------------------------------
GMP_AREA_M2, GMP_H_M = 800.0, 4.0           # finishing suite: cyanidation to packing, grade D/C
ACH = 20.0                                  # air changes per hour (FDA 2004 floor for ISO 8 as quoted by core ADR 0093)
AIR_M3S = GMP_AREA_M2 * GMP_H_M * ACH / 3600
SFP = 1500.0                                # W per m3/s per fan (core ADR 0093 fixture value, ASSUMED)
FAN_KWH = SFP * AIR_M3S * 2 * HOURS / 1000
HDH = 86400.0                               # K h per year below 18 C, cold continental climate, ASSUMED
HEAT_KWH = 1.23 * AIR_M3S * 3600 * HDH * 0.5 / 3600    # 1.23 kJ/(m3 K) (ASHRAE via ADR 0093), 50 % heat recovery ASSUMED
COOL_KWH = 0.3 * FAN_KWH                    # cooling and humidification, ASSUMED
WFI_M3_BATCH, WFI_KWH_KG = 20.0, 0.03       # WFI per batch, vapour compression, both ASSUMED
SIP_KWH_BATCH = 2800.0                      # steam-in-place of one 120 m3 fermenter and its lines, ASSUMED (3 t of steel x 0.5 kJ/kgK x 120 K plus condensate losses, 10 GJ)
COD_KG_BATCH = 6752.3                       # of the digester effluent S67 (scripts: element-based COD of its organics)
POLISH_KWH_KG_COD = 0.5                     # aerobic polishing aeration, ASSUMED
RES_KG_CO = 4.0

consumables = [
    {"id": "gmp-fans", "title": "Fans of the finishing suite's air handling (grade D, 20 air changes per hour)", "unit": "kWh", "per_year": round(FAN_KWH, 1),
     "source": f"ASSUMED: {GMP_AREA_M2:.0f} m2 x {GMP_H_M:.0f} m x 20 /h = {AIR_M3S:.1f} m3/s, SFP 1500 W/(m3/s) on supply and extract, {HOURS:g} h (D-009, core ADR 0093 method by hand: its command needs a 3D layout)",
     "factor": "electricity-site"},
    {"id": "gmp-heat", "title": "Heating of the outdoor air of the finishing suite", "unit": "kWh", "per_year": round(HEAT_KWH, 1),
     "source": "ASSUMED: 1.23 kJ/(m3 K) x airflow x 86 400 K h x 50 % heat recovery (ADR 0093 method; the climate is a cold-continental placeholder)",
     "factor": "heat-site"},
    {"id": "gmp-cool", "title": "Cooling and humidification of the finishing suite's air", "unit": "kWh", "per_year": round(COOL_KWH, 1),
     "source": "ASSUMED 30 % of the fan electricity", "factor": "electricity-site"},
    {"id": "wfi", "title": "Water for injection (vapour compression) for the finishing steps and the cleaning rinses", "unit": "kWh",
     "per_year": round(WFI_M3_BATCH * 1000 * WFI_KWH_KG * BATCHES, 1),
     "source": f"ASSUMED {WFI_M3_BATCH:g} m3 per batch x {WFI_KWH_KG} kWh/kg", "factor": "electricity-site"},
    {"id": "sip-steam", "title": "Steam-in-place of the fermenter and its lines", "unit": "kWh", "per_year": round(SIP_KWH_BATCH * BATCHES, 1),
     "source": "ASSUMED 10 GJ per batch of one 120 m3 fermenter (D-009)", "factor": "heat-site"},
    {"id": "aerobic-polish", "title": "Aeration of the aerobic polishing of the digester effluent", "unit": "kWh", "per_year": round(COD_KG_BATCH * POLISH_KWH_KG_COD * BATCHES, 1),
     "source": f"ASSUMED {POLISH_KWH_KG_COD} kWh per kg COD x {COD_KG_BATCH} kg COD per batch (flowsheet stream S67)", "factor": "electricity-site"},
]


def cons(e):
    out = {"id": e["id"], "title": e["title"], "unit": e["unit"], "per_year": e["per_year"], "source": e["source"], "factor": e["factor"]}
    return out


FLOWS = [
    ("feed:MOLF", "beet-molasses", "flowsheet stream S1 (D-004)"),
    ("feed:CSLF", "corn-steep-liquor", "S2"), ("feed:WATP", "water-kg", "S3 and the column buffers"),
    ("feed:BETF", "betaine", "S4"), ("feed:DMBF", "dmbi", "S5"), ("feed:COF", "cobalt-chloride-hexahydrate", "S6"),
    ("feed:DAPF", "diammonium-phosphate", "S7"), ("feed:SALF", "mineral-salts", "S8"),
    ("feed:AMHF", "ammonium-hydroxide-25", "S13, S18"), ("feed:NACNF", "sodium-cyanide", "S29"),
    ("feed:NAOHF", "naoh-32", "S30"), ("feed:CIPNF", "naoh-1", "resin cleaning"),
    ("feed:H2O2F", "h2o2-50", "S62"), ("feed:ACEF", "acetone", "make-up streams"),
    ("feed:POWER", "electricity-site", "energy streams from POWER"), ("feed:LPS", "heat-site", "steam to the acetone column and the dryer"),
    ("product:CW", "cooling-water", "heat rejected to cooling water"), ("product:CHW", "chilled-water", "crystalliser"),
]
flows = []
for key, fac, src in FLOWS:
    flows.append({"key": key, "factor": fac, "source": "flowsheet " + src})
flows += [
    {"key": "feed:AIRF", "free": True, "source": "ambient air, resource without burden (the compressor power is in feed:POWER)"},
    {"key": "feed:AIRB", "free": True, "source": "ambient combustion air of the biogas boiler"},
    {"key": "feed:BGS", "free": True, "source": "steam from the plant's own biogas boiler: internal, no burden of its own (the biogas carbon is biogenic, D-010)"},
    {"key": "product:BGSTEAM", "free": True, "source": "heat of the biogas boiler used inside the plant (internal)"},
    {"key": "product:BGX", "free": True, "source": "surplus biogas (about 80 % of the methane) to upgrading or a flare outside the boundary; cut-off: no credit and no burden (D-010)"},
    {"key": "product:VENT", "emission": True, "source": "fermenter and seed off-gas"},
    {"key": "product:STACK", "emission": True, "source": "boiler flue gas"},
    {"key": "product:EFF", "emission": True, "source": "digester effluent to aerobic polishing and discharge (D-010)"},
    {"key": "emission:CO2", "elementary": {"compartment": "air", "origin": "biogenic"}, "source": "CO2 of the culture, the boiler and the dissolved CO2 of the effluent: biogenic carbon of the sugar and the biomass (ISO 14067, TfS v3: reported separately)"},
    {"key": "emission:CH4", "elementary": {"compartment": "air", "origin": "biogenic"}, "source": "unburnt methane of the boiler (1 % of the burned methane, D-010)"},
]
for comp, why in (("H2O", "water vapour and water"), ("O2", "oxygen of the off-gas and the flue gas"), ("N2", "nitrogen")):
    flows.append({"key": f"emission:{comp}", "free": True, "source": why})
for comp, why in (("ASH", "mineral salts: neither a climate nor a modelled impact flow here"), ("SUC", "residual sugar: COD of the effluent, in the aerobic-polish consumable"),
                  ("NSM", "non-sugar organics: COD in the aerobic-polish consumable"), ("CSLO", "CSL organics: COD in the aerobic-polish consumable"),
                  ("X", "biomass in the effluent: COD in the aerobic-polish consumable"), ("NH3", "ammonia and ammonium: nitrogen of the effluent, reported not characterised"),
                  ("DAP", "phosphate of the effluent, reported not characterised"), ("NH4CL", "ammonium chloride"), ("NAOH", "sodium hydroxide, neutralised in the effluent"),
                  ("BET", "betaine"), ("DMBI", "DMBI"), ("ACE", "acetone residue of the column bottoms"), ("H2O2", "peroxide residue"),
                  ("NACNO", "cyanate left after the cyanide destruction (nitrogen and carbon of the effluent; hydrolyses to ammonia and carbonate)"),
                  ("NACN", "cyanide left after the destruction (0.1 % of the dose)"),
                  ("COCL", "cobalt of the effluent as CoCl2.6H2O: the cobalt emission to water, balanced in DESIGN.md D-013 (not characterised: no toxicity method packaged)"),
                  ("B12", "corrinoid losses of the effluent (carry cobalt)"), ("B12S", "crystal fines to the effluent"), ("HOCBL", "uncyanidated corrinoid in the effluent (carries cobalt)")):
    flows.append({"key": f"emission:{comp}", "free": True, "source": why})

lca = {
    "schema": "cheme/lca/v1", "kind": "lca",
    "goal": "Cradle-to-gate screening life cycle assessment of 1 kg of crystalline cyanocobalamin (vitamin B12, dried, unpackaged) by aerobic fed-batch fermentation, "
            "from molasses and the other purchased inputs to the plant gate at the concept stage: a climate-change result with every background a stated proxy, "
            "the cobalt and cyanide flows as inventory, and the sensitivity of the result to the assumptions that drive it. Not a multi-impact LCA: the packaged methods "
            "are climate change only (D-012).",
    "functional_unit": {"product": "B12P", "amount": 1, "unit": "kg", "source": "1 kg of dried crystalline cyanocobalamin as sold (96.2 wt% cyanocobalamin, 3.5 wt% water, 0.3 wt% acetone) at the plant gate, unpackaged; stream S58 (D-002, D-012)"},
    "boundary": "cradle-to-gate", "case": "design", "year": 2026, "location": "GLO",
    "technology": "Aerobic fed-batch fermentation of Ensifer adhaerens (Pseudomonas denitrificans) on beet molasses in 16 x 120 m3 fermenters, heat extraction, cyanidation, resin adsorption, alumina polish, antisolvent crystallisation and drying; solvent recovery and anaerobic effluent treatment inside the boundary; 9.8 t/a",
    "rights": "CC-BY-4.0: the ChemE-as-Code process library's own concept design (LICENSE-DATA)",
    "system_model": "cutoff",
    "allocation": {"method": "none"},
    "flows": flows,
    "consumables": [cons(e) for e in consumables] + [
        {"id": "resin-adsorbent", "title": "Macroporous adsorbent resin consumed by AD201", "unit": "kg", "column": "AD201", "factor": "resin-polymer",
         "source": "bed loaded over the resin life (core column model), 200 cycles ASSUMED",
         "disposal": {"kind": "waste", "route": "incineration with energy recovery", "factor": "incineration-kg", "source": "as charged"}},
        {"id": "alumina-adsorbent", "title": "Chromatographic alumina consumed by PL401", "unit": "kg", "column": "PL401", "factor": "alumina-activated",
         "source": "bed loaded over the life of 100 cycles (core column model), ASSUMED",
         "disposal": {"kind": "waste", "route": "landfill of spent alumina, ASSUMED", "factor": "landfill-kg", "source": "as charged"}},
    ],
    "operation": {"hours_per_year": HOURS, "life_years": 20,
                  "source": "design basis 8400 h; 20 a service life ASSUMED"},
    "emission_exclusions": [
        {"id": "effluent-polish", "method": "effluent", "exchange": "product:EFF",
         "reason": "The digester effluent is released as its components with no estimate of the aerobic polishing's residual COD, nitrogen, phosphate and cobalt: these are reported as inventory (free flows) and, for the cobalt, balanced in DESIGN.md D-013; the polishing's aeration is the consumable aerobic-polish. Not claimed negligible: the effluent carries 0.3 kg of cobalt per kg of product (D-013) and its COD is 430 kg per kg of product (D-012)."},
        {"id": "hcn-vents", "method": "equipment-leaks", "equipment": ["R201", "AD201"],
         "reason": "Hydrogen cyanide from the cyanidation tank and the resin flow-through is not estimated: the tank is closed and held at pH 10.5 (3.7 % of the free cyanide as HCN at that pH (97.5 % at pH 7.5, 0.4 % at 11.5), `cheme chemistry speciation`), vented to a caustic-peroxide scrubber that is not in the flowsheet. An open input, not a zero (D-006)."},
        {"id": "filters-hvac-cleaning", "method": "equipment-leaks", "reason": "Filters, gloves, laboratory chemicals, packaging and the cleaning-in-place chemicals other than the resin's caustic are outside the boundary (cut-off below 1 %, ASSUMED, D-012)."},
    ],
    "dataset": {"version": "0.1.0", "classification": {"isic": "2100"}, "modelling": {"principle": "attributional"},
                "geography": {"description": "Base case: a Chinese site (grid and coal steam); EU variant in the scenarios (D-012)"},
                "system_model": "cutoff", "technology_level": "current", "review": {"type": "none"},
                "data_generator": "ChemE-as-Code agent session (Claude Sonnet 5.5), unreviewed"},
}
(ROOT / "lca/lca.yaml").write_text("# Goal and scope of cyanocobalamin-1 (GENERATED by scripts/b12_lca.py; DESIGN.md D-011, D-012). Schema: `cheme schema lca`.\n"
                                   + yaml.dump(lca, Dumper=D, sort_keys=False, width=220))


def fac(id_, title, unit, v, status, basis, validity, source, loc="GLO", sid="b12-concept-assumptions"):
    return {"id": id_, "source_id": sid, "title": title, "unit": unit, "values": {"climate-change": float(f"{v:.6g}")}, "status": status, "source": source,
            "year": 2026, "location": loc, "basis": basis, "validity": validity}


import os
EU = os.environ.get('B12_REGION') == 'EU'
EL_CN, EL_EU = 0.528278, 0.210536
NG_HEAT = 0.21252 / 0.9
EL = EL_EU if EU else EL_CN
HEAT = NG_HEAT if EU else 0.40
F_MOL = float(os.environ.get('B12_F_MOL', '0.30'))
F_CO = float(os.environ.get('B12_F_CO', '15.0'))
factors = [
    fac("electricity-site", "Electricity, site grid (base case China; EU27 variant by B12_REGION=EU)", "kWh", EL, "PROXY", "ember-2025:electricity-cn, life-cycle intensity of generation (no T&D losses)", "China national mean 2025; generation basis, no transmission loss", "Ember 2026 (CC BY 4.0), packaged profile ember-2025", "CN", "ember-2025"),
    fac("heat-site", "Heat from steam, site (base case China, coal boiler)", "kWh", HEAT, "ASSUMED", "coal at (EU variant: natural gas 0.21252 kWh-fuel factor of DESNZ over 0.9 boiler efficiency); coal at 0.34 kg CO2/kWh fuel (combustion) over a boiler efficiency of 0.85 = 0.40 kg CO2e per kWh of heat; the mining and transport upstream are not included", "a coal-fired industrial boiler; order of magnitude only", "ASSUMED, replace with a measured site value"),
    fac("water-kg", "Process water, per kg", "kg", 0.0001913, "PROXY", "desnz-ghg-2026:water-supply-gb, 0.1913 kg CO2e per m3 over 1000 kg/m3: the demineralisation is not counted", "mains water standing for demineralised water", "DESNZ 2026 (OGL v3)", "GB", "desnz-ghg-2026"),
    fac("beet-molasses", "Beet molasses (80 Brix), per kg", "kg", F_MOL, "ASSUMED", "order of magnitude of a sugar-beet co-product with an economic allocation; range 0.1-0.6 in the sensitivity", "any beet molasses; the cane molasses of China is higher in land use, lower in processing", "ASSUMED: no open dataset was found; replace with the licensed value"),
    fac("corn-steep-liquor", "Corn steep liquor (50 wt% solids), per kg", "kg", 0.50, "ASSUMED", "co-product of corn wet milling, ASSUMED", "typical", "ASSUMED"),
    fac("betaine", "Betaine, per kg", "kg", 3.0, "ASSUMED", "chromatographic recovery from beet-sugar vinasse, ASSUMED", "typical", "ASSUMED"),
    fac("dmbi", "5,6-Dimethylbenzimidazole, per kg", "kg", 10.0, "ASSUMED", "multi-step fine chemical, ASSUMED (a few percent of the product's burden)", "typical", "ASSUMED"),
    fac("cobalt-chloride-hexahydrate", "Cobalt(II) chloride hexahydrate, per kg", "kg", F_CO * 0.2472, "ASSUMED", "15 kg CO2e per kg cobalt (ASSUMED, a mid value of the wide published range for refined cobalt) x 0.2472 kg Co per kg salt", "cobalt from the copper-cobalt or nickel-cobalt route; range 8-40 kg CO2e/kg Co in the sensitivity", "ASSUMED"),
    fac("diammonium-phosphate", "Diammonium phosphate, per kg", "kg", 1.6, "ASSUMED", "fertiliser-grade DAP, ASSUMED", "typical", "ASSUMED"),
    fac("mineral-salts", "Mineral salts and trace metals lump, per kg", "kg", 1.0, "ASSUMED", "mixed inorganic salts, ASSUMED", "typical", "ASSUMED"),
    fac("ammonium-hydroxide-25", "Ammonium hydroxide 25 wt%, per kg", "kg", 0.60, "ASSUMED", "2.4 kg CO2e per kg ammonia (ASSUMED) x 0.25; the library's ammonium-hydroxide-1 reports 0.0007, a partial result with gaps, not used", "typical", "ASSUMED"),
    fac("sodium-cyanide", "Sodium cyanide, per kg", "kg", 0.4927, "PROXY", "processes/sodium-cyanide-1 (this library), climate-change result per kg of solid sodium cyanide; PARTIAL (its own gaps), unreviewed", "Andrussow HCN route", "processes/sodium-cyanide-1/lca/results.md"),
    fac("naoh-32", "Sodium hydroxide 32 wt%, per kg", "kg", 0.35, "ASSUMED", "1.1 kg CO2e per kg NaOH (ASSUMED, chlor-alkali on a fossil-heavy grid) x 0.32; processes/chlor-alkali-1 reports 0.0011 (partial)", "typical", "ASSUMED"),
    fac("naoh-1", "Sodium hydroxide 1 wt% solution, per kg", "kg", 0.011, "ASSUMED", "1.1 kg CO2e per kg NaOH x 0.01", "typical", "ASSUMED"),
    fac("h2o2-50", "Hydrogen peroxide 50 wt%, per kg", "kg", 0.60, "ASSUMED", "1.2 kg CO2e per kg H2O2 (ASSUMED) x 0.5", "typical", "ASSUMED"),
    fac("acetone", "Acetone, per kg", "kg", 2.0, "ASSUMED", "cumene route co-product with phenol, mass allocation ASSUMED; the library's acetone-1 has no total", "typical", "ASSUMED"),
    fac("resin-polymer", "Macroporous styrene-DVB adsorbent, per kg", "kg", 4.0, "ASSUMED", "polystyrene resin with a crosslinker and processing, ASSUMED", "typical", "ASSUMED"),
    fac("alumina-activated", "Chromatographic alumina, per kg", "kg", 0.45, "ESTIMATE", "processes/alumina-1 (this library) 0.1536 kg CO2e per kg smelter-grade alumina plus 0.3 ASSUMED for activation and sizing", "typical", "processes/alumina-1/lca/results.md plus ASSUMED"),
    fac("incineration-kg", "Incineration of a polymer waste, per kg", "kg", 2.5, "ASSUMED", "fossil carbon of the polymer burned, 0.85 kg C/kg x 3.67 less nothing credited, ASSUMED", "styrene polymer", "ASSUMED"),
    fac("landfill-kg", "Landfill of spent mineral waste, per kg", "kg", 0.02, "ASSUMED", "inert landfill, ASSUMED", "typical", "ASSUMED"),
    fac("cooling-water", "Cooling water system, per kWh of heat rejected", "kWh", 0.010 * EL, "ESTIMATE", "10 kWh electricity per MWh rejected (pumps and fans, ASSUMED) x the site grid", "recirculating tower", "ASSUMED x ember-2025:electricity-cn", "CN"),
    fac("chilled-water", "Chilled water, per kWh of cold", "kWh", 0.25 * EL, "ESTIMATE", "chiller COP 4 (ASSUMED) on the site grid", "typical", "ASSUMED x ember-2025:electricity-cn", "CN"),
]
fact = {"schema": "cheme/lca/v1", "kind": "lca_factors", "include": ["ember-2025", "desnz-ghg-2026"],
        "categories": [{"id": "climate-change", "title": "Climate change", "unit": "kg CO2-eq", "method": "GWP100", "elementary": "ipcc2021-gwp100"}],
        "sources": [{"id": "b12-concept-assumptions", "title": "Assumed and proxy factors of cyanocobalamin-1", "provider": "ChemE-as-Code process library (this entry)",
                     "version": "0.1.0", "url": "https://github.com/ChemE-as-Code/process-library", "licence": "CC-BY-4.0",
                     "attribution": "ChemE-as-Code process library, processes/cyanocobalamin-1, CC BY 4.0", "publication": "public", "redistribution": True,
                     "geography": "GLO", "year": 2026, "method": "ASSUMED engineering values and proxies, each with its basis; no licensed database content",
                     "notes": "Order-of-magnitude screening values restated in our own form; replace with sourced datasets before any decision relies on them"}],
        "factors": factors}
(ROOT / "lca/factors.yaml").write_text("# Characterised factors of cyanocobalamin-1 (GENERATED by scripts/b12_lca.py). Climate change only: the packaged methods have no other category.\n"
                                       "# Every number is a PROXY, ESTIMATE or ASSUMED value with its basis: no licensed database content (DESIGN.md D-012).\n"
                                       + yaml.dump(fact, Dumper=D, sort_keys=False, width=220))
print("written", round(AIR_M3S, 1), "m3/s", round(FAN_KWH), round(HEAT_KWH), PROD_YEAR)
