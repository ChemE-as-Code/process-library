# Synthetic caffeine and theophylline

For [#1521](https://github.com/ChemE-as-Code/process-library/issues/1521), take **anhydrous crystalline caffeine** as the sole product of a Traube synthesis. This keeps both ring closures and the final methylation inside one balance. The proposal awaits review. Calculation maturity is unassessed and no process ID is reserved.

## Routes and overlap

Build the pyrimidine from 1,3-dimethylurea and cyanoacetic acid, nitrosate the aminouracil and reduce it to the diamine. Formic acid supplies the carbon for imidazole ring closure to theophylline. Methylate its sodium salt with chloromethane. This combines separate precedents (1–3). Hydrogenation replaces the iron reduction in (1) to avoid an iron-bearing waste stream, at the cost of pressure equipment and catalyst recovery. Chloromethane has a local supply route and gives a simple chloride balance. Dimethyl sulfate changes both containment and sulfate accounting. The methanol/CO alternative in (3) adds gas handling and solvent recovery.

For **theophylline**, stop before methylation and establish free-product isolation from the salt, including acid demand. For **theobromine**, start with monomethylurea and verify the methylation position on the monomethylxanthine intermediate (4). Neither variant earns a co-product credit. Natural caffeine from [decaffeination, #1310](https://github.com/ChemE-as-Code/process-library/issues/1310), is a separate recovery boundary. No natural material enters this case.

A check of `coverage.yaml`, process folders and local discovery pages found no dedicated methylxanthine synthesis. Issue comparison is limited to supplied scopes and repository records. The [#1648 cyanoacetic acid brief](1648-cyanoacetic-acid-and-cyanoacetates.md) ends upstream. Confirm residual solvent, salt and moisture at handoff. `methylamines-1` could supply methylamine upstream of the missing dimethylurea synthesis. Check grades against `sodium-nitrite-1`, `formic-acid-1`, `hydrogen-1`, `chlor-alkali-1` and `chloromethane-1`. The `formamide-1` brief concerns a possible feed for a separate synthesis (4), outside this formic acid route.

## Proposed basis and battery limits

| Item | Proposal | Evidence |
| --- | --- | --- |
| Functional unit | 1 t dry anhydrous caffeine crystals targeting pharmacopoeia grade. Monograph, assay, water and related-substance limits pending | **ASSUMED** |
| Mode and capacity | Batch campaigns. Batch size, cycle time, annual hours and output unset pending demand and isolation trials | **ASSUMED** |
| Geography | European reference case, site and utility mix open | **ASSUMED** |
| Organic feeds | Solid 1,3-dimethylurea and cyanoacetic acid, liquid acetic anhydride and formic acid | 1, states **ASSUMED** |
| Other feeds | Aqueous NaOH, NaNO2 and H2SO4, gaseous H2 and CH3Cl, wet Pd/C, process water. Strengths and impurities open | 1–3, delivery forms **ASSUMED** |
| Included | Feed preparation through reaction, catalyst filtration, gas recovery, aqueous cooling crystallisation, filtration, washing, water recrystallisation and drying. Track vents, spent catalyst, condensate and purge to treatment | **ASSUMED** |
| Excluded | Feed manufacture, off-site waste treatment, formulation, packaging and distribution | **ASSUMED** |

## Ideal balance per tonne

**ASSUMED** complete conversion, selectivity and recovery. Count active components only. Assume one anhydride captures the condensation water and caustic neutralises both acetic acid equivalents. Represent transient alkali salts on a neutral basis until theophylline formation. Excess reagents, pH adjustments and catalyst make-up remain unquantified. These are net equations derived from (1–3), with no claim that the stages were demonstrated together.

Rounded atomic masses for arithmetic (**ASSUMED**, kg/kmol) are C 12.011, H 1.008, N 14.007, O 15.999, Na 22.990, S 32.06 and Cl 35.45. Each equation as written has extent n = 1000 / 194.194 = 5.14949 kmol per tonne. Masses are kg per tonne.

| Stage | Net equation | Extent (kmol) | External inputs (kg) |
| --- | --- | ---: | --- |
| Cyanoacetylation | C3H8N2O + C3H3NO2 + C4H6O3 → C6H9N3O2 + 2 CH3COOH | 5.14949 | Dimethylurea 453.722, cyanoacetic acid 438.026, acetic anhydride 525.706 |
| Pyrimidine closure and neutralisation | Cyanoacetylurea derivative C6H9N3O2 + 2 CH3COOH + 2 NaOH → aminouracil derivative C6H9N3O2 + 2 CH3COONa + 2 H2O | 5.14949 | NaOH 411.928 |
| Nitrosation | C6H9N3O2 + NaNO2 + ½ H2SO4 → C6H8N4O3 + ½ Na2SO4 + H2O | 5.14949 | Nitrite 355.289, sulfuric acid 252.510 |
| Pd/C reduction | C6H8N4O3 + 2 H2 → C6H10N4O2 + H2O | 5.14949 | Hydrogen 20.763 |
| Formylation | C6H10N4O2 + HCOOH → C7H10N4O3 + H2O | 5.14949 | Formic acid 237.005 |
| Imidazole closure | C7H10N4O3 → C7H8N4O2 + H2O | 5.14949 | None |
| Theophylline salt | C7H8N4O2 + NaOH → C7H7N4O2Na + H2O | 5.14949 | NaOH 205.964 |
| Methylation | C7H7N4O2Na + CH3Cl → C8H10N4O2 + NaCl | 5.14949 | Chloromethane 259.972 |

Let W be net external water in solutions, wet feeds, washes and crystallisation solvent. Internal returns cancel. Across all liquor and vapour outlets count W + 649.376 kg water (7n generated), plus dissolved sodium acetate 844.866 kg, sodium sulfate 365.706 kg and sodium chloride 300.936 kg. Salt masses are dry equivalents before treatment.

Input minus output = (3160.885 + W) − (1000.000 + 844.866 + 365.706 + 300.936 + 649.376 + W) = **+0.001 kg** from rounding, zero before rounding. This leaves both effluent concentration and evaporation duty undetermined.

## Evidence needed before simulation

- **Reaction benchmark.** Example 1 of (2) uses stirred aqueous Pd/C hydrogenation at pH 9, 3 bar hydrogen pressure and 30–50 °C. Its reported 79% yield spans nitroso feed to isolated calcium theophyllinate. It cannot calibrate reduction alone or sodium salt recovery. Verify pressure convention, residence times, kinetics, catalyst life, metal carryover and per-pass versus overall yields for every stage. Quantify anhydride and chloromethane hydrolysis and excess methylating agent losses (3).
- **Isolation and release.** Measure water and solvent charges, hydrate formation, cake retention and losses in each crystallisation and wash. Fit solid–liquid equilibria in salt-bearing water and test an electrolyte activity model against solubility and gas partition data. Set mother liquor recycle and purge from impurity buildup. Verify GMP cleaning, analytical release and residual reagents against the selected monograph.
- **Safety and waste.** Obtain nitrosation calorimetry, residual nitrite and nitrosamine assays, NOx capture requirements and corrosion data. Review hydrogen and chloromethane containment, wet catalyst handling and relief loads. Measure acetate, dissolved organics, nitrogen, salts and chemical oxygen demand by purge before sizing treatment.
- **Utilities.** Establish batch heating and cooling curves, steam and dryer fuel demand, refrigeration, agitation, compression and filtration power per tonne. Check reuse of condensate and wash water against contamination limits.

**Next deliverable after review** is a batch block flow diagram with separate reaction, isolation, recycle and waste streams. Agree grade, scale and feed assays before a balanced PFD or inventory. No 3D work is proposed.

## Sources and reuse

Public patent sections reviewed online for factual process precedents only. Equations and calculations above are original. No patent illustrations, text or licensed reference data are reproduced.

1. [CN102344451B](https://patents.google.com/patent/CN102344451B/en), English machine translation, description, steps 1–3 through sodium salt formation. Verify translated intermediate names against structures before modelling.
2. [US5510484A](https://patents.google.com/patent/US5510484A/en), claims 1–3 and Example 1, reduction, catalyst separation and calcium salt benchmark.
3. [US4380631A](https://patents.google.com/patent/US4380631A/en), opening description of conventional methylation and proposed methanol/carbon monoxide route.
4. [Purine Derivatives, Ullmann’s Encyclopedia of Industrial Chemistry](https://doi.org/10.1002/14356007.a22_383), original edition, §3 pp. 542–544, §4 p. 544 and §6 p. 545. Read status reported in #1521 only. Licensed scope pointer, no numerical inputs.
