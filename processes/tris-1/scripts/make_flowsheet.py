"""Scaffold of process/flowsheet.yaml for tris-1 (run once with `cheme run scripts/make_flowsheet.py`).

The topology (steps, ports, streams, block delegation) and the given/assumed values are written
from the tables below; the calculated values (flows, compositions, duties, temperatures of
outlets) are written afterwards by `cheme process propagate --fill`. After that run the YAML
file is the source: edit it directly (this script would overwrite the calculated values).
Every number carries its provenance and source as in the flowsheet (DESIGN.md has the decisions).
"""

from __future__ import annotations

import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "process" / "flowsheet.yaml"

HEADER = """\
# The flowsheet: the source of the BFD and PFD (`cheme process build` writes process/*.xml;
# never edit those). Schema cheme/process/v1 (`cheme schema process-flowsheet`).
#
# Tris base (tris(hydroxymethyl)aminomethane) by the Henry condensation of nitromethane with
# paraformaldehyde in methanol and the Raney-nickel hydrogenation of the nitro compound, a batch
# plant on a dedicated train (DESIGN.md D-001, D-002; library ADR 0035). The flows are the year
# averages of the batch recipe (process/recipe.yaml, D-003). Where the values come from:
# - feeds, ratios, temperatures, pressures: the design basis and D-002 to D-009, from the
#   patents of the dossier (SRC-1 to SRC-4) or ASSUMED;
# - E101: the formalin concentrated to paraformaldehyde, a component separator with ASSUMED
#   recoveries (D-004);
# - R101: cheme's semi-batch model, the nitromethane dosed into the formaldehyde and base (the
#   safe order, D-011) with ASSUMED rate laws (D-005); R201: the semi-batch hydrogenation with
#   hydrogen fed on demand at constant pressure and a kLa-limited uptake (core ADR 0087, D-006);
#   F201, F301, F302, F401: filters (solid_separation) with ASSUMED recoveries and cake liquor;
#   CR301, CR302: crystallisers on an imposed yield and on the solubility of tris in water
#   (D-007); CR401: the drowning-out crystallisation from water and methanol on the solubility
#   table of Schindler, Robinson and Bates (core ADR 0091, D-008); D401: core's dryer; C301,
#   C401: component separators (D-009); mixers and splitters; all calculated by `cheme process
#   propagate --fill` with the recycles converged at their tears and the feeds set by the design
#   specifications (core ADRs 0060, 0070);
# - the duties of the reactors, crystallisers and the dryer are written by propagate from the
#   models; the evaporator's and the columns' are hand arithmetic from the stream table
#   (scripts/duties.py, D-010), given as ASSUMED.
"""

LIQ = "all"

# ---- terminals ------------------------------------------------------------------------------
FEEDS = [
    ("FORMALIN", "Formalin 50 wt% (formaldehyde-1)", "raw_material", ["out"]),
    ("NMF", "Nitromethane (purchased; nitromethane-1 or the proxy of lca/)", "raw_material", ["out"]),
    ("H2F", "Hydrogen (hydrogen-1), on demand", "raw_material", ["out"]),
    ("NIF", "Raney nickel make-up", "raw_material", ["out"]),
    ("PW", "Process water (the refining dissolver)", "raw_material", ["out"]),
]
UTIL_FEEDS = [
    ("POWER", "Electric power", {"kind": "electricity"}, ["p1", "p2", "p3", "p4", "p5", "p6", "p7", "p8", "p9"]),
    ("LPS", "LP steam 350 kPa(a)", {"kind": "steam", "level": "LP",
        "pressure": {"value": 350, "provenance": "assumed", "source": "design basis (D-010)"},
        "supply_temperature": {"value": 412.0, "provenance": "given", "source": "saturation at 350 kPa(a), IAPWS-IF97"},
        "min_approach": {"value": 10, "provenance": "assumed", "source": "D-010"}},
     ["e101", "c301", "c401", "d401", "cr302"]),
]
PRODUCTS = [
    ("TRIS", "Tris base, dried crystals to packing", "product", ["in"]),
    ("SNI", "Catalyst cake to regeneration and metal recovery", "solid_waste", ["in"]),
    ("VENT", "Hydrogen vent (nitrogen-purged) to the thermal oxidiser", "emission", ["in"]),
    ("WW", "Aqueous purges and condensates to wastewater treatment", "wastewater", ["in"]),
    ("RES", "Organic residue (mother-liquor purge) to incineration", "solid_waste", ["in"]),
    ("MEOHX", "Surplus methanol (from the excess formaldehyde) to storage or sale", "by_product", ["in"]),
]
UTIL_PRODUCTS = [
    ("CW", "Cooling water return", {"kind": "cooling_water",
        "supply_temperature": {"value": 298.15, "provenance": "assumed", "source": "design basis (D-010)"},
        "return_temperature": {"value": 308.15, "provenance": "assumed", "source": "design basis (D-010)"},
        "min_approach": {"value": 5, "provenance": "assumed", "source": "D-010"}},
     ["r101", "r201", "e101", "c301", "c401", "d401"]),
    ("BRINE", "Brine return (refrigeration at 263 K)", {"kind": "refrigerant",
        "supply_temperature": {"value": 263.15, "provenance": "assumed", "source": "design basis (D-010)"},
        "return_temperature": {"value": 268.15, "provenance": "assumed", "source": "design basis (D-010)"},
        "min_approach": {"value": 5, "provenance": "assumed", "source": "D-010"}},
     ["cr301", "cr302", "cr401"]),
]

BLOCKS = [
    ("FORM", "Paraformaldehyde from formalin", "SeparatingByThermalProcess"),
    ("HENRY", "Henry condensation", "ReactingChemicals"),
    ("HYD", "Hydrogenation and catalyst filtration", "ReactingChemicals"),
    ("CRUDE", "Crude crystallisation and methanol recovery", "Crystallizing"),
    ("REFINE", "Refining crystallisation, drying and methanol recovery", "Crystallizing"),
]

