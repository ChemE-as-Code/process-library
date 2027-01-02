# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Phosphorus oxychloride (POCl3), issue ChemE-as-Code/process-library#135. Concept stage: design
basis, balanced BFD/PFD and a preliminary gate-to-gate LCI. Out of scope here: P&IDs, layout,
HAZOP, TEA, datasheets.

Starting point (2026-10-28): library `main` at cc5624f, cheme-as-code 0.8.0 (pyDEXPI 2.1.0).
The core issues on property/phase and reaction-energy qualification and on electrolytes
could not be opened from this session (`gh` cannot resolve them in ChemE-as-Code/core); their
state is taken from what cheme 0.8.0 does: `cheme process props --coverage` has no package for
any stream holding PCl3, POCl3, P4, Cl2 or the caustic liquor, so the gate is real for this case
(D-006).

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage given was read
in this session (through the Google Patents text, which has no paragraph numbers).

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | US4183905A (1980) Producing phosphorus oxyhalide, https://patents.google.com/patent/US4183905 | description and claims 3-6: vertical column with two reaction zones and restricted back-mixing; upper zone about 40-95 C (preferably 50-90), lower zone about 30-50 C (preferably 35-40, example 40 C); cooling-water jacket, most intensive cooling where PCl3 meets the oxygen; 800-1000 BTU to remove per lb of PCl3 reacted; PCl3:O2 feed 8.56-7.15 by mass; excess O2 withdrawn overhead 0-20 % of stoichiometric (preferably 1-10 %), vented to a scrubber or reused; vapour with about 50 % or more PCl3 above the liquid can explode; example near-complete conversion (about 9.47 of 9.48 parts of feed leave as POCl3) | read; patent document (facts only) | D-005, D-011, heat of reaction cross-check |
| SRC-2 | US5183649A (1993) Production of phosphorus compounds, https://patents.google.com/patent/US5183649 | description and examples 1-4: P, Cl2 and O2 to PCl3/POCl3 in a liquid loop with gas separator; mixer inlet 30-80 C, reaction zone outlet 50-110 C; about atmospheric pressure (up to about 10 atm); circulating liquid as heat sink with coolers, loop temperature difference 10-50 C for products with 10 % or more POCl3; prior art with excess oxygen has a large vapour phase and an explosion risk; poly(phosphoryl chloride) by-product 1-10 % in its loop; product separated by fractional distillation, still bottoms recyclable | read; patent document (facts only) | D-005, D-008, D-011 |
| SRC-3 | CN115259114B (2023) Continuous production process of phosphorus trichloride, https://patents.google.com/patent/CN115259114B/en | disclosure items 1-8, example 1: molten yellow phosphorus held at 55-60 C under a water seal, phosphorus mud 0.2-0.5 wt%; P:Cl2 mass ratio 1:3.40-3.45 (slight P excess, against PCl5); reactor outlet 140-157 C under pressure, flash to PCl3 at 74-78 C; condenser outlet 30-35 C; tail-gas condenser on brine at -7 to -5 C, then water and alkali washing of the remaining gas; PCl3 99.5-99.8 wt%; 50 kt/a plant in example 1 | read; patent document (facts only) | D-003, D-004, D-007 |
| SRC-4 | Ullmann's Encyclopedia of Industrial Chemistry, Phosphorus Compounds, Inorganic, doi:10.1002/14356007.a19_527 | - | not read (licensed); listed by the issue as route reference lead | reference lead only |
| SRC-5 | PubChem CID 24813 (phosphoryl chloride), https://pubchem.ncbi.nlm.nih.gov/compound/24813 | identity | listed by the issue; identity only | component identity |
| SRC-6 | chemicals 1.5.2 and thermo 0.6.1 packages of core's environment (open-source, MIT; the versions core pins), through `cheme chemistry thermo` and `thermo.Chemical` in scripts/balance.py: the gas and liquid formation enthalpies of PCl3 and POCl3 and the standard entropies of every gas from chemicals' packaged CRC Handbook table `heat_capacity.CRC_standard_data` (from the CRC Handbook of Chemistry and Physics, 2014 edition as chemicals cites it; a licensed book, not read here); the gas formation enthalpies of Cl2, O2, Ar and water from its Active Thermochemical Tables 1.112 data (`ATCT_G`); white phosphorus's liquid formation enthalpy from its NIST WebBook data (`WEBBOOK`); the normal boiling points of white phosphorus, PCl3 and POCl3 from its packaged CRC inorganic table (`miscdata.CRC_inorganic_data`); ideal-gas cp from its `heat_capacity.Cp_data_Poling` polynomials (Poling, Prausnitz and O'Connell, The Properties of Gases and Liquids, 5th ed.; a licensed book, not read here: Cl2, O2) or fitted to thermo's WEBBOOK_SHOMATE (PCl3, POCl3) and HEOS_FIT (water) correlations; critical constants by the methods printed per component in process/materials.yaml; PCl3's vapour pressure and heat of vaporisation from thermo's VDI_PPDS correlation, whose coefficients thermo takes from the VDI Heat Atlas, 2nd ed. (Springer 2010; a licensed book, not read here); POCl3's vapour pressure from thermo's ANTOINE_WEBBOOK (NIST WebBook Antoine constants) and its heat of vaporisation by Clausius-Clapeyron from that; water's vapour pressure from IAPWS-95 | printed per component in process/materials.yaml; scripts/balance.py: liquid formation enthalpies PCl3(l) -319.7, POCl3(l) -597.1 kJ/mol, white P(l) +0.62 kJ/mol per atom; vapour pressures and heats of vaporisation of PCl3 and POCl3 | open-source packages queried; single values, facts only. PCl3's VDI_PPDS values are not open data; they are single facts from coefficients a package bundles, with their source named (library ADR 0037) | reaction heats, vent condensers, column duties |
| SRC-7 | processes/chlor-alkali-1 (this library) | process/flowsheet.yaml stream S42: dry chlorine, 400 kPa(a), 313 K, 99.19 wt% Cl2, 0.81 wt% O2 | library, internal | chlorine feed (D-003) |
| SRC-8 | processes/asu-1 (this library) | process/flowsheet.yaml streams S7/S8: GOX 99.71 mol% O2, 0.29 mol% Ar, pipeline at 31 bar(a) | library, internal | oxygen feed (D-003) |

