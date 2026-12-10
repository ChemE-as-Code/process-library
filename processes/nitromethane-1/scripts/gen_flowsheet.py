"""Writes process/flowsheet.yaml of nitromethane-1 from scripts/nm_balance.py (provenance script, DESIGN.md D-006).
Every stream value is the balance script's (provenance assumed, source scripts/nm_balance.py); the reactor,
firebox and absorber outlets can be re-derived with `cheme process propagate` (D-006).
Run: cheme run scripts/gen_flowsheet.py"""
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import nm_balance as nb  # noqa: E402

FL = nb.FLOWS
SRC = "scripts/nm_balance.py"
HAS = lambda sid: sid in FL  # noqa: E731

# ---- feeds / products
feeds = [
 ("HNO3", "Nitric acid 60 wt% (boundary feed; e.g. nitric-acid-1)", "raw_material"),
 ("C3", "Propane, fresh (boundary feed)", "raw_material"),
 ("AIRA", "Air to the NOx absorber", "raw_material"),
 ("AIRF", "Combustion air of the heater", "raw_material"),
]
if HAS("S26"):
    feeds.insert(2, ("PW", "Process water make-up to the NOx absorber", "raw_material"))
if HAS("S60"):
    feeds.append(("AIRO", "Air to the vent oxidiser (light-end combustion)", "raw_material"))
if HAS("S45"):
    feeds.append(("NG", "Natural gas to the heater burners", "raw_material"))
products = [
 ("NM", "Nitromethane to storage (co-product 1)", "product"),
 ("NE", "Nitroethane to storage (co-product 2)", "product"),
 ("NP2", "2-Nitropropane to storage (co-product 3)", "product"),
 ("NP1", "1-Nitropropane to storage (co-product 4)", "product"),
 ("WW", "Aldehyde-bearing wastewater to deep-well disposal", "wastewater"),
 ("VENT", "Oxidiser vent gas to atmosphere (N2, N2O, CO2, residual NO)", "emission"),
 ("STACK", "Heater flue gas to atmosphere", "emission"),
]
assert not HAS("S58"), "surplus concentrator water: add a splitter step"
# steps: id -> (block, title, class, extra)
steps = {
 "M501": ("ACID", "Acid mixer (fresh 60 wt% acid, recovered 45 wt% acid)", "Mixing", {}),
 "C501": ("ACID", "Acid concentrator (azeotrope-breaking distillation, lumped) to 70 wt%", "Distilling", {}),
 "M101": ("FEED", "Propane mixer (fresh propane, recycled propane with inerts)", "Mixing", {}),
 "E101": ("FEED", "Propane heater (fired heater coil, reactor heat recovered)", "ExchangingThermalEnergy", {}),
 "M102": ("FEED", "Acid injection and vaporisation in the hot propane", "Mixing", {}),
 "M103": ("FEED", "Heater burners (natural gas, light ends and air)", "Mixing", {}),
 "H101": ("FEED", "Heater firebox", "ReactingChemicals",
          {"reactions": ["COMB_CH4", "COMB_ACH", "COMB_FA", "COMB_ACET", "COMB_NM", "COMB_NE"], "reactor": "conversion"}),
 "R101": ("RXN", "Nitration reactor (vapour phase, 370 C, free radical)", "ReactingChemicals",
          {"reactions": ["NIT_NM", "NIT_NE", "NIT_2NP", "NIT_1NP", "OX_ACET", "OX_CO2_NO", "OX_CO2_N2O", "OX_CO2_N2"], "reactor": "conversion"}),
 "E201": ("RXN", "Quench cooler and condenser (cooling water)", "Cooling", {}),
 "V201": ("RXN", "Three-phase separator (gas, organic layer, aqueous layer)", "SeparatingByPhaseSeparation", {}),
 "S301": ("REC", "Propane recovery (partial condensation at -20 C, oil absorption, lumped)", "SeparatingByThermalProcess", {}),
 "K301": ("REC", "Propane recycle compressor", "Compressing", {}),
 "M401": ("REC", "Absorber inlet (off-gas, compressed air, concentrator water, make-up water)", "Mixing", {}),
 "T401": ("REC", "NOx oxidation and absorption to recovered nitric acid", "ReactingChemicals", {"reactions": ["ABS_NO"], "reactor": "conversion"}),
 "V402": ("REC", "Absorber separator (recovered acid, vent gas)", "SeparatingByPhaseSeparation", {}),
 "M502": ("REC", "Oxidiser inlet (vent gas, surplus light ends, air)", "Mixing", {}),
 "H501": ("REC", "Thermal oxidiser of the vent gas", "ReactingChemicals",
          {"reactions": ["COMB_C3", "COMB_ACH", "COMB_FA", "COMB_ACET", "COMB_NM", "COMB_NE"], "reactor": "conversion"}),
 "C701": ("AQ", "Aqueous stripper (nitroalkanes to the organic layer)", "SeparatingByThermalProcess", {}),
 "M701": ("AQ", "Wastewater mixer", "Mixing", {}),
 "M601": ("ORG", "Organic mixer (organic layer and stripper overhead)", "Mixing", {}),
 "C601": ("ORG", "Light-ends and dehydration column", "Distilling", {}),
 "SP601": ("ORG", "Light-ends splitter (heater, oxidiser)", "SplittingMaterial", {"split": {"heater": round(nb.X_HEATER, 6)}}),
 "C602": ("ORG", "Nitromethane column", "Distilling", {}),
 "C603": ("ORG", "Nitroethane column", "Distilling", {}),
 "C604": ("ORG", "2-Nitropropane / 1-nitropropane column", "Distilling", {}),
}
if not HAS("S45"):
    pass
