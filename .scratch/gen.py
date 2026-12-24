import re,textwrap
P='processes/bioethanol-sugarcane-1/process/'
T0='temperature: {value: %s, provenance: %s, source: "%s"}'
def st(id,title,a,b,tpl,**k):
    o=[f'  - id: {id}',f'    title: {json.dumps(title,ensure_ascii=False)}',f'    from: {a}',f'    to: {b}',f'    template: {tpl}']
    body=[]
    for n in ('temperature','pressure'):
        if n in k:
            v,pr,src=k[n]; body.append(f'        {n}: {{value: {v}, provenance: {pr}, source: "{src}"}}')
    if 'flow' in k:
        v,pr,src=k['flow']; body.append(f'        flow: {{value: {v}, basis: mass, provenance: {pr}, source: "{src}"}}')
    if 'comp' in k:
        v,pr,src=k['comp']; body.append(f'        composition: {{basis: mass_fraction, values: {v}, provenance: {pr}, source: "{src}"}}')
    if 'mcomp' in k:
        v,pr,src=k['mcomp']; body.append(f'        composition: {{basis: mass_fraction, values: {v}, provenance: {pr}, source: "{src}"}}')
    if body: o+=['    state:','      design:']+body
    return '\n'.join(o)
def en(id,title,a,b,v=None,src=None,pr='assumed'):
    o=[f'  - id: {id}',f'    title: {json.dumps(title,ensure_ascii=False)}','    kind: energy',f'    from: {a}',f'    to: {b}']
    if v is not None: o+=['    state:','      design:',f'        duty: {{value: {v}, provenance: {pr}, source: "{src}"}}']
    return '\n'.join(o)
import subprocess,json,os
Q=json.load(open('.scratch/bal.json'))['cases']['design']
q=lambda n:Q[n]['duty']
atm=(101.325,'assumed','atmospheric, D-003')
S=[]
A=S.append
W="{H2O: 1.0}"
A(st('S1','Clean cane (chopped stalks)','CANE.out','Z101.cane','cane',temperature=(303.15,'assumed','ambient, D-002'),pressure=atm,
 flow=(500000.0,'given','SRC-2 section 5.2.1: 500 t of cane an hour, 4000 h per harvest (D-002)'),
 comp=("{H2O: 0.70, SUC: 0.1305, HEX: 0.0145, FIB: 0.1296, ASH: 0.0054, NSO: 0.015, SALT: 0.005}",'assumed','D-004: total sugars 14.5 % and moisture 70 %, the middles of the ranges of SRC-4 (12 to 17 %, 68 to 72 %), 90 % of the sugars sucrose (SRC-4); fibre 13.5 % (SRC-2: 135 kg/t), of which 4 % mineral ASSUMED; the remaining 2 % soluble non-sugars, a quarter of them salts ASSUMED')))
