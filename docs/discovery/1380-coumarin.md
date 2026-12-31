# Coumarin for fragrances

[Issue #1380](https://github.com/ChemE-as-Code/process-library/issues/1380) ·
[coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent #306](https://github.com/ChemE-as-Code/process-library/issues/306) · P3

**Unreviewed discovery brief.** Discovery priority remains pending. Deployment of the
specific recipe below is **OPEN**. No process ID or calculation maturity is assigned.

## Saleable product

Use **1 tonne of unpacked synthetic coumarin crystals at the factory gate** as the
comparison basis (**ASSUMED**). Target the [Ventós product specification](https://www.ventos.com/en/producto/2507/COUMARIN/223)
for coumarin (CAS 91-64-5, C₉H₆O₂), white crystals at 20 °C with a gas chromatography
assay above 99%. The assay alone does not establish a mass fraction. Exclude botanical
extracts, substituted coumarins and finished perfume blends.

## Evidence for the route

The public abstract of [Kirk-Othmer, Coumarin, 4 December 2000](https://doi.org/10.1002/0471238961.0315211302150919.a01)
identifies fragrance use and salicylaldehyde as a commercial starting material.
The full manufacturing sections remain **OPEN**. No design values come from the encyclopedia.

The [US International Trade Commission, publication 2733, Manufacturing Process, PDF p. 24, footnote 7](https://www.usitc.gov/publications/701_731/pub2733.pdf#page=24)
documents historical commercial use of the Perkin reaction followed by purification.
Its narrative names acetic acid. For the actual charge use
[US 2,204,008 A, example 2](https://patents.google.com/patent/US2204008A/en),
which explicitly charges acetic **anhydride** and collects acetic **acid** overhead.
This is a laboratory reference for tracing streams. Neither source establishes
that the supplier uses this process.

## Gate-to-gate boundary

Start with purchased salicylaldehyde, acetic anhydride, anhydrous sodium acetate,
nickel(II) chloride, water, benzene and methanol. Include heating, cooling, electricity and
vacuum service. Exclude feed manufacture, packaging, distribution and downstream
waste treatment. Utility quantities are **OPEN**.

1. Heat the aldehyde and anhydride with the two salts in a batch reactor and
   condense the acid overhead. Example 2 reports 42 g of acid collected.
2. Cool, add water, separate phases and extract with benzene. Recover the benzene.
3. Distil crude coumarin twice, then crystallise once from methanol and water
   and centrifuge, following the Rhone-Poulenc sequence in USITC footnote 7.
   Solvent charges, cut sizes and recoveries are **OPEN**.
4. **ASSUMED** Dry the centrifuge cake and test before release. Drying conditions,
   odour acceptance and limits for residual solvents and nickel are **OPEN**.

For comparison, patent example 2 ends with vacuum fractionation. It reports
44 g of coumarin from 61 g of salicylaldehyde and an 8 g cut containing aldehyde
and its acetate. The 1:1 stoichiometry gives 73.0 g theoretical coumarin
(61 × 146.14 / 122.12), so the rounded masses imply 60.3% versus the patent's
60.1%. This yield does not include commercial finishing losses.

### Stream destinations

The following dispositions are **ASSUMED** for screening.

| Stream | Destination |
| --- | --- |
| Centrifuge cake | Send to the dryer, then test the dry crystals for release. |
| Mother liquor and dryer condensate | Recover methanol by distillation for reuse in crystallisation. Send aqueous bottoms to treatment and track dissolved coumarin losses. |
| Methanol makeup and losses | Purchase makeup to replace methanol in purges, wastewater, dryer exhaust and recovery vents. Send solvent purges to organic waste treatment and account for air emissions separately. All quantities are **OPEN**. |
| Released crystals | Sole saleable output |
| Condensed acid | Segregate for off-site recovery as waste. Purity and buyer are **OPEN**, so assign no co-product credit. |
| Aldehyde and acetate cut | Send to organic waste in the single-pass case. The patent claims describe recycle, but example 2 gives no steady-state purge. |
| Benzene | Recover internally by distillation and purchase makeup. Count solvent purge, aqueous losses and vent emissions separately. |
| Aqueous phase | Send acetate-bearing water to treatment. Track nickel across this stream and residues until partition data are available. |
| Heavy ends and rejected product | Send to organic waste treatment. |

Before scaling, obtain a plant balance covering solvent recovery, nickel fate,
acid quality and isolation losses, plus a review of alternatives to benzene and
the nickel additive. Gross flask charges cannot establish net purchases per tonne
of released crystals.
