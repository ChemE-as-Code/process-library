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

Update 2026-12-16 (D-012 to D-014, a cross-check that changes no value here): the steam figures
above are NOT confirmed. R-101's 26.7 MW of steam is within 0.7 % of a DWSIM run that fixes the
conversions (the reactor is excluded from the plant's own `process simulate --check`, so the
plant's dominant energy term is checked only on a temporary copy, and only for arithmetic and
gas heat capacity); the stripper's reboiler (Q1 + Q5, 15.4 MW) and with it the imported steam Q5
are NOT achievable as drawn (D-014 item 1: DWSIM 53.4 MW, an independent estimate 15 to 60 MW
depending on the activity coefficient), so "close to steam-neutral" is not supported. Q2 and Q12
(the carbonate unit) are not checked at all.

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

## D-012 DWSIM cross-check: role, scope, what is left out (2026-12-16)

Decision: DWSIM 9.0.5 (cheme-as-code 1.17.0) is a **cross-check only** (core ADR 0110, 0113). It
fills no plant value: every run is `cheme process simulate --check`, never `--fill`; no number in
process/flowsheet.yaml, process/design-basis.yaml's sourced values or the equipment list was
replaced by a DWSIM value. The plant's values stay those of `cheme process propagate` and
scripts/balance.py (the hand balance); the reason is reproducibility without a licence, and no
Aspen Plus model of this plant exists. Where DWSIM and the published design differ, D-013 records
both values.

What was run (three files, because no single DWSIM property package carries a hydrocarbon gas loop
and aqueous ethylene oxide liquids, and because the flowsheet draws several energy streams on one
unit, which DWSIM refuses):

| file | package | units simulated | how it runs |
|---|---|---|---|
| process/simulation.yaml | NRTL (ideal-gas vapour) | M201, X102 (specified split), C103 (a flash at 313 K, 240 kPa(a)), C105 (shortcut column used as the nearest thing to an evaporator) | `cheme process simulate --check` in the plant, as drawn |
| scripts/dwsim-crosscheck/gas-loop.yaml | Peng-Robinson | M101, M102, E101/E102 (as one exchanger), **R101**, X101, K102, M104, K101, X103 | `python scripts/dwsim-crosscheck/run.py gas-loop`: on a temporary copy that drops the flowsheet's energy streams Q2, Q3, Q4 so that R101 has one |
| scripts/dwsim-crosscheck/columns.yaml | NRTL (ideal-gas vapour) | C102 stripper, C104 EO column, E104 chiller (shortcut columns) | `python scripts/dwsim-crosscheck/run.py columns`: on a temporary copy that drops Q5, P5, P6 |

The temporary copies change nothing in the plant and nothing but the deleted energy streams in
the copy; they are a workaround for a flowsheet drawing DWSIM cannot take, not an edit of the
design. Their reported duties are compared with the flowsheet's by hand in D-013 (R-101 with
Q1 + Q2 + Q3 + Q4, C-201's reboiler with Q1 + Q5). scripts/dwsim-crosscheck/independent_checks.py
holds the independent estimates D-013 uses on DWSIM's verdicts (Raoult's law and the Underwood
and minimum-boil-up relations on the vapour pressures and heats of the `thermo` package).

**Left out of the simulation, with the reason (their values stay the hand balance's, NOT CHECKED):**

- **C101, the EO absorber.** As drawn the step has two material inlets and two outlets, which no
  DWSIM unit takes, and a dilute absorber is not a shortcut column. A **rigorous** column
  (condenser none, no reboiler, gas at the bottom stage, lean absorbent at stage 1, Peng-Robinson)
  was tried at 4, 8 and 12 stages on the design's own feeds and **did not converge** (maximum
  iterations at 4 and 8; a mass-balance failure for ethylene, relative error 0.71, at 12). The
  stage count is not in the published design, so it would have been a tuning variable and the
  recovery that followed not a check. The cross-check says nothing about the absorber's stage count, the 0.02 % EO left in the gas, the
  rich absorbent's 317 K or the dissolved-gas loads that follow. Its duty is zero in the design
  (adiabatic), so no duty is missing, but nothing about its separation is checked.
