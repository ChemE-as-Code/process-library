# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Trimethylolpropane (TMP) by aldol addition and crossed Cannizzaro reaction of n-butyraldehyde
with formaldehyde and caustic soda, sodium formate co-product, issue
ChemE-as-Code/process-library#1420, a continuous Tier 2 entry of the library. Concept stage:
design basis, balanced BFD/PFD solved by core, duties, reactor-hazard screen, equipment list and
a preliminary gate-to-gate LCI. Out of scope here: P&IDs, layout, HAZOP, TEA, datasheets.

Starting point (2026-12-10): library `main` at 162248c with the core pin 067587f (v1.14.0).
Core solves loops with design specifications and component separators (core ADR 0070) together
with tear streams (ADR 0060); this entry uses both, so the whole material balance is calculated
by `cheme process propagate` from the feeds' compositions, the reactions and the specified
splits. Templates: `2-ethylhexanol-1` (the closest chemistry: n-butanal, aqueous caustic, a
balance-output script) and `acetic-anhydride-1` (structure). Requires cheme-as-code 1.14
(plant.yaml).

This entry is a clean-room build from open sources only: the patents below (Google Patents
text), PubChem, ChEBI, Wikipedia and the data packaged in `chemicals` and `thermo`. The
encyclopedia chapter the issue names as a pointer (SRC-12) was not read.

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read
in this work.

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | US 3 183 274 A, M. O. Robeson (Celanese Corporation of America), filed 1956-10-09, granted 1965-05-11: Trimethylolpropane, https://patents.google.com/patent/US3183274 | example I (continuous): 10 800 parts/h of 20 % formaldehyde (72 mol), 652 parts/h of 98 % butyraldehyde (9 mol), 396 parts NaOH in 1584 parts water (about 1.1 mol per mol); mixed within a minute at 27 C, adiabatic to 58 C in 7 min, one hour in the reactor, outlet pH 9.8-10.3; acidified to pH 6.0 with 26 parts/h acetic acid; formaldehyde distilled at 15-30 psig to 0.1 %, 98 % of the excess recovered as a 20 % solution and recycled; evaporated at atmospheric pressure to a 110 C base, 44.5 % water and 20.0 % sodium formate; extracted in a 12 ft packed tower at 50-53 C with 3.24 parts ethyl acetate and 0.18 part water per part of feed; the raffinate holds practically all the formate, the extract 0.15 part formate per 100 parts TMP; solvent steam-distilled off, water evaporated under vacuum, TMP distilled at 3 mm Hg and 142 C; yield 90 % of theory on butyraldehyde. General: 6-10 (preferably 8-10) mol formaldehyde, 1.1-1.2 mol NaOH, 25-30 C start, 50-60 C optimum, pH 5.5-6.8 after acidification with formic, acetic, sulfuric or phosphoric acid. The machine text has OCR errors (the water ratio, a vacuum-flash temperature): those figures are not used | read (Google Patents); patent, facts only | D-001, D-003 to D-007, D-010 |
| SRC-2 | US 4 514 578 A, O. Immel, H.-H. Schwarz, H. Quast, E. Bandtel (Bayer AG), priority DE 3207746, 1982-03-04, granted 1985-04-30: Process for the preparation of trimethylolpropane, https://patents.google.com/patent/US4514578 | 3-10 mol formaldehyde per mol butyraldehyde in 10-40 % solution with below 0.1 mol methanol per mol formaldehyde; 1-1.7 mol NaOH or 0.5-1 mol Ca(OH)2; 15-50 C during the addition, then up to 90 C; neutralised to pH 5-7; excess formaldehyde distilled at 120-150 C and 2-5 bar; examples 1 to 3 and comparison examples 1 and 2: yields on butyraldehyde 94.5, 90.7, 93.4, 88.9 and 88.3 %, the TMP 5-10 % of the reaction product | read (Google Patents); patent, facts only | D-001, D-004, D-005, benchmark |
| SRC-3 | US 4 594 461 A, F. Merger, P. Hettinger, L. Hupfer, J. Paetsch (BASF AG), priority DE 3340791, 1983-11-11, granted 1986-06-10: Preparation of trimethylolalkanes from alkanals and formaldehyde, https://patents.google.com/patent/US4594461 | 2.2-4.5 mol formaldehyde and 0.6-3 mol trialkylamine per mol alkanal, 20-100 C; the trialkylammonium formate and amine distilled off; hydrogenation in water at 80-150 C and 20-200 bar over Cu, Ni or Pd; TMP yields 76-85 % with 7-16 % di-TMP (examples 1-5) | read (Google Patents); patent, facts only | D-001 (the variant) |
| SRC-4 | US 3 740 322 A, Y. Wada, K. Ishihara (Koei Chemical), priority JP 1969-11-29, granted 1973-06-19: Recovery of ditrimethylolpropane by vacuum distillation and recrystallization, https://patents.google.com/patent/US3740322A/en | TMP from 216 g n-butyraldehyde, 2970 g 10 % formaldehyde and 300 g 48 % NaOH (about 3.3 and 1.2 mol per mol), neutralised with formic acid, extracted with butyl acetate, 352.5 g TMP distilled and a 39 g residue (11 % of the TMP) holding di-TMP, non-crystalline by-products and formate; di-TMP recovered by steam distillation under vacuum and recrystallisation | read (Google Patents); patent, facts only | D-004 (cross-check), D-001 (di-TMP variant) |
| SRC-5 | EP 1 178 030 A2 (Mitsubishi Gas Chemical), priority JP 2000-08-03: Process for recovering ditrimethylolpropane, https://patents.google.com/patent/EP1178030A2/en | a still residue of TMP made with a basic catalyst after extraction and high-vacuum distillation: 10.0 % TMP, 39.6 % di-TMP, 30.8 % bis-TMP (formal), 19.6 % other organics, 3000 ppm salts; background: such residues hold 1-10 % TMP and 20-50 % di-TMP | read (Google Patents); patent, facts only | D-007 (residue's TMP) |
| SRC-6 | US 5 948 943 A, C. Supplee, R. W. Laurel, G. C. Seaman (Hoechst Celanese), filed 1997-10-16: Process improvement to produce low color trimethylolpropane, https://patents.google.com/patent/US5948943 | condensation and crossed Cannizzaro in caustic, sodium formate co-product; extraction with ethyl acetate; four columns: solvent stripper, vacuum flasher (about 6 mm Hg, base 205-215 C) taking the heavies (DTMP, the bis-monolinear formal), concentration and finishing columns at about 1 mm Hg; by-products named: 2-ethyl-1,3-propanediol, the monocyclic and linear formals of TMP, neopentyl glycol, DTMP; TMP above 98-99 % | read (Google Patents); patent, facts only | D-004, D-007 |
| SRC-7 | US 8 921 618 B2, K. A. Windhorst, O. T. Cortez, D. K. Raff (Oxea Bishop), priority 2012-09-17: Recovery of trimethylolpropane from purification residue, https://patents.google.com/patent/US8921618 | the Cannizzaro TMP process with ethyl acetate extraction and distillation; residues of 11-16 % TMP, 15 % di-TMP, 54-59 % bis-TMP linear formal, about 6 % dimethylolbutyraldehyde, 9 % unknowns (dry basis) | read (Google Patents); patent, facts only | D-004, D-007 (what the heavies stand for) |
| SRC-8 | PubChem (PUG REST) CIDs 6510, 261, 2723810, 8857, 90038; ChEBI (OLS) | formulas, InChIKeys, IUPAC names of TMP, butanal, sodium formate, ethyl acetate, di-TMP; CHEBI:183310, 15743, 62965, 27750 (di-TMP has none) | read 2026-12-10 | registry, materials |
| SRC-9 | The `chemicals` 1.5.2 and `thermo` 0.6.1 packages (C. Bell, MIT) | liquid heat capacities near 350 K, kJ/(kmol K): water 75.6, methanol 94.1 (HEOS fits), ethyl acetate 185.7 (Zabransky), NaOH 87.5 (WEBBOOK_SHOMATE), n-butanal 163.7 (CRCSTD); Dadgostar-Shaw estimates for formaldehyde 52.0, formic acid 68.5, TMP 273.6, di-TMP 511.2; sodium formate solid 82.7 (CRCSTD). Heats of vaporization, kJ/mol: water 40.65 (HEOS), methanol 35.28, ethyl acetate 32.23, formic acid 22.07, n-butanal 31.06, formaldehyde 23.06 (DIPPR Perry 8E at the normal boiling points), TMP 87.47 at 433 K (Morgan-Kobayashi, an estimate). Normal boiling points (TMP 562.0 K, di-TMP 488.2 K, an estimate below TMP's, not used). TMP's vapour pressure 0.67 kPa at 433 K, 0.43 kPa at 425 K and 0.24 kPa at 415 K (Landolt): SRC-1's 3 mm Hg (0.40 kPa) at 142 C (415 K) is about 9 K below where SRC-9 puts it, so C-302's head is taken at 425 K (D-007). Formation enthalpies (gas formaldehyde -109.16, solid TMP -750.9, solid sodium formate -666.5, liquid butanal -239.2, liquid NaOH -416.88 kJ/mol): the cross-check of D-004 | open-source packages queried 2026-12-10; single values, facts only, with their source; not open data (library ADR 0037); the underlying works were not read here | materials, reactions, scripts/balance.py |
| SRC-10 | Wikipedia, Trimethylolpropane, https://en.wikipedia.org/wiki/Trimethylolpropane | about 200 000 t a year made by the two-step aldol and Cannizzaro route with NaOH; melting point 58 C, boiling point 289 C; mainly used for alkyd resins | read 2026-12-10 | coverage volume, D-007 |
| SRC-11 | processes/formaldehyde-1, chlor-alkali-1, formic-acid-1, 2-ethylhexanol-1 (this library) | the feeds' grades: formalin 50.0 wt% with 0.28 wt% methanol at 333 K and 300 kPa(a); caustic soda 50 wt%; formic acid 85 wt%; n-butanal is made and converted inside 2-ethylhexanol-1, not sold | library, internal | D-003, D-011 |
| SRC-12 | Ullmann's Encyclopedia of Industrial Chemistry, "Alcohols, Polyhydric" (doi:10.1002/14356007.a01_305.pub2), named in issue #1420 | - | not read (licensed; clean-room build) | none |

## D-001 Route and boundary (2026-12-10)

Decided: the alkaline route as SRC-1 runs it continuously: n-butyraldehyde adds two
formaldehyde (aldol) to 2,2-dimethylolbutanal, which a third formaldehyde reduces to TMP in a
crossed Cannizzaro reaction with caustic soda, giving one mol of sodium formate per mol of TMP:
C3H7CHO + 3 CH2O + NaOH -> C2H5C(CH2OH)3 + HCOONa. Then neutralisation, recovery and recycle of
the excess formaldehyde, evaporation, extraction of the TMP with ethyl acetate, solvent
recovery, dewatering and vacuum distillation of the TMP, and crystallisation of the sodium
formate from the raffinate. SRC-1 gives the whole continuous train with one set of feed ratios,
temperatures, compositions and the yield, which is what a library entry can be built and
checked on. The boundary is the plant gate: n-butyraldehyde, formalin, caustic soda, formic acid,
water and the solvent make-up in, utilities from the site; TMP and sodium formate out, the heavy
residue and the methanol cut to disposal, the effluent to the site's treatment.

Variants and rejected alternatives:
- **Hydrogenation route** (SRC-3, BASF): the aldol addition catalysed by a trialkylamine with
  2.2-4.5 mol formaldehyde, the amine and its formate distilled off, the dimethylolbutanal
  hydrogenated over Cu, Ni or Pd at 80-150 C and 20-200 bar. It makes no stoichiometric formate
  and needs hydrogen (library: hydrogen-1). The issue names it as the variant; it is recorded
  here and in coverage.yaml (`hydrogenation`), not modelled: SRC-3's examples give yields
  (76-85 % TMP, 7-16 % di-TMP) and conditions but no continuous train with recoveries, and the
  amine's losses and the trialkylammonium formate's fate would all be assumptions. A second
  folder (trimethylolpropane-2) is the place for it.
- **Calcium hydroxide as the base** (SRC-2): fewer by-products at 3.2 mol formaldehyde, calcium
  formate co-product. Not chosen: SRC-2 gives batch examples only, without the work-up, and the
  issue asks for the sodium formate co-product.
- **Formate separation by crystallisation from the concentrated liquor** (named in SRC-1 as the
  older practice, impractical): rejected as SRC-1 does; extraction with ethyl acetate (SRC-1,
  SRC-6, SRC-7) is the route of record.
- **Di-TMP recovery from the residue** (SRC-4, SRC-5): an add-on of the next stage. Here the
  residue leaves the boundary (D-007, D-011); its composition is what such a unit would take.

## D-002 Capacity, product and operating hours (2026-12-10)

40 kt/a of TMP in 8000 h (5.0 t/h), ASSUMED: a normalisation basis for the inventory, of the
order of a single train (world output about 0.2 Mt/a, SRC-10), not an owner figure. The product
is C-302's distillate kept molten at 343 K (TMP melts at 331 K, SRC-10); 99.97 wt% TMP as the
ASSUMED splits give it (SRC-6: above 98-99 %). Flaking and bagging are outside the boundary.

## D-003 Feeds (2026-12-10)

Formalin 50 wt% with 0.28 wt% methanol from formaldehyde-1 at its delivery state (333 K,
300 kPa(a)); caustic soda 50 wt% from chlor-alkali-1 (SRC-1 doses about 20 %: the dilution in
the mixer makes the difference immaterial); formic acid 85 wt% from formic-acid-1. n-Butyraldehyde
is taken pure (SRC-1: 98 %), ASSUMED; no library process sells it (2-ethylhexanol-1 makes and
converts its own), so it is an LCI gap (D-011; closed 2026-12-12 by n-butyraldehyde-1, see the
D-011 amendment). Demineralised water for the dilution and the
extraction wash; ethyl acetate of solvent grade as make-up (no library producer, a gap). Every
feed's flow is solved by a design specification (D-004 to D-006).

## D-004 Aldol and crossed Cannizzaro reactor R-101 (2026-12-10)

As SRC-1's example I: the reactor feed holds 8.0 mol formaldehyde and 1.1 mol NaOH per mol
n-butyraldehyde (design specifications `formaldehyde` and `caustic`, given) at 16.1 wt%
formaldehyde (spec `water`, given: SRC-1's 2160 parts of formaldehyde in 13 432 parts of liquor),
so the make-up water follows. E-101 cools the mixed feed to 301 K (SRC-1: 25-30 C;
28 C is the lowest the cooling water reaches with a 3 K approach, ASSUMED); the reactor runs
adiabatically for about one hour (SRC-1) and leaves at 333 K (scripts/balance.py; SRC-1: 58 C,
331 K, optimum 50-60 C).

R101 converts 90 % of the n-butyraldehyde to TMP (SRC-1's yield, given) and 10 % to heavies,
ASSUMED complete conversion. DTMP (ditrimethylolpropane) stands for the heavies (process/
materials.yaml): SRC-5, SRC-6 and SRC-7 name di-TMP, the linear and cyclic formals of TMP and
dimethylolbutyraldehyde as the residue's components; one defined compound keeps the element
balance (2 C4H8O + 6 CH2O + 2 NaOH -> C12H26O5 + 2 HCOONa + H2O). The heavies so formed are 10.4
wt% of the TMP; SRC-4's still residue was 11 % of its TMP (at 3.3 mol formaldehyde, where more
by-products form): a cross-check, not a fit. The intermediate dimethylolbutanal does not leave
the reactor (L-4).

R102 (the same vessel) takes formaldehyde's own Cannizzaro reaction (2 CH2O + NaOH -> CH3OH +
HCOONa) on 52 % of the caustic left after R101: SRC-1's outlet keeps pH 9.8-10.3 and needs about
0.048 mol acid per mol n-butyraldehyde (26 parts acetic acid per 652 parts of 98 % butyraldehyde),
so of the 0.10 mol caustic beyond the main reactions 0.052 mol is consumed, ASSUMED on that
basis. The methanol it forms (0.052 mol per mol) is taken out of the formaldehyde recycle (D-005).

Heat: SRC-1 runs the reactor adiabatically from 27 to 58 C. On its example's liquor (heat
capacity 49.0 kJ/K per hour-unit of the example, from the materials' heat capacities) that is
1.52 MJ per 8.86 mol of n-butyraldehyde, 171.5 kJ per mol converted, all reactions of the step
together; TMPR takes it per mol of TMP, DTMPR twice, CANN 0 (lumped), ASSUMED. The model's own
rise is then 31.8 K, from 301 to 333 K. Cross-check: the formation enthalpies of SRC-9 with
gaseous formaldehyde give -434 kJ/mol for TMPR; formaldehyde in formalin is hydrated as
methylene glycol, so the heat the liquor sees is much smaller. The patent's rise is the value
of record (L-2).

## D-005 Neutralisation, formaldehyde recovery and evaporation (2026-12-10)

The free caustic is neutralised with formic acid to about pH 6 (R103, V-101): SRC-1 uses acetic
acid and names formic acid as an alternative; formic acid leaves sodium formate as the only salt,
so the co-product is not contaminated with acetate. Its amount is a design specification
(`acid`): 0.048 mol per mol n-butyraldehyde, the moles of SRC-1's acetic acid, ASSUMED.

C-101 strips the excess formaldehyde at 300 kPa(a) (SRC-1: 15-30 psig; SRC-2: 2-5 bar) as a
stripping column fed on its top tray, without reflux (ASSUMED): 99 % of the formaldehyde, 99.5 %
of the methanol and 51.1 % of the water go overhead (ASSUMED split), which gives 20.0 wt%
formaldehyde overhead as SRC-1 recovers it, and 0.19 wt% formaldehyde left in the bottoms
(SRC-1: about 0.1 %; 98 % of the excess recovered). C-102 at 150 kPa(a) takes 90 % of the
methanol from the recovered formalin, with 1 % of its formaldehyde and 0.3 % of its water
(ASSUMED): SRC-2 shows that methanol in the formaldehyde lowers the yield and keeps it below
0.1 mol per mol formaldehyde; the reactor feed holds 0.003. The methanol cut (0.046 kg/kg; 41
wt% methanol, 27 % formaldehyde) suits the formaldehyde plant's methanol feed; here it leaves
the boundary (D-011). C-102 is fed with C-101's hot condensate and needs no reboiler.

E-102 evaporates the liquor at atmospheric pressure to a 383 K base (SRC-1: 110 C), 70 % of its
water and 90 % of its formaldehyde overhead (ASSUMED split), which gives SRC-1's concentrate:
44.5 wt% water and 20.0 wt% sodium formate (reproduced: 44.48 and 19.95 wt%). Its condensate
(16.5 t/h, 0.34 wt% formaldehyde) is reused as the reactor's dilution water (tear S6, ASSUMED;
SRC-1 does not say what it does with it); the make-up water (S4, 0.234 kg/kg) closes the
reactor's water specification.

