import re
def sub(p, pairs):
    s=open(p,encoding='utf-8').read()
    for a,b in pairs:
        assert s.count(a)==1,(p,s.count(a),a[:70]); s=s.replace(a,b)
    open(p,'w',encoding='utf-8').write(s)
for f in ('1-action-item','2-engineering-hold','3-technical-query','4-design-change'):
    sub(f'.github/ISSUE_TEMPLATE/{f}.yml',[('        - "asu-1"\n','        - "asu-1"\n        - "bioethanol-sugarcane-1"\n')])
TITLE="Anhydrous ethanol from sugarcane juice in an autonomous distillery: milling, clarification, fed-batch fermentation with yeast recycle, two columns and molecular sieves, bagasse boiler with surplus electricity (500 t/h of cane, 132 400 t/a)"
s=open('REFERENCE.md',encoding='utf-8').read().split('\n')
i=next(k for k,l in enumerate(s) if l.startswith('| [`bioethanol-1`]'))
s.insert(i+1,f'| [`bioethanol-sugarcane-1`](processes/bioethanol-sugarcane-1/) | {TITLE} | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |')
open('REFERENCE.md','w',encoding='utf-8').write('\n'.join(s))
sub('docs/coverage.md',[('| 1 | bioethanol-1 (T2) |','| 1 | bioethanol-1 (T2), bioethanol-sugarcane-1 (T2) |')])
sub('coverage.yaml',[('variant corn-dry-mill; concept, unreviewed"}]','variant corn-dry-mill; concept, unreviewed"}, {process: bioethanol-sugarcane-1, tier: 2, note: "autonomous sugarcane distillery on open Brazilian plant data: milling with imbibition, liming and clarification, juice evaporation, fed-batch yeast fermentation with cell recycle and acid treatment, beer column and rectifier to 93 wt%, molecular sieves to 99.6 wt%; all bagasse burnt for steam and power, surplus electricity a co-product (energy allocation); 500 t/h of cane, 132 400 t/a; the cane itself is a gap; molasses, annexed mills and lignocellulosic ethanol not covered; variant sugarcane; concept, unreviewed"}]')])
s=open('chemicals/chemicals.yaml',encoding='utf-8').read()
def add(before,block):
    global s
    k=f'  - slug: {before}\n'; assert s.count(k)==1,before
    s=s.replace(k,block+'\n'+k)
