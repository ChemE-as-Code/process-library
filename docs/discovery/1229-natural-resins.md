---
stage: design-brief/v1
issue: 1229
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: bio-based-chemicals
family_note: ''
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: absent
---
# Natural resins · gum rosin from pine oleoresin

[Issue #1229](https://github.com/ChemE-as-Code/process-library/issues/1229) · tracker #174 · parent #306 · P3 · unreviewed.
No process ID reserved. Calculation maturity not assessed.

Select **gum rosin** as the reference product and bulk gum turpentine as the joint product.
The [US EPA development document on gum and wood chemicals](https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=200180WL.TXT)
(§III, industry segments and process descriptions, printed pages throughout) supplies the historical
US plant counts, feed assay and separation sequence below. Current capacity and deployment
of the specific grade pair remain **OPEN**.

| Route | Commercial evidence in the EPA survey | Decision |
|---|---|---|
| Gum rosin | Seven plants (p. 27) processing tapped gum for rosin and turpentine | Select. Both products can be tracked from one delivered feed assay. |
| Tall-oil rosin | Twelve operating tall oil distilleries (p. 28) using kraft-derived feed | Leave soap recovery and crude tall oil fractionation to [#810](810-tall-oil.md) at the `kraft-pulp-1` interface. |
| Wood rosin | Five plants (p. 27) in the stump processing segment | Separate candidate. Chipping, solvent extraction and solvent recovery require a different inventory. |

**Reuse.** [FAO, *Gum naval stores*](https://www.fao.org/4/v6460e/v6460e.pdf)
is all rights reserved. Use only facts in our own words. Official US federal
employee work in the EPA document is public domain in the US. Under
[EPA copyright policy](https://www.epa.gov/system/files/documents/2023-02/posting_copyrighted_works_on_epa_website_policy.pdf),
contractor and third-party material may have separate rights. We paraphrase
EPA findings and cite the diagram without reproducing it.

## Refinery gate

Forest tapping, collection and transport end before receipt of crude pine oleoresin.
Follow EPA §III (p. 30 and Figure III-1, p. 31) and FAO ch. 3 (p. 26).
Dilute melted gum with recycled turpentine from a previous batch before
filtration. EPA shows the addition between melter and filter. FAO reports
30–40% turpentine in the diluted feed. At steady inventory this internal
recycle leaves the net balance unchanged. For iron removal, optionally add
oxalic acid before filtration (FAO, 0.6–1.2 kg per tonne of crude gum).
Screen and filter
out bark and grit, wash with hot water and settle out the dirty aqueous phase.
Steam-strip the cleaned gum with indirect heating and direct steam injection.
Condense the overhead and decant the turpentine from the condensate. Dry the
turpentine with salt (FAO p. 26, dose **OPEN**) and collect the waste brine
(EPA p. 30). Draw molten
rosin from the still, sample, cool and grade it. Stop at graded bulk rosin, bulk oil,
filter cake and separated waste streams. Exclude packaging, waste treatment,
pinene fractionation and chemical modification.

## Screening balance

Basis of one tonne of graded gum rosin. EPA (p. 30) gives approximately 68 wt% rosin and
20 wt% turpentine in delivered gum. The remaining 12% is *calculated* by difference.
FAO (ch. 3, p. 24) instead estimates 70% rosin, 15% turpentine and 15%
debris plus water. Retain EPA’s 68/20/12 for consistency with the US plant
survey and flow diagram used to define this route. Test the lower FAO oil
content separately below.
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

*Calculated* total in and out is 1,850 kg each for the listed streams.
This excludes minor inputs (oxalic acid and drying salt) and corresponding
waste increments, including brine. Indirect heating and cooling circuits
exchange no mass with the batch. Measured steam demand, heat duty and wet cake assay
are **OPEN**. The *calculated* saleable mass split is 77.52% rosin and 22.48% oil.
Under [system model §2](../system-model.md#2-multi-functionality), subdivide finishing
first. For shared duties check physical allocation, including exergy at different
outlet states. If none applies, use mass unless the price ratio per kg exceeds
five, then use economic allocation. Prices and final allocation are **OPEN**.

### FAO feed sensitivity

With the same losses, *calculated* gum demand is 1,020 / 0.70 ≈ 1,457 kg
per tonne of rosin and saleable oil is 0.15 × (1,020 / 0.70) − 10 ≈ 209 kg,
versus 1,500 and 290 kg respectively. Dividing each product by their combined
mass gives about 82.7% rosin and 17.3% oil versus 77.5% and 22.5%.
At the #1712 composition and recovery below, the 1,088 kg α-pinene charge
implies 1,088 / (0.60 × 208.57) ≈ 8.7 tonnes of associated rosin versus
6.25 tonnes. As a check, FAO (p. 27) reports US yields of about 700 kg rosin
and 140 kg turpentine per tonne of resin, or 1,000 × 140 / 700 ≈ 200 kg oil
per tonne of rosin, close to the FAO case.

## Sale targets and downstream handoffs

- **[Rosin derivatives #1676](1676-rosin-derivatives.md)** · **ASSUMED** WW colour,
  acid number 170 mg KOH/g and ring-and-ball softening point 78 °C. FAO’s specifications
  appendix gives 160–170 mg KOH/g for better rosins and a usual softening
  range of 70–80 °C. The selected acid number tops the 160–170 range.
  For a gum-feed
  variant, use the monobasic resin acid lump in #1676. With equivalent mass 302 g/mol
  and KOH molar mass 56.1 g/mol (rounded modelling inputs, **ASSUMED**),
  *calculated* neutral fraction is 1 − 170 × 302 / 56,100 = 8.5 wt%.
  This treats all non-titratable mass as inert. The estimate is close to
  FAO’s quality threshold (above about 10% unsaponifiables indicates poorer
  quality). Modelled neutrals only approximate measured unsaponifiables.
  Independent neutrals assay and
  grade certificate remain **OPEN**. Preserve the tall-oil reference case in #1676.
- **[Pine oil #1712](1712-pine-oil-terpineol.md)** · adopt the slash pine
  (*P. elliottii*) split reported by [FAO, specifications appendix after Table 7](https://www.fao.org/4/v6460e/v6460e.pdf)
  as an **ASSUMED** bulk oil target of 60 wt% α-pinene, 30 wt% β-pinene and
  10 wt% other terpenes (*calculated* remainder). The 290 kg oil thus contains
  *calculated* 174 kg α-pinene before fractionation. At perfect recovery
  (**ASSUMED**), the 1,088 kg charge in #1712 requires *calculated* 6.25 tonnes
  of associated rosin production. Route oil through #1264 and isolation through
  #1254 before supplying the purified cut. Actual composition, purity and cut
  recovery are **OPEN**. Count the bulk oil only once across these boundaries.
