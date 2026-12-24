import json
d=json.load(open('.scratch/bal.json'))['cases']['design']
S=[ # id,title,from,to,template,basis text,(p src,t src,f src,c src)
("S1","Ambient air","AIRF.out","C101.in","gas","ambient air at 60 % relative humidity (ASSUMED); the rate follows from the burner's need and the dryer purge (D-003)"),
("S2","Compressed air with condensed water","C101.out","V101.in","gas","two intercooled stages and aftercooler to 35 C (ASSUMED, D-003); the water below its dew point is liquid"),
("S3","Compressor condensate","V101.liq","COND.in","gas","water above saturation at 35 C and 600 kPa(a) (D-003)"),
("S4","Saturated compressed air","V101.gas","A101.in","gas","saturated at 35 C and 600 kPa(a) (D-003)"),
("S5","Dryer purge air to atmosphere","A101.purge","PURGE.in","gas","heatless dryer: 1.15 times the ideal pressure ratio of the dried air, with the water taken up (ASSUMED, D-003)"),
("S6","Dry combustion air","A101.dry","R101.air","gas","2.0 % O2 in the burnt gas (US 4,219,533 A, Example); -40 C dew point ASSUMED, inside the 0.01 to 5 g/m3 of US 4,379,131 A (D-003, D-004)"),
("S7","Liquid white phosphorus, 75 C","P4F.out","R101.p4","phosphorus","product rate over the 91 % collected as powder; 75 C and the 5 bar nozzle of US 4,219,533 A, Example (D-002, D-004, D-006)"),
("S8","Burnt gas with phosphorus pentoxide vapour","R101.out","E102.in","gas","complete combustion (US 4,525,329 A: quantitative); 900 C at the outlet (US 4,219,533 A, Example), 1.5 bar (US 4,525,329 A, Example) (D-004, D-005)"),
("S9","Precooled gas, pentoxide still vapour","E102.out","V102.in","gas","precooled to 400 C, the lower end of 650 to 400 C (US 4,219,533 A), pressure ASSUMED (D-005)"),
("S10","Phosphorus pentoxide powder from the chamber","V102.powder","E103.in","oxide","91 % of the phosphorus falls as powder (US 4,219,533 A, Example); 110 C ASSUMED as the off-gas (D-006)"),
("S11","Phosphorus pentoxide powder to packing","E103.out","P2O5P.in","oxide","5000 t/a in 8000 h (ASSUMED, D-002), cooled to 40 C for packing (ASSUMED, D-006)"),
("S12","Tail gas with phosphorus pentoxide fume","V102.gas","T201.gas","gas","the 9 % of the oxide not collected; 110 C, inside 100 to 120 C (US 4,219,533 A) (D-006)"),
("S13","Demineralised water","WATER.out","T201.water","gas","water of hydration, of the 85 wt% acid and of the vent's saturation (D-007)"),
("S14","Scrubber effluent (gas with acid)","T201.out","F201.in","gas","all fume hydrated (US 4,603,039 A: quantitative absorption); adiabatic temperature (D-007)"),
("S15","Phosphoric acid 85 wt%","F201.acid","ACID.in","acid","all P2O5 that is not powder or mist, as 85 wt% H3PO4 (strength ASSUMED, D-007)"),
("S16","Vent gas to atmosphere","F201.vent","VENT.in","gas","water-saturated; acid mist 0.35 kg per t P2O5 (US EPA AP-42 Table 8.9-3, glass fibre mist eliminator) (D-008)"),
]
E=[
("P1","C-101 air compressor power","POWER.c101","C101.power","two stages, isentropic 0.75, motor and gear 0.95 (ASSUMED, D-003); the motor loss goes to ambient"),
("P2","P-201 acid circulation pump power","POWER.p201","T201.power","15 t/h over 30 m, pump 0.60, motor 0.95 (ASSUMED, D-007)"),
("Q1","C-101 intercooler and E-101 aftercooler","C101.cw","CW.c101","work of compression and condensation of water (D-003)"),
("Q2","R-101 chamber walls to cooling water","R101.cw","CW.r101","NIST-JANAF enthalpies of the feeds and of the burnt gas at 900 C (D-005, D-009)"),
("Q3","E-102 gas cooler to cooling water","E102.cw","CW.e102","sensible heat of the gas, 900 to 400 C (D-005)"),
("Q4","V-102 condensation chamber walls to cooling water","V102.cw","CW.v102","heat of condensation of the oxide vapour and cooling to 110 C (D-006)"),
("Q5","E-103 powder cooler to cooling water","E103.cw","CW.e103","powder 110 to 40 C (D-006)"),
]
tpl={"gas":["P4O10","O2","N2","AR","H2O","H3PO4"],"phosphorus":["P4"],"oxide":["P4O10"],"acid":["H3PO4","H2O"]}
o=['''# The flowsheet: the source of the BFD and PFD (`cheme process build` writes process/*.xml;
# never edit those). Schema cheme/process/v1 (`cheme schema process-flowsheet`).
#
# Phosphorus pentoxide powder by burning liquid white phosphorus in dried air and condensing the
# vapour on cooled walls, with a phosphoric acid scrubber on the tail gas (DESIGN.md D-001). Every
# stream value and duty comes from scripts/balance.py (mass, elements and energy closed there;
# checked against this file in CI, ADR 0027 of the library). All of the reaction heat goes to
# cooling water; no steam is raised (D-009).
schema: cheme/process/v1
kind: flowsheet
title: Phosphorus pentoxide by combustion of white phosphorus in dried air (5 kt/a, concept)
units:
  pressure: kPa(a)
  temperature: K
  flow: kg/h
  duty: kW
cases:
- {id: design, description: "Design case: 625 kg/h of phosphorus pentoxide powder (5 kt/a in 8000 h, D-002)", default: true}
tolerance: {abs: 0.01, rel: 0.001}   # balances: |in - out| <= abs + rel * max(in, out), kg/h

feeds:
- {id: P4F, title: "White phosphorus, liquid (boundary feed; the furnace is outside)", category: raw_material, ports: [{id: out, direction: out}]}
- {id: AIRF, title: "Ambient air", category: raw_material, ports: [{id: out, direction: out}]}
- {id: WATER, title: "Demineralised water to the scrubber", category: raw_material, ports: [{id: out, direction: out}]}
- id: POWER
  title: Electric power
  category: utility
  utility: {kind: electricity}
  ports: [{id: c101, direction: out, kind: energy}, {id: p201, direction: out, kind: energy}]
products:
- {id: P2O5P, title: "Phosphorus pentoxide powder to packing", category: product, ports: [{id: in, direction: in}]}
- {id: ACID, title: "Phosphoric acid 85 wt% from the scrubber", category: by_product, ports: [{id: in, direction: in}]}
- {id: VENT, title: "Vent gas to atmosphere", category: emission, ports: [{id: in, direction: in}]}
- {id: PURGE, title: "Dryer purge air to atmosphere", category: emission, ports: [{id: in, direction: in}]}
- {id: COND, title: "Compressor condensate to wastewater treatment", category: wastewater, ports: [{id: in, direction: in}]}
- id: CW
  title: Cooling water return
  category: utility
  utility:
    kind: cooling_water
    supply_temperature: {value: 298.15, provenance: assumed, source: "design basis, D-009"}
    return_temperature: {value: 308.15, provenance: assumed, source: "design basis, D-009"}
    min_approach: {value: 5, provenance: assumed, source: "D-009"}
  ports:''']