add('bauxite','''  - slug: bagasse-ash
    name: Sugarcane bagasse ash
    kind: mixture
    synonyms: [bagasse boiler ash]
    note: "The mineral residue of bagasse burnt in a sugar mill's or distillery's boiler: the fibre's minerals and soil brought in with the cane; spread on the cane fields. Made by processes/bioethanol-sugarcane-1, which counts it dry as one lump; no composition recorded here."
''')
s_=re.findall(r'^  - slug: (\S+)$',s,re.M)
nxt=lambda x:min(q for q in s_ if q>x)
open('.scratch/slugs.txt','w').write('\n'.join(s_))
print({x:nxt(x) for x in ('filter-cake-sugarcane','sugarcane','vinasse','bagasse-ash')}, s_==sorted(s_))
add(nxt('sugarcane'),'''  - slug: sugarcane
    name: Sugarcane
    kind: mixture
    synonyms: [sugar cane, cane stalks, Saccharum]
    note: "Clean cane stalks as crushed, the feedstock of cane sugar and cane ethanol; not cane sugar (`sucrose`). Commonly 68 to 72 % moisture and 12 to 17 % sugars, about 90 % of them sucrose (Basso, Basso and Rocha 2011, InTech, section 3.1), the rest fibre and soluble non-sugars; processes/bioethanol-sugarcane-1 uses 70 % water, 14.5 % sugars, 13.5 % fibre and 2.0 % non-sugars (ASSUMED within these ranges)."
''')
add(nxt('sugarcane-filter-cake'),'''  - slug: sugarcane-filter-cake
    name: Sugarcane filter cake
    kind: mixture
    synonyms: [filter mud, press mud, torta de filtro]
    note: "The filtered mud of cane juice clarification: fibre fines, precipitated non-sugars, lime and some sugar, with about 70 to 75 % water; a fertiliser on the cane fields. Made by processes/bioethanol-sugarcane-1 (37 kg per t of cane); no composition recorded here."
''')
add(nxt('vinasse'),'''  - slug: vinasse
    name: Vinasse (sugarcane)
    kind: mixture
    synonyms: [cane stillage, vinhaca]
    note: "The bottoms of the beer column of a cane-ethanol distillery: water with a few per cent of residual sugars, glycerol, yeast, organic acids and salts, rich in potassium; spread on the cane fields as irrigation water and fertiliser. Made by processes/bioethanol-sugarcane-1; no composition recorded here."
''')
open('chemicals/chemicals.yaml','w',encoding='utf-8').write(s)
sub('lci/mappings.yaml',[('''13.3 % to the hydrogen-rich gas (by mass the gas would carry 4.0 %).
''','''13.3 % to the hydrogen-rich gas (by mass the gas would carry 4.0 %).
  bioethanol-sugarcane-1:
    method: energy
    rule: physical-energy
    reason: >-
      The distillery makes anhydrous ethanol, a fuel, and exports the electricity its bagasse
      leaves over. Exported power is a co-product allocated by energy or exergy and never credited
      (docs/system-model.md section 2, ADR 0042), so energy is the physical relationship (hierarchy
      step 2): the ethanol's LHV from formation enthalpies, the electricity at 3.6 MJ/kWh, as the
      study gives them (processes/bioethanol-sugarcane-1/lca/lca.yaml, DESIGN.md D-013). About
      87.6 % to the ethanol and 12.4 % to the electricity.
'''),('flue gas of bioethanol-1, tris-hydrochloride-1;','flue gas of bioethanol-1, bioethanol-sugarcane-1, tris-hydrochloride-1;')])
# markets
s=open('markets/ethanol.yaml',encoding='utf-8').read()
a='''Fermentation ethanol by feedstock: corn is bioethanol-1 (a corn dry-grind plant); wheat, other
# cereals, sugarcane, sugar beet, molasses, cassava and lignocellulosic ethanol have no Atlas
# process and are gaps.'''
assert a in s
s=s.replace(a,'''Fermentation ethanol by feedstock: corn is bioethanol-1 (a corn dry-grind plant), sugarcane juice
# is bioethanol-sugarcane-1 (an autonomous distillery on juice alone, anhydrous). A share that counts
# juice and molasses together does not fit that process fully: in Brazil it stands in as a marked
# estimate (`proxy:`), in Argentina the route stays a gap. Wheat, other cereals, sugar beet,
# molasses, cassava and lignocellulosic ethanol have no Atlas process and are gaps.''')
gap='''        gap: >-
          Ethanol from sugarcane juice and molasses by fermentation: no Atlas process. Add one to
          cover this route.
'''
assert s.count(gap)==2
s=s.replace(gap,'''        proxy:
          process: bioethanol-sugarcane-1
          reason: >-
            The share counts all ethanol from sugarcane, hydrous and anhydrous, from juice and from
            molasses; bioethanol-sugarcane-1 makes anhydrous ethanol from juice alone and is a modern
            plant with a high power export. Most Brazilian mills ferment juice and molasses mixed
            (Basso, Basso and Rocha 2011, InTech, ch. 5), and the statistic does not split them, so
            the process stands in for the route.
''',1)
s=s.replace(gap,'''        gap: >-
          Ethanol from sugarcane juice and molasses by fermentation: the source does not split the
          two. The Atlas process bioethanol-sugarcane-1 covers juice only, and no source read says
          how much of Argentina's cane ethanol is made from juice.
''',1)
j='''      - technology: sugarcane-juice-fermentation
        gap: "Ethanol from sugarcane juice, sugar and syrup by fermentation: no Atlas process."
'''
assert s.count(j)==2
s=s.replace(j,'''      - process: bioethanol-sugarcane-1
        technology: sugarcane-juice-fermentation
''')
pl='''    planned: >-
      No route of Thailand's ethanol has an Atlas process. The sourced shares are kept; the market
      is exported once a process of one of its routes exists.
'''
assert s.count(pl)==1; s=s.replace(pl,'')
open('markets/ethanol.yaml','w',encoding='utf-8').write(s)
sub('docs/markets.md',[('corn (bioethanol-1) 27 to 99 %, wheat, other cereals, sugarcane, sugar beet, molasses','corn (bioethanol-1) 27 to 99 %, sugarcane juice (bioethanol-sugarcane-1) 16 % in India and 5 % in Thailand, and as a proxy 73 % in Brazil, where the statistic also counts molasses; wheat, other cereals, Argentina\'s sugarcane, sugar beet, molasses'),('| exported; TH planned (no corn) |','| exported |'),('`market:ethanol:<region>` (RER, BR, AR, US, IN; TH)','`market:ethanol:<region>` (RER, BR, AR, US, IN, TH)')])
sub('benchmarks/bioethanol.yaml',[('# Benchmarks of bioethanol: for now fuel ethanol from corn by dry grind. Schema:','# Benchmarks of bioethanol: fuel ethanol from corn by dry grind and from sugarcane juice. Schema:'),
('# The only open source read in this work is the one bioethanol-1','# Corn: the only open source read in that work is the one bioethanol-1'),
('schema: cheme-as-code/benchmarks/v1\n','''#
# Sugarcane: Liu et al. (2023) report distributions over the Brazilian mills registered in
# RenovaBio, a source bioethanol-sugarcane-1 takes no input from. Guerra et al. (2018) is a source of
# that design's bagasse heating value and generator efficiency, so its range of exported power is not
# fully independent. Ethanol at 0.7894 kg/L, as above.
schema: cheme-as-code/benchmarks/v1
'''),
('\ndatasets:\n','''  sugarcane-ethanol-yield:
    title: Anhydrous ethanol per t of clean sugarcane
    unit: kg/t
    references:
      - id: liu-2023-yield
        range: [54.12, 70.28]
        basis: unallocated
        note: "Our arithmetic from the 10th to the 90th percentile of the mills' yield in anhydrous equivalent, 18.110 to 23.520 US gal per t of cane, x 3.785412 L/gal x 0.7894 kg/L (68.6 to 89.0 L/t). The production-weighted average is 20.847 gal/t, 62.3 kg/t."
        conditions: {technology: "sugarcane mills in RenovaBio, juice and molasses, autonomous and annexed", region: BR}
        source: &liu
          citation: "Liu, X., Kwon, H., Wang, M., O'Connor, D. (2023) Life Cycle Greenhouse Gas Emissions of Brazilian Sugar Cane Ethanol Evaluated with the GREET Model Using Data Submitted to RenovaBio. Environmental Science & Technology 57(32), 11814-11822"
          url: https://doi.org/10.1021/acs.est.2c08488
          locator: Table 2
          kind: peer-reviewed
          accessed: "2026-12-24"
  sugarcane-surplus-electricity:
    title: Surplus electricity exported per t of clean sugarcane
    unit: kWh/t
    references:
      - id: guerra-2018-bagasse-only
        range: [56.4, 114.0]
        basis: unallocated
        note: "Our arithmetic from section 5.1 for a distillery that burns bagasse only, boilers of 20 to 100 bar: 144 kWh/t generated in total at 100 bar less the distillery's own 30 kWh/t gives 114; the 100 bar scenario exports 102 % more than the 20 bar one, so that one exports 56.4."
        conditions: {technology: "autonomous distillery, bagasse only, condensing steam cycle, 20 to 100 bar (modelled)", region: BR, year: 2018}
        source:
          citation: "Guerra, J. P., Cardoso, F. H., Nogueira, A., Kulay, L. (2018) Thermodynamic and Environmental Analysis of Scaling up Cogeneration Units Driven by Sugarcane Biomass to Enhance Power Exports. Energies 11(1), 73"
          url: https://doi.org/10.3390/en11010073
          locator: Table 1 and section 5.1
          kind: peer-reviewed
          accessed: "2026-12-24"
      - id: liu-2023-surplus
        range: [0.0, 46.0]
        basis: unallocated
        note: "10th to 90th percentile over the mills, production-weighted average 29.3 kWh/t: many mills have older low-pressure boilers or sell bagasse. The design's 69.5 kWh/t lies above this range (bioethanol-sugarcane-1 DESIGN.md D-011)."
        conditions: {technology: "sugarcane mills in RenovaBio, the industry as it is", region: BR}
        source: *liu

datasets:
''')])
b=open('benchmarks/bioethanol.yaml',encoding='utf-8').read().rstrip('\n')
b+='''
  - process: bioethanol-sugarcane-1
    dataset: anhydrous-ethanol-from-sugarcane-juice-autonomous-distillery-500-t-h-of-cane-132-kt-a
    conditions: {technology: "autonomous distillery on sugarcane juice, fed-batch fermentation, molecular sieves, 65 bar bagasse boiler with an extraction-condensing turbine", basis: concept flowsheet}
    kpis:
      sugarcane-ethanol-yield:
        expression: product:ETOH / feed:CANE
        reference: liu-2023-yield
      sugarcane-surplus-electricity:
        expression: product:EEXP / feed:CANE
        reference: guerra-2018-bagasse-only
'''
open('benchmarks/bioethanol.yaml','w',encoding='utf-8').write(b)
