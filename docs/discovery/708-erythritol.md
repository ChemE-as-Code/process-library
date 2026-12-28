# Crystalline erythritol from glucose syrup

**First model proposed for [#708](https://github.com/ChemE-as-Code/process-library/issues/708)** (tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174)). Candidate name `erythritol-1` remains unreserved. This brief is unreviewed and maturity is unassessed. Numbers in parentheses refer to the source register.

## Grade and route choice

Select aerobic fermentation with the sugar-tolerant (osmophilic) yeast-like fungus *Aureobasidium* sp. SN-G42 (1–3). Mitsubishi Kasei and Nikken Chemicals document the route from refined glucose to washed, dried crystals in one experiment (1, Example 2). The reported assay is 100%. Sales specification and residual moisture remain **OPEN**. The example supports the industrial route described in (3) but establishes no commercial plant yield.

## Overlap with the library

The [glucose syrup brief (#729)](729-glucose-syrup-dextrose.md) proposes 71 wt% dry substance (DS) and 95.5% glucose on DS. Adopt 71% DS (**ASSUMED**) and require 96.8% glucose on DS, with the balance oligosaccharides (1, Example 2, composition applied to syrup). Confirm that upstream purification can reach this purity before linking the models.

`git grep -iw erythritol -- lci/open` found no match. A glucose search found `glucose-corn-wet-milling` in `lci/open/chemicals-feeds-c1.yaml`, a Tier-0 estimate per kg of dry glucose. Apply it to glucose mass only. Pentaerythritol is a different product.

## Proposed basis and battery limits

Count inputs per kg of dry crystalline erythritol. Start with purchased syrup, water, nutrients and air. Include medium preparation, seed culture, fermentation, pasteurisation, broth clarification, softening, evaporation, chromatography, carbon treatment, ion-exchange demineralisation, vacuum concentration, cooling crystallisation, filtration, washing and drying (1, Examples 1–2). Track off-gas, wet solids, spent media, condensate, rinses and residual liquor at the gate. Exclude strain development, feed manufacture and downstream wastewater treatment.

## Operating conditions reported

In (1, Example 2), the production medium contained 400 g/L glucose. At 35 °C glucose was exhausted after 95 h. Clarified liquor contained 213 g/L erythritol and 17.5 g/L glycerol. Glycerol accounted for 17.5 / (213 + 17.5) = 7.6% by mass of those two polyols. Ribitol and its share are **OPEN**. The initial production volume is missing, so the two concentrations alone cannot establish mass yield.

For a separate SN-G42 run, (2, Example 27, 39.5% glucose row) reports 46.8% erythritol on consumed glucose. Transferring that yield to the syrup case is **ASSUMED**.

## Material losses from clarification to dry crystals

All batch figures below come from (1, Example 2). The clarified feed contains approximately 19.9 × 213 / 1000 = 4.24 kg erythritol. Only 2.40 kg leaves in dry crystals. **About 1.84 kg remains outside the product**, predominantly in the crystallisation and finishing section.

| Operation | Erythritol leaving the product stream |
| --- | --- |
| Biomass separation | Entrained broth in wet cells **OPEN**. The 4.24 kg basis starts after this loss. |
| Softening, first evaporation and chromatography | Chromatographic loss 0.1% by difference from reported 99.9% recovery. Collected fraction contains 36.3 × 116 / 1000 = 4.21 kg. Rounded volumes and assays preclude assigning the full apparent difference to rejects. |
| Activated carbon, ion exchange and vacuum concentration | Retention on carbon, resin rinses and evaporator entrainment **OPEN**. Concentrate reaches 61 wt% solids. |
| Crystallisation, filtration and washing | Reported dry crop recovery is 57% of erythritol in concentrate. The remaining 43% includes finishing losses. Split between mother liquor and wash water **OPEN**. |
| Mother liquor recycle | **ASSUMED** single crop with all liquor exported. For recycle, count only the purge as a net liquor loss. Purge rate and glycerol accumulation **OPEN**. |
| Drying | Dust and equipment residues **OPEN**. Already included in the dry crop balance. |

### Sugar demand

Clarified-to-dry recovery is 2.40 / 4.24 = 0.566. With **ASSUMED** complete glucose consumption, zero cell-cake loss and negligible seed sugar, the screening estimate is **1 / (0.468 × 0.566) = 3.78 kg dry glucose per kg dry erythritol**, or 3.78 / (0.71 × 0.968) = 5.50 kg syrup. The 57% crop recovery is already included. Seed demand and cake losses would increase the estimate.

## Open points

**Hazards — Not assessed.** Review crystal dust and cleaning-in-place (CIP) chemicals. Capacity, utility duties and cleaning requirements are **OPEN**.

## Next deliverable

Close a single batch balance with measured seed and production charges, wet cake, column rejects, mother liquor, wash filtrate and dryer catch. Compare single-pass recovery with a recycle case constrained by glycerol and residual sugars before sizing evaporation or estimating utilities.

## Source register

1. [US 4,906,569, Examples 1–2](https://patents.google.com/patent/US4906569A/en). Public US patent. Process facts and measurements only.
2. [US 5,036,011, Example 27](https://patents.google.com/patent/US5036011A/en). Public US patent. Strain and yield facts only.
3. [EP 0525659 B1, description of conventional production](https://patents.google.com/patent/EP0525659B1/en). Public European patent. Route and organism facts only.

No patent text or figures reproduced. [Kirk-Othmer](https://doi.org/10.1002/0471238961.1921070112012319.a01.pub2) and [Ullmann’s](https://doi.org/10.1002/14356007.a25_413.pub3) are licensed scope pointers only. Neither was accessed or used for values.
