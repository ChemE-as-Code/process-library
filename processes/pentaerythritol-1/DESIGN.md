# Design decisions: pentaerythritol-1

Pentaerythritol from acetaldehyde and formaldehyde with sodium hydroxide, sodium formate
co-product, 20 kt/a, concept stage (issue ChemE-as-Code/process-library#1422). One entry per
decision: what was decided, why, what was rejected, and what it assumes. Every value that is not
taken from a named source is marked ASSUMED; the list is at the end, with the open items.

This entry was built from open sources only: patents (Google Patents), one open-access review
(CC BY 4.0), NIST and PubChem data, a public Indian environmental clearance and a producer's web
page. No encyclopedia chapter or licensed database was read for it. Nothing is copied from the
sources: the facts and numbers are restated in our own form with their locators.

## Sources

| id | source | what it gave (locator) |
|---|---|---|
| SRC-1 | Noreen, Creaser, Pajalic, Olsson (2026) A review of pentaerythritol synthesis; industrial manufacturing and separation processes, J. Ind. Eng. Chem. 159, 15-23, doi:10.1016/j.jiec.2025.12.017, open access CC BY 4.0 (read in the Chalmers repository copy) | the reaction scheme: three aldol additions to pentaerythrose and a crossed Cannizzaro reaction (Schemes 1, 2); side reactions: formaldehyde self-Cannizzaro to methanol and formate, formals, dipentaerythritol, formose sugars (Scheme 3, Introduction); formaldehyde 12 to 20 % as the optimum, relayed from Peters and Quinn 1955 (p. 17); the general block flow (dealdehyding distillation, multistage evaporation, crystallisations, centrifuges, drying, decolourisation; Scheme 4 and p. 19); the first crop about 75 % of the product (p. 19); bases NaOH, Ca(OH)2, KOH (Table 1) |
| SRC-2 | Montecatini Edison SpA (1968) US 3,410,915 A, Process for continuous manufacture of pentaerythritol | 4.5 to 8 mol formaldehyde and 1 to 1.3 mol NaOH per mol acetaldehyde, acetaldehyde and NaOH dosed in parts along a multistage stirred reactor, 12 to 15 wt% aldehydes, 40 to 70 C (examples 50 C), 1 to 1.5 h; formic acid to pH 5.5 to 6.5; two-stage concentration (0.1 atm, then 1 to 1.1 atm) with the formaldehyde recycled as a 3 to 7.45 wt% solution and the methanol removed with the first distillate; Examples 1 and 2: 87 and 89 % yield on acetaldehyde, 77 % on formaldehyde (Example 1), 307 and 310 kg/h fresh formaldehyde for 269 and 275 kg/h of product; formate recovered from the crystallisation mother liquors |
| SRC-3 | Mitsui Toatsu Chemicals (1976) US 3,968,176 A, Process for producing pentaerythritol | Examples 1 to 4: 30 wt% formalin, about 8 mol formaldehyde and 1.2 mol NaOH per mol acetaldehyde, 35 C, 2 h, combined formaldehyde (formals) 0.48 wt% in the reaction solution of Examples 1 to 3 (0.27 to 0.57 wt% across the comparative examples), formal decomposition claimed at pH 4.5 to 5.5 and 120 to 170 C (claims), run at 130 to 180 C in the examples (Examples 1 to 4), crystallisation at 40 C (mother liquor 12 wt% pentaerythritol), sodium formate salted out with NaOH and the filtrate recycled; 88.1 to 88.5 mol% yield, 95.5 % purity |
| SRC-4 | Patentes y Novedades SL (1998) US 5,741,956 A, Process for the preparation of pentaerythritol | 5.1 to 9.5 mol formaldehyde and 1.05 to 1.4 mol NaOH per mol acetaldehyde, 20 to 30 wt% formaldehyde and 12 to 20 wt% NaOH feeds, pH 10 to 11, staged 25/35/45 C, formic acid to pH 5.5; Table 1: yields 78.8 to 80.3 % on acetaldehyde, dipentaerythritol 2.2 to 6.7 % of mono plus di; grades 98 % and 86 to 90 % |
| SRC-5 | Perstorp Specialty Chemicals AB (2009) US 7,569,736 B2, Process for producing monopentaerythritol of high purity | 5 to 10 (preferably 6 to 9) mol formaldehyde per mol acetaldehyde, end temperature 40 to 70 C, formic acid to pH 5.7, evaporation to 50 to 70 % dry matter (examples 62 %), crude crystallisation at 25 to 50 C (examples 35 C), redissolution to 35 to 55 % dry matter, carbon or ion-exchange treatment, recrystallisation temperature by ratio (about 60 to 80 C at 6:1), Example 3: 62 % of the pentaerythritol as 99.6 % mono at 70 C, about 90 to 93 % pentaerythritol on acetaldehyde in the liquor |
| SRC-6 | Perstorp AB (2020) WO 2020/067963 A1, Process for production of pentaerythritol with an increased yield of di-pentaerythritol | the lime variant: Ca(OH)2 as base, formaldehyde to acetaldehyde about 5.9 in normal operation, dosing over 40 to 60 min at 30 to 48 C, formic acid neutralisation; dipentaerythritol 3.3 % (normal) to 7.7 % on acetaldehyde with a formaldehyde dosing pause and a formose inhibitor; calcium formate a valuable by-product |
| SRC-7 | Ministry of Environment, Forest and Climate Change, India (2022) Environmental clearance EC22A021TN152664 (Penta Division, SIPCOT Cuddalore), public copy on the operator's site | cleared capacities 730 -> 1500 t/month pentaerythritol, 480 -> 1050 t/month sodium formate, 675 -> 1800 t/month formaldehyde (pp. 2-3); spent carbon 7.78 -> 16 t/a, distillation residue to co-fuel, recovered methanol burned as boiler co-fuel, zero liquid discharge, boilers 34 t/h on coal, lignite or biomass, 3.5 MW captive power (pp. 3-4) |
| SRC-8 | Asian Paints, Penta division web page "Our plant" (read 2026-12-10) | technology licensed from Hercules Inc.; mono grade 98 to 99 % pentaerythritol, cyclic and linear formals as minor impurities |
| SRC-9 | NIST Chemistry WebBook (SRD 69) | enthalpy of formation of solid pentaerythritol -920.5 kJ/mol (Medard and Thomas 1954) and of liquid acetaldehyde -196.4 kJ/mol (Wiberg, Crocker and Morgan 1991) |
| SRC-10 | PubChem PUG REST (2026-12-10) | identifiers and formulas of pentaerythritol (CID 8285), dipentaerythritol (CID 31352), sodium formate (CID 2723810), pentaerythritol monoformal (CID 80373, CAS 6228-25-7) |
| SRC-11 | chemicals 1.5.2 and thermo 0.6.1 (MIT) | formation enthalpies (Hfm, Hfgm), liquid heat capacities, heats of vaporization, boiling points, each with the package's method (process/materials.yaml, process/reactions.yaml; library ADR 0037) |

Best three for this entry: SRC-2 (a continuous plant with numbers for feeds, yields and the
formaldehyde recycle), SRC-5 (the crystallisation and purification conditions) and SRC-1 (the
open review that ties the chemistry and the separation train together).

Not used: cost-study reports (licensed), the encyclopedia chapter named in the issue as a lead
(not read for this clean-room entry).

## D-001 Route and boundary (2026-12-10)

Decision: the sodium hydroxide route, the industry's usual base (SRC-1, Table 1): acetaldehyde
and excess formaldehyde in water, formic acid neutralisation, dealdehyding with the formaldehyde
recycled, evaporation, crystallisation, carbon treatment and recrystallisation, sodium formate
recovered from the mother liquor. Boundary: from the feeds at the plant fence (formalin 50 wt%,
acetaldehyde, caustic soda 50 wt%, formic acid 85 wt%, process water) to the dry products at
bagging; the methanol distillate, the purge and the condensates leave to treatment outside it.

Reason: the four feeds have library producers (formaldehyde-1, acetaldehyde-1, chlor-alkali-1,
formic-acid-1), so the entry links into the Atlas graph; the open patents give a consistent
operating window for this route.

Rejected: the lime variant (SRC-6), which precipitates calcium formate and gives more
dipentaerythritol: no open source gives its separation train with numbers, and calcium formate
has no library consumer; it is recorded in coverage.yaml as a variant not covered. The
potassium hydroxide variant and the anion-exchange resin process (SRC-1, Table 1): no plant
data. A dipentaerythritol product: the technical grade keeps it (D-006).

## D-002 Capacity and product (2026-12-10)

Decision: 20 kt/a of technical pentaerythritol, 2.5 t/h in 8000 h (ASSUMED), of about 96 wt%
monopentaerythritol and 3.6 wt% dipentaerythritol (a result of D-005 and D-006).

Reason: the order of one plant: the Cuddalore clearance (SRC-7) is for 18 kt/a. The grade is
close to SRC-3's 95.5 % product; commercial mono grades of 98 to 99 % (SRC-8) need a second
recrystallisation or a sharper split, not modelled (open item O-3).

## D-003 Feeds (2026-12-10)

Decision: formalin 50 wt% with 0.28 wt% methanol at 333 K (formaldehyde-1's product), acetaldehyde
taken as pure at 288 K (acetaldehyde-1's 99.9 wt%), caustic soda 50 wt% (chlor-alkali-1),
formic acid 85 wt% (formic-acid-1), process water. All feed pressures 300 kPa(a), ASSUMED.

Reason: the library producers' products, so the LCI links kg for kg. SRC-2 and SRC-3 use 30 to
37 % formalin; the 50 % formalin is diluted with the recycle and water to the same reactor
concentration (D-004).

## D-004 Reactor feed (2026-12-10)

Decision: 6.0 mol formaldehyde (fresh and recycled) and 1.20 mol NaOH per mol acetaldehyde, 15 wt%
formaldehyde in the reactor feed. Three design specifications hold them: the formalin feed for
the ratio, the dilution water for the concentration, and the caustic soda at a fixed ratio to the
acetaldehyde, which the rate specification sets for 20 kt/a.

Reason: inside every open window: 4.5 to 8 (SRC-2), 5.1 to 9.5 (SRC-4), 5 to 10, preferably 6 to
9 (SRC-5), about 5.9 normal (SRC-6); NaOH 1 to 1.3 (SRC-2; about 1.2 in its Example 2 and in SRC-3);
12 to 20 % formaldehyde (SRC-1 after Peters and Quinn), 12 to 15 % aldehydes (SRC-2). A higher
ratio gives less dipentaerythritol and a purer product (SRC-4, SRC-5) at a larger formaldehyde
recycle and steam use; 6 sits at the low end of the preferred range.

## D-005 Reactions and selectivities (2026-12-10)

Decision: one conversion step for the cooled cascade (no kinetics): acetaldehyde converted
completely; per mol acetaldehyde 0.91 mol pentaerythritol, 0.02 mol dipentaerythritol (0.04 mol
acetaldehyde), 0.05 mol formals and other by-products lumped as pentaerythritol monoformal (PEF),
and 0.17 mol methanol from the Cannizzaro reaction of formaldehyde; all ASSUMED. The neutraliser
converts the remaining 0.03 mol NaOH with 0.035 mol formic acid (a small excess, pH 5.5 to 6.5 in
SRC-2, SRC-3, SRC-4, SRC-5). Net reactions and heats in process/reactions.yaml.

Reason: the selectivities are chosen so that the plant's results fall in the open ranges: 85.7 %
of the acetaldehyde ends as monopentaerythritol in the product, 89.1 % counting the
dipentaerythritol (SRC-2: 87 and 89 % as product; SRC-3: 88 mol%; SRC-4: 79 to 80 %); 76 % of the
fresh formaldehyde ends in monopentaerythritol, 79 % counting the whole technical product as
pentaerythritol as SRC-2 does (SRC-2: 77 %); dipentaerythritol 4 wt% of the polyols
formed (SRC-4: 2.2 to 6.7 %); 1.17 of the 1.20 mol NaOH reacts, so formic acid is needed (all
sources neutralise). They are not fitted to one example.

Assumptions: the dipentaerythritol lump takes the formaldehyde and hydroxide of two
pentaerythritols less one water; the formals and the formose sugars are one component with the
formula of the cyclic monoformal; no acrolein, no unreacted acetaldehyde; the reactor's
intermediates are not carried.

## D-006 Separation train and splits (2026-12-10)

Decision: component separators with ASSUMED shares (process/flowsheet.yaml `recovery:`):

| step | split (fraction of the inlet) | basis |
|---|---|---|
| C201 dealdehyding column, 250 kPa(a) | overhead: HCHO 0.95, methanol 0.99, water 0.55 | recycle at 8 wt% formaldehyde (SRC-2: 3 to 7.45 wt%) |
| C202 methanol column | distillate: methanol 0.97, HCHO 0.02, water 0.005 | methanol burned as co-fuel (SRC-7) |
| E301 evaporator | vapour: water 0.74, HCHO 0.9 | concentrate about 70 wt% dry matter (SRC-5: 50 to 70 %) |
| CR401 crude crystalliser, 308 K | cake: pentaerythritol 0.78, dipentaerythritol 0.80, liquor 0.06 | SRC-1: first crop about 75 %; SRC-5: 25 to 50 C |
| M402 dissolver | 45 wt% dry matter (a design specification) | SRC-5: 35 to 55 % |
| CR403 recrystalliser, 343 K | cake: pentaerythritol 0.62, dipentaerythritol 0.20, liquor 0.04 | SRC-5 Example 3: 62 % at 70 C and 6:1 |
| E501 formate evaporator-crystalliser, 378 K | vapour: water 0.75; cake: formate 0.85, polyols 0.04, water 0.03 | ASSUMED; SRC-2 recovers formate from the mother liquors |
| SP503 | 90 % of the formate mother liquor recycled, 10 % purged | ASSUMED; SRC-7 names a distillation residue to co-fuel |
| D404, D504 dryers | all volatiles to the exhaust | ASSUMED |

Three recycles are torn (S12 dilute formaldehyde, S24 recrystallisation mother liquor, S30
formate mother liquor); core converges them in three Broyden iterations. The formals build up in
the formate mother-liquor loop: S29 to S31 hold about 32 wt% PEF (and 32 wt% pentaerythritol), so
the 10 % purge removes about 0.04 kg of formals per kg of product; whether such a liquor still
crystallises formate as assumed is not shown by any open source (O-2).

Rejected: SRC-3's salting-out of the formate with NaOH and filtrate recycle (one more recycle of
caustic; kept as an alternative); SRC-3's thermal formal decomposition (it would turn part of the
PEF back into pentaerythritol and formaldehyde: open item O-2); ion exchange (SRC-5); a second
recrystallisation to a 98 to 99 % mono grade (O-3).

## D-007 Temperatures and pressures (2026-12-10)

Decision: the stream conditions in process/flowsheet.yaml, ASSUMED unless a source is named:
reactor outlet 323 K (SRC-2 examples 50 C), crude crystallisation 308 K (SRC-5), recrystallisation
343 K (SRC-5), dissolving at 368 K, dealdehyding at 250 kPa(a) (overhead about 400 K, the
saturation of water at that pressure; bottom 408 K at 260 kPa(a), below the LP steam's 421 K), the
evaporator in backward feed with the first effect at 101.3 kPa(a) (liquor 381 K: 373 K plus an
ASSUMED 8 K boiling-point rise at about 70 wt% dry matter) and the second under vacuum
(condensate 318 K), formate crystallisation 378 K,
dry products cooled to 313 K. The adiabatic mixers' and the neutraliser's outlets are calculated
by scripts/pe_balance.py (D-008).

## D-008 Energy model and utilities (2026-12-10)

Decision: scripts/pe_balance.py reads the propagated streams and gives every duty but R101's on
one enthalpy basis (liquids from 298.15 K at constant liquid heat capacities, vapour with its
heats of vaporization; SRC-11). R101's cooling duty Q1 is core's conversion-step duty (1326 kW,
ADR 0059) from the heats of reaction of process/reactions.yaml; the script reproduces it as a
cross-check. ASSUMED: the C-201 overhead (about 400 K at 250 kPa(a)) is partly condensed in the
calandria of the first effect of the two-effect evaporator E-301 (liquor 381 K, so about 19 K of
driving force; the script checks at least 10 K) and gives it Q3, enough for E-301 at a steam
economy of 1.8 (0.9 per effect), 54 % of the overhead's latent heat; the condensate and the rest
vapour go on to the methanol column C-202 at atmospheric pressure, whose condensers take the
rest to cooling water (Q4). C-201 runs under pressure for this: at atmospheric pressure its
overhead (373 K) could not boil the concentrated liquor. E-501 is a
single effect; dryer efficiency 0.65; drives 150 kW (reaction, columns) and 450 kW (evaporation,
crystallisation, centrifuges, dryers, vacuum). LP steam 450 kPa(a), cooling water 298/308 K.

Results per kg of technical pentaerythritol, before allocation: LP steam 4.75 kWh (17.1 GJ/t,
about 8.1 t of steam per t), 76 % of it the dealdehyding column; cooling water 5.2 kWh; power
0.24 kWh.

Heats of reaction: from SRC-9 and SRC-11 formation enthalpies, with an ASSUMED heat of solution
of formaldehyde of 62 kJ/mol (the value formaldehyde-1 of this library assumes) and the species
taken in solution without heats of solution. PE_FORM -235.9 kJ/mol, CANNIZZARO -92.5 kJ/mol,
NEUT -57.2 kJ/mol.

## D-009 Reactor thermal screening (2026-12-10)

Result: **the screen fails at accumulation 1.** It is done by hand in scripts/pe_balance.py, as
core's `cheme process reactor-hazards` needs ideal-gas data for a conversion reactor (L-3). With
the whole feed unreacted and no cooling, the heat of the reactions at the design selectivities
raises the liquor by 58 K: MTSR 370 K from the feed temperature (312 K), 381 K from the outlet
temperature (323 K). The MTT is the saturation temperature of acetaldehyde at the reactors'
relief set pressure, 400 kPa(a) (ASSUMED; the reactors run at about 200 kPa(a)): 334.9 K
(thermo 0.6.1, vapour pressure of the pure substance, a conservative bound for the dissolved
acetaldehyde, 3.7 wt% of the feed and more where it is dosed). Both MTSRs are far above it; even
against the water's boiling point (373 K) the feed basis is borderline and the outlet basis
above. The screen leaves out the heats of dilution and solution of the caustic soda (exothermic),
which would raise the MTSR further. No TD24 is known (no calorimetry found).

What the design rests on: the model's mixer M101 premixes all the acetaldehyde and caustic with
the formaldehyde, which is the accumulation-1 case. The real cascade must dose the acetaldehyde
and the caustic in parts along the stages (SRC-2; SRC-4 doses over 85 min at pH 10 to 11), so
that little acetaldehyde is ever unreacted, and interlock the acetaldehyde feed with the cooling,
the agitators and the reactor temperature. Neither the dosing nor the interlocks are modelled at
this stage. Reaction calorimetry (heat, accumulation under the chosen dosing, TD24 of the liquor)
and the relief and vent sizing for acetaldehyde vapour are a hold on basic engineering (O-5);
safety/README.md records the same.

## D-010 LCI (2026-12-10)

Decision: a preliminary gate-to-gate inventory (lca/lca.yaml, written by `cheme assess lca
--write`), linked in the Atlas through lca/mappings.yaml to formaldehyde-1, acetaldehyde-1,
chlor-alkali-1 and formic-acid-1, the steam as heat and the process water to deionised water;
electricity, cooling water and wastewater through the shared mappings. Gaps: the methanol
distillate and the purge to incineration, and the activated carbon with its disposal (0.9 kg per
t of product, from SRC-7's spent carbon per t). The dryer exhausts are a free output of water
vapour; their traces of formaldehyde and formic acid (about 7 mg per kg of product) are cut off
with a recorded amount (lca/lca.yaml cutoff dryer-traces).

Left out: condensate and effluent reuse (the SRC-7 plant runs zero liquid discharge; here the
dilution and dissolving water are fresh and the condensates go to treatment, upper values),
fugitive, storage, vacuum-vent and dryer-dust emissions (emission_exclusions).

## D-011 Allocation (2026-12-10)

Decision: mass allocation between technical pentaerythritol (58.9 %) and sodium formate (41.1 %).
The two come from one reaction in fixed proportion, so the reaction and its feeds cannot be
subdivided. No open, dated prices were sourced to apply the WBCSD price-ratio test of the
library's hierarchy (docs/system-model.md); sodium formate is a cheaper salt, so an economic
allocation would put more of the burden on pentaerythritol. The WBCSD rule (docs/system-model.md
step 3) takes economic allocation only when the highest to the lowest price per kg exceeds 5;
for technical pentaerythritol and technical sodium formate that ratio is likely below 5 (both
are bulk chemicals of the same order of price; an estimate, not a sourced price), so mass is
likely what the rule itself gives. Open item O-6.

## D-012 Benchmarks (2026-12-10)

Bound in benchmarks/oxygenates.yaml: acetaldehyde per kg of product 0.3632 against SRC-2's
0.3636 to 0.3717 (just below: this plant's 89.1 % polyol yield equals SRC-2's best example);
formaldehyde (100 %) 1.114 against 1.127 to 1.141 (1 % below: the recycle recovers 95 % of the
excess and 0.17 mol of Cannizzaro methanol per mol is at the low side; 79 % against SRC-2's 77 %
on SRC-2's basis); sodium formate 0.697
against SRC-7's 0.658 to 0.700 (inside). Steam and electricity have no open reference. The
acetaldehyde and formaldehyde checks are partly dependent (SRC-2 is one of the patents the ratios
are chosen within).

Cross-check of the organic wastes, not bound: the SRC-7 plant is cleared for 6000 t/a of
distillation residue to co-fuel and 1000 t/a of spent mother liquor to the boiler at 18 kt/a of
pentaerythritol, about 0.39 kg per kg of product (the clearance's own figures, which may include
its formaldehyde plant's wastes and a margin). This model sends 0.21 kg per kg to incineration
(0.132 kg purge and 0.079 kg methanol distillate), about half. The model's purge may be too
small, or its 10 % purge and the formals' share too optimistic (D-006: the formate loop holds
about 32 wt% formals); a larger purge would lower the yield and the formate. Open item O-2.

## Core limits hit (each a candidate core issue)

- **L-1: no property package for the aqueous formaldehyde, polyol and formate liquor.** The
  columns, the evaporators and the crystallisers are component splits; their duties come from the
  script on constant heat capacities.
- **L-2: no heats of solution, dilution or crystallisation** in the duties (pentaerythritol's
  dissolution is endothermic and its crystallisation gives it back; sodium formate likewise). The
  heat of solution of formaldehyde is an ASSUMED single value.
- **L-3: the reactor-hazard screen of a conversion reactor needs ideal-gas data** of every
  component, which a liquid-phase reactor with salts and polyols does not have; core's screen
  leaves dT_ad and the MTSR open (`cheme process reactor-hazards`), so the screen is in the
  script (D-009).

## ASSUMED values

1. Capacity 20 kt/a and 8000 h/a (D-002).
2. Feed temperatures and pressures; acetaldehyde taken as pure (D-003).
3. Formaldehyde ratio 6.0, NaOH ratio 1.20, formaldehyde 15 wt% at the reactor inlet (D-004, within sources).
4. Formic acid 0.035 mol per mol acetaldehyde (D-005).
5. Selectivities 0.91 / 0.02 / 0.05 and 0.17 mol methanol per mol acetaldehyde; complete conversion (D-005).
6. The PEF lump for formals and other by-products and its formation enthalpy (D-005).
7. The dipentaerythritol net reaction (D-005).
8. C201 overhead splits (D-006).
9. C202 distillate splits (D-006).
10. E301 evaporation to about 70 wt% dry matter (D-006).
11. CR401 cake shares (D-006).
12. Dissolving to 45 wt% dry matter (D-006, within SRC-5).
13. CR403 cake shares (D-006).
14. E501 vapour and cake shares (D-006).
15. 10 % purge of the formate mother liquor (D-006).
16. Dryers drive off all volatiles (D-006).
17. Stream temperatures and pressures not named from a source (D-007).
18. Heat of solution of formaldehyde 62 kJ/mol and no other heats of solution (D-008).
19. Liquid heat capacities of the dissolved species; PEF's 230 kJ/(kmol K) (process/materials.yaml).
20. E-301 heated by the C-201 overhead at a steam economy of 1.8 (D-008).
21. Dryer efficiency 0.65 (D-008).
22. Drives 150 kW and 450 kW (D-008).
23. LP steam level and cooling-water temperatures (D-008).
24. MTT 334.9 K from a relief set pressure of 400 kPa(a), and the reactors' pressure about 200 kPa(a) (D-009).
25. Activated carbon taken as SRC-7's spent carbon per t (D-010).
26. 20 a service life (lca/lca.yaml).
27. Mass allocation in place of a price-based choice (D-011).
28. C-201 at 250 kPa(a) and the E-301 first effect at 101.3 kPa(a) with an 8 K boiling-point rise (D-007, D-008).

## Open items

- **O-1** Kinetics of the aldol and Cannizzaro steps (SRC-1 cites a 2020 mathematical model and a
  2025 microreactor study, neither read) to replace the conversion step and size the cascade.
- **O-2** The purge and the formals: the formate loop holds about 32 wt% formals, and the plant's
  organic wastes (0.21 kg/kg) are about half of what the SRC-7 plant is cleared for (0.39 kg/kg,
  D-012); a larger purge, or formal decomposition (SRC-3: pH 4.5 to 5.5, 120 to 170 C claimed,
  130 to 180 C in the examples) to recover part of the PEF
  as pentaerythritol; its effect on yield and purge.
- **O-3** A 98 to 99 % mono grade and a dipentaerythritol product (SRC-5, SRC-8): a second
  recrystallisation or the split SRC-5 describes, with the grades' market shares.
- **O-4** Heat integration and steam: the dealdehyding column dominates the steam; a multi-effect
  dealdehyding (SRC-2's two-stage concentration) or vapour recompression, and condensate reuse,
  would cut steam and water. No open plant figure to compare with (D-012).
- **O-5 (hold on basic engineering)** The thermal screen fails at accumulation 1 (D-009):
  reaction calorimetry under the chosen dosing, TD24 of the liquor, the dosing and interlock
  design, relief and vent sizing for acetaldehyde vapour
  (D-009).
- **O-6** Open, dated prices of pentaerythritol and sodium formate for the allocation test (D-011).
- **O-7** The lime variant (SRC-6) as a second case or entry, once an open separation train with
  numbers is found.
- **O-8** Materials of construction for formate and formic acid service (equipment list).
