# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Neopentyl glycol by aldol addition of isobutyraldehyde and formaldehyde and hydrogenation of
the hydroxypivaldehyde, candidate issue ChemE-as-Code/process-library#1419, a continuous Tier 2
entry of the library. Concept stage: design basis, balanced BFD/PFD solved by core, duties,
equipment list, reactor-hazard screen and a preliminary gate-to-gate LCI. Out of scope here:
P&IDs, layout, HAZOP, TEA, datasheets.

Starting point (2026-12-10): library `main` at 162248c with the core pin 067587f (v1.14.0).
Core solves loops with design specifications and component separators (core ADR 0070)
together with tear streams (ADR 0060); this entry uses both, so the whole material balance is
calculated by `cheme process propagate` from the feeds' compositions, the reactions and the
specified splits. Templates: `1-4-butanediol-1` (formalin and a hydrogenation with a cycle gas,
a balance-output script) and `acetic-anhydride-1` (structure). Requires cheme-as-code 1.14.

**Clean-room build.** This entry was written only from open sources: patents (Google Patents
machine text), an open-access review, PubChem, the NIST WebBook, an OECD SIDS report, a
producer's sales specification and press releases, and the open-source `chemicals` and
`thermo` packages. No encyclopedia article, licensed database or other non-open source was read
for it; the issue's encyclopedia pointer was not used.

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read
in this work.

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | US 4 855 515 A, Eastman Kodak Co., filed 1987-08-12, published 1989-08-08: Process for the production of neopentyl glycol, https://patents.google.com/patent/US4855515A/en | Detailed description and FIG. 1-3: aldol feed isobutyraldehyde / formaldehyde / triethylamine 1.1 / 1.0 / 0.04 mol, 44 % formalin, two recirculating reactors at 90 C and 10 psig, 33 and 27 min; column D1 returns unreacted isobutyraldehyde and amine; hydrogenation over Mn-promoted copper chromite (claim 2: 45-47 % CuO, 45-47 % CuCr2O4, 2-8 % MnO2) at 160-170 C and 500 psig, WHSV 1.0 1/h (9:1 product recycle) and 0.1 1/h in two beds, 4 % and 0.2 % hydroxypivaldehyde left; outlet about 64 % NPG, 25 % water; D2 with caustic (esters saponified, amine freed), D3 extractive amine recovery, D4 salt flash, D5 drying, D6 refining; yields 90.6 % NPG, 7.1 % isobutanol, 2.3 % carboxylic salts on isobutyraldehyde; 87 % NPG, 8.3 % methanol, 3.7 % salts on formaldehyde | read (Google Patents, the yields, ratios and conditions re-checked on the page); patent, facts only | D-001, D-004 to D-007, benchmark |
| SRC-2 | US 3 975 450 A, Eastman Kodak Co.: Cannizzaro route with sodium carbonate, https://patents.google.com/patent/US3975450A/en | Examples 1-3: IBAL : HCHO about 1 : 2, about 0.5 mol Na2CO3 per mol IBAL, 87-90 C; yields 82.5 % (batch) to 98.7 % on IBAL (back-mixed reactor with a column), ester below 0.3 %; NaOH and Ca(OH)2 routes leave formate to dispose of | read (through the research step); patent, facts only | D-001 (variant) |
| SRC-3 | US 7 368 612 B2, Mitsubishi Gas Chemical, https://patents.google.com/patent/US7368612B2/en | IBAL/HCHO 0.8-1.6, amine 0.001-0.5 eq; 70-95 C; low boilers stripped at 40-80 C and 25-95 kPa; Reference Example 1 crude 62.1 % HPA, 28.5 % water, 1.5 % NPG, 1.6 % HCHO, 1.3 % amine, 0.95 % HPA-NPG ester; stripped at atmospheric pressure the ester rose to 7.5 % | read (through the research step); patent, facts only | D-004 |
| SRC-4 | EP 0 935 594 B1, LG Chem: continuous production of neopentyl glycol, https://patents.google.com/patent/EP0935594B1/en | IBAL 1.0-1.3 mol per mol HCHO, trialkylamine 0.03-0.06; 70-90 C, 1-3 h; Example 1 aldol product (wt%): HPA 52.6, water 28.9, IBAL 7.4, amine and salts 4.6, NPG 1.2, ester 3.0 (38 % formalin); Raney Ni at 150 C, 69 bar; product 99.5 wt% | read (through the research step); patent, facts only | D-004 (comparison), D-005 |
| SRC-5 | US 9 353 032 B2 and US 9 133 083 B2, OXEA GmbH (now OQ Chemicals), https://patents.google.com/patent/US9353032B2/en | IBAL : HCHO 1 : 1 to 1 : 1.2, amine 1-20 mol%, 80-95 C, formalin 20-50 %; Ba/Mn-doped copper chromite at 8 MPa, 120-155 C, LHSV 1.2-3.0: conversion 99.7-99.9 %, NPG selectivity 98.9-100 %; isobutanol from IBAL hydrogenation and retro-aldol | read (through the research step); patents, facts only | D-005 |
| SRC-6 | US 4 250 337 A, Chemische Werke Huels (1978), https://patents.google.com/patent/US4250337A/en | two-stage Ba-copper chromite hydrogenation at 200-300 bar, first stage 145 C, conversion above 99 %, selectivity 96.5-97.8 %; distillation at 124 mbar, 146-148 C, 99.3-99.6 % NPG | read (through the research step); patent, facts only | D-005, D-007 |
| SRC-7 | US 3 808 280 A, BASF (1974), https://patents.google.com/patent/US3808280A/en | tertiary amine 0.5-25 mol% on IBAL, 60-95 C; by-products esters, aldoxanes, acetals and amine formate, 2-6 % of the HPA; the amine freed from its formate by caustic at pH 12-13 and distilled; hydrogenation over Ni/Cu/Mn on silica, 150 C; distillation with 15-20 trays above the melting point; product mp 127.5-128.5 C | read (through the research step); patent, facts only | D-004, D-006, D-007 |
| SRC-8 | Review of the hydrogenation of hydroxypivaldehyde to neopentyl glycol, Molecules 26 (2021) 5822, doi:10.3390/molecules26195822 (open access, CC BY) | section 1: world capacity about 220 kt/a (2000) and 400 kt/a (2008), the producers; Table 1: catalysts (Cu-Zn-Zr, Ru, Ni, copper chromite) and their conversions and selectivities; formic acid decomposes in the hydrogenation | read (through the research step); facts only | D-001, D-005, coverage |
| SRC-9 | BASF press releases P-19-345 (26 Sep 2019) and APAC-25-123 (20 Oct 2025), basf.com | BASF neopentyl glycol capacity 215 kt/a (2019, four sites) and 335 kt/a with the 80 kt/a Zhanjiang plant (2025) | read (through the research step) | D-002 |
| SRC-10 | NIST Chemistry WebBook, 2,2-dimethyl-1,3-propanediol (C126307), https://webbook.nist.gov/cgi/cbook.cgi?ID=C126307 | solid formation enthalpy -551.0 kJ/mol; enthalpy of vaporization 79.4 kJ/mol at 415 K; a solid-solid transition near 314 K (12-14 kJ/mol) and fusion near 401-403 K (4.2-4.7 kJ/mol) | read (through the research step); US government data, facts only | reactions check, C-304's heat of vaporization |
| SRC-11 | Eastman, NPG 90 glycol sales specification (salespec.eastman.com, 71000218) | water 9.5-10.5 %, NPG at least 99.0 % on a dry basis, colour at most 15 Pt-Co | read (through the research step) | D-007 (product grade check) |
| SRC-12 | The `chemicals` 1.5.2 and `thermo` 0.6.1 packages (C. Bell, MIT), queried 2026-12-10 | formation enthalpies at 298.15 K, kJ/mol: liquid isobutyraldehyde -247.3, isobutanol -334.7, formic acid -425.0, triethylamine -127.7 (CRC), water -285.825, methanol -238.4 (ATcT); gas formaldehyde -109.16 (ATcT); gas hydroxypivaldehyde -393.09 (Joback), NPG -447.0 (Yaws), ester -888.97 (Joback); NaOH liquid -416.88; Morgan-Kobayashi heats of vaporization at 298.15 K of HPA 62.63, NPG 86.84, ester 153.86; normal boiling points (NPG 480.15 K, HPA 446.15 K, the ester's 664.5 K an estimate); NPG melting point 400.15 K; liquid heat capacities and heats of vaporization as process/materials.yaml lists them with their methods | open-source packages; single values, facts only, with their source; not open data (library ADR 0037); the underlying works were not read here | materials, reactions, scripts/balance.py |
| SRC-13 | OECD SIDS Initial Assessment Report, 2,2-dimethyl-1,3-propanediol (CAS 126-30-7) | oral LD50 rat 3200 mg/kg; low priority for further work; thermal decomposition above 120 C in strong base to methanol, isobutanol, isobutyraldehyde and formaldehyde; water solubility high, log Pow 0.12 | read (through the research step) | D-008 |
| SRC-14 | US 6 545 189 B1, Neste Chemicals Oy: Ni / Ni-Cr hydrogenation of HPA in methanol at 70 C and 70 bar, conversion 91-93 %, selectivity 98.5-99.7 % | read (through the research step); patent, facts only | D-005 (rejected alternative) |
| SRC-15 | PubChem (PUG REST) CID 31344 and ChEBI (OLS search) | formula C5H12O2, InChIKey SLCVBVWXLSEKPL-UHFFFAOYSA-N, IUPAC name 2,2-dimethylpropane-1,3-diol; CHEBI:143768; CAS numbers of HPA (597-31-9), the ester (1115-20-4) and the other components | read 2026-12-10 | registry, materials |
| SRC-16 | processes/2-ethylhexanol-1, formaldehyde-1, hydrogen-1, chlor-alkali-1 (this library) | the feeds' grades: isobutanal 99.9 wt%; formalin 50 wt% with 0.28 wt% methanol; hydrogen 99.9 mol% with nitrogen at 2850 kPa(a); caustic soda 50 wt% | library, internal | D-003, D-010 |

"Through the research step" means a research pass of this work read the page (Google Patents
machine text, the review, the NIST and OECD pages) and recorded the values with their locators;
SRC-1's ratios, conditions and yields were re-read on the patent page for this entry.

## D-001 Route and boundary (2026-12-10)

Decided: the aldol-hydrogenation route as Eastman's continuous process (SRC-1):
(CH3)2CHCHO + HCHO -> HOCH2C(CH3)2CHO with triethylamine, then HOCH2C(CH3)2CHO + H2 ->
HOCH2C(CH3)2CH2OH over copper chromite; caustic treatment, amine recovery, salt evaporation and
distillation. The boundary is the plant gate: isobutyraldehyde, formalin, hydrogen, caustic
soda and amine make-up in, utilities from the site, the methanol-isobutanol cut to the site's
fuel, the salt residue and the heavies to incineration, the effluent to the site's treatment,
the product molten to the flaker (flaking and bagging outside the boundary).

SRC-1 is chosen because it is the only open source read here that gives the whole train with
the overall yields on both raw materials, which is what a library entry can be built and
checked on. The newer catalysts (SRC-5, SRC-8: Ba/Mn copper chromite, Cu-Zn-Zr, Ru) reach
98-100 % selectivity; this entry keeps SRC-1's older yields, a conservative choice (L-1).

Rejected:
- **Crossed Cannizzaro route** (SRC-2): isobutyraldehyde + 2 HCHO + NaOH -> NPG + HCOONa (or
  with Ca(OH)2 or Na2CO3). One mole of formate per mole of glycol, about 0.65 t of sodium
  formate per t of NPG by stoichiometry, needs an outlet; the base is consumed and the formate
  is a co-product to allocate. SRC-2's yields are high (up to 98.7 % on isobutyraldehyde), but
  the open source read gives no full purification train and no utility data. A second variant
  entry is a candidate (open item O-1).
- **Nickel hydrogenation in methanol** (SRC-14) or Raney nickel (SRC-4): lower conversion per
  pass or a different solvent system; SRC-1 hydrogenates the aqueous crude directly.
- **Crystallisation of hydroxypivaldehyde** before the hydrogenation (SRC-3): an extra unit
  operation not needed for the aqueous hydrogenation of SRC-1.

## D-002 Capacity, product and operating hours (2026-12-10)

80 kt/a of neopentyl glycol in 8000 h (10 t/h), ASSUMED: a normalisation basis for the
inventory, the size of one new single train (BASF's Zhanjiang plant, SRC-9), not an owner
figure. The product is C-304's distillate, molten at 413 K (above the 400 K melting point,
SRC-12): 99.76 wt% NPG with 0.19 wt% hydroxypivaldehyde and 0.04 wt% water as the ASSUMED splits
give it; commercial grades are at least 99.0 % (SRC-11).

## D-003 Feeds (2026-12-10)

Isobutyraldehyde from the library's 2-ethylhexanol-1 (its oxo co-product, 99.9 wt%, taken as
pure; its 0.1 wt% n-butanal not modelled). Formalin 50 wt% with 0.28 wt% methanol from
formaldehyde-1, as 1-4-butanediol-1 takes it; the sources use 37-50 % (SRC-1 44 %, SRC-5
20-50 %), and a stronger formalin carries less water through the plant. Hydrogen 99.9 mol% from
hydrogen-1, compressed at the battery limit to 3700 kPa(a) (ASSUMED; that compression is not
in this inventory, O-4). Caustic soda 50 wt% from chlor-alkali-1. Triethylamine make-up taken as
pure; no library producer. The feeds' flows are solved by core's design specifications.