## D-006 Extraction and solvent recovery (2026-12-10)

As SRC-1's example I: the concentrate, cooled to 333 K (E-201), is extracted counter-currently
in a packed tower with 3.24 parts ethyl acetate and 0.18 part water per part of feed (specs
`solvent` and `wash`, given); with the solvent returned at 323 K the tower runs adiabatically at
324 K (SRC-1: 50-53 C). Split (C201, ASSUMED): 99 % of the TMP, 98 % of the heavies and 10 % of
the water to the extract, 0.24 % of the formate (0.15 part per 100 parts TMP, SRC-1, reproduced),
half the formaldehyde and methanol; 1.5 % of the ethyl acetate dissolves in the raffinate
(ASSUMED from its solubility in water, about 6 wt% in the raffinate). SRC-6 recovers 90 % or
more of the TMP in a multistage extraction; 99 % is a tower of enough stages (their number is
not set, L-5).

C-202 strips the solvent off the extract at atmospheric pressure (SRC-1 steam-distils it; here a
reboiler on LP steam, ASSUMED), fed on top without reflux (TMP does not evaporate at its 393 K
base): 99.95 % of the ethyl acetate overhead, its water decanted (95 % of the extract's water)
and sent to C-203. C-203 strips the dissolved ethyl acetate (99.9 %) off the raffinate and the
decanted water. The recovered solvent (S23, S26) and the make-up (spec `solvent`, 5.2 g/kg) are
the solvent S20 (tear). The solvent lost leaves with the crude TMP to C-301's overhead and with
the formate liquor (D-011). The ethyl acetate-water azeotrope and the solvent's hydrolysis are
not modelled (L-5).

## D-007 TMP refining and the heavy residue (2026-12-10)

C-301 dewaters the crude TMP at 20 kPa(a) (SRC-1: water evaporated under subatmospheric
pressure): all water, solvent, formaldehyde and methanol and 0.05 % of the TMP overhead (ASSUMED).
C-302 distils the TMP at 0.4 kPa(a) and 425 K overhead, where TMP's vapour pressure (SRC-9) is
0.43 kPa (SRC-1 distils at 3 mm Hg, 0.40 kPa, and 142 C; SRC-9 puts 0.40 kPa near 424 K) with a base at 478 K (SRC-6: 205-215 C), reflux 0.5
(ASSUMED): 98.85 % of the TMP and 0.3 % of the heavies overhead (ASSUMED), so the residue keeps
10 wt% TMP as SRC-5's residue (10.0 %). Product 99.97 wt% TMP (SRC-6: above 98-99 %). The
residue, 0.117 kg/kg with 89 wt% heavies and 1.3 wt% formate, is 11.7 % of the TMP (SRC-4:
11 %). SRC-6's four-column train (a heavies flasher, concentration and finishing columns for the
light by-products and colour) is lumped into C-302: the light by-products (2-ethyl-1,3-
propanediol, the cyclic formal) are not modelled (L-4).

