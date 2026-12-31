# Cyanuric acid from urea in sulfolane

**Unreviewed P3 discovery brief.** Maturity has not been assessed. No process ID is reserved.
[Candidate #1320](https://github.com/ChemE-as-Code/process-library/issues/1320) ·
[Coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[Parent #306](https://github.com/ChemE-as-Code/process-library/issues/306)

## Product and buyer

Select crystalline cyanuric acid, CAS 108-80-5, nominal 98% grade with a minimum assay of
97.5% by NaOH titration (A). Cyanuric and isocyanuric acid describe the enol and keto
tautomers of the same product. Proton transfer between oxygen and ring nitrogen changes
the bond arrangement but preserves C₃H₃N₃O₃. A lists both names against the trione structure.

The functional unit is **1,000 kg of unpackaged solid at dryer discharge**, after quality
release (ASSUMED). [Brief #1576](1576-chlorinated-isocyanurates.md) screens 604 kg of
acid per tonne of trichloroisocyanuric acid (TCCA). Treating that as active acid and
assay as mass fraction (ASSUMED), the buyer needs 604/0.98 = **616.3 kg** nominal or
604/0.975 = **619.5 kg** at the specification floor (calculated). One unit covers the
quantity. **Feed qualification remains OPEN.** Agree limits for moisture, residual
sulfolane, ammelide, ammeline and ammonium and test chlorination yield and crystal
quality. The buyer flags sensitivity to ammelide and ammonium salts.

## Route decision

The acid screen in [#937](937-cyanuric-acid-cyanuric-chloride.md) leaves two routes.
Cyanuric chloride stays with #937 and chlorinated isocyanurates with #1576.
B (col. 1) describes simply melting and heating urea as the most common method.
It also reports that solvent pyrolysis generally falls short of commercial purity,
making acid digestion customary.

- **Dry pyrolysis.** Apply urea melt to a moving bed of recycled cyanuric acid in a
  rotary kiln. B describes nitrate addition to suppress amino impurities. This avoids
  solvent recovery but requires heat transfer through solids and separation of ammonia
  from the reacting bed. If crude assay requires digestion, purchase sulfuric acid
  to hydrolyse ammelide and ammeline, filter and wash the acid crystals, and send
  ammonium sulfate liquor and washings to treatment. Digestion demand and salt load
  are OPEN.
- **Selected continuous solvent route.** C, Example 1, feeds 20 wt% urea in
  high-boiling sulfolane to a circulating crystallizer at 205 °C and 175 mmHg.
  Reduced pressure helps strip ammonia as the acid precipitates. The continuous
  example connects operating conditions to a dried product with
  0.55% total aminotriazine. C (col. 2) says digestion is generally required when
  ammelide or ammeline exceeds 1%. The total in Example 1 falls below that threshold
  for either impurity, supporting selection of this loop for screening without
  digestion. The aggregate impurity test establishes neither the split between ammelide
  and ammeline nor compliance with A. **Deployment OPEN** for this specific loop.

## Gate and stream destinations

Buy urea (possible source [urea-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/urea-1)),
sulfolane makeup, water, heat, power and cooling service. Include dissolution, heated
slurry circulation, vacuum crystallization, centrifugation and vacuum drying. Return
mother liquor to feed preparation and condensed overhead solvent to the crystallizer
(C). **No digestion acid** in this case, conditional on release testing.

For site handling, route the condenser vent in C to a closed water absorber (ASSUMED).
Recovered aqueous ammonia is a potential co-product with **no credit** pending analysis
and an offtaker. Send off-spec liquor, wash water and contaminated condensate to
nitrogen and solvent treatment, residual gas to vent control, and solvent purge,
collected fines and rejected cake to recovery or controlled disposal. Check amino
impurities in both cake and purge. Exclude input manufacture, external waste treatment,
packaging and downstream use.

## Screening balance

3 CO(NH₂)₂ → C₃H₃N₃O₃ + 3 NH₃ (balanced from the formulas, D).

ASSUMED nominal lot contains 980 kg acid and 20 kg retained water from a final cake
wash, with no nitrogen in that allowance. This simplifies the impurity inventory,
including the amino compounds observed in C. The balance covers net reaction and
product moisture before gas absorption. Circulating solvent cancels. Makeup and
losses, excess wash water and absorber flows are excluded pending measurements.

**The yield basis is ambiguous.** C, Example 1, reports 86% on urea converted.
Yet Table I (col. 6) lists 83–92% under one-pass conversion for runs 2–12,
described as repeats of Example 1. The returned liquor contains 1–8% unreacted
urea and/or biuret (col. 4).

The conservative case interprets 86% as isolated acid yield on converted urea,
assuming all fresh urea eventually reacts without purge losses. This gives
1590.61 kg fresh urea and 222.69 kg unresolved outputs. If 86% instead measures
one-pass conversion with recycle, part or all of the 222.69 kg could be recycled
urea. With high selectivity and negligible losses, fresh demand could approach
the ideal 1367.92 kg.

Calculated using D's molar masses in kg/kmol and N = 28.014 / 2 = 14.007 (calculated from E). Let n = 3 × 980 /
129.075 kmol and y be fractional yield. Urea input U = n × 60.056 / y and ammonia
associated with recovered acid A = n × 17.031. Assign U × (1 − y) to unresolved
outputs at the elemental composition of urea in aggregate. These may include extra
ammonia, lost acid and side products. Actual by-product flows are **OPEN**.

| Calculated kg per functional unit | Ideal | Conservative case |
|---|---:|---:|
| Urea in | 1367.92 | 1590.61 |
| Water in | 20.00 | 20.00 |
| Saleable solid out | 1000.00 | 1000.00 |
| Ammonia out attributable to recovered acid | 387.92 | 387.92 |
| Unresolved outputs | 0.00 | 222.69 |
| Total mass in = out | 1387.92 | 1610.61 |
| Nitrogen in = out | 638.09 | 741.96 |
| N in product | 319.04 | 319.04 |
| N in assigned ammonia | 319.04 | 319.04 |
| N in unresolved outputs | 0.00 | 103.87 |

Before rounding, mass and nitrogen residuals are zero by construction. Check mass
as U + 20 − 1000 − A − U(1 − y) and nitrogen as 2 × 14.007 × U / 60.056
less 2 × 14.007 × n and the nitrogen in unresolved outputs. Closure cannot establish
the recoverable ammonia rate.

## Before a process entry

- Review ammonia inhalation and corrosive exposure (F), loss of vacuum or cooling,
  hot solvent releases, slurry blockage, centrifuge containment and dryer dust exposure.
  Establish relief loads, gas capture performance and solvent exposure controls.
- **OPEN** plant throughput, run length, feed purity, the basis of Example 1’s 86%,
  overall yield on fresh urea,
  recycle accumulation, purge composition, solvent stability, crystal recovery,
  lot assays and wastewater loads. Obtain a component balance over sustained operation.
- **Energy OPEN.** Measure reaction and dissolution heats, circulation and evaporation
  rates, condenser load, vacuum power and cake moisture for drying duty.

## Source register

Read the following open material and repository sections.

- A. [Thermo Fisher specification 181022500](https://assets.thermofisher.com/chem-specs-pdf/retrievePdf?countryCode=cn&erp_type=CN_E1_LCD&rootSku=18102&sku=181022500),
  p. 1, identification and specification tables for identity, form and assay.
- B. [US 4093808](https://patentimages.storage.googleapis.com/pdfs/US4093808.pdf),
  cols. 1–4, digestion background, kiln description and bench examples. For molten urea
  fed onto the kiln bed, see Example 4 (col. 5) and cols. 7–8.
- C. [US 4294962](https://patentimages.storage.googleapis.com/pdfs/US4294962.pdf),
  cols. 2–6, digestion threshold, ammonia removal, solvent return, Example 1
  (col. 5, lines 10–45) and Table I (col. 6).
- D. Linked briefs above, #937 paragraph “Left for #1320” for stoichiometry and
  masses, #1576 feed specification and yield-adjusted TCCA balance tables.
- E. [Registry](https://github.com/ChemE-as-Code/process-library/blob/main/chemicals/chemicals.yaml),
  atomic weight convention and nitrogen entry.
- F. [NIOSH ammonia emergency response card](https://www.cdc.gov/niosh/ershdb/EmergencyResponseCard_29750013.html),
  health effects excerpt.

Licensed leads only, unread and no values used. [Kirk-Othmer](https://doi.org/10.1002/0471238961),
*Cyanuric and Isocyanuric Acids* (collection DOI, chapter details OPEN), and
[Ullmann, Cyanuric Acid and Cyanuric Chloride](https://doi.org/10.1002/14356007.a08_191.pub2).
