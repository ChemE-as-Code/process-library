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
Wiley links a [later revision](https://doi.org/10.1002/0471238961.0315211302150919.a01.pub2).
Edition mapping and full manufacturing
sections remain **OPEN**. No design values come from the encyclopedia.

The [US International Trade Commission, publication 2733, Manufacturing Process](https://www.usitc.gov/publications/701_731/pub2733.pdf#page=24)
documents historical commercial use of the Perkin reaction followed by purification.
Its narrative names acetic acid. For the actual charge use
[US 2,204,008 A, example 2](https://patents.google.com/patent/US2204008A/en),
which explicitly charges acetic **anhydride** and collects acetic **acid** overhead.
This is a laboratory reference for tracing streams. Neither source establishes
that the supplier uses this process.

## Gate-to-gate boundary

Start with purchased salicylaldehyde, acetic anhydride, anhydrous sodium acetate,
nickel(II) chloride, water and benzene. Include heating, cooling, electricity and
vacuum service. Exclude feed manufacture, packaging, distribution and downstream
waste treatment. Utility quantities are **OPEN**.

1. Heat the aldehyde and anhydride with the two salts in a batch reactor and
   condense the acid overhead. Example 2 reports 42 g of acid collected.
2. Cool, add water, separate phases and extract with benzene. Fractionate under
   vacuum. The example isolates 44 g of coumarin from 61 g of aldehyde
   (60.1% theoretical yield) and an 8 g cut containing aldehyde and its acetate.
3. **ASSUMED** cool the product fraction to crystallise and test before release.
   The reported yield ends at distillation. Crystal recovery, odour acceptance,
   residual benzene and nickel, and any further polishing are **OPEN**.

### Stream destinations

The following dispositions are **ASSUMED** for screening.

| Stream | Destination |
| --- | --- |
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