## D-004 Aldol addition and stripping (2026-12-10)

R-101 is two recirculating loop reactors in series at 363 K and 10 psig (170 kPa(a)), 33 and
27 min (SRC-1). Two design specifications hold SRC-1's feed ratio at the reactor inlet:
isobutyraldehyde : formaldehyde 1.1 mol (formalin varied) and triethylamine : formaldehyde
0.04 mol (amine make-up varied), with the two recycles included.

R-101 is a conversion step (L-1). The conversions are not given by any open source as per-pass
values; they are ASSUMED so that the plant reproduces SRC-1's overall yields (D-008):

| reaction | step | conversion | meaning |
|---|---|---|---|
| ALD | R101 | 0.9312 of the formaldehyde | hydroxypivaldehyde |
| CANN | R102 | 0.216 of the formaldehyde left | crossed Cannizzaro: NPG and amine formate (SRC-1's formate salts) |
| TISH | R102 | 0.0479 of the hydroxypivaldehyde | the Tishchenko ester (SRC-1's carboxylic salts after saponification) |

The aldol product then holds (wt%) 61.6 HPA, 21.1 water, 8.4 isobutyraldehyde, 3.2 ester,
2.8 amine, 1.1 formaldehyde, 1.1 NPG and 0.5 formic acid. SRC-4's Example 1 (38 % formalin) has
52.6, 28.9, 7.4, 3.0 ester, 4.6 amine with salts and 1.2 NPG: the same pattern, with more water
from the weaker formalin.

C-101 strips at 40 kPa(a) (inside SRC-3's 25-95 kPa and 40-80 C, chosen so little ester forms in
the stripper, SRC-3): 78 % of the isobutyraldehyde, 60 % of the amine (the rest is bound as
formate), half the methanol and 3 % of the water overhead, ASSUMED. The 22 % of the
isobutyraldehyde left in the crude (0.9 wt%) is hydrogenated to isobutanol; this slip, with the
retro-aldol of D-005, is how the model reaches SRC-1's 7.1 % isobutanol on isobutyraldehyde.

## D-005 Hydrogenation (2026-12-10)

As SRC-1: Mn-promoted copper chromite in two trickle beds, 433-443 K and 3600 kPa(a) (500
psig), the first with 9:1 product recycle, the second a polishing bed; the aqueous crude
(22.8 wt% water; SRC-1 tolerates 25-38 %) is fed directly. R-201 is two conversion steps:

| reaction | step | conversion | basis |
|---|---|---|---|
| RETRO | R201 | 0.034 of the HPA | retro-aldol with hydrogenation of the fragments (isobutanol and methanol); ASSUMED to reach SRC-1's 7.1 % isobutanol |
| HIB, HFA | R201 | 1.0 | the isobutyraldehyde and formaldehyde left are hydrogenated (ASSUMED) |
| HYD | R202 | 0.998 of the HPA left | SRC-1: 0.2 % HPA after the second bed |

The NPG selectivity of the hydrogenation is then 96.6 %, inside SRC-6's 96.5-97.8 % for barium
copper chromite and below the 98-100 % of the newer catalysts (SRC-5, SRC-8). The ester and the
amine formate pass the beds unchanged (SRC-1 splits them with caustic afterwards; some formic
acid decomposes over copper, SRC-8, not modelled, L-4).

Hydrogen: a design specification gives 3 mol hydrogen per mol HPA at R-201's inlet, ASSUMED (no
open source read gives the gas rate; SRC-6 runs a large cycle gas with a small fresh gas). The
effluent is cooled to 323 K and separated in V-201; the gas is recycled by K-201 with 2 %
purged to the fuel gas (ASSUMED); the dissolved hydrogen is not modelled (L-2). Fresh hydrogen:
0.0235 kg/kg, 1.03 times the stoichiometric need of the reactions.

## D-006 Caustic treatment (2026-12-10)

As SRC-1's column D2 and SRC-7: caustic soda in the base of the dewatering column (R301,
378 K; SRC-1's D2 base about 104 C) splits the amine formate into sodium formate and free amine
(NEUT, complete) and saponifies the ester to NPG and sodium hydroxypivalate (SAP, 95 %, ASSUMED;
the rest leaves with the heavies). A design specification leaves 0.05 wt% NaOH (ASSUMED excess;
SRC-7 works at pH 12-13). The caustic this gives, 0.017 kg NaOH per kg of product, compares with
SRC-1's about 0.7 lb of NaOH per 100 lb of NPG (if read as pure NaOH, 0.007 kg/kg); the model's
higher figure comes from saponifying 95 % of a 3.2 wt% ester content. Both heats are an ASSUMED
heat of neutralisation, -56 kJ/mol. SRC-13: NPG decomposes above 120 C in strong base, so the
caustic treatment is kept at 378 K and the excess small.

## D-007 Separations and the by-products (2026-12-10)

SRC-1's columns D2 to D6 are lumped into four separations, all splits ASSUMED:

| step | split | why |
|---|---|---|
| C301 | overhead: 99.9 % of the water and isobutanol, all methanol, amine and isobutyraldehyde, 0.1 % of the NPG; 30 kPa(a) | SRC-1 D2, D3 and D5: water, methanol and isobutanol off, the amine recovered |
| C302 | amine (98 %) and isobutyraldehyde to R-101; methanol and isobutanol (98 %) as a side cut with 1 % of the water; the rest of the water as the effluent; 110 kPa(a) | SRC-1 D3, SRC-7: the freed amine distilled for re-use |
| C303 (E-303) | 98.5 % of the NPG, 80 % of the ester overhead; the salts as a glycol residue; 10 kPa(a) | SRC-1 D4: the glycol flashed off the salts |
| C304 | 99 % of the NPG and all lighter components overhead, 1 % of the ester; 12 kPa(a) | SRC-1 D6; SRC-6: 124 mbar, 146-148 C |

The methanol-isobutanol cut (0.089 kg/kg, 61 wt% isobutanol) goes to the site's fuel; a
recovery of isobutanol is a next-stage option (O-3). The effluent is 0.351 kg/kg, the salt
residue 0.061 kg/kg (25 wt% NPG), the heavies 0.012 kg/kg (83 wt% NPG). The NPG lost in these
three streams, 2.6 % of the NPG formed, is ASSUMED; SRC-1 gives no product recovery.

## D-008 Yields and hazards (2026-12-10)

Propagated yields against SRC-1 (mol%, on the raw material fed; the model has no unreacted
raw material leaving):

| | model | SRC-1 |
|---|---|---|
| NPG formed, on isobutyraldehyde | 90.5 | 90.6 |
| isobutanol, on isobutyraldehyde | 6.9 | 7.1 |
| carboxylic salts (hydroxypivalate), on isobutyraldehyde | 2.2 | 2.3 |
| NPG formed, on formaldehyde | 87.6 | 87 |
| methanol, on formaldehyde | 8.4 | 8.3 |
| salts, on formaldehyde | 3.6 | 3.7 |
| NPG in the product, on isobutyraldehyde / formaldehyde | 88.2 / 85.4 | not given |

The match is by construction (the conversions are fitted, D-004, D-005); it checks that the
reaction set and the stoichiometry can carry SRC-1's balance, not that the model predicts it.

Hazard screening for the next stage, not a HAZOP:
- **Aldol reactor (cheme process reactor-hazards).** On the fresh feed the aldol's adiabatic
  rise is about 104 K (from 317 K, MTSR 421 K), far above the liquor's boiling point at 170
  kPa(a) (formaldehyde and isobutyraldehyde boil off first; the screen gives an MTT of 267 K for
  the dissolved formaldehyde and 353 K for isobutyraldehyde). A cooling failure boils the
  isobutyraldehyde (flammable, bp 337 K): the loop coolers, the circulation and a relief to a
  closed system are safety-critical; the accumulation is limited by the continuous feed. The
  Tishchenko ester, if all the HPA reacted, would add about 170 K (the screen's R102 worst case,
  not a credible single event but a reason to keep the crude cool and not hold it hot: SRC-3
  shows the ester growing in a hot strip). No TD24 is known (no open calorimetry).
- **Hydrogenation.** The bed's heat (about 78 kJ/mol HPA, estimated) would heat the fresh feed by
  roughly 160 K without the product recycle; SRC-1's 9:1 recycle limits the rise across the bed
  to about a tenth of that. Core does not screen R-201 (no ideal-gas data of the liquids, L-2).
  Hydrogen at 3.6 MPa: hazardous-area classification, relief to a flare.
- **Materials.** Formaldehyde (toxic, a carcinogen), triethylamine (flammable, corrosive),
  isobutyraldehyde (highly flammable), caustic soda 50 wt% (corrosive). The spent copper chromite
  is a chromium-bearing waste (D-010).
  Neopentyl glycol itself is of low toxicity (SRC-13: oral LD50 rat 3200 mg/kg).

## D-009 Heat and power: every energy flow (2026-12-10)

Every duty comes from `scripts/balance.py` (balance-output contract, library ADR 0027) on one
basis: liquid formation enthalpies at 298.15 K (SRC-12; HPA, NPG and the ester from packaged
gas estimates less estimated heats of vaporization, ASSUMED), constant liquid heat capacities
and heats of vaporization, hydrogen and nitrogen as ideal gases. Check of the basis: SRC-10's
solid NPG with its transition and fusion heats gives liquid NPG within 0.4 kJ/mol of the value
used. The script also gives the outlet temperatures of the mixers, of P-201 and K-201 and of the
adiabatic first step of R-201, and closes the plant's overall energy balance (feeds + heat +
power = products + heat removed, within 0.001 kW).