## D-008 Heat and power: every energy flow (2026-12-10)

Every duty comes from `scripts/balance.py` (balance-output contract, library ADR 0027) on one
basis: liquids at constant heat capacities with reference enthalpies that hold the heats of
reaction of process/reactions.yaml, vapours through constant heats of vaporization (SRC-9). The
script gives the outlet temperatures of the adiabatic mixers, of R-101, the neutraliser and the
extractor, and checks every step's energy balance (within 1 kW). Core writes no duty here: no
property package covers these solutions (L-2).

Heat integration (ASSUMED): C-101's overhead condenses at about 398 K under 300 kPa(a); its
16.8 MW boil E-102 (base 383 K), C-203 (base 378 K) and the formate crystalliser (388 K, a tight
10 K approach) and the remaining 0.9 MW go to a trim condenser. C-101, C-202 and C-203 are
strippers without reflux; C-301 and C-302 run at reflux 0.5 (ASSUMED).

| stream | duty, kW | what |
|---|---|---|
| Q1 | 21 217.0 | C-101 reboiler on MP steam 1000 kPa(a): 30.9 t/h of 20 wt% formalin boiled up |
| Q2, Q11, Q18 | 9321.8, 782.0, 5727.1 | C-101's overhead condensing in E-102's heater, C-203's reboiler and the crystalliser |
| Q3 | 931.9 | C-101's trim condenser (cooling water) |
| Q4 | 11 493.1 | E-102's vapour condensed and cooled to 313 K (cooling water) |
| Q5 | 2900.2 | E-101: the mixed feed from 346 to 301 K |
| Q7 | 643.0 | C-102's condenser (no reboiler: the hot feed boils it up) |
| Q8 | 625.0 | E-201: the concentrate from 383 to 333 K |
| Q9, Q10 | 6609.1, 6424.1 | C-202 reboiler on LP steam 400 kPa(a) (50.6 t/h of solvent boiled off), condenser and solvent cooler |
| Q12 | 88.2 | C-203's condenser |
| Q13, Q14 | 141.6, 52.7 | C-301 reboiler (MP steam), condenser |
| Q15, Q16 | 1382.1, 1358.3 | C-302 reboiler on HP steam 3000 kPa(a), condenser |
| Q17 | 232.3 | E-301: the product from 425 to 343 K |
| Q19 | 6520.2 | the crystalliser's vapour condensed, the crystals cooled |
| P1, P2, P3 | 60, 40, 40 | pumps, the vacuum pumps of C-301 and C-302, the formate centrifuge, dryer fan and conveyors (ASSUMED allowances) |

