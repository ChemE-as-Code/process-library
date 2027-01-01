# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Adipic acid, issue ChemE-as-Code/process-library#600, coverage rank 33 (`adipic-acid`, kept).
Concept stage: design basis, balanced BFD/PFD with two recycles and three design
specifications, the conversion steps' duties from formation enthalpies, the other duties from a
balance script, a preliminary gate-to-gate LCI. Out of scope here: P&IDs, layout (the concept
gate `layout-plot-plan` fails, as for the other concept entries), HAZOP, TEA, datasheets.

Starting point (2026-12-03): the overnight integration branch `integration/overnight-2026-12-03`
at e77d3c4d (it holds cyclohexanone-1, not yet on main), cheme-as-code 1.13.0 (the version the
library CI pins). This folder was a manifest-only Tier 1 entry (README, process.yaml, two
hand-written datasets for cyclohexane via KA oil, abated and unabated; see D-014). Templates:
`cyclohexanone-1` (the KA source, a recycle plant with design specifications and a balance
script) and `nitric-acid-1` (the acid source, its stack emissions in the LCI).

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read
in this work.

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | US EPA (1991) Alternative Control Techniques Document: Nitric and Adipic Acid Manufacturing Plants, EPA-450/3-91-026, https://webarchive.library.unt.edu/web/20090511184712/http://www.epa.gov/ttn/catc/dir1/nitric.pdf | 3.1.4 (nitric acid-water azeotrope at 68.8 wt%); 3.2.1 (four US plants, 15 000 to 350 000 t/a); 3.2.2 (98 % of US adipic acid from cyclohexane, continuous; phenol hydrogenation the lesser route; cobalt oxidation gives 75 to 80 mol% KA at a ketone : alcohol ratio of 1 : 2); 3.2.2.3 (KA oxidised with 50 to 60 % nitric acid over copper and vanadium at 60 to 80 C and 0.1 to 0.4 MPa; the heat dissipated by a 40 : 1 ratio of nitric acid to KA; yields of 92 to 96 % with high-purity KA; nitric acid reduced to NO2, NO, N2O and N2; NOx stripped with air in a bleacher and recovered as nitric acid in an absorber; the stripped solution chilled and crystallised, the crystals centrifuged, the mother liquor recycled to the reactors); 4.2.1 (NO and NO2 recovered as acid, N2 and N2O released; diluted acid from the absorber back to the process); 4.2.3 and 7.2.1 (uncontrolled NOx 26.5 kg/t as NO2 in the absorber tail gas; 3.2 to 3.7 kg/t controlled) | read (pdf text, pp. 3-12 to 3-21, 4-5 to 4-7, 7-6 to 7-8); US government work, facts only | D-001, D-004 to D-007, benchmarks |
| SRC-2 | US EPA (1995) AP-42, 5th ed., Vol. I, section 6.2 Adipic Acid, https://19january2021snapshot.epa.gov/sites/static/files/2020-10/documents/c06s02.pdf | 6.2.2 (45 to 55 % nitric acid with Cu and V; runaway above 150 C; control by large amounts of acid; NOx bleached with air, water removed by vacuum distillation, adipic acid crystallised; recrystallisation from water for polymer grade; DBA may be recovered and sold); 6.2.3 (absorber does not reduce N2O; nitric acid emitted from blowers and centrifuges); Table 6.2-2 (oxidation reactor, uncontrolled: CO2 60, N2O 290, NOx 7.0 kg/t; tank fume sweep N2O 1.3, NOx 0.81, CO2 2.6 kg/t; dust 0.1 and 0.4 kg/t after baghouses; ratings D and E) | read (pdf text); US government work, facts only | D-002, D-004, D-007, D-011, D-013, benchmarks |
| SRC-3 | US 5,210,297 A, G. Frank, G. Herrmann, G. Buerger, J.H. Manegold, S. Karbach, R. Schmitz (BASF), priority DE 4100505, 1991-01-10: Workup of mother liquors resulting from the preparation of adipic acid, https://patents.google.com/patent/US5210297A/en | adipic acid from cyclohexanol or KA with nitric acid over Cu and V; after crystallisation the mother liquor is recycled with nitric acid replenished, a part drawn off; typical mother liquor 30 to 36 wt% HNO3, 15 to 21 % water, 10 to 13 % succinic, 23 to 30 % glutaric, 9 to 11 % adipic acid, 0.7 to 0.8 % Cu, 0.08 to 0.09 % V; step a: nitric acid and water distilled off at 50 to 200 mbar up to 130 C, leaving a dicarboxylic acid melt (Example 1 feed: 95.6 % acids, 0.2 % free nitric acid, 2.8 % nitrate, 1.2 % Cu, 0.14 % V); Cu and V bound on a cation exchanger and eluted with nitric acid; the acids distilled for polyester polyols | read (Google Patents); patent, facts only | D-004, D-006, D-011 |
| SRC-4 | IPCC (2006) 2006 IPCC Guidelines, Vol. 3, Ch. 3, section 3.4, Table 3.4, https://www.ipcc-nggip.iges.or.jp/public/2006gl/pdf/3_Volume3/V3_3_Ch3_Chemical_Industry.pdf | N2O generation 300 kg/t, +/- 10 % (attributed to the ketone : alcohol ratio of the KA, SRC-10; plant KA feeds, not a pure ketone); catalytic destruction 92.5 % with 89 % utilisation; thermal destruction 98.5 % with 97 % utilisation | not re-read (the site refuses automated download); the values as recorded and sourced in this entry's Tier 1 datasets and benchmarks/oxygenates.yaml (2026-11-05) | D-005, D-008, benchmarks |
| SRC-5 | Ecofys, Fraunhofer ISI, Öko-Institut (2009) EU ETS benchmark study, chapter 6 Adipic acid | German production 2001 to 2007 with abatement 5.6 to 12.7 t CO2-eq/t (GWP 310); EU-27 2007/08 average 10.27 t CO2-eq/t; CO2 of the steam about 0.40 t/t | as recorded in benchmarks/oxygenates.yaml and the Tier 1 README (not re-read) | D-008, D-009, benchmarks |
| SRC-6 | Saygin, D. et al. (2009) IEA Information Paper, Tables 1 and 13 | adipic acid (cyclohexane to adipic acid, our reading): steam 18.5 GJ/t best practice, 25.7 GJ/t Western European average; electricity 0.5 and 1.4 GJ/t; fuel 1.0 and 1.2 GJ/t | as recorded in the Tier 1 datasets (not re-read) | D-009 |
| SRC-7 | Wikipedia, Adipic acid, https://en.wikipedia.org/wiki/Adipic_acid | KA oxidised with nitric acid via a nitrolic acid; N2O about 1 mol per mol adipic acid; glutaric and succinic acid by-products; DuPont/Invista and Rhodia/Solvay convert N2O catalytically; melting point 152.1 C, solubility in water 14, 24 and 1600 g/L at 10, 25 and 100 C; GHS H319 | read; CC BY-SA, facts only | D-005, D-008, D-010, D-013 |
| SRC-8 | The open-source packages chemicals 1.5.2 and thermo 0.6.1 (core's environment), queried 2026-12-03 | formation enthalpies at 298.15 K (kJ/mol): cyclohexanone (l) -271.2, cyclohexanol (l) -348.2, nitric acid (l) -174.1 (CRC), water (l) -285.825 (ATcT), adipic acid (s) -994.3, glutaric acid (s) -960.0, succinic acid (s) -940.5 (CRC), N2O (g) 82.574, NO (g) 91.089, CO2 (g) -393.474 (ATcT); liquid heat capacities at 330 K (ZABRANSKY_SPLINE, CRCSTD, HEOS_FIT); heats of vaporization at 298 K (water 43.99, nitric acid 39.1 kJ/mol); heat of fusion of adipic acid 36.3 kJ/mol; ideal-gas data (process/materials.yaml) | open-source packages; single values with their source (library ADR 0037). Underlying works as the packages name them, none read here: the CRC Handbook, the ATcT tables, Poling et al. 5th ed., Zabransky et al. (1996), Perry's 8th ed. (DIPPR) | materials, reactions, D-009 |
| SRC-9 | processes/cyclohexanone-1, nitric-acid-1, polyamide-66-1 (this library) | cyclohexanone-1's product S19 (99.95 wt%, 510 ppm cyclohexanol, 313 K, 300 kPa(a)); nitric-acid-1's product (60 wt% HNO3, 500 kPa(a)) and its stack emissions in the LCI; polyamide-66-1's feed:AAF | library, internal | D-002, D-014 |
| SRC-10 | WRI/WBCSD GHG Protocol, Calculating N2O Emissions from the Production of Adipic Acid, Version 2.0 (guide, December 2007), https://ghgprotocol.org/sites/default/files/2023-03/Calculating%20N2O%20Emissions%20from%20the%20Production%20of%20Adipic%20Acid_1.pdf | p. 1: the KA is oxidised with nitric acid; the IPCC default of 300 g N2O per kg adipic acid, plus or minus 10 % depending on the ratio of ketone to alcohol, before any abatement | read (pdf text, 2026-12-03); facts only | D-002, D-005 |
| SRC-11 | US 2,844,626 A, J. Kamlet (Goodyear), filed 1955-05-27, granted 1958-07-22: Process for the manufacture of adipic acid, https://patents.google.com/patent/US2844626A/en | the prior art loses 1.6 to 3.5 kg of 100 % HNO3 per kg of adipic acid; the patent's process (oxygen fed to the oxidation to regenerate the nitrogen oxides) consumes 0.5 to 0.75 kg/kg; Example I (cyclohexanol, vanadium) about 0.50 kg/kg, Example II (KA-type oil, copper) about 0.60 kg/kg; the examples' feed figures are not fully consistent | read (Google Patents machine text, 2026-12-03); patent, facts only | D-005, benchmarks |

Searched and not found openly (2026-12-03): the N2O and NOx generation per mol for a pure
cyclohexanone feed; a current plant's nitric acid and KA consumptions per t (SRC-11 is a 1950s
patent's); the per-pass crystallisation and
the reactor's residence time; the off-gas composition at the absorber outlet; the N2O
decomposition reactor's inlet dilution, temperature and catalyst; steam and power of the nitric
acid stage alone. Not read (licensed or not open): Ullmann's Encyclopedia and Kirk-Othmer,
Adipic Acid; Castellan et al. (1991); the LVOC BREF 2017 was not re-read (cited through the Tier 1
entry).

## D-001 Route and boundary (2026-12-03)
Decision: the conventional nitric acid oxidation of KA over copper and vanadium (SRC-1 3.2.2.3,
SRC-2 6.2.2), fed with cyclohexanone (D-002):
- R101: the oxidation reactors in series in a circulating mother liquor;
- C101, R102 + D102: NOx stripped with air and absorbed back to nitric acid;
- X301, R301, M301: catalytic N2O decomposition of the tail gas, with its downtime as a bypass;
- C201, K201, X201, C202: water removed by vacuum distillation, cooling crystallisation, the
  mother liquor recycled with a purge from which the nitric acid is recovered (SRC-3 step a);
- M401, K401, X401, D401: recrystallisation from water and drying.
Boundary: gate to gate, from cyclohexanone, 60 wt% nitric acid, air and water to dried adipic
acid, an effluent, a dibasic acid melt, the treated tail gas and the dryer vent. Outside: the KA
and nitric acid plants (cyclohexanone-1, nitric-acid-1), the steam and cooling water systems,
effluent treatment, the melt's workup, storage.
Reason: this is the route of practically all adipic acid (SRC-1: 98 % of US output from
cyclohexane through KA and nitric acid; SRC-7), its nitric acid stage has open process facts
(SRC-1, SRC-2, SRC-3), and the library has both its feeds as Tier 2 producers.
Rejected:
- Keeping the cyclohexane oxidation inside the boundary, as the Tier 1 datasets did. Its
  per-pass conversion, selectivities, peroxide decomposition, caustic wash and residues have no
  open source beyond the overall KA yield (SRC-1, 75 to 80 mol%); the Tier 1 entry already had to
  close its carbon balance with an ASSUMED residue. A KA-oil entry (cyclohexane oxidation) is left
  for later; it would become a second KA supplier (D-002).
- Other routes named in the literature (air oxidation of KA, butadiene carbonylation,
  cyclohexene oxidation with hydrogen peroxide, bio-based routes): not read, no open plant
  quantities, not commercial at scale.

## D-002 KA source and feeds (2026-12-03)
Decision: the KA is cyclohexanone from `cyclohexanone-1` (gas-phase phenol hydrogenation, 99.95
wt% with 510 ppm(wt) cyclohexanol, 313 K), its product S19 as given; the nitric acid make-up is
`nitric-acid-1`'s 60 wt% acid (SRC-9), at the top of SRC-1's 50 to 60 % and as its plant makes
it. Air and water as assumed in D-007 and D-010.
Reason: both are library producers with closed balances, so the cradle-to-gate chain closes
(phenol from acetone-1, hydrogen from hydrogen-1, ammonia to nitric-acid-1). Phenol hydrogenation
to KA is SRC-1's "lesser-used" route; the reaction section accepts any ketone/alcohol mix (OXL
handles the alcohol). SRC-4's N2O factor is for plant KA feeds; its +/- 10 % is attributed to
the ketone : alcohol ratio (SRC-10), and a pure-ketone feed lies below it on the electron balance
(D-005: 229 kg/t is the maximum for the main reaction on a ketone feed).
Consequences, recorded: a pure-ketone feed generates less N2O per t than KA with its alcohol
(D-005), and it takes less nitric acid. The typical KA of cobalt-catalysed cyclohexane oxidation
has a ketone : alcohol ratio of 1 : 2 (SRC-1), the borate route 1 : 10; with such a feed the
generation would sit near SRC-4's 300 kg/t. A KA-oil entry would make this plant's KA a market.