blocks = {
 "ACID": ("Acid concentration to reactor strength", "Distilling"),
 "FEED": ("Feed preparation: propane heating, acid injection, fired heater", "ReactingChemicals"),
 "RXN": ("Nitration, quench and phase separation", "ReactingChemicals"),
 "REC": ("Propane recycle, NOx recovery and vent oxidation", "ReactingChemicals"),
 "AQ": ("Aqueous stripping and wastewater", "SeparatingByThermalProcess"),
 "ORG": ("Organic work-up and four-product distillation", "Distilling"),
}
# streams: id, title, from, to, template
S = [
 ("S1", "Nitric acid 60 wt%", "HNO3.out", "M501.fresh", "acid"),
 ("S28", "Recovered nitric acid 45 wt% (NOx absorber)", "V402.acid", "M501.rec", "acid"),
 ("S52", "Mixed acid", "M501.out", "C501.in", "acid"),
 ("S53", "Nitric acid 70 wt% to the reactor feed", "C501.bot", "M102.acid", "acid"),
 ("S57", "Concentrator water to the absorber", "C501.top", "M401.cw", "water"),
 ("S2", "Fresh propane", "C3.out", "M101.c3", "propane"),
 ("S4", "Recycled propane with inerts", "K301.out", "M101.c3rec", "recycle"),
 ("S5", "Propane to the heater", "M101.out", "E101.in", "recycle"),
 ("S6", "Hot propane (acid injected into it)", "E101.out", "M102.prop", "recycle"),
 ("S9", "Reactor feed (vapour)", "M102.out", "R101.in", "feed"),
 ("S7", "Reactor effluent", "R101.out", "E201.in", "rxn"),
 ("S8", "Quenched effluent (three phases)", "E201.out", "V201.in", "rxn"),
 ("S20", "Quench gas", "V201.gas", "S301.in", "gas"),
 ("S21", "Organic layer", "V201.oil", "M601.oil", "liquid"),
 ("S22", "Aqueous layer", "V201.aq", "C701.in", "liquid"),
 ("S23", "Recovered propane with inerts", "S301.c3", "K301.in", "recycle"),
 ("S24", "Off-gas (NO, N2O, N2, CO2, propane slip)", "S301.off", "M401.off", "gas"),
 ("S25", "Air to the absorber", "AIRA.out", "M401.air", "air"),
 ("S27", "Absorber inlet", "M401.out", "T401.in", "absin"),
 ("S29", "Absorber outlet (acid and gas)", "T401.out", "V402.in", "absout"),
 ("S50", "Absorber vent gas (after pressure letdown)", "V402.gas", "M502.vent", "ventpre"),
 ("S59", "Surplus light ends to the vent oxidiser", "SP601.ox", "M502.light", "liquid"),
 ("S61", "Oxidiser inlet", "M502.out", "H501.in", "oxin"),
 ("S51", "Oxidiser vent gas", "H501.out", "VENT.in", "vent"),
 ("S30", "Stripper overhead (nitroalkanes, water)", "C701.top", "M601.strip", "liquid"),
 ("S31", "Stripper bottoms (wastewater)", "C701.bot", "M701.aq", "liquid"),
 ("S32", "Combined organics to the light-ends column", "M601.out", "C601.in", "liquid"),
 ("S33", "Light ends", "C601.top", "SP601.in", "liquid"),
 ("S62", "Light ends to the heater firebox as fuel", "SP601.heater", "M103.light", "liquid"),
 ("S34", "Decanter water of the light-ends column", "C601.water", "M701.dec", "liquid"),
 ("S35", "Dry nitroalkanes", "C601.bot", "C602.in", "liquid"),
 ("S36", "Nitromethane product", "C602.top", "NM.in", "liquid"),
 ("S37", "Nitromethane column bottoms", "C602.bot", "C603.in", "liquid"),
 ("S38", "Nitroethane product", "C603.top", "NE.in", "liquid"),
 ("S39", "Nitroethane column bottoms", "C603.bot", "C604.in", "liquid"),
 ("S40", "2-Nitropropane product", "C604.top", "NP2.in", "liquid"),
 ("S41", "1-Nitropropane product", "C604.bot", "NP1.in", "liquid"),
 ("S42", "Wastewater", "M701.out", "WW.in", "liquid"),
 ("S46", "Heater combustion air", "AIRF.out", "M103.air", "air"),
 ("S47", "Burner fuel and air", "M103.out", "H101.in", "burner"),
 ("S48", "Heater flue gas", "H101.out", "STACK.in", "flue_gas"),
]
if HAS("S26"):
    S.append(("S26", "Process water make-up", "PW.out", "M401.pw", "water"))
