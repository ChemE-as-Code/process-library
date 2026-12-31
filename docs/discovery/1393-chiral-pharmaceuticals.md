# Chiral pharmaceuticals — (S)-clopidogrel hydrogen sulfate

[Issue #1393](https://github.com/ChemE-as-Code/process-library/issues/1393) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306) ·
**Unreviewed discovery brief · P3** · no process ID reserved · calculation maturity *not assessed* ·
review *not assessed* · deployment of this route **unverified**

## Product and evidence

The proposed saleable unit is **1 kg of dry, unmilled (S)-(+)-clopidogrel hydrogen
sulfate crystals**, including counterion. The [EMA Plavix product information](https://www.ema.europa.eu/en/documents/product-information/plavix-epar-product-information_en.pdf)
(§2) confirms the salt in a marketed medicine. It does not establish how the supplier makes it.

[US 4,847,265](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4847265)
(columns 5–6, Example 1b and 1e) supplies the resolution, crystal isolation and batch
figures below. Use **≥92% ee in favour of S** as a discovery target. The patent's
chiral chromatography could detect 4% opposite enantiomer in the dextrorotatory
material. On a two-enantiomer basis, 96% S minus 4% R gives 92% ee.
Transfer of that bound to the finished salt without racemisation is **ASSUMED**.
Lot-specific ee, release limits, polymorph, particle size and residual solvents are
**OPEN**. This evidence does not qualify a batch for sale.

[Kirk-Othmer](https://doi.org/10.1002/0471238961), *Chiral Pharmaceuticals*, is a
title lead only. Edition, chapter DOI and relevant sections remain **OPEN**.
Google Patents declined automated access and Justia presented a challenge. Both
remain **OPEN**. Only factual observations from the public USPTO scan and EMA
report are used here.

## Where the process starts and stops

Buy racemic clopidogrel free base and (−)-camphor-10-sulfonic acid monohydrate.
Crystallise the less soluble diastereomeric salt from acetone, filter, wash,
recrystallise from acetone and isolate the intermediate. This selects an existing
stereocentre. The resolving acid loading is 0.0397/0.0994 = 0.399 equivalents
(patent 1b). No catalyst or enzyme is charged.

Follow 1e directly. Release the base with purchased saturated aqueous sodium
bicarbonate, extract into dichloromethane, dry the extract over sodium sulfate
and evaporate. Take the residue into acetone, add sulfuric acid, filter the
hydrogen sulfate, wash with acetone and vacuum dry the salt. Separate drying
of salt-free API, milling, formulation and fill-and-finish are outside.

Send R-rich mother liquors and washes to solvent handling and their residues
to waste. Exclude the opposite-isomer isolation in patent Example 2. There is
no racemisation loop or saleable co-product. At most half the racemate moles
can leave as S molecules, even if some R accompanies them in the cake.

## Screening balance per kg of isolated salt

All batch charges and yields below refer to patent 1b or 1e. Calculations
combine separate examples at **ASSUMED** constant performance. Use **ASSUMED**
rounded formula masses of 321.82, 554.12 and 419.90 g/mol for base, anhydrous
camphorsulfonate and hydrogen sulfate respectively.

- **ASSUMED** interpretation of 1b's 55% yield is mass of first crop per
  mass of racemate. A molar reading would need 0.55 × 0.0994 = 0.0547 mol
  resolving acid for a 1:1 salt, exceeding the 0.0397 mol charged.
  Actual crop weights are **OPEN**. Applying the reported 88% recrystallisation
  recovery gives 32 × 0.55 × 0.88 = 15.488 g intermediate.
- In 1e, 200 g intermediate gives 139 g API, or (139/419.90)/(200/554.12)
  = 91.7% molar recovery. Thus multiply 1e quantities in g or mL by
  k = 1/139 and 1b quantities by b = 200k/15.488 = 0.092901 to get kg or L
  per kg API. Overall salt yield is (1/419.90)/(2.97283/321.82) = 25.78 mol%
  of racemate. At the target floor, S recovery is 0.2578 × 0.96/0.50 = 49.5%.

| Purchased input | Calculation (densities in kg/L) | kg/kg API |
|---|---|---:|
| Racemate | 32b | 2.973 |
| Resolving acid monohydrate | 9.95b | 0.924 |
| Acetone including final wash | [(150 + 50)b + (500 + 1000)k] × **ASSUMED** 0.79 | 23.204 |
| Dichloromethane | 800k × **ASSUMED** 1.33 | 7.655 |
| Bicarbonate solution including water | 800k × **ASSUMED** 1.08 | 6.216 |
| Sulfuric acid solution (93.64%) | 20.7k × 1.83 (1e) | 0.273 |

Using unrounded inputs, **partial process mass intensity = 41.244 kg/kg**.
The organic solvent charge is 29.372 L acetone plus 5.755 L dichloromethane.
Let W be the unreported combined acetone washes in 1b and D the unreported
sodium sulfate charge in 1e, both **OPEN** in kg/kg. Full batch PMI is
41.244 + W + D before any reuse, excluding equipment cleaning.

For a once-through case (**ASSUMED** zero internal reuse and complete solvent
collection), the output ledger in kg is

- 1.000 dry product,
- 30.858 + W solvent sent off site for recovery, counted as solvent components,
- 9.386 + D combined remaining waste by difference, including discarded base,
  aqueous camphorsulfonate, spent drying agent, acid losses and evolved CO₂.

Total output = 41.244 + W + D. Actual vent losses, waste phase split and
reusable distillate quality are **OPEN**. Measuring first-crop mass and both
enantiomers in each filtrate would resolve the largest yield uncertainty.

## Neighbour boundaries

| Neighbour | Where the comparison stops |
|---|---|
| [#1186 menthol](1186-chiral-compounds.md) | Resolves a menthyl ester. Here a basic drug forms separable salts and changes counterion. |
| [#1175 biocatalysis](1175-biocatalysis.md) | Ends at immobilised lipase. This resolution buys a chiral acid and consumes no enzyme. |
| `processes/ibuprofen-1` | BHC synthesis ends at isolated ibuprofen without this optical separation. No shared feed. |
| `processes/paracetamol-1` | Comparable crystalline API gate after acetylation, without a chiral mother liquor. |
| `processes/penicillin-g-1` | Comparable bulk potassium salt gate. Fermentation supplies its stereochemistry upstream. |
| `processes/dl-methionine-1` | The hydantoin route sells both configurations together. Here the opposite configuration leaves primarily in waste. |