Per kg of TMP: 4.27 kWh of MP steam, 1.32 kWh of LP steam, 0.28 kWh of HP steam (5.87 kWh,
21.1 MJ, of steam in all), 6.25 kWh to cooling water and 0.028 kWh of electricity. The steam is
dominated by SRC-1's eightfold formaldehyde excess (C-101 boils up 6.2 kg of dilute formalin per
kg of TMP) and the solvent ratio (C-202 boils off 10 kg of ethyl acetate per kg of TMP). Lower
formaldehyde ratios (SRC-2: 3.2 mol with Ca(OH)2), vapour recompression on C-101 or a multiple
effect evaporator are the next stage's options; no open source read gives a plant's steam use to
benchmark against.

## D-009 Sodium formate (2026-12-10)

The formate liquor (C-203's bottoms, 24 wt% formate) is concentrated in an evaporative
crystalliser at atmospheric pressure (CR-401, 388 K) heated by C-101's overhead; the crystals are
centrifuged and dried. Split (ASSUMED): 95 % of the formate crystallised, 94.8 % of the water
evaporated, 0.2 % of the water left in the dried crystals; the mother liquor (5 % of the water
with 22 wt% formate, the TMP and heavies the raffinate carried) is purged to the effluent, which
keeps the organics out of the product. Product 3.02 t/h, 0.604 kg/kg, 99.3 wt% sodium formate.
No open source read gives a TMP plant's formate recovery or specification (L-6). The heat of
crystallisation is left out (L-2).

## D-010 Hazards and the reactor-hazard screen (2026-12-10)

`cheme process reactor-hazards` on the design case: R-101 (R101) dT_ad 31.5 K, MTSR 333 K; R102
dT_ad 0 (its heat is lumped into R101's); the neutraliser 0.5 K. MTT 398 K, ASSUMED: the
aqueous liquor's boiling point at the reactor's 250-300 kPa(a) (water 406.7 K at 300 kPa(a),
lowered by the formaldehyde; core's default, the lowest normal boiling point, would take
formaldehyde's 254 K, which is bound as methylene glycol in the liquor). MTSR is 65 K below the
MTT. TD24 is not known: no open calorimetry of the liquor was found, so core gives no class; a
DSC/ARC test of the reaction mass is a next-stage item. Screening statements, not a HAZOP:
- **Dosing and mixing**: SRC-1 warns that the aldehydes condense with themselves when the
  caustic meets them unmixed; the butyraldehyde is premixed with the formaldehyde and the
  caustic added with complete mixing within a minute. A loss of mixing or a wrong order is the
  reactor's main deviation (local heat and by-products, colour).
- **Formaldehyde** (toxic, a carcinogen category 1B in the EU, sensitising) in the reactor, the
  recycle and the effluent: closed vents to a scrubber or oxidiser, the formalin kept warm
  against paraformaldehyde.
- **n-Butyraldehyde, methanol and ethyl acetate** (flammable liquids; ethyl acetate 51 t/h in
  circulation): hazardous-area classification, nitrogen blanketing of the extraction section.
- **Caustic soda** 50 wt% and **formic acid** 85 wt% (corrosive).
- **TMP column** at 478 K under deep vacuum: air ingress (SRC-1 blankets the distillation with
  nitrogen or CO2 against colour) and the residue's residence time at temperature.

## D-011 LCI and allocation (2026-12-10)

Preliminary gate-to-gate inventory from the design case (lca/lca.yaml). Mass allocation between
TMP and sodium formate (62.3 : 37.7), the two products of the same crossed Cannizzaro reaction in
a fixed ratio; no prices are sourced (the WBCSD price-ratio test is open, lca.yaml `deviation`:
an economic split would move most of the burden to the TMP). In the Atlas build: formalin to
formaldehyde-1, caustic soda to chlor-alkali-1, formic acid to formic-acid-1, the dilution and
wash water as deionised water, the three steam levels as heat; electricity, cooling water and the
effluent through the shared proxies. Gaps: n-butyraldehyde (no library producer; an oxo
butanal entry would close it), ethyl acetate (no library producer), the heavy residue (to
incineration, or a co-product once a di-TMP recovery is added) and the methanol cut (to fuel or
the formaldehyde plant).

Amendment (2026-12-12, issue #1735): the n-butyraldehyde gap is closed. The library now has a
producer, `processes/n-butyraldehyde-1`: 2-ethylhexanol-1's oxo section as a plant of its own,
whose product is the n/iso column's bottoms with 98.7 wt% n-butanal, 0.2 wt% isobutanal and
1.1 wt% heavies. `feed:BA`, which counts pure n-butanal (D-003), links to that dataset's
`product:NBAL` with `content: {component: NBAL, fraction: 0.987182}` (library ADR 0043): 1.013
kg of product per kg of n-butanal counted, so the isobutanal and the heavies bought with it are
carried, not dropped. The plant's own balance is unchanged (the feed stays pure n-butanal, as
SRC-1's 98 % is close to it). Gaps left: ethyl acetate, the heavy residue and the methanol cut.

## Core features used and limits

Used: design specifications with component separators and tear streams (core ADRs 0060, 0070:
seven specifications and three tears solved together), conversion steps, `process build`,
`process reactor-hazards` with a given MTT, the balance-output contract of library ADR 0027,
`assess lca`.

- **L-1** No kinetics: the conversions are specifications (D-004), so neither the yield's
  dependence on the formaldehyde ratio and temperature nor the by-products' formation is
  predicted.
- **L-2** No property package of core covers aqueous formaldehyde, the polyol, the formate salt
  and ethyl acetate with water; the duties come from scripts/balance.py on constant heat
  capacities and heats of vaporization. Formaldehyde's heat of release from its hydrates, the
  heats of mixing and dilution and the formate's heat of crystallisation are left out; the
  reactor's heat is the patent's temperature rise, not thermochemistry.
- **L-3** The formaldehyde hydrates and oligomers (methylene glycol, polyoxymethylene glycols)
  are not resolved: HCHO counts all formaldehyde, so the formaldehyde-water-methanol separations
  are component splits, not vapour-liquid equilibria.
- **L-4** By-products are lumped: DTMP stands for di-TMP, the formals and dimethylolbutyraldehyde;
  2-ethylacrolein, 2-ethyl-1,3-propanediol and the light formals are not modelled; the
  intermediate dimethylolbutanal is not a component.
- **L-5** The columns and the extractor are component splits, not stage-by-stage models; the
  ethyl acetate-water azeotrope and the decanters' phase equilibria are not modelled.
- **L-6** The sodium formate's purity and recovery are assumptions; no open source read gives a
  specification of the co-product.

## ASSUMED list

1. Capacity 40 kt/a and 8000 h (D-002).
2. n-Butyraldehyde pure; ethyl acetate pure (D-003).
3. Complete conversion of n-butyraldehyde; 10 % to heavies as DTMP (D-004).
4. Formaldehyde's Cannizzaro on 52 % of the caustic left after R101 (D-004).
5. Reactor inlet 301 K (D-004).
6. Heat of reaction derived from the patent's temperature rise, CANN lumped, NEUT -55.8 kJ/mol
   (D-004, process/reactions.yaml).
7. Formic acid as the neutralising acid, at the moles of the patent's acetic acid (D-005).
8. C-101 split (99 % formaldehyde, 99.5 % methanol, 51.1 % water overhead), 300 kPa(a), no reflux
   (D-005).
9. C-102 split (90 % methanol), 150 kPa(a), no reboiler (D-005).
10. E-102 split (70 % water, 90 % formaldehyde, all methanol overhead) and its condensate reused
    as dilution water (D-005).
11. C-201 split (99 % TMP, 98 % heavies, 10 % water, 1.5 % solvent loss to the raffinate) (D-006).
12. C-202 and C-203 splits, strippers without reflux on LP steam and C-101's overhead (D-006,
    D-008).
13. C-301 and C-302 splits, pressures, reflux 0.5, C-302's base 478 K (D-007).
14. Crystalliser split, 95 % formate recovery, mother liquor purged (D-009).
15. Steam levels (HP 3000, MP 1000, LP 400 kPa(a)), cooling water 298/308 K (D-008).
16. Heat integration of C-101's overhead (D-008).
17. Power allowances P1 to P3 (D-008).
18. MTT 398 K of the reaction liquor (D-010).
19. Mass allocation between TMP and sodium formate without sourced prices (D-011).
20. Service life 20 a (lca/lca.yaml).

## Open items

- Sourced prices of TMP and sodium formate for the WBCSD allocation test (D-011).
- A TD24 of the reaction mass from calorimetry (D-010).
- The extractor's stages, the azeotropic solvent recovery and the formaldehyde-water-methanol
  separations with a property model that resolves the hydrates (L-3, L-5), e.g. a DWSIM check
  with `cheme process simulate` once a package qualifies.
- Steam: vapour recompression on C-101, a lower formaldehyde ratio, multiple-effect evaporation
  (D-008).
- The hydrogenation variant as trimethylolpropane-2 (D-001); a di-TMP recovery from the residue
  (SRC-4, SRC-5).
- A library producer of ethyl acetate to close its LCI gap (D-011; n-butyraldehyde closed
  2026-12-12 by n-butyraldehyde-1).
