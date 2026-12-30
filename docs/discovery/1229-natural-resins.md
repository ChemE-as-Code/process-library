# Natural resins · gum rosin from pine oleoresin

[Issue #1229](https://github.com/ChemE-as-Code/process-library/issues/1229) · tracker #174 · parent #306 · P3 · unreviewed.
No process ID reserved. Calculation maturity not assessed.

Select **gum rosin** as the reference product and bulk gum turpentine as the joint product.
The [US EPA development document on gum and wood chemicals](https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=200180WL.TXT)
(§III, industry segments and process descriptions, especially p. 30) supplies the historical
US plant counts, feed assay and separation sequence below. Current capacity and deployment
of the specific grade pair remain **OPEN**.

| Route | Commercial evidence in the EPA survey | Decision |
|---|---|---|
| Gum rosin | Seven plants processing tapped gum for rosin and turpentine | Select. Both products can be tracked from one delivered feed assay. |
| Tall-oil rosin | Twelve operating tall oil distilleries using kraft-derived feed | Leave soap recovery and crude tall oil fractionation to [#810](810-tall-oil.md) at the `kraft-pulp-1` interface. |
| Wood rosin | Five plants in the stump processing segment | Separate candidate. Chipping, solvent extraction and solvent recovery require a different inventory. |

## Refinery gate

Forest tapping, collection and transport end before receipt of crude pine oleoresin.
For a reference batch (**ASSUMED**), heat the gum to a flowing melt, screen and filter
out bark and grit, wash with hot water and settle out the dirty aqueous phase.
Steam-strip the cleaned gum with indirect heating and direct steam injection.
Condense the overhead and decant the turpentine from the condensate. Draw molten
rosin from the still, sample, cool and grade it. Stop at graded bulk rosin, bulk oil,
filter cake and separated waste streams. Exclude packaging, waste treatment,
pinene fractionation and chemical modification.

## Screening balance

Basis of one tonne of graded gum rosin. EPA gives approximately 68 wt% rosin and
20 wt% turpentine in delivered gum. The remaining 12% is *calculated* by difference.
**ASSUMED** split of that remainder into 10% water and 2% debris on total feed.
For a simple loss sensitivity, **ASSUMED** retention of 20 kg rosin in cake and
10 kg oil loss per tonne of product. These are scenario inputs pending plant assays.

| Stream | kg per tonne rosin | Basis |
|---|---:|---|
| In · delivered gum | 1,500 | *calculated* (1,000 + 20) / 0.68, including 300 oil, 150 water and 30 debris |
| In · wash water | 150 | **ASSUMED** |
| In · direct steam | 200 | **ASSUMED** |
| Out · gum rosin | 1,000 | Reference basis |
| Out · gum turpentine | 290 | *calculated* 300 less 10 |
| Out · filter cake | 50 | *calculated* debris plus retained rosin, **ASSUMED** dry |
| Out · wash effluent | 300 | *calculated*, **ASSUMED** all feed water leaves with wash water |
| Out · receiver water | 200 | *calculated*, **ASSUMED** complete steam condensation |
| Out · unrecovered oil | 10 | **ASSUMED**, split between vents and wastewater **OPEN** |

*Calculated* total in and out is 1,850 kg each. Indirect heating and cooling circuits
exchange no mass with the batch. Measured steam demand, heat duty and wet cake assay
are **OPEN**. The *calculated* saleable mass split is 77.52% rosin and 22.48% oil.
Under [system model §2](../system-model.md#2-multi-functionality), subdivide finishing
first. For shared duties check physical allocation, including exergy at different
outlet states. If none applies, use mass unless the price ratio per kg exceeds
five, then use economic allocation. Prices and final allocation are **OPEN**.

## Sale targets and downstream handoffs

- **[Rosin derivatives #1676](1676-rosin-derivatives.md)** · **ASSUMED** WW colour,
  acid number 170 mg KOH/g and ring-and-ball softening point 78 °C. For a gum-feed
  variant, use the monobasic resin acid lump in #1676. With equivalent mass 302 g/mol
  and KOH molar mass 56.1 g/mol (rounded modelling inputs, **ASSUMED**),
  *calculated* neutral fraction is 1 − 170 × 302 / 56,100 = 8.5 wt%.
  This treats all non-titratable mass as inert. Independent neutrals assay and
  grade certificate remain **OPEN**. Preserve the tall-oil reference case in #1676.
- **[Pine oil #1712](1712-pine-oil-terpineol.md)** · adopt its slash pine scenario
  as an **ASSUMED** bulk oil target of 60 wt% α-pinene, 30 wt% β-pinene and
  10 wt% other terpenes (*calculated* remainder). The 290 kg oil thus contains
  *calculated* 174 kg α-pinene before fractionation. At perfect recovery
  (**ASSUMED**), the 1,088 kg charge in #1712 requires *calculated* 6.25 tonnes
  of associated rosin production. Route oil through #1264 and isolation through
  #1254 before supplying the purified cut. Actual composition, purity and cut
  recovery are **OPEN**. Count the bulk oil only once across these boundaries.
