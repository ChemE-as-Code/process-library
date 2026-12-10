# Design decisions: thiamine-1

Thiamine chloride hydrochloride (vitamin B1, CAS 67-03-8) by the Grewe diamine route, a continuous concept plant of
2000 t/a (issue [#1408](https://github.com/ChemE-as-Code/process-library/issues/1408)). Every value the files carry is
given with its source or marked ASSUMED; the numbers live in the YAML files and in `scripts/thiamine_balance.py`
(the `P` and `RXN` tables), this file keeps the decisions and the reasons. Maturity `concept`, validation `unreviewed`.
Built with core main commit 2513faf (the 1.14.0 line with the features merged on 9 December 2026).

## Source register

| id | source | what it gives | read |
|---|---|---|---|
| SRC-1 | US 11,834,425 B2 (Fudan University, 2023), <https://patents.google.com/patent/US11834425B2/en> | the continuous thiazole route from the Grewe diamine: ratios diamine : CS2 : chloroketone 1 : 1.3 : 1.2, addition 50 C and 10 min, cyclisation with HCl at 78 C (1.5 mol), hydrolysis with aqueous NaOH to pH 6.5 to 7.5, oxidation 25 C and 30 min with 1.05 mol H2O2, ethanolic HCl 1.15 mol at 60 C; Example 1: 70.2 % overall, 98.8 % purity; Examples 2 to 11 vary (53 to 72.4 %) | Example 1 to 11 and claim 1; no solvent, no concentration, no recovery named |
| SRC-2 | US 11,618,727 B2, <https://patents.google.com/patent/US11618727B2/en> | 3-chloro-4-oxopentyl acetate from acetylbutyrolactone: chlorine 1 to 1.2 mol, ring opening in aqueous acetic acid (140 C, 30 min, 2 MPa), quench with aqueous base, extraction; yields 48 to 93 %, Example 1 93 % at 96.7 % purity | Examples 1 to 10 |
| SRC-3 | US 4,716,243 A, <https://patents.google.com/patent/US4716243> | the 2-chlorophenyl enamine from the sodium enolate in water at pH 1.2 to 1.5 (92.6 to 97.6 %), its reaction with 2 mol acetamidine at 50 C (83 to 95.5 %), acetonitrile or no solvent, diethyl ketone as antisolvent | Examples 1a to 4d |
| SRC-4 | US 3,954,756 A (<https://patents.google.com/patent/US3954756>) and US 4,226,799 A (<https://patents.google.com/patent/US4226799>) | formylation of beta-aminopropionitrile with methyl formate and sodium methylate (92.5 % sodium salt, purity 71 %, as the search excerpt reads); the enamine route with aniline hydrochloride | excerpts and examples read via the patent pages |
| SRC-5 | US 5,434,291 A, <https://patents.google.com/patent/US5434291> | acrylonitrile with 10 to 80 mol of liquid ammonia over a heterogeneous catalyst at 50 to 120 C and 15 to 23 MPa; Example 2: 99.4 % conversion, 81.0 wt% aminopropionitrile, 18.2 wt% bis(2-cyanoethyl)amine, ammonia recycled | Examples 1 to 3 |
| SRC-6 | EP 1 841 745 B1, <https://patents.google.com/patent/EP1841745B1/en> | hydrolysis of the formylaminomethylpyrimidine with 5 to 30 wt% (15 to 28 preferred) aqueous alkali in a water-immiscible alcohol (butanol), 20 to 110 C, yield of 98 % or more preferred, phase separation at 50 to 70 C, formate to the aqueous phase, 2-chloroaniline under 250 ppm specified | general description and one extraction example |
| SRC-7 | US 4,539,403 A, US 11,554,354 B2, US 6,365,740 B1, US 8,658,793 B2 | alternative Grewe diamine routes: reductive amination of the 5-formyl compound (89 to 95 %), hydrogenation of the 5-cyano compound in methanolic ammonia over Raney nickel (95 to 100 %), amination of 5-methoxymethyl pyrimidine over alumina (80 %), 5-cyano pyrimidine from aminomethylene malononitrile (60 %) | not in the base case (D-001) |
| SRC-8 | Jiang et al., Engineering 32 (2024) 226, **retracted** | route chemistry only; no number taken | not used for numbers |
| SRC-9 | US 9,663,507 (crystallisation of thiamine hydrochloride from isopropanol and water, 4 L/kg) | an alternative final crystallisation medium; ethanol is kept for the sourced HCl-ethanol step | search excerpt only |

Not used: the Ullmann chapter itself (its content as summarised in the issue is only the route and market; no number from it enters the folder).
No open source with solvent masses, concentrations, utilities or recoveries of a full thiamine plant was found.

## Decisions

**D-001 Route.** Grewe diamine from acrylonitrile (the route the issue names as more readily available) through
3-aminopropionitrile, the sodium enolate, the 2-chlorophenyl enamine and acetamidine, then the thiazole build-up of SRC-1. Chosen
because every step has an open patent example (SRC-3 to SRC-6). Rejected as base case: malononitrile (needs cyanogen chloride at 700 C
and hydrogenation, SRC-7, no open yields for the first step), hydrogenation of 4-amino-5-cyano-2-methylpyrimidine (SRC-7, high yields but
the nitrile's own manufacture has no open plant data), the methoxymethyl route (80 % at 4 h and 230 C, SRC-7). The route differs from the
issue's text in one point: the enamine is hydrolysed to the Grewe diamine through the formylaminomethyl pyrimidine (SRC-6), not directly.

**D-002 Capacity and site.** 2000 t/a in 8000 h (ASSUMED): about a fifth of the working world output of 10^4 t/a, one large line of the Chinese
producers. Site China (the issue's scope), no location chosen; electricity and utilities come from the Atlas build's install-time choice.

**D-003 Continuous, not batch.** The thiazole route of SRC-1 is a continuous-flow process; the pyrimidine steps of SRC-3 to SRC-6 are lab batch
examples. A continuous year-average balance is the simplest consistent picture; industrial plants are batch (a campaign recipe, vessel sizing,
cycle times and the `cheme process recipe` check are not done, L-3). `scripts/thiamine_balance.py` writes the materials, reactions and flowsheet
files and the balance output (ADR 0027 of the library); edit the script, not the files.

**D-004 What the model is.** A mass balance by conversion and recovery per step, no thermodynamics (no property data are loaded; the
`property_method` is a placeholder). 37 components; the intermediates have no CAS number except where one is registered. Mass, component and
C/H/N/O/S/Cl/Na element balances close in `cheme process streams` with the reaction extents; the recycles are solved in the script.

**D-005 Aminopropionitrile.** 25 mol ammonia per mol acrylonitrile (SRC-5's Example 2, ratio derived from its volumes; claims 10 to 80),
conversion to the product 0.791 and to the bis-adduct 0.203 of the acrylonitrile (SRC-5 Example 2, 99.4 % conversion), ammonia recovered 99.5 %
(ASSUMED), aminopropionitrile 98 % recovered in the distillation (ASSUMED), the bis-adduct and the 0.6 % acrylonitrile not recycled:
the bis-adduct to incineration (a recycle by aminolysis exists, not modelled), the ammonia and acrylonitrile lights to a scrubber.

**D-006 Formylation.** Methyl formate 2.4 mol and sodium methoxide 1.05 mol per mol (ASSUMED excess over 2 and 1), conversion of the
aminopropionitrile 0.925 (SRC-4; the sodium salt's reported purity is only 71 %), 90 % of the methyl formate and 97 % of the methanol recovered
(ASSUMED). The methanol leaves as a co-product (D-014). The loss is carried as unconverted aminopropionitrile to the aqueous effluent.

**D-007 Enamine.** 1.1 mol 2-chloroaniline, hydrochloric acid 1.2 mol per mol enolate plus what the leftover methoxide takes, 7.5 kg water
per kg enamine (derived from SRC-3 Example 4a: 350 mL solvent plus 450 mL washing per 0.452 mol), conversion 0.93 (SRC-3: 92.6 to 97.6 %), cake
99.5 % of the enamine with 3 % of the water. The acidic filtrate is neutralised with caustic soda and its 2-chloroaniline extracted at 90 %
(ASSUMED): the remaining 10 % goes to the wastewater, a genotoxic aniline that needs its own treatment (the Chinese emission-standard note of the
issue names it; limit open). The 2-chloroaniline released in the pyrimidine step is recovered at 95 % and recycled.

**D-008 Pyrimidine.** 2 mol acetamidine per mol enamine (SRC-3), freed from the hydrochloride by sodium methoxide in methanol (the NaCl is a solid
waste; the library has no producer of acetamidine, so the free base is not bought), 3-pentanone 2.5 kg per kg enamine (SRC-3 uses about 6 kg/kg
on a lab scale; ASSUMED reduced) with 95 % recovered, conversion 0.90 (SRC-3: 83 to 95.5 %). The excess acetamidine, a costly reagent, is not
recovered (it ends in the residue): the largest avoidable burden of this block (acetamidine hydrochloride 0.94 kg/kg).

**D-009 Hydrolysis.** Sodium hydroxide 1.5 mol per mol as 20 wt% solution (SRC-6: 15 to 28 %) made from the 50 wt% purchase, butanol 6 kg per
kg of formyl compound (ASSUMED), conversion 0.98 (SRC-6 states 98 % or more as preferred), butanol 99.8 % recovered by evaporation to the solid
diamine (ASSUMED), the sodium formate stays in the aqueous phase to the wastewater.

**D-010 Chloroketone.** Acetylbutyrolactone to the chloro lactone 0.97 and ring opening 0.96 (SRC-2 Example 1: 93 % over both, split ASSUMED),
chlorine 1.0 mol per mol converted (SRC-2 uses 0.9 to 1.2 in the continuous examples, Example 1 a large excess that is not carried), acetic
acid 6 mol per mol (the patent's 1 : 6 ratio read as molar, ASSUMED) with 0.43 kg of water per kg, 95 % of the acid and 85 % of the water
recovered, the HCl gas 98 % separated and absorbed to 33 wt% acid for use in the plant, the CO2 vented, the residue quenched with caustic soda,
extracted with 3 kg ethyl acetate per kg (SRC-2 names ethyl acetate; the ratio is ASSUMED) 97 % recovered. The chloroketone is sized for
1.2 mol per mol diamine (SRC-1).

**D-011 Thiazole build-up.** Carbon disulfide 1.3 mol, chloroketone 1.2 mol per mol diamine (SRC-1). SRC-1 names no solvent for the addition
(neat, or an alcohol, ether, ester or ketone; methanol in Example 11): ethanol 4 kg per kg diamine (ASSUMED, the same solvent as the HCl
solution), dithiocarbamate conversion 0.97 (ASSUMED), CS2 90 % and ethanol 95 % recovered from the filtrate (ASSUMED), the excess chloroketone
and the filtrate residue to incineration. The patent's filtrate collection is not described.

**D-012 Cyclisation, oxidation.** Cyclisation with 1.5 mol HCl per mol, conversion to thiothiamine 0.90 (ASSUMED split), neutralised with caustic
soda to pH about 7 (the acetic acid released and the HCl as acetate and chloride). Oxidation: the element balance needs **3 mol of H2O2 per mol of
thiothiamine** when the thione's sulfur leaves as sulfate (thiamine hydrogen sulfate), 3.15 mol with the patent's 5 % excess; SRC-1 states a ratio of
1 : 1.05 without saying what it refers to. The two readings differ by a factor 3 in the H2O2 (0.80 kg/kg of 50 wt% solution against 0.27):
the larger is kept, the smaller would imply sulfur leaving in a lower oxidation state, which the patent's name "thiamine sulfate" does not suggest.
Conversion 0.98 (SRC-1 states above 98 %), ethanol 3 kg per kg and the 50 wt% solution as the medium (ASSUMED).

**D-013 Salt formation.** SRC-1's HCl ratio 1.15 is read as 15 % excess over the 2 mol that convert the hydrogen sulfate to the chloride hydrochloride
(2.3 mol, ASSUMED), ethanol 5 kg per kg of sulfate (ASSUMED), the conversion 0.82 closes the sourced 70.2 % overall from the diamine
(0.97 x 0.90 x 0.98 x 0.82 = 0.7015; the split is ASSUMED), cake 99.5 % of the product with 2 % of the ethanol, dryer takes out 98 %. The sulfuric
acid and the unconverted sulfate go with the filtrate to the ethanol column and the wastewater (neutralisation is the wastewater plant's).

**D-014 Co-product and allocation.** The recovered methanol (2.77 kg/kg, mostly the solvent of the purchased methoxide solutions) leaves as a
co-product; economic allocation with ASSUMED prices 28 USD/kg thiamine (within the 50 to 550 RMB/kg range the issue quotes for 2014 to 2018;
the unit basis is not stated) and 0.4 USD/kg methanol gives the thiamine 96.2 %. No sourced price: sensitivity: all burden on the thiamine (100 %)
or mass allocation (26.6 %). The sodium chloride cake and the effluents are wastes, not co-products.

**D-015 Utilities.** ASSUMED: steam is the latent heat of each recovery's overhead at twice (a reflux of 1) with handbook-order latent heats
(`LAT` in the script), 13.2 kWh/kg; cooling water 95 % of it; power 0.03 kWh per kg of reactor throughput plus the pumping of the ammonia loop to
18 MPa, 2.1 kWh/kg. Reaction heats, heat-up of feeds, vacuum, refrigeration for the CS2 and methyl formate condensers and the dryer's
vacuum are not counted. Heat integration is not done (the 13 kWh/kg steam is dominated by the ethanol column, 4.4 kWh/kg).

**D-016 Wastes.** Incineration of organic residues (1.55 kg/kg), landfill of the NaCl cake (0.58 kg/kg), treatment of 19.3 kg/kg of saline
effluent. The sulfur of the thiothiamine leaves as sulfate in the effluent, the nitrogen of the residues is not tracked beyond the element balance.

**D-017 LCI.** Cradle-to-gate per kg thiamine chloride hydrochloride at the plant gate, economic allocation to the methanol (D-014). Linked to library
producers: acrylonitrile-1, ammonia-1, chlor-alkali-1 (chlorine, caustic soda 50 wt%), acetic-acid-1, ethanol-1, hydrogen-peroxide-1,
hydrogen-chloride-1 (33 wt% acid); steam as heat delivered. Gaps: methyl formate, sodium methoxide, 2-chloroaniline, acetamidine hydrochloride,
3-pentanone, butanol, acetylbutyrolactone, ethyl acetate, carbon disulfide, anhydrous HCl, and every waste treatment. See `lca/README.md`.

## Limits

- **L-1** No thermodynamics, no vapour-liquid data, no solubilities: recoveries, cake compositions and solvent ratios are ASSUMED; the balance is
  a mass balance, not a simulation. `cheme process propagate` does not recalculate the stream values (they are script values).
- **L-2** No heat of reaction was found in open sources; none is stated, so `cheme process reactor-hazards` is not run and no Stoessel class or MTSR
  is given. Hand estimate (ASSUMED, order of magnitude only): the oxidation of the thione to the sulfate with 3 mol H2O2 releases of the order of
  300 kJ/mol of thiothiamine; at the 0.6 mol/kg of the reactor feed that is an adiabatic rise of the order of 50 K in an ethanol-water medium
  that starts at 298 K and boils near 350 K: the oxidation, the CS2 addition (flammable, ignition below 100 C) and the chlorination need a
  calorimetry study (TD24, MTSR) before any scale-up; continuous micro- or milli-reactors, as the patent uses, are the sensible answer.
- **L-3** No batch recipe, no vessel sizing, no equipment list beyond the template, no P&IDs.
- **L-4** The patent examples are lab scale (10 mL reactors); the plant's scale-up, residence times and the filtration of the sticky dithiocarbamate
  cake are not demonstrated.
- **L-5** The retracted 2024 paper is route chemistry only; the 70.2 % of SRC-1 is an example of one patent, not a plant figure.
- **L-6** Impurities (1 % level) and the thiamine mononitrate variant are not modelled.

## Open items

1. The H2O2 stoichiometry (D-012): what the patent's 1 : 1.05 refers to; a lab oxidation yield and oxidant demand would change 0.8 kg/kg H2O2.
2. Solvent and concentrations of the thiazole steps (D-011) and what happens to the first filtrate (SRC-1 names a recovery system only).
3. A plant-scale solvent balance of the pyrimidine steps (acetamidine recovery, 2-chloroaniline in the effluent).
4. Energy: no open plant data; D-015 is a screening.
5. Variants: malononitrile route, the hydrogenation of the cyanopyrimidine (SRC-7), thiamine mononitrate (ion exchange or nitrate precipitation).
6. Replace the ASSUMED prices of D-014; map the gaps of `lca/gaps.csv`.
