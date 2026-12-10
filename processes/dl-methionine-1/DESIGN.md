# Design decisions

DL-methionine by the hydantoin route, public candidate issue ChemE-as-Code/process-library#1441.
Concept stage: route and boundary, design basis, balanced BFD/PFD, thermal screen, preliminary
gate-to-gate LCI. One entry per decision: what was decided, why, what was rejected, what it
assumes. The numbers live in the YAML files (`process/*.yaml`, `lca/lca.yaml`) and
`scripts/balance.py`; this file keeps the reasons. Run of 2026-12-10 (cheme-as-code 1.14.0 at
core commit 067587f, the version the library's CI pins).

**Clean-room build.** Everything here comes from open sources: patents read on Google Patents,
PubChem, producer press releases and the open `chemicals`/`thermo` packages. The encyclopedia
chapter the issue points to (Ullmann's, licensed) was not read and nothing in this folder is
taken from it. Facts are restated in our own words; no table, figure or text is copied.

## Source register

| id | source | locator | read | used for |
|---|---|---|---|---|
| SRC-1 | Degussa AG, US 5,770,769 A (1998) "Process for the preparation of D,L-methionine or the salt thereof", https://patents.google.com/patent/US5770769A/en | description; Examples 1-7 | full text to the examples (Google Patents) | hydantoin step: 80-130 C, up to 20 bar, HCN/MMP 1.005-1.05, NH3/MMP 1.2-6 (preferably 2-4), NH3/CO2 1.6-1.8 preferred, yields 99.7-99.9 % (Ex. 1-4: 90 C/14 bar and 115 C/16 bar; Ex. 1 liquor 9.6 wt% NH3, 15.2 wt% CO2); saponification 160-180 C, 7-9 bar, K+ 100-200 g/l, K+/(hydantoin + methionine) 1.5-2, 10-20 min, yield 99-100 % (Ex. 6, zirconium internals; Ex. 5 without: 94.5 %); NH3, CO2 and water stripped and returned to the hydantoin step; liberation with CO2 at 2-3 bar and 25 C, quantitative (Ex. 7: 66.5 kg/h crystallised from 83.6 kg/h methioninate with 39.77 kg/h methionine recycled); defoamer 3000-5000 ppm |
| SRC-2 | Deutsche Gold- und Silber-Scheideanstalt, US 4,069,251 A (1978) "Continuous process for the manufacture of methionine", https://patents.google.com/patent/US4069251A/en | description; Examples 1-5 | full text (Google Patents) | hydrolysis with a recycled potassium carbonate/bicarbonate liquor at 120-220 C; CO2 precipitation to pH 7.2-7.5; 1-2 % of the mother liquor purged per run; Ex. 1: 100 g wash water on 73 g methionine, 0.5 % KHCO3 in the product, filtrate concentrated by evaporating 130 g water per 73 g methionine; Ex. 5 (continuous): 41 kg/h hydantoin, 155-180 C, 70-100 kg/h stripping steam, 34.8 kg/h methionine (99.1 %) |
| SRC-3 | Novus International, US 5,352,837 A (1994) "Process for the preparation of 3-(methylthio)propanal", https://patents.google.com/patent/US5352837A/en | description; Example 1 | first 100 000 characters (Google Patents) | 30-70 C (preferably 40-45 C), 1-2 atm; MeSH/acrolein 0.95-1.2 (preferably 1.00-1.02); pyridinium acetate 0.2-1.0 wt%; Ex. 1 MMP yield 94.35 mol% on acrolein; vent to an incinerator; heat removed by cooling water |
| SRC-4 | Degussa GmbH, US 7,119,233 B2 (2006) "Method for preparing 3-(methylthio)propanal", https://patents.google.com/patent/US7119233B2/en | description; examples | full text (Google Patents) | 30-50 C preferred; MeSH excess 0.05-0.2 %; batch acrolein conversion 98 to >99 %, MMP yield 95 to >96 %, distillation residue 0.15-0.19 %; continuous loop reactor |
| SRC-5 | Evonik, US 10,800,736 B2 (2020) "Process for preparing methionine", https://patents.google.com/patent/US10800736B2/en | description, Example 1 | description and examples (Google Patents) | formate forms from HCN residues and inactivates the potassium; process solution 10-16 wt% alkali metal, 0.7-1.1 wt% formate; a typical purge 2-6 wt% methionine, 4-8 wt% methionylmethionine, 6-14 wt% alkali metal, 1-1.7 wt% formate; the purge is exchanged with fresh KOH |
| SRC-6 | Evonik, EP 3 339 289 A1 (2018, withdrawn) "Process for the preparation of methionine", https://patents.google.com/patent/EP3339289A1/en | description | partly read | background only (HCN with NH3 to MMP cyanohydrin; KOH saponification at 180 C in a lab example); no number used |
| SRC-7 | Novus International, US 6,458,997 B2 (2002) "Continuous hydrolysis process for the preparation of 2-hydroxy-4-methylthiobutanoic acid", https://patents.google.com/patent/US6458997B2/en | claims | claims as summarised by a search result, full text not read | MHA variant only (D-015): sulfuric acid 0.6-1.5 (preferably 0.9-1.2) mol per mol nitrile |
| SRC-8 | Evonik press releases on the Singapore methionine complexes (2014, 2019), e.g. https://corporate.evonik.com/en/investor-relations/evonik-commissions-second-complex-for-metamino-production-in-singapore-113902.html | text | as reported by search results | capacity basis: 150 000 t/a per complex (D-002); world-scale plants in Antwerp, Wesseling, Mobile and Singapore |
| SRC-9 | PubChem (NCBI), PUG REST | CIDs 7847, 878, 18635, 567982, 876, 516893, 2735122, 11430 | queried 2026-12-10 | formulas, InChIKeys, ChEBI ids; the hydantoin's CAS is 13253-44-6 (PubChem CID 567982) |
| SRC-10 | `chemicals` 1.5.2 and `thermo` 0.6.1 (Bell et al.), through `cheme chemistry thermo` and their Python API | ideal-gas formation enthalpies (API TDB, CRC, ATcT), normal boiling points, liquid heat capacities, heats of vaporisation | used | materials.yaml data; heats of reaction of MMPF and ADIM; script latent heats |
| SRC-11 | Ullmann's Encyclopedia, "Amino Acids, 1. Production", doi:10.1002/14356007.a02_057.pub3 | - | **not read** (licensed; clean-room build) | the issue's pointer only |

Not used: the review by Willke (2014, Appl. Microbiol. Biotechnol. 98, 9893-9914), whose open
author version could not be fetched (a bot check); US 3,923,826 A, seen only as a search
summary.

## D-001 Route and boundary (2026-12-10)
Decision: the hydantoin route as the issue names it, the one route that avoids a stoichiometric
salt co-product: acrolein + methyl mercaptan to MMP; MMP + HCN + NH3 + CO2 to the hydantoin;
saponification in a recycled potassium carbonate liquor with NH3 and CO2 stripped back to the
hydantoin step; CO2 liberation and crystallisation of the methionine, centrifuges, drying; the
mother liquor concentrated and recycled with a purge (SRC-1, SRC-2). Boundary: acrolein, methyl
mercaptan, HCN, ammonia, KOH lye, CO2 and wash water in; methionine, off-gas, residue, purge,
condensate, CO2 vent and dryer exhaust out. Acrolein, mercaptan and HCN production are outside
(D-003).
Rejected: the Strecker route with sodium salts (a stoichiometric sodium sulfate co-product); the
MHA route as the main case (a variant, D-015); fermentative and chemo-enzymatic L-methionine
(another product, no open plant data read).

## D-002 Capacity and product (2026-12-10)
Decision: 150 kt/a of dried methionine at 8000 h/a (18 750 kg/h), the size Evonik gives for each
of its Singapore complexes (SRC-8); ASSUMED as a basis, not a client figure. Product 99.55 wt%
methionine with 0.41 wt% potassium salts in the model; feed-grade DL-methionine is sold at
99 % or more (SRC-2 Ex. 2 gives 99.4 %).

## D-003 Boundary feeds (2026-12-10)
Decision: acrolein, methyl mercaptan and HCN enter as pure liquids. ASSUMED purities; commercial
acrolein carries water, acetaldehyde and an inhibitor; SRC-3 also describes taking crude
acrolein gas straight from the propylene oxidation, which an integrated site would do. The
library has no producer of acrolein or mercaptan and none that exports HCN, so these are LCI
gaps (D-014).

## D-004 MMP synthesis (2026-12-10)
Decision: R-101 as a conversion step: acrolein conversion 0.995 and 0.98 mol MMP per mol
converted at 40 C, the 2 % loss lumped as acrolein dimer (heavy ends), mercaptan at 1.002 mol per
mol acrolein. ASSUMED between SRC-4 (>99 % conversion, >96 % yield) and SRC-3 (94.35 mol%).
V-101 strips the unreacted acrolein and the mercaptan excess to thermal oxidation (SRC-3 vents
to an incinerator); C-101 (vacuum, reflux 0.5, ASSUMED) takes 99.5 % of the MMP overhead.
The residue (1.1 % of the product mass) is larger than SRC-4's 0.15-0.19 %: our heavy-ends lump
also holds the losses SRC-3 sees as lower yield. The catalyst make-up is a cutoff.

## D-005 Hydantoin synthesis (2026-12-10)
Decision: R-201 at 115 C and 1.6 MPa(a) (SRC-1 Ex. 3, 4), 99.8 % of the MMP to the hydantoin
(SRC-1 Ex. 1, 4), HCN/MMP 1.005 and NH3/MMP 3.0 (design specifications; SRC-1 ranges). The NH3/CO2
liquor arrives with 11 wt% NH3 and 16 wt% CO2 at NH3/CO2 1.79 mol/mol, close to SRC-1 Ex. 1 and
its preferred 1.6-1.8. The unconverted MMP is stripped with the NH3 and returns. The excess HCN
goes on to the saponification (D-006).

## D-006 Saponification, stripping and the potassium loop (2026-12-10)
Decision: R-301 at 165 C and 0.8 MPa(a) (SRC-1 Ex. 6) converts 99.5 % of the hydantoin per pass
(ASSUMED in SRC-1's 99.0-100 %); the rest returns with the liquor. The potassium carbonate and
bicarbonate of the hot liquor are lumped as KHCO3 (one component per potassium): SAP is
hydantoin + KHCO3 + H2O -> potassium methioninate + NH3 + 2 CO2 and CRYS returns the KHCO3, so
the pair gives the net hydantoin + 2 H2O -> methionine + NH3 + CO2. This keeps the element and
potassium balances exact but overstates the salt mass of the liquor against a carbonate-rich
real one. The HCN excess hydrolyses to potassium formate (SRC-5), which only the purge removes;
the KOH make-up (design specification on 2.7 mol potassium carrier per mol hydantoin, so
K+/(hydantoin + methionine) is about 1.7, SRC-1: 1.5-2) replaces what the purge and the product
carry out. T-301 strips 99 % of the NH3, all free CO2 and MMP and 32 % of the water (ASSUMED);
V-302 condenses and absorbs them at 102 C and 450 kPa(a), leaving 36 % of the CO2 as gas
(ASSUMED): about one CO2 per methionine, the gas R-401 needs. E-301 preheats the feed against
the stripper bottoms (15 K approach, ASSUMED).
Check: the stripper's steam, 31.1 MW or about 3.0 kg MP steam per kg methionine, compares with
SRC-2 Ex. 5's 70-100 kg/h live steam for 34.8 kg/h methionine (2.0-2.9 kg/kg).

## D-007 Crystallisation, centrifuges, purge and evaporation (2026-12-10)
Decision: R-401 liberates all the methioninate with CO2 at 35 C and 300 kPa(a) (SRC-1 Ex. 7 at
25 C; 35 C taken so that cooling water serves, inside SRC-1's 20-35 C); a CO2 make-up holds 5 %
CO2 above the methioninate, vented (ASSUMED; in practice recompressed). F-401 sends 62.5 % of the
methionine to the cake, SRC-1 Ex. 7's share (the rest returns dissolved, as there), with about 9
wt% moisture after a wash of 1.37 kg per kg (SRC-2 Ex. 1); 0.22 % of the dissolved salts stay in
the cake (ASSUMED) for 0.41 wt% KHCO3 in the product (SRC-2 Ex. 1: 0.5 %). X401 purges 2 % of
the filtrate (SRC-2: 1-2 %); EV-401 (two effects, ASSUMED) evaporates 18 % of the remaining water
(1.06 kg per kg product; SRC-2 Ex. 1 evaporates 1.78 kg/kg in a batch run).
Check against SRC-5: the purge carries 9.4 wt% potassium (6-14), 1.1 wt% formate (1-1.7) and
6.9 wt% methionine (2-6, a little above: the model has no methionylmethionine, which SRC-5 puts at
4-8 wt%); the recycled liquor 10.8 wt% potassium (10-16). Neither the dipeptide nor its
hydrolysis in the loop is modelled (I-02). The purge's methionine (1.2 % of the product) and
potassium are not recovered; SRC-2 and SRC-5 describe recoveries (I-04).

## D-008 Drying (2026-12-10)
Decision: a steam-heated fluid-bed dryer evaporates the cake's water (and its trace of NH3) at a
dryer efficiency of 0.65 (ASSUMED); product cooled to 40 C. Dust in the exhaust is not
estimated.

## D-009 Tears and design specifications (2026-12-10)
Decision: two tears, S24 (NH3/CO2 liquor) and S51 (potassium liquor), and seven design
specifications (product rate, mercaptan, HCN, NH3, KOH, CO2 excess, wash) solved together by
`cheme process propagate --fill` (Broyden, 3 iterations, residual 1e-9 kg/h). Every flow and
composition but the given feed compositions is calculated by core.

## D-010 Overall balance (2026-12-10)
Result: 44 384 kg/h in and out (difference 0.25 kg/h); C, H, N, O, S and K close to 1e-5 relative.
Per kg product: acrolein 0.390 kg (stoichiometric 0.376: 95.9 % yield), methyl mercaptan 0.336
(95.7 %), HCN 0.184 (98.1 %), NH3 2.7 g, KOH lye 0.052 kg, CO2 0.033 kg, wash water 1.37 kg; purge
0.173 kg, condensate 1.06 kg, off-gas 0.011 kg, residue 0.011 kg, CO2 vent 0.015 kg.

## D-011 Utilities (2026-12-10)
Decision: cooling water 25/35 C, LP steam 450 kPa(a), MP steam 1500 kPa(a), electric drives;
ASSUMED levels. Per kg product: LP steam 0.96 kWh, MP steam 2.02 kWh (together 10.7 GJ/t),
cooling water 2.94 kWh removed, power 0.036 kWh.

## D-012 Energy model (2026-12-10)
Decision: no property package of core covers the potassium liquors, MMP or the hydantoin
(`cheme process energy`: not evaluable), so: (a) the four reactors' duties are core's conversion
duties from the reactions' heats and constant liquid heat capacities (thermo 0.6.1 at 298 K;
hydantoin and methioninate ASSUMED equal to methionine); (b) the mixer temperatures, the
interchanger and the duties of C-101, T-301, V-302, EV-401, DR-501 and the drives come from
`scripts/balance.py` on the same heat capacities (ADR 0027 contract; the library's
`check_balance_scripts.py` passes, 14 values). Heats of reaction: MMPF -65.7 MJ/kmol and ADIM
-110.65 MJ/kmol from gas-phase formation enthalpies (SRC-10); HYDF -60 MJ/kmol ASSUMED (the
cyanohydrin formation, -57.0 MJ/kmol from SRC-10's gas-phase values, rounded; the ring closure
counted as thermoneutral); SAP, FORM, KOHC and CRYS ASSUMED 0 (no open data read), so R-301 and
R-401 carry sensible heat only. The NH3 and CO2 desorption and absorption heats in T-301 and
V-302 are ASSUMED round figures (30 and 65 MJ/kmol, I-03). Evaporator steam economy 1.6 (two
effects at 0.8 per effect, as propylene-glycol-1 D-005 after the EU FDM BREF). Drives: pumps
from V dP at efficiency 0.65 times 1.25, solids handling 30 kWh/t (ASSUMED). Heat integration
beyond E-301 (e.g. the V-302 heat at 102 C, the evaporator vapour recompression) is not studied.
Accuracy not stated.

## D-013 Thermal screen (2026-12-10)
`cheme process reactor-hazards` (screening values only):
- R-101 (MMP): the fresh, undiluted feed taken to full conversion would rise 552 K (MMPF; 465 K
  for the dimerisation), MTSR 840 K against an MTT of 298.7 K, the mercaptan's boiling point at
  200 kPa(a). No TD24 known, so no criticality class. The reaction is strongly exothermic (SRC-3,
  and US 2,584,496 A as summarised in a search), so the design relies on dosing both feeds into
  a large circulating MMP medium with cooling (SRC-3, SRC-4): loss of circulation or cooling
  must stop both feeds; an acrolein excess risks polymerisation. To be studied with calorimetry
  and a HAZOP (I-05).
- R-201 (hydantoin): core cannot screen it (no ideal-gas data for MMP). By hand on the same
  heat capacities: 2.11 MW of reaction heat over 48.2 kW/K of feed gives a 44 K rise, MTSR about
  413 K from 369 K; the MTT under 1.6 MPa(a) is not known (the NH3/CO2 liquor's bubble point).
  The ASSUMED heat of reaction makes this a placeholder (I-03, I-05).
- R-301 and R-401: heats ASSUMED 0, not screened.

## D-014 Preliminary LCI (2026-12-10)
Decision: `lca/lca.yaml` with functional unit 1 kg methionine (product METP), design case,
gate-to-gate: every foreground exchange from the flowsheet, every background `missing:` in this
study. `lca/mappings.yaml` links, in the Atlas build, the ammonia to ammonia-1, the CO2 to the
shared carbon-dioxide-liquid entry (atlas: false: merchant liquid CO2, not the library's dense
captured CO2), the wash water to deionised water and both steams as heat
from steam; power, cooling water and the condensate link through their registry slugs. Gaps:
acrolein, methyl mercaptan, HCN (no library producer exports it, as for methyl-methacrylate-1),
the KOH lye (a 50 wt% solution; the shared entry counts 100 % KOH and is not scaled by hand), and
the treatments of the off-gas, residue and purge. The vent CO2 is fossil (merchant CO2 make-up,
ASSUMED). process.yaml keeps `lca.source: none`: the generated total holds only the vent CO2 and
is not a footprint. Cut off: MMP catalyst, defoamer (0.4 % of the product), CO2 compression.
Excluded emissions: fugitive leaks, storage, dryer dust. No construction inventory.

## D-015 MHA variant (2026-12-10, not modelled)
The methionine hydroxy analogue route shares the MMP step: MMP + HCN -> 2-hydroxy-4-(methylthio)
butanenitrile (-57.0 MJ/kmol, gas-phase values of SRC-10), hydrolysed with sulfuric acid (SRC-7:
0.6-1.5 mol per mol nitrile) to 2-hydroxy-4-(methylthio)butanoic acid; with ammonia
neutralisation the net is nitrile + 2 H2O + 0.5 H2SO4 -> MHA + 0.5 (NH4)2SO4, about 0.44 kg
ammonium sulfate per kg MHA, the stoichiometric salt co-product the hydantoin route avoids. It
needs its own flowsheet (acid hydrolysis, extraction or salt separation, the sulfate's fate) and
would be a separate process folder or a second case; not built here (I-07).

## ASSUMED values (summary)
1. Capacity 150 kt/a, 8000 h/a (D-002). 2. Feed purities (D-003). 3. MMP conversion 0.995,
selectivity 0.98, dimer lump (D-004). 4. MeSH ratio 1.002 (inside the sources). 5. V-101 split.
6. C-101 split and reflux 0.5. 7. NH3/MMP 3.0. 8. Saponification conversion 0.995. 9. KHCO3 lumping.
10. Formate fate. 11. K ratio 2.7. 12. T-301 splits. 13. V-302 CO2 split and 102 C. 14. E-301
approach 15 K. 15. Crystallisation at 35 C. 16. CO2 excess 5 %. 17. Cake water and salt shares.
18. Purge 2 % (top of the source range). 19. Evaporator share 18 % and two effects. 20. Dryer
split and efficiency 0.65. 21. Liquid heat capacities of the hydantoin and the methioninate.
22. HYDF heat -60 MJ/kmol. 23. SAP, FORM, KOHC, CRYS heats 0. 24. NH3/CO2 desorption heats.
25. Evaporator economy 1.6. 26. Pump and solids power. 27. Utility levels. 28. All temperatures
and pressures not named from SRC-1 (S1-S12, S24, S31B, S33-S35, S42, S44-S53). 29. Vent CO2
origin fossil. 30. Cutoff amounts (catalyst, defoamer, compression). 31. Service life 25 a.

## Open items
- I-01 Product specification and capacity: owner input (D-002).
- I-02 Methionylmethionine and other by-products of the loop (SRC-5: 4-8 wt% in the purge) and
  their hydrolysis; the purge share then follows from a by-product balance, not the 2 % taken.
- I-03 Heats of the hydantoin formation, the saponification, the CO2 liberation and the NH3/CO2
  desorption: calorimetric or open thermochemical data; they set R-201, R-301, R-401, T-301 and
  V-302 duties and the R-201 screen.
- I-04 Purge recovery (methionine and potassium, SRC-2, SRC-5) and its treatment route.
- I-05 Reaction-hazard study of R-101 (MMP) and R-201 (HCN, pressure): calorimetry, TD24, MTT,
  feed trips; HCN and mercaptan containment and detection (HAZOP at basic engineering).
- I-06 Fugitive emissions need P&ID component counts.
- I-07 MHA variant as its own process or case (D-015).
- I-08 Heat integration: the V-302 heat (35 MW at 102 C) and the evaporator (vapour
  recompression) are candidates; the steam figure (10.7 GJ/t) is without them.
- I-09 Library: acrolein and methyl mercaptan producers; a treatment entry for a sulfur-bearing
  vent and for a salt-rich organic liquor; a KOH solution counted by mass (D-014).
