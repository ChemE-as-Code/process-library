import os,re
R=os.environ['R']
p=R+'/.scratch/gen.py'; s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
rep("B='scripts/balance.py: '\n","""A(st('S40','Demineralised make-up water of the steam cycle','WATER.boiler','U601.makeup','water',temperature=(298.15,'assumed','ambient, D-011'),pressure=atm,flow=(Q['S40']['flow'],'assumed','scripts/balance.py: the steam lost, 5 % of the process steam (SRC-2 section 5.2.1), D-011'),comp=(W,'given','demineralised water')))
A(st('S41','Steam lost from the cycle','U601.loss','LOSS.in','water',pressure=atm))
B='scripts/balance.py: '
""")
rep("'ProcessStep','live:ie evap","'ProcessStep','makeup:i:makeup loss:o:loss live:ie evap")
rep("'ProcessStep','bagasse:i air:i gas:o","'ProcessStep','bagasse:i air:i makeup:i gas:o loss:o")
rep('CO2 scrubber)", category: raw_material, ports: [{id: mill, direction: out},','CO2 scrubber, boiler make-up)", category: raw_material, ports: [{id: mill, direction: out}, {id: boiler, direction: out},')
rep("  - id: EEXP\n","  - {id: LOSS, title: Steam lost from the steam cycle to atmosphere, category: emission, ports: [{id: in, direction: in}]}\n  - id: EEXP\n")
open(p,'w').write(s)
p='scripts/balance.py'; s=open(p).read()
rep('    print("duties, kW: "','    streams["S40"] = {"flow": round(c["loss"], 1)}\n    print("duties, kW: "')
open(p,'w').write(s)
p='lca/lca.yaml'; s=open(p).read()
a=s.index("# Not in the flowsheet's balance:"); b=s.index("# Trace gases of the bagasse"); s=s[:a]+s[b:]
rep('"flowsheet streams S3, S19 and S24: imbibition make-up, CO2 scrubber, yeast dilution (D-005, D-008, D-009)"','"flowsheet streams S3, S19, S24 and S40: imbibition make-up, CO2 scrubber, yeast dilution, demineralised make-up of the steam cycle (D-005, D-008, D-009, D-011)"')
rep("the scrubber need process water only (D-013)","the scrubber need process water only, the steam cycle's make-up (9 % of the water) demineralised water (D-013)")
rep('  - {key: product:STACK,','  - {key: product:LOSS, emission: true, source: "stream S41: steam lost from the steam cycle, water vapour only (D-011)"}\n  - {key: product:STACK,')
rep('cane straw','cane straw',0)
rep("scrubbed CO2 and the flue gas\"","scrubbed CO2, the flue gas and the steam losses\"")
rep("  - {id: vinasse-field,",'  - {id: vinasse-tank, method: storage-tank, equipment: [T-402], exchange: product:VIN, reason: "The vinasse holds 0.1 wt% ethanol; the breathing of its tank is not estimated (D-010)", source: "DESIGN.md D-010"}\n  - {id: vinasse-field,')
rep('isic: "2011"}','isic: "2011", cpc: "34131"}'); rep("# ISIC Rev.4 2011 Manufacture of basic chemicals (the bioethanol family's code)","# ISIC Rev.4 2011 Manufacture of basic chemicals (the bioethanol family's code); CPC 2.1 undenatured ethyl alcohol >= 80 % vol, as ethanol-1 (to verify against UNSD)")
open(p,'w').write(s)
p='lca/mappings.yaml'; s=open(p).read()
s=re.sub(r'  "consumable:boiler-make-up".*\n','',s)
rep("yeast dilution and the CO2 scrubber, linked","yeast dilution and the CO2 scrubber and the demineralised make-up of the steam cycle, linked"); rep("the process water and the boiler make-up to","the process water with the boiler make-up to")
open(p,'w').write(s)