A(st('S2','Evaporator condensate to the imbibition','E201.cond','M101.cond','water'))
A(st('S3','Make-up water to the imbibition','WATER.mill','M101.water','water',temperature=(298.15,'assumed','ambient, D-005'),pressure=atm,comp=(W,'given','process water')))
A(st('S4','Imbibition water','M101.out','Z101.water','water'))
A(st('S5','Bagasse (50 wt% moisture)','Z101.bagasse','R601.bagasse','cane'))
A(st('S6','Mixed juice','Z101.juice','M201.juice','cane',temperature=(303.15,'assumed','near ambient, D-005')))
A(st('S7','Lime (as CaO, dosed as milk of lime)','LIME.out','M201.lime','lime',temperature=(298.15,'assumed','ambient, D-006'),pressure=atm,flow=(Q['S7']['flow'],'assumed','scripts/balance.py: 2 kg of CaO per t of mixed juice (SRC-7 Table 9), D-006'),comp=("{CAO: 1.0}",'given','pure CaO counted; the slaking water is not (D-006)')))
A(st('S8','Limed juice','M201.out','T201.in','juice'))
A(st('S9','Filter cake (75 wt% moisture)','T201.cake','CAKE.in','juice'))
A(st('S10','Clarified juice','T201.clear','E201.in','juice',temperature=(378.15,'given','SRC-7 Table 9: heated to 105 C before the clarifier (D-006)')))
A(st('S11','Must (19 wt% sugars)','E201.must','E202.in','juice'))
A(st('S12','Sterilised and cooled must','E202.out','M301.must','juice',temperature=(305.15,'given','SRC-2 section 5.2: heated to 130 C and cooled to 32 C (D-007)')))
A(st('S13','Treated yeast','T301.out','M301.yeast','juice'))
A(st('S14','Fermentor filling (must and yeast)','M301.out','R301.in','juice'))
A(st('S15','Inverted must','R301.out','R302.in','juice'))
A(st('S16','Fermented wine with its CO2','R302.out','V301.in','juice',temperature=(306.15,'assumed','SRC-4: 32 to 35 C (D-008)')))
A(st('S17','Fermentation off-gas','V301.gas','A301.gas','offgas'))
A(st('S18','Fermented wine','V301.wine','S301.in','juice'))
A(st('S19','Water to the CO2 scrubber','WATER.scrub','A301.water','water',temperature=(298.15,'assumed','ambient, D-009'),pressure=atm,flow=(20000.0,'assumed','ASSUMED 20 t/h, giving a liquor of about 4 wt% ethanol (D-009)'),comp=(W,'given','process water')))
A(st('S20','Scrubbed fermentation CO2','A301.vent','VENT.in','offgas',temperature=(305.15,'assumed','D-009'),pressure=atm))
A(st('S21','Scrubber liquor','A301.liq','M401.scrub','juice'))
A(st('S22','Yeast cream','S301.cream','T301.cream','juice'))
A(st('S23','Sulfuric acid to the yeast treatment (as H2SO4)','ACID.out','T301.acid','acid',temperature=(298.15,'assumed','ambient, D-008'),pressure=atm,flow=(Q['S23']['flow'],'assumed','scripts/balance.py: 6.5 g per litre of ethanol (SRC-6 Table 2: 6 to 7 g/L, fed-batch), D-008'),comp=("{H2SO4: 1.0}",'given','pure H2SO4 counted; delivered at about 98 wt%')))
A(st('S24','Dilution water of the yeast cream','WATER.yeast','T301.water','water',temperature=(298.15,'assumed','ambient, D-008'),pressure=atm,comp=(W,'given','process water')))
A(st('S25','Centrifuged wine','S301.wine','M401.wine','juice'))
A(st('S26','Wine to the beer column','M401.out','C401.in','juice',temperature=(366.15,'assumed','ASSUMED: at its bubble point of 366.1 K (printed by scripts/balance.py), preheated by the vinasse (D-010)')))
A(st('S27','Phlegm vapour (40 wt% ethanol)','C401.top','C402.feed','spirit'))
A(st('S28','Beer column bottoms','C401.btm','M402.vin','juice'))
A(st('S29','Hydrous ethanol vapour (93 wt%)','C402.top','D401.in','spirit'))
A(st('S30','Phlegmasse (rectifier bottoms)','C402.btm','M402.phl','spirit'))
A(st('S31','Anhydrous ethanol vapour','D401.prod','E402.in','spirit'))
A(st('S32','Sieve regenerate (72 wt% ethanol)','D401.regen','C402.regen','spirit'))
A(st('S33','Anhydrous ethanol','E402.out','ETOH.in','spirit',temperature=(308.15,'assumed','product cooler outlet, D-010'),pressure=atm))
A(st('S34','Vinasse','M402.out','VIN.in','juice'))
air=Q['S35']
A(st('S35','Combustion air','AIR.out','R601.air','flue',temperature=(298.15,'assumed','ambient, D-011'),pressure=atm,flow=(air['flow'],'assumed','scripts/balance.py: 30 % excess oxygen, ASSUMED, D-011'),comp=("{O2: %s, N2: %s}"%(air['composition']['O2'],air['composition']['N2']),'assumed','scripts/balance.py: dry air of 21 mol% oxygen, the argon as nitrogen, D-011')))
A(st('S36','Furnace gas','R601.out','E601.in','flue'))
A(st('S37','Flue gas to the wet scrubber','E601.out','S601.in','flue'))
A(st('S38','Stack gas','S601.gas','STACK.in','flue',temperature=(343.15,'assumed','after the wet scrubber, D-011'),pressure=atm))
A(st('S39','Boiler ash (dry)','S601.ash','BASH.in','flue'))
A(st('S40','Demineralised make-up water of the steam cycle','WATER.boiler','U601.makeup','water',temperature=(298.15,'assumed','ambient, D-011'),pressure=atm,flow=(Q['S40']['flow'],'assumed','scripts/balance.py: the steam lost, 5 % of the process steam (SRC-2 section 5.2.1), D-011'),comp=(W,'given','demineralised water')))
A(st('S41','Steam lost from the cycle','U601.loss','LOSS.in','water',pressure=atm,flow=(Q['S41']['flow'],'assumed','scripts/balance.py: equal to the make-up S40, D-011'),comp=(W,'given','water vapour')))
B='scripts/balance.py: '
E=[
en('Q0','Heat released by the wet bagasse (LHV)','R601.heat','E601.heat',q('Q0'),B+'7565 kJ/kg of wet bagasse (SRC-3); the evaporation of its moisture is already deducted, the reaction heats of process/reactions.yaml are not (D-011)'),
en('Q1','Live steam 65 bar(a), 500 C (heat above the feed water)','E601.steam','U601.live',q('Q1'),B+'80 % (SRC-1) of the bagasse\'s 7565 kJ/kg LHV (SRC-3), D-011'),
en('Q2','LP steam to the evaporator','U601.evap','E201.steam',q('Q2'),B+'164.2 kg/t at 2.18 MJ/kg (SRC-2 Table 6), D-011'),
en('Q3','MP steam to the must steriliser','U601.ster','E202.steam',q('Q3'),B+'51.2 kg/t at 2.09 MJ/kg (SRC-2 Table 6), D-011'),
en('Q4','LP steam to the beer column','U601.cola','C401.steam',q('Q4'),B+'147.0 kg/t at 2.18 MJ/kg (SRC-2 Table 6), D-011'),
en('Q5','LP steam to the rectifier','U601.colb','C402.steam',q('Q5'),B+'71.9 kg/t at 2.18 MJ/kg (SRC-2 Table 6), D-011'),
en('Q6','MP steam to the dehydration','U601.dehy','D401.steam',q('Q6'),B+"33.4 kg/t at 2.09 MJ/kg, the glycol process of SRC-2 Table 6 taken for the sieve's superheating and regeneration (ASSUMED, D-010)"),
en('Q7','Power to the cane preparation and the mills','U601.pmill','Z101.power',q('Q7'),B+'16 kWh/t (SRC-2), D-011'),
en('Q8','Power to the juice treatment','U601.pjuice','T201.power',q('Q8'),B+"4 of the 12 kWh/t of the ethanol process (SRC-2; split ASSUMED), D-011"),
en('Q9','Power to the yeast centrifuges and fermentation','U601.pferm','S301.power',q('Q9'),B+"4 of the 12 kWh/t (split ASSUMED), D-011"),
en('Q10','Power to the distillation','U601.pdist','C401.power',q('Q10'),B+"1 of the 12 kWh/t (split ASSUMED), D-011"),
en('Q11','Power to the boiler fans and feed pumps','U601.pboil','E601.power',q('Q11'),B+"3 of the 12 kWh/t (split ASSUMED), D-011"),
en('Q12','Surplus electricity to the grid','U601.export','EEXP.in',q('Q12'),B+'generation less the plant\'s own 28 kWh/t, D-011'),
en('Q13','Cooling of the sterilised must','E202.cw','CW.must',q('Q13'),B+'130 to 32 C, less what the juice takes, D-011'),
en('Q14','Heat of fermentation','R302.cw','CW.ferm',q('Q14'),B+'the heats of reaction of FERM and GLYC in process/reactions.yaml, D-008'),
en('Q18','Heat of the sucrose inversion','R301.cw','CW.inv',q('Q18'),B+'the heat of reaction of INV in process/reactions.yaml, D-008'),
en('Q15','Condensers of the columns','C402.cw','CW.cols',q('Q15'),B+'the heat into the columns and the sieve less the product condenser, D-010'),
en('Q16','Product condenser and cooler','E402.cw','CW.prod',q('Q16'),B+'ethanol vapour condensed and cooled to 308 K, D-010'),
en('Q17','Turbine condenser','U601.cw','CW.turb',q('Q17'),B+'exhaust steam at 0.11 bar(a), D-011'),
]
def step(id,block,title,cls,ports,extra='',tag=None):
    o=[f'  - id: {id}',f'    block: {block}',f'    title: {json.dumps(title,ensure_ascii=False)}',f'    class: {cls}']
    if extra: o.append(textwrap.indent(textwrap.dedent(extra).strip('\n'),'    '))
    if tag: o.append(f'    links: [{{target: equipment, ref: {tag}}}]')
    o.append('    ports:')
    for p in ports.split():
        n,d,*r=p.split(':'); f=[f'id: {n}',f"direction: {'in' if d[0]=='i' else 'out'}"]
        if d.endswith('e'): f.append('kind: energy')
        if r: f.append(f'delegates: {r[0]}')
        o.append('      - {'+', '.join(f)+'}')
    return '\n'.join(o)
