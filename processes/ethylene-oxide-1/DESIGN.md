# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Case study for issue ChemE-as-Code/process-library#670. Started 2026-12-03 from library commit
1339276 with cheme-as-code 1.13.0 (pyDEXPI 2.1.0). Stage: concept (design basis, balanced
BFD/PFD solved by core, preliminary gate-to-gate LCI). Out of scope at this stage: P&IDs,
layout, HAZOP, datasheets, TEA.

## Source register

| id | source | locator | read status | reuse | used for |
|---|---|---|---|---|---|
| SRC-1 | European Commission JRC (2017) *Best Available Techniques (BAT) Reference Document for the Production of Large Volume Organic Chemicals*, JRC109279, EUR 28882 EN, https://eippcb.jrc.ec.europa.eu/sites/default/files/2019-11/JRC109279_LVOC_Bref.pdf | chapter 7, sections 7.1-7.3.6 (printed pp. 361-377), Tables 7.4 and 7.6 | read in full for 7.1-7.3 in this run | EU Commission reuse policy (Decision 2011/833/EU): reuse with acknowledgement; facts and ranges only, in our own words | route, conditions (200-300 C, 15-25 bar), heats of reaction (105 and 1323 kJ/mol released), selectivity 75-90 % at 8-10 % ethylene conversion (oxygen process), methane diluent and chlorinated moderator, inerts purge 0.1-0.2 vol%, hot carbonate CO2 removal with an atmospheric stripper, non-condensables back to the loop, EO purified by distillation and stored under nitrogen below 10.8 C, consumption (ethylene 700-850 and oxygen 600-1100 kg/t EO ex reactor, Table 7.6), CO2 0.22-0.86 t/t for 90-70 % selectivity (7.3.6.1), glycol residue 3-45 kg/t (7.3.6.2), spent catalyst 0.12-0.8 kg/t (7.3.6.3), CO2 purge before treatment methane 0.03-1.45 and NMVOC 0.07-1.35 kg/t (Table 7.4), EO scrubber outlet 0.1-40 ppm(wt) (7.3.1.4), other than normal operation (7.2.3.1) |
| SRC-2 | US 7 193 094 B2 (Shell Oil Co, 2007): Process and systems for the epoxidation of an olefin, https://patents.google.com/patent/US7193094B2/en | Example 1, reaction conditions 1: feed 28 mole-% ethylene, 7.4 mole-% oxygen, 5.2 mole-% carbon dioxide, 2.9 ppmv ethyl chloride (the remainder nitrogen in the test reactor), inlet pressure 1870 kPa (absolute), GHSV 5000 Nl/(l.h), reaction temperature 257 C; description: oxygen typically 1-15 mole-%, a CO2 concentration above 10 mole-% avoided, methane and ethane named as saturated-hydrocarbon diluents, reaction modifier 0.2e-4 to 10e-4 mole-% (0.2-10 ppmv), inlet pressure 1000-4000 kPa, reaction temperature 180-340 C, the olefin oxide absorbed from the reactor outlet in water | read (Google Patents, first 100 000 characters; Example 1 sentence re-read verbatim); patent, facts only | D-004 (reactor feed and inlet pressure), D-009 |
| SRC-3 | NIOSH Pocket Guide to Chemical Hazards, Ethylene oxide, https://www.cdc.gov/niosh/npg/npgd0275.html | boiling point 51 F, LEL 3.0 %, UEL 100 %, REL Ca TWA < 0.1 ppm and C 5 ppm (10 min/day), OSHA PEL TWA 1 ppm, IDLH Ca (800 ppm), potential occupational carcinogen; incompatible with strong acids, alkalis and oxidizers, chlorides of iron, aluminium and tin, oxides of iron and aluminium, water | read; US government work, facts only | D-009 |
| SRC-4 | processes/ethylene-1, asu-1, ethylene-glycol-1, ethanolamines-1, vinyl-acetate-1 (this library) | ethylene-1's product (stream S505): C2H4 99.95 mol%, ethane the rest; asu-1's GOXP (stream S8): O2 99.7115 mol%, argon the rest; ethylene-glycol-1 is a glycols-only EO/EG plant (D-001 there): its EO is hydrated in place, no EO product; ethanolamines-1 takes high-purity EO as a boundary feed (feed:EOF, 9.79 t/h); vinyl-acetate-1's gas-phase loop as the modelling pattern | library, internal | D-001, D-003, D-011 |
| SRC-5 | The `chemicals` 1.5.2 and `thermo` 0.6.1 packages (core's environment, C. Bell, MIT) | ideal-gas formation enthalpies (ATcT: ethylene 52.56, ethane -83.78, methane -74.534, CO2 -393.474, water -241.822, ethylene oxide -52.68, ethylene glycol -389.42 kJ/mol), S_298 (CRC), Poling et al. cp polynomials, TRCIG ideal-gas heat capacities of ethylene oxide and ethylene glycol (fitted by us, materials header), liquid formation enthalpies (CRC: ethylene oxide -78.0, ethylene glycol -460.0; ATcT water -285.825 kJ/mol), liquid heat capacities (HEOS fits), vapour pressures (ethylene oxide 287 kPa at 313 K, 99.3 kPa at 283 K; water 7.38 kPa at 313 K) | open-source packages queried 2026-12-03; single values with their source (library ADR 0037); the underlying works were not read here | materials, reactions, scripts/balance.py, temperatures |
| SRC-6 | Ullmann's Encyclopedia of Industrial Chemistry, *Ethylene Oxide* (Rebsdat and Mayer); Kirk-Othmer, *Ethylene Oxide*; IARC Monographs volume 100F (ethylene oxide, Group 1) | - | not read (licensed, or not opened in this run) | - | route and hazard leads only; no value used |

Not found open in this run: a licensor heat and material balance, a plant's utility use per
tonne of EO (SRC-1 7.3.4 declines to give energy ranges), the moderator's consumption, the
kinetics of the epoxidation on a modern catalyst, and the flammability limit of the loop gas at
the reactor's conditions. Those values are ASSUMED below.

## D-001 Route and boundary (2026-12-03)

Decision: high-purity ethylene oxide by **direct oxidation of ethylene with pipeline oxygen**
over a promoted silver catalyst moderated by ethyl chloride, in a recycle loop ballasted with
methane: a multitubular fixed-bed reactor cooled by boiling water (steam raised on the shell),
the feed preheated against the effluent; the ethylene oxide absorbed in water and stripped; the
inerts purged to fuel gas; the CO2 removed from a slip stream of the compressed cycle gas by hot
potassium carbonate with an atmospheric regenerator; the stripper overhead condensed, its light
ends recompressed into the loop; the ethylene oxide distilled to high purity and chilled; the
glycol formed in the absorbent bled and concentrated. Boundary: ethylene, oxygen and methane in;
ethylene oxide, inerts purge, CO2 vent, crude glycols and bleed condensate out; MP steam,
electricity and cooling water as utilities; the steam raised in the reactor stays inside.

Reason: SRC-1 7.2.1 names direct oxidation as the principal EO route and the only one in use in
the EU, with oxygen having fully superseded air, and methane the diluent of every responding
site (7.2.2.1). SRC-1 7.2.2 lists "high-purity EO only, with a minimum of unavoidable glycols" as
one of the three EO/EG configurations; this entry takes it because the library's EO consumers
(ethanolamines-1, and ethoxylates or glycol ethers later) need high-purity EO, and the glycols are
covered by ethylene-glycol-1.

The library already makes EO as an intermediate: ethylene-glycol-1 is an integrated
glycols-only EO/EG plant (its D-001) whose aqueous EO goes straight to its hydration reactor; it
exports no EO and has no EO product in its chemistry or flowsheet (SRC-4). A dedicated
high-purity EO entry is still worth it: (1) the purification to high-purity EO, its chilled
storage and its hazards are not in ethylene-glycol-1; (2) consumers of EO as a chemical need a
dataset per kg of EO, which an integrated glycol plant cannot give without allocating its EO
section; (3) ethanolamines-1 has had EO as an Atlas gap. ethylene-glycol-1 is not changed (D-011).

Rejected:
- air-based oxidation: superseded in the EU, lower selectivity (65-75 %, SRC-1 Table 7.6) and a
  purge reactor with higher emissions (SRC-1 7.2.2.1);
- chlorohydrin route: abandoned (chlorine cost, ethylene dichloride and calcium chloride, SRC-1
  7.2.1.1.2);
- nitrogen ballast: SRC-1 7.2.2.1 states that methane allows higher oxygen levels, limits the
  temperature rise better, needs less recirculation energy and lets the purge be used as fuel;
- an integrated EO/EG plant: covered by ethylene-glycol-1 (glycols only); a mixed product entry
  would need an allocation between EO and glycols that this dataset avoids;
- ethylene recovery from the purge (PSA or membranes, SRC-1 7.4.1.2.1): a next-stage option; the
  purge loses 1.5 % of the ethylene fed (D-005).

## D-002 Capacity, product and operating hours (2026-12-03)

Decision: 20.0 t/h of high-purity ethylene oxide at the EO column's condenser, chilled to
storage: 160 kt/a in 8000 h, ASSUMED (the `rate` specification). Product grade: 99.998 wt% EO,
15 ppm(wt) water, as the ASSUMED splits give it; aldehydes, CO2 and the moderator are not
modelled (D-007).

Reason: a normalisation basis for the inventory, inside the range of the European EO plants
SRC-1 Table 7.1 lists (115 to 500 kt/a ex reactor); the inventory per kg does not depend on it in
this linear model. Not a claim about a commercial plant.

## D-003 Feeds and library links (2026-12-03)

Decision:
- ethylene: ethylene-1's polymer grade (99.95 mol% C2H4, ethane the rest), delivered at 2100
  kPa(a) and 298 K (ASSUMED), linked to its dataset (product ETHYLENE);
- oxygen: asu-1's GOX (99.7115 mol% O2, the rest counted as argon), let down to 2100 kPa(a),
  linked to its dataset (product GOXP);
- methane ballast make-up: the site's natural gas taken as pure methane (its ethane, nitrogen and
  sulfur, held below the catalyst's limits, not modelled), linked to the shared natural-gas
  proxy by mass with `atlas: false` (the slug methane's Atlas producer is a fuel gas, as in
  ammonia-1 and bio-ethylene-1);
- the moderator (ethyl chloride) is not a stream: its make-up is an LCA consumable (D-010).

Reason: SRC-1 7.2.2.1: both ethylene and oxygen must be extremely pure; the library makes both
(SRC-4).

## D-004 Reactor: feed, conversion, selectivity, conditions; the specifications (2026-12-03)

Decision:
- reactor feed (S7) **28 mol% ethylene, 7.4 mol% oxygen, 5.2 mol% CO2**, the rest methane
  ballast with the accumulated argon (4.1 mol%), ethane (0.8 mol%) and water (0.4 mol%): the feed
  of SRC-2 Example 1 with methane in place of the test's nitrogen (SRC-1 7.2.2.1). Three design
  specifications (core ADR 0070) hold it: the oxygen feed for 7.4 mol% O2, the methane make-up for
  28 mol% ethylene, and the CO2 slip (D-005) for 5.2 mol% CO2; a fourth sets the fresh ethylene
  for 160 kt/a of EO;
- inlet pressure 1870 kPa(a) (SRC-2 Example 1, inside SRC-1's 15-25 bar), 100 kPa across the
  tubes (ASSUMED); feed preheated to 473 K in E-101 (ASSUMED, the lower end of SRC-1's 200-300 C),
  gas outlet 530 K (SRC-2's 257 C reaction temperature taken as the outlet, ASSUMED);
- per pass **9 % of the ethylene converts, 85 % of it to EO** (ASSUMED inside SRC-1's 8-10 % and
  75-90 % for the oxygen process; the selectivity at the lower end of the 85-90 % that a modern
  high-selectivity catalyst with a chlorinated moderator holds averaged over its life; SRC-2's
  catalyst has a theoretical selectivity at zero oxygen conversion above 89 %, an upper bound,
  not an operating value). In process/reactions.yaml each reaction converts a fixed fraction of
  the inlet ethylene (EOX 0.0765, COMB 0.0135); the EO's own consecutive combustion is lumped into
  the ethylene's selectivity;
- the oxygen consumed per pass is 29.8 % of the oxygen fed, so the effluent keeps 5.25 mol% O2.

Result (propagate): EO formed 458.6 kmol/h, ethylene burnt 80.9 kmol/h; 0.770 kg ethylene and
0.761 kg oxygen per kg of EO, inside SRC-1 Table 7.6 (700-850 and 600-1100 kg/t EO ex reactor);
EO per ethylene fed 82.8 mol% (the selectivity less the purge's and the vent's ethylene and the
EO hydrolysed).

Rejected: a kinetic reactor model (no open rate law for a modern catalyst read in this run,
L-3); a higher selectivity (89-90 %): the BREF's top, reached by fresh catalyst only.

## D-005 Cycle gas: absorber, purge, compressor, CO2 removal (2026-12-03)

Decision (ASSUMED unless a source is named):
- the effluent is cooled to 318 K (E-101/E-102, trim cooler on cooling water) and scrubbed in the
  EO absorber C-101 with 650 t/h of lean absorbent at 308 K (D-006): 0.02 % of the EO stays in
  the gas; the gas leaves saturated with water at 313 K (0.40 mol%, water's vapour pressure 7.4
  kPa at 1700 kPa(a)); 0.05-0.5 % of each dissolved gas goes with the rich absorbent (light
  ends, D-007);
- inerts purge X101: **0.15 % of the cycle gas** (SRC-1 7.2.2.1: about 0.1-0.2 vol%), to the
  site's fuel gas: 0.035 kg/kg EO, 32 wt% ethylene (229 kg/h, 1.5 % of the ethylene fed), 39 wt%
  methane; it carries out the argon (4.1-4.3 mol% in the loop) and the ethane;
- K-101 compresses the cycle gas with the light ends from 1700 to 1970 kPa(a);
- the slip X103 to the CO2 removal A-101 is solved by the `co2` specification: **14.0 % of the
  cycle gas**; the hot potassium carbonate takes 90 % of the slip's CO2 and the regenerator at
  atmospheric pressure releases it (SRC-1 7.2.2.3); co-absorbed hydrocarbons 0.05-0.1 % of the
  slip's (methane 0.65 g/kg, ethylene and ethane 1.10 g/kg EO in the vent, inside SRC-1 Table
  7.4's ranges before treatment); the solution's water exchange with the gas is not modelled.

Result: CO2 vented 0.352 kg/kg EO, inside SRC-1 7.3.6.1's 0.22-0.86 t/t (for 90-70 %
selectivity); 1.2 % of the CO2 leaves with the purge.

Rejected: venting the CO2 through a catalytic oxidiser (SRC-1 7.4.1.3.3) or recovering it for
sale: next-stage options, the base case vents (as SRC-1 7.2.2.3 allows); a caustic wash (SRC-2
names it; the hot carbonate is the regenerable standard in SRC-1).

## D-006 Absorbent loop, glycol formation and bleed (2026-12-03)

Decision (ASSUMED):
- lean absorbent 650 t/h (the `lean` specification), about 3.0 wt% EO in the rich absorbent; the
  rich absorbent (317 K, from the adiabatic absorber's balance) with the EO column's bottoms is
  heated against the lean absorbent to 388 K (15 K below the stripper's bottoms; the lean/rich
  exchanger E-201/E-202);
- in the hot feed **1 % of the dissolved EO hydrolyses to monoethylene glycol** (R201): 4.64
  kmol/h, 14.4 kg glycol per t EO, inside SRC-1 7.3.6.2's 3-45 kg/t of glycol residue from EO
  recovery and purification. DEG and heavier glycols are not modelled;
- the stripper C-102 at 250 kPa(a) top, 270 kPa(a) and 403 K bottoms (water's bubble point)
  takes 99.95 % of the EO, all dissolved gases and 0.5 % of the water overhead (the overhead 85 wt%
  EO with the gases);
- the bleed X102 of the lean absorbent is solved by the `lean` specification: 0.48 %, 3.12 t/h.
  It takes the water the combustion forms (2.9 t/h) and the glycol out of the loop: the lean
  absorbent holds 9.2 wt% glycol at steady state (SRC-1 7.3.2.1: the bleed manages the glycol
  level);
- the bleed concentrator C-203 evaporates 96 % of its water at atmospheric pressure: 0.40 t/h of
  crude glycols (72 wt% MEG) to incineration in the base case, and 2.72 t/h of condensate (18
  ppm(wt) EO) to biological treatment (SRC-1 7.3.2.1: the purge is concentrated at the EO unit or
  sent to an EG unit).

Note: the glycol level of the absorbent and the bleed's size follow from the ASSUMED hydrolysis
share and the water balance; a plant with an EG unit next door routes the bleed there instead.

## D-007 Light ends and EO purification (2026-12-03)

Decision (ASSUMED splits):
- the stripper overhead (368 K, 250 kPa(a), vapour) is condensed at 313 K in E-203; the light-ends
  drum V-201 sends the non-condensables with 1 % of the EO to the two-stage, intercooled
  light-ends compressor K-102 and back to the cycle gas (SRC-1 7.2.2.4: non-condensables routed
  back to the recycle gas loop); 0.84 t/h, 24 wt% EO;
- the condensate (87 wt% EO, 13 wt% water) is distilled in the EO column C-202 at 300 kPa(a): EO
  condenses at 314 K on cooling water (its vapour pressure 287 kPa at 313 K); 99.9 % of the EO
  and 0.01 % of the water overhead, the bottoms water (0.67 wt% EO) back to the stripper (a tear);
  reflux ratio 1.0;
- the product is chilled from 313 to 283 K (below EO's normal boiling point, 283.7 K) for
  nitrogen-blanketed storage (SRC-1 7.2.2.4) by a refrigeration unit (COP 3.0).

Rejected: storing EO at ambient temperature under pressure (SRC-1 7.2.2.4 allows it; chilled
storage keeps the vapour pressure and the decomposition and release consequences lower, D-009).

## D-008 Heat and power: every energy flow (2026-12-03)

Decision: propagate writes R-101's duty on the elements basis from the ideal-gas data (their
heats of reaction at 298.15 K, -105.24 and -1323.15 kJ/mol, are the BREF's) and R201's on the
liquid basis; scripts/balance.py gives the rest on one enthalpy basis (module docstring), all
ASSUMED parameters named there.

- R-101 releases 43.2 MW; 16.5 MW heat the gas from 473 to 530 K; **26.7 MW raise steam** at about
  3600 kPa(a) on the shell (coolant about 518 K, ASSUMED). It serves the CO2 regenerator (Q2,
  5.87 MW at 3.0 GJ/t CO2, ASSUMED as in ethylene-glycol-1), the EO column's reboiler (Q3, 6.53
  MW), the bleed concentrator (Q4, 1.62 MW) and the rest goes to the stripper's reboiler (Q1,
  12.7 MW, calculated by propagate);
- the stripper's reboiler needs 15.4 MW; **2.73 MW of MP steam are imported** (Q5): 0.136 kWh/kg,
  0.49 GJ/t EO. The plant is close to steam-neutral: with the lean/rich approach at 10 K instead
  of 15 K the import turns into a surplus of about 1 MW, and a higher selectivity lowers the
  steam raised (SRC-1 7.3.4: catalyst selectivity decides whether a plant imports or exports
  steam). No steam is exported in the design case, so no steam co-product is allocated;
- E-101/E-102: 36.3 MW from the effluent to the feed, 19.2 MW trim cooling; E-201/E-202: 53.7 MW
  from the lean to the rich absorbent (Q8, propagate), 16.6 MW lean cooling;
- power 4.23 MW = **0.212 kWh/kg**: K-101 3.15 MW (74 %), absorbent pumps 0.45 MW, carbonate pumps
  0.30 MW (ASSUMED), product chiller 0.13 MW, auxiliaries 0.15 MW (ASSUMED), K-102 0.06 MW;
- cooling water 54.9 MW = 2.74 kWh/kg; the lean cooler, the trim cooler and the condensers.

Every energy stream of the design case (kW; C calculated by propagate, S scripts/balance.py):

| stream | kW | what | from |
|---|---|---|---|
| Q1 | 12691.1 | R-101's steam to the stripper's reboiler | C |
| Q2 | 5866.7 | R-101's steam to the carbonate regenerator | S |
| Q3 | 6528.1 | R-101's steam to the EO column's reboiler | S |
| Q4 | 1615.6 | R-101's steam to the bleed concentrator | S |
| Q5 | 2725.3 | imported MP steam to the stripper's reboiler | S |
| Q6 | 36314.2 | feed/effluent exchanger E-101/E-102 | S |
| Q7 | 19225.6 | effluent trim cooler | S |
| Q8 | 53694.2 | lean/rich exchanger E-201/E-202 | C |
| Q9 | 16611.4 | lean absorbent cooler | S |
| Q10 | 5561.5 | stripper overhead condenser | S |
| Q11 | 6192.5 | EO column condenser | S |
| Q12 | 4817.7 | carbonate regenerator condenser and solution cooler | S |
| Q13 | 1885.9 | bleed concentrator condenser | S |
| Q14 | 519.6 | product chiller's refrigeration unit to cooling water | S |
| Q15 | 57.5 | K-102's intercooler and aftercooler | S |
| P1 | 3145.0 | cycle-gas compressor K-101 | S |
| P2 | 60.6 | light-ends compressor K-102 | S |
| P3 | 447.4 | lean absorbent pumps | S |
| P4 | 300.0 | carbonate solution pumps (ASSUMED) | S |
| P5 | 129.9 | product chiller's compressor | S |
| P6 | 150.0 | EO column, condensate and bleed pumps, auxiliaries (ASSUMED) | S |

What the energy figures leave out (lca/lca.yaml lists each as an exclusion or cut-off): the
steam system's feedwater and blowdown, nitrogen for blanketing and purging, vent treatment and
the cooling tower's own power beyond the shared proxy. No open per-tonne utility figure exists
to compare (SRC-1 7.3.4); the duties are a lumped estimate (+/-30 % or worse, L-2).

## D-009 Hazards (2026-12-03)

Main hazards, for the next stage's HAZOP (none is safeguarded in this concept entry):
- **Ethylene oxide** (SRC-3): toxic (IDLH 800 ppm), a carcinogen (NIOSH potential occupational
  carcinogen; IARC Group 1, SRC-6, not read here), REL below 0.1 ppm; flammable from 3.0 to
  **100 %** in air: the upper limit of 100 % means that pure EO vapour can **decompose explosively
  without any air or oxygen** once ignited. Wherever EO vapour is concentrated (the stripper
  overhead and the light-ends drum, the light-ends compressor K-102 with 18 mol% EO at up to 1700
  kPa(a), the EO column's top and condenser, product storage and loading) it must be diluted with
  inert gas or kept below its decomposition limits of pressure and temperature, hot spots and
  ignition sources avoided. K-102 is a concern of this flowsheet: re-absorbing the EO of the light
  ends before compression is the alternative for the next stage.
- **Runaway polymerisation of liquid EO**: catalysed by acids, alkalis, iron and aluminium
  chlorides and oxides and by water (SRC-3 incompatibilities; SRC-1 7.2.3.1: contamination that
  catalyses polymerisation can cause a runaway): stainless steel, no contact with amines or
  caustic, chilled storage under nitrogen, emergency relief to a scrubber.
- **Oxygen in the recycle loop**: the reactor feed (7.4 mol% O2) is a hydrocarbon-rich gas kept
  outside its flammable range by the methane ballast (SRC-1 7.2.2.1). The critical point is the
  oxygen mixing station M-101, where oxygen enters the hydrocarbon gas: oxygen-clean design,
  analysers and a fast oxygen trip; the loop's oxygen rises when the reaction stops (catalyst
  trip, loss of ethylene) or the CO2 removal changes the composition, so the oxygen feed must be
  ratio-controlled and tripped on high oxygen. The flammability limit at the loop's conditions is
  not determined here (open input).
- **Reactor runaway on loss of heat removal** (SRC-1 7.2.3.1): loss of boiler feedwater or of the
  shell's circulation overheats the bed and accelerates the total combustion (12.6 times the heat
  per mol of ethylene); the coolant level and pressure, the gas outlet temperature and the
  oxygen feed are the trip candidates; relief of the reactor's gas side.
- **Ethylene and methane**: flammable gas inventory of the loop (about 480 t/h circulating at
  2 MPa).
- **Chlorinated moderator**: overdosing raises the chloride in the purge (SRC-1 7.2.3.1).

## D-010 Preliminary gate-to-gate LCI (2026-12-03)

Decision: `cheme assess lca` on the design case, functional unit 1 kg of high-purity EO (S32),
cut-off system model. One product: no allocation. The crude glycols (14.4 g glycol per kg EO) are
a waste to incineration in the base case (SRC-1 7.3.6.2: sold or incinerated); selling them would
make them a by-product of about 2 % of the output mass, which is left for the next stage. The
purge is a waste to combustion in the site's fuel gas system; its heat is a credit only under a
crediting model.

Links in the Atlas build (lca/mappings.yaml): ethylene to ethylene-1, oxygen to asu-1, the methane
make-up to the shared natural-gas proxy by mass, the imported MP steam as heat delivered (kWh);
electricity, cooling water and the condensate's treatment through the shared proxies. Gaps (with
the activity each should connect to in lca/lca.yaml): the purge's combustion, the crude glycols'
incineration, the catalyst and the moderator.

Consumables: the silver catalyst at 0.3 kg/t (SRC-1 7.3.6.3: 0.12-0.8 kg/t, 0.12-0.3 for the
better half), 48 t/a, the silver reclaimed and the support landfilled; ethyl chloride at an
ASSUMED upper bound of 0.2 kg/t (2.9 ppmv of the reactor feed consumed once per pass; most of it
recycles). Cut-offs with ASSUMED amounts: the potassium carbonate make-up (0.1 kg/t) and the
nitrogen for blanketing and purges (1 kg/t). Emission exclusions: fugitive losses, the EO
scrubber's vent (SRC-1 7.3.1.4: 0.1-40 ppm(wt) EO in its nitrogen), the purge's combustion
emissions (with its treatment) and the steam system.

Emissions: the CO2 vent to atmosphere (base case) with its methane, ethylene and ethane. Ethylene,
ethane and EO have no factor in the screening GWP method (warnings, gaps not in the totals). The
direct emissions give 0.371 kg CO2-eq per kg EO (screening, process emissions only).

## D-011 Consumers of ethylene oxide in the library (2026-12-03)

Decision:
- **ethanolamines-1** takes high-purity EO (feed:EOF, 99.9+ %, 0.785 kg per kg of
  ethanolamines) as a boundary feed with no library producer (its D-003): it is linked kg for kg
  to this dataset (product:EOP) in its lca/mappings.yaml, its texts are brought up to date and
  its LCA is rewritten (`cheme assess lca --write`, then `--check`). The grade matches: the
  dataset's EO is 99.998 wt%, the feed is high-purity EO.
- **ethylene-glycol-1** makes its EO in place (an integrated glycols-only plant) and has no EO
  feed: nothing to link; its inventory already contains the EO section. Not changed.
- No other library dataset consumes EO (searched every lca/lca.yaml, lca/mappings.yaml and
  lci/mappings.yaml for ethylene oxide on 2026-12-03); natural-gas-processing-1's MDEA and TEG
  gaps name EO as a precursor of products the library does not make.

## Method and dependency table

| value | from | changes when |
|---|---|---|
| S1, S2, S5, the X102 and X103 splits and every flow and composition | propagate: five specs, R101's and R201's conversions, separators, three tears | reactions, splits, targets |
| Q1 | propagate: R101's conversion duty on the elements basis, less Q2 to Q4 | R-101's streams, the ideal-gas data, Q2 to Q4 |
| Q8 | propagate: R201's conversion duty on the liquid basis | S24's or S25's temperature, the liquid heat capacities |
| Q2 to Q7, Q9 to Q15, P1 to P6, the temperatures of S3, S4, S6, S15 to S18, S22, S24 | scripts/balance.py | any stream (rerun the script after propagate, then propagate again: Q1 follows Q2 to Q4, Q8 follows S24) |
| LCA outputs | cheme assess lca --write | the flowsheet or lca.yaml |

## Core features used (core 1.13.0)

- `specs:` with five design specifications: an annual product rate, three mole fractions at the
  reactor inlet (two varying feeds, one a splitter outlet) and a flow target varying a bleed split
  (ADR 0070)
- `tears:` on three streams (cycle gas, lean absorbent, EO column bottoms), converged with the
  specifications by Broyden's method (ADR 0060)
- `recovery:` component separators on six steps
- two conversion steps: a gas-phase reactor whose duty propagate writes on the elements basis from
  ideal-gas data, and a liquid step (the hydrolysis in the lean/rich exchanger) whose duty, the
  exchanger's, propagate writes on the liquid basis through `energy_port` (ADR 0059)

## Core limits hit (each a candidate core issue)

- **L-1** No column or absorber model: the absorber, stripper, EO column, carbonate unit and
  concentrator are component splits; their duties come from the script with an ASSUMED reflux
  ratio and regeneration heat (as vinyl-acetate-1 L-1).
- **L-2** No property package covers the methane-ballasted loop gas with EO or the EO-water-glycol
  liquids (strongly non-ideal): the duties use ideal-gas and constant liquid heat capacities, the
  heat of absorption of EO is taken as its heat of condensation, heats of mixing are left out,
  and the column temperatures are vapour-pressure estimates (as ethanolamines-1 L-2).
- **L-3** No reactor model without kinetics: R-101 cannot be sized (tubes, catalyst volume) or
  screened for runaway; the conversion and selectivity are specified, not predicted.
- **L-4** Mixer and compressor outlet temperatures are not derived by propagate: the script gives
  S3, S4, S6, S15 and S16 (as vinyl-acetate-1 L-4).

All four are limits earlier entries record (vinyl-acetate-1, ethanolamines-1); none is new to
core, so no core issue is opened in this change.

## Open inputs

- An operating selectivity and its decline over the catalyst's life from an open source; the
  moderator's consumption (D-004, D-010).
- The flammability limit (limiting oxygen) of the loop gas at 1.9 MPa and 470-530 K, and the
  decomposition limits of EO vapour for K-102 and the EO column (D-009).
- Kinetics for R-101's size and a runaway screening (L-3).
- A property package for the loop gas and the EO-water-glycol liquids (L-2).
- Whether the crude glycols are sold (a by-product) or incinerated; ethylene recovery from the
  purge; CO2 recovery or oxidation (D-005, D-006, D-010).