- **A101, the hot potassium carbonate CO2 removal.** An electrolyte solution; DWSIM refuses
  electrolytes. Q2 (5.87 MW regeneration steam, 3.0 GJ/t CO2 ASSUMED), Q12 (4.82 MW) and P4 are
  not checked, and neither is the CO2 split (90 % of the slip, ASSUMED).
- **R201 and E103, the lean/rich exchanger (Q8 53.7 MW, Q9 16.6 MW).** One energy stream runs
  between two steps and E103 carries three streams; DWSIM refuses both. Q8 is a sensible-heat
  sum: scripts/dwsim-crosscheck/independent_checks.py reproduces it from the `thermo` heat
  capacities (53.6 MW), which is no DWSIM result.
- **The hydrolysis in R201 (1 % of the EO to glycol) and R-101's selectivity** are specified
  conversions in both models: nothing about the chemistry is predicted, only the energy
  consequence of the specified conversions.
- **R-101 in process/simulation.yaml.** It is excluded there (four energy streams). The plant's
  dominant energy term, **R-101's 43.2 MW of reaction heat (26.7 MW of it raised as steam, Q1 to
  Q4), is therefore not checked by `cheme process simulate --check` on the plant as drawn**; it
  is checked only in the temporary-copy run of gas-loop.yaml (D-013), and there with the
  conversions and selectivity fixed.

A rigorous stripper was also tried (distillation_column, no condenser, feed on stage 1, 8 to 12
stages, NRTL, reboiler fixed at the published 15.4 MW, at 30 MW, at 60 MW, or at 403 K): none
converged (maximum iterations, or a mass-balance failure for ethylene). So the stripper rests on
the shortcut minimum reflux and the independent estimates (D-014 item 1), not on a rigorous
column; the likely cause is the dissolved gases carried as NRTL components, but that was not
established.

**Tuning variables (all ASSUMED; anything that follows from them is NOT a check):**

| variable | file | value | why | what follows and is not a check |
|---|---|---|---|---|
| C105 reflux ratio | process/simulation.yaml | 0.05 | the concentrator is a single-effect evaporator with no reflux; a shortcut column cannot run below its minimum (0.033), so the reflux is set 1.5 times the minimum | C105's reboiler and condenser duties are those of a column at that reflux and 14 stages, not of an evaporator; the stage count is not a design |
| C105 glycol in the condensate | process/simulation.yaml | 1.0e-6 (mole fraction) | stands in for the exact zero of S33 | the condensate's glycol purity |
| C102 reflux ratio | columns.yaml | 5.0 | the drawn stripper has no reflux; DWSIM's minimum for the specified split is 4.77, so 5.0 is the nearest feasible value | the duties of C102 (reboiler 53.4 MW, condenser 44.1 MW), the 16 stages and the overhead temperature (187 K, an artefact of a total condenser acting on the dissolved gases); only the **minimum reflux ratio** is read as a result |
| C102 and C104 key specs | columns.yaml | S26/S27/S23/S31 compositions of the flowsheet | the design's own splits | the recoveries and product purities (they are inputs here) |
| C103 temperature and pressure | process/simulation.yaml | 313.15 K, 240 kPa(a) | the design's | none: the flash result is the check |

**Property-data substitutions that every affected difference carries (stated again in D-013's
table, in the equipment-list notes and in design-basis.yaml):**

1. NRTL carries the dissolved gases (CO2, ethylene, methane, ethane, oxygen, argon) as ordinary
   components by extension of their vapour pressures past the critical point. That is a
   substitution, not a model of gas solubility; the gases are 0.07 mol% of the liquid at the
   absorber, so the duties of the liquid units barely feel it, but **the composition of any
   gas-bearing stream the NRTL runs give (S13, S26) is not a usable check**, and the shortcut
   column's total condenser acts on them unphysically (C102's 187 K overhead).
