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
open-source `chemicals`/`thermo` packages. No encyclopedia or licensed database was read. Handbook
values (CRC Handbook, Perry's, TRC tables) enter only as single facts through the packages that
bundle them, with the package, method and underlying work named and those works not read (SRC-9,
library ADR 0037). Facts are restated in our own words; no table, figure or text is copied.

## Source register

| id | source | locator | used for |
|---|---|---|---|
| SRC-1 | US EPA (1993) AP-42 section 8.5.3 Ammonium phosphates, https://www.epa.gov/sites/default/files/2020-09/documents/8.5.3_ammonium_phosphate.pdf | 8.5.3.2 process description (p. 8.5.3-1), 8.5.3.3 emissions and controls (p. 8.5.3-4), Table 8.5.3-1 | slurry water about 22 %, the ammonia split between reactor and granulator (about 70/30, compared in D-005), scrubber acid of 20 to 30 % P2O5, control efficiencies (NH3 94 to 99 %, PM 75 to 99.8 %, F 74 to 94 %), controlled total-plant factors 0.02 kg F, 0.34 kg PM, 0.07 kg NH3 per t of product, granules 1 to 4 mm (D-005, D-009) |
| SRC-2 | EFMA (2000) BAT booklet No. 8, Production of NPK fertilizers by the mixed acid route, https://www.fertilizerseurope.com/wp-content/uploads/2019/08/Booklet_8_final.pdf | 4.2.1, 4.3.1 (pp. 19 to 20), 8.1 (p. 26) | drying energy and electricity of the pipe-reactor (320 MJ/t, 30 kWh/t) and drum-ammoniation (300 MJ/t, 33 kWh/t) examples, BAT values to air (NH3 0.2, F 0.02, dust 0.2 kg/t) (D-008, D-010, benchmarks) |
| SRC-3 | European Commission JRC (2007) LVIC-AAF BREF, https://eippcb.jrc.ec.europa.eu/sites/default/files/2019-11/lvic_aaf.pdf | 7.2.6 (p. 287), 7.2.9 (p. 289), Table 7.9 (p. 305), Table 7.14 (p. 321) | dryer inlet about 320 C for NPK, most of the rock's fluorine stays in the fertiliser, cooler electricity, BAT-AELs (D-004, D-008) |
| SRC-4 | TVA, US 4,619,684 A (1986), https://patents.google.com/patent/US4619684A/en | background and the plant-scale test (Google Patents prints no column numbers) | 18-46-0 grade; pre-neutraliser process recycle 5 to 6 and drying 3 to 4 x 10^5 Btu/ton; the plant test fed gaseous ammonia at 80 F to the pre-neutraliser and the granulator from a steam-heated vaporiser (Table I, Table III, the test's text); granulator discharge 212 F and NH4/P 1.92; scrubber liquor 0.80; about 19 % ammonia loss; product about 1 % water; a 50 t/h plant at about 150 000 Btu/ton (D-005, D-007, D-008) |
| SRC-5 | US 4,758,261 A, https://patents.google.com/patent/US4758261A/en | Table II footnote; Tables II and III | heats of reaction per lb of NH3 (2731 to MAP solution, 2083 from MAP to DAP); ammonia evolution 13 to 30 %; drying heat of the pre-neutraliser process about 4 x 10^5 Btu/ton (background) against 0 to 4.7 x 10^5 Btu/ton in its pipe-reactor runs (D-001, D-004, D-005) |
| SRC-6 | US 6,241,796 B1, https://patents.google.com/patent/US6241796B1/en | description, Example B, Table 12 | pre-neutraliser NH4/P about 1.45, Example B slurry at 240 F with 13.5 % water, the granulator's heat of reaction boiling off most of the slurry's water, product about 18 % N, 46.6 % P2O5, 1 % water; Table 12's feed acid analysis, as we read it about 1.8 % Fe2O3, 1.35 % Al2O3 and 1 % MgO at about 39 % P2O5 (D-003, D-005 to D-007) |
| SRC-7 | US 3,954,942 A, https://patents.google.com/patent/US3954942A/en | description | pre-neutraliser slurry of about 20 % moisture (D-006) |
| SRC-8 | Achorn, F. P., Dillard, E. F., Frazier, A. W. and Salladay, D. G. (1980) Effect of impurities in wet-process phosphoric acids on DAP grades, OSTI 5483979, https://www.osti.gov/biblio/5483979 | abstract | calcium, then iron, is the main cause of DAP grade deficiency, magnesium and aluminium matter less; the acid's Fe2O3 and F govern the citrate-insoluble P2O5; the slurry to the granulator needs N:P above 1.4 (D-003, D-005) |
| SRC-9 | `chemicals` 1.5.2 (MIT), queried 2026-12-17: formation enthalpies by method `CRC` (its packaged CRC Handbook of Chemistry and Physics table; the handbook, a licensed book, not read here) and `ATCT_G` (Active Thermochemical Tables) | DAP(s) -1566.9, (NH4)2SO4(s) -1180.9, NH4F(s) -464.0, H3PO4(l) -1271.7, H2SO4(l) -814.0 kJ/mol (CRC); NH3(g) -45.9, HF(g) -273.3 kJ/mol (CRC); CH4 -74.534, CO2 -393.474, H2O(l) -285.825 kJ/mol (ATcT) | open-source package queried; single values, facts only; not open data (library ADR 0037). Used for the heats of R_AS, R_NH4F, R_COMB and DAP's solidification in scripts/balance.py (D-004, D-008) |
| SRC-9a | `thermo` 0.6.1 (MIT), queried 2026-12-17: the methods it selects for the CAS numbers of scripts/balance.py, each with its underlying work, none of them read here | heat capacities of solids: DAP, ammonium fluorosilicate and NH4F `CRCSTD` (CRC Handbook), (NH4)2SO4 `PERRY151` (Perry's Chemical Engineers' Handbook), SiO2 `WEBBOOK_SHOMATE` (NIST Chemistry WebBook); of liquids: water `HEOS_FIT` (thermo's fit to CoolProp's reference equation of state), H3PO4 `WEBBOOK_SHOMATE` (NIST WebBook), H2SO4 `CRCSTD` (CRC Handbook); of gases: HF `TRCIG` (TRC Thermodynamic Tables), N2, O2, CO2, H2O, NH3 and CH4 `HEOS_FIT` (CoolProp); heats of vaporization of water and ammonia `HEOS_FIT` (CoolProp); vapour pressure of water `IAPWS_PSAT` (IAPWS-IF97) | open-source package queried; single values, facts only; not open data (library ADR 0037). Used in scripts/balance.py for every sensible heat and the water's and ammonia's latent heats (D-006 to D-009) |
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
Rejected: the pipe reactor and the pipe-cross reactor (can run with less drying fuel: SRC-5 puts
the pre-neutraliser process at about 4 x 10^5 Btu of drying per ton and its pipe-reactor runs at 0
to 4.7 x 10^5; kept as variants, I-05); MAP as a second product (see D-012).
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
of ammonia-1 at 240 K, fed liquid to both reactors with no vaporiser. All of the acid's impurities
end up in the product: the sulfate as ammonium sulfate (4.8 wt%), the fluorosilicic acid as
ammonium fluorosilicate (1.4 wt%), and the fluorine that hydrolyses and is scrubbed back as ammonium
fluoride (D-004).
Reason: a solids route has no purge, and the sources (SRC-3 7.2.9) put the acid's impurities into
the fertiliser. Liquid feed keeps the plant free of a vaporiser and a steam supply.
Liquid ammonia, a deviation from the sources (ASSUMED): the plant of SRC-4, whose drying heat is
the benchmark (D-013), fed gaseous ammonia at 80 F to its pre-neutraliser and granulator from a
steam-heated vaporiser. Here the ammonia's cold (vaporising it and warming it to the reactor) is
taken from the heats of reaction instead. In R-101 that changes only the water boiled off and the
scrubber make-up (D-006); in R-201 it takes 2.4 MW of the bed's 5.1 MW of reaction and
solidification heat, so the granulator boils off less water and the dryer more: about +200 MJ/t of
dryer fuel against gaseous ammonia at 298 K (D-008). A steam vaporiser would move about 2.1 MW
(R-201's share; 5.1 MW, about 370 MJ/t, for all the ammonia) from the dryer's gas to steam, so the
purchased energy is about the same either way; only the comparison with SRC-4's dryer figure is not
like for like (D-008).
Consequence (the grade question of the issue): phosphoric-acid-1's acid carries no Fe, Al, Mg or
Ca, so the granules analyse 20.3 % N and 50.3 % P2O5. The registry grade is the trade's guaranteed
minimum, at least 18-46-0 (D-013), which the granules meet with margin. Real DAP sits close to
18-46: SRC-8 names the acid's calcium, then its iron, as the main causes of grade deficiency, and a
real merchant acid carries about 1.8 % Fe2O3, 1.35 % Al2O3 and 1 % MgO at about 39 % P2O5 (SRC-6
Table 12). Carrying phosphoric-acid-1's own rock impurities through would not close the gap: its
Khouribga rock (0.4 % Al2O3, 0.2 % Fe2O3, 0.3 % MgO on 33.4 % P2O5, phosphoric-acid-1 DESIGN.md),
all taken into the acid and precipitated as AlPO4, FePO4 and MgNH4PO4, binds about 0.53 kmol of P per
t of P2O5 in about 71 kg of metal phosphates in place of about 70 kg of ammonium phosphates, so P2O5
stays near 50.3 % and N falls to about 19.8 % (our estimate). What else brings real granules down to
46 % P2O5 (calcium, insolubles, the acid's solids, moisture) was not quantified from an open
source (I-02).
Assumes: ammonia as pure NH3 (ammonia-1's product is 99.98 mol%).

## D-004 Chemistry and heats of reaction (2026-12-17)
Decision: seven reactions (process/reactions.yaml): H3PO4 to MAP, MAP to DAP, H2SO4 to ammonium
sulfate, H2SiF6 to ammonium fluorosilicate, the hydrolysis of H2SiF6 to SiO2 and HF, HF to NH4F,
and methane's combustion. Heats: MAP and DAP from SRC-5 per lb of ammonia (to concentrated
solutions); ammonium sulfate and fluoride from the CRC formation enthalpies in `chemicals` (SRC-9);
the fluorosilicate's ASSUMED twice the MAP reaction's (no open formation enthalpy of the acid in
solution read); the hydrolysis ASSUMED zero. Solidification: the products leave R-201 as solids, so
the step from SRC-5's DAP solution to solid DAP is credited there: `chemicals`' CRC values (DAP(s)
-1566.9, H3PO4(l) -1271.7, NH3(g) -45.9 kJ/mol) give -203.4 kJ/mol for H3PO4(l) + 2 NH3(g) to
DAP(s), against SRC-5's -190.7 to the solution, so -12.7 kJ/mol of the granules' DAP (1.19 MW).
ASSUMED: SRC-5's heats start from liquid H3PO4 (the acid's heat of dilution to 75 wt%, which would
lower the credit, is left out); the slurry solidifies in R-201, not in R-101; MAP's solidification is
zero (no formation enthalpy of solid MAP in the package). Fluorine: the HF leaving R-101 is set so
that the stack, after an ASSUMED 90 % fluoride removal (inside AP-42's 74 to 94 %), carries AP-42's
controlled total of 0.02 kg F per t together with the fluorine of the stack's dust (D-009): 0.17 kg
F per t hydrolyses (about 2 % of the acid's fluorine), the rest stays in the product (SRC-3 7.2.9).
Assumes: no fluorine leaves the dryer or the granulator (it is all in R-101's vapour); the HF the
scrubbers take returns to R-101 and is neutralised there.

## D-005 Ammoniation ratios and ammonia losses (2026-12-17)
Decision: NH4/P 1.45 in the slurry (SRC-6) and 1.92 in the granules (SRC-4 Table I); 3 % of R-101's
ammonia leaves with its vapour (ASSUMED); 20 % of all ammonia fed leaves R-101 and R-201 with the
gases and is scrubbed back (ASSUMED within SRC-5's 13 to 30 %, near SRC-4's 19 %); the stack keeps
AP-42's 0.07 kg NH3 per t. Ammonia need: 0.247 kg per kg of product. The split is a result, not an
input: with 1.45 in the slurry (SRC-6; SRC-8 asks for more than 1.4) and the evolved ammonia made
up in the granulator, R-101 takes 58 % and R-201 42 % of the ammonia, against AP-42 8.5.3's about
70/30 (SRC-1), whose plants run their pre-neutraliser closer to the granules' ratio.
Assumes: the free acid all goes to MAP before any DAP forms; the 6.5 wt% MAP left in the granules
is what a ratio of 1.92 means.

## D-006 Pre-neutraliser R-101 (2026-12-17)
Decision: adiabatic tank, slurry and vapour at 389 K (SRC-6 Example B, about 240 F), slurry with 20
wt% water (SRC-7; AP-42 gives 22 %); its energy balance gives the water boiled off (9.5 t/h), and the
scrubber liquor brings the water the slurry needs. Pressure atmospheric (ASSUMED).
Consequence: with the slurry's water fixed, R-101's heat of neutralisation (11.5 MW), the liquid
ammonia's cold there and any heat of solution only set how much water R-101 boils off and so how
much make-up water the scrubbers take; none of them changes the dryer's duty.
Assumes: heats of dilution zero (D-008).

## D-007 Granulation loop (2026-12-17)
Decision: recycle 5 kg per kg of product (SRC-4: 5 to 6 for the pre-neutraliser process), oversize
10 % of the screen feed (ASSUMED), granules and gas leave R-201 at 373 K (SRC-4 Table I, 212 F),
ventilation air 0.40 kg per kg of product (ASSUMED). R-201's energy balance gives the water it boils
off: 3.0 t/h, a quarter of the slurry's 12.1 t/h. Its heat is the MAP-to-DAP reaction (3.95 MW) and
DAP's solidification (1.19 MW, D-004); the liquid ammonia's cold takes 2.4 MW of it (D-003). SRC-6
says the granulator's heat boils off most of the slurry's water; this balance gets there (6.4 t/h)
only with gaseous ammonia. Screens and crusher pass their feed unchanged.

## D-008 Dryer, cooler and the energy balance (2026-12-17)
Decision: hot gas at 593 K from natural gas (taken as methane) burnt with air and diluted (SRC-3
7.2.6: about 320 C for NPK, ASSUMED to apply); granules leave the dryer at 363 K and its exhaust at
368 K, the cooler takes the product to 323 K with ambient air leaving at 343 K (all ASSUMED). The
dryer's energy balance gives the fuel: 7.8 g CH4 per kg, 388 MJ/t (LHV), 431 MJ/t (HHV).
Properties: heat capacities and the heat of vaporization of water from `thermo` 0.6.1 (SRC-9a); MAP's
heat capacity taken as DAP's per kg, H2SiF6's as H2SO4's, dissolved HF's as water's (ASSUMED: no open
value read); the heats of dilution of the salts and the acid are zero (ASSUMED); DAP's
solidification is credited in R-201 (D-004).
Check against the sources: inside SRC-4's 349 to 465 MJ/t for the pre-neutraliser process on either
heating value (the patent states none), above its 50 t/h plant's 175 MJ/t and EFMA's 300 MJ/t (an
NPK). Not like for like: SRC-4's plant vaporised its ammonia with steam outside the dryer (D-003).
The value is not tuned. Two levers of similar size govern it: the slurry's water and the state of
R-201's ammonia; R-101's heat does not reach the dryer while the slurry water is fixed (D-006).
Sensitivities of the balance (scratch runs, not committed; base 388 MJ/t LHV): gaseous ammonia at
298 K to R-201 188 (plus about 154 MJ/t of vaporiser steam outside the dryer); without the
solidification credit 500, with half of it 444; slurry water 13.5 / 22 wt% (SRC-6 Example B /
AP-42) 129 / 477; ammonia evolved 13 / 30 % 350 / 443; hot gas 523 / 673 K 430 / 364; dryer
exhaust 358 / 378 K 368 / 411; ventilation air 0.2 / 0.8 kg/kg 369 / 428. Real plants run drier
slurries or vaporise their ammonia (I-01).
Share of the energy resting on assumptions: natural gas is 77 % of the plant's purchased energy (108
of 141 kWh/t); it is calculated, but on ASSUMED dryer temperatures, the liquid ammonia feed and the
solidification credit's basis, so the fuel figure spans roughly -65 % / +30 % over the sourced
slurry-water and ammonia-evolution ranges and with no solidification credit. The electricity (23 %)
is a sourced total (D-010) whose split is ASSUMED.

## D-009 Scrubbing and emissions (2026-12-17)
Decision: the four gases (R-101 vapour, R-201 gas, dryer exhaust, cooler air) pass one acid scrubber
A-401 fed with 51 % of the acid at NH4/P 0.80 in its liquor (SRC-4 Table I), then a water tail-gas
scrubber A-402; all liquor goes to R-101 (no liquid effluent). The two are balanced as one adiabatic
saturator at 95.5 kPa(a) (336.4 K). The stack carries AP-42's controlled total-plant factors (SRC-1
Table 8.5.3-1): 0.07 kg NH3, 0.02 kg F and 0.34 kg of dust per t. The fluoride factor counts gaseous
and particulate fluoride, so the stack's whole fluorine is held at 0.02 kg F/t: 0.0032 kg F/t is in
the dust (its fluorosilicate and NH4F) and HF carries the remaining 0.0168 kg F/t (0.0177 kg HF/t).
In the LCI only the HF is a fluoride flow; the dust's fluorine is counted as dust (D-011). Dust made in the loop
1.7 t/h, split 15 / 60 / 25 % between granulator, dryer and cooler (ASSUMED), 99 % removed (ASSUMED
within AP-42's 75 to 99.8 %). SO2 is not modelled (the gas carries no sulfur).
Assumes: the stack's dust is the product's composition (the cooler's dust with its moisture); the
scrubber liquor stays fluid at 42 wt% water (not checked against solubility, I-03).

## D-010 Electricity (2026-12-17)
Decision: 33 kWh/t in all (SRC-2 4.3.1, drum ammoniation of an NPK, ASSUMED to apply to DAP): the fan
K-401 from its gas volume (55 m3/s) and pressure rise (7.5 kPa) at 70 % efficiency (ASSUMED), 11.8
kWh/t; the rest split 30 / 30 / 15 / 25 % between the granulator, dryer, cooler and the screens,
crusher and conveyors (ASSUMED). Pressures of the gas train ASSUMED.

## D-011 Preliminary LCI (2026-12-17)
Decision: gate-to-gate LCI of the design case per kg of product (`cheme assess lca --write`), GLO,
cut-off: the acid linked to phosphoric-acid-1 (product:MGA, by mass of 54 % solution), the ammonia to
ammonia-1, natural gas and water to the shared entries, electricity by the shared mapping; air,
nitrogen, oxygen and water vapour free; CO2 fossil; NH3 and HF elementary emissions to air (the HF
carries 0.0168 of the stack's 0.02 kg F/t; the rest is in the dust, D-009); the dust,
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
references; inside the pre-neutraliser process's range, not like for like as D-008 says), electricity
(SRC-2, not independent), ammonia, fluoride (HF and the dust's fluorine) and dust to air (SRC-2 8.1
BAT values; dust out of range, AP-42's US factor being above EFMA's BAT value). Registry grade
`diammonium-hydrogen-phosphate/fertilizer-granular`, a guaranteed minimum (at least 18 % N and 46 %
P2O5, bound min): the trade sells 18-46-0 as a minimum analysis, and this plant's 20.3/50.3 meets it
(D-003). GLO market with this plant as the single supplier, share 1.0 ASSUMED
(markets/diammonium-hydrogen-phosphate.yaml).

## D-014 Consumer links (2026-12-17)
Decision: cyanocobalamin-1 takes diammonium phosphate (feed:DAPF) by the substance slug; in the Atlas
build it links to the market of the new grade with a "note" compatibility (docs/markets.md: the input
names only the substance). Fertiliser granules carry fluorosilicate and sulfate, and a fermentation
plant would buy a purer grade; but no purer grade has a producer, and the alternatives are
fertiliser DAP too (the shared background mapping of lci/mappings.yaml, or in the open profile an
estimate from ammonia and wet acid), so the link does not worsen the grade. cyanocobalamin-1's notes
that DAP has no library process are corrected. npk-fertilizers-1 does not take MAP or DAP (it makes
its MAP inside), so it gets no link. The shared LCI mapping of cyanocobalamin-1 (lci/mappings.yaml) is
left unchanged.

## ASSUMED values (summary)

Capacity and hours (D-002); liquid ammonia without a vaporiser (D-003); ammonia slip of R-101 3 %,
ammonia evolved 20 % (D-005); oversize 10 %, ventilation air 0.40 kg/kg (D-007); hot gas 593 K (a
BREF NPK value applied), dryer outlets 363 and 368 K, product 323 K, cooling air out 343 K, air
composition without argon and humidity (D-008); heat capacities of MAP, H2SiF6 and dissolved HF by
alias, heats of dilution zero, the fluorosilicate's heat of reaction, the hydrolysis heat zero, the
basis of DAP's solidification credit (D-004, D-008); fluoride removal 90 %, dust removal 99 %, dust
split (D-009); all gas-train pressures, fan efficiency 70 %, the drive split and the applicability of
EFMA's 33 kWh/t to DAP (D-010); natural gas as methane; the market share 1.0 (D-013). In all 26
ASSUMED parameters against 21 sourced ones; the balance calculates 14 results from them (acid and
ammonia rates and splits, the waters boiled off, the liquor, the fuel and combustion air, the cooling
air, the scrubber temperature, the make-up water, the stack's HF, the stack temperature, the fan
power).

## Open items

- I-01 Drying fuel: 388 MJ/t is inside SRC-4's 349 to 465 MJ/t, but rests on liquid ammonia (D-003)
  and a solidification credit whose basis is ASSUMED (D-004). Read an open slurry-water and dryer
  figure of a modern DAP plant, an open heat of solidification of MAP and the acid's heat of
  dilution; decide between liquid feed and a vaporiser; the recirculation of the cooler air to the
  dryer (EFMA 4.1) is not modelled.
- I-02 Grade: the granules (20.3 % N, 50.3 % P2O5) meet the registered minimum 18-46-0 with margin
  and are richer than real DAP. Model a real acid once phosphoric-acid-1 carries its impurities (its
  L-2, O-4); its rock's Al, Fe and Mg alone would only lower N to about 19.8 % (D-003). An open
  breakdown of what brings real granules to 46 % P2O5 (calcium, insolubles, solids, moisture) was
  not found.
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
