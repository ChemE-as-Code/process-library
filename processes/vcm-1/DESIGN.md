# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Vinyl chloride monomer by the balanced EDC process, issue ChemE-as-Code/process-library#603. The
folder held a Tier 1 manifest-only entry (README, process.yaml, a hand-written LCI dataset
`vcm-balanced-oxygen` from LVOC BREF ranges and IPCC factors). This change upgrades it in place to
a concept-stage Tier 2 entry: design basis, balanced BFD/PFD solved by core, energy balance,
hazards and a preliminary gate-to-gate LCI written from the flowsheet. The folder id and the
coverage rank (25) are kept. Out of scope here: P&IDs, layout, HAZOP, TEA, datasheets.

Starting point (2026-12-03): library `main` at e4cb2127 with the core pin v1.13.0. Core models
what the route needs: conversion steps with their duty on the elements basis (core ADR 0059),
component separators with a specified split, design specifications solved with tear streams
(ADR 0060, 0070). Templates: `vinyl-acetate-1` (an oxygen-fed ethylene loop with a purge, a
balance script for the duties), `acetic-anhydride-1` (a fired furnace as a firebox step),
`phthalimide-1` and `tert-butanol-1` (in-place upgrades of manifest-only entries). Requires
cheme-as-code 1.13 (plant.yaml).

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read
in this work. The `chemicals` and `thermo` Python packages were queried for single values
(library ADR 0037); the works behind them were not read and are named.

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | Falcke, H. et al. (2017) Best Available Techniques Reference Document for the Production of Large Volume Organic Chemicals, JRC EUR 28882 EN, doi:10.2760/77304, chapter 11 (EDC/VCM) | 11.1 (plants, licensors, key issues); 11.2.1-11.2.2.7 (balanced unit, about 90 % of world plants; reaction heats -180, +71, -239 kJ/mol; DC at 35-120 C and up to 5 bar, FeCl3, more than 99 % EDC, mainly 1,1,2-trichloroethane and ethyl chloride as by-products, LTC and HTC, HTC mostly about 100 C with its heat distilling the EDC; oxychlorination over copper salt on alumina at 220-300 C and 0.4-0.6 MPa, ethylene and oxygen in excess, HCl conversion 98-99 %, EDC selectivity 93-98 %, quench and condensation, chloral and chloroethanol in the water, caustic washes; EDC purification by washing, light-ends/drying and heavy-ends columns; cracking at about 500 C, 10-20 s, 1-4 MPa, 50-65 % per pass, 95-99 % yield, feed purity above 99.5 wt%, natural-gas-fired furnaces of 10-20 MW; HCl, VCM and EDC columns; residue incineration with HCl recovery; strippers); 11.3.1.1 Table 11.2 (cracker flue gas NOx median 70, CO median 8 mg/Nm3 at 3 % O2); 11.3.1.4 Table 11.7 (fugitive EDC and VCM medians 8 and 7 g/t); 11.3.3 Table 11.12 (ethylene 0.46-0.47, chlorine 0.59, oxygen 0.13-0.14 kg/kg; by-products; auxiliaries); 11.3.5 Table 11.13 (steam 0.3-1.7 GJ/t, fuel 3.4-4.2 GJ/t, electricity 0.11-0.21 MWh/t, lower with oxygen; recovery 0.43-3.5 GJ/t); 11.3.6 (catalyst 12-170 g/t, coke 100-200 g/t, sludge 0.07-2.1 kg/t, light and heavy residues 20-62 kg/t, most below 30, heavies about three times the lights); 11.4.1.1.2 (oxygen instead of air: larger ethylene excess recycled, small purge, vent 1-5 % of the air case, two thirds of EU plants); 11.4.1.1.3 (condensation down to -20 C) | read (full chapter 11 text, PDF from the JRC site, 2026-12-03); EU publication, reuse authorised with acknowledgement; facts only | D-001 to D-011, D-013 |
| SRC-2 | EVC Technology AG (priority 1994) US 6 180 841 B1, Single stage fixed bed oxychlorination of ethylene, https://patents.google.com/patent/US6180841B1/en | description: hot spot about 230-280 C, preheat 100-200 C, pressure up to 20 barg (preferably 4-7), ethylene 200-700 % over the HCl's stoichiometry, oxygen up to 15 % in excess (preferably 2-8), 5-6 % O2 at the inlet advantageous, ethylene 10-90 % in the recycle gas; Example 3: 267.55 mol/h ethylene, 93.45 HCl, 25 O2 and 50 N2 (standing for the recycle's inerts), recycle 80 % ethylene / 20 % inerts, 6.6 barg in, 3.2 barg out, jacket 210 C, hot spot 233 C, O2 conversion 90.9 %, HCl conversion 99.0 %, selectivities 99.12 % EDC, 0.13 % COx, 0.25 % ethyl chloride, 0.10 % chloral, 0.40 % other impurities | read (Google Patents full text through a page summary, 2026-12-03); facts only | D-004, D-006 |
| SRC-3 | IPCC (2006) Guidelines for National GHG Inventories, Vol. 3, ch. 3, section 3.9 (EDC/VCM), Tables 3.17-3.19 | balanced process: 0.0083 t/t vent CO2, 0.286 t/t combustion CO2, 0.47 t ethylene/t; 5 g CH4/GJ of natural gas | read for the Tier 1 entry (2026-11-05), not re-read | D-011, D-013 |
| SRC-4 | Commission Implementing Regulation (EU) 2021/447, Annex (EU ETS VCM product benchmark) | 0.171 t CO2e/t, mean of the 10 % best EU installations 2016-2017 | read for the Tier 1 entry, not re-read | D-013 |
| SRC-5 | NIOSH Pocket Guide to Chemical Hazards: vinyl chloride (npgd0658) and ethylene dichloride (npgd0271), https://www.cdc.gov/niosh/npg/ | VCM: LEL 3.6 %, UEL 33 %, potential occupational carcinogen (liver), OSHA PEL 1 ppm TWA; EDC: LEL 6.2 %, UEL 16 %, flash point 56 F, potential occupational carcinogen, NIOSH REL 1 ppm, IDLH 50 ppm | read (2026-12-03); US government, public domain; facts only | D-009 |
| SRC-6 | `chemicals` 1.5.2 and `thermo` 0.6.1 (Caleb Bell, MIT), queried | ideal-gas formation enthalpies (ATcT; CRC for 1,1,2-trichloroethane and chloral, TRC for chloroprene), entropies, Poling et al. heat capacities or fits to TRCIG/Joback (process/materials.yaml); liquid heat capacities (HEOS_FIT for EDC, VCM and water; DADGOSTAR_SHAW for the others), heats of vaporization (HEOS_FIT; DIPPR_PERRY_8E for 1,1,2-trichloroethane and chloroethane; MORGAN_KOBAYASHI, an estimation, for chloroprene and chloral), vapour pressures (HEOS_FIT; WAGNER_MCGARRY; ANTOINE_WEBBOOK) | queried; single facts (library ADR 0037) | materials, D-005, D-008, scripts/balance.py |
| SRC-7 | processes/ethylene-1, chlor-alkali-1, asu-1 (this library) | the products ETHYLENE (>= 99.95 mol% C2H4, ethane the rest), CL2 (stream S42: 99.19 wt% Cl2, 0.81 wt% O2, 400 kPa(a), 313 K), NAOH (50 wt%), GOXP (99.71 mol% O2, 31 bar(a)) | library | D-003, D-011 |
| SRC-8 | processes/vcm-1 at e4cb2127 (the Tier 1 entry) | its dataset `vcm-balanced-oxygen`: BREF and IPCC parameters, the residue and vent-CO2 reasoning | library | D-012 |

