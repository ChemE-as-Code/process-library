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
- the stripper C102 (equipment C-201) at 250 kPa(a) top, 270 kPa(a) and 403 K bottoms (water's bubble point)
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
  back to the recycle gas loop); 0.84 t/h, 24 wt% EO (**superseded by D-019, 2026-12-23**:
  condensed on cooling water to 303 K and on chilled water to 288 K, the drum's vapour scrubbed
  in the reabsorber C-204 with the EO column's bottoms and a lean-absorbent slipstream; 0.64
  t/h at 0.56 mol% EO to K-102, and the EO column's bottoms go to C-204 rather than back to the
  stripper directly);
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
  5.87 MW at 3.0 GJ/t CO2, ASSUMED as in ethylene-glycol-1), the EO column's reboiler (Q3, 6.94
  MW since D-019), the bleed concentrator (Q4, 1.62 MW) and the rest goes to the stripper's
  reboiler (Q1, 12.3 MW, calculated by propagate);
- the stripper's reboiler is **20.6 MW** since D-015 (2026-12-17): 15.4 MW close the balance of its
  drawn streams and 5.2 MW condense its reflux (a rectifying section with a reflux at 1.2 times the
  Underwood minimum at the measured activity coefficient of EO in water); **7.90 MW of MP steam are
  imported** (Q5): **0.395 kWh/kg, 1.42 GJ/t EO** (before D-015: 2.73 MW, 0.136 kWh/kg, 0.49 GJ/t,
  for a reboiler below its minimum, D-014 item 1); since D-019 (2026-12-23) **21.1 MW, of which
  8.81 MW imported: 0.441 kWh/kg, 1.59 GJ/t** (the reabsorber's solvent and the EO it carries
  back pass through the stripper again, and the reflux is drawn at 303 K with more water). The plant is not steam-neutral at 85 %
  selectivity; it is at about 80 %, and below that it exports steam (D-016; SRC-1 7.3.4: catalyst
  selectivity decides whether a plant imports or exports steam). No steam is exported in the design
  case, so no steam co-product is allocated;