MTT_SRC = ("MTT: the normal boiling point of methanol, 337.6 K, the lowest of the mass at about atmospheric "
           "pressure (the vessel is vented to the vent condenser, D-011)")

HENRY_SRC = ("Henry (Sander 2023 style) not used: Liu, Takemura, Yabe (1996) J. Chem. Eng. Data 41(5): Henry's constant of "
             "hydrogen in methanol about 620 MPa at 293 K (OSTI 378030 abstract), decreasing with temperature; the "
             "second point (560 MPa at 323 K) is ASSUMED (the paper's abstract gives the sign, not the size); as kPa "
             "per mole fraction")

STEPS = {
    # id: (block, title, class, extra-model dict, links, in ports, out ports, energy ports)
}


def step(sid, block, title, cls, model=None, ports=None):
    s = {"id": sid, "block": block, "title": title, "class": cls}
    if model:
        s.update(model)
    s["ports"] = ports or []
    return s


def P(i, d="in", kind=None):
    p = {"id": i, "direction": d}
    if kind:
        p["kind"] = kind
    return p


def stream(sid, title, frm, to, T=None, Pr=101.325, comp=None, flow=None, template=LIQ, tsrc="design basis",
           tprov="assumed", state_extra=None):
    d = {}
    if Pr is not None:
        d["pressure"] = {"value": Pr, "provenance": "assumed", "source": "design basis"}
    if T is not None:
        d["temperature"] = {"value": T, "provenance": tprov, "source": tsrc}
    if comp:
        basis, vals, prov, src = comp
        d["composition"] = {"basis": basis, "values": vals, "provenance": prov, "source": src}
    if flow:
        v, prov, src = flow
        d["flow"] = {"value": v, "provenance": prov, "source": src}
    if state_extra:
        d.update(state_extra)
    s = {"id": sid, "title": title, "from": frm, "to": to, "template": template}
    s["state"] = {"design": d}
    return s


def energy(eid, title, frm, to, duty=0.0, prov="assumed", src="ASSUMED placeholder, set by scripts/duties.py", model=False):
    e = {"id": eid, "title": title, "kind": "energy", "from": frm, "to": to}
    if not model:
        e["state"] = {"design": {"duty": {"value": duty, "provenance": prov, "source": src}}}
    return e