## D-001 Route and boundary (2026-12-03)

**Decided.** Keep the Tier 1 entry's route: the balanced EDC process with oxygen-based
oxychlorination and thermal cracking, the one about 90 % of the world's plants run (SRC-1
11.2.2). Ethylene is chlorinated directly with chlorine (R-101) and oxychlorinated with the HCl of
the cracker and pipeline oxygen (R-201); the EDC of both is purified and cracked (F-401) to VCM
and HCl; the HCl goes back to oxychlorination, so no EDC and no HCl cross the boundary. Within
the route the variants are: high-temperature direct chlorination (HTC), a fixed-bed oxygen-based
oxychlorinator with an ethylene recycle gas, and an integrated incinerator for the vents and
the liquid residues with caustic scrubbing.

Boundary: from ethylene, chlorine, oxygen, natural gas and caustic soda at the battery limit to
liquid VCM to storage, the two stacks and the pretreated effluent to the site's biological
treatment. Inside: everything SRC-1's figure 11.1 names for a balanced unit, plus the residue
incinerator (SRC-1 11.2.2.6). Outside: VCM storage, the shared biological treatment, the site's
cooling-water and refrigeration plant (their duties are the inventory's utilities).

**Why.** The open BREF gives every step's conditions and the plant-level consumptions to check
the result against; an open patent (SRC-2) gives a complete, quantified oxygen-based
oxychlorination feed with conversion and by-product selectivities, which is what the HCl balance
needs. HTC is chosen over LTC because half the EU plants use it, its heat distils the EDC (SRC-1
11.2.2.1) and its product needs no wash.

**Rejected.**
- Air-based oxychlorination: a large vent and lower selectivity (SRC-1 11.4.1.1.2); a third of
  EU plants; no quantified open example read.
- A fluidised-bed oxychlorinator, which SRC-1 says is more widely used: no open source read gives
  its per-pass conversion, oxygen excess and by-products together, as SRC-2 does for the fixed
  bed. The balance would change little (BREF: 98-99 % HCl conversion either way); the bed type
  matters for the catalyst loss (D-011) and the copper in the effluent.
- LTC direct chlorination: needs a wash of the product and more distillation energy (SRC-1).
- Unbalanced units importing or exporting EDC or HCl; the acetylene route (Chinese plants, a
  mercury catalyst); catalytic cracking (not used in the EU); ethane chlorination and HCl
  oxidation to chlorine (emerging, SRC-1 11.2.1, 11.5).
- Recovering the incinerator's HCl and recycling it to oxychlorination (many sites, SRC-1
  11.2.2.6): a second HCl source would need an anhydrous HCl recovery from the absorber's acid,
  which no open source quantifies. Neutralising it is the conservative choice and is what makes
  the chlorine use 595 kg/t, beside the BREF's 590 (D-010, D-013).

## D-002 Capacity and product (2026-12-03)

300 kt/a of VCM in 8000 h, 37.5 t/h (ASSUMED normalisation basis; the BREF's EU plants make 150 to
435 kt/a, SRC-1 Table 11.1). The product is the VCM column's condensate at 600 kPa(a) and 313 K,
99.997 wt% VCM with 15 ppm chloroprene (standing for the cracking by-products), 13 ppm EDC and
6 ppm HCl (the column splits, D-007); the HCl traces are neutralised before storage in a plant
(SRC-1 11.2.2.5), not modelled.

## D-003 Feeds (2026-12-03)

The library's producers (SRC-7): ethylene-1's polymer-grade ethylene (99.95 mol%, ethane the rest)
to both reactors; chlor-alkali-1's dry chlorine gas with its 0.81 wt% oxygen, which acts as the
substitution inhibitor SRC-1 names and leaves with the DC vent; asu-1's GOX (99.71 mol% O2, the
rest counted as argon), let down from 31 bar(a) to 800 kPa(a); chlor-alkali-1's 50 wt% caustic.
Natural gas is taken as methane (ASSUMED). The Tier 1 entry's links to ethylene-1, chlor-alkali-1
and asu-1 are kept: they are still right (D-011).

## D-004 Reactions, conversions and the chlorinated by-products (2026-12-03)

**Direct chlorination (R-101, `selectivity:` on Cl2).** All the chlorine reacts with 1.005 mol of
ethylene per mol (ASSUMED slight excess, SRC-1: either reactant may be in slight excess); 99.4 % of
it to EDC and 0.3 % to **1,1,2-trichloroethane** by substitution (EDC + Cl2 -> C2H3Cl3 + HCl), ASSUMED
inside the BREF's "more than 99 % EDC, less than 1 % others, mainly 1,1,2-trichloroethane and
ethyl chloride". The substitution's HCl and the excess ethylene leave with the DC vent.