2. Whether DWSIM's NRTL set holds fitted binary parameters for ethylene oxide-water and
   ethylene oxide-glycol could not be read (the databank sits inside DWSIM's binaries). Where a
   result below depends on them, the independent estimate uses Raoult's law (activity coefficient
   1) and says so, and D-013 says which direction a different coefficient moves it.
3. Peng-Robinson in gas-loop.yaml uses DWSIM's default interaction parameters; whether they are
   fitted for ethylene oxide and water with methane could not be read either. The PR differences
   (3 to 9 %) therefore mix real-gas effects and unfitted parameters and are not split.
4. No component of this plant was substituted or user-defined: DWSIM found ethylene oxide,
   ethylene glycol and every other component by CAS number.

## D-013 Differences between DWSIM and the published design, classified (2026-12-16)

Decision: each difference beyond the listing threshold (5 % relative) on a **critical unit** (one
sized or costed from the value) is an open question, classified by source as core ADR 0113
asks (property data, model choice, convention). Equipment is sized against the more demanding
of the two values with both named where it is sized (design-basis.yaml `assumptions`, the
equipment-list note). **The plant is not final while any of the open ones below is open.**
Critical units judged here: R-101, E-101/E-102, K-101, K-102, V-201/E-203, C-201 and its reboiler,
C-202, E-204, C-203, E-201 (through Q8).

Hand value is the flowsheet's; DWSIM is the cross-check. Duties in kW.

