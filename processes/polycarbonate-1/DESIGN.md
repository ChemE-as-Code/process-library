# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Bisphenol A polycarbonate (PC) by continuous interfacial phosgenation in dichloromethane, issue
ChemE-as-Code/process-library#669, a new continuous Tier 2 entry of the library (coverage rank
150). Concept stage: design basis, balanced BFD/PFD solved by core, duties, equipment list and a
preliminary gate-to-gate LCI. Out of scope here: P&IDs, layout, HAZOP, TEA, datasheets.

Starting point (2026-12-03): library main at 13392768 (after #667; core pin v1.13.0). Templates:
`pet-1` (a polymer per structural unit with chain ends counted, its review's lesson on DP) and
`polyethylene-1` (chain-growth case, core#410 comment), `vinyl-acetate-1` (structure and register),
`phosgene-1` and `bisphenol-a-1` (the producers linked). Requires cheme-as-code 1.13 (plant.yaml).

Before modelling, every `processes/*/process.yaml`, `lca/` and `lci/` was searched for
polycarbonate, diphenyl carbonate and dichloromethane: no library entry makes polycarbonate or
diphenyl carbonate, as product, co-product or intermediate, and no plant consumes polycarbonate
or maps it to a proxy (monoclonal-antibody-1 names it only inside the `missing:` text of its
single-use bags). Bisphenol A (bisphenol-a-1), phosgene (phosgene-1, a captive producer with no
captive consumer of this kind yet), caustic soda (chlor-alkali-1), phenol (acetone-1) and
hydrochloric acid (hydrogen-chloride-1) are made in the library.

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read
in this work. Values marked [derived] are our arithmetic on the source's numbers.

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | US 8 106 144 B2, Bayer MaterialScience (2012): Process for the preparation of polycarbonate, https://patents.google.com/patent/US8106144B2/en | description: NaOH as 10 to 55 wt% solution; triethylamine or ethylpiperidine as catalyst, 0.0001 to 0.1 mol per mol of bisphenol; dichloromethane or its mixtures with chlorobenzene; first stage below 40 degC at pH 11.0 to 12.0, second stage below 50 degC, 3 to 30 min; 5 to 60 wt% (20 to 45 preferred) polycarbonate in solution after the reaction; the wash liquid with 0.5 to 1.0 wt% HCl or H3PO4, washed at least twice, preferably five times; the stripped wastewater with 5 to 10 wt% NaCl and 0.3 to 1.5 wt% sodium carbonates (background), and elsewhere "typically" 6 to 10 wt% NaCl in the solutions of polycarbonate production, up to 10 wt% for the reaction wastewater, about 6 wt% with the wash water joined. Example 1a (its feeds also verbatim in US 6 613 868 B2, example 1): 24 000 kg/h of solution with 15 wt% bisphenol A and 2.1 mol NaOH per mol, 1848 kg/h phosgene in 20 400 kg/h of 50/50 dichloromethane/chlorobenzene, a pump loop at 36 degC circulating 260 m3/h, then 1050 kg/h of 32 % caustic and 134 kg/h p-tert-butylphenol, after 10 min 18 kg/h N-ethylpiperidine, phase separation, centrifugal washing, evaporation, degassing extruder; the wastewater after HCl and activated carbon 9.0 wt% NaCl and below 2 ppm bisphenol A and phenols | read (Google Patents text, 2026-12-03); patent, facts only | D-004 to D-007 |
| SRC-2 | US 6 613 868 B2, Bayer AG (2003): Process for producing polycarbonates, https://patents.google.com/patent/US6613868B2/en | claims and description: pump loop below 60 degC, then tubular reactors; phosgene 1.12/1 to 1.22/1 of the theoretical amount; untreated wastewater phenolics below 100 (preferably below 20) ppm; N-ethylpiperidine or triethylamine; pH 9 to 14. Examples 1 to 3 (15 wt% bisphenol A, 2.1 mol NaOH per mol, loop at 36 to 38 degC): bisphenol A and phenols in the separator's aqueous phase 10, 20 and 15 ppm; water in the organic phase 0.25, 0.21 and 0.19 %; phenolic OH in the granules 85, 70 and 80 ppm; relative solution viscosity 1.195 to 1.197 | read (Google Patents text, examples 1 to 4, 2026-12-03); patent, facts only | D-004 to D-006 |
| SRC-3 | US 9 828 464 B2, Bayer/Covestro: Process for producing polycarbonate, https://patents.google.com/patent/US9828464B2/en | description: 10 to 20 wt% polycarbonate in the organic phase after the reaction; washed to below 100 ppb sodium; flash pre-evaporation to about 65 % polycarbonate; products below 0.5 ppm dichloromethane (the detection limit); example 1: a downpipe evaporator heated at 330 degC | read (Google Patents text, 2026-12-03); patent, facts only | D-006, D-007 |
| SRC-4 | US 5 043 203 A, General Electric (1991), https://patents.google.com/patent/US5043203A/en | 15 to 50 degC; 0.05 to 2 mol tertiary amine per 100 mol bisphenol, pH 9 to 12; example 1: 4.5 mol% phenol, triethylamine to 0.5 mol% of the bisphenol A, Mw 21 800 to 23 000 | read (Google Patents text, 2026-12-03); patent, facts only | D-004, D-005 |
| SRC-5 | US 4 722 995 A, General Electric, https://patents.google.com/patent/US4722995A/en | the heat of phosgene hydrolysis by excess aqueous NaOH, about -104 kcal per mol COCl2, higher than that of the phosgene's reaction with the hydroxy compounds | read (the sentence, 2026-12-03); patent, facts only | reactions, D-008 |
| SRC-6 | Mooij, A. and Muller, J. (2021) Decarbonisation options for the Dutch polycarbonate industry, PBL/TNO MIDDEN report, PBL publication 4580, https://publications.tno.nl/publication/34638351/9BGZWk/mooij-2021-decarbonisation.pdf | section 2.2.4 (pp. 19 to 22): one Dutch site's interfacial process at 20 to 40 degC; dichloromethane and water mixed 5:1; a tertiary amine at 0.1 to 3 wt%; pH 10 to 12; 15 mol% excess phosgene, the rest hydrolysed to sodium carbonate; monofunctional phenols as chain stoppers; centrifugal separation; the brine steam-stripped of dichloromethane, filtered, treated with activated carbon and raised from 22 to 23 wt% to 26 wt% NaCl for the chlorine plant; dilute HCl and demineralised water washes; concentration in heat exchangers, steam precipitation at 7 to 15 bar and 150 to 260 degC to a wet powder, dried below 1 wt% water. Table 6: 5.45 to 6.65 GJ steam, 0.33 to 0.40 GJ electricity, 1.25 to 1.40 GJ heat losses per t of powder | read (pp. 1 to 22 of the PDF's text, 2026-12-03); public report, facts only | D-001, D-004, D-006, D-008, benchmarks |
| SRC-7 | Plastics Europe (2019) Eco-profiles and EPDs of the European Plastics Manufacturers: Polycarbonate (PC), thinkstep, https://web.archive.org/web/2023/https://legacy.plasticseurope.org/application/files/5515/5180/2405/Polycarbonate_March_2019.zip | p. 8: both routes in use, the interfacial at 20 to 40 degC; five plants of three producers, 100 % of EU production, reference year 2016; p. 3: GWP 3.40 kg CO2 eq per kg cradle to gate; Table 2 (p. 14): process water 2.45 kg (2.18 deionised), cooling water 146.52 kg, steam water 3.50 kg per kg; Table 3: 4.32 kg to wastewater treatment; Table 4: bisphenol A about 61 % of the GWP; the LCI sheet: dichloromethane to air 3.30E-06 kg per kg, cradle to gate | read (the report's text and the LCI spreadsheet's row, via a web archive copy, 2026-12-03); industry report, facts only | D-001, D-007, D-010, benchmarks |
| SRC-8 | Gaur, U., Lau, S.-F. and Wunderlich, B. (1983) J. Phys. Chem. Ref. Data 12, 91, doi:10.1063/1.555679, https://srd.nist.gov/jpcrdreprint/1.555679.pdf | polycarbonate: glass transition 418 K; amorphous density 1.196 g/cm3; equilibrium melting 568 K; the melt's heat capacity from 418 to 560 K, Cp = 0.579 T + 237.08 J/(mol K) per repeat unit (eq. 2); the glass's heat capacity from 120 to 418 K (eq. 1) | read (pp. 93 to 94, 2026-12-03); NIST reprint, facts only | scripts/balance.py, D-008 |
| SRC-9 | The `chemicals` 1.5.2 and `thermo` 0.6.1 packages (core's environment, C. Bell, MIT) | formation enthalpies (bisphenol A, diphenyl carbonate and phenol solids CRC/WEBBOOK; phosgene gas ATCT_G; water liquid ATCT_L); liquid, solid and ideal-gas heat capacities; heats of vaporization and vapour pressures of dichloromethane, water and phosgene; steam saturation (IAPWS-95) | open-source packages queried 2026-12-03; single values with their method (library ADR 0037) | materials, reactions, scripts/balance.py |
| SRC-10 | NBS tables of chemical thermodynamic properties (Wagman et al. 1982), as kraft-pulp-1 and sodium-nitrite-1 cite them; Wikipedia, Standard enthalpy of formation (accessed 2026-12-03) | aqueous NaOH, NaCl, Na2CO3, NaHCO3 and HCl at infinite dilution; Wikipedia lists NaOH(aq) -469.15 and NaCl(aq) -407.27 kJ/mol | the NBS values as used by the library's entries; Wikipedia read (fetch summary) | reactions |
| SRC-11 | Wikipedia, Polycarbonate and Dichloromethane (accessed 2026-12-03) | PC: about one billion kg produced annually (no year), made mainly from bisphenol A and phosgene, density 1.20 to 1.22 g/cm3, Tg 147 degC, heat capacity 1.2 to 1.3 kJ/(kg K). DCM: solubility in water 17.5 g/L at 25 degC, 15.8 g/L at 30 degC; no flash point, flammable vapour-air mixtures above about 100 degC, explosive limits 13 to 23 %; NIOSH PEL 25 ppm, IDLH 2300 ppm, carcinogen designation; partly metabolised to carbon monoxide; GHS H315, H319, H336, H351 | read (fetch summaries); CC BY-SA text, facts only | materials, D-002, D-006, D-009, coverage |
| SRC-12 | processes/bisphenol-a-1, phosgene-1, chlor-alkali-1, acetone-1, hydrogen-chloride-1, demineralised-water-1, asu-1, pet-1, polyethylene-1 (this library) | the producers linked and their product states (bisphenol A 99.96 wt% melt to flaking; liquid phosgene at 253 K, 340 kPa(a), 35 ppm Cl2; caustic soda 50 wt%; phenol; hydrochloric acid 33 wt%); the polymer rule and its chain-end bookkeeping | library, internal | D-003, D-004, D-005, D-010 |
| SRC-13 | Fukuoka, S. et al. (2003) Green Chem. 5, 497 (Asahi phosgene-free process); Ullmann's Encyclopedia, Polycarbonates; Kirk-Othmer | - | not read (paywalled or licensed); named for the rejected route only | D-001 |

## D-001 Route and boundary (2026-12-03)

Decided: bisphenol A polycarbonate by **continuous interfacial phosgenation**: bisphenol A
dissolved as its sodium salt in caustic soda, phosgenated in dichloromethane in a pump loop and
tubular reactor with phenol as the chain terminator, coupled with triethylamine in residence
reactors; phase separation, an acid wash and water washes in centrifugal separators;
pre-evaporation, a strand evaporator and a devolatilising extruder; strand pelletising; solvent
recovery and recycle; the brine neutralised and steam-stripped of solvent. The boundary runs
from the bisphenol A, phosgene, caustic, phenol, solvent, acid and water deliveries to the pellet
silos; the steam, heat-transfer medium, cooling water, nitrogen and wastewater treatment are
utilities from outside; the phosgene unit's caustic scrubber takes the reactors' vents
(phosgene-1).

Why: the interfacial process is the main industrial route (SRC-11: the main material from
bisphenol A and phosgene; SRC-6: the Dutch plant; SRC-7: one of the two routes of the European
plants, no split given), it has the most detailed open sources (the Bayer/Covestro continuous
patents SRC-1 to SRC-3 with plant-scale examples), and every one of its main feeds has a library
producer: bisphenol-a-1 (its DESIGN.md named polycarbonate as the consumer it waited for),
phosgene-1 (made for a captive consumer), chlor-alkali-1, acetone-1 and hydrogen-chloride-1.

Rejected and recorded:
- **Melt transesterification of bisphenol A with diphenyl carbonate** (SRC-7 p. 8; the
  phosgene-free Asahi process makes the diphenyl carbonate from ethylene carbonate and dimethyl
  carbonate, SRC-13): no dichloromethane, no brine and no phosgene in the polymer plant, phenol
  recycled to the carbonate plant. Rejected for this entry because no library process makes
  diphenyl carbonate, dimethyl carbonate or ethylene carbonate: the melt plant's main feed
  (about 0.84 kg/kg) would be an unlinked gap, or the entry would have to carry three more
  reaction sections (ethylene carbonate, dimethyl carbonate by reactive distillation, diphenyl
  carbonate) without an open plant-scale source read here. A candidate for a second entry
  (`polycarbonate-2`) once an ethylene oxide producer and a carbonate chain exist; the
  coverage row lists it as the `melt-transesterification` variant, not covered.
- **Steam precipitation to powder** (SRC-6, the Dutch plant): a powder needs separate
  compounding to pellets, and the source gives 5.45 to 6.65 GJ/t of steam for it; evaporation
  with a devolatilising extruder (SRC-1, SRC-3) gives pellets in one line.
- **A dichloromethane/chlorobenzene mixture** (SRC-1, SRC-2, 50/50): a second solvent with its own
  recovery and residues (SRC-3's chlorobenzene limits); dichloromethane alone, as SRC-4 and the
  Dutch plant (SRC-6) use it.
- **p-tert-Butylphenol as the chain terminator** (SRC-1): no library producer; phenol (SRC-4)
  links acetone-1.
- **N-Ethylpiperidine as the catalyst** (SRC-1): triethylamine is named by SRC-1 too and used by
  SRC-4; either is a consumable gap.
- **Recycling the brine to the chlor-alkali electrolysis** (SRC-1, SRC-6: the industrial practice
  at integrated sites): it needs a purification and concentration step (SRC-1: only about 13 % of
  the NaCl can be recycled at 10 wt% without concentration) and would change chlor-alkali-1's
  salt feed; outside this concept's boundary, the brine goes to treatment (D-006, D-010).
- **A concentrated slurry process** with a brine of about 22 wt% NaCl (SRC-6's plant): no open
  plant-scale example of its feeds was read; the 15 wt% solution of SRC-1/SRC-2 is.

## D-002 Capacity, product and operating hours (2026-12-03)

100 kt/a of pellets in 8000 h (12.5 t/h), ASSUMED: one line of the order of the plants in the
sources (SRC-1's example 1a makes about 4 t/h [derived]; SRC-6's site 239 kt/a of powder).
Product: bisphenol A homopolycarbonate pellets end-capped with phenyl carbonate, about 43
bisphenol A units per chain (Mn about 11 200 g/mol, every chain end counted, D-005), 80 ppm
phenolic OH, 0.5 ppm dichloromethane, no additives: a general-purpose moulding grade (SRC-4
reports Mw 21 800 to 23 000 with the same 4.5 mol% phenol; Mw/Mn about 2 for that). Bisphenol A
needs 0.881 t/t.

## D-003 Feeds (2026-12-03)

- **Bisphenol A** as pure flakes at 298 K (bisphenol-a-1 makes a 99.96 wt% melt to flaking).
- **Phosgene** liquid, pure, at 253 K (phosgene-1's product state; its 35 ppm chlorine is
  neglected), 1.15 mol per mol of bisphenol A (D-004).
- **Caustic soda 50 wt%** (chlor-alkali-1) in two streams: 2.1 mol NaOH per mol to the dissolver,
  and the reactors' caustic (D-004).
- **Phenol** molten at 333 K (acetone-1), 4.5 mol% of the bisphenol A.
- **Dichloromethane** make-up for the modelled losses (D-007): 13 g/t, no library producer.
- **Hydrochloric acid 33 wt%** (hydrogen-chloride-1) and **demineralised water**
  (demineralised-water-1) for the dissolver, the washes and the water bath, at fixed ratios.
- **Triethylamine** (catalyst) and **nitrogen** (blanketing) are consumables of `lca/lca.yaml`,
  outside the material balance (D-005, D-010).

## D-004 Dissolution, feed ratios and caustic (2026-12-03)

- **Dissolver** M101: bisphenol A at 15 wt% in water with 2.1 mol NaOH per mol (SRC-1 example 1a,
  SRC-2 examples 1 to 4; EP 2 096 131 A1 gives 10 to 20 wt% and 1.0 to 3.0 mol/mol), under
  nitrogen. The dissolved disodium bisphenolate is written as bisphenol A with its caustic (no
  component for the salt); the heat of dissolving and neutralising it is therefore counted in
  R101's reaction heat, not in the dissolver (reactions.yaml header), and the solution is taken at
  298 K.
- **Phosgene** 1.15 mol per mol of bisphenol A (SRC-6: 15 mol% excess; SRC-2: 1.12 to 1.22 of the
  theoretical, which counts the chain terminator too: 1.15 / 1.0225 = 1.125 of it here,
  [derived]; SRC-1 example 1a: 1.185 [derived]).
- **Phenol** 4.5 mol% of the bisphenol A (SRC-4 example 1).
- **Caustic in the reactors** S7: solved by the spec `caustic` for 0.03 wt% free NaOH in the
  separated brine (pH about 12, ASSUMED inside SRC-6's pH 10 to 12 and SRC-2's 9 to 14). With the
  dissolver's 2.1 mol it comes to 2.57 mol NaOH per mol of bisphenol A: 2 for the polymer, 0.51
  for the hydrolysis of the excess phosgene, 0.045 for the end groups, 0.012 left (SRC-1 example 1a:
  2.82 mol/mol with 1.185 mol phosgene [derived]).
- **Solvent**: the make-up S8 is solved by the spec `solvent` for 15.0 wt% polymer in the organic
  phase (ASSUMED inside SRC-3's 10 to 20 wt%; SRC-1 example 1a about 16 % [derived]), the recovered
  solvent (tear S9) counting. The aqueous and organic phases come to about 1:1 by volume, as in
  SRC-1's example; SRC-6's dichloromethane to water of 5:1 is a different (slurry) recipe.

## D-005 The polymer, the degree of polymerisation and the conversions (2026-12-03)

**Representation** (materials.yaml, reactions.yaml). Core has no polymer component (L-1). The
chain is written as n repeat units C16H14O3 (PCU, the registry's formula) plus one end
pseudo-component per chain:
- **PCE** (formula C13H10O3, that of diphenyl carbonate): a chain with phenyl carbonate at both
  ends, PhO-CO-[O-Ar-O-CO]n-OPh, made from two phenol, one phosgene and two NaOH;
- **PHOE** (formula C6H6O, that of phenol): a chain with one phenyl carbonate end and one
  phenolic hydroxyl end, HO-Ar-O-CO-[...]-OPh, the phenol built in without an extra phosgene.

**Every chain end is counted** (the lesson of pet-1's review): chains = PCE + PHOE; phenyl ends =
2 PCE + PHOE; hydroxyl ends = PHOE; DP = PCU / (PCE + PHOE) bisphenol A units per chain and Mn =
polymer mass / (PCE + PHOE). Chains with two hydroxyl ends and remaining chloroformate ends are
taken as absent (ASSUMED: the caustic hydrolyses the chloroformate ends in R102; with 4.5 mol%
phenol the ends are 97 % phenyl). The element balance closes exactly with these formulas.

**Reactions and conversions** (ASSUMED; each step's `conversion:` in flowsheet.yaml):
- R101, the pump loop and tubular reactor lumped (309 K, SRC-1/SRC-2's 36 to 38 degC): PCU
  converts 99.995 % of the bisphenol A (about 8 ppm left in the brine), PCE and PHOE together
  99.7 % of the phenol (about 9 ppm left), so that the brine carries about 17 ppm bisphenol A and
  phenol, inside SRC-2's 10 to 20 ppm (examples 1 to 3). PHOE takes 2.709 % of the phenol, set by
  hand for **80 ppm phenolic OH** (4.7 mmol/kg) in the pellets, SRC-2's example 3 (70 to 85 ppm
  in its examples).
- R102, the catalysed residence reactors (SRC-1: 3 to 30 min after the catalyst): HYD hydrolyses
  all phosgene left (11.2 % of the phosgene fed, 0.128 mol per mol of bisphenol A) to carbonate
  and chloride. The real process
  hydrolyses most excess phosgene already in the loop; the two steps split the bookkeeping, not
  the equipment (L-4).
- The result, printed by `scripts/balance.py`: **DP 43.4** bisphenol A units per chain, **Mn
  11 240 g/mol**, 173 mmol/kg phenyl carbonate ends, 4.7 mmol/kg hydroxyl ends. With SRC-4's
  Mw 21 800 to 23 000 at the same phenol, Mw/Mn is about 2, the most probable distribution of a
  step-growth polymer (our reading). The chain length is set by the chain terminator's ratio,
  not by a conversion: core cannot take a target Mn and vary the phenol feed (L-1).
- Catalyst: triethylamine 0.5 mol% of the bisphenol A (SRC-4 example 1; SRC-1: 0.0001 to 0.1 mol
  per mol; SRC-6: 0.1 to 3 wt%), 1.95 kg/t, a consumable lost to the acid wash water (ASSUMED,
  not recovered).

Heats: the repeat unit's formation enthalpy is taken as that of bisphenol A plus diphenyl
carbonate less two phenol (the transesterification thermoneutral, ASSUMED); with phosgene as the
liquid and the aqueous species at infinite dilution (SRC-10) the polymer reaction gives
-274.4 kJ/mol (1.08 MJ per kg of polymer) and the phosgene hydrolysis -420.3 kJ/mol of liquid
phosgene (-444 kJ/mol as the gas, against SRC-5's about -435). No open value of the interfacial
polycarbonate reaction's heat was read; SRC-5 says it is lower than the hydrolysis', which holds.

## D-006 Phase separation, washes and brine (2026-12-03)

- **Phase separator** V101: the organic phase keeps 0.25 wt% water with its salts (SRC-2 examples:
  0.19 to 0.26 %); the unreacted bisphenol A and phenol go with the brine as phenolates; the brine
  keeps 1.0 wt% dichloromethane (SRC-11: 17.5 g/L in water at 25 degC, 15.8 at 30 degC; less in
  brine, ASSUMED). The brine has **9.4 wt% NaCl and 0.95 wt% Na2CO3**, inside SRC-1's 5 to 10 (and its
  "typically" 6 to 10) and 0.3 to 1.5 wt% and next to its example's 9.0 wt% NaCl.
- **Acid wash** M201/R201/V201: about 10 % of the organic phase as wash liquid with 0.6 wt% HCl
  (SRC-1: 0.5 to 1.0 wt%; the 10 % ASSUMED), from 33 wt% acid and demineralised water; the
  entrained caustic and carbonate are neutralised (NEU1, NEU2, the CO2 to the vent through the
  stripper); the organic phase again keeps 0.25 wt% water; the acid wash water 1.3 wt%
  dichloromethane.
- **Water washes** V202: four centrifugal separators in counter-current lumped, demineralised water
  about 15 % of the organic phase (ASSUMED; SRC-1: at least twice, preferably five times); no salt
  left in the solution (SRC-3: below 100 ppb sodium), 0.25 wt% water.
- **Brine tank** M401/R401: the brine, the acid wash water, the wash water and the decanter water
  mixed (309 K by the script); the wash acid neutralises the brine's free caustic (NEU1) and is
  buffered by its carbonate to hydrogen carbonate (NEU3, no CO2 released; core applies NEU1 and
  NEU3 to the inlet at once, so NEU3's 0.60 of the inlet acid is set by hand to what NEU1 leaves,
  about 1 % of the acid left: L-4).
- **Steam stripper** C401: dichloromethane stripped to about 1 ppm (ASSUMED; SRC-1 and SRC-6
  steam-strip the brine), 1.5 % of the water boiled up overhead (ASSUMED), the overhead to the
  solvent condensers (tear S40). The stripped brine, **7.14 t/t with 7.4 wt% NaCl, 0.64 wt%
  Na2CO3, 0.08 wt% NaHCO3 and about 17 ppm bisphenol A and phenol**, goes to wastewater treatment
  (biological treatment and a saline outfall, outside the boundary). SRC-1 also passes it through
  activated carbon (below 2 ppm phenolics) before electrolysis; not modelled here (no recycling).
- **Water**: the dissolver alone takes 4.35 t of demineralised water per t, the washes 1.65 t and
  the water bath 0.05 t, 6.05 t/t in all, with no reuse of wash water and no brine recycle; SRC-7's
  European average is 2.45 kg/kg of process water (both routes, the melt plants needing little;
  a benchmark explained in benchmarks/polymers.yaml).

## D-007 Isolation and solvent recovery (2026-12-03)

- **Pre-evaporator** E301 (E-301): the washed solution heated on LP steam and flashed to about
  65 wt% polymer (SRC-3) at 383 K and 150 kPa(a) (ASSUMED: the solvent then condenses at about
  325 K on cooling water, thermo 0.6.1); the water evaporates with the solvent.
- **Strand evaporator** E302 (E-302) on heat-transfer medium to 553 K at 120 kPa(a), about 0.5 wt%
  solvent left (ASSUMED; SRC-3's downpipe evaporator is heated at 330 degC).
- **Devolatilising extruder** X301 (X-301): 573 K at the die, vacuum vents at about 1 kPa(a),
  0.5 ppm dichloromethane left (SRC-3: below 0.5 ppm, the detection limit). Its drive 0.10 kWh/kg
  (ASSUMED, no open figure read): the part not needed to heat the melt and evaporate the last
  solvent leaves through the barrel cooling (1.09 MW, booked with the pelletiser's cooling Q6).
- **Pelletiser** P301 (P-301): strands cooled in a water bath, cut, dried and cooled to 323 K; the
  bath's make-up (50 kg/t, ASSUMED) leaves as blowdown.
- **Solvent condensers, decanter and vent recovery** V301 (E-303, V-301, A-301): the vapours of
  E301, E302, X301 (through its vacuum pumps) and the stripper condensed at 308 K, decanted; the
  solvent (71.4 t/h) back to the reactor feed (tear S9), the water phase with 1.5 wt%
  dichloromethane to the brine tank; the vent through a refrigerated condenser and steam-
  regenerated activated carbon adsorbers. **The vent's 3.4 g dichloromethane per t of pellets is
  SRC-7's aggregated cradle-to-gate figure (3.30E-06 kg/kg) taken as this plant's vent,
  ASSUMED**: an industry average that includes the melt plants; no open per-plant figure was read.
- **Solvent make-up**: the losses the flowsheet carries (vent 3.4 g/t, stripped brine about
  7 g/t, pellets 0.5 g/t) come to 11 g/t; the solved make-up is 12.8 g/t, the difference
  (0.02 kg/h) inside the six-digit rounding of the 71 t/h recycle the flowsheet stores. Fugitive losses, tank breathing, start-up, cleaning and
  the spent carbon are not estimated (dataset `system_boundary.excluded`, and the `fugitive-losses`
  emission exclusion and the `brine-tank-breathing` one for the brine tank T-401). The real make-up is larger by one or more
  orders of magnitude: plausibly 0.1 to several kg per t of pellets, ASSUMED order of magnitude (no
  open figure was read), against the 0.013 kg/t counted.

## D-008 Heat and power: every energy flow (2026-12-03)

Cooling water at 298/303 K (a 5 K rise so that the reactors at 309 K keep a 6 K approach,
ASSUMED), LP steam at 600 kPa(a) (432 K), heat-transfer medium at 603/583 K from a natural-gas
heater for the strand evaporator. Core writes the reactors' conversion-step duties on the liquid
basis (ADR 0059): R101's Q1 includes the loop pump's and agitators' power P2 that ends in the
emulsion. `scripts/balance.py` gives the rest on materials.yaml's constant heat capacities, thermo
0.6.1's heats of vaporization and ideal-gas heat capacities (a vapour as the liquid to its normal
boiling point, the latent heat there, the gas above it) and, for the polymer above 383 K, the
glass at a mean 1.40 kJ/(kg K) to Tg = 418 K (ASSUMED; SRC-8's glass curve rises from about 1.2 at
298 K to about 1.7 at Tg, our evaluation) and SRC-8's melt curve above. The reactor feed (299.5 K)
and the brine tank (308.9 K) are adiabatic mixtures (L-6).

| stream | kW | MJ/t PC | what |
|---|---|---|---|
| Q1 | 3128.3 | 901 | pump loop and tubular reactor: reaction heat with the loop pump, feed heated to 309 K (core, cooling water) |
| Q2 | 721.2 | 208 | residence reactors: phosgene hydrolysis (core, cooling water) |
| Q3 | 7363.8 | 2121 | pre-evaporator (script, LP steam) |
| Q4 | 1972.2 | 568 | strand evaporator (script, HTM) |
| Q5 | 8871.4 | 2555 | solvent condensers (script, cooling water) |
| Q6 | 2643.4 | 761 | pelletiser and extruder barrel cooling (script, cooling water) |
| Q7 | 1950.1 | 562 | brine stripper reboiler, with a feed/bottoms exchanger at 10 K approach (script, LP steam) |
| Q8 | 567.7 | 163 | stripped brine cooler (script, cooling water) |
| P1 | 59.7 | 17 | dissolver agitator, solution pump |
| P2 | 271.3 | 78 | loop circulation (65 m3/h per t/h of polymer as SRC-1 [derived], 300 kPa), agitators, feed pumps |
| P3 | 527.6 | 152 | wash centrifuges (1.5 kWh/m3, five passes, ASSUMED) |
| P4 | 1250.0 | 360 | devolatilising extruder (0.10 kWh/kg, ASSUMED) |
| P5 | 212.5 | 61 | pelletiser, dryer, conveying |
| P6 | 186.2 | 54 | vacuum pumps, vent refrigeration, pumps |

Totals per t of pellets: LP steam 2682 MJ (745 kWh), HTM 568 MJ (158 kWh), electricity
200.6 kWh, cooling water 4588 MJ (1274 kWh).

**The gap to published figures, and what it is.** SRC-6 gives 5.45 to 6.65 GJ steam and 0.33 to
0.40 GJ electricity per t of powder for the Dutch plant, with 1.25 to 1.40 GJ/t of heat losses.
The flowsheet's 3.25 GJ/t of heat is about 60 % of the bottom of that range: the source's plant
isolates by steam precipitation and drying (steam-intensive by its own account), this one by
evaporation and an extruder that runs on electricity; and here the heat is the process duties
absorbed, without the steam and HTM systems' losses. No heat integration is counted either way:
the pre-evaporator's vapour could heat the stripper or a multiple-effect cascade would cut Q3. The
electricity, 201 kWh/t, is about twice SRC-6's 92 to 111 kWh/t; 100 kWh/t of it is the extruder,
which the powder plant does not have. The site utilities' power (refrigeration beyond the vent
condenser, compressed air, HTM pumps, buildings) is not counted. `lca/lca.yaml` states these in
the dataset's `system_boundary.excluded` and in notes on `feed:LPS` and `feed:POWER`.

## D-009 Hazards and operability (2026-12-03)

- **Phosgene** (fatal if inhaled at low concentrations, delayed pulmonary oedema): liquid phosgene
  arrives by a short line from phosgene-1 without storage (SRC-6: no phosgene is stored). The
  reactor loop, the tubular and residence reactors and every phosgene-wetted line sit in a
  contained, monitored enclosure with gas detection and extract air to the phosgene unit's
  caustic scrubber; secondary containment of the phosgene line; an ammonia or steam curtain is
  an option to assess. Excess caustic destroys dissolved phosgene in R102 (complete by design,
  D-005); the organic phase must be phosgene-free before it leaves the enclosure (an analyser).
- **Reaction hazards (core screening, `cheme process reactor-hazards`).** R101: dT_ad 40.1 K for
  the whole feed's reaction at accumulation 1, MTSR 339.6 K above the MTT of 322.5 K, the boiling
  point of phosgene at 400 kPa(a) (Clausius-Clapeyron with thermo's heat of vaporization):
  `reactor-hazard-mtsr` warns that a cooling failure with the feeds running takes the loop beyond
  phosgene's boiling point, releasing phosgene into the vapour space. Safeguards to design: trip
  the phosgene feed on loss of cooling or circulation (the reaction is feed-controlled and stops
  within the residence time), pressure relief of the loop to the scrubber, not to atmosphere.
  Dichloromethane boils at 358 K at 400 kPa(a), above the MTSR. R102: dT_ad 7.8 K, MTSR 316.9 K
  just below phosgene's MTT of 317.9 K at 350 kPa(a). TD24 and decomposition data are open inputs.
- **Dichloromethane**: no flash point, but flammable vapour-air mixtures above about 100 degC
  (13 to 23 %, SRC-11): the evaporators, the strand evaporator and the extruder vents run above
  that, so they are kept free of air (nitrogen, leak-tight vacuum); suspected carcinogen (H351),
  narcotic (H336), metabolised partly to carbon monoxide; PEL 25 ppm, IDLH 2300 ppm (SRC-11).
  Closed handling, vent recovery, monitoring of the work areas and of the wastewater.
- **Phenol** (toxic by skin contact and inhalation, corrosive, rapidly absorbed through skin):
  molten at 333 K in a heated, closed line; spills on skin need immediate decontamination;
  phenolics in the brine monitored (about 17 ppm here).
- **Caustic soda 50 wt% and hydrochloric acid 33 wt%**: corrosive; the dissolver's neutralisation
  heat. The acid must not meet the hypochlorite of a chlor-alkali brine (chlorine).
- **Bisphenol A** dust at the flake intake (dust explosion, reproductive toxicant); the
  bisphenolate solution under nitrogen.
- **Hot melt and heat-transfer medium**: the melt at 553 to 573 K and the HTM at 603 K above its
  flash point: leak fires; burns at the strand die.
- **Nitrogen**: asphyxiation in blanketed vessels and the silos.

## D-010 Preliminary gate-to-gate LCI (2026-12-03)

`cheme assess lca --write` from the flowsheet, one product (no allocation).
- **Linked** (lca/mappings.yaml): bisphenol A to bisphenol-a-1 (`product:BPAP`, kg for kg),
  phosgene to phosgene-1 (`product:PHOSGENE`, its captive consumer), caustic soda to
  chlor-alkali-1 (`product:NAOH`, per kg of 50 wt% solution as the exchange counts it), phenol to
  acetone-1 (`product:PHENOL`), hydrochloric acid to hydrogen-chloride-1 (`product:HCLACID`, per kg
  of 33 wt% acid), demineralised water to demineralised-water-1, the nitrogen consumable to asu-1
  (`product:GANP`); LP steam as steam heat, the HTM heat as heat from natural gas (kWh absorbed, as
  pet-1 counts it); electricity, cooling water and wastewater through the shared vocabulary.
- **Gaps:** dichloromethane (no library producer: chloromethane-1 makes methyl chloride only; no
  shared entry) and triethylamine (no producer, no shared entry); the template components of the
  vent declared not a flow. Dichloromethane to air has an identity but no factor in the packaged
  method (core reports it outside the method).
- **Wastewater:** 7.19 kg/kg with 0.53 kg NaCl, linked to the shared generic treatment per kg,
  which does not reflect the salt load (as mdi-1's brine); the `missing:` text names a saline
  treatment or the brine's recycling to electrolysis.
- **Emissions to air:** 3.4 mg dichloromethane per kg (D-007), 0.074 g fossil CO2 from the
  carbonate decomposed in the acid wash (the phosgene's carbon from natural gas). The combustion of
  the steam's and the HTM heater's natural gas belongs to the linked background heat.
- **Stated in the dataset** (`system_boundary.excluded`): the missing heat integration and heat
  losses (with SRC-6's numbers), the site utilities' power, the solvent losses beyond the
  modelled ones, the once-through water and brine, additives, compounding and polymer waste.
- **Not counted:** the vent adsorbers' activated carbon (cut off with its amount, 20 g/t ASSUMED),
  the HTM make-up, fugitives (no P&ID), polymer waste and off-grade.

No other library plant consumes polycarbonate or maps it to a proxy, so no consumer is relinked.
bisphenol-a-1's DESIGN.md and README.md, which said no library process consumed bisphenol A,
are updated in this change.

## Method and dependency table

| result | method | depends on |
|---|---|---|
| feeds, recycles, every stream | core propagate: 3 specs, 2 tears, 4 conversion steps, 9 component separators | D-003 to D-007 |
| degree of polymerisation, Mn, end groups | the conversions of D-005, checked by scripts/balance.py | D-005 |
| reactor duties Q1, Q2 | core conversion-step duty | reactions' heats, materials' cp, S10 temperature and P2 (script) |
| evaporators, condensers, stripper, pelletiser, drives | scripts/balance.py | propagated flows, thermo 0.6.1, SRC-8, ASSUMED powers |

## Core features used (core 1.13.0)

- Design specifications on a feed flow with linked feeds (`with:`) and on component mass fractions
  (ADR 0070), solved with two tears (ADR 0060).
- Conversion steps with several reactions and per-step conversions; conversion-step duties
  written on energy streams (ADR 0059) with a work stream into the content; two adiabatic steps
  in `process/simulation.yaml`.
- Component separators (`recovery:`) with several inlets; `cheme process reactor-hazards`,
  `cheme process build`, `cheme assess lca --write`.

## Core limits hit (each a candidate core issue)

- **L-1: no polymer representation.** No component carries a chain length: the end
  pseudo-components PCE and PHOE stand for the chains, DP and Mn are printed by the script, and
  the chain length is set by the chain terminator's ratio, which no specification can target
  (a target Mn varying the phenol feed would be the natural spec; the hydroxyl-end share is a hand
  conversion). Existing **core#410** (commented with this interfacial, chain-stopper case).
- **L-2: no property package** for the polymer solution, the brine with its salts or the melt:
  constant heat capacities, solids' values for the dissolved salts, no heats of solution or
  dilution; the separations are ASSUMED splits.
- **L-3: no solid phase, one constant heat capacity per component.** The flakes and pellets are
  written as liquid; the polymer's 1.25 kJ/(kg K) in solution and its glass/melt curve cannot both
  be in materials.yaml, so the hot steps are in the script.
- **L-4: the reactions of a conversion step act on its inlet at once.** A reaction that should
  take what another leaves (the excess phosgene after the polymer reaction; the acid after the
  caustic is neutralised) needs a second step (R102) or a hand fraction (NEU3) that is only right
  for the converged flows. Core issue core#425 (sequential reactions in a conversion step, open).
- **L-5: no column or evaporator model.** The stripper and the evaporators are component splits;
  their duties come from the script, and the pre-evaporator's split is set by hand for 65 wt%
  polymer (a spec varying a recovery would set it). Existing core#400 and core#401 (commented).
- **L-6: adiabatic mixer temperatures** (the reactor feed, the brine tank) from the script.
  Existing core#399 (commented).

## Open inputs

- The heat of the interfacial reaction; plant data for the conversions, the end groups and the
  molar mass distribution (L-1).
- Phase equilibria of dichloromethane over the brine and the polymer solution (L-2); the solvent's
  real losses and make-up; the vent's composition.
- The extruder's specific energy and the centrifuges' power; the steam and HTM systems' losses.
- A dichloromethane and a triethylamine producer, and a diphenyl carbonate chain for the melt
  route, in the library.