| stream | duty, kW | what |
|---|---|---|
| Q1, Q2 | 567.5, 114.3 | R-101's coolers: the aldol and its side reactions, the feed warmed to 363 K |
| Q3, Q5 | 197.4, 835.0 | LP steam 300 kPa(a) raised in R-201 to the reboilers of C-101 and C-302 |
| Q6 | 249.3 | R-201's remaining heat to a trim cooler |
| Q4 | 347.8 | C-101's condenser at reflux 0.5 (ASSUMED), 318 K |
| Q7 | 1433.2 | the hydrogenation effluent cooled from 438 to 323 K (a feed-effluent exchanger is a next-stage option, O-5) |
| Q8 | 554.0 | imported LP steam 450 kPa(a) to the caustic treatment (the crude heated to 378 K) |
| Q9, Q10 | 3298.2, 3173.9 | C-301: reboiler on MP steam, condenser at reflux 0.3 (ASSUMED) |
| Q11 | 940.1 | C-302's condenser at reflux 2 (ASSUMED) and the coolers of its products |
| Q12, Q13 | 2087.6, 2145.2 | E-303 on MP steam and its condenser (the glycol vapour at 423 K) |
| Q14, Q15 | 4228.6, 4285.3 | C-304: reboiler on MP steam, condenser at reflux 1 (ASSUMED) |
| P1, P2, P3 | 24.3, 13.7, 120.0 | P-201 (efficiency 0.65), K-201 (isentropic 0.75), and an ASSUMED allowance for the circulation, column and vacuum pumps (drives 0.95) |