The issue's handoff asked not to search for published "answers"; no benchmark plant figures
were looked for or used. The capacity is a concept choice, not a published plant.

## D-001 Route and boundary (2026-10-28)
Decision: POCl3 by liquid-phase oxidation of PCl3 with gaseous oxygen (SRC-1, SRC-2), the PCl3
made inside the boundary by chlorinating molten white phosphorus (SRC-3), followed by two-column
distillation and a caustic scrubber for the reactor vents. Boundary feeds: molten white
phosphorus, chlorine, oxygen, caustic soda 50 wt%, process water, electricity, LP steam; utility
returns: cooling water, chilled water. Wastes: distillation residue (incineration), spent
scrubber liquor (wastewater treatment), scrubbed vent gas (stack).
Reason: the case brief prescribes the oxidation route. PCl3 synthesis is put inside the boundary
because (a) both feeds of that step are on site: the chlorine of chlor-alkali-1 can be used as
delivered, its 0.8 wt% oxygen simply makes a little POCl3 that is product anyway, and (b) PCl3 is
a hazardous, moisture-sensitive intermediate that is in practice made next to its consumer
(SRC-2 makes both in one loop); the boundary then starts at elemental phosphorus, the common
precursor of all phosphorus chlorides, which a later library process (thermal phosphorus) can
supply.
Rejected: PCl3 as a purchased boundary feed (would hide the chlorine demand, 0.70 kg/kg, behind
an unmodelled intermediate); the one-loop P + Cl2 + O2 process of SRC-2 (gives PCl3/POCl3
mixtures and 1-10 % poly(phosphoryl chloride), more distillation and residue); oxidation of PCl3
with SO2Cl2 or with P4O10 (other POCl3 routes, not the brief's).
Links to other library processes: chlorine and caustic soda from chlor-alkali-1, oxygen from
asu-1, steam from utility-steam-ng-boiler, cooling water from utility-cooling-tower, chilled
water from utility-chiller. White phosphorus: no library process (electrothermal furnace).

## D-002 Capacity, product and operating hours (2026-10-28)
Decision: 4000 kg/h distilled POCl3 (32 kt/a at 8000 h/a, ASSUMED), to storage at 308 K.
Product target >= 99.9 wt% POCl3, <= 0.1 wt% PCl3 (ASSUMED); the balance gives 99.998 wt% and
21 ppm(wt) PCl3.
Reason: no traceable published plant basis was chosen (issue note); a few-ten-kt/a unit is a
plausible scale for a merchant phosphorus-chloride plant (SRC-3 describes a 50 kt/a PCl3 plant).
The LCI is per kg and does not depend on the scale.
Open: commercial grade specifications (Fe, As, colour, moisture) not modelled.

## D-003 Feed specifications (2026-10-28)
Decision: molten white phosphorus at 333 K, 400 kPa(a), modelled as pure P4 (SRC-3: held at
55-60 C under water, pumped at 0.4-0.6 MPa). Chlorine as delivered by chlor-alkali-1 (SRC-7),
not liquefied. Oxygen from asu-1's GOX pipeline (SRC-8), let down to 200 kPa(a).
Assumptions: the phosphorus is free of water (decanted); its arsenic, organic and inorganic
impurities (phosphorus mud, 0.2-0.5 wt% in SRC-3) are not modelled (open input: they leave as a
filter mud and, for arsenic, partly with the PCl3; LCI exclusion `phosphorus-mud`).

## D-004 PCl3 synthesis (R-101) (2026-10-28)
Decision: an agitated reactor-still holding boiling PCl3 (about 349 K, 115 kPa(a)) with a small
phosphorus heel; molten P4 and chlorine fed below the liquid; the reaction heat boils PCl3,
condensed in the reflux condenser E-101 on cooling water; PCl3 drawn off to V-101. Conversion
model: the P4 fed is converted completely at steady state (key P4, 1.0); chlorine fed with
0.05 % molar excess, which leaves with the vent (ASSUMED). 99 % of the O2 in the chlorine is
taken up as POCl3 (ASSUMED). Agitator allowance 11 kW (ASSUMED).
Reason: SRC-3 keeps a slight phosphorus excess to prevent PCl5 and reports its P:Cl2 ratio as
the stoichiometric 1:3.434; a conversion model with the phosphorus key reproduces that at
steady state without a modelled heel. A conventional boiling still is the simplest arrangement
that removes the heat by evaporation; SRC-3's pressurised microchannel reactor raising
130-150 C steam is an energy-recovery option for later (it would turn 2.4 MW of cooling-water
duty into low-pressure steam).
Rejected: chlorine excess (makes PCl5); liquefying the chlorine first (the O2 is harmless here).
Heat: 1281.3 kJ per mol P4 (liquid PCl3 from molten P4 and gaseous Cl2 at 298 K, SRC-6) plus
277.4 kJ per mol of the PCl3 oxidised by the chlorine's O2 gives 2443.2 kW to cooling water;
sensible heat of the feeds neglected (< 2 %). (Corrected from 2388.7 kW, which counted the
oxidation heat per mol O2 instead of per mol PCl3: review 2026-10-28-pfd-lci-review#2.)

## D-005 PCl3 oxidation (R-201) (2026-10-28)
Decision: liquid PCl3 oxidised with 5 % molar excess oxygen (inside the preferred 1-10 % of
SRC-1) in a loop reactor at 313-363 K and 130 kPa(a) (SRC-1 zones 30-95 C; SRC-2 50-110 C, about
atmospheric); the liquid circulates through the cooler E-201 (cooling water) with a 20 K rise
(inside SRC-2's 10-50 K). Conversion model, PCl3 conversion 99.5 % per pass (ASSUMED; SRC-1
aims at substantially complete conversion in one reactor); the unconverted PCl3 is recycled from
C-301.
Heat: 277.4 kJ per mol PCl3 (liquid phase, SRC-6), within the 255-320 kJ/mol implied by
SRC-1's 800-1000 BTU/lb; 1912.3 kW of reaction heat. E-201 removes 1932.9 kW, the reaction heat
less the feeds' warming plus the loop pump's work (core's conversion-step duty, D-016). Core's
ideal-gas reactor report gives -1861.6 kW (dHr -271.5 kJ/mol): the 2.7 % difference is the
vaporisation terms that the ideal-gas basis cannot carry.
Circulation: 382 t/h through E-201 (scripts/balance.py), pump power 36 kW, the largest
electricity user.
Not a kinetic model: residence time, oxygen mass transfer and reactor volume are not set (no
kinetics chosen; the reaction is described as very fast and exothermic in SRC-1).

## D-006 Balance method and what core can and cannot calculate (2026-10-28)
Decision: the reactors R101 and R201 and the mixers M201, M401 are solved by `cheme process
propagate --fill` (calculated, element balances and extents checked). The vent condensers
V101/V201, the columns C301/C302 and the scrubber T401 have their outlets from the independent
script scripts/balance.py (`cheme run scripts/balance.py`), entered as ASSUMED with that source:
Raoult's law with thermo vapour pressures for the vents, specified splits for the columns,
specified destruction for the scrubber; the PCl3 recycle is converged in the script.
Reason: no property package of core 0.8.0 covers PCl3, POCl3, white phosphorus, chlorine with
them, or the caustic liquor (`cheme process props --coverage`: every stream unsupported), and
DWSIM simulation needs a qualified package (the liquor needs electrolyte support). The energy
balance is therefore not evaluable in core (`cheme process energy`: not-evaluable for every
block); duties come from the script.
Result: the script's overall balance closes to 0.0065 kg/h on 4088 kg/h (molar-mass rounding);
every block and step closes in `cheme process streams`; phosphorus atoms close exactly; 99.44 %
of the phosphorus reaches the product (0.50 % residue, 0.06 % to the scrubber).

## D-007 Condensers and refrigeration (2026-10-28)
Decision: reflux condenser of R-101 and the column condensers on cooling water 298/308 K; vent
condensers E-102 and E-202 cool the vents to 283 K on chilled water 278/283 K.
Reason: 283 K keeps clear of the 274 K melting point of POCl3 (SRC-6), which rules out the
brine at -7 to -5 C that SRC-3 uses for its PCl3-only tail gas. The vent duties are tiny
(0.05 and 0.3 kW) because the non-condensable flows are small; the chloride carried to the
scrubber is 0.27 kg/h PCl3 and 2.0 kg/h POCl3.

## D-008 Distillation (2026-10-28)
Decision: C-301 light-ends column takes 99.5 % of the PCl3 overhead in a 50 mol% distillate
(36 kg/h) recycled to R-201, reflux ratio 3 (superseded by D-018); C-302 takes the POCl3 overhead (product) and purges
0.5 % of its feed as residue to hazardous-waste incineration, reflux ratio 0.5. LP steam at
400 kPa(a) (417 K) on both reboilers, 38 K above the POCl3 boiling point. All splits and reflux
ratios ASSUMED; constant molar overflow; liquid cp 0.9 kJ/(kg K) ASSUMED (the thermo liquid heat
capacities of PCl3/POCl3 looked implausibly low and were not used). Heats of vaporisation: PCl3
from thermo's correlation (within 1-6 % of its own vapour pressure over 283-379 K); POCl3 from
the Clausius-Clapeyron slope of thermo's vapour pressure (34.6 kJ/mol at 378.9 K, 37.0 kJ/mol at
298 K), because thermo's POCl3 correlation (27.5 and 30.3 kJ/mol) is 20-26 % below both that
slope and the 38.6 kJ/mol at 298 K implied by the CRC formation enthalpies of materials.yaml
(gas -558.5, liquid -597.1 kJ/mol). The slope neglects vapour non-ideality and liquid volume and
stays about 4 % below the CRC value at 298 K; it is used because it is the same vapour pressure
as the vent condensers' (review 2026-10-28-pfd-lci-review#1; check printed by
scripts/balance.py). C-302 reboiler and condenser 376.4 kW (298.4 kW before the correction).
Reason: PCl3 (349 K) and POCl3 (379 K) are 30 K apart, an easy separation (SRC-2 separates the
chlorides by fractional distillation). Taking the product overhead leaves non-volatiles
(metal chlorides, polyphosphoryl chlorides of SRC-2) in a small residue; their amount is not
known, so the 0.5 % purge is a placeholder carried by POCl3.
Originally not calculated (see D-018 for C-301): stage numbers and column sizes (no VLE package).

## D-009 Vent scrubbing (2026-10-28)
Decision: the two vents (25 kg/h together: O2, Ar, Cl2 and chloride vapour) pass a packed
caustic scrubber with 18 wt% NaOH at 1.5 x the stoichiometric demand; PCl3, POCl3 and Cl2 are
destroyed to 99.99 % (ASSUMED) as Na2HPO3, Na3PO4, NaCl and NaOCl; the gas leaves
water-saturated at 303 K to a stack. Spent liquor (46 kg/h) to wastewater treatment.
Reason: SRC-1 vents the excess oxygen to a scrubber; SRC-3 washes its tail gas with water and
alkali. Caustic in one stage avoids an HCl/phosphorous-acid wash water.
Heat of hydrolysis and neutralisation not counted (small flows; liquor temperature 313 K
ASSUMED).

## D-010 Pressure profile and power (2026-10-28)
Decision: reactors near atmospheric pressure (115-130 kPa(a)), columns 110-125 kPa(a), vents
110 kPa(a), stack 105 kPa(a). Pumps 300 kPa differential at 0.55 wire-to-water efficiency
(ASSUMED): P-101, P-201 (loop), P-202, P-301, P-302, P-303, P-401 (20 m3/h); R-101 agitator
11 kW (ASSUMED). Total 51.6 kW = 12.9 Wh/kg POCl3. Oxygen and chlorine arrive under pressure
(no compressor).

## D-011 Safety notes carried forward (2026-10-28)
Not a hazard study. Points the basic design must address: (a) PCl3 vapour with oxygen can
explode (SRC-1: vapour with about 50 % or more PCl3 above the liquid; SRC-2: excess-oxygen
processes with a large vapour phase): R-201 keeps a small vapour space, oxygen fed under the
liquid in the loop, vapour-space composition to be checked; (b) PCl3, POCl3 and white phosphorus
react violently with water and release HCl: dry nitrogen padding, vents to T-401; (c) white
phosphorus is pyrophoric: kept molten under water, transferred without air; (d) chlorine
inventory kept to the pipeline. Fugitive emissions and storage are not counted (LCI exclusions).

## D-012 Preliminary gate-to-gate LCI (2026-10-28)
Decision: lca/lca.yaml, functional unit 1 kg distilled POCl3 at the gate (stream S14),
attributional, cut-off, design case. Every foreground exchange from the balanced flowsheet:
P4 0.2031 kg, Cl2 feed 0.7036 kg, O2 feed 0.1046 kg, NaOH 50 wt% 3.87 g, process water 6.88 g,
electricity 13.0 Wh, LP steam 153 Wh (0.551 MJ), cooling water 1.249 kWh rejected (D-018), chilled
water 0.09 Wh; residue 5.03 g (incineration), spent liquor 11.5 g (wastewater), scrubbed vent
5.52 g with Cl2 3.5e-8 kg, PCl3 7.7e-9 kg, POCl3 5.0e-8 kg as elementary emissions to air
(O2, Ar, H2O free). Every background is left unmapped (`missing:` with the activity it should
connect to); no licensed database values. The boundary key stays cradle-to-gate so that the
purchased inputs remain gaps instead of being mapped free (as phosgene-1 does).
Check: the inventory's mass inputs (1.022096 kg) and outputs (1.022094 kg) per kg POCl3 match
the flowsheet (difference 1.6e-6 kg/kg, the script's rounding).
Result: classification partial (11 gaps, no climate total); the three chloride emissions have no
GWP100 factor (reported, not zero).
Exclusions: fugitive chlorides, storage breathing, phosphorus mud and melt-tank water (no amount
yet).

## D-013 Missing shared entries (for the consolidated library PR) (2026-10-28)
Not edited here (case brief): chemicals/chemicals.yaml lacks `phosphorus` (white phosphorus,
P4, CAS 12185-10-3 / 7723-14-0), `chlorine`, `sodium-hydroxide` (50 wt% solution grade),
`phosphorus-trichloride` (intermediate) and `phosphorus-oxychloride` (main product, CAS
10025-87-3); lci/mappings.yaml has no technosphere entries for these, for chilled water, for
hazardous-waste incineration of chlorinated liquids, and no biosphere identity for Cl2, PCl3 or
POCl3 to air. The disodium phosphite component has no CAS in materials.yaml (not verified in
this session). The families taxonomy has no phosphorus-chemicals family; `inorganic-chemicals`
is used.

## D-016 R-201 cooler duty from core's conversion-step model (2026-11-12)
Context: since core 1.9.0 (its ADR 0059) a conversion step's model gives the duty of its heat
stream. Q3 (E-201 to cooling water) was typed as 1912.3 kW, the reaction heat alone
(scripts/balance.py: 24.817 kmol/h PCl3 x 277.4 kJ/mol); the model gave 1938.8 kW, and
`cheme.process-duty` warned (issue #396). Two terms made the gap. (1) The loop pump's work: the
model counts R201's other energy stream Q11 (36.6 kW) as work into the liquid, which E-201 must
remove; the script left it out. That is right for P-201's 36.2 kW, whose work ends as heat in the
circulating liquid. (2) The feeds' warming: PCl3 at 308.15 K and oxygen at 303.15 K leave at
323.15 K, which takes heat the reaction gives and E-201 does not remove. The model counted it
with the ideal-gas heat capacities of PCl3 and POCl3 (+10.1 kW), because materials.yaml had no
liquid ones: wrong data for a liquid step.
Decision: correct the data and take the model's duty. materials.yaml now gives the liquids'
heat capacities: POCl3 138.8 kJ/(kmol K) (CRC Handbook, its table `CRC_standard_data` as
packaged in chemicals 1.5.2) and PCl3 123.6 kJ/(kmol K), ASSUMED, the 0.9 kJ/(kg K) that D-008
already assumes for both liquids (neither package has a liquid value for PCl3;
acetyl-chloride-1 assumes 120). The typed duty is removed and `cheme process propagate --fill`
writes Q3.
Result: Q3 = 1912.29 kW of reaction heat - 15.95 kW of sensible heat + 36.6 kW of pump work =
1932.94 kW (calculated), 20.6 kW (1.1 %) above the typed 1912.3 kW. Cooling water rises from
4811.6 to 4832.2 kW, 1.2029 to 1.2081 kWh per kg POCl3. The script keeps the reaction heat
and no longer gives Q3.
Accepted: Q11 also holds P-202's 0.4 kW, which works on V-201's liquid outside the loop, and the
motor losses of both pumps (the 0.55 wire-to-water efficiency is not split; at a motor
efficiency of 0.92-0.95, ASSUMED, about 2-3 kW). Both reach the air, not the liquid. Together
they are about 3 kW, 0.15 % of Q3, inside the flowsheet's 0.5 % tolerance, so the stream is not
split. The circulation stays sized on the reaction heat (D-005). Sizing it on the cooler duty
would give 1.1 % more flow and 0.4 kW more pump power, also inside the tolerance.
Rejected: keeping 1912.3 kW (it leaves out heat the cooler must remove); splitting Q11 into loop
and transfer pumps (a 0.02 % effect).

## D-017 Check of the C-301 reflux and of a recovery cap: the reflux and boil-up are far short (2026-12-16)

**Decided.** Record only. No value of the flowsheet, equipment list or balance script is changed,
`--fill` was not run and nothing is resized. Cause for the check: a library-wide screen with
Raoult's-law volatilities flagged C-301 (design reflux 3.0, minimum 95.4 at constant volatility 2.10,
saturated-liquid feed, breakeven volatility 31.2). There is no simulator package for this system
(D-006), so every figure below is a hand estimate, ASSUMED, from vapour pressures that `thermo` 0.6.1
and `chemicals` 1.5.2 return for the two chlorides (SRC-6; queried at run time, no coefficient copied)
and from the entry's own ASSUMED liquid heat capacity (0.9 kJ/(kg K), D-008) and heats of vaporisation
(PCl3 from thermo's correlation, POCl3 from the slope of its vapour pressure, both as in D-008).

**1. The screen's pressure was the wrong one.** The 300 kPa(a) the screen used is a pump discharge:
S8 (the column feed, after P-202) and S11 (the distillate, after P-301). The column runs at 110 to
125 kPa(a) (D-010; the bottoms S12 at 125 kPa(a), the distillate temperature 355 K of S11 is a
bubble point at 120 kPa(a), D-008). At 120 kPa(a) the feed's bubble point is 384 K by thermo's
vapour pressures (the entry gives 381 K), the Raoult volatility is 2.25 at the feed and 2.4 at the
top, and the saturated-feed minimum is 84 instead of 106 at 300 kPa(a). The pressure error changes
the number but not the finding.

**2. The recovery cap does not apply.** Feed S8 4056.1 kg/h is 26.47 kmol/h at 0.470 mol% PCl3,
0.1245 kmol/h. The distillate S11, 36.0 kg/h at 50 mol%, is 0.2478 kmol/h of which 0.1239 kmol/h
PCl3, 99.5 % of the feed, as D-008 states. D/F is 0.94 mol% (0.89 wt%) against z of 0.47 mol%, so
even a pure PCl3 distillate could carry 199 % of what is fed: no cap. (The PCl3 recycle through
M201 is not endangered by this arithmetic; see 4 for whether the column can do it.)

**3. The feed state.** S8 enters at 323.15 K, 60 K below its bubble point of about 384 K, so q is
1.25 with the entry's own heat capacity and POCl3's heat of vaporisation of 34.5 kJ/mol (1.18 to
1.29 for heat capacities of 100 to 160 kJ/(kmol K), ASSUMED range). This is the heat that
scripts/balance.py puts into the reboiler: Q5 is 65.4 kW, of which the condenser's 8.9 kW is the
reflux and 56.5 kW the heating of the feed from 323 to 379 K (D-008).

**4. Minimum reflux with the real feed state.** McCabe-Thiele pinch, constant molar overflow,
temperature-dependent Raoult volatility, distillate 50 mol%, feed 0.470 mol%, column at 120 kPa(a):
minimum 84 at q = 1 and **58 at q = 1.25** (54 to 66 over the heat-capacity range), against the
design 3.0. The breakeven constant volatility for a minimum of 3.0 at q = 1.25 is 5.1 (31.2 at q = 1,
as the screen found), against 2.25 to 2.4. The activity coefficient of PCl3 in POCl3 would have to
be 2.1 to 2.3 times that of POCl3 for the design to pass; for two phosphorus chlorides with similar
size and no strong polarity difference that is not expected (judgement, ASSUMED), and Raoult's law is
a fair start here. A stage-by-stage constant-overflow calculation with volatility 2.3 finds no
solution at reflux 3 for 30 to 100 stages or at reflux 30 for 100, and at 100 stages recovers 98.5 % at reflux 58 and
all of it at 70, in line with the pinch.

**5. Why the reflux of 3 fails: the stripping side.** The distillate is a tiny fraction of the feed,
so the column is a stripper for PCl3 and what counts is the boil-up per unit of liquid, not the
reflux. Boil-up below the feed V' = (R + 1) D + (q - 1) F = 4 x 0.248 + 0.25 x 26.5 = 7.5 kmol/h
(the entry's reboiler duty of 65.4 kW is 6.8 kmol/h at 34.5 kJ/mol), liquid there L' = q F + R D =
33.7 kmol/h. The stripping factor volatility x V' / L' = 2.3 x 7.5 / 33.7 = 0.5 is below 1, so with
any number of stages no more than about half of the PCl3 is stripped out, against the 99.5 % of
D-008 and the 76 % that the product specification alone (at most 0.1 wt% PCl3, about 0.11 mol%,
D-002) would need from a 0.47 mol% feed. At design the product would hold at least about 0.2 mol%
PCl3, over the specification, not the 21 ppm(wt) that D-002 reports from the specified split.
At a reflux of 58 to 75 (the minimum and 1.3 times it) the reboiler would be about 0.2 to 0.25 MW
and the condenser about 0.13 to 0.17 MW (ASSUMED, heat of vaporisation of PCl3 inferred from Q6),
against 65.4 and 8.9 kW.

**Verdict for C-301 (PCl3 over POCl3): infeasible as specified; a real design defect.** Not an
ideal-solution artefact (the breakeven volatility is 5.1 against a Raoult value of 2.3, and two
phosphorus chlorides are close to ideal), not a simulator parameter (no simulator is run, D-006);
the screen's pressure and feed-state errors move the minimum from 95 to 58 and do not rescue the
design. The cause is the assumption in D-008 that a reflux ratio of 3 is ordinary for an "easy
separation", whereas a 0.47 mol% light key with a 0.94 % distillate makes the stripping section govern.
Settled by the arithmetic above; two inputs would narrow the number, neither would change the
verdict: a measured isobaric vapour-liquid equilibrium of PCl3 with POCl3 near 120 kPa(a) (the
volatility), and a measured liquid heat capacity of POCl3 and PCl3 (q). Consequences if confirmed,
not applied: the reflux, the duties Q5 and Q6, the LP steam use and the LCI's steam-heat figures
that follow from them, and the column's size in the equipment list (C-301 note), all change; the
PCl3 recycle S11 and the product purity in D-002 depend on it.
Assumptions: all estimates ASSUMED; the liquid heat capacity is the entry's own placeholder, the
vapour pressure of PCl3 is thermo's (a single value per temperature, facts only, library ADR 0037),
and the pinch uses constant molar overflow.

## D-018 C-301 stage balances and utilities (2027-01-02)

Decision for #3098 and #1885. Reflux 3 fails. Adopt 76.08 mol reflux/mol
distillate, about 1.22 times minimum, with 55 equilibrium stages including
the partial reboiler. Feed on contact 10 counting from the top, excluding
the total condenser. This supersedes D-008 and implements D-017.

D-010 gives a range. Adopt the D-008 condenser basis of 120 kPa(a) and
S12 at 125 kPa(a), linear pressure rise ASSUMED. S11 and S8 at 300 kPa(a)
are pump discharges. The 50 mol% condensate bubbles at 366.14 K, correcting
the old 355 K estimate. Bottoms leave at 385.65 K. Neglect pump heating and
throttle S8 isenthalpically to 120.83 kPa(a). At 323.15 K it remains liquid,
61.08 K below its bubble point. Sensible deficit divided by feed-weighted
latent heat gives q minus one of 0.245. The solver uses enthalpy directly.

D-002 allows 4 kg/h PCl3. With about 17.1 kg/h entering and all residual
PCl3 going to product in C-302, roughly 77% recovery suffices at this feed.
Keep the ASSUMED 99.5% and equimolar recycle as a conservative operating
target (21 ppm by mass in product), preserving the oxidation loop balance
and margin for unmodelled impurities. A lower recovery also reduces D at
fixed distillate purity and cannot justify the old reflux ratio.

No qualified DWSIM case (D-006). Run `cheme run scripts/c301_column.py`.
Use SRC-6 vapour pressures and ideal gas with Raoult liquid (ASSUMED for
similar small, non-hydrogen-bonding chlorides near atmospheric pressure).
Use D-008 liquid cp and constant component latent heats evaluated at the
condensate temperature for PCl3 and bottoms temperature for POCl3.
Measured binary VLE, efficiency and hydraulic sizing remain OPEN.

At each cut solve total, light-key and energy balances from the condenser
down, using dew equilibrium and binary summation on every contact. Vary
reflux to match 23.74 mol ppm in the kettle liquid. Equating the two
sections' compositions at a feed pinch gives minimum reflux 62.10 to
62.36 across the pressure range. Unlike the D-017 estimate, vapour flow
varies with enthalpy. At 60 contacts the same split requires 74.11.
Choose 55 to stay near 1.2 times minimum with fewer contacts.

The condenser removes 32.490 MJ/kmol of overhead vapour (172.3 kW).
Adding net sensible heat gives 235.5 kW LP steam. P-301 draws 0.26 kW.
C-302 retains D-008's saturated-feed approximation, neglecting the small
sensible credit from S12. The flowsheet retains specified splits and
concept maturity.


## Calculation maturity (2026-10-28)
`cheme maturity`: calculation maturity none; the claim `concept` (the lowest level of the
manifest) is kept, as for phosgene-1, and the warning is accepted: feeds and conversions are
assumed rather than given with a source, the condensers, columns and scrubber are specified
values, and no simulation is possible (D-006).

## Open inputs and gated steps
- Gated: property package for PCl3/POCl3/P4/Cl2 (VLE, liquid enthalpies) to
  simulate the vent condensers and columns, close the energy balance in core and size the
  columns; until then scripts/balance.py.
- Gated: caustic liquor (NaCl, Na3PO4, Na2HPO3, NaOCl, NaOH) for the scrubber.
- Open inputs: phosphorus impurity and water content (D-003); commercial POCl3 specification
  (D-002); residue amount and composition (D-008); R-201 kinetics and mass transfer (D-005);
  heat recovery from R-101 as steam (D-004); LCI backgrounds (D-012).
