# Design decisions

Granular diammonium phosphate (DAP) from wet-process phosphoric acid and liquid ammonia, library
issue ChemE-as-Code/process-library#1641. Concept stage: route and boundary, design basis, a PFD
whose every stream comes from a balance script (`scripts/balance.py`, library ADR 0027), closed
mass, component and element balances, preliminary gate-to-gate LCI. One entry per decision: what
was decided, why, what was rejected, what it assumes. The numbers live in the YAML files
(`process/*.yaml`, `lca/lca.yaml`) and `scripts/balance.py`; this file keeps the reasons. Run of
2026-12-17 (cheme-as-code 1.17.0).

**Open sources only.** Everything here comes from the US EPA AP-42, the EFMA/Fertilizers Europe
BAT booklet No. 8, the LVIC-AAF BREF, US patents read on Google Patents, an OSTI record and the
open `chemicals`/`thermo` packages. No encyclopedia, licensed database or value derived from one
is used. Facts are restated in our own words; no table, figure or text is copied.

## Source register

| id | source | locator | used for |
|---|---|---|---|
| SRC-1 | US EPA (1993) AP-42 section 8.5.3 Ammonium phosphates, https://www.epa.gov/sites/default/files/2020-09/documents/8.5.3_ammonium_phosphate.pdf | 8.5.3.2 process description (p. 8.5.3-1), 8.5.3.3 emissions and controls (p. 8.5.3-4), Table 8.5.3-1 | slurry water about 22 %, the ammonia split between reactor and granulator, scrubber acid of 20 to 30 % P2O5, control efficiencies (NH3 94 to 99 %, PM 75 to 99.8 %, F 74 to 94 %), controlled total-plant factors 0.02 kg F, 0.34 kg PM, 0.07 kg NH3 per t of product, granules 1 to 4 mm (D-005, D-009) |
| SRC-2 | EFMA (2000) BAT booklet No. 8, Production of NPK fertilizers by the mixed acid route, https://www.fertilizerseurope.com/wp-content/uploads/2019/08/Booklet_8_final.pdf | 4.2.1, 4.3.1 (pp. 19 to 20), 8.1 (p. 26) | drying energy and electricity of the pipe-reactor (320 MJ/t, 30 kWh/t) and drum-ammoniation (300 MJ/t, 33 kWh/t) examples, BAT values to air (NH3 0.2, F 0.02, dust 0.2 kg/t) (D-008, D-010, benchmarks) |
| SRC-3 | European Commission JRC (2007) LVIC-AAF BREF, https://eippcb.jrc.ec.europa.eu/sites/default/files/2019-11/lvic_aaf.pdf | 7.2.6 (p. 287), 7.2.9 (p. 289), Table 7.9 (p. 305), Table 7.14 (p. 321) | dryer inlet about 320 C for NPK, most of the rock's fluorine stays in the fertiliser, cooler electricity, BAT-AELs (D-004, D-008) |
| SRC-4 | TVA, US 4,619,684 A (1986), https://patents.google.com/patent/US4619684A/en | background and the plant-scale test (Google Patents prints no column numbers) | 18-46-0 grade; pre-neutraliser process recycle 5 to 6 and drying 3 to 4 x 10^5 Btu/ton; granulator discharge 212 F and NH4/P 1.92; scrubber liquor 0.80; about 19 % ammonia loss; product about 1 % water; a 50 t/h plant at about 150 000 Btu/ton (D-005, D-007, D-008) |
| SRC-5 | US 4,758,261 A, https://patents.google.com/patent/US4758261A/en | Table II footnote; Tables II and III | heats of reaction per lb of NH3 (2731 to MAP solution, 2083 from MAP to DAP); ammonia evolution 13 to 30 % (D-004, D-005) |
| SRC-6 | US 6,241,796 B1, https://patents.google.com/patent/US6241796B1/en | description, Example B, Table 12 | pre-neutraliser NH4/P about 1.45, Example B slurry at 240 F with 13.5 % water, product about 18 % N, 46.6 % P2O5, 1 % water (D-005, D-006) |
| SRC-7 | US 3,954,942 A, https://patents.google.com/patent/US3954942A/en | description | pre-neutraliser slurry of about 20 % moisture (D-006) |
| SRC-8 | Achorn and Balay (1980), OSTI 5483979, https://www.osti.gov/biblio/5483979 | abstract | wet-acid impurities (Fe, Al, Mg, F) lower the DAP grade and need slurry N:P above 1.4 (D-003) |
| SRC-9 | `chemicals` 1.5.2 and `thermo` 0.6.1 (MIT) | formation enthalpies (CRC, ATcT), heat capacities, heats of vaporization, vapour pressure of water | scripts/balance.py (D-004, D-008) |
| SRC-10 | the library: phosphoric-acid-1 (stream S33), ammonia-1 (stream S60) | flowsheets | the feeds (D-003) |