- E-101/E-102: 36.3 MW from the effluent to the feed, 19.2 MW trim cooling; E-201/E-202: 54.0 MW
  from the lean to the rich absorbent (Q8, propagate), 16.2 MW lean cooling (53.7 and 16.6 MW
  before D-019 brought the reabsorber's cooler bottoms into the stripper feed);
- power 4.68 MW = **0.234 kWh/kg** (0.212 before D-019): K-101 3.15 MW (67 %), absorbent pumps
  0.45 MW, the refrigeration of D-019's trim condenser and reabsorber solvent 0.45 MW, carbonate
  pumps 0.30 MW (ASSUMED), product chiller 0.13 MW, auxiliaries 0.15 MW (ASSUMED), K-102 0.05 MW;
- cooling water 61.4 MW = 3.07 kWh/kg (2.74 kWh/kg before D-015, 3.00 before D-019); the lean
  cooler, the trim cooler and the condensers, E-203 with the stripper's reflux, and the
  refrigeration units' heat.

Every energy stream of the design case (kW; C calculated by propagate, S scripts/balance.py):

| stream | kW | what | from |
|---|---|---|---|
| Q1 | 12290.9 | R-101's steam to the stripper's reboiler | C |
| Q2 | 5868.9 | R-101's steam to the carbonate regenerator | S |
| Q3 | 6939.1 | R-101's steam to the EO column's reboiler | S |
| Q4 | 1614.5 | R-101's steam to the bleed concentrator | S |
| Q5 | 8814.6 | imported MP steam to the stripper's reboiler (with its reflux, D-015, D-019) | S |
| Q6 | 36323.7 | feed/effluent exchanger E-101/E-102 | S |
| Q7 | 19230.7 | effluent trim cooler | S |
| Q8 | 54010.7 | lean/rich exchanger E-201/E-202 | C |
| Q9 | 16214.4 | lean absorbent cooler | S |
| Q10 | 10332.5 | stripper overhead condenser E-203 to 303 K, with the stripper's reflux (D-015, D-019) | S |
| Q11 | 6192.5 | EO column condenser | S |
| Q12 | 4819.6 | carbonate regenerator condenser and solution cooler | S |
| Q13 | 1884.6 | bleed concentrator condenser | S |
| Q14 | 519.6 | product chiller's refrigeration unit to cooling water | S |
| Q15 | 41.0 | K-102's intercooler and aftercooler | S |
| Q16 | 1700.5 | chilled-water trim condenser E-206's refrigeration unit to cooling water (D-019) | S |
| Q17 | 495.9 | reabsorber solvent cooler E-205, cooling-water section and refrigeration unit (D-019) | S |
| P1 | 3146.1 | cycle-gas compressor K-101 | S |
| P2 | 49.3 | light-ends compressor K-102 | S |
| P3 | 447.4 | lean absorbent pumps | S |
| P4 | 300.0 | carbonate solution pumps (ASSUMED) | S |
| P5 | 129.9 | product chiller's compressor | S |
| P6 | 150.0 | EO column, condensate and bleed pumps, auxiliaries (ASSUMED) | S |
| P7 | 425.1 | E-206's refrigeration compressor (D-019) | S |
| P8 | 28.7 | E-205's refrigeration compressor (D-019) | S |

What the energy figures leave out (lca/lca.yaml lists each as an exclusion or cut-off): the
steam system's feedwater and blowdown, nitrogen for blanketing and purging, vent treatment and
the cooling tower's own power beyond the shared proxy. No open per-tonne utility figure exists
to compare (SRC-1 7.3.4); the duties are a lumped estimate (+/-30 % or worse, L-2).

Update 2026-12-16 (D-012 to D-014, a cross-check that changes no value here; **superseded for the
stripper and the steam figures by D-015 of 2026-12-17**, which the bullets and the table above
already carry; kept as the record of what was found): the steam figures above were NOT
confirmed, and the stripper's reboiler was below the minimum its own specified overhead needs. A reboiled stripper with no reflux must heat the feed from 388 to 403 K (11.5 MW)
and boil up at least about 8 to 9 MW more at a measured activity coefficient of EO in water of
about 6.5: about 20 MW in all (19.8 MW at the column's 270 kPa(a), 20.8 MW at 300 kPa(a); 19 to 22
MW for gamma 6 to 7), against the drawn 15.4 MW (Q1 + Q5): a factor of 1.25 to 1.4, not an order
of magnitude (D-014 item 1, which withdraws the earlier "unachievable" and "understated by an
order of 3 to 4" for the duty). If R-101's 26.7 MW stay as they are, the import would be at least
about 7 MW (0.36 kWh/kg) instead of 2.73 MW, so "close to steam-neutral" is not supported; no
steam figure is replaced here. The defect that stands is the overhead composition, not the duty
(D-014 item 1). R-101's 26.7 MW of steam raising agrees with a DWSIM run that fixes the
conversions to 0.7 %, but that confirms arithmetic only: both tools multiply the same specified
conversions by near-identical formation enthalpies, and the reaction heat scales with the assumed
selectivity. The reactor is excluded from the plant's own `process simulate --check`, so even
that comparison runs only on a temporary copy. Q2 and Q12 (the carbonate unit) and Q7 (E-102's
trim cooler, 19.2 MW) are not checked at all.

## D-009 Hazards (2026-12-03)

Main hazards, for the next stage's HAZOP (none is safeguarded in this concept entry):
- **Ethylene oxide** (SRC-3): toxic (IDLH 800 ppm), a carcinogen (NIOSH potential occupational
  carcinogen; IARC Group 1, SRC-6, not read here), REL below 0.1 ppm; flammable from 3.0 to
  **100 %** in air: the upper limit of 100 % means that pure EO vapour can **decompose explosively
  without any air or oxygen** once ignited. Wherever EO vapour is concentrated (the stripper
  overhead and the light-ends drum, the light-ends compressor K-102 with 18 mol% EO as drawn (at least 88 mol% by the Raoult bound
  of D-014 item 2) at up to 1700 kPa(a), the EO column's top and condenser, product storage and loading) it must be diluted with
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

**No CI job runs `process simulate` or `scripts/dwsim-crosscheck/run.py`** (validate.yml has
no such step, and `cheme.process-sim-run-missing` fires on every run because `--fill` was never
run): nothing detects drift between this entry's tables and a re-run. The third script,
`scripts/dwsim-crosscheck/independent_checks.py`, needs no DWSIM: it is a declared check script
(library ADR 0069) that the balance-scripts job runs when this entry changes, so CI catches it
failing, but it does not compare its printed numbers with D-013 either. The tables of D-013 and
D-014 are refreshed by hand and are current only as of 2026-12-16 (cheme-as-code 1.17.0, DWSIM
9.0.5.0). The output of that day's runs is kept in scripts/dwsim-crosscheck/run-record-2026-12-16.txt
(a text record, not a process/simulation-run.json: that file is what `--fill` writes, and this
cross-check never fills). When anything changes, re-run `run.py gas-loop`, `run.py columns` and
independent_checks.py and compare their printed lines with D-013.

**Tags.** Flowsheet step ids and equipment tags overlap but do not coincide. Step C102 is the EO
stripper, equipment **C-201**; equipment **C-102** is the carbonate CO2 removal, step A101. The
other pairs: C101 = C-101 (absorber), C103 = E-203 + V-201 (stripper condenser and light-ends
drum), C104 = C-202 (EO column), C105 = C-203 (bleed concentrator), E104 = E-204 (chiller), E103 +
R201 = E-201/E-202 (lean/rich exchanger), R101 = R-101. This entry writes step ids as C102 and
equipment tags as C-201 and gives the pair where it matters (scripts/balance.py and the
flowsheet's source strings still write "C-102" for the stripper step and "C-104" for the EO column
step; they are not changed).

What was run (three files, because no single DWSIM property package carries a hydrocarbon gas loop
and aqueous ethylene oxide liquids, and because the flowsheet draws several energy streams on one
unit, which DWSIM refuses):

| file | package | units simulated | how it runs |
|---|---|---|---|
| process/simulation.yaml | NRTL (ideal-gas vapour) | M201, X102 (specified split), C103 (E-203/V-201: a flash at 313 K, 240 kPa(a)), C105 (C-203: a shortcut column used as the nearest thing to an evaporator) | `cheme process simulate --check` in the plant, as drawn |
| scripts/dwsim-crosscheck/gas-loop.yaml | Peng-Robinson | M101, M102, E101/E102 (as one exchanger), **R101**, X101, K102, M104, K101, X103 | `python scripts/dwsim-crosscheck/run.py gas-loop`: on a temporary copy that drops the flowsheet's energy streams Q2, Q3, Q4 so that R101 has one |
| scripts/dwsim-crosscheck/columns.yaml | NRTL (ideal-gas vapour) | C102 stripper (C-201), C104 EO column (C-202), E104 chiller (E-204) (shortcut columns) | `python scripts/dwsim-crosscheck/run.py columns`: on a temporary copy that drops Q5, P5, P6 |

The temporary copies change nothing in the plant and nothing but the deleted energy streams in
the copy; they are a workaround for a flowsheet drawing DWSIM cannot take, not an edit of the
design. Because a copy keeps only one of a unit's energy streams, `simulate`'s own deviation line
compares DWSIM's whole duty with that single stream (`[Q1] duty simulated 26502.8 kW, calculated
12691.1 kW` in gas-loop, 53409.7 against 12691.1 in columns) and contradicts D-013 for anyone who
does not sum by hand. run.py therefore reads the dropped streams' duties from the flowsheet before
deleting them and prints the summed comparison D-013 uses: Q1 + Q2 + Q3 + Q4 = 26 702 kW against
DWSIM's R-101 26 503 kW (-0.7 %), and Q1 + Q5 = 15 416 kW against DWSIM's stripper reboiler
53 410 kW (x3.5). scripts/dwsim-crosscheck/independent_checks.py
holds the independent estimates D-013 uses on DWSIM's verdicts (Raoult's law and the Underwood
and minimum-boil-up relations on the vapour pressures and heats of the `thermo` package).

**Left out of the simulation, with the reason (their values stay the hand balance's, NOT CHECKED):**

- **C101 (equipment C-101), the EO absorber.** As drawn the step has two material inlets and two outlets, which no
  DWSIM unit takes, and a dilute absorber is not a shortcut column. A **rigorous** column
  (condenser none, no reboiler, gas at the bottom stage, lean absorbent at stage 1, Peng-Robinson)
  was tried at 4, 8 and 12 stages on the design's own feeds and **did not converge** (maximum
  iterations at 4 and 8; a mass-balance failure for ethylene, relative error 0.71, at 12). The
  stage count is not in the published design, so it would have been a tuning variable and the
  recovery that followed not a check. The cross-check says nothing about the absorber's stage count, the 0.02 % EO left in the gas, the
  rich absorbent's 317 K or the dissolved-gas loads that follow. Its duty is zero in the design
  (adiabatic), so no duty is missing, but nothing about its separation is checked.
- **A101 (equipment C-102), the hot potassium carbonate CO2 removal.** An electrolyte solution; DWSIM refuses
  electrolytes. Q2 (5.87 MW regeneration steam, 3.0 GJ/t CO2 ASSUMED), Q12 (4.82 MW) and P4 are
  not checked, and neither is the CO2 split (90 % of the slip, ASSUMED).
- **E-102's trim cooling, Q7 (19.2 MW to cooling water).** The gas-loop copy simulates E-101/E-102
  as one exchanger and has no trim cooler: `simulate` reports Q7 as ignored ("the unit has no
  duty; not simulated"), so the effluent's last 79 K, from about 397 K to the absorber's 318 K, and
  its 19.2 MW of cooling are NOT CHECKED. The flowsheet stream S9's simulated 397.10 K against
  318.15 K (a 79 K deviation) is an artefact of the dropped trim duty, not a difference.
- **R201 and E103 (equipment E-201/E-202), the lean/rich exchanger (Q8 53.7 MW, Q9 16.6 MW at the time; 54.0 and 16.2 MW since D-019).** One energy stream runs
  between two steps and E103 carries three streams; DWSIM refuses both. Q8 is a sensible-heat
  sum: scripts/dwsim-crosscheck/independent_checks.py reproduces it from the `thermo` heat
  capacities (53.6 MW), which is no DWSIM result and is not an independent check of the duty
  either: Q8 is `calculated` by propagate from the same liquid heat capacities by the same
  formula, so the match verifies propagate's arithmetic, not the duty.
- **The hydrolysis in R201 (1 % of the EO to glycol) and R-101's selectivity** are specified
  conversions in both models: nothing about the chemistry is predicted, only the energy
  consequence of the specified conversions.
- **R-101 in process/simulation.yaml.** It is excluded there (four energy streams). The plant's
  dominant energy term, **R-101's 43.2 MW of reaction heat (26.7 MW of it raised as steam, Q1 to
  Q4), is therefore not checked by `cheme process simulate --check` on the plant as drawn**; it
  is checked only in the temporary-copy run of gas-loop.yaml (D-013), and there with the
  conversions and selectivity fixed.

A rigorous stripper was also tried (distillation_column, no condenser, feed on stage 1, NRTL, 250
kPa(a) top and 270 kPa(a) bottoms): first at 8 to 12 stages with the reboiler fixed at the
published 15.4 MW, at 30 MW, at 60 MW or at 403 K, and re-run on 2026-12-16 at 8 and 12 stages so
that the messages are kept per case. None converged (`cheme.process-sim-not-converged`):

| reboiler fixed at | 8 stages | 12 stages |
|---|---|---|
| 15.4 MW, 30 MW, 60 MW (each of the three) | "Solver reached the maximum number of iterations without converging." | the same |
| 403.15 K | "Failed to fulfill mass balance for Ethylene: Relative Error = 0.999999999999955 [Tolerance = 0.001]" | "Failed to fulfill mass balance for Ethylene: Relative Error = 1 [Tolerance = 0.001]" |

So the stripper rests on the shortcut minimum reflux and the independent estimates (D-014 item 1),
not on a rigorous column. On the cause, the evidence in these files is consistent with the dissolved
gases carried as NRTL components, but it does not prove it: both mass-balance failures (this one at
403 K, and the absorber's at 12 stages, relative error 0.71) name Ethylene, the most abundant
dissolved gas (0.024 mol% of the stripper's feed), and not water, EO or glycol; the shortcut
stripper's 187.04 K overhead is a total condenser acting on non-condensables, not a temperature a
condenser at 250 kPa(a) can reach; the fixed-duty cases name no component. The decisive test, a run
with the gases left out of the component set, was not made.

**Tuning variables (all ASSUMED; anything that follows from them is NOT a check):**

| variable | file | value | why | what follows and is not a check |
|---|---|---|---|---|
| C105 reflux ratio | process/simulation.yaml | 0.05 | the concentrator is a single-effect evaporator with no reflux; a shortcut column cannot run below its minimum (0.033), so the reflux is set 1.5 times the minimum | C105's reboiler and condenser duties are those of a column at that reflux and 14 stages, not of an evaporator; the stage count is not a design |
| C105 glycol in the condensate | process/simulation.yaml | 1.0e-6 (mole fraction) | stands in for the exact zero of S33 | the condensate's glycol purity |
| C102 (C-201) reflux ratio | columns.yaml | 5.0 | the drawn stripper has no reflux; DWSIM's minimum for the specified split is 4.77, so 5.0 is a round value 4.8 % above it | the duties of C102 (reboiler 53.4 MW, condenser 44.1 MW), the 16 stages and the overhead temperature (187 K, an artefact of a total condenser acting on the dissolved gases); only DWSIM's **minimum reflux ratio** is read, and it is itself an ideal-solution value (D-014 item 1) |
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
   ethylene oxide-glycol could not be read (the databank sits inside DWSIM's binaries). Its
   minimum reflux for the stripper (4.77) sits on the Raoult value (Underwood 4.86 for a saturated
   feed), which suggests (an inference, not read) that its EO-water pair acts close to ideal in
   that run. The EO-water activity coefficient is no longer unknown: published measurements give
   about 6 to 7 at the stripper's conditions (D-014 item 1), and the independent estimates use
   that value for the stripper and Raoult's law (activity coefficient 1) only as a lower bound
   elsewhere (D-014 item 2); the EO-glycol coefficient is not known.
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
equipment-list note), EXCEPT a value this entry has itself shown to be an artefact (see Sizing
consequences). **The plant is not final while any of the open ones below is open.**
Critical units judged here: R-101, E-101/E-102, K-101, K-102, V-201/E-203, C-201 and its reboiler,
C-202, E-204, C-203, E-201 (through Q8).

Hand value is the flowsheet's; DWSIM is the cross-check. Duties in kW.

Run counts (2026-12-16; `cheme.process-sim-deviation` warnings unless said): the plant's own
`simulate --check`: 13 deviations (S13, S24, S30, S33, S34 and Q4, Q10) and 2
`cheme.process-composition-sum` (S33 sums to 0.99992973, S34 to 1.0009725: a shortcut column does
not re-close its outlets); `run.py gas-loop`: 10 deviations (S6, S7, S8, S9 twice, Q1, Q6, Q15, P1,
P2) and, as info, Q7 ignored; `run.py columns`: 8 deviations (S26, S31 twice, S32, Q1, Q3, Q11,
Q14), 5 composition-sum warnings (S23, S26, S27, S31, S32) and 1 `cheme.process-sim-utility-level
[E104, CW]`, which comes from modelling a refrigerated chiller as a cooling-water cooler and is
not a difference. S9's 79 K (397.10 K simulated, 318.15 K drawn) is an artefact of the dropped Q7
trim cooling (D-012): 397 K is the effluent's temperature after the feed exchange, not S9's.

| unit (tag) | quantity | published | DWSIM | difference | class | status |
|---|---|---|---|---|---|---|
| C103 (V-201, E-203) | lights S13 flow | 837 kg/h, 17.7 mol% EO | 5285 kg/h, 82.4 mol% EO (an NRTL gas composition the entry disowns, caveat 1); Raoult bound (D-014 item 2): y(EO) at least 0.876, flow at least 7.7 t/h with 160 kmol/h of EO if the design's gases all stay in the vapour | DWSIM x6.3, Raoult bound at least x9; the design's EO split of 1 % to the lights is not reached | model choice (a specified split against a VLE flash); with a property-data caveat 1 and 2 above | **open, critical**: the Raoult bound is a true lower bound (gamma(EO) >= 1, so the real partial pressure can only be higher) and agrees with DWSIM's direction (D-014 item 2) |
| C103 | condensate S30 to C-202 | 22 996 kg/h, x(EO) 0.733 | 18 548 kg/h, x(EO) 0.683 | -19 % | model choice (same) | open |
| C103 (E-203) | condenser duty Q10 | 5 561.5 | 4 646.2 | -16.5 % | model choice (it condenses less) | open; E-203 stays at the published, larger value. Since D-015 Q10 is 10 734.7: the 5 561.5 compared here for the net overhead S26 plus 5 173.2 for the stripper's reflux, which the DWSIM run did not have |
| C-201 stripper (C102) | minimum reflux ratio | none (reboiled stripper, reflux 0) | 4.77 (DWSIM); independent Underwood 3.1 to 6.0 at gamma 1, about 0 to 0.6 at gamma 6.5 for an assumed saturated or subcooled feed, q 1 to 1.04 (superseded by D-015: the feed flashes, q 0.989, Rmin 0.746) | design needs a small reflux, not none (D-014 item 1) | model choice (a column with a condenser and reflux against a stripper); DWSIM's 4.77 sits on the Raoult value (4.86 for a saturated feed), so it is an ideal-solution number and NOT usable as the minimum at the real activity coefficient - **the surviving defect is the published overhead composition (D-014 item 1)** | **closed by D-015 (2026-12-17)**: C-201 gets a rectifying section and a reflux, Rmin 0.746 at gamma 6.5 (Underwood on an adiabatic flash of the feed, q 0.989; the same split with a saturated-liquid feed, q 1, gives 0.42, so the difference to the earlier 0 to 0.6 is the 1.07 % of the feed that flashes), design R 0.896; a rigorous column on fitted EO-water parameters stays a next-stage check |
| C-201 reboiler | Q1 + Q5 | 15 416 (12 691 + 2 725) | 53 410 at R = 5.0 (TUNING; an artefact, rejected as a sizing basis); independent MINIMUM total 19 800 (270 kPa(a)) to 20 800 (300 kPa(a)) at gamma 6.5 = 11 500 to heat the feed + 8 300 to 9 300 of boil-up; 19 200 to 21 500 for gamma 6 to 7. The gamma 1 boil-up of 54 to 60 MW is the latent heat of the boil-up ONLY and is not comparable with a total duty | published is 1.25 to 1.4 below its minimum; DWSIM x3.5 | model choice; the 53.4 MW is polluted by a total condenser on the dissolved gases (caveat 1) and a reflux of 5.0 that the real activity coefficient does not need: it is not a duty | **closed by D-015 (2026-12-17)**: the design duty is now 20 590 (15 416 for the drawn streams + 5 173 for the reflux), inside the independent minimum's 19 200 to 21 500 and 19 700 to 21 200 over D-015's own sensitivity; C-201's reboiler stays sized at 22 MW (the gamma 6 to 7 minimum at 300 kPa(a), 21.5 MW, rounded up), which covers that range |
| C-202 (C104) | reflux ratio | 1.0 (ASSUMED) | minimum 0.035; independent Underwood 0.036 | design is 28 times the minimum: not below minimum | none | agrees |
| C-202 | reboiler Q3 | 6 528 | 6 899 | +5.7 % | model choice, probably (a shortcut column's duties come from its boil-up and reflux rates, not from an enthalpy balance round the feed, the mechanism that leaves C-203 424 kW out of balance); cause not isolated here, and DWSIM's EO liquid enthalpy (the E-204 row) may add to it | open; sized against 6.90 MW (not shown to be an artefact) |
| C-202 | condenser Q11 | 6 193 | 6 048 | -2.3 % | within threshold | agrees; the independent latent-heat estimate also gives about 6.2 MW |
| C-202 | top temperature at 300 kPa | 314 K | 314.3 K | +0.3 K | none | agrees (the bubble point is also the one of `thermo`'s seven vapour-pressure methods, 314.4 K) |
| E-204 chiller | duty S31 to S32 | 389.7 (Q14 less P5) | 1 125 | x2.9 | property data, DWSIM's EO liquid enthalpy: 1 125 kW over 20 000.4 kg/h and 30 K implies a liquid heat capacity of 6.752 kJ/(kg K), 3.3 times `thermo`'s 2.022 and any real value for EO, and it is not condensation either (full condensation of that flow would be about 3 000 kW). The published 389.7 kW implies 2.338 kJ/(kg K); the independent estimate is 337 kW (350 kW from the 314.31 K inlet DWSIM's column gives) | **DWSIM figure rejected as an artefact**; E-204 is sized at the published 0.39 MW, which already sits 16 % above the 337 kW estimate and so carries its own margin; I-4 stays open only as a DWSIM limitation |
| C-203 (C105) | reboiler Q4 | 1 616 | 2 198 | +36 % | model choice (DWSIM has no evaporator: a shortcut column at a TUNED reflux of 0.05 computes its duties from boil-up and reflux rates, not from an enthalpy balance round the feed) and a convention (the hand balance leaves the glycol bottoms at 403 K and subcools the condensate to 318 K; DWSIM boils both at 392 and 373 K). The published figures close their own balance (Q4 - Q13 = 1 615.6 - 1 885.9 = -270.3 kW; cooling 150.8 kmol/h of condensate from 403 to 318 K = -269.9 kW); DWSIM's do not: Q_reb - Q_cond = +324.4 kW while its own product temperatures (S33 373.13 K, S34 392.00 K from a 403.15 K feed) require -100.0 kW, a 424 kW inconsistency, 19 % of its reboiler | **open (shortcut-column artefact)**; the independent latent-heat estimate (1.70 MW less a small feed credit, about 1.65 to 1.74 MW with the reflux) supports the published value; C-203 is sized at 1.74 MW (the top of that range, 8 % above the published 1.62 MW) and 2.20 MW is recorded as an artefact; an evaporator model (a heater with a flash) would settle it, not run here |
| C-203 | condenser Q13 | 1 886 | 1 874 | -0.6 % | agrees | - |
| M201 | S24 temperature | 316.96 K | 319.26 K | +2.3 K | property data (NRTL enthalpy of mixing; not investigated); the outlet pressure 320 against 400 kPa is a convention (a mixer takes its lowest inlet pressure) | open (I-8; it feeds Q8, a critical duty): Q8 would be 3 % lower, so the published Q8 is the more demanding and stays |
| R-101 | shell duty (steam raised) | 26 701 (Q1 + Q2 + Q3 + Q4) | 26 503 | -0.7 % | agrees; caveat: the conversions are specified and the reaction heats rest on near-identical ATcT formation data (DWSIM's differ by 12.6 kW in total), so this checks the gas's sensible heat (Peng-Robinson against ideal-gas heat capacities) and the arithmetic, **not the real reaction heat, which scales with the assumed selectivity** | agrees |
| E-101/E-102 | Q6 | 36 314 | 37 585 | +3.5 % | within threshold (PR against ideal-gas heat capacity) | agrees; the hot side leaves the feed exchange at 397 K (published intermediate temperature: about 400 K); that is not S9 (the trim cooler Q7 is not simulated, so S9's 79 K deviation is an artefact, D-012) |
| K-101 | power P1 | 3 145 | 2 981 | -5.2 % | property data (real-gas Peng-Robinson against ideal-gas compression), caveat 3 | open (I-8; just past the threshold, and K-101 is a sized machine of 3.1 MW, so ADR 0113 counts it); the published value is the more demanding and sizes the machine |
| K-102 | power P2 | 60.6 | 55.2 | -8.9 % at the **design** flow | as K-101 | open (I-8), but see C103: at the Raoult-bound lights flow (7 times the design's moles, at least 88 mol% EO) K-102 is a different machine, of order 0.4 MW by scaling the moles, NOT run |
| K-102 | cooling Q15 | 57.5 | 59.3 | +3.1 % | within threshold | agrees |

Conventions recorded once: DWSIM mixers and exchangers carry the lowest inlet pressure, so
S6/S7/S8/S9 (1930, 1870, 1770, 1720 kPa(a) in the flowsheet) and S24 (400) come out at 1950 and
320 kPa(a); the flowsheet's pressure drops are not simulated. Not physical differences.

Q8 (E-201, 53.7 MW) has no DWSIM comparison (one energy stream between two steps). The "53.6
against 53.7 MW" of independent_checks.py item 7 that D-012 and the equipment note mention is NOT
an independent check of the duty: Q8 is `calculated` by propagate from the same `thermo` liquid
heat capacities by the same formula, so it verifies propagate's arithmetic only. E-201 is unchecked
as a duty.

Sizing consequences (equipment-list notes and design-basis.yaml name the values): C-201's reboiler
at 22 MW (an independent minimum at the measured activity coefficient, a floor; DWSIM's 53.4 MW is
rejected as an artefact of a tuned reflux and a total condenser on the dissolved gases, and the
published 15.4 MW is under the minimum); V-201 and K-102 on the **Raoult bound** (at least 7.7 t/h
at at least 88 mol% EO, about 16 t/h of condensate to C-202), a true lower bound that needs no NRTL
gas composition and is more demanding than DWSIM's 5.29 t/h at 82.4 mol%, with D-009's
decomposition review at at least 88 mol% EO; E-203 on the published, larger duty; C-202's reboiler
at 6.90 MW; E-204 at the published 0.39 MW (DWSIM's 1.13 MW is rejected, see its row); C-203's
reboiler at 1.74 MW (DWSIM's 2.20 MW is rejected, see its row). ADR 0113's "size against the more
demanding of the two results" does not reach a number this entry has itself shown to be unphysical:
its clause sits in a frame where DWSIM is primary and Aspen the cross-checker, it makes the
cross-checker the working reference only for Aspen, and this plant has no Aspen model. A DWSIM
figure that implies a heat capacity 3.3 times any real value, or that cannot close against its own
stream temperatures, is an artefact and not a result: size on the defensible number and record the
artefact with its evidence. Nothing was resized in the flowsheet: the flowsheet's values are
unchanged. (2026-12-17, D-015: C-201's design reboiler duty is now 20.6 MW, under the 22 MW it is
sized at; E-203's published duty Q10 is now 10.7 MW with the stripper's reflux.)

## D-014 What the cross-check found wrong in the published design (2026-12-16)

Decision: record, do not repair. The published values stay (ADR 0110); D-013's rows and
I-1 to I-3, I-5 and I-8 carry the open questions (the same set this decision closes on; I-4 is
recorded but no longer sizes anything).

1. **The stripper C-201 (step C102) cannot deliver the overhead the flowsheet specifies with a
   reboiler alone and no reflux. The defect is in the split, not in the duty.** The design takes
   99.95 % of the EO overhead as a vapour that is 71 mol% EO and 26 mol% water (S26) from a feed
   that is 1.3 mol% EO. For a vapour of 71 mol% EO to leave a liquid of 1.33 mol% EO (the
   equilibrium contact the top of a stripper cannot exceed), the K value of EO relative to the rest
   must be K = y(1-x)/(x(1-y)) = 0.711 x 0.9867 / (0.0133 x 0.289) = **183**. Raoult's law gives
   6.2 at 388 K and 300 kPa(a) (6.9 at the column's 270 kPa(a)): an activity coefficient of
   **29** (26 at 270 kPa(a)) would be needed. The measured value at the stripper's conditions is
   about 6 to 7; four independent routes agree: R. Sander, *Atmos. Chem. Phys.* **23** (2023)
   10901, doi:10.5194/acp-23-10901-2023 (open access), compiling Conway et al., *Environ. Sci.
   Technol.* **17** (1983) 107, doi:10.1021/es00108a009 (5.5 at 298 K, 5.9 at 388 K); Huang,
   Merker, Heilig, Hasse and Vrabec, *Ind. Eng. Chem. Res.* **51** (2012) 7428,
   doi:10.1021/ie300248z (Henry constants that interpolate to about 6.8 at 388 K; the corrigendum
   of Kulkarni et al., *Ind. Eng. Chem. Res.* **59** (2020) 20232, doi:10.1021/acs.iecr.0c04937,
   fixes the water force field and does not revise the EO Henry constants); a 1957 Shell isobaric
   point at 390.85 K, x(EO) 0.020 and 4.43 bar, almost the stripper's conditions, which closes
   the pressure balance at gamma of about 6.7 (taken from the review of this entry; the original
   was not read here). (A value earlier quoted here through a licensed encyclopedia was removed
   2026-12-18: the library takes no numbers from such works.) Published parameter sets exist and are to be obtained, not copied:
   DECHEMA Chemistry Data Series Vol. I Part 1 (Gmehling and Onken, 1977), pp. 95-100, holds NRTL
   and UNIQUAC parameters for EO + water, and Gillespie, Cunningham and Wilson, *AIChE Symposium
   Series* **81** (1985) no. 244, 26-40, is the measured P-x and gamma-infinity source (neither
   was read; no coefficient is kept in this repository, ADR 0037). With gamma 6.5 one equilibrium
   contact with the feed gives about 0.5 EO/(EO + water) in the vapour (a bubble point of 381 to
   385 K, gas-free), not 0.71; the earlier "about 8 mol%" was the gamma = 1 value at 388 K (0.11 to
   0.12 at the bubble point). At gamma 6.5 the Underwood minimum reflux of the split is about 0 to
   0.6 (constant volatility, ASSUMED; for an assumed saturated or subcooled feed, q 1 to 1.04;
   superseded by D-015: the feed flashes, q 0.989, and Rmin is 0.746): a modest reflux or a rectifying section would do what the
   published design leaves to the reboiler alone; the published design has none.

   **The reboiler duty is not the defect, and "unachievable" and "understated by an order of 3
   to 4" are withdrawn.** The earlier comparison set the latent heat of the boil-up alone (60 MW at
   gamma 1; 30, 20 and 15 MW at gamma 2, 3 and 4) against the published reboiler of 15.4 MW, which
   is a TOTAL duty that also heats 34 523 kmol/h of feed from 388 to 403 K: 11.5 MW with `thermo`'s
   liquid heat capacities (about 11 MW; the earlier text said "about 12 MW only heats the feed" and
   did not add it). The minimum total at gamma 6.5 is **19.8 MW at the column's 270 kPa(a)** (8.3 MW
   of boil-up + 11.5 MW of feed heating; 20.8 MW at 300 kPa(a), the feed's pressure that an earlier
   version of the script took for the column's; 19.2 to 21.5 MW for gamma 6 to 7), against the
   published 15.4 MW: a factor of 1.25 to 1.4. The boil-up is valued at water's latent heat at 403
   K, a slight overestimate for a vapour that is half EO, and the figure is a minimum with no
   reflux or margin. So the published reboiler is 4 to 5 MW short of its minimum and the imported
   steam Q5 would be at least about 7 MW (0.36 kWh/kg) instead of 2.73 MW if R-101's steam stays
   as it is; "close to steam-neutral" is not supported, but no steam figure is replaced here. The
   earlier statement that DWSIM's minimum reflux (4.77) "lies inside" the Underwood range (3.1 to
   6.0) is true but empty: both are Raoult (gamma 1) values, and at the measured gamma the minimum
   is about 0 to 0.6 (for an assumed q 1 to 1.04; 0.746 for the flashing feed, D-015), so DWSIM's 4.77 and its 53.4 MW at R = 5.0 are not usable here. The balance
   script sets the reboiler as whatever closes the energy balance of the assumed streams
   (`q_reb102 = h(S26) + h(S27) - h(S25)`), so no phase equilibrium enters it (enthalpy data does).
   Every steam figure of D-008 inherits this; the LCA, which is built from the published values, is
   NOT changed here (I-6). **Repaired by D-015 (2026-12-17)**: a rectifying section and a reflux
   above the minimum the measured activity coefficient gives, the duty calculated and carried into
   Q5, Q10 and the LCA.
2. **The stripper overhead condenser C103 (E-203, V-201) cannot condense what the flowsheet says
   at 313 K and 240 kPa(a), and the drawn condensate would not exist.** With the design's own
   condensate (x(EO) 0.733) the ethylene oxide alone exerts 210 kPa and the water 2 kPa at 313 K
   (Raoult, seven vapour-pressure methods agreeing within 1.6 %), so the vapour in equilibrium holds
   at least 87.6 mol% EO before any gas is counted; the flowsheet's lights S13 hold 17.7 mol%.
   **Raoult's law is a lower bound here**: gamma(EO) is at least 1 in this positive-deviation
   system (measured 5.5 to 7 at infinite dilution; the review of this entry rules that it stays
   at least 1 across the composition range, not measured here at x(EO) 0.73), so the real partial
   pressure can only be higher and the finding holds whatever the package. S30 is a liquid at 313
   K and 240 kPa(a) only while gamma(EO) < 1.13 at x(EO) 0.73, with no room for any gas; at a
   gamma(EO) of 1.2 (ILLUSTRATIVE, ASSUMED, not a measured value at this composition) its bubble
   pressure is 254 kPa against the column's 240, so the condensate as specified would boil at 313 K:
   the inconsistency is in the condensate's existence as well as in the split. DWSIM gives 82
   mol% and six times the flow. If the design's gases (21.2 kmol/h) all stay in the vapour, the
   Raoult bound needs at least 183 kmol/h, 7.7 t/h of lights with 160 kmol/h of EO: 7 times the
   design's 26 kmol/h and 9 times its mass. The light-ends compressor K-102 would compress an
   EO-rich vapour (D-009's decomposition hazard, in a machine sized for 0.84 t/h). **Repaired by
   D-019 (2026-12-23)**: a chilled-water trim condenses the overhead to 288 K and a light-ends
   reabsorber scrubs the drum's vapour, both calculated on the measured EO-water behaviour.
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

What the cross-check does NOT establish: the absorber (C-101) and the CO2 removal (A-101, equipment
C-102) are not checked (the absorber's rigorous column did not converge, the carbonate unit is an
electrolyte), so 5.87 MW of regeneration steam, 4.8 MW of cooling and the whole of the solvent loop
are unchecked, and neither is E-102's trim cooling Q7 (19.2 MW); the reactor's selectivity,
conversion and the EO's consecutive combustion are inputs, so 43 MW of reaction heat is checked for
arithmetic and gas heat capacity only; the hydrolysis is a specified 1 %; no stage count or column
diameter is checked (shortcut columns, no tray hydraulics); the NRTL runs cannot say anything
reliable about the dissolved gases; DWSIM's EO-water and EO-glycol parameters were not read (the
EO-water activity coefficient is known from published measurements, item 1, the EO-glycol one is
not); the EO's decomposition and flammability limits are not touched. The two units that carry the
steam and the condensing duty of the plant, the stripper and its condenser, are exactly those
where the published design and the thermodynamics disagree.

## D-015 EO stripper with a rectifying section and reflux; the steam import corrected (2026-12-17)

Issue ChemE-as-Code/process-library#1894 (from the Port of Rotterdam comparison, tracker #1887):
the LCI carried 2.73 MW of imported MP steam (0.136 kWh/kg) while D-014 had found the stripper's
reboiler below its minimum (I-1).

Decision: **the EO stripper C-201 (step C102) gets a short rectifying section above the feed and a
reflux of condensate from E-203/V-201**, at **1.2 times its minimum reflux** (ASSUMED, the lower end
of the usual 1.2 to 1.35; the optimum is flat and the reflux costs MP steam). This is the repair
D-014 item 1 names: at the measured activity coefficient a reboiler alone cannot lift the vapour to
the published 71 mol% EO, a modest reflux can. The drawn streams and every split stay as they are
(S26 is the net overhead, S30 the net condensate, as the EO column's reflux is not drawn either);
only the energy changes. scripts/balance.py calculates it (no value is set by hand):

1. the stripper feed S25 (388.15 K liquid) flashes adiabatically at the feed stage, 260 kPa(a)
   (ASSUMED, between the 250 kPa(a) top and 270 kPa(a) bottoms): K = gamma psat / P with
   **gamma(EO) 6.5** (ASSUMED central value: the open measured source, Conway et al. 1983 via
   Sander 2023, gives about 5.8 to 5.9 at 384 to 388 K; the higher values of 6.7 to 7 in D-014
   item 1 come from sources that are not open or were not read, and are not used as support here;
   the sensitivity below covers 5.9), gamma 1 for water and glycol (ASSUMED; water is 96 mol%
   of the feed), vapour pressures of `thermo` 0.6.1 (SRC-5), the dissolved gases all to the vapour,
   the energy on the script's enthalpy basis: **384.0 K, liquid fraction q 0.989** (the feed is
   about 7 K above its bubble point at the measured gamma, so a little of it flashes);
2. Underwood's minimum reflux for the drawn split (feed S25, distillate S26) at constant relative
   volatility, taken at the flash temperature: alpha(EO/H2O) 75.7, glycol 0.03, the gases five times
   EO (ASSUMED; they leave overhead whatever their value: Rmin 0.760 at 1.01 times, 0.745 as the
   factor goes to infinity, Q5 within 0.1 MW): **Rmin 0.746**; design **R 0.896**, a reflux of
   578 kmol/h on 646 kmol/h of net overhead. D-014 item 1's independent "about 0 to 0.6" at gamma
   6.5 (scripts/dwsim-crosscheck/independent_checks.py) assumed a saturated or subcooled feed (q 1
   to 1.04; with this split and q 1 the same Underwood gives 0.42 at 384 K to 0.60 at 403 K). At
   gamma 6.5 the 388 K feed is above its bubble point (381 to 385 K), and 1.07 % of it flashes at the
   ASSUMED 260 kPa(a) feed stage (q 0.989), which raises Rmin to 0.746, the value used; that range
   is superseded. Rmin rises with the feed temperature and falls with the feed-stage pressure;
3. the reboiler is the balance of the drawn streams (15 416 kW, as before) **plus the reflux's
   condensing duty** (5 173 kW: condensate of S30's composition from S26's 368 K vapour to 313 K):
   **20 590 kW**; the overhead condenser E-203 (Q10) takes the same 5 173 kW more: **10 735 kW**;
4. check: the stripping section then carries 856 kmol/h of vapour above the feed against the
   808 kmol/h that L'/K(EO) needs at the feed stage (K 43), so the stripping pinch is met too.

Result (per kg of EO; before -> after): reboiler 15.4 -> **20.6 MW**; imported MP steam (Q5)
2.73 -> **7.90 MW = 0.136 -> 0.395 kWh/kg = 0.49 -> 1.42 GJ/t**; cooling water 2.74 -> **3.00
kWh/kg**; R-101's 26.7 MW of steam, the power (0.212 kWh/kg), the feeds and the CO2 vent (0.352
kg/kg) do not change; the direct climate change of the vent stays 0.371 kg CO2-eq/kg. The 20.6 MW
lie inside D-014's independent minimum of 19.2 to 21.5 MW (a different route: water's latent heat
for the boil-up at a stripping pinch, no rectifier); the issue's "at least about 7 MW" import is met.

Sensitivity of the reboiler (each one changed alone; scripts/balance.py with the constant edited):
gamma 5.9 / 6.0 / 7.0: 20.9 / 20.9 / 20.4 MW (Q5 at 5.9: 8.24 MW, 0.412 kWh/kg); R/Rmin 1.0 / 1.35: 19.7 / 21.2 MW; feed stage 250 / 270 kPa(a):
20.9 / 20.4 MW. **So Q5 lies between 7.0 and 8.5 MW (0.35 to 0.43 kWh/kg)** for the design's
selectivity; C-201's reboiler sized at 22 MW (D-013) covers the range. (Rerun after D-019,
2026-12-23, with the reflux drawn at 303 K: reboiler 21.1 MW, Q5 8.81 MW; gamma 5.9 / 6.0 / 7.0:
21.5 / 21.4 / 20.9 MW; R/Rmin 1.0 / 1.35: 20.2 / 21.8 MW; feed stage 250 / 270 kPa(a): 21.4 /
20.8 MW; so Q5 now lies between 7.9 and 9.5 MW, 0.39 to 0.48 kWh/kg, and 22 MW still covers it.)

What stays ASSUMED or open (honest bounds, not repaired here):
- gamma(EO) 6.5, a central value above the open measured 5.8 to 5.9 (item 1), and the gases' volatility
  of five times EO's (item 2), both with their effect given above;
- constant relative volatility and constant molal overflow (Underwood); gamma(EO) taken constant at
  its infinite-dilution value, which holds in the stripping section (x(EO) below 0.014) but not in
  the rectifier's top trays (x(EO) up to 0.7), where the real EO-water volatility is lower: the
  rectifier's stage count is not determined, and **a rigorous column on fitted EO-water parameters
  (DECHEMA or Gillespie et al. 1985, D-014 item 1) is a next-stage check**, not a blocker of the
  duty: the duty follows from the reflux ratio, and the reflux ratio from the feed-zone pinch, which
  is where the infinite-dilution gamma applies;
- the reflux is drawn from the condensate at 313 K, which I-2 finds inconsistent (the condenser's
  split, not its duty); a reflux returned warmer would lower the 5.2 MW by at most 0.85 MW (the
  liquid's sensible heat between 313 and 368 K on the script's basis); since D-019 the reflux is
  drawn from E-203's condensate at 303 K, before the chilled trim;
- the light ends, V-201 and K-102 (I-2) are untouched (repaired by D-019).

Rejected: marking the 0.136 kWh/kg as a lower bound in lca.yaml (the issue's alternative): the duty
can be calculated, so it is; leaving the stripper without reflux and raising the boil-up to D-014's
minimum (about 20 MW): that keeps an overhead (71 mol% EO) the measured gamma cannot give (about 50
mol% EO at the feed's bubble point), so S26 and everything below it would have to be redrawn, with
more water to the EO column; a fitted NRTL in the primary model (L-2, next stage).

## D-016 Selectivity sensitivity over the BREF range (2026-12-17)

Issue #1894 also asks for a sensitivity on the selectivity: the design's 85 % per pass (82.7 % of
the ethylene fed ends as EO, D-004) is in the upper half of SRC-1's 75-90 % for the oxygen process,
and the comparison of tracker #1887 points to a lower overall yield.

Decision: the design case stays at 85 % (D-004's reason holds: a modern catalyst averaged over its
life); the sensitivity is recorded here and is reproducible with `cheme run
scripts/selectivity_sensitivity.py`. It re-solves the whole plant on a temporary copy with R101's
two conversions set for each selectivity at the same 9 % per pass (EOX 0.09 x S, COMB 0.09 x
(1 - S)): `cheme process propagate --fill` with the five design specifications (160 kt/a, the
reactor feed, the lean absorbent), then scripts/balance.py with D-015's stripper. Per kg of EO:

| selectivity | ethylene kg | oxygen kg | methane kg | CO2 vented kg | R-101 steam MW | steam users MW (stripper) | import (+) / surplus (-) MW | kWh/kg | power kWh | cooling kWh | direct GWP kg CO2-eq |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 75 % | 0.873 | 1.108 | 0.0166 | 0.668 | 51.0 | 42.9 (21.7) | -8.1 | -0.406 | 0.255 | 3.56 | 0.701 |
| 80 % | 0.819 | 0.924 | 0.0156 | 0.500 | 38.1 | 39.1 (21.5) | +1.0 | +0.048 | 0.244 | 3.31 | 0.526 |
| **85 % (design)** | 0.770 | 0.761 | 0.0146 | 0.352 | 26.7 | 35.5 (21.1) | +8.8 | +0.441 | 0.234 | 3.07 | 0.371 |
| 90 % | 0.727 | 0.617 | 0.0137 | 0.221 | 16.6 | 32.1 (20.5) | +15.5 | +0.775 | 0.225 | 2.84 | 0.233 |

(Rerun 2026-12-23 with D-019's chilled trim, reabsorber and reflux drawn at 303 K, which raise
every row's steam import by about 0.9 MW and its power by about 0.45 MW; the 2026-12-17 table had 7.9 MW, 0.395 kWh/kg and
0.212 kWh/kg in the design row. The reading below holds as written.)

Read: every case except 75 % stays inside SRC-1's ranges (ethylene 0.70-0.85 t/t, 75 % needs 0.873;
oxygen 0.6-1.1 t/t, 75 % needs 1.108, just above it; both per kg of product, while SRC-1's ranges
are per t of EO ex reactor, where the 75 % case's stoichiometric needs, about 0.85 kg ethylene and
1.09 kg oxygen, sit at the upper ends; the CO2 of 0.22 to 0.67 t/t sits on SRC-1 7.3.6.1's 0.22 t/t at 90 % and below
its 0.86 t/t at 70 %, a check the model passes without being fitted to it). The steam balance
changes sign: the plant imports steam above about 80 % selectivity and exports below it, the BREF's
point (SRC-1 7.3.4). The direct emission per kg of EO doubles between 85 and 75 %. For the
cradle-to-gate result the ethylene (+13 % at 75 %) and the CO2 dominate; a steam surplus would be a
co-product (export credit or allocation, not modelled here; the design case exports none).

What the table does NOT include: the selectivity's effect on the catalyst's life, on the moderator
or on the loop's oxygen and CO2 targets (the specifications hold them fixed); the per-pass
conversion (held at 9 %); the stream temperatures scripts/balance.py writes for the mixers and
K-101 (kept at the design case's in the copy, a small error next to the reaction heat).

## D-017 C-203 (step C105, the bleed concentrator) rigorous in DWSIM (2026-12-19)

ADR 0118: `cheme process rigorous-spec` seeded the column from the DWSIM cross-check's shortcut run of D-012 (the first run record of this plant, `process/simulation-run.json`). The shortcut stood in for a single-effect evaporator with no reflux (D-006, D-012; its reflux 0.05 sits just above DWSIM's minimum 0.033). The rigorous column converges at the seed: **17 stages, feed stage 16, reflux ratio 0.05, total condenser, 101.325 / 110 kPa(a)**, bottoms 10.8981 kmol/h (the shortcut run's). It gives the same fractions with 3 stages and with 2 (to six digits): for this evaporator-like split the stage count does not matter. The bottoms flow is raised to **10.923 kmol/h**, because at the shortcut's flow the crude glycols' water fraction (S34) is 0.5743 against the flowsheet's 0.5753; at 10.923 it is 0.57528. The condensate (S33) holds 2.3e-9 glycol; the flowsheet's S33 has none, and the shortcut's 1e-6 was a tuning variable, not a purity to check.

Duties against the shortcut (same feed and pressures): condenser 1 874.0 kW (shortcut 1 873.9 kW, +0.0 %), reboiler 1 752.1 kW (shortcut 2 198.3 kW, -20.3 %); the flowsheet's hand balance has 1 615.6 kW (Q4), which the rigorous reboiler exceeds by 8.4 % and the shortcut by 36 %. The reboiler difference is **model choice** (shortcut against stage-by-stage energy balance); the cause within the shortcut's balance was not traced. This file is a cross-check and fills no plant value (D-012), so no flowsheet value changes; the rigorous duties are for sizing screens only.

The other shortcut columns of the plant (the EO stripper C102 and the EO column C104) are not in this model (D-012); they stay in the cross-check script (`scripts/dwsim-crosscheck/columns.yaml`). No Aspen model exists for this plant (superseded by D-018).

## D-018 The Aspen Plus cross-check of the DWSIM model (2026-12-23)
An Aspen Plus V14 model of the DWSIM flowsheet of D-012 (M201, X102, the flash C103 and the bleed concentrator C105; `process/aspen/ethylene-oxide-1.inp`, `.bkp`, mapping `process/simulation.aspen-plus.yaml`, record `process/simulation-run.aspen-plus.json` and `.md`; ADR 0109, 0110) was drafted by `cheme process aspen-input`. NRTL with an ideal-gas vapour as in DWSIM. Aspen's VLE-IG databank holds the pairs EO-water and glycol-water, and no pair for the dissolved gases. Those two pairs are written into the model as `PROP-DATA NRTL-1`, exactly as the batch engine retrieved them (core#593); all other pairs are ideal in both simulators. Converged with no error or warning; 70 values compared.
- **C-203 (C105), M201 and X102 agree**: flows within 0.0 %, fractions within 5e-7.
- **The flash C103 (V-201/E-203, 313.15 K, 240 kPa(a)): I-2 confirmed.** The lights S13 are 19.3 t/h at 93 mol% EO in Aspen, against the flowsheet's 837 kg/h at 17.7 mol% (DWSIM's own flash gave 5.3 t/h, D-013); the condensate S30 is 4.5 t/h against 23.0 t/h (-80 %). Aspen's EO-water pair gives an infinite-dilution activity coefficient of EO in water of about 6.1 at 313 K (from its a, b and alpha 0.3), inside the measured 6 to 7 of D-014 item 1. The flash therefore exceeds D-014 item 2's lower bound, which assumed an activity coefficient of 1 (at least 7.7 t/h at at least 88 mol% EO). This is the first model of this plant with a measured EO-water behaviour, and it agrees with D-014. The published condenser split cannot be held at 313 K and 240 kPa(a). Caveat 1 of D-012 still applies: the dissolved gases are ordinary NRTL components here too, so S13's gas composition is not a usable check. **I-2 stays open, critical**: settling it needs a design decision (condensing pressure or temperature), not a further cross-check. (Closed by D-019, 2026-12-23: the decision is a chilled-water trim and a light-ends reabsorber.)

## D-019 Chilled overhead condensation and a light-ends reabsorber (2026-12-23, closes I-2)

Decision: the stripper's overhead S26 is condensed in two steps. E-203 runs on cooling water to
303 K, and a new chilled-water trim condenser E-206 takes it to 288 K at 240 kPa(a), above the
temperature where EO hydrate forms (about 284 K, ASSUMED margin). The chilled water is supplied at
285 K (ASSUMED, a 3 K approach), so the tube walls also stay above the hydrate temperature; the
refrigeration units chill that loop and are colder themselves. The drum V-201's vapour S13 is
then scrubbed in a new light-ends reabsorber C-204 (10 stages, 230-235 kPa(a)). Its solvent is
the EO column's bottoms S23 plus a 2.0 t/h slipstream of lean absorbent from P-201 (S38, split
off in X104), both chilled to 288 K in a new solvent cooler E-205 (cooling water to 303 K, then
chilled water). The scrubbed gas S35 goes to K-102. The rich solvent S36 returns through M201 to
the stripper's feed. A fourth tear (S36) converges the new loop.

Why: I-2 (D-014 item 2, D-018) showed that the published split (1 % of the EO to the lights at
313 K and 240 kPa(a)) is not consistent with EO-water equilibrium. A flash of S26 in Aspen Plus
(the EO-water pair from the APV140 BINARY databank, the gases as Henry components) gives:

| condensing at | EO to the vapour |
|---|---|
| 313 K, 240 kPa(a) (the published conditions) | 91 % |
| 303 K, 240 kPa(a) | 34.5 % |
| 288 K, 240 kPa(a) | 4.5 % |
| 293 K, about 800 kPa(a) | 1 % (what the published split needs) |

Without the Henry components the gases dissolve completely (D-012's caveat). K-102 would compress
an EO-rich vapour (D-009's decomposition hazard).

Result (design case; Aspen design calculation in
`process/aspen/c103-c106-design.inp`, splits copied into the flowsheet as `recovery:` fractions
with provenance calculated):

- V-201 at 288 K: S13 is 1.56 t/h at 50 mol% EO (4.5 % of the EO in S26). The condensate S30 is
  23.0 t/h at x(EO) 0.734.
- C-204 recovers 99.5 % of S13's EO. S35 to K-102 is 0.64 t/h at 0.56 mol% EO (0.12 kmol/h of
  EO), against the published 0.84 t/h at 17.7 mol%. The rich solvent S36 is 5.92 t/h at 312 K and
  7.5 mol% EO. The coldest liquid in C-204 is 288 K, so the column stays above the hydrate
  temperature.
- The reabsorber is limited by its solvent, not its stages: 20 stages give the same result as
  10. In the first pass S23 alone recovered 55 % of the EO at 303 K and 69 % at 288 K; with a
  1 t/h slipstream, 88 %; with 2 t/h, 99.5 %. Water-only runs at 6 and 9 t/h did not converge in
  RadFrac.
- Duties:
  - E-203: 10.3 MW (4.72 MW net, of which 66 % of the EO condenses at 303 K, plus 5.62 MW of reflux,
    now drawn at 303 K with that condensate's composition, x(EO) about 0.66).
  - E-206: 1.28 MW chilled; at a COP of 3.0 (ASSUMED, as the product chiller), 425 kW of power (P7)
    and 1.70 MW to cooling water (Q16).
  - E-205: 381 kW on cooling water and 86 kW chilled (P8 29 kW, Q17 0.50 MW in all).
  - K-102: 49 kW (61 before) and 41 kW of intercooling.
- The stripper's reboiler rises from 20.6 to 21.1 MW (Rmin 0.738, R 0.886) and Q5 from 7.90 to
  **8.81 MW (0.395 -> 0.441 kWh/kg, 1.59 GJ/t)**: the wetter reflux drawn at 303 K accounts for
  0.22 MW, the recycled solvent for the rest. About 22 kmol/h of EO recirculate through
  C-204 and the stripper. The reabsorber's bottoms make the stripper feed S24 0.46 K cooler, so
  the lean/rich exchanger takes 54.0 MW instead of 53.7 MW (Q8) and the lean cooler 16.2 MW
  instead of 16.6 MW (Q9). The EO column's reboiler Q3 rises from 6.53 to 6.94 MW, because its feed
  S30 now arrives at 288 K, not 313 K. Glycol by hydrolysis rises by about 11 kg/h.
- Totals: power **0.234 kWh/kg** (0.212 before), cooling water 3.07 kWh/kg (3.00 before). D-015's
  sensitivity rerun is noted there; D-016's table has been rerun. (Corrected 2026-12-23 after
  review: the first version gave the reflux S30's composition and left the other duties at their
  pre-D-019 values, 0.430 kWh/kg and 3.08 kWh/kg; balance.py and propagate are now iterated until
  no value changes.)

Rejected:

- Raising the condensing pressure to about 800 kPa(a). It would pressurise the stripper and raise
  its bottoms temperature (more hydrolysis, less margin to MP steam), and it departs from the
  published scheme.
- Chilling alone. The drum would still send 1.56 t/h at 50 mol% EO to K-102, which is D-009's
  hazard. Chilling below 288 K would approach the hydrate.
- Sizing K-102 and V-201 for the EO-rich vapour, as I-2's interim basis did (at least 7.7 t/h at
  88 mol%). This accepts the decomposition hazard instead of removing it.

Assumed and simplified:

- The Henry constants are water's only.
- The gases dissolved in V-201's condensate pass with S30 through C-202's bottoms S23 into C-204
  and back to K-102. Physically they would leave through C-202's condenser vent, which is not
  drawn. The same gases make S23 a vapour in Aspen at 409 K, so E-205's duty is taken from
  scripts/balance.py on the liquid basis, not from Aspen's heater.
- The design calculation used the first-pass converged inputs. The final S26 differs by -0.17 % in
  flow, and the splits were not iterated further.
- The Aspen calculation is the source of these splits, not an independent check of them.
- DWSIM cannot model C103 (three energy streams) or C106, so both are excluded from
  `process/simulation.yaml` with the reason, together with the splitter X104. The DWSIM
  cross-check now covers M201, X102 and C105. The Aspen cross-check (D-018) was redrafted for the
  new flowsheet and agrees on 50 values (largest flow difference 0.0 %).

## Method and dependency table

| value | from | changes when |
|---|---|---|
| S1, S2, S5, the X102 and X103 splits and every flow and composition | propagate: five specs, R101's and R201's conversions, separators, four tears | reactions, splits, targets |
| C103's and C106's `recovery:` fractions | process/aspen/c103-c106-design.inp (D-019), copied by hand | S26, S23 or S38 move noticeably; the condensing temperatures or C-204's solvent |
| Q1 | propagate: R101's conversion duty on the elements basis, less Q2 to Q4 | R-101's streams, the ideal-gas data, Q2 to Q4 |
| Q8 | propagate: R201's conversion duty on the liquid basis | S24's or S25's temperature, the liquid heat capacities |
| Q2 to Q7, Q9 to Q17, P1 to P8, the temperatures of S3, S4, S6, S15 to S18, S22, S24, S36 | scripts/balance.py | any stream (rerun the script after propagate, then propagate again: Q1 follows Q2 to Q4, Q8 follows S24) |
| LCA outputs | cheme assess lca --write | the flowsheet or lca.yaml |

## Core features used (core 1.13.0)

- `specs:` with five design specifications: an annual product rate, three mole fractions at the
  reactor inlet (two varying feeds, one a splitter outlet) and a flow target varying a bleed split
  (ADR 0070)
- `tears:` on four streams (cycle gas, lean absorbent, EO column bottoms, the reabsorber's rich
  solvent), converged with the specifications by Broyden's method (ADR 0060)
- `recovery:` component separators on seven steps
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
  moderator's consumption (D-004, D-010). The selectivity moves the steam balance across zero at
  about 80 % (D-016).
- A rigorous model of C-201 on fitted EO-water parameters (DECHEMA, Gmehling and Onken 1977, or
  Gillespie, Cunningham and Wilson 1985): the rectifier's stage count and a check of D-015's
  constant-volatility reflux (from I-1).
- The flammability limit (limiting oxygen) of the loop gas at 1.9 MPa and 470-530 K, and the
  decomposition limits of EO vapour for K-102 and the EO column (D-009).
- Kinetics for R-101's size and a runaway screening (L-3).
- A property package for the loop gas and the EO-water-glycol liquids (L-2).
- Whether the crude glycols are sold (a by-product) or incinerated; ethylene recovery from the
  purge; CO2 recovery or oxidation (D-005, D-006, D-010).

## Open items (I-entries, from the DWSIM cross-check D-012 to D-014)

The plant is **not final** while I-3, I-5 and I-8 are open (core ADR 0113: a critical-unit
difference open blocks it; I-4 no longer sizes anything and I-7 follows from the others). I-1 and
I-6 are closed by D-015 (2026-12-17), I-2 by D-019 (2026-12-23).

- **I-1 (closed 2026-12-17 by D-015; was critical, model choice, C-201 and the steam figures).**
  Resolution: C-201 has a rectifying section and a reflux at 1.2 times the Underwood minimum at the
  measured gamma (Rmin 0.746, R 0.896); the reboiler is calculated at 20.6 MW and Q5 at 7.90 MW
  (0.395 kWh/kg), Q10 at 10.7 MW, all carried into the flowsheet, the LCA, the README and
  process.yaml. What moves to the next stage (Open inputs, not a blocker of the duty): a rigorous
  column on fitted EO-water parameters for the rectifier's stage count. The record as it stood on
  2026-12-16 follows. The stripper's published
  overhead (71 mol% EO from a reboiled stripper with no reflux) needs K = 183, an activity
  coefficient of 29 against a measured 6 to 7 (D-014 item 1); the reboiler duty is 1.25 to 1.4
  below its minimum, not unreachable. The EO-water activity coefficient is no longer unknown. What
  is left: fit NRTL parameters to Gillespie, Cunningham and Wilson (1985) measured P-x data (or take
  the published DECHEMA parameters, Gmehling and Onken 1977), put them in the primary model, and
  run a rigorous column with a rectifying section or reflux (a design decision, not a cross-check:
  DWSIM here has shortcut columns and a rigorous stripper that does not converge, D-012). The 53.4
  MW sizing basis is dropped: C-201's reboiler is sized at 22 MW as a floor (2.4 times below
  the DWSIM figure, 1.4 times the published), and every steam figure in D-008, the README and the
  LCA is understated by the stripper's shortfall of about 4 to 5 MW at least (an import of at least
  about 7 MW against 2.73 MW); the plant's steam import is NOT replaced by a figure here.
- **I-2 (closed 2026-12-23 by D-019; was critical, model choice, C103/V-201/E-203/K-102).**
  Resolution: the overhead is condensed on cooling water to 303 K and on chilled water to 288 K,
  and the drum's vapour is scrubbed in a light-ends reabsorber C-204. The splits come from an Aspen
  flash with measured EO-water data and the gases as Henry components. K-102 now takes 0.64 t/h
  at 0.56 mol% EO and is sized for 1.2 t/h. The record as it stood follows. The stripper overhead condenser's split
  (1 % of the EO to the lights) is inconsistent with 313 K and 240 kPa(a), and the drawn condensate
  would boil there if gamma(EO) exceeds 1.13 (D-014 item 2). Settle by a flash on measured EO-water
  data with the dissolved gases at their solubility (Henry-type), or by changing the condensing
  pressure or temperature (a design decision). K-102 and V-201 are sized on the Raoult bound (at
  least 7.7 t/h at at least 88 mol% EO) until then, E-203 on the published duty; K-102's
  decomposition hazard (D-009) is worse than assumed.
- **I-3 (flowsheet consistency).** S33/S34 at 300 kPa(a) against the atmospheric concentrator of
  D-006; S30 to S32 at 400 kPa(a) against the 300 kPa(a) EO column. Not changed.
- **I-4 (property data, DWSIM only: its EO liquid enthalpies are not usable here).** DWSIM's
  1 125 kW for E-204 implies a liquid heat capacity of 6.75 kJ/(kg K) against `thermo`'s 2.02
  (3.3 times; not condensation either, which would be about 3 000 kW); E-204 is sized at the
  published 0.39 MW, 16 % above the 337 kW estimate, so nothing in the design waits on this. Open
  only to find the cause in DWSIM's EO property data (measured liquid heat capacity of EO not read
  here); the same enthalpy basis may be behind C-202's 5.7 % (the C-202 row).
- **I-5 (critical, model choice, C-203).** DWSIM's reboiler for the glycol bleed concentrator is
  2.20 MW against 1.62 MW published (and an independent 1.65 to 1.74 MW); DWSIM cannot reconcile
  its own duties with its own stream temperatures (424 kW, D-013), so 2.20 MW is a shortcut-column
  artefact and C-203 is sized at 1.74 MW. Settle with an evaporator model (a heater with a flash)
  in the primary simulator (ADR 0113: model choice is settled with the better model), not run here.
- **I-6 (closed 2026-12-17 by D-015, for the steam).** The LCA was regenerated (`cheme assess lca
  --write`) with the corrected steam import (0.395 kWh/kg, 1.42 GJ/t EO) and cooling water (3.00
  kWh/kg); process.yaml, the README and lca.yaml say the same. It still uses the published
  light-ends flow, which I-2 questions (that changes K-102's power, not a feed or an emission).
  Regenerated again 2026-12-23 after D-019: steam 0.441 kWh/kg, power 0.234 kWh/kg, cooling water
  3.07 kWh/kg, the light ends as calculated.
  Was: the LCA used the published steam import (0.49 GJ/t EO, 0.136 kWh/kg), not regenerated.
- **I-7 (not checked).** The EO absorber, the carbonate CO2 removal (Q2, Q12, P4), E-102's trim
  cooling (Q7), the lean/rich exchanger beyond its sensible-heat sum (which only verifies
  propagate's arithmetic), and the hydrolysis are not simulated (D-012); R-101's heat is checked
  only for arithmetic and gas heat capacity (D-013). A rigorous absorber and an electrolyte-capable
  simulator are needed for these.
- **I-8 (property data; K-101 -5.2 %, K-102 -8.9 %, M201 +2.3 K; blocking by ADR 0113).** K-101 and
  K-102 are sized machines and M201 feeds Q8, so they are critical-unit differences and block
  finality although they are small and, for K-101, K-102 and Q8, the published value is the more
  demanding one. The Peng-Robinson interaction parameters for EO, water and CO2 with methane, and
  NRTL's EO-water and EO-glycol pairs, could not be read from DWSIM; the differences may trace to
  them. Read them from DWSIM's own database at run time if the cross-check is extended (no
  coefficient set is kept in this repository).
