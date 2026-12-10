"""Scaffold of process/flowsheet.yaml for tris-hydrochloride-1 (run once with `cheme run scripts/make_flowsheet.py`).

Topology, models and the given/assumed values are written from the tables below; the calculated
values (flows, compositions, duties) are written afterwards by `cheme process propagate --fill`.
After that run the YAML file is the source: edit it directly (this script would overwrite the
calculated values). Decisions: DESIGN.md.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "process" / "flowsheet.yaml"

HEADER = """\
# The flowsheet: the source of the BFD and PFD (`cheme process build` writes process/*.xml;
# never edit those). Schema cheme/process/v1 (`cheme schema process-flowsheet`).
#
# Tris hydrochloride (tromethamine hydrochloride) from purchased tris base (tris-1) and 33 wt%
# hydrochloric acid: neutralisation in water, drowning-out crystallisation with ethanol, a
# centrifuge, vacuum drying and ethanol recovery with recycle and purge; a batch plant on a
# dedicated train (DESIGN.md D-001, D-002; library ADR 0035). The flows are the year averages of the
# batch recipe (process/recipe.yaml). Where the values come from:
# - feeds, ratios, temperatures: the design basis and D-002 to D-008, ASSUMED where no open source
#   was found (no patent or paper describes the salt step, D-001);
# - R101: a conversion step on the acid (heat from the NBS SRM 724 value, D-005); CR101: core's
#   crystalliser on an imposed yield (the solubility of the salt in water-ethanol is not in the open
#   literature read, L-2); F101: a filter; D101: core's dryer; C101: a component separator; mixers
#   and splitters; all calculated by `cheme process propagate --fill` with the recycles converged
#   at their tears and the feeds set by the design specifications (core ADRs 0060, 0070);
# - the column's duties are hand arithmetic from the stream table (scripts/duties.py, D-007), given
#   as ASSUMED.
"""

FEEDS = [
    ("TRISF", "Tris base crystals (tris-1)", "raw_material", ["out"]),
    ("HCLF", "Hydrochloric acid 33 wt% (hydrogen-chloride-1)", "raw_material", ["out"]),
    ("ETOHF", "Ethanol make-up (ethanol-1)", "raw_material", ["out"]),
]
UTIL_FEEDS = [
    ("POWER", "Electric power", {"kind": "electricity"}, ["p1", "p2", "p3", "p4", "p5"]),
    ("LPS", "LP steam 350 kPa(a)", {"kind": "steam", "level": "LP",
        "pressure": {"value": 350, "provenance": "assumed", "source": "design basis (D-007)"},
        "supply_temperature": {"value": 412.0, "provenance": "given", "source": "saturation at 350 kPa(a), IAPWS-IF97"},
        "min_approach": {"value": 10, "provenance": "assumed", "source": "D-007"}}, ["e101", "d101", "c101"]),
]
PRODUCTS = [
    ("PROD", "Tris hydrochloride, dried crystals to packing", "product", ["in"]),
    ("WW", "Aqueous purge to wastewater treatment", "wastewater", ["in"]),
]
UTIL_PRODUCTS = [
    ("CW", "Cooling water return", {"kind": "cooling_water",
        "supply_temperature": {"value": 298.15, "provenance": "assumed", "source": "design basis (D-007)"},
        "return_temperature": {"value": 308.15, "provenance": "assumed", "source": "design basis (D-007)"},
        "min_approach": {"value": 5, "provenance": "assumed", "source": "D-007"}}, ["r101", "e101", "d101", "c101"]),
    ("BRINE", "Brine return (refrigeration at 263 K)", {"kind": "refrigerant",
        "supply_temperature": {"value": 263.15, "provenance": "assumed", "source": "design basis (D-007)"},
        "return_temperature": {"value": 268.15, "provenance": "assumed", "source": "design basis (D-007)"},
        "min_approach": {"value": 5, "provenance": "assumed", "source": "D-007"}}, ["cr101"]),
]
BLOCKS = [
    ("SALT", "Salt formation", "ReactingChemicals"),
    ("CRYST", "Crystallisation, centrifuge and drying", "Crystallizing"),
    ("RECOV", "Ethanol recovery", "SeparatingByThermalProcess"),
]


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


def stream(sid, title, frm, to, T=None, Pr=101.325, comp=None, flow=None, tsrc="design basis"):
    d = {}
    if Pr is not None:
        d["pressure"] = {"value": Pr, "provenance": "assumed", "source": "design basis"}
    if T is not None:
        d["temperature"] = {"value": T, "provenance": "assumed", "source": tsrc}
    if comp:
        basis, vals, prov, src = comp
        d["composition"] = {"basis": basis, "values": vals, "provenance": prov, "source": src}
    if flow:
        v, prov, src = flow
        d["flow"] = {"value": v, "provenance": prov, "source": src}
    return {"id": sid, "title": title, "from": frm, "to": to, "template": "all", "state": {"design": d}}


def energy(eid, title, frm, to, duty=0.0, prov="assumed", src="ASSUMED placeholder, set by scripts/duties.py", model=False):
    e = {"id": eid, "title": title, "kind": "energy", "from": frm, "to": to}
    if not model:
        e["state"] = {"design": {"duty": {"value": duty, "provenance": prov, "source": src}}}
    return e


def build():
    steps, streams, E = [], [], []
    steps.append(step("M101", "SALT", "Dissolver feed: tris crystals, acid and the recycled bottoms", "Mixing", None,
                      [P("tris"), P("acid"), P("rec"), P("out", "out")]))
    steps.append(step("R101", "SALT", "Neutralisation to the 1:1 salt at about 313 K (R-101, pH end point 4 to 5)", "ReactingChemicals", {
        "reactions": ["NEUT"], "reactor": "conversion", "energy_port": "q"},
        [P("in"), P("out", "out"), P("q", "out", "energy"), P("power", "in", "energy")]))
    steps.append(step("E101", "SALT", "Vacuum evaporation of the acid's water (E-101, condensate to wastewater)", "Distilling", {
        "recovery": {"outlets": {"vap": {"H2O": 0.22}}, "provenance": "assumed",
                     "source": ("D-004: 22 % of the solution's water evaporated at about 50 to 60 C under vacuum so that the crystalliser's feed holds 1.2 kg of "
                                "water per kg of salt, the water the 33 wt% acid brings in (0.61 kg per kg of base) leaving here; the tris salt and the ethanol are non-volatile in it (ASSUMED)")}},
        [P("in"), P("vap", "out"), P("out", "out"), P("qs", "in", "energy"), P("qc", "out", "energy"), P("power", "in", "energy")]))
    steps.append(step("M102", "CRYST", "Antisolvent: recovered ethanol and make-up", "Mixing", None, [P("rec"), P("mu"), P("out", "out")]))
    steps.append(step("CR101", "CRYST", "Drowning-out crystallisation with ethanol, cooled to 278 K (CR-101)", "Crystallizing", {
        "crystallizer": {
            "solute": "TRISHCL", "solvent": "H2O", "crystal": "TRISHCL_S", "basis": "yield", "temperature": 278.15,
            "yield": {"value": 0.80, "provenance": "assumed",
                      "source": ("ASSUMED 80 % of the dissolved salt per pass (D-004, L-2): no open solubility of tris hydrochloride in water-ethanol "
                                 "was found (water: 561 g/L at 20 C, Merck via PubChem as given in the dossier of issue #1404, 0.667 g/mL on a "
                                 "supplier's product page, both about 1.5 kg of salt per kg of water; no ethanol data); the unrecovered 20 % goes back "
                                 "with the recycled bottoms")},
            "energy": {"heat_capacity": 2.9, "heat_of_crystallization": -90.0, "provenance": "assumed",
                       "source": "aqueous-ethanolic solution 2.9 kJ/(kg K) (ASSUMED); heat of crystallisation ASSUMED -90 kJ/kg (the salt's heat of solution is not in the sources read)"},
            "spectators": ["ETOH", "HCL", "TRIS"],
            "outlets": {"slurry": "out"}},
        "energy_port": "q"}, [P("in"), P("anti"), P("out", "out"), P("q", "out", "energy"), P("power", "in", "energy")]))
    steps.append(step("F101", "CRYST", "Centrifuge with an ethanol wash", "Filtering", {
        "solid_separation": {"solid_recovery": 0.995, "cake_liquid": {"value": 0.15, "basis": "per_kg_solid"},
                             "outlets": {"cake": "cake", "filtrate": "filtrate"}, "provenance": "assumed",
                             "source": "a peeler centrifuge, 99.5 % of the crystals, 0.15 kg of liquor per kg of cake after the wash (ASSUMED, D-004)"}},
        [P("in"), P("cake", "out"), P("filtrate", "out")]))
    steps.append(step("D101", "CRYST", "Vacuum drying at 323 K, under nitrogen (D-101)", "Drying", {
        "dryer": {"volatiles": ["ETOH", "H2O"],
                  "residual_moisture": {"value": 0.003, "basis": "mass_fraction", "provenance": "assumed",
                                        "source": "0.3 wt% volatiles (a hygroscopic salt: loss on drying of the order of 0.2 % in supplier specifications, ASSUMED); ethanol below ICH Q3C's 5000 ppm class 3 limit (D-004)"},
                  "temperature": 323.15,
                  "energy": {"heat_capacity": 1.5, "latent_heat": {"ETOH": 920.0, "H2O": 2380.0}, "efficiency": 0.7, "port": "steam",
                             "provenance": "assumed",
                             "source": ("wet cake 1.5 kJ/(kg K) (salt 1.2 with 0.15 kg of liquor 2.9, ASSUMED); latent heats near 323 K of ethanol 920 and "
                                        "water 2380 kJ/kg (thermo 0.6.1 package values, library ADR 0037); 70 % efficiency (D-004). The drying stays below 333 K "
                                        "because the salt is hygroscopic and melts at 150 to 152 C (supplier values quoted in the dossier)")},
                  "drying_rate": {"value": 6.0, "provenance": "assumed", "source": "ASSUMED mean rate of an agitated vacuum dryer (D-004)"},
                  "cake_density": {"value": 800, "provenance": "assumed", "source": "ASSUMED bulk density of the ethanol-wet cake (D-004)"},
                  "outlets": {"product": "product", "vapour": "vapour"}}},
        [P("in"), P("product", "out"), P("vapour", "out"), P("steam", "in", "energy"), P("qc", "out", "energy"), P("power", "in", "energy")]))
    steps.append(step("M103", "RECOV", "Liquors to the column (mother liquor and the dryer's condensate)", "Mixing", None, [P("ml"), P("vap"), P("out", "out")]))
    steps.append(step("M104", "RECOV", "Aqueous purges to wastewater", "Mixing", None, [P("evap"), P("purge"), P("out", "out")]))
    steps.append(step("C101", "RECOV", "Ethanol recovery column C-101 (ethanol overhead near the azeotrope, aqueous salt below)", "Distilling", {
        "recovery": {"outlets": {"dist": {"ETOH": 0.99, "H2O": 0.06}}, "provenance": "assumed",
                     "source": ("D-006: 99 % of the ethanol and 6 % of the water to the overhead, a distillate of about 5 wt% water (the ethanol-water azeotrope "
                                "at 95.6 wt% ethanol limits a simple column; a dehydration step is not modelled, L-3), the salt and the free acid non-volatile (ASSUMED)")}},
        [P("in"), P("dist", "out"), P("btm", "out"), P("qs", "in", "energy"), P("qc", "out", "energy"), P("power", "in", "energy")]))
    steps.append(step("SP101", "RECOV", "Bottoms split (back to the dissolver; purge)", "SplittingMaterial", None,
                      [P("in"), P("rec", "out"), P("purge", "out")]))

    streams += [
        stream("S1", "Tris base crystals", "TRISF.out", "M101.tris", T=298.15,
               comp=("mass_fraction", {"TRIS_S": 1.0}, "assumed", "tris base of tris-1 (99.7 wt%, impurities not modelled, D-004)")),
        stream("S2", "Hydrochloric acid 33 wt%", "HCLF.out", "M101.acid", T=298.15,
               comp=("mass_fraction", {"HCL": 0.33, "H2O": 0.67}, "assumed", "the 33 wt% hydrochloric acid of hydrogen-chloride-1 (product:HCLACID)")),
        stream("S4", "Bottoms back to the dissolver", "SP101.rec", "M101.rec", T=305.0, tsrc="cooled in the column's feed exchanger (D-006)"),
        stream("S5", "Dissolver feed", "M101.out", "R101.in", T=298.15, tsrc="mix of streams at 298 K (D-004)"),
        stream("S6", "Salt solution at 313 K", "R101.out", "E101.in", T=313.15, tsrc="the neutralisation's heat warms the solution to about 313 K, held by the jacket (D-005)"),
        stream("S18", "Evaporator condensate (water)", "E101.vap", "M104.evap", T=313.15, tsrc="condensed on cooling water (D-004)"),
        stream("S19", "Concentrated salt solution", "E101.out", "CR101.in", T=313.15, tsrc="the evaporator runs at about 50 to 60 C, the solution held at 313 K (D-004)"),
        stream("S7", "Recovered ethanol", "C101.dist", "M102.rec", T=313.15, tsrc="condensed on cooling water (D-006)"),
        stream("S8", "Ethanol make-up (ethanol-1)", "ETOHF.out", "M102.mu", T=298.15,
               comp=("mass_fraction", {"ETOH": 1.0}, "assumed", "ethanol, taken as pure (D-004)"),
               ),
        stream("S9", "Antisolvent: ethanol", "M102.out", "CR101.anti", T=278.15, tsrc="chilled to the crystalliser's temperature (D-004)"),
        stream("S10", "Slurry at 278 K", "CR101.out", "F101.in", T=278.15, tsrc="D-004"),
        stream("S11", "Wet cake", "F101.cake", "D101.in", T=278.15, tsrc="D-004"),
        stream("S12", "Mother liquor", "F101.filtrate", "M103.ml", T=278.15, tsrc="D-004"),
        stream("S13", "Tris hydrochloride, dried", "D101.product", "PROD.in", T=323.15, tsrc="the dryer's temperature (D-004)"),
        stream("S14", "Dryer vapour (ethanol, water)", "D101.vapour", "M103.vap", T=323.15, tsrc="D-004"),
        stream("S15", "Liquors to C-101", "M103.out", "C101.in", T=300.0, tsrc="condensed vapour with the mother liquor, preheated (D-006)"),
        stream("S16", "Aqueous bottoms", "C101.btm", "SP101.in", T=370.0, tsrc="the column's bottoms near the boiling point of water (D-006)"),
        stream("S17", "Bottoms purge", "SP101.purge", "M104.purge", T=305.0, tsrc="D-006"),
        stream("S20", "Aqueous purges to wastewater treatment", "M104.out", "WW.in", T=310.0, tsrc="D-006"),
    ]
    E += [
        energy("Q1", "Heat of neutralisation to cooling water", "R101.q", "CW.r101", model=True),
        energy("Q7", "E-101 evaporator, LP steam", "LPS.e101", "E101.qs"),
        energy("Q8", "E-101 condenser to cooling water", "E101.qc", "CW.e101"),
        energy("P5", "E-101 vacuum pump", "POWER.p5", "E101.power", 3.0, "assumed", "ASSUMED (D-007)"),
        energy("Q2", "Crystalliser cooled to 278 K on brine", "CR101.q", "BRINE.cr101", model=True),
        energy("Q3", "Dryer D-101, LP steam", "LPS.d101", "D101.steam", model=True),
        energy("Q4", "Dryer condenser to cooling water", "D101.qc", "CW.d101"),
        energy("Q5", "C-101 reboiler, LP steam", "LPS.c101", "C101.qs"),
        energy("Q6", "C-101 condenser to cooling water", "C101.qc", "CW.c101"),
        energy("P1", "R-101 agitator and pumps", "POWER.p1", "R101.power", 8.0, "assumed", "ASSUMED (D-007): about 1 kW per m3 of a 8 m3 vessel"),
        energy("P2", "CR-101 agitator and centrifuge", "POWER.p2", "CR101.power", 12.0, "assumed", "ASSUMED (D-007)"),
        energy("P3", "Dryer agitator and vacuum pump", "POWER.p3", "D101.power", 6.0, "assumed", "ASSUMED (D-007)"),
        energy("P4", "C-101 pumps", "POWER.p4", "C101.power", 4.0, "assumed", "ASSUMED (D-007)"),
    ]
    return steps, streams, E


def main():
    steps, streams, energies = build()
    node_block = {s["id"]: s["block"] for s in steps}
    block_ports = {b[0]: [] for b in BLOCKS}
    for s in streams + energies:
        f_node, f_port = s["from"].split(".")
        t_node, t_port = s["to"].split(".")
        fb, tb = node_block.get(f_node), node_block.get(t_node)
        kind = "energy" if s.get("kind") == "energy" else None
        for side, node, port, blk, other in (("out", f_node, f_port, fb, tb), ("in", t_node, t_port, tb, fb)):
            if blk and blk != other:
                bp = s["id"].lower()
                block_ports[blk].append({"id": bp, "direction": side, **({"kind": kind} if kind else {})})
                for st in steps:
                    if st["id"] == node:
                        for p in st["ports"]:
                            if p["id"] == port:
                                p["delegates"] = bp
    blocks = [{"id": b, "title": t, "class": c, "ports": block_ports[b]} for b, t, c in BLOCKS]
    feeds = [{"id": i, "title": t, "category": c, "ports": [{"id": p, "direction": "out"} for p in ps]} for i, t, c, ps in FEEDS]
    for i, t, u, ps in UTIL_FEEDS:
        feeds.append({"id": i, "title": t, "category": "utility", "utility": u, "ports": [{"id": p, "direction": "out", "kind": "energy"} for p in ps]})
    products = [{"id": i, "title": t, "category": c, "ports": [{"id": p, "direction": "in"} for p in ps]} for i, t, c, ps in PRODUCTS]
    for i, t, u, ps in UTIL_PRODUCTS:
        products.append({"id": i, "title": t, "category": "utility", "utility": u, "ports": [{"id": p, "direction": "in", "kind": "energy"} for p in ps]})
    doc = {
        "schema": "cheme/process/v1", "kind": "flowsheet",
        "title": "Tris hydrochloride from tris base and hydrochloric acid by drowning-out crystallisation with ethanol (500 t/a)",
        "units": {"pressure": "kPa(a)", "temperature": "K", "flow": "kg/h", "duty": "kW", "enthalpy": "kJ/kmol"},
        "cases": [{"id": "design", "description": "Design case: 500 t/a of dried tris hydrochloride, year averages of the batch recipe in 7920 h (D-002, D-003)", "default": True}],
        "tolerance": {"abs": 0.05, "rel": 0.002},
        "tears": [
            {"stream": "S7", "initial": {"flow": 240.0, "unit": "kg/h", "basis": "mass_fraction", "composition": {"ETOH": 0.95, "H2O": 0.05}}},
            {"stream": "S4", "initial": {"flow": 85.0, "unit": "kg/h", "basis": "mass_fraction", "composition": {"H2O": 0.8, "TRISHCL": 0.19, "ETOH": 0.01}}},
        ],
        "convergence": {"method": "wegstein", "max_iterations": 400, "tolerance": {"abs": 1.0e-3, "rel": 1.0e-5}},
        "specs": [
            {"id": "CAP", "vary": {"stream": "S1", "initial": 48.0, "low": 5.0, "high": 300.0, "with": {"S2": 0.9124}},
             "target": {"stream": "S13", "quantity": "annual", "value": 500.0, "unit": "t", "hours": 7920},
             "provenance": "assumed",
             "source": "D-002: 500 t/a of dried tris hydrochloride (the issue's brief, ASSUMED); the acid 0.9124 kg of 33 wt% acid per kg of base: 1.0003 mol of HCl per mol of tris (0.3013 kg of HCl, a 0.03 % excess so that the dosing ends slightly on the acid side of the pH end point), D-004"},
            {"id": "WATER", "vary": {"node": "SP101", "port": "purge", "initial": 0.03, "low": 0.0, "high": 0.5},
             "target": {"stream": "S19", "component": "H2O", "quantity": "ratio", "value": 1.2, "basis": "mass", "per": {"stream": "S19", "component": "TRISHCL"}},
             "provenance": "assumed",
             "source": "1.2 kg of water per kg of salt in the crystalliser's feed (45 wt% salt at 313 K): below the salt's solubility in water at 20 C (561 g/L, Merck via PubChem as given in the dossier; 0.667 g/mL on a supplier page); the bottoms purge is what the water balance (no fresh water, the acid's 0.61 kg per kg of base leaving with the evaporator's condensate and the purge) leaves (D-004)"},
            {"id": "ANTI", "vary": {"stream": "S8", "initial": 15.0, "low": 0.0, "high": 2000.0},
             "target": {"stream": "S9", "component": "ETOH", "quantity": "ratio", "value": 3.0, "basis": "mass", "per": {"stream": "S19", "component": "H2O"}},
             "provenance": "assumed",
             "source": "3 kg of ethanol per kg of water of the solution (about 4 volumes, as the analogous drowning-out of other water-soluble salts, ASSUMED; no open ethanol solubility of the salt, D-004)"},
        ],
        "feeds": feeds, "products": products, "blocks": blocks, "steps": steps, "streams": streams + energies,
        "layout": {"bfd": {}, "pfd": {}},
    }
    if os.environ.get("NOSPEC"):
        doc["specs"] = []
        for st in doc["streams"]:
            if st["id"] == "S1x":
                st["state"]["design"]["flow"] = {"value": 48.0, "provenance": "assumed", "source": "debug"}
            if st["id"] == "S2":
                st["state"]["design"]["flow"] = {"value": 43.8, "provenance": "assumed", "source": "debug"}
    text = yaml.safe_dump(doc, sort_keys=False, width=200, default_flow_style=None, allow_unicode=True)
    OUT.write_text(HEADER + text, encoding="utf-8")
    print("wrote", OUT, len(steps), "steps", len(streams), "streams", len(energies), "energy streams")


if __name__ == "__main__":
    sys.exit(main())