if HAS("S60"):
    S.append(("S60", "Oxidiser air", "AIRO.out", "M502.air", "air"))
if HAS("S45"):
    S.append(("S45", "Natural gas (as methane)", "NG.out", "M103.ng", "natural_gas"))
E = [  # energy streams: id, title, from, to
 ("Q1", "Fired heater duty to the propane heater", "H101.heat", "E101.fired"),
 ("Q2", "Reactor heat removed, recovered into the propane heating", "R101.heat", "E101.rx"),
 ("Q3", "Quench cooler duty (cooling water)", "E201.cw", "CW.e201"),
 ("Q4", "C-601 condenser", "C601.cw", "CW.c601"),
 ("Q5", "C-601 reboiler (LP steam)", "LPS.c601", "C601.steam"),
 ("Q6", "C-602 condenser", "C602.cw", "CW.c602"),
 ("Q7", "C-602 reboiler (LP steam)", "LPS.c602", "C602.steam"),
 ("Q8", "C-603 condenser", "C603.cw", "CW.c603"),
 ("Q9", "C-603 reboiler (LP steam)", "LPS.c603", "C603.steam"),
 ("Q10", "C-604 condenser", "C604.cw", "CW.c604"),
 ("Q11", "C-604 reboiler (LP steam)", "LPS.c604", "C604.steam"),
 ("Q12", "C-701 stripping steam (LP)", "LPS.c701", "C701.steam"),
 ("Q13", "NOx absorber cooling", "T401.cw", "CW.t401"),
 ("Q14", "K-301 propane recycle compressor", "POWER.k301", "K301.power"),
 ("Q15", "Liquid transfer pumps", "POWER.pumps", "M601.power"),
 ("Q16", "Absorber air compression", "POWER.air", "M401.power"),
 ("Q17", "C-501 acid concentrator reboiler (LP steam)", "LPS.c501", "C501.steam"),
 ("Q18", "C-501 condenser", "C501.cw", "CW.c501"),
 ("Q19", "Propane recovery: refrigeration heat rejected (cold duty plus compressor work)", "S301.cw", "CW.s301"),
 ("Q20", "Propane recovery: refrigeration compressor power", "POWER.refrig", "S301.power"),
 ("Q21", "Propane recovery: lean-oil stripper (LP steam)", "LPS.s301", "S301.steam"),
]
utils = {
 "POWER": ("Electric power", {"kind": "electricity"}, ["k301", "pumps", "air", "refrig"], "out"),
 "LPS": ("LP steam 450 kPa(a)", {"kind": "steam", "level": "LP", "pressure": {"value": 450, "provenance": "assumed", "source": "D-007"},
          "supply_temperature": {"value": 420.8, "provenance": "assumed", "source": "saturation at 450 kPa(a), D-007"},
          "min_approach": {"value": 10, "provenance": "assumed", "source": "D-007"}}, ["c501", "c601", "c602", "c603", "c604", "c701", "s301"], "out"),
 "CW": ("Cooling water return", {"kind": "cooling_water",
          "supply_temperature": {"value": 298.15, "provenance": "assumed", "source": "D-007"},
          "return_temperature": {"value": 308.15, "provenance": "assumed", "source": "D-007"},
          "min_approach": {"value": 5, "provenance": "assumed", "source": "D-007"}}, ["e201", "c501", "c601", "c602", "c603", "c604", "s301", "t401"], "in"),
}
CALC_DUTY = {"Q13"}   # the absorber's duty is the model's (heat of reaction x extent), written by propagate --fill


def node_block(n):
    return steps[n][0] if n in steps else None


sport = {k: {} for k in steps}
bport = {k: {} for k in blocks}