## D-003 Capacity and operating hours (2026-12-03)
Decision: 12 500 kg/h of adipic acid in the product S33 (design specification SP-RATE), 100 kt/a
at 8000 h/a, ASSUMED.
Reason: a single-train size inside the US plants of SRC-1 (15 to 350 kt/a). The capacity is a
normalisation for the inventory; polyamide-66-1 takes about 5 kt/a, and cyclohexanone-1 (sized
on caprolactam-1) makes less cyclohexanone than this plant uses, so the link is a market link per
kg, not a site balance.

## D-004 Oxidation reactor R101 (2026-12-03)
Decision: a conversion step on the liquid basis, feed 313 K (the adiabatic mix of the recycles,
scripts/balance.py), outlet 343 K (70 C, inside SRC-1's 60 to 80 C, far below SRC-2's runaway
threshold of 150 C), 400/300 kPa(a) (SRC-1: 0.1 to 0.4 MPa). The reactor feed holds 40 mol HNO3
per mol cyclohexanone (design specification SP-NIT on the make-up; SRC-1's 40 : 1, read as
moles, ASSUMED reading). Every mole of ketone is converted: 0.94 to adipic acid (SRC-1's 92 to 96
% for high-purity KA, the midpoint), 0.04 to glutaric and 0.02 to succinic acid with CO2 (the 2 :
1 molar ratio of the acids in SRC-3's mother liquor, ASSUMED). The cyclohexanol of the feed goes
fully to adipic acid (OXL). Copper and vanadium are dissolved catalysts, not components (D-011).
Results: 780 t/h of liquor, 60 t per t of product; the reaction heat, about 16 MW, heats the
liquor by 30 K and 2.0 MW go to cooling water (Q1, core). That the 40 : 1 ratio makes the
reactor nearly adiabatic within SRC-1's temperature window is a consistency check of the
reading. Overall 92.7 mol% of the cyclohexanone ends in the product (the rest: by-products, the
acid in the purge and the second mother liquor).
Rejected: two reactors at different temperatures as separate steps (SRC-1 names a reactor vessel;
plants use stages): one step carries the same balance.

## D-005 Nitrogen chemistry and N2O generation (2026-12-03)
Decision: the main reaction is written with N2O as its only nitrogen product, 4 C6H10O + 6 HNO3
-> 4 C6H10O4 + 3 N2O + 3 H2O (0.75 mol N2O per mol adipic acid); the by-product reactions with NO
(glutaric: 4 NO per mol, succinic: 6). The stoichiometries are ours, element-balanced; SRC-1
gives only "KA + nitric acid -> adipic acid + NOx + water". N2 formation is not modelled (O-2).
Reason: the electron balance. Cyclohexanone to adipic acid takes 3 O (6 electrons); 2 HNO3 to
N2O + H2O give 4 O. With N2O as the only product, a ketone feed generates at most 0.75 mol N2O
per mol adipic acid from the main reaction; cyclohexanol takes 8 electrons, so the alcohol gives
1 mol (SRC-7's "about one to one" is for KA with its alcohol). Even if every electron of the
ketone and its by-products went to N2O, a ketone feed could not exceed about 260 kg/t.
Result: 229 kg N2O generated per t of adipic acid, below SRC-4's 270 to 330 and SRC-2's 291 kg/t
for KA (benchmarks: out of range, with this reason). 229 kg/t is the maximum the main reaction
gives on a ketone feed (0.75 mol per mol); SRC-10 ties SRC-4's +/- 10 % to the ketone : alcohol
ratio of plant KA feeds, not to a pure ketone.
Nitric acid: 674 kg HNO3 per t, against a stoichiometric floor of 647 kg/t for a ketone at 100 %
selectivity (1.5 mol per mol) and about 655 kg/t at this plant's selectivity and recovery; the
rest is the NOx not absorbed and the acid in the effluent, vent and melt. SRC-11's 0.5 to 0.75
kg/kg (a 1950s process with oxygen regeneration of the NOx) brackets it (benchmark); N2 formation
is not modelled (O-2), so 674 kg/t is a lower bound. Writing the main reaction with part of its
nitrogen as NO would lower the N2O further and raise the NOx recycled; with no open split, the
upper bound for the ketone is taken (conservative for the climate result).
Sensitivity: at SRC-4's 300 kg/t (a KA feed) the abated emission is 53 kg/t (D-008).

## D-006 Water removal, crystallisation and the mother liquor (2026-12-03)
Decision: the bleached liquor loses water overhead in a vacuum column C201 (SRC-2: water removed
by vacuum distillation; below the 68.8 wt% azeotrope, SRC-1, water is the distillate, 0.05 % of
the acid overhead, ASSUMED), is cooled to 313 K in K201 and centrifuged; the mother liquor goes
back to the reactor feed, a purge X201 (design specification SP-PUR) holds its glutaric acid at
26.5 wt%, the middle of SRC-3's 23 to 30 %. The purge is evaporated (C202, SRC-3 step a, to 403
K): 96 % of its nitric acid and all its water go back to the reactor feed (ASSUMED so that the
melt keeps about 3 wt% nitric acid and nitrate, as SRC-3's Example 1 feed); the melt leaves as
DBA (D-011).
C201's water fraction (0.0977) and K201's adipic acid fraction (0.1497 per pass) are set by hand
so that the mother liquor holds SRC-3's composition: the result is 31.0 wt% HNO3, 20.4 % water,
26.5 % glutaric, 11.8 % succinic, 10.2 % adipic acid, each inside SRC-3's range, and 60 wt%
nitric acid on its acid and water (SRC-1: 50 to 60 %). A spec cannot vary a recovery (L-1).
The cake holds 0.15 % of the mother liquor (about 6 wt% of the cake), ASSUMED.

## D-007 Bleaching and NOx absorption (2026-12-03)
Decision: the bleacher C101 strips every dissolved gas with compressed air (0.36 kg air per kg
cyclohexanone, ASSUMED so that about 3 mol% O2 remains after the absorber); the absorber R102
oxidises 95 % of the NO with the air's oxygen and absorbs it in process water (0.17 kg per kg
cyclohexanone, ASSUMED) as 54 wt% acid, back to the reactor feed (SRC-1 4.2.1). The 5 % NO not
recovered (ASSUMED) leaves as 3.1 kg NO per t (4.7 kg/t as NO2), between SRC-1's controlled 3.2
to 3.7 and uncontrolled 26.5 kg/t (as NO2). No water vapour or acid mist in the gases.

## D-008 N2O abatement (updated 2027-01-01)

R301 represents redundant, well-maintained catalytic trains. Both cases destroy 92.5 % of
the N2O treated (SRC-4, IPCC 2006 catalytic default, 2 N2O -> 2 N2 + O2). For `design`,
97 % availability is **ASSUMED** by analogy with SRC-4's thermal destruction availability.
Redundancy allows maintenance while another train treats the gas. Actual uptime remains
open (O-4). The `ipcc-tier-1` sensitivity retains SRC-4's catalytic availability of 89 %.
At constant production X301 sends 3 % or 11 % of S13 to bypass S14 on an annual basis.
Recalculate those flows if throughput changes. R301 supplies C201 with 1.08 or 0.99 MW
of recovered heat respectively after cooling the gas to 473 K.

D-005 gives 229 kg N2O/t for cyclohexanone in both cases. Multiplying by
(1 − availability × 0.925) gives 23.5 kg/t emitted in design and 40.5 kg/t in the
sensitivity. At AR6 GWP100 273, including direct CO2, the partial foreground results
are 6.45 and 11.07 t CO2-eq/t of dried product. Purchased inputs remain gaps here.

At SRC-5's GWP of 310, N2O alone contributes 7.29 and 12.54 t CO2-eq/t, both inside
the German 2001–2007 range of 5.6–12.7, with the sensitivity near the upper end.
Even the design's direct emissions exceed the EU ETS adipic acid allocation benchmarks
of 2.79 allowances/t ([Commission Decision 2011/278/EU, Annex I](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32011D0278))
and 2.12 allowances/t for 2021–2025 ([Commission Implementing Regulation (EU) 2021/447,
Annex](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32021R0447)).
These allocation values serve as scale checks only. They do not measure plant uptime.
Even continuous operation at 92.5 % destruction leaves about 17 kg N2O/t (4.7 t CO2-eq/t).

What is and is not modelled:
- modelled: the catalytic decomposition at the stated availability, its heat, the NOx and CO2 passing
  through it;
- not modelled: thermal decomposition (reduction with fuel), recycling the N2O to nitric acid or
  using it as an oxidant, the dilution of the 39 mol% N2O feed by recycled product gas that real
  units use to hold the bed temperature (it does not change the balance), a DeNOx stage, the
  decomposition catalyst (O-3).
Sensitivity (same generation, 229 kg/t): unabated 229 kg/t (62.5 kg CO2-eq/kg); catalytic at 98 %
availability 21.4 kg/t; thermal destruction at SRC-4's defaults (98.5 % at 97 %) 10.2 kg/t (2.8 kg
CO2-eq/kg).
Rejected: thermal destruction as the design case: the catalytic route is the one SRC-7 names for
the large producers and the one the Tier 1 entry and polyamide-66-1's link assumed.

