# Tungsten refining from scheelite concentrate to ammonium paratungstate

**Unreviewed discovery brief** for [#1263](https://github.com/ChemE-as-Code/process-library/issues/1263), [coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174) and [parent #306](https://github.com/ChemE-as-Code/process-library/issues/306). Maturity and review are **not assessed**. No process ID is reserved.

Select soda pressure digestion followed by solvent extraction and evaporative crystallisation. This connects the concentrate and powder briefs without charging either for the other's operations. Industrial deployment of this specific combination remains **unverified**.

## Four product gates

| Gate | Reference boundary | Handoff |
| --- | --- | --- |
| Purchased scheelite concentrate | Inlet only | Match [#800](800-tungsten-concentrate.md) at 65 mass % WO₃ equivalent on dry solids and 3% moisture on receipt. Mining and concentration stay upstream. |
| Ammonium paratungstate (APT) | Inside through filtration, washing and drying | Functional unit of 1,000 kg crystalline (NH₄)₁₀W₁₂O₄₁·5H₂O, **ASSUMED** 100% formula grade with no free moisture, calculated 704.26 kg W. Commercial impurity limits **OPEN**. |
| Tungsten metal powder | Outside, separate hydrogen reduction variant below | Stop at unconsolidated W before carburisation and ready-to-press blending in [#1027](1027-hard-materials.md). |
| Alloy product | Outside | Ferrotungsten can branch directly from concentrate [1]. Define a separate tapped alloy assay and furnace balance. Cemented carbide sintering belongs to [#1609](1609-cemented-carbides.md). |

The pentahydrate notation in [1] counts the same atoms as 5(NH₄)₂O·12WO₃·5H₂O in #1027. Its calculated 1,218 kg APT demand therefore takes 1.218 functional units before any handling loss. Adding the powder variant to that brief would count reduction twice.

## Route and reaction basis

BGS [1] distinguishes carbonate pressure leaching of scheelite from caustic digestion of wolframite. Mechanical action in the scheelite autoclave disrupts scale that can isolate the grains. Caustic pressure digestion with mechanical activation also accommodates mixed minerals, but switching to wolframite changes both the #800 feed and the filter cake from calcium carbonate to iron and manganese solids. For wolframite, Shen et al. [3] report atmospheric digestion at 75–145 °C with at least 10 mol/L NaOH or pressure digestion at 135–255 °C with 1.25–3.75 mol/L NaOH. Their 180–310 °C range for scheelite-bearing feed involves mixed alkali and cannot set the soda-only temperature.

Filter and wash the leach cake, precipitate contaminants including Mo as needed and filter again. Transfer W from clarified liquor into an organic phase, strip into aqueous ammonia and return the organic phase. Evaporate, collect crystals and bleed mother liquor to control impurities. Route ammonia-bearing vapour to recovery. Resin exchange is an alternative to the organic circuit [1].

**Calculated ideal reactions.** The acid and amine cycle is **ASSUMED** for bookkeeping. R₃N denotes a tertiary amine. Actual polytungstate speciation, loading and acid demand are **OPEN**.

- Soda digestion gives CaWO₄ + Na₂CO₃ → Na₂WO₄ + CaCO₃.
- Caustic comparison gives MWO₄ + 2 NaOH → Na₂WO₄ + M(OH)₂ for divalent Fe or Mn.
- Extraction gives Na₂WO₄ + H₂SO₄ + 2 R₃N → (R₃NH)₂WO₄ + Na₂SO₄.
- Stripping gives (R₃NH)₂WO₄ + 2 NH₃ → (NH₄)₂WO₄ + 2 R₃N.
- Crystallisation gives 12 (NH₄)₂WO₄ → (NH₄)₁₀W₁₂O₄₁·5H₂O + 14 NH₃ + 2 H₂O.

## Calculated balance and digestion sensitivity

**ASSUMED** all W enters as scheelite. Vary the dissolved fraction d from 98% to 94% to test incomplete digestion. Recover 98% of dissolved W in crystals in both cases, assigning all other dissolved W to the net bleed as ammonium tungstate. Assume zero W in purification cake and raffinate, complete capture and reuse of crystallisation ammonia, and no excess reagents. These are scenario inputs, not measured efficiencies.

Use a = 1,000 / 3,132.5 kmol APT [2], n = 12a / 0.98 kmol dissolved W, f = n / d kmol feed W and m = 231.84f / 0.65 kg dry feed. Factors below are rounded formula masses in kg/kmol (**ASSUMED** calculation constants). Evaluate before rounding.

| Per functional unit (kg unless indicated) | Calculation | d = 98% | d = 94% |
| --- | --- | ---: | ---: |
| Overall W recovery | 0.98d | 96.04% | 92.12% |
| Dry concentrate | m | 1,422.70 | 1,483.24 |
| Water with concentrate | 3m / 97 | 44.00 | 45.87 |
| W entering | 183.84f | 733.29 | 764.50 |
| W in digestion cake | 183.84(f − n) | 14.67 | 45.87 |
| W in bleed | 183.84 × 0.02n | 14.37 | 14.37 |
| W in APT | 183.84 × 12a | 704.26 | 704.26 |
| Soda consumed | 105.99n | 414.31 | 414.31 |
| Pure sulfuric acid | 98.08n | 383.39 | 383.39 |
| Sodium sulfate in raffinate | 142.04n | 555.23 | 555.23 |
| Gross NH₃ to strip | 34.06n | 133.14 | 133.14 |
| NH₃ released and recovered | 17.03 × 14a | 76.11 | 76.11 |
| Fresh NH₃ | 17.03(2n − 14a) | 57.03 | 57.03 |
| Reaction water formed | 18.015 × 2a | 11.50 | 11.50 |
| Added slurry water | 2m − 3m / 97 | 2,801.40 | 2,920.60 |

W closes **by construction** with zero unrounded residual. Rounded base outputs exceed input by 0.01 kg. Lower digestion adds 60.54 kg dry feed but leaves dissolved throughput fixed, so theoretical soda consumption stays constant. Actual soda charge could increase with gangue and residual alkalinity.

Slurry water uses an **ASSUMED** ratio of two kg total water per kg dry concentrate before soda addition and no recycle to digestion. Total fresh water remains **OPEN** pending wash ratios, reagent dilution, cake moisture, evaporation and condensate return. Other open residuals include impurity solids, purification reagents, solvent losses and nitrogen in vents and drains. Each kg of unrecovered vapour NH₃ adds one kg to makeup absent other returns.

## Separate powder variant

For a yellow oxide intermediate [1], calculated ideal decomposition gives (NH₄)₁₀W₁₂O₄₁·5H₂O → 12 WO₃ + 10 NH₃ + 10 H₂O, followed by WO₃ + 3 H₂ → W + 3 H₂O. At complete recovery the same tonne of APT yields 704.26 kg powder and consumes 36a × 2.016 = 23.17 kg H₂. This bypasses the blue oxide intermediate of #1027. Powder size, gas excess, drying, purge and recycle remain **OPEN**.

## Operating gaps and hazards

**OPEN** for both cases are grind size, autoclave temperature, pressure and residence time, purification and extraction pH, phase ratios, evaporator pressure, dryer and furnace temperatures, steam per tonne and electricity per tonne. Obtain measured evaporation and heat recovery, mill and pump loads and separate furnace duties before estimating utilities.

Screen for hot alkaline slurry release and scale plugging, acid mixing heat, solvent fire and ammonia inhalation and eye injury [4]. Quantify scrubber slip and ammoniacal blowdown separately from sulfate raffinate. Test carbonate cake and impurity sludge for leachable metals before selecting disposal or retreatment. The powder variant adds hydrogen ignition and fine dust hazards. Containment, relief and emissions controls need site review.

## Library links and evidence needed

Producer folders checked under processes/ include `soda-ash-1`, `sulfuric-acid-1` and `ammonia-1`, with `chlor-alkali-1` for alternative caustic supply and `hydrogen-1` for powder. Confirm delivery concentrations. Before starting a folder, obtain a named refinery campaign with paired feed and product assays, measured W splits including washes and purges, reagent charges, a water and ammonia reconciliation and metered utilities.

## Source register

1. [British Geological Survey, Tungsten profile](https://nora.nerc.ac.uk/id/eprint/17445/1/tungstenProfile%5B1%5D.pdf). Read p. 9 Processing, p. 10 Hydrometallurgy and Pyrometallurgy and p. 11 Specification, APT entry. Route distinctions and formula only. Treat as copyrighted, no republication rights assumed.
2. Repository briefs linked above, read #800 boundary table and #1027 APT mass calculation and route comparison. Internal consistency inputs under repository licences. #1609 is a navigation link only.
3. [Shen et al., Thermodynamics of tungsten ores decomposition process options](https://acris.aalto.fi/ws/portalfiles/portal/30345785/CHEM_Shen_et_al_Thermodynamics_of_Tungsten_2018_Extraction.pdf). Read PDF p. 2, introduction, discussion of references 7–9. Secondary operating ranges only, underlying studies unchecked. Copyright retained, facts only.
4. [NIOSH Pocket Guide, Ammonia](https://www.cdc.gov/niosh/npg/npgd0028.html). Read Exposure Routes and Symptoms. US government hazard facts only, no third-party material reused.