for q in ("c101","r101","e102","v102","e103"): o.append(f"  - {{id: {q}, direction: in, kind: energy}}")
def ports(l): return "".join(f"\n  - {{{x}}}" for x in l)
B=[("AIR","Air compression and drying","Compressing",["id: air, direction: in","id: cond, direction: out","id: purge, direction: out","id: dry, direction: out","id: pw, direction: in, kind: energy","id: cw, direction: out, kind: energy"]),
("COM","Phosphorus combustion and gas precooling","ReactingChemicals",["id: p4, direction: in","id: air, direction: in","id: gas, direction: out","id: cw1, direction: out, kind: energy","id: cw2, direction: out, kind: energy"]),
("CON","Condensation of the powder and powder cooling","SeparatingByPhaseSeparation",["id: gas, direction: in","id: powder, direction: out","id: tail, direction: out","id: cw1, direction: out, kind: energy","id: cw2, direction: out, kind: energy"]),
("SCR","Tail-gas scrubbing with phosphoric acid","Absorbing",["id: tail, direction: in","id: water, direction: in","id: acid, direction: out","id: vent, direction: out","id: pw, direction: in, kind: energy"])]
o.append("\nblocks:")
for i,t,c,p in B: o.append(f"- id: {i}\n  title: {t}\n  class: {c}\n  ports:{ports(p)}")
T=[("C101","AIR","Air compressor, two stages, with intercooler and aftercooler E-101","Compressing","C-101","",["id: in, direction: in, delegates: air","id: out, direction: out","id: power, direction: in, kind: energy, delegates: pw","id: cw, direction: out, kind: energy, delegates: cw"]),
("V101","AIR","Condensate knock-out drum","SeparatingByPhaseSeparation","V-101","",["id: in, direction: in","id: liq, direction: out, delegates: cond","id: gas, direction: out"]),
("A101","AIR","Heatless adsorption air dryer","Adsorbing","A-101","",["id: in, direction: in","id: purge, direction: out, delegates: purge","id: dry, direction: out, delegates: dry"]),
("R101","COM","Phosphorus combustion chamber, water-cooled walls","ReactingChemicals","R-101","\n  reactions: [COMB]\n  reactor: conversion",["id: p4, direction: in, delegates: p4","id: air, direction: in, delegates: air","id: out, direction: out","id: cw, direction: out, kind: energy, delegates: cw1"]),
("E102","COM","Gas cooler (oxide stays vapour)","Cooling","E-102","",["id: in, direction: in","id: out, direction: out, delegates: gas","id: cw, direction: out, kind: energy, delegates: cw2"]),
("V102","CON","Condensation chamber, cooled walls, powder knocked off","SeparatingByPhaseSeparation","V-102","",["id: in, direction: in, delegates: gas","id: powder, direction: out","id: gas, direction: out, delegates: tail","id: cw, direction: out, kind: energy, delegates: cw1"]),
("E103","CON","Powder cooling screw to packing","Cooling","E-103","",["id: in, direction: in","id: out, direction: out, delegates: powder","id: cw, direction: out, kind: energy, delegates: cw2"]),
("T201","SCR","Tail-gas scrubber with circulating phosphoric acid (pump P-201)","ReactingChemicals","T-201","\n  reactions: [HYDR]\n  reactor: conversion",["id: gas, direction: in, delegates: tail","id: water, direction: in, delegates: water","id: out, direction: out","id: power, direction: in, kind: energy, delegates: pw"]),
("F201","SCR","Fibre mist eliminator and acid sump","SeparatingByPhaseSeparation","F-201","",["id: in, direction: in","id: acid, direction: out, delegates: acid","id: vent, direction: out, delegates: vent"])]
o.append("\nsteps:")
for i,b,t,c,tag,x,p in T: o.append(f"- id: {i}\n  block: {b}\n  title: {t}\n  class: {c}{x}\n  links: [{{target: equipment, ref: {tag}}}]\n  ports:{ports(p)}")
o.append("\nstreams:")
used={}
for i,t,f,to,tp,src in S:
    v=d[i]; q='provenance: assumed, source: "scripts/balance.py: '+src+'"'
    comp={c:x for c,x in v['composition'].items()}
    vals=", ".join(f"{c}: {x}" for c,x in comp.items())
    o.append(f"- id: {i}\n  title: {t}\n  from: {f}\n  to: {to}\n  template: {tp}\n  state:\n    design:\n      pressure: {{value: {v['pressure']}, {q}}}\n      temperature: {{value: {v['temperature']}, {q}}}\n      flow: {{value: {v['flow']}, basis: mass, {q}}}\n      composition: {{basis: mass_fraction, values: {{{vals}}}, {q}}}")
for i,t,f,to,src in E:
    o.append(f"- id: {i}\n  title: {t}\n  kind: energy\n  from: {f}\n  to: {to}\n  state: {{design: {{duty: {{value: {d[i]['duty']}, provenance: assumed, source: \"scripts/balance.py: {src}\"}}}}}}")
o.append("layout: {bfd: {}, pfd: {}}\n")
open('processes/phosphorus-pentoxide-1/process/flowsheet.yaml','w').write("\n".join(o))