def build():
    steps = []
    streams = []
    energies = []

    # ---------------- FORM: paraformaldehyde from formalin
    steps.append(step("E101", "FORM", "Vacuum concentration of formalin to paraformaldehyde (E-101)", "Distilling", {
        "recovery": {"outlets": {"vap": {"H2O": 0.947, "CH2O": 0.005}},
                     "provenance": "assumed",
                     "source": ("D-004: 50 wt% formalin concentrated to about 95 wt% formaldehyde (0.053 of its water stays, "
                                "5 wt% of the paraformaldehyde, ASSUMED, the commercial grades are 91 to 97 wt%), 0.5 % of the "
                                "formaldehyde to the condensate (ASSUMED)")}},
        [P("in"), P("pf", "out"), P("vap", "out"), P("qs", "in", "energy"), P("qc", "out", "energy"), P("power", "in", "energy")]))
    streams.append(stream("S1", "Formalin 50 wt%", "FORMALIN.out", "E101.in", T=298.15,
                          comp=("mass_fraction", {"CH2O": 0.5, "H2O": 0.5}, "assumed", "formalin 50 wt% of formaldehyde-1 (product:FORMALIN), methanol-free as stabiliser-free, D-004"),
                          ))
    streams.append(stream("S2", "Paraformaldehyde (95 wt% CH2O)", "E101.pf", "M101.pf", T=330.0, tsrc="the concentrate leaves the vacuum evaporator warm (D-004)"))
    streams.append(stream("S3", "Evaporator condensate (water with 0.5 % of the formaldehyde)", "E101.vap", "M601.f", T=313.15, tsrc="condensed at 313 K on cooling water (D-004)"))

    # ---------------- HENRY
    steps.append(step("M101", "HENRY", "Charge: paraformaldehyde, methanol and the base (R-101)", "Mixing", None,
                      [P("pf"), P("meoh"), P("out", "out")]))
    steps.append(step("R101", "HENRY", "Henry condensation (nitromethane dosed into the formaldehyde and base in methanol, 308 K)", "ReactingChemicals", {
        "reactions": ["NITROALDOL", "DHN"], "reactor": "semibatch", "energy_port": "q",
        "batch": {"dosing": [{"stream": "S6", "time": 4320}], "time": 18000, "heat": "isothermal",
                  "provenance": "assumed",
                  "source": ("nitromethane dosed over 1.2 h into the formaldehyde and methanol at 308.15 K, then 5 h of post-reaction "
                             "(CN113200877A Example 1: 1.2 h of addition, 5 h at 30 to 40 C); the dosing is the safety basis: no premixing "
                             "of nitromethane with the base (D-005, D-011)")},
        "hazard": {"mtt": 337.6, "provenance": "assumed", "source": MTT_SRC}},
        [P("charge"), P("dose"), P("out", "out"), P("q", "out", "energy"), P("power", "in", "energy")]))
    streams.append(stream("S4", "Methanol to the charge (recovered)", "SP301.a", "M101.meoh", T=313.15, tsrc="recovered methanol warm from C-301's condenser (D-009)"))
    streams.append(stream("S5", "Charge of R-101 (paraformaldehyde in methanol)", "M101.out", "R101.charge", T=308.15, tsrc="charge held at the condensation temperature (D-005)"))
    streams.append(stream("S6", "Nitromethane (dosed)", "NMF.out", "R101.dose", T=298.15,
                          comp=("mass_fraction", {"NM": 1.0}, "assumed", "nitromethane, impurities (nitroethane, nitropropanes) not modelled (D-004)"),
                          ))
    streams.append(stream("S7", "Condensate: tris(hydroxymethyl)nitromethane in methanol", "R101.out", "R201.dose", T=308.15))

    # ---------------- HYD
    steps.append(step("M201", "HYD", "Hydrogenator charge: fresh nickel and the recovered methanol (diluent)", "Mixing", None,
                      [P("ni"), P("dil"), P("dil2"), P("out", "out")]))
    steps.append(step("R201", "HYD", "Hydrogenation over Raney nickel (TNM dosed, hydrogen on demand at 1.4 MPa, 308 K)", "ReactingChemicals", {
        "reactions": ["HYD", "HYD_DHN", "FORMRED", "MTRIS"], "reactor": "semibatch", "energy_port": "q",
        "batch": {
            "dosing": [
                {"stream": "S7", "time": 9000},
                {"stream": "S14", "on_demand": {
                    "gas": "H2", "pressure": 1400.0, "kla": 0.05,
                    "henry": {"points": [[293.15, 6.2e5], [323.15, 5.6e5]], "provenance": "assumed", "source": HENRY_SRC},
                    "provenance": "assumed",
                    "source": ("kLa 0.05 1/s ASSUMED: a stirred slurry hydrogenator, no measured value read; the check of D-006 gives "
                               "the kLa below which the transfer limits the uptake; hydrogen at 1.3 MPa gauge as in CN113200877A "
                               "Example 1, taken as 1.4 MPa(a)")}}],
            "time": 1800, "heat": "isothermal",
            "solids": {"NI": {"density": 8900, "provenance": "assumed", "source": "nickel metal's density; a Raney nickel particle is porous (ASSUMED)"}},
            "provenance": "assumed",
            "source": ("TNM solution dosed over 2.5 h into the nickel slurry in methanol at 308 K and 1.4 MPa(a), then 0.5 h of "
                       "post-reaction (CN113200877A Example 1: 2.5 h at 30 to 40 C and 1.3 MPa; WO2025023573A1: the TNM solution fed "
                       "over 2.5 h, 0.5 h of stirring); semi-batch so that the dosing limits the heat (D-005, D-006)")},
        "hazard": {"mtt": 337.6, "provenance": "assumed", "source": MTT_SRC}},
        [P("charge"), P("dose"), P("gas"), P("out", "out"), P("q", "out", "energy"), P("power", "in", "energy")]))
    steps.append(step("F201", "HYD", "Catalyst filter (candle filter under hydrogen or nitrogen, cake kept wet)", "Filtering", {
        "solid_separation": {"solid_recovery": 1.0, "cake_liquid": {"value": 0.3, "basis": "per_kg_solid"},
                             "outlets": {"cake": "cake", "filtrate": "filtrate"}, "provenance": "assumed",
                             "source": ("D-006: all of the nickel to the cake, kept wet (0.3 kg of liquor per kg of catalyst, ASSUMED); the catalyst is re-used about 50 times in the vessel and the flowsheet shows one charge fed and discharged, its re-use outside the balance (D-006, the lca/ consumable carries the net use); 0.5 kg of liquor per kg of catalyst in the wet cake (ASSUMED); "
                                        "the catalyst is never dried, it is pyrophoric (D-011)")}},
        [P("in"), P("cake", "out"), P("filtrate", "out")]))
    steps.append(step("V201", "HYD", "Degassing of the filtrate under nitrogen (dissolved hydrogen to the vent)", "SeparatingByGravity", {
        "recovery": {"outlets": {"vent": {"H2": 1.0}}, "provenance": "assumed",
                     "source": "the hydrogen dissolved at the end of the hydrogenation purged with nitrogen to the vent (D-006, D-011)"}},
        [P("in"), P("vent", "out"), P("out", "out")]))
    streams.append(stream("S8", "Diluent methanol (recovered) to the hydrogenator", "SP301.b", "M201.dil", T=313.15, tsrc="D-009"))
    streams.append(stream("S10", "Raney nickel make-up", "NIF.out", "M201.ni", T=298.15,
                          comp=("mass_fraction", {"NI": 1.0}, "assumed", "the nickel of the alloy's leached catalyst, taken as nickel (water and residual aluminium of the commercial slurry not modelled, D-006)"),
                          ))
    streams.append(stream("S12", "Hydrogenator charge (nickel slurry in methanol)", "M201.out", "R201.charge", Pr=1400.0, T=308.15, tsrc="D-006"))
    streams.append(stream("S13", "(unused)", "NIF.out", "NIF.out"))  # placeholder removed below
    streams.pop()
    streams.append(stream("S14", "Hydrogen (on demand)", "H2F.out", "R201.gas", Pr=1400.0, T=298.15, template="gas",
                          comp=("mass_fraction", {"H2": 1.0}, "assumed", "hydrogen of hydrogen-1, taken as pure (D-004)"),
                          ))
    streams.append(stream("S15", "Hydrogenated slurry", "R201.out", "F201.in", Pr=1400.0, T=308.15))
    streams.append(stream("S16", "Catalyst cake (wet), discharged", "F201.cake", "SNI.in", T=308.15, tsrc="D-006"))
    streams.append(stream("S18", "Filtrate (tris in methanol)", "F201.filtrate", "V201.in", T=308.15, tsrc="D-006"))
    streams.append(stream("S19", "Hydrogen vent", "V201.vent", "VENT.in", T=308.15, tsrc="D-006"))

    # ---------------- CRUDE
    steps.append(step("CR301", "CRUDE", "First crop: cooling crystallisation from methanol to 273 K", "Crystallizing", {
        "crystallizer": {
            "solute": "TRIS", "solvent": "MEOH", "crystal": "TRIS_S", "basis": "yield", "temperature": 273.15,
            "yield": {"value": 0.80, "provenance": "assumed",
                      "source": ("ASSUMED 80 % of the dissolved tris crystallised at 273 K from about 14 wt% in methanol with 4 wt% of water "
                                 "(EP 0003460 B1: 62 % first crop at 0 C from methanol with methylene chloride; CN113200877A cools to 0 to 2 C; "
                                 "the solubility of tris in methanol 0.219 mol/kg at 288 K and in water-methanol 0.37 mol/kg at 90 wt% methanol, "
                                 "Schindler et al. 1968, would leave about 8 to 15 % of it dissolved; D-007)")},
            "energy": {"heat_capacity": 2.8, "heat_of_crystallization": -140.0, "provenance": "assumed",
                       "source": ("feed heat capacity of the methanol liquor 2.8 kJ/(kg K) (methanol 83.3 kJ/(kmol K), D-007); heat of "
                                  "crystallisation minus the apparent dissolution enthalpy +17 kJ/mol / 121.135 = -140 kJ/kg (dossier of #1404, section 1)")},
            "spectators": ["H2O", "CH2O", "NM", "TNM", "DHN", "SER", "MTRIS"],
            "outlets": {"slurry": "out"}},
        "energy_port": "q"}, [P("in"), P("out", "out"), P("q", "out", "energy"), P("power", "in", "energy")]))
    steps.append(step("F301", "CRUDE", "Centrifuge: crude crop (cold methanol wash not modelled)", "Filtering", {
        "solid_separation": {"solid_recovery": 0.995, "cake_liquid": {"value": 0.25, "basis": "per_kg_solid"},
                             "outlets": {"cake": "cake", "filtrate": "filtrate"}, "provenance": "assumed",
                             "source": "a peeler centrifuge, 99.5 % of the crystals, 0.25 kg of mother liquor per kg of cake (ASSUMED, D-007)"}},
        [P("in"), P("cake", "out"), P("filtrate", "out")]))
    steps.append(step("M301", "CRUDE", "Mother-liquor header (first and second crop liquors)", "Mixing", None,
                      [P("ml1"), P("ml2"), P("out", "out")]))
    steps.append(step("C301", "CRUDE", "Methanol recovery column C-301 (methanol overhead, aqueous tris concentrate below)", "Distilling", {
        "recovery": {"outlets": {"dist": {"MEOH": 0.985, "H2O": 0.05, "CH2O": 0.5, "NM": 0.2}},
                     "provenance": "assumed",
                     "source": ("D-009: 98.5 % of the methanol and 5 % of the water to the overhead (a distillate of about 0.3 wt% water), "
                                "half of the free formaldehyde and a fifth of the nitromethane (ASSUMED): a continuous column standing for the "
                                "batch still of the recipe; the tris, the nitro compounds, serinol and N-methyl tris are non-volatile (D-009)")},
        },
        [P("in"), P("dist", "out"), P("btm", "out"), P("qs", "in", "energy"), P("qc", "out", "energy"), P("power", "in", "energy")]))
    steps.append(step("SP301", "CRUDE", "Recovered methanol split (to the Henry charge, to the hydrogenator, the surplus out)", "SplittingMaterial", None,
                      [P("in"), P("a", "out"), P("b", "out"), P("c", "out")]))
    steps.append(step("CR302", "CRUDE", "Second crop: cooling crystallisation of the concentrate to 283 K", "Crystallizing", {
        "crystallizer": {
            "solute": "TRIS", "solvent": "H2O", "crystal": "TRIS_S", "basis": "solubility", "temperature": 283.2,
            "solubility": {
                "unit": "kg/kg_solvent",
                "points": [[278.2, 0.43953], [283.2, 0.50106], [288.15, 0.55639], [298.15, 0.70011], [308.15, 0.87958]],
                "provenance": "given",
                "source": ("tris in water: Lodeiro, Turner, Achterberg, Gregson, Reid, Clegg (2021) J. Chem. Eng. Data 66:437-455, Table 1 "
                           "(278.2 K 3.6284 and 283.2 K 4.1363 mol/kg, their own measurement) and Schindler, Robinson, Bates (1968), "
                           "J. Res. NBS 72A:141-148, Table 2 (288.15, 298.15 and 308.15 K: 4.593, 5.780, 7.261 mol/kg); converted with "
                           "121.135 g/mol to kg per kg of water"),
                "salting_out": {"coefficients": {"MEOH": 0.0, "CH2O": 0.0, "NM": 0.0, "TNM": 0.0, "DHN": 0.0, "SER": 0.0, "MTRIS": 0.0},
                                "provenance": "assumed",
                                "source": ("no open solubility of tris in the concentrate's liquor (water with the impurities and 1 to 2 wt% "
                                           "of methanol) read; 0 (D-007): methanol lowers the solubility and is left out, so the second "
                                           "crop is a lower bound")}},
            "energy": {"heat_capacity": 3.0, "heat_of_crystallization": -140.0, "provenance": "assumed",
                       "source": "aqueous concentrate 3.0 kJ/(kg K) (ASSUMED); heat of crystallisation as CR301 (D-007)"},
            "spectators": ["MEOH", "CH2O", "NM", "TNM", "DHN", "SER", "MTRIS"],
            "outlets": {"slurry": "out"}},
        "energy_port": "q"}, [P("in"), P("out", "out"), P("q", "out", "energy")]))
    steps.append(step("F302", "CRUDE", "Centrifuge: second crop", "Filtering", {
        "solid_separation": {"solid_recovery": 0.995, "cake_liquid": {"value": 0.35, "basis": "per_kg_solid"},
                             "outlets": {"cake": "cake", "filtrate": "filtrate"}, "provenance": "assumed",
                             "source": "99.5 % of the crystals, 0.35 kg of aqueous liquor per kg of cake (ASSUMED, D-007)"}},
        [P("in"), P("cake", "out"), P("filtrate", "out")]))
    steps.append(step("SP302", "CRUDE", "Purge of the concentrate's mother liquor (impurity bleed)", "SplittingMaterial", {"split": {"rec": 0.94}},
                      [P("in"), P("rec", "out"), P("purge", "out")]))
    streams.append(stream("S20", "Degassed filtrate to the crude crystalliser", "V201.out", "CR301.in", T=308.15, tsrc="D-006"))
    streams.append(stream("S21", "Crude slurry at 273 K", "CR301.out", "F301.in", T=273.15, tsrc="the crystalliser's temperature (D-007)"))
    streams.append(stream("S22", "Crude crop 1 (cake)", "F301.cake", "M401.c1", T=273.15, tsrc="D-007"))
    streams.append(stream("S23", "Mother liquor 1", "F301.filtrate", "M301.ml1", T=273.15, tsrc="D-007"))
    streams.append(stream("S24", "Mother-liquor feed of the methanol column", "M301.out", "C301.in", T=285.0, tsrc="the mix of the two liquors, preheated in the column's feed exchanger (D-009)"))
    streams.append(stream("S48", "Surplus methanol", "SP301.c", "MEOHX.in", T=313.15, tsrc="D-009"))
    streams.append(stream("S25", "Recovered methanol", "C301.dist", "SP301.in", T=313.15, tsrc="condensed at 313 K on cooling water (D-009)"))
    streams.append(stream("S26", "Aqueous tris concentrate", "C301.btm", "CR302.in", T=283.2, tsrc="cooled to the second crop's temperature in the column's bottoms cooler (D-009)"))
    streams.append(stream("S27", "Second-crop slurry at 283 K", "CR302.out", "F302.in", T=283.2, tsrc="D-007"))
    streams.append(stream("S28", "Crude crop 2 (cake)", "F302.cake", "M401.c2", T=283.2, tsrc="D-007"))
    streams.append(stream("S29", "Mother liquor 2", "F302.filtrate", "SP302.in", T=283.2, tsrc="D-007"))
    streams.append(stream("S30", "Mother liquor 2 back to the methanol column", "SP302.rec", "M301.ml2", T=283.2, tsrc="D-007"))
    streams.append(stream("S31", "Mother-liquor purge to incineration", "SP302.purge", "RES.in", T=283.2, tsrc="D-007"))

    # ---------------- REFINE
    steps.append(step("M401", "REFINE", "Dissolver feed: crude cakes, process water and the recycled bottoms", "Mixing", None,
                      [P("c1"), P("c2"), P("pw"), P("rec"), P("out", "out")]))
    steps.append(step("R401", "REFINE", "Dissolver at 308 K (crude tris to solution, below saturation)", "ReactingChemicals", {
        "reactions": ["DISSOLVE"], "reactor": "conversion", "energy_port": "q"},
        [P("in"), P("out", "out"), P("q", "in", "energy"), P("power", "in", "energy")]))
    steps.append(step("SP402", "REFINE", "Recovered methanol split (antisolvent; surplus to the hydrogenator's diluent)", "SplittingMaterial", None,
                      [P("in"), P("a", "out"), P("b", "out")]))
    steps.append(step("CR401", "REFINE", "Drowning-out crystallisation: methanol added to the aqueous solution, 288 K", "Crystallizing", {
        "crystallizer": {
            "solute": "TRIS", "solvent": "H2O", "crystal": "TRIS_S", "basis": "yield", "temperature": 288.15,
            "yield": {"value": 0.45, "provenance": "assumed",
                      "source": ("D-008: the fraction of the dissolved tris that crystallises on drowning out with methanol at 288 K, read from the "
                                 "solubility table of Schindler, Robinson and Bates (1968, Table 2) at the solute-free methanol fraction of the "
                                 "crystalliser's feed by scripts/solubility_check.py (core's table reader), the liquor's impurities not counted "
                                 "(imposed yield: the table crystalliser takes no further dissolved component, L-3)")},
            "energy": {"heat_capacity": 3.3, "heat_of_crystallization": -140.0, "provenance": "assumed",
                       "source": "feed heat capacity of the aqueous-methanolic solution 3.3 kJ/(kg K) (ASSUMED); heat of crystallisation as CR301 (D-008)"},
            "spectators": ["MEOH", "CH2O", "NM", "TNM", "DHN", "SER", "MTRIS"],
            "outlets": {"slurry": "out"}},
        "energy_port": "q"}, [P("in"), P("anti"), P("out", "out"), P("q", "out", "energy"), P("power", "in", "energy")]))
    steps.append(step("F401", "REFINE", "Centrifuge: refined crystals", "Filtering", {
        "solid_separation": {"solid_recovery": 0.995, "cake_liquid": {"value": 0.15, "basis": "per_kg_solid"},
                             "outlets": {"cake": "cake", "filtrate": "filtrate"}, "provenance": "assumed",
                             "source": "a peeler centrifuge with a methanol spray wash, 99.5 % of the crystals, 0.15 kg of liquor per kg of cake after the wash (ASSUMED, D-008)"}},
        [P("in"), P("cake", "out"), P("filtrate", "out")]))
    steps.append(step("D401", "REFINE", "Vacuum drying at 323 K (agitated dryer)", "Drying", {
        "dryer": {"volatiles": ["MEOH", "H2O"],
                  "residual_moisture": {"value": 0.002, "basis": "mass_fraction", "provenance": "assumed",
                                        "source": "0.2 wt% volatiles (loss on drying below the 0.5 % of the pharmacopoeial range, ASSUMED); methanol below ICH Q3C's 3000 ppm limit (D-008)"},
                  "temperature": 323.15,
                  "energy": {"heat_capacity": 1.7, "latent_heat": {"MEOH": 1100.0, "H2O": 2380.0}, "efficiency": 0.7, "port": "steam",
                             "provenance": "assumed",
                             "source": ("wet cake 1.7 kJ/(kg K): tris crystals 1.40 (NIST, 170 J/(mol K)) with 0.15 kg of liquor 2.8 per kg; latent heats near "
                                        "323 K of methanol 1100 and water 2380 kJ/kg (thermo 0.6.1 package values, library ADR 0037); 70 % efficiency (D-008)")},
                  "drying_rate": {"value": 6.0, "provenance": "assumed", "source": "ASSUMED mean rate of an agitated vacuum dryer evaporating methanol and water (D-008)"},
                  "cake_density": {"value": 800, "provenance": "assumed", "source": "ASSUMED bulk density of the methanol-wet cake (D-008)"},
                  "outlets": {"product": "product", "vapour": "vapour"}}},
        [P("in"), P("product", "out"), P("vapour", "out"), P("steam", "in", "energy"), P("qc", "out", "energy"), P("power", "in", "energy")]))
    steps.append(step("M403", "REFINE", "Liquors to the methanol column (mother liquor and the dryer's condensate)", "Mixing", None,
                      [P("ml"), P("vap"), P("out", "out")]))
    steps.append(step("C401", "REFINE", "Methanol recovery column C-401 (methanol overhead, aqueous tris below)", "Distilling", {
        "recovery": {"outlets": {"dist": {"MEOH": 0.995, "H2O": 0.04}},
                     "provenance": "assumed",
                     "source": ("D-009: 99.5 % of the methanol and 4 % of the water to the overhead (a distillate of about 1 wt% water, which "
                                "the antisolvent's solute-free fraction counts), the tris non-volatile (ASSUMED)")},
        },
        [P("in"), P("dist", "out"), P("btm", "out"), P("qs", "in", "energy"), P("qc", "out", "energy"), P("power", "in", "energy")]))
    steps.append(step("SP401", "REFINE", "Bottoms split (back to the dissolver; purge)", "SplittingMaterial", {"split": {"rec": 0.97}},
                      [P("in"), P("rec", "out"), P("purge", "out")]))
    steps.append(step("M601", "REFINE", "Aqueous purges to wastewater", "Mixing", None, [P("f"), P("p"), P("out", "out")]))

    streams.append(stream("S32", "Process water", "PW.out", "M401.pw", T=298.15,
                          comp=("mass_fraction", {"H2O": 1.0}, "assumed", "purified process water (D-004)"),  ))
    streams.append(stream("S33", "Dissolver feed", "M401.out", "R401.in", T=303.0, tsrc="the crude cakes at 273 to 283 K with water at 298 K and the recycled bottoms (D-008)"))
    streams.append(stream("S34", "Tris solution at 308 K", "R401.out", "CR401.in", T=308.15, tsrc="dissolver at 308 K (D-008)"))
    streams.append(stream("S35", "Antisolvent: methanol", "SP402.a", "CR401.anti", T=288.15, tsrc="chilled before the crystalliser (D-008)"))
    streams.append(stream("S36", "Surplus recovered methanol to the hydrogenator", "SP402.b", "M201.dil2", T=313.15, tsrc="D-009"))
    streams.append(stream("S37", "Refined slurry at 288 K", "CR401.out", "F401.in", T=288.15, tsrc="D-008"))
    streams.append(stream("S38", "Refined cake (wet)", "F401.cake", "D401.in", T=288.15, tsrc="D-008"))
    streams.append(stream("S39", "Refining mother liquor", "F401.filtrate", "M403.ml", T=288.15, tsrc="D-008"))
    streams.append(stream("S40", "Tris base, dried", "D401.product", "TRIS.in", T=323.15, tsrc="the dryer's temperature (D-008)"))
    streams.append(stream("S41", "Dryer vapour (methanol, water)", "D401.vapour", "M403.vap", T=323.15, tsrc="D-008"))
    streams.append(stream("S42", "Liquors to C-401", "M403.out", "C401.in", T=300.0, tsrc="the condensed vapour with the mother liquor (D-009)"))
    streams.append(stream("S43", "Recovered methanol to the antisolvent", "C401.dist", "SP402.in", T=313.15, tsrc="condensed at 313 K on cooling water (D-009)"))
    streams.append(stream("S44", "Aqueous tris bottoms", "C401.btm", "SP401.in", T=370.0, tsrc="the column's bottoms near the boiling point of water (D-009)"))
    streams.append(stream("S45", "Bottoms back to the dissolver", "SP401.rec", "M401.rec", T=330.0, tsrc="cooled in the feed exchanger (D-009)"))
    streams.append(stream("S46", "Bottoms purge", "SP401.purge", "M601.p", T=330.0, tsrc="D-009"))
    streams.append(stream("S47", "Aqueous purges to wastewater treatment", "M601.out", "WW.in", T=313.15, tsrc="D-009"))

    # ---------------- energy streams (placeholders; set by propagate or scripts/duties.py)
    E = energies
    E.append(energy("Q1", "Paraformaldehyde evaporator E-101, LP steam", "LPS.e101", "E101.qs"))
    E.append(energy("Q2", "E-101 condenser to cooling water", "E101.qc", "CW.e101"))
    E.append(energy("Q3", "Heat of condensation to cooling water (R-101)", "R101.q", "CW.r101", model=True))
    E.append(energy("Q4", "Heat of hydrogenation to cooling water (R-201)", "R201.q", "CW.r201", model=True))
    E.append(energy("Q5", "First crop cooled to 273 K on brine", "CR301.q", "BRINE.cr301", model=True))
    E.append(energy("Q6", "C-301 reboiler, LP steam", "LPS.c301", "C301.qs"))
    E.append(energy("Q7", "C-301 condenser to cooling water", "C301.qc", "CW.c301"))
    E.append(energy("Q8", "Second crop cooled to 283 K on brine", "CR302.q", "BRINE.cr302", model=True))
    E.append(energy("Q9", "Dissolver heat (LP steam)", "LPS.cr302", "R401.q", model=True))
    E.append(energy("Q10", "Refining crystalliser cooled to 288 K on brine", "CR401.q", "BRINE.cr401", model=True))
    E.append(energy("Q11", "Dryer D-401, LP steam", "LPS.d401", "D401.steam", model=True))
    E.append(energy("Q12", "Dryer condenser to cooling water", "D401.qc", "CW.d401"))
    E.append(energy("Q13", "C-401 reboiler, LP steam", "LPS.c401", "C401.qs"))
    E.append(energy("Q14", "C-401 condenser to cooling water", "C401.qc", "CW.c401"))
    pw = [("P1", "Vacuum pump of E-101", "p1", "E101.power", 5.0, "ASSUMED: a liquid-ring pump on the evaporator"),
          ("P2", "Agitator and pumps R-101", "p2", "R101.power", 30.0, "ASSUMED (D-010): about 1 kW per m3 of a 30 m3 vessel"),
          ("P3", "Agitator, gas-induction impeller and circulation pump R-201", "p3", "R201.power", 90.0, "ASSUMED (D-010): about 3 kW per m3 of slurry hydrogenator"),
          ("P4", "Crude crystalliser CR-301 agitator and centrifuge", "p4", "CR301.power", 25.0, "ASSUMED (D-010)"),
          ("P5", "C-301 pumps", "p5", "C301.power", 10.0, "ASSUMED (D-010)"),
          ("P6", "Dissolver R-401 agitator", "p6", "R401.power", 5.0, "ASSUMED (D-010)"),
          ("P7", "Refining crystalliser CR-401 agitator and centrifuge", "p7", "CR401.power", 30.0, "ASSUMED (D-010)"),
          ("P8", "Dryer agitator and vacuum pump", "p8", "D401.power", 12.0, "ASSUMED (D-010)"),
          ("P9", "C-401 pumps", "p9", "C401.power", 10.0, "ASSUMED (D-010)")]
    for eid, title, port, to, kw, src in pw:
        energies.append(energy(eid, title, f"POWER.{port}", to, kw, "assumed", src))
    return steps, streams, energies


