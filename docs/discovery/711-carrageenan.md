# Carrageenan from dried red seaweed

**Defined brief for [#711](https://github.com/ChemE-as-Code/process-library/issues/711)** from the [encyclopedia review (#174)](https://github.com/ChemE-as-Code/process-library/issues/174). Commercial production is established (A). No process ID is reserved. Library maturity and review are unassessed.

## Grade and first flowsheet

Select **semi-refined κ-carrageenan**, targeting processed Eucheuma seaweed (PES) powder. Start with baled, dried *Kappaphycus alvarezii*, a predominantly κ source (A). Farming, harvest and initial drying are upstream. End at the sifted powder bin before blending or packaging.

- **Semi-refined (A).** Inspect and rinse the whole weed, cook in aqueous KOH, drain, wash out alkali and solubles, chop, dewater, dry in a closed hot-air dryer, mill and sift. Alkali promotes formation of 3,6-anhydrogalactose and improves gel strength. Potassium keeps the κ polymer gelled within the tissue. Cellulose remains in the powder. Trial an unbleached grade under hygienic conditions and verify colour and microbial counts before accepting this boundary.
- **Refined (A).** Wash and extract in hot alkaline water to modify and dissolve the polymer. Filter hot to reject cell walls. For κ, gel with KCl and press out water. Alternatively precipitate with isopropanol, separate and press the coagulum and recover solvent. Dry and mill either recovered solid. Compare routes on recovered polymer per dry feed after assaying both powders. Retained tissue increases semi-refined powder yield even at equal polymer recovery.

Use B as a screening specification for PES. Target at most 12% loss on drying (105 °C to constant mass), 15–30% total ash on the dry basis after the prescribed alcohol wash, and viscosity of at least 5 mPa·s at 75 °C in a 1.5% preparation (Brookfield LVF, spindle 1, 30 rpm, following B). Release also requires the remaining purity and microbiological checks and buyer approval.

## Screening balance

**Semi-refined only, per 1,000 kg of dry PES solids.** All inputs and splits below are **ASSUMED** trial conditions pending boundary verification. Track polymer as dry carrageenan equivalents including associated counterions. Lump reaction products into dry solids and neglect net reaction water, cook evaporation and handling losses. This screen cannot predict ash or viscosity.

- Take feed at 20% moisture by mass and 50% carrageenan on dry matter. For 900 kg polymer equivalents in the powder at 90% recovery, dry weed demand is 900 / (0.50 × 0.90) = 2,000 kg. Bales weigh 2,000 / 0.80 = 2,500 kg. The other 100 kg of powder solids are retained non-polymer matter.
- Charge 5 kg of 5 wt% KOH liquor per kg dry weed once through. The 10,000 kg bath takes 500 kg KOH equivalent and 9,500 kg water. With 50 wt% purchased caustic use 1,000 kg solution plus 9,000 kg dilution water. Allow 4 kg rinse and wash water per kg dry weed, drained separately from the cook. No separate extraction water is needed.
- Drain washed chips to 25% solids. Dryer feed water is 1,000 / 0.25 − 1,000 = 3,000 kg. At 10% final moisture, powder weighs 1,000 / 0.90 = 1,111.1 kg. Evaporate 3,000 − 111.1 = 2,888.9 kg.
- Combined drains carry 100 kg lost polymer, 900 kg other weed residue and 500 kg alkali equivalent, including salts formed. Water to drains is 500 + 9,500 + 8,000 − 3,000 = 15,000 kg. No separate cellulose cake leaves this route.

| Boundary stream | Dry solids (kg) | Water (kg) |
| --- | ---: | ---: |
| In · baled weed | 2,000 | 500 |
| In · prepared cook liquor | 500 | 9,500 |
| In · rinse and wash | 0 | 8,000 |
| **Total in** | **2,500** | **18,000** |
| Out · PES powder | 1,000 | 111.1 |
| Out · spent liquor, washes and drainage | 1,500 | 15,000 |
| Out · dryer vapour | 0 | 2,888.9 |
| **Total out** | **2,500** | **18,000** |

## Minimum heat and utilities

**ASSUMED** cold start at 25 °C, cook at 80 °C, effective heat capacity 4.0 kJ/(kg·K) for the wet charge and water latent heat 2.3 MJ/kg. Assume rinsing leaves bale mass unchanged.

- Cook heating requires (10,000 + 2,500) × 4.0 × 55 = 2.75 GJ after unit conversion.
- Dryer evaporation requires 2,888.9 × 2.3 = 6,644 MJ. Combined minimum for these two loads is about 9.4 GJ per tonne of PES solids before heat recovery.

Size steam and hot-air supply only after measuring holding losses, chip heating and exhaust conditions. Meter electricity for chopping, pumps, fans and milling. Refined gel pressing changes the dryer inlet moisture. Alcohol precipitation adds solvent distillation and condenser cooling (A). Quantifying the difference requires extract concentration, solvent ratio, recycle purity and press cake moisture.

## Library interfaces

Reuse washing, alkaline contacting, drying and milling concepts from [alginates](709-alginates.md). The refined alternative also shares hot extraction, filtration, gelation and pressing with [agar](712-agar.md), with κ-specific salt and temperature controls. Use `potassium-hydroxide-1` for KOH supply and `chlor-alkali-1` for the NaOH extraction alternative. Link solvent makeup to `isopropanol-1`. Evaluate `wwtp-*` treatment after screening, pH adjustment and a salinity check.

## Open points

- Assay representative bales for moisture, salts, debris and κ content. Test treated lots against B and determine whether bleaching or additional microbial control is needed.
- Measure polymer recovery across cooking and washing, alkali consumption, bath reuse and chip drainage in a pilot run.
- Characterise drain flows, pH, potassium, sulfate, suspended solids and chemical oxygen demand. Establish a disposal or reuse route for screened residue and, for refined production, filter cake.

## Source register

- **A.** D. J. McHugh, FAO, [A guide to the seaweed industry, chapter 7](https://www.fao.org/4/y4765E/y4765e0a.htm), especially the production routes. Publicly accessible FAO publication. Industrial facts paraphrased only.
- **B.** FAO/WHO JECFA, [Processed Eucheuma Seaweed](https://www.fao.org/fileadmin/user_upload/jecfa_additives/docs/Monograph1/Additive-353.pdf), purity criteria and tests. Publicly accessible specification. Only factual limits and method details used. No redistribution rights assumed for either publication.
- [Kirk-Othmer chapter](https://doi.org/10.1002/0471238961.0721131902010918.a01.pub2). Licensed reference pointer only. No data or text used.
