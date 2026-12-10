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
| SRC-2 | US 3 975 450 A, Eastman Kodak Co.: Cannizzaro route with sodium carbonate, https://patents.google.com/patent/US3975450A/en | Example 1: 3 mol IBAL, 6 mol formaldehyde (37 % formalin), 1.55 mol Na2CO3 (about 1 : 2 : 0.52), reflux 3 h, NPG 82.5 % of theory; Example 2: staged at 90 C, 1 : 2.07 : 0.64 with NaOH added in the last stage, 96.2 % on IBAL, 1.9 % ester; Example 3: 1 : 2.01 : 0.53, 87 C, 2 h with a column, 98.7 % on IBAL, ester below 0.3 %; commercial specifications allow at most 0.5 % ester; the NaOH and Ca(OH)2 routes leave significant sodium or calcium salts in the product stream, which can no longer simply be discharged and would have to be recausticised, itself giving wastes (the patent names no formate) | read 2026-12-10 (Google Patents); patent, facts only | D-001 (variant) |
| SRC-3 | US 7 368 612 B2, Mitsubishi Gas Chemical, https://patents.google.com/patent/US7368612B2/en | IBAL/HCHO 0.8-1.6 (preferably 0.9-1.4), amine 0.001-0.5 eq on IBAL (preferably 0.01-0.2); 40-98 C (preferably 80-95 C) at normal pressure; low boilers distilled at heads of about 40-80 C and 25-95 kPa; Reference Example 1 (70-80 C, 40 kPa) crude 62.1 % HPA, 28.5 % water, 1.53 % NPG, 1.60 % HCHO, about 1.30 % amine, 0.41 % formic acid, 0.95 % HPA-NPG monoester; Reference Example 3 (100-105 C, normal pressure) 7.50 % monoester | read 2026-12-10 (Google Patents); patent, facts only | D-004 |
| SRC-4 | EP 0 935 594 B1, LG Chem: continuous production of neopentyl glycol, https://patents.google.com/patent/EP0935594B1/en | IBAL 1.0-1.3 mol per mol HCHO, trialkylamine 0.03-0.06; 70-90 C, 1-3 h; Example 1 aldol product (wt%): HPA 52.6, water 28.9, IBAL 7.4, amine and salts 4.6, NPG 1.2, ester 3.0 (38 % formalin); Raney Ni at 150 C, 69 bar; product 99.5 wt% | read through the research step and confirmed by the independent review (2026-12-10); patent, facts only | D-004 (comparison), D-005 |
| SRC-5 | US 9 353 032 B2 (Example 6) and US 9 133 083 B2 (description), OXEA GmbH (now OQ Chemicals), https://patents.google.com/patent/US9353032B2/en, https://patents.google.com/patent/US9133083B2/en | US 9 133 083 B2: formaldehyde to isobutyraldehyde up to 1.2 : 1 (preferably 1.1 : 1), tertiary amine 1-20 mol% (preferably 2-12) on isobutyraldehyde, tri-n-propylamine in the examples; less isobutyraldehyde input suppresses the isobutanol formed in the hydrogenation (the leftover aldehyde hydrogenated; no retro-aldol named). US 9 353 032 B2 Example 6: Ba/Mn-doped copper chromite at 8 MPa, 120-155 C, LHSV 1.2-3.0: conversion 99.7-99.9 %, NPG selectivity 98.9-100 % | read 2026-12-10 (US 9 133 083 B2 description); Example 6 of US 9 353 032 B2 through the research step, confirmed by the independent review; the aldol temperature and formalin strength the research step recorded (80-95 C, 20-50 %) are unverified and not used; patents, facts only | D-005 |
| SRC-6 | US 4 250 337 A, Chemische Werke Huels (1978), https://patents.google.com/patent/US4250337A/en | barium-activated copper chromite (Example 2: 33 % CuO, 38 % CrO3, 10 % BaO, rest SiO2), hydrogen at 200-300 bar (examples 280-300 bar); first stage 120-160 C (examples 145 C), hydroxypivaldehyde conversion above 99 %, selectivity 97.8 % and 96.5 % (Example 2.1); second stage 170-200 C cleaves the ester; a sample of the hydrogenation product distilled for analysis at 124 mbar, main run 146-148 C: 96.2 % NPG after the first stage, 98.2-99.6 % after the second (99.3 % at 180 C); claimed purity above 98 % | read 2026-12-10 (Google Patents); patent, facts only | D-005, D-007 |
| SRC-7 | US 3 808 280 A, BASF (1974), https://patents.google.com/patent/US3808280A/en | tertiary amine 0.5-25 (preferably 2-10) mol% on IBAL, 20-100 C (preferably 60-95 C); impurities esters, aldoxanes, acetals and the amine formate, 2-6 wt% of the HPA; the first runnings adjusted to pH 12-13 with a little caustic and distilled at atmospheric pressure to recover the triethylamine; hydrogenation (Example 2) over 70.5 % Co, 19.7 % Cu, 5.2 % Mn, 4.2 % phosphoric acid at 170 C and 280 atm, no loss of rate or selectivity after more than 4000 h (said of its catalyst (a)); distillation with 10-40 (preferably 15-20) trays above 50 mm Hg so that the product boils above its melting point; product mp 127-128.5 C (machine text, some numbers garbled) | read 2026-12-10 (Google Patents OCR text); patent, facts only | D-004, D-006, D-007, D-010 |
| SRC-8 | Monasterska, E.; Chrobok, A.; Pankalla, E.; Siewniak, A. (2021) Development of methods for the synthesis of neopentyl glycol by hydrogenation of hydroxypivaldehyde, Molecules 26, 5822, doi:10.3390/molecules26195822 (open access, CC BY) | introduction: world capacity about 220 000 t/a (2000) and 400 000 t/a (2008); the formic acid from the Cannizzaro reaction decomposes to CO2 and H2 or CO and H2O in the hydrogenation; its catalyst table (Cu-Zn-Zr, Ru, Ni, copper chromite) recorded by the research step, not re-read | read 2026-12-10 (capacity and formic acid); facts only | D-001, D-005, coverage |
| SRC-9 | BASF press releases P-19-345 (26 Sep 2019), https://www.basf.com/global/en/media/news-releases/2019/09/p-19-345, and APAC-25-123 (20 Oct 2025), https://www.basf.com/hk/en/media/news-releases/asia-pacific/2025/10/apac-25-123 | BASF neopentyl glycol capacity 215 000 t/a (2019; Ludwigshafen, Freeport, Nanjing, Jilin); the Zhanjiang plant of 80 000 t/a raises it from 255 000 to 335 000 t/a (2025) | read 2026-12-10 | D-002 |
| SRC-10 | NIST Chemistry WebBook, 2,2-dimethyl-1,3-propanediol (C126307), https://webbook.nist.gov/cgi/cbook.cgi?ID=C126307 | solid formation enthalpy -551.0 +- 4.2 kJ/mol; enthalpy of vaporization 79.4 kJ/mol at 415 K; solid-solid transition at 314-315 K (12.4-13.6 kJ/mol) and fusion at 398-403 K (4.2-4.7 kJ/mol, one value 7.5) | read 2026-12-10; US government data, facts only | reactions check, C-304's heat of vaporization |
| SRC-11 | Eastman NPG 90 sales specification, https://salespec.eastman.com/supplemental/salespecs/71000218.pdf | water 9.50-10.50 wt%, NPG at least 99.0 wt% on a dry basis, colour at most 15 Pt-Co (50 % aqueous) | read 2026-12-10 | D-007 (product grade check) |
| SRC-12 | The `chemicals` 1.5.2 and `thermo` 0.6.1 packages (C. Bell, MIT), queried 2026-12-10 | formation enthalpies at 298.15 K, kJ/mol: liquid isobutyraldehyde -247.3, isobutanol -334.7, formic acid -425.0, triethylamine -127.7 (CRC), water -285.825, methanol -238.4 (ATcT); gas formaldehyde -109.16 (ATcT); gas hydroxypivaldehyde -393.09 (Joback), NPG -447.0 (Yaws), ester -888.97 (Joback); NaOH liquid -416.88; Morgan-Kobayashi heats of vaporization at 298.15 K of HPA 62.63, NPG 86.84, ester 153.86; normal boiling points (NPG 480.15 K, HPA 446.15 K, the ester's 664.5 K an estimate); NPG melting point 400.15 K; liquid heat capacities and heats of vaporization as process/materials.yaml lists them with their methods | open-source packages; single values, facts only, with their source; not open data (library ADR 0037); the underlying works were not read here | materials, reactions, scripts/balance.py |
| SRC-13 | OECD SIDS, Neopentyl glycol, CAS 126-30-7 (UNEP publications), https://hpvchemicals.oecd.org/ui/handler.axd?id=21fe8103-2fb5-4d44-bc41-5d4fc90a031c | melting point 127 C, boiling point 208 C; log Pow 0.12; water solubility 190 g/100 ml at 20 C; thermal decomposition above 120 C in strong base, to methanol, isobutanol, isobutyraldehyde and formaldehyde; SIDS initial assessment: low priority for further work, NOAEL 100 mg/kg/day (repeated dose) and 1000 mg/kg/day (reproduction); 12 000 t produced in Japan in 1991 | read 2026-12-10 (the PDF; the acute toxicity table did not extract and is not used) | D-006, D-008 |
| SRC-14 | US 6 545 189 B1, Neste Chemicals Oy, https://patents.google.com/patent/US6545189B1/en | Ni/Cr on silica (about 69 % Ni, 13 % Cr), 70 C and 70 bar in methanol (claims below 100 C, 10-80 bar); Example 1 conversion about 91 %, selectivity 98.5 %; Example 2 conversion 93.2 %, selectivity 99.7 % | read 2026-12-10 (Google Patents); patent, facts only | D-001 (rejected alternative) |
| SRC-15 | PubChem (PUG REST) CID 31344 and ChEBI (OLS search) | formula C5H12O2, InChIKey SLCVBVWXLSEKPL-UHFFFAOYSA-N, IUPAC name 2,2-dimethylpropane-1,3-diol; CHEBI:143768; CAS numbers of HPA (597-31-9), the ester (1115-20-4) and the other components | read 2026-12-10 | registry, materials |
| SRC-16 | processes/2-ethylhexanol-1, formaldehyde-1, hydrogen-1, chlor-alkali-1 (this library) | the feeds' grades: isobutanal 99.9 wt%; formalin 50 wt% with 0.28 wt% methanol; hydrogen 99.9 mol% with nitrogen at 2850 kPa(a); caustic soda 50 wt% | library, internal | D-003, D-010 |

"Read 2026-12-10" means the page was re-read for this entry after the independent review;
"through the research step" means a research pass of this work read it and recorded the values,
and the independent review confirmed them; a value neither re-read nor confirmed is marked
unverified and not used.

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
checked on. Newer catalysts reach 98.9-100 % selectivity (SRC-5: Ba/Mn-doped copper chromite);
this entry keeps SRC-1's older yields, a conservative choice (L-1).

Rejected:
- **Crossed Cannizzaro route** (SRC-2): isobutyraldehyde + 2 HCHO + NaOH -> NPG + HCOONa (or
  with Ca(OH)2 or Na2CO3). By stoichiometry one mole of formate forms per mole of glycol,
  about 0.65 t of sodium formate per t of NPG, which needs an outlet; the base is consumed and
  the formate is a co-product to allocate. SRC-2 itself gives the drawback of the NaOH and
  Ca(OH)2 routes as the sodium or calcium salts left in the product stream, which can no longer
  be discharged and would have to be recausticised. Its sodium carbonate examples reach high
  yields (up to 98.7 % on isobutyraldehyde), but the open source read gives no full purification
  train and no utility data. A second variant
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
formaldehyde-1, as 1-4-butanediol-1 takes it; the sources use 37-50 % (SRC-1 44 %, SRC-2
37 %, SRC-4 38 %), and a stronger formalin carries less water through the plant. Hydrogen 99.9 mol% from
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
(22.8 wt% water, a little below the 25-38 % that SRC-1's claim 7 names for its feed) is fed
directly. R-201 is two conversion steps:

| reaction | step | conversion | basis |
|---|---|---|---|
| RETRO | R201 | 0.034 of the HPA | ASSUMED pathway and value: a retro-aldol with hydrogenation of the fragments (isobutanol and methanol), so that the model reaches SRC-1's 7.1 % isobutanol; no open source read names it (SRC-5 attributes the isobutanol to leftover isobutyraldehyde hydrogenated, which HIB carries) |
| HIB, HFA | R201 | 1.0 | the isobutyraldehyde and formaldehyde left are hydrogenated (ASSUMED) |
| HYD | R202 | 0.998 of the HPA left | SRC-1: 0.2 % HPA after the second bed |

The NPG selectivity of the hydrogenation is then 96.6 %, inside SRC-6's 96.5-97.8 % for barium
copper chromite (SRC-6, Example 2.1) and below the 98.9-100 % of SRC-5's Example 6. The ester
and the amine formate pass the beds unchanged (SRC-1 splits them with caustic afterwards; the
formic acid decomposes in part during the hydrogenation, SRC-8, not modelled, L-4).

Hydrogen: a design specification gives 3 mol hydrogen per mol HPA at R-201's inlet, ASSUMED (no
open source read gives the gas rate). The
effluent is cooled to 323 K and separated in V-201; the gas is recycled by K-201 with 2 %
purged to the fuel gas (ASSUMED); the dissolved hydrogen is not modelled (L-2). Fresh hydrogen:
0.0235 kg/kg, 1.03 times the stoichiometric need of the reactions.

## D-006 Caustic treatment (2026-12-10, revised after review)

SRC-1 adds caustic soda in the base of its column D2 and SRC-7 adjusts the amine-bearing
first runnings to pH 12-13. Here the caustic treatment is a separate stirred vessel R-301 ahead
of the dewatering column, at 378 K: caustic soda splits the amine formate into sodium formate and
free amine (NEUT, complete) and saponifies the ester to NPG and sodium hydroxypivalate (SAP, 95 %,
ASSUMED; the rest leaves with the heavies). Both heats are an ASSUMED heat of neutralisation,
-56 kJ/mol.

The caustic is dosed to be spent in R-301: a design specification leaves 10 ppm(wt) NaOH in its
outlet (ASSUMED), so that no free caustic reaches C-301's bottoms (433 K) and the salt evaporator
E-303 (443 K). SRC-13 states that NPG decomposes above 120 C (393 K) in strong base (to methanol,
isobutanol, isobutyraldehyde and formaldehyde); R-301 runs below that, and the hot steps
downstream see only the sodium salts. The first design of this entry left 0.05 wt% NaOH and
treated it in the column's base at 433 K; the independent review found that this put strong base
on hot NPG, and it was changed. Holding the caustic near stoichiometric needs an alkalinity or pH
measurement on R-301's outlet with a trimmed dose; an overdose is the hazard (D-008, O-8).

The caustic this gives is 0.0162 kg NaOH per kg of product (0.0324 kg of the 50 wt% solution).
SRC-1's salt yields support it: 3.7 mol% of the formaldehyde to sodium salts at 87 % NPG on
formaldehyde is 0.0425 mol of NaOH per mol of NPG, 0.0163 kg per kg.

## D-007 Separations and the by-products (2026-12-10)

SRC-1's columns D2 to D6 are lumped into four separations, all splits ASSUMED:

| step | split | why |
|---|---|---|
| C301 | overhead: 99.9 % of the water and isobutanol, all methanol, amine and isobutyraldehyde, 0.1 % of the NPG; 30 kPa(a) | SRC-1 D2, D3 and D5: water, methanol and isobutanol off, the amine recovered |
| C302 | amine (98 %) and isobutyraldehyde to R-101; methanol and isobutanol (98 %) as a side cut with 1 % of the water; the rest of the water as the effluent; 110 kPa(a) | SRC-1 D3, SRC-7: the freed amine distilled for re-use |
| C303 (E-303) | 98.5 % of the NPG, 80 % of the ester overhead; the salts as a glycol residue; 10 kPa(a) | SRC-1 D4: the glycol flashed off the salts |
| C304 | 99 % of the NPG and all lighter components overhead, 1 % of the ester; 12 kPa(a) | SRC-1 D6; SRC-6 distils a sample for analysis at 124 mbar, main run 146-148 C (99.3 % NPG at its 180 C second stage) |

The methanol-isobutanol cut (0.089 kg/kg, 61 wt% isobutanol) goes to the site's fuel; a
recovery of isobutanol is a next-stage option (O-3). The effluent is 0.350 kg/kg, the salt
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
  Neopentyl glycol itself is of low concern (SRC-13: low priority for further work).
- **Caustic on hot glycol.** NPG decomposes above 393 K in strong base (SRC-13). The caustic is
  spent in R-301 at 378 K (D-006); a caustic overdose would carry free NaOH into C-301's and
  E-303's bottoms (433-443 K) and decompose product to methanol, isobutanol, isobutyraldehyde and
  formaldehyde (flammable lights in a vacuum column). Safeguards for the next stage: dosing on a
  measured alkalinity, a high-alkalinity alarm and trip on the caustic feed (O-8).
- **Copper chromite.** Copper chromite catalysts may contain chromium(VI) (chromate, CrO3, as in
  the 38 % CrO3 composition SRC-6 states for its catalyst); chromium(VI) compounds are
  carcinogens, and chromium trioxide and chromates are under REACH authorisation (Annex XIV).
  Loading (dust), the exothermic in-situ reduction with hydrogen, and unloading of the spent,
  reduced (self-heating) catalyst need closed handling, respiratory protection and controlled
  re-oxidation or inert unloading. R-201 holds about 163 t (D-010).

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
| Q3, Q5 | 197.4, 834.5 | LP steam 300 kPa(a) raised in R-201 to the reboilers of C-101 and C-302 |
| Q6 | 249.8 | R-201's remaining heat to a trim cooler |
| Q4 | 347.8 | C-101's condenser at reflux 0.5 (ASSUMED), 318 K |
| Q7 | 1433.2 | the hydrogenation effluent cooled from 438 to 323 K (a feed-effluent exchanger is a next-stage option, O-5) |
| Q8 | 552.8 | imported LP steam 450 kPa(a) to the caustic treatment vessel R-301 (the crude heated to 378 K) |
| Q9, Q10 | 3292.1, 3167.7 | C-301: reboiler on MP steam, condenser at reflux 0.3 (ASSUMED) |
| Q11 | 939.5 | C-302's condenser at reflux 2 (ASSUMED) and the coolers of its products |
| Q12, Q13 | 2087.6, 2145.2 | E-303 on MP steam and its condenser (the glycol vapour at 423 K) |
| Q14, Q15 | 4228.5, 4285.3 | C-304: reboiler on MP steam, condenser at reflux 1 (ASSUMED) |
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

Copper chromite (revised after review). R-201 holds about 14.8 t in the first bed (WHSV 1.0
1/h on the 14.8 t/h feed) and 148 t in the second (WHSV 0.1 1/h), 163 t, taken from SRC-1's
space velocities. The second bed is probably oversized: SRC-1's WHSV 0.1 is that of its example
unit, and the bed only takes the HPA from 4 % to 0.2 %; a sized polishing bed is open (O-6). No
open source read gives a copper chromite life. As a bounding guess, the whole inventory is taken
as replaced every 4000 h, the time over which SRC-7 saw no activity loss for its
cobalt-copper-manganese catalyst (a lower bound of a life, for a different catalyst, so the
replacement is overstated): 163 t x 8000/4000 = 326 t/a, 4.1 g per kg of NPG, an lca/lca.yaml
consumable without a background (a gap). Its disposal as a chromium-bearing waste is not
inventoried. This is ASSUMED and a placeholder for a sourced rate.

## ASSUMED values (summary)

1. Capacity 80 kt/a and 8000 h/a (D-002).
2. Isobutyraldehyde taken as pure; triethylamine taken as pure; hydrogen delivered at 3700 kPa(a) (D-003).
3. R-101 at 170 kPa(a) as SRC-1's 10 psig; per-pass conversions ALD 0.9312, CANN 0.216, TISH 0.0479 fitted to SRC-1's yields (D-004).
4. C-101 split (78 % IBAL, 60 % amine, 50 % methanol, 3 % water overhead) and 40 kPa(a) (D-004).
5. The retro-aldol pathway and its 0.034; HIB and HFA complete (D-005).
6. Hydrogen 3 mol per mol HPA at R-201's inlet; 2 % purge; V-201 at 323 K (D-005).
7. NEUT complete, SAP 0.95, 10 ppm(wt) NaOH left after R-301 at 378 K, -56 kJ/mol heat of neutralisation (D-006).
8. Splits of C-301, C-302, E-303 and C-304; their pressures and reflux ratios (0.5, 0.3, 2, 1) (D-007, D-009).
9. Dissolved formaldehyde's heat of solution 62 kJ/mol; HPA, NPG and ester formation enthalpies from group-contribution estimates; salts' heat capacities 1.2 x water's (D-009, process/materials.yaml).
10. Steam levels, cooling-water temperatures, pump and compressor efficiencies, the 120 kW pump allowance (D-009).
11. Temperatures and pressures of every stream not named in a source (process/flowsheet.yaml, provenance assumed).
12. Copper chromite inventory from SRC-1's WHSV and its replacement every 4000 h, a bounding guess (D-010).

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
- **O-6** Copper chromite life, replacement rate and the second bed's size (D-010); a chromium-free
  catalyst as an option (D-008).
- **O-7** Calorimetric data (TD24, the decomposition of NPG in base, SRC-13) for the reactor-hazard screen (D-008).
- **O-8** Caustic dosing control on R-301 (alkalinity measurement, trip) so that no free NaOH reaches the hot columns (D-006, D-008).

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