## D-001 Route and boundary (2026-12-17)
Decision: granular DAP by the TVA tank pre-neutraliser process: acid and ammonia to an ammonium
phosphate slurry in an agitated tank, the slurry and more ammonia onto a rolling bed of recycle in
a rotary ammoniator-granulator, a co-current rotary dryer on natural-gas-fired hot gas, screens, a
crusher, a rotary cooler; a venturi and packed acid scrubber and a water tail-gas scrubber whose
liquor all returns to the pre-neutraliser. Boundary: acid, ammonia, process water, natural gas, air
and power in; uncoated granules to coating and storage and the scrubbed gases to the stack out.
Reason: the route AP-42 8.5.3 and the TVA patents describe in most detail (SRC-1, SRC-4), with
every parameter the balance needs from an open source.
Rejected: the pipe reactor and the pipe-cross reactor (less drying fuel, EFMA 4.2; kept as
variants, I-05); MAP as a second product (see D-012).
Assumes: coating, storage and loading outside the boundary; cyclones before the scrubbers not
drawn (their dust goes back with the liquor anyway).

## D-002 Capacity and product (2026-12-17)
Decision: 400 kt/a, 50 t/h in 8000 h/a; product with 1.0 wt% water at 323 K (stream S25). ASSUMED
capacity and hours.
Reason: a single-train size of the order of SRC-4's 50 t/h plant; product moisture as SRC-4 (0.95 %)
and SRC-6 (0.99 %).
Rejected: a 120 t/h world-scale train (SRC-4 mentions one, but its balance would be the same).

## D-003 Feeds and where the acid's impurities go (2026-12-17)
Decision: the merchant acid of phosphoric-acid-1 as its flowsheet gives it (54.0 % P2O5: 74.56 wt%
H3PO4, 3.86 % H2SO4, 1.28 % H2SiF6, the rest water) at 318 K, and the refrigerated liquid ammonia
of ammonia-1 at 240 K, fed liquid. All of the acid's impurities end up in the product: the sulfate as
ammonium sulfate (4.8 wt%), the fluorosilicic acid as ammonium fluorosilicate (1.4 wt%), and the
fluorine that hydrolyses and is scrubbed back as ammonium fluoride (D-004).
Reason: a solids route has no purge, and the sources (SRC-3 7.2.9, SRC-8) put the acid's impurities
into the fertiliser.
Consequence (the grade question of the issue): phosphoric-acid-1's acid carries no Fe, Al, Mg or
Ca, so the granules analyse 20.3 % N and 50.3 % P2O5, above the nominal 18-46-0 (SRC-4). Real wet
acids carry several percent of metal phosphates that stay in the product as citrate-soluble
compounds and take the grade down to 18-46 (SRC-8); this plant meets 18-46-0 with margin only
because its feed acid is idealised (I-02).
Assumes: ammonia as pure NH3 (ammonia-1's product is 99.98 mol%); no steam vaporiser (liquid feed,
whose cold is taken from the heat of reaction).