def add(step_or_node, port, direction, kind, other):
    ob = node_block(other)
    sb = node_block(step_or_node)
    if sb is None:
        return
    d = sport[step_or_node].setdefault(port, {"direction": direction})
    if kind:
        d["kind"] = kind
    if ob != sb:
        bp = f"{step_or_node.lower()}_{port}"
        bport[sb][bp] = {"direction": direction, **({"kind": kind} if kind else {})}
        d["delegates"] = bp


for sid, title, fr, to, tpl in S:
    (fn, fp), (tn, tp) = fr.split("."), to.split(".")
    add(fn, fp, "out", None, tn)
    add(tn, tp, "in", None, fn)
for sid, title, fr, to in E:
    (fn, fp), (tn, tp) = fr.split("."), to.split(".")
    add(fn, fp, "out", "energy", tn)
    add(tn, tp, "in", "energy", fn)

doc = {"schema": "cheme/process/v1", "kind": "flowsheet",
       "title": "Nitromethane and co-products by vapour-phase propane nitration (concept, 625 kg/h nitromethane)",
       "units": {"pressure": "kPa(a)", "temperature": "K", "flow": "kg/h", "duty": "kW", "enthalpy": "kJ/kmol",
                 "enthalpy_reference": {"state": "ideal_gas", "temperature": 298.15}},
       "cases": [{"id": "design", "description": "Design case: 625 kg/h nitromethane with its fixed co-product mix (5 kt/a at 8000 h/a), D-002 to D-007", "default": True}],
       "tolerance": {"abs": 1.0, "rel": 0.005}}
doc["feeds"] = [{"id": i, "title": t, "category": c, "ports": [{"id": "out", "direction": "out"}]} for i, t, c in feeds]
for u, (t, ut, ports, d) in utils.items():
    if u == "CW":
        continue
    doc["feeds"].append({"id": u, "title": t, "category": "utility", "utility": ut,
                         "ports": [{"id": p, "direction": "out", "kind": "energy"} for p in ports]})
doc["products"] = [{"id": i, "title": t, "category": c, "ports": [{"id": "in", "direction": "in"}]} for i, t, c in products]
t, ut, ports, d = utils["CW"]
doc["products"].append({"id": "CW", "title": t, "category": "utility", "utility": ut,
                        "ports": [{"id": p, "direction": "in", "kind": "energy"} for p in ports]})
doc["blocks"] = [{"id": b, "title": t, "class": c,
                  "ports": [{"id": p, **v} for p, v in bport[b].items()]} for b, (t, c) in blocks.items()]
ST = []
for sid, (b, t, c, extra) in steps.items():
    ports = [{"id": p, **v} for p, v in sport[sid].items()]
    ST.append({"id": sid, "block": b, "title": t, "class": c, **extra, "ports": ports})
doc["steps"] = ST
STR = []
for sid, title, fr, to, tpl in S:
    f = FL[sid]
    state = {"pressure": {"value": round(f["pressure"], 1), "provenance": "assumed", "source": f"D-007: {SRC}"},
             "temperature": {"value": round(f["temperature"], 2), "provenance": "assumed", "source": f"D-007: {SRC}"},
             "flow": {"value": round(f["flow"]["value"], 2), "basis": "mass", "provenance": "assumed", "source": f"{SRC}: D-006"},
             "composition": {"basis": "mole_fraction", "values": {k: float(f"{v:.6g}") for k, v in f["composition"]["values"].items()},
                             "provenance": "assumed", "source": f"{SRC}: D-006"}}
    STR.append({"id": sid, "title": title, "from": fr, "to": to, "template": tpl, "state": {"design": state}})
for sid, title, fr, to in E:
    if sid in CALC_DUTY:
        STR.append({"id": sid, "title": title, "kind": "energy", "from": fr, "to": to})
        continue
    STR.append({"id": sid, "title": title, "kind": "energy", "from": fr, "to": to,
                "state": {"design": {"duty": {"value": round(FL[sid]["duty"], 1), "provenance": "assumed", "source": f"{SRC}: D-007"}}}})
doc["streams"] = STR
doc["layout"] = {"bfd": {}, "pfd": {}}
header = """# The flowsheet: the source of the BFD and PFD (`cheme process build` writes process/*.xml; never edit those).
# Generated by scripts/gen_flowsheet.py from scripts/nm_balance.py (DESIGN.md D-006); edit the script, not this file,
# unless a value is changed on purpose (then say so in DESIGN.md). Schema cheme/process/v1.
"""
Path(__file__).resolve().parent.parent.joinpath("process", "flowsheet.yaml").write_bytes(
    (header + yaml.safe_dump(doc, sort_keys=False, width=200)).encode("utf-8"))
print("wrote process/flowsheet.yaml", len(STR), "streams")