Steam levels: R-201 at 438 K raises LP steam at 300 kPa(a) (407 K) for C-101 (bottoms 353 K)
and C-302 (bottoms 376 K); LP steam 450 kPa(a) is imported for the caustic treatment; MP steam
1500 kPa(a) (471 K) for C-301 (433 K), E-303 (443 K) and C-304 (453 K). Per kg of NPG: 0.959 kWh
of MP steam, 0.055 kWh of LP steam, 1.32 kWh to cooling water and 0.016 kWh of electricity.
C-304's condenser at 420 K and E-303's at 423 K could raise LP steam (about 6 MW); not done here,
conservatively (O-5).

## D-010 LCI (2026-12-10)

Preliminary gate-to-gate inventory from the design case (lca/lca.yaml). One product, no
allocation: the methanol-isobutanol cut, the salt residue, the heavies and the purge are wastes
to treatment, not co-products. In the Atlas build: isobutyraldehyde to 2-ethylhexanol-1
(product:IBAL), formalin to formaldehyde-1, hydrogen to hydrogen-1, caustic soda to
chlor-alkali-1, both steams as heat; electricity, cooling water and the effluent through the
shared proxies. Gaps: the triethylamine make-up (no library producer), the purge, the
methanol-isobutanol cut, the salt residue and the heavies (no shared treatment entries).