def rec(d,src): 
    o='recovery:\n  outlets:\n'
    for k,v in d.items(): o+=f'    {k}: {v}\n'
    return o+f'  provenance: assumed\n  source: "{src}"'
ST=[
step('M101','MIL','Imbibition water tank','Mixing','cond:i:cond water:i:water out:o'),
step('Z101','MIL','Cane preparation and mill tandem (six mills, imbibition 30 % on cane)','SeparatingMechanically','cane:i:cane water:i bagasse:o:bagasse juice:o:juice power:ie:power',
 rec({'bagasse':'{SUC: 0.04, HEX: 0.04, NSO: 0.04, SALT: 0.04, FIB: 0.98, ASH: 0.98, H2O: 0.138894}'},"96 % of the sugars to the juice (SRC-4: 95 to 97 %; SRC-7: 96 %), the other solutes alike (ASSUMED), 2 % of the fibre as fines in the juice (ASSUMED), the water's share for bagasse of 50 wt% moisture (SRC-3, SRC-7) (D-005)"),'Z-101'),
step('M201','JUI','Liming tank','Mixing','juice:i:juice lime:i:lime out:o',tag='T-201'),
step('T201','JUI','Juice heater, clarifier and mud filter','SeparatingMechanically','in:i cake:o:cake clear:o power:ie:power1',
 rec({'cake':'{FIB: 1.0, ASH: 1.0, CAO: 1.0, NSO: 0.2, SALT: 0.05, SUC: 0.01, HEX: 0.01, H2O: 0.0322}'},"all insolubles and the lime to the cake, a fifth of the organic non-sugars precipitated and 1 % of the sugars lost (ASSUMED), the water's share for 75 wt% moisture (SRC-7: 70 %); the cake is then inside SRC-2's 30 to 40 kg/t of cane (D-006)"),'T-202'),
step('E201','JUI','Juice evaporator','Evaporating','in:i cond:o:cond must:o steam:ie:steam1',
 rec({'cond':'{H2O: 0.324}'},"the water's share for a must of 19 wt% sugars (SRC-1: 19 wt%; SRC-4: 18 to 22 %) (D-007)"),'E-201'),
step('E202','JUI','Must steriliser and cooler (130 C, then 32 C)','ExchangingThermalEnergy','in:i out:o:must steam:ie:steam2 cw:oe:cw',tag='E-202'),
step('T301','FER','Yeast treatment (dilution 1:1, sulfuric acid to pH 2 to 2.5, 1 to 2 h)','Mixing','cream:i water:i:water acid:i:acid out:o',tag='T-301'),
step('M301','FER','Fermentor filling (fed-batch)','Mixing','must:i:must yeast:i out:o'),
step('R301','FER','Fed-batch fermentors: sucrose inversion','ReactingChemicals','in:i out:o cw:oe:cw3',"reactor: conversion\nreactions: [INV]\nenergy_port: cw",'R-301'),
step('R302','FER','Fed-batch fermentors: fermentation (32 to 35 C, 6 to 10 h)','ReactingChemicals','in:i out:o cw:oe:cw',"reactor: conversion\nreactions: [FERM, GLYC, GROW]\nenergy_port: cw",'R-301'),
step('V301','FER','Off-gas collection of the closed fermentors','SeparatingByPhaseSeparation','in:i gas:o wine:o',
 rec({'gas':'{CO2B: 1.0, ETOH: 0.0205, H2O: 0.00185}'},"all the CO2; the gas saturated with the wine's ethanol and water vapour at 306 K (scripts/balance.py, NRTL), ASSUMED (D-009)"),'V-301'),
step('A301','FER','CO2 scrubber (ethanol recovered to the wine)','Absorbing','gas:i water:i:water2 vent:o:vent liq:o:scrub',
 rec({'vent':'{CO2B: 1.0, ETOH: 0.01, H2O: 0.030}'},"99 % of the ethanol recovered, as bioethanol-1 (its SRC-2); the vent saturated with water at 305 K (scripts/balance.py), ASSUMED (D-009)"),'A-301'),
step('S301','FER','Yeast centrifuges','SeparatingMechanically','in:i cream:o wine:o:wine power:ie:power',
 rec({'cream':'{YST: 0.925, H2O: 0.136, SUC: 0.136, HEX: 0.136, NSO: 0.136, SALT: 0.136, ETOH: 0.136, GLY: 0.136, HAC: 0.136, H2SO4: 0.136}'},"92.5 % of the yeast returned (SRC-4: 90 to 95 %); the liquid's share for a cream of 16 wt% dry yeast, 64 % as wet cells (SRC-4: 60 to 70 %; cells of 25 wt% dry matter ASSUMED) (D-008)"),'S-301'),
step('M401','DIS','Wine and scrubber liquor','Mixing','wine:i:wine scrub:i:scrub out:o'),
step('C401','DIS','Beer column (stripper)','Distilling','in:i top:o btm:o steam:ie:steam1 power:ie:power',
 rec({'top':'{ETOH: 0.995, H2O: 0.1305}'},"99.5 % of the ethanol recovered (SRC-1: 99.5 % in each column); the water's share for a vapour of 40 wt% ethanol, below the equilibrium of the feed (scripts/balance.py) (D-010)"),'C-401'),
step('C402','DIS','Rectifier (hydrous ethanol of 93 wt%)','Distilling','feed:i regen:i top:o btm:o steam:ie:steam2 cw:oe:cw',
 rec({'top':'{ETOH: 0.995, H2O: 0.057}'},"99.5 % of the ethanol recovered (SRC-1); the water's share for hydrous ethanol of 93 wt% (SRC-2: 92.6 to 93.8 %) (D-010)"),'C-402'),
step('D401','DIS','Molecular sieves (vapour phase, two beds)','Adsorbing','in:i prod:o regen:o steam:ie:steam3',
 rec({'prod':'{ETOH: 0.816, H2O: 0.05}'},"95 % of the water adsorbed and a regenerate of about 72 wt% ethanol, as bioethanol-1 (its SRC-2) (D-010)"),'D-401'),
step('E402','DIS','Product condenser and cooler','Cooling','in:i out:o:product cw:oe:cw2',tag='E-402'),
step('M402','DIS','Vinasse tank (beer column bottoms and phlegmasse)','Mixing','vin:i phl:i out:o:vinasse',tag='T-402'),
step('R601','CHP','Bagasse furnace','ReactingChemicals','bagasse:i:bagasse air:i:air out:o heat:oe',"reactor: conversion\nreactions: [CFIB, CNSO, CSUC, CHEX, NOX]\nenergy_port: heat",'B-601'),
step('E601','CHP','Steam generator (65 bar(a), 500 C)','ExchangingThermalEnergy','in:i out:o heat:ie steam:oe power:ie',tag='B-601'),
step('S601','CHP','Wet flue gas scrubber and ash collection','SeparatingByPhaseSeparation','in:i gas:o:gas ash:o:ash',
 rec({'ash':'{ASH: 0.963257, SALT: 1.0}'},"the dust left in the gas is AP-42's 0.7 kg per t of wet bagasse after a wet scrubber (SRC-5), counted as ash; the salts all in the ash (ASSUMED) (D-011)"),'S-601'),
step('U601','CHP','Extraction-condensing steam turbine, generator and steam headers','ProcessStep','makeup:i:makeup loss:o:loss live:ie evap:oe:evap ster:oe:ster cola:oe:cola colb:oe:colb dehy:oe:dehy pmill:oe:pmill pjuice:oe:pjuice pferm:oe:pferm pdist:oe:pdist pboil:oe export:oe:export cw:oe:cw',tag='TG-601'),
]
def block(id,title,cls,ports):
    o=[f'  - id: {id}',f'    title: {json.dumps(title,ensure_ascii=False)}',f'    class: {cls}','    ports:']
    for p in ports.split():
        n,d=p.split(':'); o.append(f"      - {{id: {n}, direction: {'in' if d[0]=='i' else 'out'}"+(', kind: energy' if d.endswith('e') else '')+'}')
    return '\n'.join(o)