## D-009 Energy balance (2026-12-03)
Decision: core writes the conversion duties: Q1 (R101) and Q2 (R102) on the liquid basis from
the formation enthalpies at 298.15 K and the liquid heat capacities of process/materials.yaml
(the acids as solids in their standard state, the gases as ideal gases; heats of solution of the
acids and of dilution of nitric acid not counted, ASSUMED), Q3 (R301) on the ideal-gas elements
basis. scripts/balance.py gives every other duty (Q4 to Q11, P1 to P3) and the mixers' and
compressor's temperatures on constant liquid heat capacities, heats of vaporization at 298 K and
ideal-gas heat capacities; crystallising and dissolving adipic acid take its heat of fusion as a
stand-in for its heat of solution (ASSUMED). ASSUMED parameters: C201 reflux 0.5 and top 318 K
(10 kPa(a)), dryer efficiency 0.65, liquor pumps 400 kPa at 0.70, centrifuges 150 kW, dryer fans
60 kW, compressor efficiency 0.75. LP steam at 450 kPa(a).
Result per t of adipic acid: 1579 kWh LP steam (water column 1330 after 86 from R301, purge
evaporator 32, dissolver 184, dryer 33), 38 kWh electricity, 3130 kWh to cooling water (the
crystalliser K201 1424, the water column's condenser 1268, the reactors 158).
Benchmarks: SRC-6's 18.5 to 25.7 GJ/t steam (5140 to 7140 kWh/t) cover cyclohexane to adipic
acid; this plant's nitric acid stage needs about a quarter of that. SRC-5's 0.40 t CO2/t for the
steam of the adipic acid installation corresponds to about 1.8 to 2.0 MWh of gas-fired steam (our
reading, with 0.2 t CO2/MWh of fuel and a 90 % boiler) and is near this result; no open source
gives the nitric acid stage's energy on its own, so the energy KPIs keep no_open_reference.
The water column dominates: every kg of water that enters the loop (60 wt% acid, the absorber
water, the second mother liquor) is boiled out once.

## D-010 Recrystallisation and drying (2026-12-03)
Decision: the crude cake is dissolved at 363 K in demineralised water (0.85 kg per kg
cyclohexanone, ASSUMED, giving 44 wt% adipic acid, below SRC-7's solubility of 1600 g/L at 100 C)
with half of the second mother liquor, cooled to 303 K (K401: 95 % of the adipic acid
crystallised, about 3.8 wt% left, near SRC-7's 24 g/L at 25 C; 2 % of the liquor with the cake,
ASSUMED); the other half returns to the oxidation loop. The dryer D401 evaporates the cake's
water and nitric acid (ASSUMED all of the acid). Product: 99.87 wt% adipic acid, 0.09 wt%
glutaric and 0.04 wt% succinic acid; metals, colour and nitrogen compounds are not modelled.

## D-011 Preliminary LCI (2026-12-03)
`lca/lca.yaml`, written with `cheme assess lca --write`, per kg of product. The entry's own
lca/mappings.yaml links the cyclohexanone to `cyclohexanone-1` and the 60 wt% acid to
`nitric-acid-1` (kg of solution), the LP steam as heat and both waters to deionised water; the
shared lci/mappings.yaml links power, cooling water and the effluent. The tail gas and the dryer
vent are emissions counted by their components (N2O, NO, CO2, HNO3 to air; N2, O2, H2O free).
Gaps: the dibasic acid melt (71.5 g/kg: its workup by cation exchange and sale, SRC-3, or
incineration is not chosen; about 1.6 kg CO2 per kg if burned, not counted) and the copper and
vanadium make-up (a consumable of 4790 kg/a, ASSUMED 95 % recovery of the metals SRC-3's melt
holds, O-3). Cut with no amount: the N2O decomposition catalyst. Not inventoried (emission
exclusions): fugitive NOx, the tank fume sweep (SRC-2: 1.3 kg N2O, 0.81 kg NOx per t), adipic
acid dust (SRC-2: 0.5 kg/t after baghouses, no particle size).

## D-012 Equipment and materials (2026-12-03)
Decision: the equipment list holds the PFD's items with ASSUMED design conditions (highest
operating value + 10 %, at least + 2 bar; + 25 K) and first-choice materials: nitric-acid-grade
stainless steel for the liquor, titanium for the purge evaporator (hot concentrated acid with
dicarboxylic acids), high-temperature alloy for R-301. Not sized.

## D-013 Hazards (concept screen, 2026-12-03)
- **Runaway oxidation.** The oxidation is strongly exothermic and can run away above 150 C
  (SRC-2). The design rests on the 40 : 1 acid ratio (the liquor heats 30 K) and the cooling
  (Q1); a KA feed stop on high temperature and loss of circulation is the first trip to define.
  Organic accumulation in hot concentrated nitric acid (the purge evaporator at 403 K) is a
  second runaway source: SRC-3's decomposition step shows nitrogen compounds and oxalic acid
  decompose there.
- **Toxic gases.** NO/NO2 in the bleacher, absorber and tail gas; N2O is an asphyxiant and
  oxidiser at 39 mol% in the tail gas (supports combustion).
- **Corrosion.** Hot nitric acid with dissolved copper and vanadium.
- **Dust.** Adipic acid dust (dryer, storage) is combustible; baghouses (SRC-2) and ATEX zoning at
  basic engineering. Eye irritant (SRC-7, H319).
- **N2O decomposition.** Highly exothermic; undiluted feed would overheat the bed (D-008).

## D-014 Links, the Tier 1 datasets and the consumer (2026-12-03)
- The two hand-written Tier 1 datasets (`lca/datasets/adipic-acid-ka-nitric-*.yaml`, cyclohexane
  via KA oil, abated and unabated) are removed: the flowsheet dataset replaces them, and the
  library keeps one dataset per design case. Their sourced numbers (EPA yields, IEA energy,
  AP-42 emissions, IPCC defaults) stay in git history and in SRC-1 to SRC-6 here; the unabated
  case is the sensitivity of D-008.
- `polyamide-66-1`'s feed:AAF linked the abated Tier 1 dataset; it now links this entry's
  `lca/dataset.yaml`, product:PROD, kg for kg (its DESIGN.md D-012 and PROGRESS.md say so).
- No other library entry maps adipic acid.

## Core features used (cheme-as-code 1.13.0)
- Design specifications with tears, solved together (core ADR 0070): SP-RATE on the cyclohexanone
  (air, absorber water and dissolving water follow it), SP-NIT on the nitric acid make-up (a
  ratio target on the reactor feed, itself a tear), SP-PUR on the purge split; tears S05 and S29
  (core ADR 0060); 20 sweeps.
- Component separators (`recovery:`) for C101, D102, C201, K201, C202, K401, D401.
- Conversion steps with core's duties: R101 and R102 on the liquid basis (`liquid_heat_capacity`,
  `heat_of_reaction`), R301 on the ideal-gas elements basis (core ADR 0059), R301's heat routed to
  C201 through `energy_port`.