Open input (not inventoried, not cut off): the copper chromite's replacement and its disposal as
a chromium-bearing waste. No open catalyst life was read (SRC-7 reports no activity loss over
4000 h for its nickel catalyst); an amount would be a guess.

## ASSUMED values (summary)

1. Capacity 80 kt/a and 8000 h/a (D-002).
2. Isobutyraldehyde taken as pure; triethylamine taken as pure; hydrogen delivered at 3700 kPa(a) (D-003).
3. R-101 at 170 kPa(a) as SRC-1's 10 psig; per-pass conversions ALD 0.9312, CANN 0.216, TISH 0.0479 fitted to SRC-1's yields (D-004).
4. C-101 split (78 % IBAL, 60 % amine, 50 % methanol, 3 % water overhead) and 40 kPa(a) (D-004).
5. RETRO 0.034, HIB and HFA complete (D-005).
6. Hydrogen 3 mol per mol HPA at R-201's inlet; 2 % purge; V-201 at 323 K (D-005).
7. NEUT complete, SAP 0.95, 0.05 wt% NaOH excess, -56 kJ/mol heat of neutralisation (D-006).
8. Splits of C-301, C-302, E-303 and C-304; their pressures and reflux ratios (0.5, 0.3, 2, 1) (D-007, D-009).
9. Dissolved formaldehyde's heat of solution 62 kJ/mol; HPA, NPG and ester formation enthalpies from group-contribution estimates; salts' heat capacities 1.2 x water's (D-009, process/materials.yaml).
10. Steam levels, cooling-water temperatures, pump and compressor efficiencies, the 120 kW pump allowance (D-009).
11. Temperatures and pressures of every stream not named in a source (process/flowsheet.yaml, provenance assumed).