BL=[
block('MIL','Cane preparation and milling','SeparatingMechanically','cane:i cond:i water:i bagasse:o juice:o power:ie'),
block('JUI','Juice treatment, concentration and sterilisation','ProcessStep','juice:i lime:i cake:o cond:o must:o steam1:ie steam2:ie power1:ie cw:oe'),
block('FER','Fermentation with yeast recycle, CO2 scrubbing','ReactingChemicals','must:i acid:i water:i water2:i vent:o scrub:o wine:o power:ie cw:oe cw3:oe'),
block('DIS','Distillation and molecular-sieve dehydration','Distilling','wine:i scrub:i product:o vinasse:o steam1:ie steam2:ie steam3:ie power:ie cw:oe cw2:oe'),
block('CHP','Bagasse boiler, steam turbine and generator','ProcessStep','bagasse:i air:i makeup:i gas:o loss:o ash:o evap:oe ster:oe cola:oe colb:oe dehy:oe pmill:oe pjuice:oe pferm:oe pdist:oe export:oe cw:oe'),
]
head='''# The flowsheet: the source of the BFD and PFD (`cheme process build` writes process/*.xml;
# never edit those). Schema cheme/process/v1 (`cheme schema process-flowsheet`).
#
# Anhydrous fuel ethanol from sugarcane juice in an autonomous distillery (DESIGN.md D-001). Where
# the values come from:
# - the cane S1 is given (500 t/h, SRC-2), its composition ASSUMED inside sourced ranges (D-004);
# - the reactor outlets are calculated by cheme from the conversions of process/reactions.yaml, the
#   separators' outlets from their `recovery:` (ASSUMED shares, each chosen for a sourced composition);
# - the imbibition's make-up water and the yeast's dilution water are solved by design specifications;
# - three recycles (evaporator condensate to the mills, yeast cream, sieve regenerate) are converged
#   by cheme at their tears;
# - the lime, the acid, the air and the duties are supplied by scripts/balance.py (balance-output
#   contract), which also solves the same balance on its own as a check (D-012).
# Steam and power are made and used inside the plant: no utility is bought but the cooling. All flows
# are averages over the harvest's 4000 h/a.
schema: cheme/process/v1
kind: flowsheet
title: Anhydrous ethanol from sugarcane juice, autonomous distillery (500 t/h of cane, 132 kt/a)
units:
  pressure: kPa(a)
  temperature: K
  flow: kg/h
  duty: kW
  enthalpy: kJ/kmol
cases:
  - {id: design, description: "Design case: 500 t/h of clean cane during the harvest, all bagasse burnt, the surplus as electricity (D-002)", default: true}
tolerance: {abs: 1.0, rel: 0.005}   # balances: |in - out| <= abs + rel * max(in, out), kg/h

tears:
  - stream: S2
    initial: {flow: 135900, unit: kg/h, basis: mass_fraction, composition: {H2O: 1.0}}
  - stream: S22
    initial: {flow: 75000, unit: kg/h, basis: mass_fraction, composition: {H2O: 0.742, HEX: 0.0033, NSO: 0.0121, SALT: 0.0048, YST: 0.161, ETOH: 0.0683, GLY: 0.0062, HAC: 0.0022, H2SO4: 0.0001}}
  - stream: S32
    initial: {flow: 10200, unit: kg/h, basis: mass_fraction, composition: {ETOH: 0.727, H2O: 0.273}}
convergence: {method: wegstein, max_iterations: 300, tolerance: {abs: 0.001, rel: 1.0e-6}}

specs:
  - id: imbibition
    vary: {stream: S3, initial: 14000}
    target: {stream: S4, quantity: ratio, per: {stream: S1}, basis: mass, value: 0.30}
    provenance: given
    source: "SRC-7 Table 9: imbibition water 30 % on cane (D-005)"
  - id: yeast-dilution
    vary: {stream: S24, initial: 75000}
    target: {stream: S24, quantity: ratio, per: {stream: S22}, basis: mass, value: 1.0}
    provenance: given
    source: "SRC-4: the yeast cream diluted 1:1 with water; taken by mass (ASSUMED) (D-008)"

feeds:
  - {id: CANE, title: Clean chopped sugarcane, category: raw_material, ports: [{id: out, direction: out}]}
  - {id: LIME, title: Lime (as CaO), category: raw_material, ports: [{id: out, direction: out}]}
  - {id: ACID, title: Sulfuric acid (as H2SO4), category: raw_material, ports: [{id: out, direction: out}]}
  - {id: WATER, title: "Process water (imbibition make-up, yeast dilution, CO2 scrubber, boiler make-up)", category: raw_material, ports: [{id: mill, direction: out}, {id: boiler, direction: out}, {id: yeast, direction: out}, {id: scrub, direction: out}]}
  - {id: AIR, title: Combustion air of the bagasse boiler, category: raw_material, ports: [{id: out, direction: out}]}
products:
  - {id: ETOH, title: Anhydrous ethanol to storage (undenatured), category: product, ports: [{id: in, direction: in}]}
  - {id: VIN, title: Vinasse to the cane fields (fertirrigation), category: wastewater, ports: [{id: in, direction: in}]}
  - {id: CAKE, title: Filter cake to the cane fields, category: solid_waste, ports: [{id: in, direction: in}]}
  - {id: BASH, title: Boiler ash to the cane fields, category: solid_waste, ports: [{id: in, direction: in}]}
  - {id: VENT, title: Scrubbed fermentation CO2 to atmosphere, category: emission, ports: [{id: in, direction: in}]}
  - {id: STACK, title: Bagasse boiler stack, category: emission, ports: [{id: in, direction: in}]}
  - {id: LOSS, title: Steam lost from the steam cycle to atmosphere, category: emission, ports: [{id: in, direction: in}]}
  - id: EEXP
    title: Surplus electricity to the grid (generation less the plant's own use)
    category: utility
    utility: {kind: electricity}
    ports: [{id: in, direction: in, kind: energy}]
  - id: CW
    title: Cooling water return
    category: utility
    utility:
      kind: cooling_water
      supply_temperature: {value: 298.15, provenance: assumed, source: "design basis, D-011"}
      return_temperature: {value: 308.15, provenance: assumed, source: "design basis, D-011"}
      min_approach: {value: 5, provenance: assumed, source: D-011}
    ports: [{id: must, direction: in, kind: energy}, {id: ferm, direction: in, kind: energy}, {id: inv, direction: in, kind: energy}, {id: cols, direction: in, kind: energy}, {id: prod, direction: in, kind: energy}, {id: turb, direction: in, kind: energy}]

blocks:
'''
open(P+'flowsheet.yaml','w').write(head+'\n'.join(BL)+'\n\nsteps:\n'+'\n'.join(ST)+'\n\nstreams:\n'+'\n'.join(S+E)+'\n\nlayout: {bfd: {}, pfd: {}}\n')