**Oxychlorination (R-201, conversions per reaction).** SRC-2 Example 3, per mol of ethylene
converted: 99.12 % to EDC (C2H4 + 2 HCl + 0.5 O2 -> EDC + H2O), 0.13 % burnt to COx (taken as CO2),
0.25 % to **chloroethane** (C2H4 + HCl), 0.10 % to **chloral** (C2H4 + 3 HCl + 2 O2 -> C2HCl3O +
3 H2O) and 0.40 % to other impurities, lumped as **1,1,2-trichloroethane** (C2H4 + 3 HCl + O2 ->
C2H3Cl3 + 2 H2O); 99.0 % of the HCl is converted. The selectivities are on ethylene: SRC-2's
Example 3 labels each one "Selectivity of ethylene to ..." (EDC, COx, ECl, chloral, impurities;
re-read 2026-12-03 after the review of PR #607). Restated per
reaction as shares of the inlet HCl (process/reactions.yaml: 0.98134 to EDC, 0.00124, 0.00149
and 0.00594 to the by-products) and, for the combustion, of the inlet ethylene (0.000225 at the
2.863 mol per mol of the spec). The selectivity form of core is not used here because of L-1.
The inlet holds SRC-2's ratio, 2.863 mol ethylene per mol HCl, and 5.73 mol% oxygen (two design
specifications); the oxygen is then 92 % converted (SRC-2: 90.9 %).

**Cracking (R-401).** 55 % of the EDC per pass (SRC-1: 50-65 %), 99 % of it to VCM (SRC-1: yields of
95-99 %); the other 1 % as **chloroprene** with HCl (2 EDC -> C4H5Cl + 3 HCl), the model compound
of the cracker's by-products (acetylene, chloroprene, methyl chloride, benzene, 1,1-dichloroethane,
coke; chloroprene is among the light ends SRC-1 names). Acetylene, and with it the hydrogenation of
the HCl, is not modelled.

**Named by-products and where they go.** 1,1,2-trichloroethane (DC and oxychlorination) and
chloral leave with the heavy ends of C-302 (with 0.3 % of the EDC to keep them mobile); chloral
mostly with the quench water (70 %, SRC-1: chloral accumulates in the water phase) to the
effluent; chloroethane and chloroprene with the light ends of C-301 (with 0.2 % of the EDC). Light
ends 16.2 kg/t, heavy ends 16.8 kg/t, 33.0 kg/t in all, inside SRC-1's 20-62 kg/t; the BREF's
"three times more heavies than lights" is not reproduced (the cracker's 1 % as chloroprene
makes the lights 7.1 kg/t of the 16.2), a consequence of the model compound. Both go to the
incinerator X-501 (D-010).

**Rejected.** Kinetics: no open rate law for the copper catalyst or the cracking was read; the
conversions are the sources' and the reactors carry no size.

## D-005 Pressures, temperatures and the heats of reaction (2026-12-03)