| unit (tag) | quantity | published | DWSIM | difference | class | status |
|---|---|---|---|---|---|---|
| C103 (V-201, E-203) | lights S13 flow | 837 kg/h, 17.7 mol% EO | 5285 kg/h, 82.4 mol% EO | x6.3; the design's EO split of 1 % to the lights is not reached | model choice (a specified split against a VLE flash); with a property-data caveat 1 and 2 above | **open, critical**: the independent Raoult bound agrees with DWSIM's direction (D-014) |
| C103 | condensate S30 to C-202 | 22 996 kg/h, x(EO) 0.733 | 18 548 kg/h, x(EO) 0.683 | -19 % | model choice (same) | open |
| C103 (E-203) | condenser duty Q10 | 5 561.5 | 4 646.2 | -16.5 % | model choice (it condenses less) | open; E-203 stays at the published, larger value |
| C-201 stripper (C102) | minimum reflux ratio | none (reboiled stripper, reflux 0) | 4.77; independent Underwood 3.1 to 6.0 | design below minimum | model choice (a column with a condenser and reflux against a stripper) - **but the independent checks say the published stripper is the thing that cannot work (D-014)** | **open, critical** |
| C-201 reboiler | Q1 + Q5 | 15 416 (12 691 + 2 725) | 53 410 at R = 5.0 (TUNING, not a check); independent minimum boil-up 60 MW at gamma = 1, 30 / 20 / 15 MW at gamma = 2 / 3 / 4 | x3.5 | model choice; the 53.4 MW itself is polluted by the total condenser on the dissolved gases (caveat 1) and is not claimed as a duty | **open, critical**: size C-201's reboiler against 53.4 MW until settled |
| C-202 (C104) | reflux ratio | 1.0 (ASSUMED) | minimum 0.035; independent Underwood 0.036 | design is 28 times the minimum: not below minimum | none | agrees |
| C-202 | reboiler Q3 | 6 528 | 6 899 | +5.7 % | property data (liquid enthalpies: constant heat capacities against NRTL), caveat 2 | open; sized against 6.90 MW |
| C-202 | condenser Q11 | 6 193 | 6 048 | -2.3 % | within threshold | agrees; the independent latent-heat estimate also gives about 6.2 MW |
| C-202 | top temperature at 300 kPa | 314 K | 314.3 K | +0.3 K | none | agrees (the bubble point is also the one of `thermo`'s seven vapour-pressure methods, 314.4 K) |
| E-204 chiller | duty S31 to S32 | 389.7 (Q14 less P5) | 1 125 | x2.9 | property data (DWSIM's EO liquid enthalpy implies a liquid heat capacity near 6.5 J/(g K); `thermo`'s methods give about 2.0 and the independent sensible-heat estimate 337 to 350 kW) | **open**; the independent estimate supports the published value, so DWSIM is the suspect here; E-204 stays sized against the more demanding 1 125 kW as the rule says |
| C-203 (C105) | reboiler Q4 | 1 616 | 2 198 | +36 % | property data (DWSIM's own stream enthalpies show the products carrying 0.32 MW more than the feed, unexplained) and a convention (the hand balance leaves the glycol bottoms at 403 K and subcools the condensate to 318 K; DWSIM boils both at 392 and 373 K); evaporator modelled as a column at reflux 0.05 (TUNING) | **open**; the independent latent-heat estimate (1.70 MW less a small feed credit, about 1.65 to 1.74 MW with the reflux) supports the published value; C-203 stays sized against 2.20 MW |
| C-203 | condenser Q13 | 1 886 | 1 874 | -0.6 % | agrees | - |
| M201 | S24 temperature | 316.96 K | 319.26 K | +2.3 K | property data (NRTL enthalpy of mixing; not investigated); the outlet pressure 320 against 400 kPa is a convention (a mixer takes its lowest inlet pressure) | open, minor; Q8 would be 3 % lower, so the published Q8 is the more demanding and stays |
| R-101 | shell duty (steam raised) | 26 701 (Q1 + Q2 + Q3 + Q4) | 26 503 | -0.7 % | agrees; caveat: the conversions are specified and the reaction heats rest on near-identical ATcT formation data (DWSIM's differ by 12.6 kW in total), so this checks the gas's sensible heat (Peng-Robinson against ideal-gas heat capacities) and the arithmetic, **not the real reaction heat, which scales with the assumed selectivity** | agrees |
| E-101/E-102 | Q6 | 36 314 | 37 585 | +3.5 % | within threshold (PR against ideal-gas heat capacity) | agrees; hot side leaves at 397 K (published: about 400 K) |
| K-101 | power P1 | 3 145 | 2 981 | -5.2 % | property data (real-gas Peng-Robinson against ideal-gas compression), caveat 3 | open (just past the threshold); the published value is the more demanding and stays |
| K-102 | power P2 | 60.6 | 55.2 | -8.9 % at the **design** flow | as K-101 | open, but see C103: at DWSIM's lights flow (4.6 times the moles, 82 mol% EO) K-102 is a different machine, about 0.3 MW by scaling, NOT run |
| K-102 | cooling Q15 | 57.5 | 59.3 | +3.1 % | within threshold | agrees |

Conventions recorded once: DWSIM mixers and exchangers carry the lowest inlet pressure, so
S6/S7/S8/S9 (1930, 1870, 1770, 1720 kPa(a) in the flowsheet) and S24 (400) come out at 1950 and
320 kPa(a); the flowsheet's pressure drops are not simulated. Not physical differences.

Sizing consequences (equipment-list notes and design-basis.yaml name both values): C-201's reboiler
at 53.4 MW; V-201, E-203 and K-102 at DWSIM's lights flow (5.29 t/h) with decomposition hazard
reviewed at 82 mol% EO (D-009); C-202's reboiler at 6.90 MW; E-204 at 1.13 MW; C-203's reboiler at
2.20 MW. Nothing was resized in the flowsheet: the flowsheet's values are unchanged.

## D-014 What the cross-check found wrong in the published design (2026-12-16)

Decision: record, do not repair. The published values stay (ADR 0110); D-013's rows and
I-1 to I-3 carry the open questions.

1. **The stripper C-201 cannot deliver the overhead the flowsheet specifies with a reboiler alone
   and no reflux.** The design takes 99.95 % of the EO overhead as a vapour that is 71 mol% EO and
   26 mol% water (S26) from a feed that is 1.3 mol% EO. At 388 K and 300 kPa(a) the volatility of
   EO relative to water is about 11 (vapour pressures from `thermo`; Raoult's law), the EO's K
   value 6.2, so the vapour in equilibrium with the feed is about 8 mol% EO on a gas-free basis,
   not 71. A stripper with no reflux must also boil up at least 1/K = 0.16 of the liquid flow:
   about 5 500 kmol/h of vapour, **about 60 MW** of latent heat at gamma = 1 (30, 20 and 15 MW
   if EO's activity coefficient in water were 2, 3 or 4; no measured coefficient was used), against
   the published reboiler of 15.4 MW, of which about 12 MW only heats the feed from 388 to 403 K.
   The published reboiler duty (and with it Q5, the imported steam: 2.73 MW, 0.49 GJ/t EO) is
   unachievable. DWSIM's own verdict (minimum reflux 4.77) lies inside the independent Underwood
   range for the same split (3.1 to 6.0 over 388 to 403 K and a feed slightly subcooled to
   boiling), so the package is not wrong here: **the published stripper is.** The balance script
   sets the reboiler as whatever closes the energy balance of the assumed streams
   (`q_reb102 = h(S26) + h(S27) - h(S25)`), so no thermodynamics enters it. Every steam figure of
   D-008 (R-101's 12.7 MW to the stripper, the 2.73 MW import, "close to steam-neutral", the
   LCA's steam input) inherits this and is understated by an order of 3 to 4 for the stripper;
   the LCA, which is built from the published values, is NOT changed here (I-6).
2. **The stripper overhead condenser C103 cannot condense what the flowsheet says at 313 K and
   240 kPa(a).** With the design's own condensate (x(EO) 0.733) the ethylene oxide alone exerts 210
   kPa and the water 2 kPa at 313 K (Raoult, seven vapour-pressure methods agreeing within 1.6 %),
   so the vapour in equilibrium holds at least 88 mol% EO before any gas is counted; the
   flowsheet's lights S13 hold 17.7 mol%. DWSIM gives 82 mol% and six times the flow. Whatever
   gas is present has to be held in an equilibrium vapour that is nearly all EO: the light-ends
   compressor K-102 would compress an EO-rich vapour (D-009's decomposition hazard, in a machine
   sized for 0.84 t/h).
3. **The design reflux of C-202 is not below its minimum**: 1.0 against 0.035 (DWSIM) and 0.036
   (Underwood on the vapour pressures): the EO column's reflux is not what limits it. DWSIM's shortcut
   gives 6.2 stages at 1.0; a lower reflux with more stages is possible, so the published duty is
   conservative, and it rests on the ASSUMED 1.0, not on a separation requirement.
4. **The concentrator's pressure is inconsistent in the flowsheet**: D-006 says atmospheric; S33 and
   S34 are drawn at 300 kPa(a). DWSIM was given the atmospheric pressure of D-006. The EO column's
   product S31/S32 is drawn at 400 kPa(a) against its 300 kPa(a) condenser. Neither was changed.
5. **What the cross-check agrees with**: R-101's steam raising within 0.7 % (with the caveat in
   D-013's table); Q6, K-102's cooling and C-202's condenser within 4 %; the EO vapour pressure
   at the column's top (314 K at 300 kPa).

What the cross-check does NOT establish: the absorber (C-101) and the CO2 removal (A-101) are not\nchecked (the absorber's rigorous column did not converge, the carbonate unit is an electrolyte), so 5.87 MW of regeneration steam, 4.8 MW of cooling and the whole of the
solvent loop are unchecked; the reactor's selectivity, conversion and the EO's consecutive
combustion are inputs, so 43 MW of reaction heat is checked for arithmetic and gas heat capacity
only; the hydrolysis is a specified 1 %; no stage count or column diameter is checked (shortcut
columns, no tray hydraulics); the NRTL runs cannot say anything reliable about the dissolved
gases; EO-water and EO-glycol activity coefficients were not read from DWSIM or from data; the
EO's decomposition and flammability limits are not touched. The two units that carry the
steam and the condensing duty of the plant, the stripper and its condenser, are exactly those
where the published design and the thermodynamics disagree.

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

## Open items (I-entries, from the DWSIM cross-check D-012 to D-014)

The plant is **not final** while I-1 to I-5 are open (core ADR 0113).

- **I-1 (critical, model choice, C-201 and the steam figures).** The stripper's published overhead
  and reboiler are not reachable by a reboiled stripper with no reflux (D-014 item 1). Settle with
  a rigorous column model (not available in DWSIM here, which has shortcut columns only), measured
  EO-water vapour-liquid data at 380 to 410 K, or by redrawing the section (a rectifying section or
  a reabsorber as in common practice, which changes the flowsheet and is a design decision, not a
  cross-check). Until then C-201's reboiler is sized against 53.4 MW, and every steam figure in
  D-008, the README and the LCA is understated; the plant's steam import is NOT checked by this
  cross-check, which has no sound number for it.
- **I-2 (critical, model choice, C103/V-201/E-203/K-102).** The stripper overhead condenser's split
  (1 % of the EO to the lights) is inconsistent with 313 K and 240 kPa(a) (D-014 item 2). Settle by
  a flash on measured EO-water data with the dissolved gases at their solubility (Henry-type), or
  by changing the condensing pressure or temperature (a design decision). K-102, V-201 and E-203
  are sized against DWSIM's flow until then; K-102's decomposition hazard (D-009) is worse than
  assumed.
- **I-3 (flowsheet consistency).** S33/S34 at 300 kPa(a) against the atmospheric concentrator of
  D-006; S30 to S32 at 400 kPa(a) against the 300 kPa(a) EO column. Not changed.
- **I-4 (critical, property data, E-204).** DWSIM's EO liquid enthalpy gives 1 125 kW against the
  published 390 kW and an independent 340 to 350 kW; the suspect is DWSIM's heat of vaporization or
  heat capacity correlation for ethylene oxide. Settle with measured liquid heat capacity of EO
  (not read here) and, if confirmed, record that DWSIM's EO liquid enthalpies are not usable.
  The same enthalpy basis may be behind C-203's 36 % and C-202's 5.7 % differences.
- **I-5 (critical, property data, C-203).** DWSIM's reboiler for the glycol bleed concentrator is
  2.20 MW against 1.62 MW (and an independent 1.65 to 1.74 MW); DWSIM's own stream enthalpies show
  0.32 MW unexplained; the shortcut column used for an evaporator is a model choice (reflux 0.05
  TUNING). Settle with an evaporator model or measured glycol-water enthalpy data.
- **I-6 (LCA, not final).** The LCA (lca/) uses the published steam import (0.49 GJ/t EO) and
  the published light-ends flow. It was NOT regenerated: nothing in process.yaml or the flowsheet
  changed. A corrected stripper (I-1) changes the imported steam and the steam balance.
- **I-7 (not checked).** The EO absorber, the carbonate CO2 removal (Q2, Q12, P4), the lean/rich
  exchanger beyond its sensible-heat sum, and the hydrolysis are not simulated (D-012); R-101's heat
  is checked only for arithmetic and gas heat capacity (D-013). A rigorous absorber and an
  electrolyte-capable simulator are needed for these.
- **I-8 (property data, minor).** The Peng-Robinson interaction parameters for EO, water and CO2
  with methane, and NRTL's EO-water and EO-glycol pairs, could not be read from DWSIM; M201's +2.3 K
  and K-101's -5.2 % may trace to them. Read them from DWSIM's own database at run time if the
  cross-check is extended (no coefficient set is kept in this repository).