## D-004 Chemistry and heats of reaction (2026-12-17)
Decision: seven reactions (process/reactions.yaml): H3PO4 to MAP, MAP to DAP, H2SO4 to ammonium
sulfate, H2SiF6 to ammonium fluorosilicate, the hydrolysis of H2SiF6 to SiO2 and HF, HF to NH4F,
and methane's combustion. Heats: MAP and DAP from SRC-5 per lb of ammonia; ammonium sulfate and
fluoride from the CRC formation enthalpies in `chemicals`; the fluorosilicate's ASSUMED twice the
MAP reaction's (no open formation enthalpy of the acid in solution read); the hydrolysis ASSUMED
zero. Fluorine: the HF leaving R-101 is set so that the stack, after an ASSUMED 90 % fluoride
removal (inside AP-42's 74 to 94 %), carries AP-42's controlled 0.02 kg F per t: 0.2 kg F per t
hydrolyses (about 2 % of the acid's fluorine), the rest stays in the product (SRC-3 7.2.9).
Assumes: no fluorine leaves the dryer or the granulator (it is all in R-101's vapour); the HF the
scrubbers take returns to R-101 and is neutralised there.

## D-005 Ammoniation ratios and ammonia losses (2026-12-17)
Decision: NH4/P 1.45 in the slurry (SRC-6) and 1.92 in the granules (SRC-4 Table I); 3 % of R-101's
ammonia leaves with its vapour (ASSUMED); 20 % of all ammonia fed leaves R-101 and R-201 with the
gases and is scrubbed back (ASSUMED within SRC-5's 13 to 30 %, near SRC-4's 19 %); the stack keeps
AP-42's 0.07 kg NH3 per t. Ammonia need: 0.247 kg per kg of product.
Assumes: the free acid all goes to MAP before any DAP forms; the 6.5 wt% MAP left in the granules
is what a ratio of 1.92 means.

## D-006 Pre-neutraliser R-101 (2026-12-17)
Decision: adiabatic tank, slurry and vapour at 389 K (SRC-6 Example B, about 240 F), slurry with 20
wt% water (SRC-7; AP-42 gives 22 %); its energy balance gives the water boiled off (9.4 t/h), and the
scrubber liquor brings the water the slurry needs. Pressure atmospheric (ASSUMED).
Assumes: heats of solution and dilution zero (D-008).

## D-007 Granulation loop (2026-12-17)
Decision: recycle 5 kg per kg of product (SRC-4: 5 to 6 for the pre-neutraliser process), oversize
10 % of the screen feed (ASSUMED), granules and gas leave R-201 at 373 K (SRC-4 Table I, 212 F),
ventilation air 0.40 kg per kg of product (ASSUMED). R-201's energy balance gives the water it boils
off (1.1 t/h). Screens and crusher pass their feed unchanged.

## D-008 Dryer, cooler and the energy balance (2026-12-17)
Decision: hot gas at 593 K from natural gas (taken as methane) burnt with air and diluted (SRC-3
7.2.6: about 320 C for NPK, ASSUMED to apply); granules leave the dryer at 363 K and its exhaust at
368 K, the cooler takes the product to 323 K with ambient air leaving at 343 K (all ASSUMED). The
dryer's energy balance gives the fuel: 10.0 g CH4 per kg, 500 MJ/t (LHV), 555 MJ/t (HHV).
Properties: heat capacities and the heat of vaporization of water from `thermo` 0.6.1; MAP's heat
capacity taken as DAP's per kg, H2SiF6's as H2SO4's, dissolved HF's as water's (ASSUMED: no open value
read); the heats of solution and dilution of the salts are zero (ASSUMED).
Check against the sources: 500 MJ/t is 8 % above SRC-4's 349 to 465 MJ/t and well above its 50 t/h
plant's 175 MJ/t and EFMA's 300 MJ/t (an NPK). The value is not tuned. Sensitivities of the balance
(build/ scratch runs, not committed): slurry water 13.5 / 20 / 22 wt% gives 203 to 296 / 462 to 555
/ 550 to 643 MJ/t over ammonia evolved 13 to 30 % (base 500 at 20 wt% and 20 %); hot gas 523 / 673 K gives 554 / 468; dryer exhaust 358 /
378 K gives 474 / 528; ventilation air 0.2 / 0.8 kg/kg gives 480 / 539. The slurry water governs;
real plants run drier slurries or recover the granulator's heat better than this balance (I-01).
Share of the energy resting on assumptions: natural gas is 81 % of the plant's purchased energy
(139 of 172 kWh/t); it is calculated, but on ASSUMED dryer temperatures and heats of solution, so
the fuel figure spans roughly -60 % / +30 % over the sourced slurry-water and ammonia-evolution
ranges. The electricity (19 %) is a sourced total (D-010) whose split is ASSUMED.

## D-009 Scrubbing and emissions (2026-12-17)
Decision: the four gases (R-101 vapour, R-201 gas, dryer exhaust, cooler air) pass one acid scrubber
A-401 fed with 51 % of the acid at NH4/P 0.80 in its liquor (SRC-4 Table I), then a water tail-gas
scrubber A-402; all liquor goes to R-101 (no liquid effluent). The two are balanced as one adiabatic
saturator at 95.5 kPa(a) (334.8 K). The stack carries AP-42's controlled total-plant factors (SRC-1
Table 8.5.3-1): 0.07 kg NH3, 0.02 kg F (as HF) and 0.34 kg of dust per t; dust made in the loop
1.7 t/h, split 15 / 60 / 25 % between granulator, dryer and cooler (ASSUMED), 99 % removed (ASSUMED
within AP-42's 75 to 99.8 %). SO2 is not modelled (the gas carries no sulfur).
Assumes: the stack's dust is the product's composition (the cooler's dust with its moisture); the
scrubber liquor stays fluid at 42 wt% water (not checked against solubility, I-03).

## D-010 Electricity (2026-12-17)
Decision: 33 kWh/t in all (SRC-2 4.3.1, drum ammoniation of an NPK, ASSUMED to apply to DAP): the fan
K-401 from its gas volume (60 m3/s) and pressure rise (7.5 kPa) at 70 % efficiency (ASSUMED), 12.9
kWh/t; the rest split 30 / 30 / 15 / 25 % between the granulator, dryer, cooler and the screens,
crusher and conveyors (ASSUMED). Pressures of the gas train ASSUMED.

## D-011 Preliminary LCI (2026-12-17)
Decision: gate-to-gate LCI of the design case per kg of product (`cheme assess lca --write`), GLO,
cut-off: the acid linked to phosphoric-acid-1 (product:MGA, by mass of 54 % solution), the ammonia to
ammonia-1, natural gas and water to the shared entries, electricity by the shared mapping; air,
nitrogen, oxygen and water vapour free; CO2 fossil; NH3 and HF elementary emissions to air; the dust,
counted by the product's components, mapped to the shared dust entry of an ammonium phosphate
granulation plant with a wet scrubber (AP-42 8.5.3's size distribution). Gaps declared, not zeroed:
the air heater's NOx and CO, fugitive ammonia, storage vents, the coating agent and the real acid's
metals.

## D-012 MAP as a variant, not a second product (2026-12-17)
Decision: monoammonium phosphate is recorded as a variant, not modelled. The same plant makes MAP by
running the pre-neutraliser near NH4/P 0.6 or 1.4 (where the slurry is fluid) and the granulator near
1.0 (SRC-2 2.1.1 gives MAP at N/P 1.00), with little ammonia in the granulator and less ammonia
loss. Reason: a MAP campaign is a second operating case of the same flowsheet with other ratios and
other water, not a co-product of the DAP case, and nothing in the balance supports splitting one
plant's output between the two. A second case would need its own slurry water and dryer data; no
open MAP plant figure was read (I-05).

## D-013 Family, benchmarks and market (2026-12-17)
Decision: family fertilizers; KPIs in benchmarks/fertilizers.yaml: drying fuel (SRC-4, two
references; the dataset is out of range and says why), electricity (SRC-2, not independent), ammonia,
fluoride and dust to air (SRC-2 8.1 BAT values; dust out of range, AP-42's US factor being above
EFMA's BAT value). Registry grade `diammonium-hydrogen-phosphate/fertilizer-granular`; GLO market
with this plant as the single supplier, share 1.0 ASSUMED (markets/diammonium-hydrogen-phosphate.yaml).

## D-014 Consumer links (2026-12-17)
Decision: cyanocobalamin-1 takes diammonium phosphate (feed:DAPF) by the substance slug; in the Atlas
build it links to the market of the new grade with a "note" compatibility (fertiliser granules
for a fermentation medium: a real plant would buy a purer grade). npk-fertilizers-1 does not take MAP
or DAP (it makes its MAP inside), so it gets no link. The shared LCI mapping of cyanocobalamin-1
(lci/mappings.yaml) is left unchanged.

## ASSUMED values (summary)

Capacity and hours (D-002); ammonia slip of R-101 3 %, ammonia evolved 20 % (D-005); oversize 10 %,
ventilation air 0.40 kg/kg (D-007); hot gas 593 K (a BREF NPK value applied), dryer outlets 363 and
368 K, product 323 K, cooling air out 343 K, air composition without argon and humidity (D-008);
heat capacities of MAP, H2SiF6 and dissolved HF by alias, heats of solution zero, the fluorosilicate's
heat of reaction, the hydrolysis heat zero (D-004, D-008); fluoride removal 90 %, dust removal 99 %,
dust split (D-009); all gas-train pressures, fan efficiency 70 %, the drive split and the
applicability of EFMA's 33 kWh/t to DAP (D-010); natural gas as methane; the market share 1.0 (D-013).
In all 24 ASSUMED parameters against 20 sourced ones; the balance calculates 13 results from them
(acid and ammonia rates and splits, the waters boiled off, the liquor, the fuel and combustion air,
the cooling air, the scrubber temperature, the make-up water, the stack temperature, the fan power).

## Open items

- I-01 Drying fuel: 500 MJ/t against 175 to 465 MJ/t in the sources. Read an open slurry-water and
  dryer figure of a modern DAP plant, or add the heats of solution and the recirculation of the
  cooler air to the dryer (EFMA 4.1), before using the fuel figure.
- I-02 Grade: model the real acid's Fe, Al, Mg and Ca (phosphoric-acid-1 does not carry them) and
  check that the granules still reach 18-46-0; until then the product is richer than any real DAP.
- I-03 Scrubber liquor: check the solubility of the MAP-rich liquor at 42 wt% water and 335 K, and
  whether the 51 % acid share to the scrubbers is practical (sources give the scrubber acid only as
  20 to 30 % P2O5).
- I-04 Fluorine: the share of the acid's fluorine that volatilises in R-101, R-201 and the dryer was
  not found in an open source; the model sets it from the stack factor and an ASSUMED 90 % removal.
  Fluoride recovery as fluorosilicic acid is not modelled.
- I-05 Ammonia scrubbing: the ammonia evolved (20 %) and its recovery are ASSUMED; the pipe reactor and
  the MAP case (D-012) are not modelled.
- I-06 Air heater NOx and CO, SO2 from fuel oil, fugitive ammonia and storage vents are gaps in the
  LCI (lca/lca.yaml emission_exclusions).
- I-07 No equipment sizing, P&ID or HAZOP at the concept stage (no P&IDs by the issue's scope).