ASSUMED design values inside the sources' ranges: R-101 boiling at 393 K and 250 kPa(a) (EDC's
saturation 391 K, SRC-6; BREF HTC "mostly about 100 C", up to 5 bar); R-201 at SRC-2 Example 3's
761 and 421 kPa(a), feed at 423 K (preheat 100-200 C), effluent at 503 K between the 483 K jacket
and the 506 K hot spot; the quench and condensers to 253 K at 380 kPa(a) (SRC-1 11.4.1.1.3); the
recycle compressor 380 to 800 kPa(a); C-301 at 150-200 kPa(a); C-302 at 110-130 kPa(a); EDC
pumped to 2.9 MPa, evaporated and superheated to 533 K in the convection section and cracked to
773 K at 2.3 MPa(a) (SRC-1: about 500 C, 1-4 MPa); the HCl column at 1200 kPa(a) (HCl's saturation
246.5 K, SRC-6) and the VCM column at 600 kPa(a) (VCM's saturation 313 K, cooling water).

The ideal-gas data (SRC-6) give -182.7 kJ/mol for direct chlorination and -240.1 for
oxychlorination, within 1.5 % of SRC-1's -180 and -239. Cracking comes out at +60.0 kJ/mol against
SRC-1's +71. The gap is the vinyl chloride's formation enthalpy: taken consistently from one
compilation, ATcT's values (VCM +22.1, EDC -130.09, HCl -92.173 kJ/mol) give +60.0, while CRC's
(VCM +37.2, EDC -126.4, HCl -92.3, as `chemicals` 1.5.2 packages them) give +71.3, the BREF's
figure; the NIST WebBook's give +62.7. The model uses ATcT's, because process/materials.yaml takes
every formation enthalpy from ATcT where the package has it (the best-evaluated, internally
consistent network) and mixing compilations within one reaction would be inconsistent. With
CRC's value the coil's duty Q9 would be 11.3 kJ/mol x 600 kmol/h = 1.9 MW higher (10 % of Q9) and
the natural gas about 0.20 GJ/t more (3.98 instead of 3.78 GJ/t, still inside SRC-1's 3.4-4.2).
The gap is recorded, not resolved.

## D-006 Oxychlorination loop, quench, purge and water treatment (2026-12-03)

The effluent of R-201 is cooled (E-202), quenched with water, which takes the unconverted HCl,
condensed at decreasing temperatures to 253 K and decanted (C-201/V201, ASSUMED split): the gas
keeps EDC near its vapour pressure at 253 K and 30 % of the chloroethane per pass; the organic
phase (wet crude EDC) goes to C-301; the acidic water (6.1 kmol/h HCl) is neutralised with 5 %
excess caustic (R-202) and stripped (C-202), the organics back to C-301, the water with 45 kg NaCl
per t of VCM to the effluent. The gas is recompressed (K-201) as the recycle; a purge to X-501
holds it at SRC-2's 80 mol% ethylene (the third design specification of the loop; 0.19 % of the
gas, 2.7 kg/t, 2.0 kg/t of it ethylene). The recycle carries 13 % argon from the oxygen's inerts,
2.2 % ethane and 3.6 % CO2: SRC-2's "20 % inerts". SRC-1's oxygen-based vent is 1-5 % of the air
case; ours is about 75 Nm3/h. Every split is ASSUMED.

## D-007 Distillation (2026-12-03)

Component splits, ASSUMED: C-301 takes the water and the light ends overhead (chloroethane 99 %,
chloroprene 95 %, all VCM and dissolved gases, 0.2 % of the EDC through azeotropes), the water
decanted; C-302 takes 99.7 % of the EDC overhead as the cracker feed (99.98 wt% EDC, above the
BREF's 99.5 %) and leaves the heavies with 0.3 % of the EDC; C-401 takes 99.999 % of the HCl
overhead; C-402 takes 99.95 % of the VCM overhead, the unconverted EDC (496 kmol/h) back to C-301.
The column duties rest on ASSUMED reflux ratios: C-302 0.8 (EDC/1,1,2-trichloroethane relative
volatility about 2.5 at 373 K, SRC-6, minimum reflux about 0.4), C-401 1.0, C-402 0.4 (VCM/EDC about
10), and on an overhead vapour of 15 % of C-301's feed. No stage count is set.

## D-008 Energy balance and utilities (2026-12-03)

`cheme process propagate` writes three conversion duties on the elements basis (core ADR 0059):
R-401's coil Q9 (18.6 MW: superheat from 533 to 773 K and the reaction), the rest of R-201's heat
Q2 and the rest of R-101's heat Q20. `scripts/balance.py` (library ADR 0027) gives every other
duty and power from one enthalpy basis (liquids at constant heat capacity from 298.15 K, vapours
through the heat of vaporization at 298.15 K and the ideal-gas heat capacity, SRC-6), the adiabatic
mixers' temperatures, and the furnace's natural gas.

**Heat integration, no steam import (amended by D-016: 1.85 MW of MP steam imported to C-402).**
- R-201 raises 17.3 MW of MP steam (about 1800 kPa(a), below the 483 K jacket): the feed preheater
  E-201 (4.0 MW), C-301 (1.6), C-402 (4.7), the stripper C-202 (0.3), C-401 (3.4), and the rest (Q2,
  3.3 MW) to C-302.
- R-101's heat (15.1 MW, boiling EDC at 393 K) covers the rest of C-302's reboiler (Q1, 14.3 MW,
  HTC, SRC-1 11.2.2.1); its remaining 0.7 MW (Q20) goes to its condenser on cooling water.
- So the plant imported no steam until D-016 (1.85 MW to C-402, 0.18 GJ/t), where SRC-1 reports 0.3-1.7 GJ/t of steam and 0.43-3.5 GJ/t
  recovered: the design uses both reaction heats in full, an idealisation of a modern integrated
  unit (no losses, no stripping steam beyond the stripper's boil-up). The quench heat of the
  cracked gas (E-402, 22.7 MW) is not recovered (SRC-1: it often is, for distillation).
- The script checks that R-201's steam does not exceed its users and that C-302 is covered; a
  change of the duties needs propagate and the script re-run until both agree (L-3).

**Furnace F-401.** Absorbs 33.9 MW: the coil Q9 and the convection section Q10 (15.2 MW: EDC from
353 K liquid to 533 K vapour). The firebox burns methane with air at 2.5 mol% O2 in the wet flue
gas (a design specification; about 3 % dry, SRC-1 Table 11.2's reference); the fuel follows from
its energy balance with the flue gas at 453 K and a 2 % casing loss (ASSUMED): 2684 kg/h, 90.8 %
on the LHV, 3.58 GJ/t. With the incinerator's 150 kg/h support fuel (ASSUMED, D-010) 3.78 GJ/t,
inside SRC-1's 3.4-4.2 GJ/t. SRC-1: furnaces of 10-20 MW, so two or three in practice.

**Electricity, 111 kWh/t (SRC-1: 110-210, lower for oxygen).** K-201 1.25 MW (isentropic, 0.75,
drive 0.95); refrigeration of C-201's condensers to 253 K 1.40 MW (COP 2.0, ASSUMED) and of
C-401's condenser 1.24 MW (COP 1.8, ASSUMED); pumps 0.26 MW (the EDC feed pump to 2.9 MPa, 0.11
MW, and 0.15 MW for the others, ASSUMED). The refrigeration's heat goes to cooling water with the
condensers' (Q13, Q17).

**Cooling water, 2.03 kWh/kg** in all (Q11 to Q20), the largest the cracked-gas quench (Q16,
0.60 kWh/kg) and C-302's condenser (Q15, 0.48 kWh/kg).

**Rejected.** A DWSIM simulation: no qualified property package for the chlorinated hydrocarbons
with HCl and water (L-2). Steam export: none is left once the columns are served.

## D-009 Hazards (2026-12-03)

- **Carcinogens.** VCM is a known human carcinogen (liver angiosarcoma; IARC Group 1) and EDC a
  potential occupational carcinogen (SRC-5; IARC Group 2B; the IARC classifications not re-read in
  this work). Closed systems, vent collection to X-501, LDAR and the fugitive emissions (SRC-1:
  medians 8 g EDC and 7 g VCM per t) are the design's first concern at the next stage.
- **Flammability.** VCM (3.6-33 vol%), EDC (6.2-16 vol%, flash point 13 C), ethylene (SRC-5 for the
  first two). The oxychlorinator mixes ethylene with oxygen: SRC-1 and SRC-2 keep the mixture
  outside the explosive range by the ethylene excess, the oxygen at 5-6 % of the inlet and the
  recycle's 80 % ethylene; oxygen injection with flame-arresting design, oxygen analysers and
  trips are needed (SRC-1 11.4.1.1.2). The DC vent holds 57 mol% oxygen with 25 % ethylene in our
  balance (the chlorine's oxygen and the ethylene excess): a flammable mixture to an incinerator,
  to be diluted or inerted.
- **Runaway.** `cheme process reactor-hazards` (screening, ideal gas): R-201's full adiabatic rise
  is 563 K from its 423 K inlet (MTSR 986 K): loss of shell cooling leads to a hot spot runaway and
  burning; the boiling-water shell is the safeguard. The direct chlorination is controlled by the
  boiling EDC. The cracking coil is endothermic. No TD24 or MTT is known (open input).
- **Toxic and corrosive.** Chlorine and HCl (dry: carbon steel; wet: corrosion), the 50 wt% caustic.
  The cracker feed must be dry (SRC-1 11.2.2.4).
- **VCM polyperoxides** form with oxygen (noted in pvc-1); the VCM column and storage are kept
  oxygen-free.
- **PCDD/F** form in oxychlorination (adsorbed on the catalyst, in the heavy ends) and must be
  destroyed in the incinerator (SRC-1 11.2.2.2, 11.2.2.6). Burning chlorinated vents and residues
  can also form PCDD/F **de novo** in X-501's flue gas as it cools (SRC-1 11.3.1.3, 11.4.3.5): the
  measure is the rapid quench directly after the combustion chamber (R-501, D-010); the residual
  PCDD/F after the scrubber are not estimated (declared exclusion `incinerator-residuals`, D-011).

## D-010 Wastes, incineration and the chlorine and HCl balance (2026-12-03)

**Incinerator X-501** (ASSUMED 1373 K, 6 mol% O2 in the flue gas, a design specification on its
air): the DC vent (9.5 kg/t), the oxychlorination purge (2.7 kg/t), the light ends (16.2 kg/t)
and the heavy ends (16.8 kg/t) with 150 kg/h of natural-gas support fuel (ASSUMED; no open
figure). Every organic burns completely to CO2, water and HCl (no Cl2 by the Deacon equilibrium,
no PCDD/F in the model). The flue gas is quenched and scrubbed with 5 % excess caustic (R-501),
the brine to the effluent, the gas to the stack. Its heat goes to cooling water (Q19); heat
recovery from it (SRC-1: 180-540 GJ/a) is not counted.

**HCl balance.** The cracker makes 609.5 kmol/h of HCl (600.4 with the VCM, 9.1 with the
by-products); the HCl column sends 99.999 % of it to R-201, which converts 99.0 %; the 6.1 kmol/h
left is neutralised in the quench water. The DC substitution adds 0.9 kmol/h to the DC vent. No
HCl is imported or exported: a balanced unit. The oxychlorinator makes 49 % of the EDC (297.5
kmol/h), the direct chlorination 51 % (312.3 kmol/h).

**Chlorine balance.** Chlorine in, 595.3 kg/t (stoichiometry for VCM: 567.3). Out: in the VCM,
and as NaCl in the effluent: the oxychlorinator's unconverted HCl (5.8 kg Cl/t), the
incinerator's HCl from the vents and residues (21.7 kg Cl/t), chloral in the effluent (0.6 kg
Cl/t). The excess over stoichiometry, 28 kg/t, matches SRC-1's 590 kg/t within 0.9 %.
Recovering the incinerator's HCl to oxychlorination (D-001, rejected here) would lower the
chlorine to about 573 kg/t and the caustic from 32.5 to about 7 kg NaOH/t.

**Effluent** (product:WW), 212 kg/t: water with 45 kg NaCl, 1.5 kg NaOH, 0.8 kg chloral and
traces of EDC per t (SRC-1: 0.5-1 m3/t; ours leaves out the washes and the safety water). The
copper fines of a fluid bed do not arise with the fixed bed.

**Solid wastes** (not in the flowsheet, lca/lca.yaml): the spent oxychlorination catalyst
(consumable and hazardous disposal, 91 g/t, SRC-1's midpoint, D-011), cracker coke (0.15 kg/t) and
pretreatment sludge (1.1 kg/t) cut off with their amounts.

## D-011 Preliminary gate-to-gate LCI (2026-12-03)

`lca/lca.yaml`, per kg of VCM (S40), single product, written by `cheme assess lca --write`.
Linked in the Atlas build (lca/mappings.yaml): ethylene to ethylene-1, chlorine and caustic to
chlor-alkali-1, oxygen to asu-1 GOX (the Tier 1 entry's three links kept, D-003), natural gas to
the shared natural-gas entry by mass; electricity, cooling water and the effluent through the
shared proxies. Emissions: the two stacks' CO2 (0.264 kg/kg: furnace 0.197, incinerator 0.067)
counted by component; the furnace's NOx, CO and CH4 estimated (`emission_estimates`: SRC-1's
median concentrations times our dry flue gas of methane at 3 % O2, 278.5 Nm3/GJ; SRC-3's 5 g
CH4/GJ). Gaps: the oxychlorination catalyst and its hazardous disposal (no entry); the zero-amount
emission keys of chlorinated organics without a biosphere identity. Declared exclusions with
their order of magnitude: fugitive EDC and VCM (SRC-1 medians 8 and 7 g/t), storage breathing,
the incinerator's residual pollutants (SRC-1 gives concentrations, no flows), the effluent's
pollutants. Cut off with their amounts: cracker coke and sludge; FeCl3, hydrogen and nitrogen
are named by SRC-1 but not quantified (TODO).

## D-012 Tier 1 against Tier 2, and what happens to the Tier 1 dataset (2026-12-03)

The hand-written Tier 1 dataset `lca/datasets/vcm-balanced-oxygen.yaml` is **removed**: a process
keeps one dataset from its flowsheet, not both (as phthalimide-1, tert-butanol-1 and
adipic-acid-1 did). Its sources are kept here (SRC-1, SRC-3, SRC-4) and in process.yaml; its only
consumer, pvc-1's `feed:VCMF`, now links `processes/vcm-1/lca/dataset.yaml` / `product:VCMP`
(D-014). Per t of VCM:

| | Tier 1 | Tier 2 | why |
|---|---|---|---|
| ethylene, kg | 465 | 466.6 | BREF midpoint given against the flowsheet's selectivities, purge, vents and dissolved losses |
| chlorine, kg | 590 (Cl2) | 595.3 Cl2 (600.2 of gas) | BREF value against the chlorine balance with neutralised HCl (D-010) |
| oxygen, kg | 139 (stoichiometry) | 130.2 | SRC-2's selectivities; the Tier 1 burnt the unconverted ethylene with oxygen |
| natural gas, GJ | 3.8 (BREF midpoint) | 3.78 | furnace balance plus support fuel (D-008) |
| steam, GJ | 1.0 (BREF midpoint, gross) | 0 | the reaction heats serve the columns (D-008) |
| electricity, kWh | 160 | 111 | the compressor, refrigeration and pumps calculated |
| caustic soda (100 %), kg | not counted (TODO) | 32.5 | neutralisation of the oxychlorination water and the incinerator's HCl |
| residues, kg | 28.5 (to treatment, a gap) | 33.0 incinerated inside | light and heavy ends burnt in X-501 (D-010) |
| direct CO2, kg | 240 | 264 | now with the residues' and vents' incineration and its support fuel |
| effluent, kg | 750 | 212 | the BREF midpoint against the flowsheet's water (washes and safety water left out) |

## D-013 Benchmarks (2026-12-03)

`benchmarks/chlorinated-organics.yaml` binds the new dataset by its new keys. Ethylene 0.467 kg/kg
against IPCC's 0.47 (just below it, as the BREF's newer plants; the BREF's own 0.46-0.47, inside,
is the oxygen and chlorine figures' document but no longer the dataset's input). Oxygen 0.130
against the BREF's 0.13-0.14: inside, now independent of the BREF (the oxygen follows from SRC-2's
selectivities). Direct CO2 0.264 t/t: below IPCC's 0.294 (older plants), above the EU ETS
best-10 % mean 0.171. A chlorine KPI is added against the BREF's 0.59 (0.595: 0.9 % above,
explained by neutralising the incinerator's HCl). The residue KPI is no longer bound: the light
and heavy ends are incinerated inside the boundary and are no exchange of the dataset (33.0 kg/t,
inside SRC-1's 20-62 kg/t, D-004). Natural gas, electricity and steam are discussed in D-008 against
SRC-1 Table 11.13.

## D-014 Consumers (2026-12-03)

`grep` of `processes/*/lca/mappings.yaml` for vinyl chloride and vcm-1: only pvc-1's `feed:VCMF`,
which linked the Tier 1 dataset kg for kg. It now links the Tier 2 dataset (`product:VCMP`, kg
for kg, the same 99.99+ wt% grade); pvc-1's own LCA is unchanged (`cheme assess lca --check`
current) because the link acts in the Atlas build; its DESIGN.md SRC-10 and D-011 and PROGRESS.md
say so. No proxy for vinyl chloride exists in lci/mappings.yaml.

## D-015 DWSIM scope and the cross-check of the cracking section (2026-12-16)

**Decided.** DWSIM 9.0.5 with Peng-Robinson (PR) simulates only the EDC evaporator and
superheater E401 (`process/simulation.yaml`, converged, `process/simulation-run.json`). The
package follows the thermodynamic-model-selection skill: weakly polar chlorinated hydrocarbons,
no ions, up to 29 bar(a); `interaction_parameters_available` is recorded false (not checked), the
conservative answer. Everything else stays on `cheme process propagate` and scripts/balance.py.

**Why the scope is this small.** The cracked gas, the HCl column C401 and the VCM column C402
carry HCl together with 3 to 4 ppm mol of water, which comes from the 4 ppm mol of water that
C301's decanter leaves in the EDC (recovery 0.999, D-007; a real drying column leaves a few ppm,
so the value stays). DWSIM's route refuses HCl with water as an electrolyte system
(`cheme.process-sim-electrolyte`), whatever the amount: the translation takes every component of
a feed above 1e-12 mole fraction and has no setting to leave a trace out of the simulated set.
The oxychlorination (quench, caustic neutraliser, stripper), EDC purification and incineration
blocks are water, HCl and caustic systems anyway (L-2). Leaving the trace water out would need
the flowsheet's composition or C301's recovery changed to a value no column reaches; that was
tried once and reverted, because a design value must not be changed to satisfy a tool.
H401, RF401 and PM401 are excluded as units without a material model. A core change that lets a
trace component below a stated limit be left out of the simulated set would allow the columns
(see the diagnostic below); not done here.

**Flowsheet change kept.** P3 (refrigeration of the HCl condenser) and P4 (pumps) ended at the
columns C401 and C402 as a second reboiler stream, which DWSIM's translation refuses; they now
end at two machine steps RF401 (Compressing) and PM401 (Pumping) of block PYR, which carry no
material stream. P3 and P4 keep their values.

**Cross-check of E401 (ADR 0113).** E401 is a critical unit: its duty Q10 sets the furnace's
convection section and, with Q9, the fuel (S44) and the LCI.

| quantity | hand balance | DWSIM (PR) | difference | class | critical |
|---|---|---|---|---|---|
| Q10, EDC 353 to 533 K at 2.9 to 2.8 MPa | 15242 kW | 14214 kW | -1028 kW, -6.7 % | property data (the script's constant liquid heat capacity and heat of vaporization against PR's enthalpy near EDC's critical region; not separated) | yes |

Open: not settled with data. Sizing the convection section against the more demanding value
(15242 kW) is the rule of ADR 0113; the plant is not final while this stays open.

**Diagnostic run, not a plant value (scratch, not committed).** To see what the columns would
give, the cracking section (E401, R401, E402, C401, C402, shortcut columns, same PR) was run once
on a scratch copy whose C301 water recovery was 1.0, so that the electrolyte refusal did not
apply. It filled nothing. It is reported so that the reviewer sees what a water-tolerant route
would show; none of these numbers is a plant value (except as amended by D-016, which books
the Q5 difference as the steam import Q21), and the ADR 0113 classification below is provisional
for them. Minimum reflux ratios: C401 0.63 (assumed 1.0), C402 0.26 (assumed 0.4);
about 23 and 21 theoretical stages.

| quantity | hand balance | DWSIM diagnostic | difference | class | critical |
|---|---|---|---|---|---|
| Q9 cracking coil | 18648 kW | 20611 kW | +1963 kW, +10.5 % | about 1001 kW property data (DWSIM's ChemSep formation enthalpies, EDC -129.79 and HCl -92.31 kJ/mol against ATcT -130.09 and -92.173 in process/materials.yaml; the check `sim-formation-data`); the residual about 962 kW is probably property data too (real-gas enthalpy of EDC and cracked gas at 2.3 to 2.8 MPa that the ideal-gas script omits), not separated | yes (coil duty, furnace fuel) |
| Q5 C402 reboiler | 4689 kW | 6534 kW | +1845 kW, +39 % | property data (enthalpy of the liquid and vapour streams), not model choice: DWSIM's reboiler minus condenser is 2208 kW at reflux 0.4 and again at 0.8 (condenser 4326 and 5562 kW, reboiler 6534 and 7770 kW), so the reflux or stage model does not move it (C402 has a total condenser, S40 leaves as liquid, so the partial-condenser point of C401 does not apply to it); the hand balance has 125 kW for that term (h(S40) + h(S43) - h(S39) of scripts/balance.py). Which side's enthalpies are right is not settled | yes (C402 reboiler sized from it; R-201's steam) |
| Q18 C402 condenser | 4564 kW | 4326 kW | -238 kW, -5.2 % | property data (the script's constant heat of vaporization of VCM at 313 K against PR) | yes |
| Q17 and Q8, C401 condenser and reboiler | 3480 kW with P3 (condenser alone 2237 kW), 3418 kW | 4658 kW, 4039 kW | condenser +108 % on the hand value alone | model choice: C401 has a partial condenser (S10, the HCl product, leaves as vapour, so the condenser only condenses the reflux, R x D x heat of vaporization as scripts/balance.py has it, which is right for that design); DWSIM's shortcut column models a total condenser and condenses the whole overhead, (R + 1) x D x heat of vaporization. The route's shortcut column does not model a partial condenser: `condenser: partial` there changes nothing (4657.9 kW either way, tested) and the partial form with a vapour product exists only for the rigorous column (`condenser: partial`, `vapor_flow`, stages and end specs), not run here. The difference cannot be closed with the current route and is not a fault of either number | yes (HCl column, refrigeration P3) |
| Q16 cooler E402 | 22679 kW | 22248 kW | -1.9 % | below the listing threshold | |
| bottoms temperature S39 | 368.2 K ASSUMED | 375.3 K predicted | +7.2 K | the assumption was off: the value was a guess, not a simulator disagreement; DWSIM's is the prediction at the specs | no |
| bottoms temperature S43 | 423.2 K ASSUMED | 428.8 K predicted | +5.6 K | same: the assumption was off | no |

Nothing in this table was written into the flowsheet, scripts/balance.py or the LCI, except
C-402's reboiler excess (6534 - 4689 = 1845 kW), which D-016 (2026-12-17) imports as MP steam
Q21. The run itself, its case file and its results, was not committed: the 6534 kW is recorded
only in this table and cannot be re-run from files in this folder (open input).

**Known weak spots (ADR 0113).** PR with kij = 0 for the HCl pairs (not fitted, no open data
read); HCl at 246 K and 1.2 MPa is a weak regime of a cubic EOS, so C401 numbers are screening
values. Shortcut columns (Fenske-Underwood-Gilliland) give no profile and no azeotropes; the
cracker is a conversion reactor (D-004). Status stays unreviewed.

## D-016 MP steam import to C-402's reboiler (2026-12-17)

**Decided.** The plant imports 1845 kW of MP steam (1800 kPa(a), 480 K) from the site header to
C-402's reboiler (utility MPS, energy stream Q21): 0.049 kWh/kg, 0.18 GJ/t of VCM. Until now it
imported none (D-008).

**Why.** The Rotterdam comparison (process-library#1887, #1904) read this entry's own DWSIM
diagnostic (D-015): C-402's reboiler is 6534 kW there against 4689 kW in the hand balance
(+1845 kW, property data; the reflux does not move it). Which enthalpies are right is not
settled, and R-201's 17.3 MW of steam is already fully used (D-008), so if DWSIM's duty holds the
plant must import the difference. The 6534 kW comes from D-015's uncommitted scratch run: the
cracking section only (E401, R401, E402, C401, C402), PR, shortcut columns, C-402 at reflux 0.4,
on a copy of the flowsheet whose C301 water recovery was 1.0 (so that DWSIM's electrolyte check
did not refuse the trace water), which the design does not use. No run file in this folder holds
the number; process/simulation-run.json covers E401 only and lists C402 as excluded. To re-run
it, set C301's water recovery to 1.0 in a scratch copy, remove C401 and C402 from the exclude
list of process/simulation.yaml and run the route; until that run is committed, the 1845 kW
rests on D-015's table. ADR 0113 sizes against the more demanding value; the LCI now
does the same, which is the conservative side for the inventory. The value is ASSUMED: it is the
difference of two models, not a design calculation, and stays open with D-015.

**What is not added, and why.**
- C-401's DWSIM excess (reboiler 4039 against 3418 kW, +621 kW): a model-choice difference. The
  shortcut column condenses the whole overhead (total condenser) where the design has a partial
  condenser with the HCl leaving as vapour (D-015), so the hand value is the right one for the
  design.
- R-101's spare 715 kW (Q20, from EDC boiling at 393 K) cannot serve C-402, whose bottoms boil at
  423 K (hand) or 429 K (DWSIM); it stays on cooling water.
- Heat losses of the steam system and the columns: not estimated. With them the import would
  rise towards the LVOC BREF's 0.3-1.7 GJ/t; the 0.18 GJ/t is still below that range because both
  reaction heats serve the columns in full (D-008).

**The hand balance is not changed.** scripts/balance.py keeps Q5 (4689.2 kW) from its own
enthalpies; Q21 is an import on top, booked on C-402 as a second steam inlet, so the column's hand
energy balance does not carry it: in the flowsheet's own enthalpies C-402's energy balance is open
by Q21's full 1845 kW (it stands for the enthalpy difference D-015 leaves open; no check covers
it, `cheme process streams` checks C402 for mass only). The
condenser Q18 and the cooling water are not changed: DWSIM's condenser (4326 kW) is 5 % below the
hand value, so the extra heat leaves with the bottoms in DWSIM's enthalpies, not to cooling water.

**Effect.** Steam import 0 -> 0.18 GJ/t (0.049 kWh/kg of heat); nothing else in the inventory
changes. Rejected: stating the import only as a bound in lca.yaml, which would leave the dataset
at zero steam where its own simulation says otherwise; adding C-401's model-choice excess.

## D-017 The Aspen Plus cross-check (2026-12-18)

An Aspen Plus V14 model of the simulated part (`process/aspen/vcm-1.inp`, `.bkp`, mapping `process/simulation.aspen-plus.yaml`) was drafted by `cheme process aspen-input`, built with the batch engine and compared with DWSIM's run (`process/simulation-run.aspen-plus.md`, ADR 0110, 0113). The simulated part is E401 alone (D-015), a heater from S34 (EDC at 353.15 K, 2.9 MPa) to S36 at 533.15 K and 2.8 MPa; the rest stays outside as in D-015. Peng-Robinson (PENG-ROB) on both sides.

Hand edits to the draft: EDC is `C2H4CL2-2` (the bare formula `C2H4CL2` is not in the databank; `-2` is 1,2-dichloroethane, 359 K in Peng-Robinson against 356.6 K measured, `-1` the 1,1-isomer at 330 K); chloral (CHLR) is `TRICHLOROACETALDEHYDE` (370.8 K) because the bare formula `C2HCL3O` resolves silently to dichloroacetyl chloride (380 K): CHLR is not in S34 or S36, so it affects no value; `HCL`, `NACL`, `NAOH` instead of the drafted `CLH`, `CLNA`, `HNAO`. Chloroprene (`C4H5CL`, 332.7 K), trichloroethane (`C2H3CL3`, 386.8 K, the 1,1,2- isomer) and chloroethane (`C2H5CL`, 285 K) were checked by boiling point and are the intended compounds. The model ends with no error and 1 warning (NaOH's vapour pressure at its normal boiling point looks unreasonable; NaOH carries no flow).

The case authors the outlet T and P, so the cross-check only tests mixing: flow and composition of S36 equal S34's (no listed difference). E401's duty is not mapped; read from Aspen's report it is 14 380 kW (the stream leaves fully vapour at 533.15 K), against DWSIM's 14 214 kW (+1.2 %) and the hand balance's 15 242 kW (D-015).

Classification (ADR 0113):
- Q10, Aspen 14 380 against DWSIM 14 214 kW (+1.2 %, below the listing threshold): **property data** (the pure-component constants and ideal-gas heat capacity of the two databanks under the same Peng-Robinson). An independent Peng-Robinson evaluation (thermo 0.6.1 with chemicals' constants, EDC from 353.15 K at 2.9 MPa to 533.15 K at 2.8 MPa) gives 13 959 kW, so three Peng-Robinson evaluations span 13.96 to 14.38 MW (3 %). Not critical in itself.
- The difference to the hand balance of D-015 (15 242 kW, constant liquid heat capacity and heat of vaporization of the script) is 6 to 9 % above all three Peng-Robinson values: the Aspen run supports the reading of D-015 that it comes from the script's constant heat capacity and heat of vaporization against Peng-Robinson's enthalpy near EDC's critical region, but does not decide which side is right (Peng-Robinson's liquid enthalpies near the critical point are themselves not validated here). It stays open as D-015 says; critical (convection section, furnace fuel); sizing keeps the more demanding 15 242 kW.

Open: D-015's Q10 item, unchanged. The tracker is #1942.

## Method and dependency table

| quantity | method | depends on |
|---|---|---|
| S1, S2 | design specification `rate` (core ADR 0070), S1 following S2 | 300 kt/a, 1.005 mol C2H4 per mol Cl2 (D-002, D-004) |
| S11, S12, X201's purge | specifications `oxy-ethylene`, `oxy-oxygen`, `oxy-purge` | SRC-2 Example 3 (D-004, D-006) |
| S23, S55, S45, S52 | specifications `caustic-oxy`, `caustic-flue`, `furnace-air`, `incinerator-air` | D-008, D-010 |
| S10, S13, S43 | tears (core ADR 0060) | the loops |
| R101, R201, R401, X501, H401, R202, R501 outlets | conversion steps | D-004, D-005, D-010 |
| Q2, Q9, Q20 | conversion duties (core ADR 0059) | ideal-gas data (SRC-6), the other energy streams of R201 and R101 |
| E401 | DWSIM 9.0.5, Peng-Robinson; compared with propagate, nothing overwritten | D-015 |
| Q1, Q3 to Q8, Q10 to Q19, P1 to P4, S44, T of S13, S14, S30, S60 | scripts/balance.py (library ADR 0027) | SRC-6, the ASSUMED refluxes, COPs, efficiencies (D-007, D-008) |

## Core features used (core 1.13.0)

Conversion steps with `selectivity:` (R101) and with conversions per reaction (R201, R401), their
duties on the elements basis with other energy streams of the same step (ADR 0059); component
separators with three outlets; eight design specifications, one with a follower, a ratio and a
fraction target, and a split varied (ADR 0070); three tears (ADR 0060); combustion and
neutralisation steps; BFD/PFD generation; reactor hazard screening; LCA dataset with combustion
estimates, a consumable with disposal and cut-offs.

## Core limits hit (each a candidate core issue)

- **L-1** In core 1.13.0's validator a second step with `selectivity:` is checked against no
  reactions (`declared` rebound in `_reactor_rules`): R201 and R401 failed with "the key is a
  reactant of none of its reactions". Worked around with conversions per reaction in
  process/reactions.yaml (the same extents). Reported and fixed upstream in
  ChemE-as-Code/core#336 (closed), after the 1.13.0 pin.
- **L-2** No property package covers the chlorinated hydrocarbons with HCl, water and salt
  (`property_method` a placeholder): the condensers, reboilers, quenches and mixers are the balance
  script's, on an ideal-gas vapour (also EDC at 2.8 MPa, near its critical point, where the
  departure is several kJ/mol) and constant liquid heat capacities; the heats of solution of HCl
  and the salts are left out except the neutralisations'.
- **L-3** A design specification cannot target an energy balance: the furnace's fuel (S44) comes
  from the script and propagate is re-run until the script's values and the propagated duties
  (Q2, Q9, Q20) agree. Core issue ChemE-as-Code/core#409 (opened with this entry).
- **L-4** No column model for these mixtures: the splits are specified and the reboiler and
  condenser duties rest on ASSUMED reflux ratios, not on stages (D-007).

## Open inputs

- An open, quantified fluidised-bed oxychlorination example; the copper catalyst's loss rate for
  the fixed bed.
- Cracking kinetics and by-products (acetylene, chloroprene, coke) at the chosen conversion; the
  furnace's real efficiency and decoking interval.
- The incinerator's support fuel, its HCl recovery and its residual emissions (PCDD/F, Cl2).
- Flammability of the DC vent and the oxychlorination feed; TD24 and MTT of R-201; relief cases.
- Plant data for the steam balance (the BREF's 0.3-1.7 GJ/t import against our 0.18, D-016).
- A committed record of the DWSIM diagnostic behind Q21 (D-015, D-016): C-402's reboiler of
  6534 kW was run once on a scratch copy (C301 water recovery 1.0) and not committed; commit
  that run (case and results, with core's and DWSIM's versions) or re-run C-402 on the committed
  flowsheet once core can leave a trace component out of the simulated set.