- The balance-output contract (library ADR 0027) for scripts/balance.py.

## Core limits (L-n)
- **L-1: a design spec cannot vary a recovery share.** C201's water fraction and K201's adipic acid
  fraction were set by hand (two iterations) for the mother liquor's water and adipic acid. Same
  limit as tert-butanol-1 L-3; commented on core#401 with this case.
- **L-2: no property package for nitric acid, water and dicarboxylic acids, and no solid phase.**
  The crystals are counted on the liquid basis; heats of solution and dilution are not counted;
  the script's constant heat capacities stand in (D-009).
- **L-3: no column, crystalliser or dryer duty model for these liquors.** The duties of C201,
  K201, C202, M401, K401 and D401 come from scripts/balance.py.
- **L-4: no operating-time weighting.** Each steady case represents downtime with a bypass
  splitter so that the LCI carries the yearly average. A
  flowsheet cannot state two operating modes (abatement on and off) and weight them by time into
  one LCI; opened as core#406.

## Open inputs (O-n)
- **O-1:** the per-pass crystallisation, the mother liquor's temperature and the reactor's
  residence time (no open source; the mother liquor composition is SRC-3's).
- **O-2:** N2 formed from the nitric acid (SRC-1 names it, no open quantity): the nitric acid
  make-up is a lower bound.
- **O-3:** the copper and vanadium loss per t and the N2O decomposition catalyst (type, volume,
  life).
- **O-4:** a current, open availability and destruction factor for N2O abatement at EU plants
  (design availability ASSUMED, D-008).
- **O-5:** the split of the ketone's reduced nitrogen between N2O and NO for a pure-ketone feed
  (D-005).
