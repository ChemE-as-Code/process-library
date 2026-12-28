# Sodium carboxymethylcellulose by the isopropanol slurry process

**First model proposed for [#719](https://github.com/ChemE-as-Code/process-library/issues/719)** (tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174)): cellulose is alkalised with caustic soda and etherified with monochloroacetic acid in aqueous isopropanol, then washed free of salt with aqueous alcohol, dried and milled. The product is sodium carboxymethylcellulose (NaCMC, carmellose sodium) of **purified** grade; the unwashed **technical** grade is a variant taken from the same reactor. Candidate name `carboxymethylcellulose-1`; no process ID is reserved. This is an unreviewed brief: maturity is unassessed, and grade, capacity and wash solvent await agreement. Numbers in parentheses such as (1) point to the source register, which also states the reuse terms. Every design value without a source is **ASSUMED** or left **OPEN**.

## Grades

The degree of substitution (DS) is the average number of carboxymethyl groups per anhydroglucose unit. Commercial products run from about 0.4 to 1.4, most often 0.7 to about 0.8 (1, col. 1 l. 41–44).

| Property | Purified (reference case) | Technical (variant) |
| --- | --- | --- |
| NaCMC, dry basis | At least 99.5% (4, 5) | 77.6% in one measured product (1, col. 7 l. 52–55) |
| Sodium glycolate, dry basis | At most 0.4% (4) | 5.6% in the same product |
| Sodium chloride, dry basis | No separate limit in 4; within the 0.5% left by the assay | 17.1% in the same product |
| DS | 0.2–1.5 in the EU (4); at most 0.95 in the US (5) | 0.87 in the same product |
| Loss on drying | At most 12% (4) | 8.2% moisture in the same product |
| Sodium, dry basis | At most 12.4% (4) | Not reported |
| Processing | Alcohol wash and solvent recovery | By-products stay in the product (1, col. 5 l. 45–46) |

The purified column is the food additive specification (E 466 in the EU), used because it is public law. Pharmaceutical monographs were not read. The technical column is a single patent example, not a sales specification; none with open reuse terms was found.

## Route choice and variants

All routes share the same chemistry, a Williamson etherification. The main yield loss is the hydrolysis of chloroacetate to sodium glycolate (1, col. 1 l. 63–66).

| Route | What the sources show | Decision |
| --- | --- | --- |
| Slurry in aqueous isopropanol | Used in many industrial cases because it needs less alkali and uses the etherifying agent better than aqueous processes (2, col. 1 l. 24–33). Two patents give complete recipes (1, 2) | **Selected**: the best open mass data, for both grades |
| Slurry in aqueous ethanol | Ethanol is named as a suitable solvent (2, col. 3 l. 24–27), without an example | Variant. It would need its own yield, wash and azeotrope data |
| Slurry in aqueous acetone | A patent flowsheet with a separator, dryer and acetone recovery column (7) | Comparison for the recovery section |
| Dry process in a tumbling drum, dough mixer or kneader | Caustic and acid are sprayed on milled cellulose without alcohol. Total time 3 to 8 h; 67% and 75% of the acid reached the cellulose at DS 0.72 and 0.8 in batches (3, col. 6 l. 7–15 and 45–49). A continuous drum gave at least 50% (3, col. 7 l. 54–64) | Variant for technical grade: no solvent loop, but 5.5–11.9% insolubles in the product |
| Steeping, pressing and shredding | The older aqueous route (1, col. 2 l. 3–7) | Out of scope |

## Overlap with the library

`coverage.yaml` has no entry for carboxymethylcellulose and no process makes it. `lci/open/coverage/candidates.yaml` ranks it 762, with ASSUMED volume and intensity and the status `open-activity`. That activity is `carboxymethylcellulose-sodium-monochloroacetic` in `lci/open/chemicals-organics-b3.yaml`, a Tier-0 estimate for technical product at DS 0.8. It counts no hydrolysis, so its 0.334 kg of monochloroacetic acid per kg is a floor: at the yield assumed below the demand is a third higher. Its steam (2 kWh/kg), electricity (0.4 kWh/kg) and solvent make-up (0.10 kg/kg) are ASSUMED there and are not evidence here.

| Existing entry or issue | Relation to this brief |
| --- | --- |
| `chloroacetic-acid-1` ([#911](https://github.com/ChemE-as-Code/process-library/issues/911)) | **Feed.** 75 wt% solution with 0.12 wt% dichloroacetic acid, about 0.16% of the acid. That meets the 2% limit in 1 (col. 5 l. 66–68), set there for tolerance to calcium chloride brine |
| `chlor-alkali-1` | **Feed.** 50 wt% caustic soda |
| `isopropanol-1` | **Feed.** Solvent make-up at 99.96 wt% |
| `ethanol-1`, `bioethanol-1` | Feed of the ethanol variant only |
| `kraft-pulp-1` | **Comparison and inventory proxy.** Bleached paper-grade market pulp, 76% cellulose in its dataset. It does not supply the purified cellulose this route needs |
| `pulp-dissolving` in `lci/open/pulp-paper.yaml` | **Feed for a first inventory.** An ASSUMED multiple of `kraft-pulp-1`, not a modelled process |
| `viscose-staple-1` | **Comparison.** A design brief that also buys dissolving pulp and makes alkali cellulose; no material exchange |
| [#898](https://github.com/ChemE-as-Code/process-library/issues/898) cellulose | Upstream; would replace the pulp proxy |
| [#900](https://github.com/ChemE-as-Code/process-library/issues/900) cellulose ethers | Parent group. Methyl and hydroxyalkyl ethers use other reagents and stay there |
| [Toothpaste brief](1638-toothpaste.md) (#1638) | Uses NaCMC as binder; outside the gate |

## Proposed basis and battery limits

| Item | Basis | Evidence |
| --- | --- | --- |
| Functional unit | 1 t of purified NaCMC at DS 0.80, counted as 100% dry NaCMC, at the plant gate | **ASSUMED**. DS inside the common range (1) and under both limits (4, 5) |
| Sold product | At least 99.5% NaCMC on dry basis, 8% moisture | Assay from 4 and 5; moisture **ASSUMED**, inside 4 |
| Viscosity grade | **OPEN** | Depends on the cellulose chain length. The US food text asks for at least 25 cP in a 2% solution at 25 °C (5) |
| Capacity, operating time, site | **OPEN** | No plant data with open reuse terms was found |
| Operation | Batch reactors with continuous wash, solvent recovery and drying | **ASSUMED**; the slurry examples in 1 and 2 are batches |
| Cellulose | Cotton linters or purified wood pulp; assay **OPEN** | Example 1A of 1 uses linters with 99% alpha cellulose and 6.4% water |
| Included | Pulp milling, alkalisation, etherification, neutralisation, solid–liquid separation, alcohol wash, solvent stripping, drying, milling, dust filters, alcohol distillation and vent recovery, brine to the gate | **ASSUMED** split |
| Excluded | Pulp, caustic, acid and alcohol manufacture, brine treatment after the gate, packing, distribution, use | **ASSUMED** |

**First flowsheet.** Mill → alkalisation → etherification → neutralisation → centrifuge → washing stages → solvent stripper → dryer → product mill and screen. The mother liquor and spent wash go to a distillation column that returns aqueous alcohol overhead and sends salt, glycolate and water to the bottoms. For technical grade, the wash is bypassed and the alcohol stripped from the crude product.

## Operating conditions reported

These are laboratory and pilot values. They are evidence, not design values.

| Step | Slurry, technical then purified (1, example 1A, col. 7 l. 29–57) | Slurry, purified (2, comparative example 1, col. 7 l. 63 to col. 8 l. 14) |
| --- | --- | --- |
| Solvent | Isopropanol–water azeotrope, 86.9 wt% isopropanol (under vacuum); 4.9 kg isopropanol per kg dry cellulose (calculated) | 3.7 kg isopropanol and 0.72 kg water per kg cellulose as charged (calculated) |
| Alkalisation | 15–20 °C for 47 min, under nitrogen | 20–30 °C for 60 min |
| Etherification | 66–71 °C for 33 min | 70 °C for 90 min |
| Neutralisation | Not described in the example | Acetic acid |
| Solvent removal | Distilled from the reactor under vacuum | Centrifuge |
| Wash | 80% methanol (example 1B, col. 7 l. 60–63) | 75% methanol, three times (col. 7 l. 53–56) |
| Drying | 66–82 °C to 8.2% moisture | 80–100 °C for about 6 h (col. 7 l. 58–59) |

Temperatures from 1 are converted from °F. Comparative example 1 of 2 is described there as the conventional method.

## Stoichiometric balance per tonne

Etherification, for one anhydroglucose unit at DS *x*:

C6H10O5 + *x* ClCH2COOH + 2*x* NaOH → C6H(10−x)O5(CH2COONa)x + *x* NaCl + 2*x* H2O

Hydrolysis of the remaining acid:

ClCH2COOH + 2 NaOH → HOCH2COONa + NaCl + H2O

Atomic masses (kg/kmol) are those of the MIT-licensed `chemicals` library (6): C 12.0107, H 1.00794, O 15.9994, Na 22.98977, Cl 35.453.

1. One substituent replaces H by CH2COONa and adds 80.0179 kg/kmol. The repeat unit at DS 0.80 is 162.1406 + 0.80 × 80.0179 = 226.1549 kg/kmol.
2. Cellulose units per tonne: 1000 / 226.1549 = 4.42175 kmol. Bound groups: 0.80 × 4.42175 = 3.53740 kmol.
3. **ASSUMED** etherification efficiency 75%: the share of monochloroacetic acid that ends up on the cellulose. Acid charged: 3.53740 / 0.75 = 4.71653 kmol.
4. NaOH: 2 × 4.71653 = 9.43306 kmol. NaCl: 4.71653 kmol.
5. Glycolate: 4.71653 − 3.53740 = 1.17913 kmol. Water formed: 2 × 3.53740 + 1.17913 = 8.25393 kmol.

| Component | Molar mass, kg/kmol | 100% efficiency, kg | 75% efficiency, kg |
| --- | ---: | ---: | ---: |
| *In* | | | |
| Cellulose, C6H10O5 | 162.1406 | 716.945 | 716.945 |
| Monochloroacetic acid | 94.4970 | 334.274 | 445.698 |
| NaOH | 39.9971 | 282.971 | 377.295 |
| **Total in** | | **1334.190** | **1539.938** |
| *Out* | | | |
| NaCMC, DS 0.80 | 226.1549 | 1000.000 | 1000.000 |
| NaCl | 58.4428 | 206.735 | 275.647 |
| Sodium glycolate | 98.0332 | 0.000 | 115.594 |
| Water formed | 18.0153 | 127.454 | 148.697 |
| **Total out** | | **1334.190** | **1539.938** |

Closure residual: **0.000 kg** in both cases at the displayed precision, from unrounded values. **ASSUMED** in both: pure cellulose, no cellulose or product loss, all acid consumed, no excess caustic, and a pure product. This checks the stoichiometry only.

**What follows from it (75% case):**

- Before washing, the dry solids are 1,391 kg: 71.9% NaCMC, 19.8% NaCl and 8.3% glycolate. This is the technical grade of the same reactor, if no salt leaves with the mother liquor.
- The wash must remove 391 kg of salts per tonne. The 99.5% assay requires at least 98.7% removal of both salts together, and the 0.4% glycolate limit at least 96.5% removal of the glycolate.
- The sodium content of the pure product is 8.1%, below the limit of 12.4% (4).
- Oxidising the glycolate fully takes 57 kg of oxygen per tonne. This is the calculated minimum oxygen demand of the brine, before any alcohol.

### Efficiency and its range

| Source | DS | Efficiency |
| --- | ---: | ---: |
| 1, example 1A, equal moles of acid and cellulose units | 0.87 | 87% (calculated) |
| 2, comparative example 2, conventional (Table 1, col. 9–10) | 0.88 | 71.4% |
| 2, comparative example 1, conventional (Table 1) | 1.08 | 70.7% |
| 2, example 2, caustic added in two stages (Table 1) | 0.95 | 77.0% |
| 3, examples 1 and 2, dry process | 0.72 and 0.8 | 67% and 75% |

The 75% lies between the conventional and staged results of 2. Vary it from 70 to 87%: the acid demand then runs from 478 to 384 kg/t, the caustic from 404 to 325 kg/t and the glycolate from 149 to 52 kg/t.

**Check against a measured product.** The same equations at DS 0.87 and 87% efficiency give 76.5% NaCMC, 19.3% NaCl and 4.2% glycolate. Example 1A of 1 reports 77.6%, 17.1% and 5.6%. The purity agrees within about one point; the two salts differ by 1.4 to 2.2 points. The patent does not give the analytical method, so the difference is unexplained.

**Excess caustic is left out.** Commercial practice is reported as about 1.10 mol of free NaOH per mol of acid after neutralising the acid (2, col. 1 l. 53–54), or 2.10 in total. That adds 19 kg NaOH per tonne, plus the acid to neutralise it. The choice of neutralising acid decides which extra salt appears.

## Open points

**Solvent recovery and alcohol losses.** Example 1A charges 3.4 kg of isopropanol per kg of NaCMC (calculated). Each percent lost per pass is therefore about 34 kg/t. No measured recovery with open reuse terms was found; the loss routes are the dried product, vents, column bottoms and leaks. The loss must come from a balance with vapour–liquid data. Isopropanol–water with sodium chloride needs an electrolyte model (**ASSUMED** starting point: electrolyte NRTL).

**Water balance of the loop.** At 75% efficiency, 50 wt% caustic, 75 wt% acid and pulp with 6.4% moisture bring 575 kg of water per tonne, or 0.80 kg per kg cellulose. The conventional recipe in 2 uses 0.72. Recycled azeotrope adds more, so recycled alcohol at the azeotrope may leave the reactor too wet. Options are stronger caustic, stronger acid or drying the recycle past the azeotrope. This is the first question for the flowsheet.

**Wash solvent and wash ratio.** Both patents wash with 75–80% methanol, a second alcohol that would need its own separation from isopropanol. Washing with aqueous isopropanol keeps one solvent (**ASSUMED**, untested here). Reference 2 uses 4,000 parts of 75% methanol, about 14 kg per kg of NaCMC, and washes three times; the text does not make clear whether that amount is per wash. A counter-current wash should need far less, but the salt solubility, cake liquor content and stage efficiency are missing.

**Drying and distillation duty.** Evaporating the azeotrope of example 1A takes about 3.8 MJ per kg of NaCMC, using **ASSUMED** latent heats of 0.75 MJ/kg for isopropanol and 2.4 MJ/kg for water. It excludes the wash liquor, reflux and product water, so it is a partial figure for technical grade. No measured steam, power or cooling use was found. For purified grade the wash liquor probably dominates, which depends on the open wash ratio.

**Salt-bearing effluent.** All 276 kg of NaCl and nearly all 116 kg of glycolate per tonne leave in the column bottoms, with residual alcohol, any neutralisation salt and dissolved polymer. Water volume, biodegradability in brine and discharge limits are open. No co-product value is assumed for the salt or the glycolate.

**Product and dust losses.** Fines lost in the centrifuge and wash, low-DS insolubles and milling dust are not quantified. The balance counts none.

**Hazards. Not assessed.** Points to resolve: isopropanol vapour in milling, centrifuging and drying; combustible cellulose and NaCMC dust; skin contact with chloroacetic acid; heat release when caustic meets cellulose and acid. Reference 1 excludes oxygen during alkalisation to protect the viscosity (col. 6 l. 4–6), which also bears on inerting. US EPA groups carboxymethylcellulose with the cellulose ethers in its air-toxics rules (8), so a methanol wash needs a permit check.

**Data not found.** Etherification and hydrolysis kinetics with open terms, reaction enthalpies, swelling and liquor retention of the cake, isotherms for product drying, and viscosity against chain length.

## Next deliverable

A block flow diagram with the alcohol loop, and a component balance that closes on isopropanol, water, salt and glycolate. Check the unwashed product against example 1A (1) and the efficiency against Table 1 of 2. First agree on the grade (purified, DS 0.80), the capacity, the wash solvent and the pulp supply. No 3D work is proposed.

## Source register

**Numerical sources**

1. Lowell, Nevins, Reid and Walter (NL Industries), [US 4,401,813, Process for preparing alkali metal salt of carboxymethyl cellulose](https://patents.google.com/patent/US4401813A/en), 1983. Description and examples 1A and 1B read in the scan's text. Reuse: see the patent note.
2. Omiya (Daicel), [US 4,426,518, Process for producing an alkali salt of a carboxymethylcellulose ether](https://patents.google.com/patent/US4426518A/en), 1984. Description, example 1, comparative example 1 and Table 1 read in the scan. Reuse: see the patent note.
3. Waldeck (Wyandotte Chemicals), [US 2,510,355, Manufacture of carboxymethylcellulose](https://patents.google.com/patent/US2510355A/en), 1950. Examples 1 and 2 and the continuous process read in the scan; total time from col. 2. Reuse: see the patent note.
4. European Commission, [Regulation (EU) No 231/2012](https://eur-lex.europa.eu/eli/reg/2012/231/oj), Annex, entry E 466. Text as published in 2012, read in an Internet Archive copy; later amendments were not checked. Reuse with acknowledgement under [Commission Decision 2011/833/EU](https://eur-lex.europa.eu/eli/dec/2011/833/oj).
5. US Food and Drug Administration, [21 CFR 182.1745, Sodium carboxymethylcellulose](https://www.ecfr.gov/current/title-21/section-182.1745), 2023 edition read. US federal regulation, public domain.
6. C. Bell and contributors, [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2, `chemicals.elements.periodic_table`. [MIT licence](https://github.com/CalebBell/chemicals/blob/master/LICENSE.txt).

Patent note: the [USPTO terms of use](https://www.uspto.gov/terms-use-uspto-websites) state that the text of a US patent is typically not subject to copyright restrictions, except where it carries a notice under 37 CFR 1.71(d). No such notice was seen in the parts read. By their dates, all patents listed here are past their term.

**Qualitative sources (no numerical values used)**

7. Nelson (Buckeye Cellulose), [US 3,347,855, Acetone slurry process for the preparation of soluble carboxymethyl cellulose](https://patents.google.com/patent/US3347855A/en), 1967. Drawing and its description read in part. Reuse: see the patent note.
8. US Environmental Protection Agency, [65 FR 52166](https://www.govinfo.gov/content/pkg/FR-2000-08-28/html/00-21073.htm), proposed emission standards for cellulose products manufacturing, 28 August 2000, section III.A. Public domain. The final rule was not read.
9. Library records at the time of writing: `coverage.yaml`, `lci/open/coverage/candidates.yaml`, `lci/open/chemicals-organics-b3.yaml`, `lci/open/pulp-paper.yaml` and the process folders named above. Data under CC BY 4.0. Feed strengths and the existing estimate are quoted from these.

**Scope pointers, not used for values**

10. [Cellulose Ethers, Ullmann's Encyclopedia of Industrial Chemistry](https://doi.org/10.1002/14356007.a05_461.pub2) and the [Kirk-Othmer chapter](https://doi.org/10.1002/0471238961.0305121213011005.a01), both listed in #719. All rights reserved; not accessed for this brief.