def main():
    steps, streams, energies = build()
    # blocks: ports derived from the streams that cross a block boundary
    node_block = {s["id"]: s["block"] for s in steps}
    block_ports: dict[str, list] = {b[0]: [] for b in BLOCKS}
    for s in streams + energies:
        f_node, f_port = s["from"].split(".")
        t_node, t_port = s["to"].split(".")
        fb, tb = node_block.get(f_node), node_block.get(t_node)
        kind = "energy" if s.get("kind") == "energy" else None
        if fb and fb != tb:
            bp = f"{s['id'].lower()}"
            block_ports[fb].append({"id": bp, "direction": "out", **({"kind": kind} if kind else {})})
            for st in steps:
                if st["id"] == f_node:
                    for p in st["ports"]:
                        if p["id"] == f_port:
                            p["delegates"] = bp
        if tb and fb != tb:
            bp = f"{s['id'].lower()}"
            block_ports[tb].append({"id": bp, "direction": "in", **({"kind": kind} if kind else {})})
            for st in steps:
                if st["id"] == t_node:
                    for p in st["ports"]:
                        if p["id"] == t_port:
                            p["delegates"] = bp
    blocks = [{"id": b, "title": t, "class": c, "ports": block_ports[b]} for b, t, c in BLOCKS]

    feeds = [{"id": i, "title": t, "category": c, "ports": [{"id": p, "direction": "out"} for p in ports]} for i, t, c, ports in FEEDS]
    for i, t, u, ports in UTIL_FEEDS:
        feeds.append({"id": i, "title": t, "category": "utility", "utility": u,
                      "ports": [{"id": p, "direction": "out", "kind": "energy"} for p in ports]})
    products = [{"id": i, "title": t, "category": c, "ports": [{"id": p, "direction": "in"} for p in ports]} for i, t, c, ports in PRODUCTS]
    for i, t, u, ports in UTIL_PRODUCTS:
        products.append({"id": i, "title": t, "category": "utility", "utility": u,
                         "ports": [{"id": p, "direction": "in", "kind": "energy"} for p in ports]})

    doc = {
        "schema": "cheme/process/v1", "kind": "flowsheet",
        "title": "Tris base by the Henry condensation of nitromethane and paraformaldehyde in methanol and Raney-nickel hydrogenation (2000 t/a)",
        "units": {"pressure": "kPa(a)", "temperature": "K", "flow": "kg/h", "duty": "kW", "enthalpy": "kJ/kmol"},
        "cases": [{"id": "design", "description": "Design case: 2000 t/a of dried tris, year averages of the batch recipe in 7920 h (D-002, D-003)", "default": True}],
        "tolerance": {"abs": 0.05, "rel": 0.002},
        "tears": [
            {"stream": "S25", "initial": {"flow": 2500.0, "unit": "kg/h", "basis": "mass_fraction", "composition": {"MEOH": 0.995, "H2O": 0.005}}},
            {"stream": "S30", "initial": {"flow": 112.0, "unit": "kg/h", "basis": "mass_fraction", "composition": {"H2O": 0.6, "TRIS": 0.3, "MEOH": 0.1}}},
            {"stream": "S43", "initial": {"flow": 1200.0, "unit": "kg/h", "basis": "mass_fraction", "composition": {"MEOH": 0.99, "H2O": 0.01}}},
            {"stream": "S45", "initial": {"flow": 1000.0, "unit": "kg/h", "basis": "mass_fraction", "composition": {"H2O": 0.68, "TRIS": 0.29, "MEOH": 0.03}}},
        ],
        "convergence": {"method": "wegstein", "max_iterations": 400, "tolerance": {"abs": 1.0e-3, "rel": 1.0e-5}},
        "specs": [
            {"id": "CAP", "vary": {"stream": "S6", "initial": 145.0, "low": 20.0, "high": 600.0, "with": {"S1": 3.262, "S14": 0.1100}},
             "target": {"stream": "S40", "quantity": "annual", "value": 2000.0, "unit": "t", "hours": 7920},
             "provenance": "assumed",
             "source": "D-002: 2000 t/a of dried tris (US Gulf Coast base case of the issue's brief), S40 about 99.7 wt% tris; formalin 50 wt% at 3.30 mol of formaldehyde per mol of nitromethane after the evaporator's loss (3.262 kg per kg of nitromethane, D-004); the hydrogen follows the nitromethane at what the batch draws (0.1100 kg per kg: 0.8 % above the 0.1091 the batch draws, cheme process reactors; the surplus leaves by the vent V201, D-006)"},
            {"id": "NI", "vary": {"stream": "S10", "initial": 17.0, "low": 0.0, "high": 100.0},
             "target": {"stream": "S12", "component": "NI", "quantity": "ratio", "value": 0.0494, "basis": "mass", "per": {"stream": "S7", "component": "TNM"}},
             "provenance": "assumed",
             "source": "Raney nickel 4.9 wt% of the nitro compound in the charge (CN113200877A Example 1: 10.2 g on 1.392 mol x 151.1 g = 210 g; EP 0003460 / US 4 233 245: 5 wt%): one charge per batch fed and discharged in the flowsheet, the re-use about 50 times outside it (D-006)"},
            {"id": "MEOH1", "vary": {"node": "SP301", "port": "a", "initial": 0.1, "low": 0.0, "high": 0.5},
             "target": {"stream": "S4", "component": "MEOH", "quantity": "ratio", "value": 1.0, "basis": "mass", "per": {"stream": "S2", "component": "CH2O"}},
             "provenance": "assumed",
             "source": "1.0 kg of methanol per kg of formaldehyde in the Henry charge (CN113200877A Example 1: 153 g of methanol on 149.6 g of paraformaldehyde) (D-004)"},
            {"id": "MEOH2", "vary": {"node": "SP301", "port": "b", "initial": 0.2, "low": 0.0, "high": 0.9},
             "target": {"stream": "S12", "component": "MEOH", "quantity": "ratio", "value": 3.5, "basis": "mass", "per": {"stream": "S7", "component": "TNM"}},
             "provenance": "assumed",
             "source": "diluent methanol of the hydrogenation 3.5 kg per kg of the nitro compound (CN113200877A Example 1: 750 g on 210 g, 3.6 kg/kg, besides the condensate's own 153 g); the recovered methanol beyond the two uses leaves as a co-product (the methanol the excess formaldehyde makes, D-004)"},
            {"id": "WATER", "vary": {"stream": "S32", "initial": 30.0, "low": 0.0, "high": 3000.0},
             "target": {"stream": "S34", "component": "H2O", "quantity": "ratio", "value": 1.3, "basis": "mass", "per": {"stream": "S34", "component": "TRIS"}},
             "provenance": "assumed",
             "source": "1.3 kg of water per kg of tris in the dissolver at 308 K: 77 wt% of the 35 C solubility in water (0.88 kg/kg, Schindler et al. 1968) with the cakes' methanol, so that the solution stays below saturation (D-008)"},
            {"id": "ANTI", "vary": {"node": "SP402", "port": "b", "initial": 0.1, "low": 0.0, "high": 0.9},
             "target": {"stream": "S35", "component": "MEOH", "quantity": "ratio", "value": 1.5, "basis": "mass", "per": {"stream": "S34", "component": "H2O"}},
             "provenance": "assumed",
             "source": "1.5 kg of methanol added per kg of water of the solution: the solute-free methanol fraction of CR401's liquor about 0.6 (D-008); the rest of the recovered methanol goes to the hydrogenator's diluent (no make-up to the refining)"},
        ],
        "feeds": feeds, "products": products, "blocks": blocks, "steps": steps, "streams": streams + energies,
        "layout": {"bfd": {}, "pfd": {}},
    }
    import os
    if os.environ.get("NOSPEC"):
        doc["specs"] = []
        fixed = {"S6": 145.0, "S1": 473.0, "S14": 15.95, "S32": 30.0}
        for st in doc["streams"]:
            if st["id"] in fixed:
                st["state"]["design"]["flow"] = {"value": fixed[st["id"]], "provenance": "assumed", "source": "debug"}
        for stp in doc["steps"]:
            if stp["id"] == "SP402":
                stp["split"] = {"a": 0.9}
        # debug: break the loops named in FIX by giving their tear streams as assumed values
        fixes = {t["stream"]: t["initial"] for t in doc["tears"]}
        for sid in os.environ.get("FIX", "").split(","):
            if sid and sid in fixes:
                ini = fixes[sid]
                doc["tears"] = [t for t in doc["tears"] if t["stream"] != sid]
                for st in doc["streams"]:
                    if st["id"] == sid:
                        d = st["state"]["design"]
                        d["flow"] = {"value": ini["flow"], "provenance": "assumed", "source": "debug"}
                        d["composition"] = {"basis": ini["basis"], "values": ini["composition"], "provenance": "assumed", "source": "debug"}
    text = yaml.safe_dump(doc, sort_keys=False, width=200, default_flow_style=None, allow_unicode=True)
    OUT.write_text(HEADER + text, encoding="utf-8")
    print("wrote", OUT, len(steps), "steps", len(streams), "streams", len(energies), "energy streams")


if __name__ == "__main__":
    sys.exit(main())
