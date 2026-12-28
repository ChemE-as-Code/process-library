# Acridine from coal-tar anthracene oil

**Unreviewed discovery brief for [#744](https://github.com/ChemE-as-Code/process-library/issues/744) under [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** No process ID is reserved. Calculation maturity and review are **not assessed**.

## Answer

**Use recovery from coal-tar anthracene oil as the reference route, through the bisulfite adduct.** It is the only route for which a source read here states use on a technical scale (2, introduction). Dedicated synthesis stays a variant: the sources describe the chemistry, but none names a producer, a plant or a parent-acridine yield.

The evidence is old. It supports the choice of route, not a present-day plant. No current producer, capacity or route share was found.

**Do not open a standalone process folder yet.** One tonne of acridine needs about 440 t of anthracene oil (balance below), so acridine fits best as an optional side recovery in coal-tar distillation ([#1253](https://github.com/ChemE-as-Code/process-library/issues/1253)).

## Boundary and product

| Decision | Reference case |
| --- | --- |
| Product | Isolated acridine, C13H9N, CAS 260-94-6, before any derivative is made |
| Purity | **ASSUMED** 98 wt% after recrystallisation. The patent gives about 90 wt% for the crude and, for the purified product, only a melting point of 109–110 °C (1, example). |
| Feed | Commercial anthracene oil, density about 1.10, boiling mostly above 300 °C, with 0.25–0.30 wt% acridine and 3 wt% other bases (1, example). The same patent gives 0.2–0.5 wt% acridine for heavy tar oils in general (1, description). |
| Start | Anthracene oil after tar distillation and after caustic removal of phenols |
| End | Dry purified acridine, stripped oil returned to the tar works, spent sulfite liquor, purification residue |
| Outside | Coking, tar distillation, phenol removal, acridine dyes and drugs |
| Basis | 1 t of acridine contained in the purified product |
| Capacity and site | **OPEN** |

## Evidence for each route

| Route | What the source shows | Industrial evidence |
| --- | --- | --- |
| **Bisulfite adduct from the oil** (reference) | Worked example from 1,000 kg of oil to 2.8 kg of crude (1, example) | A later coal-tar patent says it was used on a technical scale, and calls it laborious and costly in chemicals and labour (2, introduction) |
| **Sulfuric acid salt from crude tar bases** (recovery variant) | Selective salt formation, with 92.3% recovery reported from a mixture holding 12.1% acridine (2, Example 2) | Offered as an improvement on the bisulfite process. No operating plant was verified. |
| **Dilute acid and chromate precipitation** (rejected) | Extraction from crude anthracene, chromate salt, release with ammonia | The later patent says it was not used on a larger scale because of its cost and poor yields (2, introduction) |
| **Acridone reduction** (synthesis variant) | Sodium amalgam reduces acridone to dihydroacridine, which nitrite then oxidises to acridine (3, abstract) | None found |
| **Bernthsen type** (synthesis variant) | Diphenylamine and a carboxylic acid with zinc chloride. The review shows it for 9-substituted acridines (4, §3). Formic acid would give the parent compound. | None found |
| **Friedländer type** (synthesis variant) | The review shows it for 9-methylacridine, not for the parent compound (4, §3) | None found |

On scale, the Hazardous Substances Data Bank puts US production at probably below 454 kg/a in both 1972 and 1975 (5). It does not say by which route.

**What would change the choice:** a named producer that states its raw material, a plant permit that lists acridine as a product, or a batch record for a synthesis with yield and purity.

## Reference route

1. Stir the phenol-free oil with aqueous sodium bisulfite: 2 kg of NaHSO3 in 4 L of water per 1,000 kg of oil. Acridine forms solid sodium acridanesulfonate (1, description and example).
2. Drain the clear oil, then filter and centrifuge the crystal sludge. The oil goes back to the tar works with its anthracene and carbazole.
3. Dissolve the sludge in 5 parts of boiling water and filter off the oil residues.
4. Add sodium hydroxide to release and precipitate crude acridine (same example).
5. Recrystallise from an organic solvent and dry. The patent names neither the solvent nor the yield of this step. Sublimation is an alternative without data here.

Reactions, written from the adduct formula in (1):

- Salt formation: C13H9N + NaHSO3 → C13H10NSO3Na
- Release: C13H10NSO3Na + NaOH → C13H9N + Na2SO3 + H2O
- Excess bisulfite: NaHSO3 + NaOH → Na2SO3 + H2O

## Own balance per tonne of acridine

**Given (1, example):** 2.8 kg of crude at about 90 wt%, or 2.52 kg of acridine, per 1,000 kg of oil.

**ASSUMED:**

- The oil holds 0.30 wt% acridine, the top of the stated range. Recovery into the crude is then 2.52 / 3.00 = 84.0%.
- Recrystallisation recovers 90% of the acridine.
- All excess bisulfite follows the sludge and is neutralised. No sulfite oxidises and no SO2 escapes.
- The hot water is 5 times the dry adduct mass. The real sludge also holds oil and liquor, so this is a lower bound.
- Recrystallisation solvent and moisture losses are zero.

Oil demand = 1,000 / (0.90 × 0.00252) = 440,917 kg. Molar masses follow from the standard atomic weights (6): acridine 179.222, NaHSO3 104.055, NaOH 39.997 and Na2SO3 126.037 g/mol.

| Input | kg | Output | kg |
| --- | ---: | --- | ---: |
| Anthracene oil | 440,917.1 | Stripped oil | 439,682.5 |
| Sodium bisulfite | 881.8 | Purified product, 98 wt% | 1,020.4 |
| Water with the bisulfite | 1,763.7 | Acridine in purification residue | 111.1 |
| Sodium hydroxide (100%) | 339.0 | Impurities in purification residue | 103.0 |
| Hot water | 8,781.1 | Sodium sulfite in liquor | 1,068.1 |
| | | Water in liquor | 10,697.4 |
| **Total** | **452,682.7** | **Total** | **452,682.5** |

**Mass residual: 0.2 kg from rounding, and 0.0 kg with unrounded values.** Stripped oil is found by difference, so this closure checks the arithmetic and the reactions. It does not validate the process.

**The acridine balance is the real test, and it depends on the feed assay:**

| Acridine in oil, wt% | Acridine fed, kg | In crude, kg | Left in oil, kg | Recovery |
| ---: | ---: | ---: | ---: | ---: |
| 0.25 | 1,102.3 | 1,111.1 | −8.8 | 100.8% |
| 0.275 | 1,212.5 | 1,111.1 | 101.4 | 91.6% |
| 0.30 | 1,322.8 | 1,111.1 | 211.6 | 84.0% |

The negative entry shows that the low end of the feed range cannot go with the stated crude yield. The oil demand itself uses only the crude yield, so it does not move with the assay. It does move with purification: 396,825 kg at 100% recovery and 496,032 kg at 80%.

**Reagent demand.** Stoichiometry for the acridine in the crude needs 645.1 kg of NaHSO3 and 248.0 kg of NaOH. The patent charge is 1.37 times this bisulfite minimum.

### Sulfuric acid variant

- **Minimum for the salt:** with one mole of H2SO4 per mole of acridine (**ASSUMED** salt composition), 1 t of acridine needs 547 kg of H2SO4, and 446 kg of NaOH to release it.
- **Reported charge:** 400 g of concentrated acid on 2,000 g of bases with 12.1% acridine (2, Example 2). At an **ASSUMED** 96 wt% acid strength, this is 2.9 mol per mol of acridine. It amounts to about 1.8 kg of acid per kg of technical product.
- **Reported recovery:** 92.3% is the mass of technical product over the acridine fed. The patent gives no product assay, so the net recovery may be lower.
- **Missing step:** the example starts from crude bases that had already been redistilled and partly crystallised. Their extraction from the oil has no reported recovery, so this variant has no oil-to-product balance.
- **Why selectivity matters:** the oil holds 3 wt% other bases against 0.30 wt% acridine. Binding all of them would take about 11 times the acid for acridine alone, if they had the same equivalent weight (**ASSUMED**).

### Synthesis variant

For C12H11N + CH2O2 → C13H9N + 2 H2O, the **full-yield minimum** is 0.944 t of diphenylamine and 0.257 t of formic acid per tonne of acridine, with 0.201 t of water formed. Yield, zinc chloride demand and purification are **OPEN**, so this is not a process balance.

## Co-products and allocation

- **Anthracene and carbazole** are the co-products that need a decision later. Crude anthracene salts contain both, along with phenanthrene and acridine, and 5–20 wt% carbazole (7, column 1). See [anthracene (#743)](743-anthracene.md) and [carbazole (#886)](https://github.com/ChemE-as-Code/process-library/issues/886).
- **In the reference route** they stay in the stripped oil. The bisulfite step can then be subdivided: its reagents, energy and wastes go to acridine under the [system model](../system-model.md) §2, step 1.
- **For the shared upstream burden** of the oil, acridine is about 0.23% of the oil mass. That is under the 1% limit below which a co-product does not enter the price-ratio test (§2, step 3). The allocation rule itself is **OPEN** until the tar distillation outputs are defined.
- **Order of recovery is OPEN.** Acridine also occurs in crude anthracene, so how much stays in the oil depends on whether anthracene is crystallised first.

## Links to the library

- [`coke-oven-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/coke-oven-1/DESIGN.md) makes crude tar, modelled as naphthalene. It gives no acridine figure, and nothing in the library distils the tar.
- [`anthraquinone-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/anthraquinone-1/DESIGN.md) starts from benzene and phthalic anhydride. Its uncovered anthracene variant would draw on the same oil.
- [`1-naphthol-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/1-naphthol-1/DESIGN.md) and [`2-naphthol-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/2-naphthol-1/DESIGN.md) use naphthalene and record the same missing tar distillation step.
- [Quinoline and isoquinoline (#1227)](https://github.com/ChemE-as-Code/process-library/issues/1227) are the neighbouring tar bases.
- `chemicals/chemicals.yaml` has `coal-tar`, `sodium-bisulfite` and `sodium-sulfite`, but no `acridine`.

## Open points

- **OPEN:** full composition of a present-day anthracene oil, including acridine, other bases, phenols, anthracene and carbazole.
- **OPEN:** extraction recovery at plant scale, and oil held up in the sludge.
- **OPEN:** recrystallisation solvent, its losses, the yield and the final assay.
- **OPEN:** treatment of the sulfite liquor. For the acid variant, also the waste acid, the alcohol losses and the fate of the other bases.
- **OPEN:** caustic for phenol removal, temperatures, times, heat, electricity and equipment.
- **OPEN:** current producers, volume and accepted product specification.
- **Not assessed:** toxicity, handling, exposure, SO2 release, and fire or dust hazards of any stream.

**Next deliverable:** a measured anthracene-oil assay with acridine, taken from the tar distillation work in #1253, together with one producer or permit that confirms acridine recovery today. Without them the entry should stay at this brief.

## Source register

The German patents were read as machine text on Google Patents. Page scans could not be retrieved, so they are cited by section and example. Two recognition errors were resolved by arithmetic: the crude assay in (1) is read as 90%, and the yield in (2), Example 2, is taken from the clearly printed 92.3%.

1. [DE440771C](https://patents.google.com/patent/DE440771C/de), separation of acridine with bisulfite. Numbers for the reference route. No open licence established; facts restated in our own words.
2. [DE688335C](https://patents.google.com/patent/DE688335C/de), recovery of acridine, filed 1938. Numbers for the acid variant and the statements on industrial use. No open licence established; facts restated in our own words.
3. [GB214756A](https://patents.google.com/patent/GB214756A/en), abstract only. Acridone route, qualitative. No open licence established; facts restated in our own words.
4. [Acridine and Its Derivatives, *Materials* 2022, 15, 7560](https://doi.org/10.3390/ma15217560), §3. Synthesis routes, qualitative. CC BY 4.0.
5. [HSDB record on acridine, via PubChem](https://pubchem.ncbi.nlm.nih.gov/compound/9215#section=U.S.-Production), US production, quoting SRI. Published by the US National Library of Medicine under its [web policies](https://www.nlm.nih.gov/web_policies.html); one fact used.
6. [CIAAW abridged atomic weights](https://ciaaw.org/abridged-atomic-weights.htm). Public scientific reference, factual use only.
7. [US3407209A](https://patents.google.com/patent/US3407209A/en), column 1, about lines 39–47. Composition of anthracene salts. US patent disclosure, factual use only.
8. [Ullmann's Acridine](https://doi.org/10.1002/14356007.a01_147), licensed discovery pointer only. Not consulted, and no value taken from it.
