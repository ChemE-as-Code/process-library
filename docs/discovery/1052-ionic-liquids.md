# Ionic liquids — electronic-grade BMIM TFSI

**Unreviewed discovery brief for [#1052](https://github.com/ChemE-as-Code/process-library/issues/1052) under tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** Priority P3. No process ID is reserved. Calculation maturity is **not assessed**.

**Select direct quaternisation in flow for further study.** The published experiment avoids the chloride wash that still left excessive chloride in a comparison batch [2]. Industrial production at the target grade by this route remains **OPEN**.

Numbers in brackets refer to the [source register](#source-register). **ASSUMED** identifies modelling choices, *calculated* identifies arithmetic and **OPEN** identifies missing evidence.

## Product

The target is 1-butyl-3-methylimidazolium bis(trifluoromethylsulfonyl)imide, also written [BMIM][NTf₂]. Proionic specifies electronic grade at ≥99.9% by mass, with water ≤20 ppm by mass by coulometric Karl Fischer titration and halides ≤10 ppm by mass by ion chromatography [1]. That allows just **20 g water and 10 g halides per tonne** (*calculated*).

The direct synthesis gave reported purity above 99.9% [2, Table 4]. Release against both trace limits is **OPEN**. The supplier specification establishes a market target. It does not identify the supplier's synthesis route or output.

## Routes and demonstrated scale

- **Direct, continuous.** Stagel et al. charged 7 mmol of each reagent to separate syringes in their laboratory procedure. For product 2a the 1 mL PTFE reactor gave 90% yield at a reported productivity of 238 g/day [2, Table 3 and experimental section]. This rate extrapolates a timed collection. Sustained daily output is **OPEN**.
- **Direct, batch.** The equimolar laboratory procedure used 2 mmol per reactant and took 24 h at 80 °C [2, experimental section]. The faster screening experiment used 30% excess alkylating agent [2, Figure 2], increasing the separation burden.
- **Aqueous metathesis.** The laboratory comparison used BMIM chloride and 1.20 equivalents of lithium bistriflimide, then three 30 mL dichloromethane extractions. After eight washes, chloride alone was still 160 ppm [2, Table 4], *calculated* as 16 times the total halide limit. The table gives 280 mL cumulative water while its footnote implies 320 mL. Product mass for this test and water per tonne are **OPEN**.

Industrial throughput is **OPEN** for all three. Flow combines equimolar feeds with a measured yield and avoids introducing chloride in the final reaction. Tetrafluoroborate and hexafluorophosphate salts have different anions and cannot meet this product definition.

## Boundary and process chain

1. Receive dry 1-methylimidazole and N-butyl bistriflimide. Purchasing the latter is **ASSUMED**. Its manufacture lies upstream. The laboratory preparation uses butylamine, triflic anhydride and a base, with 110 mL initial dichloromethane per 40 mmol amine plus additional extraction solvent and aqueous washes [2, experimental section].
2. Meter the neat feeds in equal molar amounts. Quaternise at 120 °C with 7.5 minutes residence [2, Table 3]. The butyl group transfers to the imidazole and the remaining anion stays in the salt.
3. Segregate startup material. Strip residual reactants and dry overnight at 90 °C and 0.3 mbar [2, experimental section]. Collect condensate separately. No reaction solvent needs removal.
4. **ASSUMED** finishing includes dry filtration for particles, closed transfer and sampling before release at the bulk liquid outlet. Filtration cannot remove dissolved halides. Hold wet lots for redrying and isolate other off-spec lots pending a validated purity polish or disposal decision.

## Material balance

Basis of **1,000 kg dry salt equivalent** at the outlet. **ASSUMED** pure feeds, negligible trace mass, unchanged laboratory yield through finishing and no recycle. This estimates reagent demand before any grade rejection.

The reaction adds C₄H₆N₂ and C₆H₉F₆NO₄S₂ to give C₁₀H₁₅F₆N₃O₄S₂ [1, 2]. Using rounded formula masses of 82.11, 337.25 and 419.36 kg/kmol (*calculated*), each feed requires 1,000 / (419.36 × 0.90) = 2.650 kmol (*calculated*). Neither is in excess [2].

| Stream | kg per tonne, *calculated* |
| --- | ---: |
| 1-methylimidazole in | 217.55 |
| N-butyl bistriflimide in | 893.56 |
| Added solvent and wash water in [2] | 0.00 |
| Dry salt out | 1,000.00 |
| Unrecovered material out by difference | 111.11 |

**Residual** = 217.55 + 893.56 − 1,000.00 − 111.11 = **0.00 kg**. Closure is by construction. Yield alone cannot split the difference between stripped feed, side products and handling losses. Startup and cleaning loads are **OPEN**.

## Utilities, wastes and hazards

Heating the feeds, removing the quaternisation exotherm and maintaining hot vacuum drying require separate duties. Heat of reaction, cooling capacity on loss of flow, vacuum power and condenser load are **OPEN**. Obtain calorimetry before sizing a larger reactor. Account for vacuum exhaust, condensate, spent filters and rejected fluorinated liquid. Cleaning solvent losses and upstream dichloromethane recovery are **OPEN**. The zero wash load applies only inside the selected boundary.

## Links to the library

No existing folder under `processes/` or other brief under `docs/discovery/` covers BMIM TFSI. `methylamines-1` supplies context for methylamine chemistry but does not supply 1-methylimidazole. Both the heterocycle and the butylating agent require separate supply inventories. Include dichloromethane supply and recovery if extending upstream or comparing metathesis.

## Source register

1. [Proionic, BMIM TFSI electronic grade, specification PI.PS.00216.1000](https://proionic.com/wp-content/uploads/2023/10/PI.PS_.00216.1000_02-BMIM-TFSI.pdf). Product identity, formula, quality limits and methods.
2. K. Stagel et al., [Halide-Free Continuous Synthesis of Hydrophobic Ionic Liquids](https://pmc.ncbi.nlm.nih.gov/articles/PMC9428890/), ACS Sustainable Chemistry & Engineering 10 (2022), 11215–11222, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Figure 2, Tables 3–4 and experimental procedures for reagent preparation, batch and continuous synthesis.

## Open points

Obtain a producer-confirmed campaign size and duration, matched water and halide assays, a feed-to-condensate balance and the fraction released after finishing. Verify that dry N-butyl bistriflimide can be purchased at scale or expand the boundary to include its synthesis.

## Priority recommendation

**Retain P3.** Reconsider once a sustained run demonstrates saleable recovery and quantifies the upstream solvent burden. The laboratory rate alone cannot establish plant capacity.