## Open items

- **O-1** Cannizzaro variant (SRC-2) as a second entry (formate co-product, allocation).
- **O-2** Per-pass conversions and the hydrogen gas rate are fitted or assumed; an open kinetic
  or pilot source would replace them.
- **O-3** Isobutanol recovery from the methanol-isobutanol cut as a co-product.
- **O-4** Hydrogen compression from hydrogen-1's 2850 kPa(a) to 3700 kPa(a) is outside this
  inventory; the trade-off against hydrogenating at a lower pressure (SRC-1's range starts at
  300 psig) is open.
- **O-5** Heat integration: a feed-effluent exchanger on R-201 and LP steam from the condensers
  of E-303 and C-304 would cut the MP steam and cooling water.
- **O-6** Copper chromite life and replacement rate (D-010); a chromium-free catalyst (SRC-5,
  SRC-8) as an option.
- **O-7** Calorimetric data (TD24, the decomposition of NPG in base, SRC-13) for the reactor-hazard screen (D-008).

## Core features used and limits

Used: design specifications with component separators and tear streams (core ADRs 0060, 0070:
five specifications and three tears solved together), conversion steps, the reactor-hazard
screen, the balance-output contract of library ADR 0027, `process build`, `assess lca`.

- **L-1** No kinetics or reactor model: the conversions are specifications fitted to SRC-1's
  overall yields (D-004, D-005), not predictions; the newer catalysts' higher selectivity is not
  represented.
- **L-2** No property package of core covers the aqueous formaldehyde, amine, hydroxyaldehyde
  and glycol liquids; the duties come from scripts/balance.py on constant properties with
  estimated formation enthalpies for HPA, NPG and the ester; the hydrogen's solubility and the
  formaldehyde-water chemistry (methylene glycol) are not modelled.
- **L-3** The columns are component splits, not stage models; reflux ratios are ASSUMED, not
  from a minimum-reflux calculation.
- **L-4** By-products are lumped: the ester stands for all heavy esters; the amine formate is
  carried as separate amine and formic acid; aldoxanes, acetals, isobutyraldol, NPG
  isobutyrate, the decomposition of formic acid and of the amine in the hydrogenation are not
  modelled.
