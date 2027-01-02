---
stage: design-brief/v1
issue: 1243
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: out-of-taxonomy
family_note: food processing
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: present
---
# Distilled spirits: Scotch malt spirit from pot stills

[Issue #1243](https://github.com/ChemE-as-Code/process-library/issues/1243) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent #306](https://github.com/ChemE-as-Code/process-library/issues/306)

**Unreviewed discovery brief · P3 · no process ID reserved** · calculation maturity *not assessed*.

**Recommendation: model the still house of a Scotch malt distillery. Fermented wash at 8% alcohol goes in, and bulk
new-make spirit at 70% comes out, by two batch distillations in copper pot stills. Mashing and fermentation, maturation
and packaging stay outside.**

**Main findings**

- **The route is commercial.** Highland Park in Orkney runs four steam-heated pot stills and makes about 2.5 million litres
  of alcohol a year [1, p. 3]. Its wash, low wines and spirit strengths are not published there, so ours come from sector
  sources.
- **1,000 litres of pure alcohol need about 12.7 m³ of wash** at an ASSUMED still-house recovery of 98.4%.
- **Residues far outweigh the product.** The same 1,000 litres leave 8.4 t of pot ale and 3.1 t of spent lees, against
  1.27 t of spirit. The pot ale figure agrees with a measured distillery.
- **Heat is 19 to 26 MJ per litre of alcohol**, delivered to the stills and without heat recovery. The width comes from one
  unknown: how much foreshots and feints circulate.
- **Electricity, cleaning and cooling-water make-up are OPEN.**

**ASSUMED** marks a value chosen here, *calculated* our own arithmetic, and **OPEN** a value not found. Numbers in brackets
refer to the [source register](#source-register).

| Term | Meaning here |
| --- | --- |
| % vol | Litres of ethanol per 100 litres of liquid, both at 20 °C |
| LPA | Litre of pure alcohol: 1 L of ethanol at 20 °C, 0.789 kg |
| Wash | Fermented, unfiltered malt extract with its yeast |
| Low wines | Distillate of the first still |
| Foreshots, feints | First and last fractions of the second still, distilled again with the next batch |
| Pot ale, spent lees | Liquid left in the first and in the second still |
| Draff | Wet spent grain from mashing |

## Product and feed

| Item | Reference | Basis |
| --- | --- | --- |
| Product | Malt new-make spirit, unaged and undiluted, in the spirit receiver | Malt Scotch is usually distilled twice in copper pot stills [2, p. 9] |
| Product strength | **70% vol** | The cut kept is around 70% [3, overview section]. The UK tax authority gives an average of 68–73% [4] |
| Legal limit | Below 94.8% vol | Distillation limit for Scotch whisky [2, p. 8] |
| Feed | Wash from malted barley, **8% vol** | Low end of the 8–10% reported for finished fermentation [3, overview section] |
| Low wines | **22.5% vol** | Middle of the 20–25% range [3, overview section]. The tax authority says about 25% [4] |
| Congeners | Esters, higher alcohols, aldehydes | They decide quality. Amounts and limits are **OPEN** |

**Reference quantity: 1,000 LPA in bulk new-make spirit.** At 70% vol and 20 °C that is 1,428.6 L or 1,265.1 kg of spirit,
holding 789.3 kg of ethanol. The strength must be quoted with every figure, because a litre of spirit is not a litre of
alcohol. Spirit is usually diluted to 60–70% vol before it goes into casks [2, p. 10]. That water is outside.

## Why this route

| Spirit | Main difference | Decision |
| --- | --- | --- |
| **Malt spirit** | Separated wash, two batch pot stills, all heat in the still house | **Reference.** Best open data on residues and heat |
| Grain whisky | Often fermented with its solids, then distilled in continuous columns [2, p. 10] | Second model. Close to `bioethanol-1` up to the first column |
| Bourbon | Corn-based whole mash; whole stillage goes to feed or drying, and part returns as backset [5, pp. 9.12.3-1 to 9.12.3-3] | Later case. It needs a solids and dryer model |
| Neutral spirit for vodka and gin | More rectification, to a purity limit | Later case. It shares its upstream with fuel ethanol |
| Rum | Molasses or cane juice feed | Link to sugarcane ethanol, [#1478](https://github.com/ChemE-as-Code/process-library/issues/1478) |
| Brandy | Wine feed | Link to [wine, #753](753-wine.md) |

**Deployment evidence.** Highland Park shows double distillation in steam-heated pot stills at industrial scale [1, pp. 3–4].
It does not show the strengths, cuts or recovery chosen here. The selected operating point therefore stays **unverified**.

## Boundary

| | Inside | Outside |
| --- | --- | --- |
| Upstream | Wash at 20 °C at the wash still, yeast included | Barley, [malting (#803)](803-malt.md), milling, mashing and **fermentation**, with its draff and CO₂ |
| Process | Wash still, spirit still, condensers, low wines and feints receiver, spirit receiver | Carbon treatment, flavouring, blending |
| Product | Bulk spirit in the receiver | Dilution, casks, **maturation** and its evaporation losses, **bottling and packaging** |
| Residues | Pot ale and spent lees to the gate | Evaporation to syrup, digestion, land spreading, wastewater treatment |
| Services | Steam, cooling, cleaning, power, as demands | Boiler and cooling plant, as linked utilities |

**First flowsheet.** Wash → wash still → low wines condenser → low wines and feints receiver → spirit still → spirit
condenser → spirit safe. There the stream is split: foreshots and feints return to the receiver, and the middle cut goes to
the spirit receiver.

**A cradle-to-gate inventory needs a separate wash dataset.** It would carry malt, mashing water and heat, yeast and draff.
One dataset for "wash to spirit" alone would hide most of the agricultural burden.

## Ethanol and mass balance

### Inputs

| Input | Value | Basis |
| --- | ---: | --- |
| Ethanol density at 20 °C | 0.78934 kg/L | [6, Table XLIX, p. 425] |
| New make at 70% vol | 0.88558 kg/L, 62.39% by mass | *Calculated* from [6, Table XLIX, p. 425] |
| Low wines at 22.5% vol | 0.97090 kg/L, 18.29% by mass | *Calculated* from [6, Table XLIX, p. 424] |
| Wash density | 1.00 kg/L, so 6.31% ethanol by mass | **ASSUMED**. Dissolved solids raise it above the 0.987 kg/L of plain ethanol and water |
| Ethanol left in pot ale and spent lees | 0.1% vol each, 0.079% by mass | **ASSUMED**. The first distillation stops when the distillate is below 1% vol [3, overview section], and the liquid left is weaker still |
| Vapour and handling loss | 0.5% of the ethanol in the wash, half at each still | **ASSUMED** |
| Dry solids in pot ale | 4.7% by mass | Recommended value of a review; range 3.5–7% [7, p. 7] |
| Steam into the liquid | None | Stills heated by internal coils [4] |

Densities in [6] are relative to water at 4 °C, taken here as kg/L. Strength in % vol is mass fraction × density ÷ 0.78934,
interpolated linearly between whole per cents by mass. Volume shrinks on mixing, so **volumes are never added; the balance
is closed on mass**.

### Equations

With P the spirit, L the low wines, S the spent lees, A the pot ale, W the wash (all kg) and v the total ethanol loss:

1. Spirit still, total and ethanol: L = P + S + v/2, and 0.182924 L = 789.34 + 0.000791 S + v/2.
2. Wash still, total and ethanol: W = L + A + v/2, and 0.063147 W = 0.182924 L + 0.000791 A + v/2.
3. Loss: v = 0.005 × 0.063147 W.

With P = 1,265.1 kg these five equations give the table below.

Foreshots and feints leave and re-enter the same still. At steady state they cancel, so they do not appear here. They do
appear in the heat demand.

### Result

| kg per 1,000 LPA | Total | Ethanol | Water | Dry solids |
| --- | ---: | ---: | ---: | ---: |
| **Wash still** | | | | |
| In: wash, 12.71 m³ | 12,706.8 | 802.4 | 11,511.2 | 393.2 |
| Out: low wines, 4.47 m³ | 4,339.4 | 793.8 | 3,545.6 | – |
| Out: pot ale | 8,365.4 | 6.6 | 7,965.6 | 393.2 |
| Out: vapour loss | 2.0 | 2.0 | – | – |
| **Spirit still** | | | | |
| In: low wines | 4,339.4 | 793.8 | 3,545.6 | – |
| Out: **new-make spirit**, 1.429 m³ | **1,265.1** | **789.3** | 475.8 | – |
| Out: spent lees, 3.08 m³ | 3,072.3 | 2.4 | 3,069.8 | – |
| Out: vapour loss | 2.0 | 2.0 | – | – |
| **Overall** | | | | |
| In: wash | 12,706.8 | 802.4 | 11,511.2 | 393.2 |
| Out: spirit, pot ale, spent lees, losses | 12,706.8 | 802.4 | 11,511.2 | 393.2 |

Lines may differ by 0.1 kg from rounding. **The balance closes by construction**: pot ale and spent lees come from the
equations. It is not evidence that a plant performs this way. Congeners are counted as water or ethanol, and solids carried
over in the low wines are neglected.

**Still-house recovery is 789.3 ÷ 802.4 = 98.4%.** It rests on the three ASSUMED loss figures. A plant recovery is **OPEN**.

### Check against other sources

| Per LPA | This balance | Other figure |
| --- | ---: | --- |
| Pot ale | 8.4 kg | 8.06 L, measured at Kingsbarns; 8 L recommended [7, Table 1, p. 4]. About 8.1 kg from 21,000 t at a 2.6 million LPA distillery, a personal communication [8, Introduction] |
| Spent lees | 3.1 L | About 3 L, a typical figure [9, Introduction]. 4.0 L measured at Kingsbarns, with washing water [7, Table 1, p. 4] |
| Heat released by condensing low wines | 8.7 MJ | 8.5–9.2 MJ at Highland Park, see below |

The Highland Park figure is *calculated*: 10,520 MJ per wash still run × 21 runs a week × two wash stills [1, pp. 6–7],
over 48 to 52 weeks (**ASSUMED**), divided by 2.5 million litres [1, p. 3]. The report calls 21 runs a conservative estimate.
More runs would raise the result.

The agreement supports the chosen strengths together. It does not prove each one, because errors can offset each
other: a stronger wash lowers the pot ale, and stronger low wines raise it.

### Sensitivity

| Change | Wash, m³ | Pot ale, t | Spent lees, t | Recovery |
| --- | ---: | ---: | ---: | ---: |
| **Reference** | **12.7** | **8.4** | **3.1** | **98.4%** |
| Wash at 10% vol | 10.1 | 5.8 | 3.1 | 98.6% |
| Low wines at 20% vol | 12.7 | 7.8 | 3.6 | 98.4% |
| Low wines at 25% vol | 12.7 | 8.8 | 2.6 | 98.4% |
| Residues at 0.02% vol ethanol | 12.6 | 8.3 | 3.1 | 99.3% |
| Residues at 0.3% vol ethanol | 13.0 | 8.6 | 3.1 | 96.1% |
| Vapour and handling loss 2% | 12.9 | 8.5 | 3.1 | 96.9% |

All changed values are **ASSUMED** test points; the strengths are the ends of the ranges in [3]. **Wash strength matters
most**: at 10% vol, pot ale falls by about 30%.

## Foreshots and feints

The UK tax authority describes one spirit still run as rough shares of the charge [4]: foreshots 15%, spirit 15%, feints 40%,
spent lees 30%. The spirit cut ends when the strength drops to 60% vol.

- **The shares roughly fit our balance.** For 100 L of charge, 15 L of spirit at 70% vol holds 10.5 LPA. That needs 47 L of
  fresh low wines. With 55 L of recycled cuts the charge is 102 L (*calculated*).
- **They mean a large recycle**: 55 ÷ 15 = 3.7 L of cuts per litre of spirit, or 5.2 m³ per 1,000 LPA.
- **The strength of the recycled cuts is OPEN.** 40% vol is **ASSUMED** below, which gives a charge of about 32% vol.

## Energy and cooling

*Calculated* for 1,000 LPA. The liquid starts at 20 °C, residues leave at 100 °C and distillate condenses at 90 °C, all
**ASSUMED**. Latent heats are 2,256 kJ/kg for water and 850 kJ/kg for ethanol; mean liquid heat capacities are 4.19 and
2.64 kJ/(kg·K) [10]. Heat of mixing, reflux in the still neck, wall losses and heat recovery are left out.

| MJ delivered per 1,000 LPA | Latent heat | Warming | Total |
| --- | ---: | ---: | ---: |
| Wash still | 8,675 | 3,990 | **12,665** |
| Spirit still, recycle from [4] at 40% vol | 10,623 | 2,592 | **13,215** |
| **Both stills, large recycle** | 19,298 | 6,582 | **25,880** |

**The spirit still is the uncertain half.** A UK feasibility study gives about 20 MJ/LPA for the wash still and 6 MJ/LPA for
the spirit still [11, p. 11]. Its wash is weaker, around 6% vol, which explains the higher first figure. Its second figure
is less than half of ours and implies a much smaller recycle.

| Case | MJ/LPA |
| --- | ---: |
| Large recycle, as in the table | 25.9 |
| Our wash still plus 6 MJ/LPA for the spirit still [11] | 18.7 |
| Whole distilleries, literature average and range; all uses, energy bought, not heat delivered [7, p. 3] | 30, and 25–35 |

With mashing (about 4 MJ/LPA [11, p. 11]) and an 85% efficient boiler (**ASSUMED**), the large-recycle case needs about
35 MJ/LPA of fuel, the top of the whole-distillery range before any electricity. The recycle is therefore probably smaller than [4] suggests, or heat is recovered. A measured
cut volume settles this.

**Cooling.** Condensing all distillate and cooling it to 20 °C removes 22.0 GJ per 1,000 LPA in the large-recycle case.
With a 30 K rise in the cooling water (**ASSUMED**), about 175 t of water circulate. This is not water consumption: whether a site
uses a river once-through or a cooling tower is **OPEN**. Highland Park sends most of its warm water to a cooling tower
before discharge [1, p. 4].

## Residues and coproducts

| Stream | Per 1,000 LPA | What is known |
| --- | ---: | --- |
| Pot ale | 8.4 t, 0.39 t dry | Chemical oxygen demand 30–50 g/L [8, Introduction]. Mean organic carbon 12.7 g/L [8, §3.6]. Copper 5.6 mg/L on average, 0.6–18.8 mg/L [8, Table 1]. The means cover 22 malt and grain distilleries |
| Spent lees | 3.1 t | Mostly water, with copper and little organic acid and alcohol [9, Introduction]. Concentrations are **OPEN** |
| Still cleaning water | **OPEN** | Often mixed with the spent lees [7, p. 8] |
| Fusel oil | None separate | A pot still has no side draw. Higher alcohols stay in the spirit and the cuts |
| Draff, outside | about 2.4 t wet | 75% water [7, Table 1, p. 4]; belongs to the wash dataset |
| Fermentation CO₂, outside | 767 kg, biogenic | *Calculated*: one mole per mole of the 802.4 kg of ethanol |

**Proposed treatment in the inventory**, following the [system model](../system-model.md):

- **New-make spirit carries the still house.** Count it per LPA and state the strength.
- **Pot ale leaves as a residue, not a co-product.** Distilleries paid about £20 a tonne to dispose of it in 2020
  [7, p. 8]. Sent to digestion or feed, it leaves without burden or credit (section 3). Where it is discharged or
  treated as wastewater, the spirit carries that treatment.
- **What would change this:** a stable positive price at the gate. Pot ale is far above 1% of the output mass, so it would then
  count as a co-product under section 2, probably with economic allocation.
- **Pot ale syrup is a separate process.** Evaporation costs much energy and must not be hidden in the spirit.
- **Spent lees go to wastewater treatment.** Copper in both residues needs its own elementary flow or treatment input.

## Data needed for the inventory

| Need | Status |
| --- | --- |
| Heat to each still, steam pressure, condensate return | Screening values above; plant data **OPEN** |
| Fuel | Site choice. Highland Park burns kerosene [1, p. 3] |
| Electricity for pumps, fans and cooling | **OPEN** |
| Cooling water intake, evaporation and discharge temperature | **OPEN** |
| Cleaning water and caustic, antifoam | **OPEN** |
| Ethanol vapour to air | 4 kg per 1,000 LPA from the **ASSUMED** loss; an emission factor is **OPEN**. EPA gives none for distillation [5, p. 9.12.3-5] |
| Copper lost from the stills | **OPEN**; the copper in the residues gives a first estimate |
| Wash dataset: malt, water, yeast, heat, draff | To be built; [malt](803-malt.md) and [beer brewing](739-beer-brewing.md) cover neighbouring steps |

## Hazards

**Not assessed.** Points a design must cover:

- Ethanol vapour and liquid at the stills, condensers, spirit safe and receivers: ignition sources, ventilation, spill
  containment and stored quantity.
- Overpressure from a blocked vapour line, and vacuum collapse when a hot still cools while closed.
- Foaming of the wash into the low wines.
- Heating surfaces that run dry as the liquid level falls.
- Methanol and other volatile impurities. No limit was checked here.

## Library links and modelling

- **`bioethanol-1` and `bioethanol-sugarcane-1`** make fuel ethanol. They share fermentation, but not the product: a
  spirit keeps its congeners and its water.
- **Batch operation.** Proposed [ADR 0035](../adr/0035-batch-processes-on-a-dedicated-train.md) accepts time-averaged flows
  for a first entry. The still cycle, charge size and cut times must be stated with them.
- **Property model.** Two components, ethanol and water, with a non-ideal liquid model are enough for the balance and heat.
  Congeners need measured vapour–liquid data in dilute ethanol, which we have not collected.

## Open items and next step

1. **Recycle volume and strength** of foreshots and feints from one distillery. This decides the spirit still heat.
2. **One matched data set**: wash volume and strength, low wines, spirit, pot ale and spent lees for the same week.
3. **Still-house recovery**, with ethanol measured in pot ale and spent lees.
4. **Steam, power, cooling and cleaning** metered for the still house alone.
5. **Congener specification** for the bulk spirit.
6. **Wash dataset**: decide whether it is a separate entry or shared with brewing.

**Next deliverable:** a differential batch distillation of both stills with ethanol and water. It should start from the wash
here, stop the first still at 1% vol distillate and cut the second at 60% vol. Its predicted low wines strength and cut volumes then
replace the assumed ones. No 3D work is proposed.

## Source register

Read on 30 December 2026. Facts are restated in our own words; no table, figure or text is copied. OGL is the UK
[Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/).

| No. | Source | Reuse |
| --- | --- | --- |
| 1 | Edrington and Allen Associates, [Highland Park Greenstills Demonstrator, GD137 Phase 1 Report](https://assets.publishing.service.gov.uk/media/607eb5958fa8f51b97cdb2ed/Highland_Park_Greenstills_Demonstrator_Phase_1_Feasibility_Report.pdf), revision 3, for the UK Green Distilleries Competition. Printed page numbers. Its latent heat is a modelled balance, not a meter reading | GOV.UK publishes its content under OGL except where otherwise stated; the report carries no other notice |
| 2 | UK government, [Scotch Whisky Technical File](https://assets.publishing.service.gov.uk/media/5fd36667e90e07662ed92c85/Scotch_Whisky_Technical_File_-_June_2019.pdf), June 2019 | As [1] |
| 3 | M. Daute, F. Jack, G. Walker, [The potential for Scotch Malt Whisky flavour diversification by yeast](https://doi.org/10.1093/femsyr/foae017), *FEMS Yeast Research*, 2024. Section "An overview of Scotch Malt Whisky production" | CC BY 4.0 |
| 4 | HM Revenue & Customs, Spirits Production Manual, [SPIR4100, Pot Still Distillation](https://web.archive.org/web/2020/https://www.gov.uk/hmrc-internal-manuals/spirits-production/spir4100), updated 20 July 2016. Archived copy read; the live page is withdrawn. Its shares are approximate | OGL |
| 5 | US EPA, [AP-42 Section 9.12.3, Distilled Spirits](https://www.epa.gov/sites/default/files/2020-10/documents/c9s12-3.pdf), March 1997. Describes bourbon | US government publication |
| 6 | N. S. Osborne, E. C. McKelvy, H. W. Bearce, [Density and thermal expansion of ethyl alcohol and of its mixtures with water](https://nvlpubs.nist.gov/nistpubs/bulletin/09/nbsbulletinv9n3p327_A2b.pdf), *Bulletin of the Bureau of Standards* 9, 327, 1913. Values read from the page images | US government work |
| 7 | G. E. Andrews et al., [Whisky decarbonisation potential using bio-waste](https://eprints.whiterose.ac.uk/id/eprint/224010/), *Fuel* 380, 133188, 2025, [doi:10.1016/j.fuel.2024.133188](https://doi.org/10.1016/j.fuel.2024.133188). Accepted version; its printed page numbers. A review: the original measurements were not read | CC BY |
| 8 | C. Edwards et al., [Recoverable resources from pot ale & spent wash from Scotch Whisky production](https://doi.org/10.1016/j.resconrec.2021.106114), *Resources, Conservation and Recycling* 179, 106114, 2022 | CC BY 4.0 |
| 9 | L. Blaikie et al., [Valorisation of Whisky Distillery Waste as a Sustainable Source of Antioxidant and Antibacterial Properties with Neuroprotective Potential](https://doi.org/10.1007/s12649-023-02292-4), *Waste and Biomass Valorization* 15, 2333–2343, 2024. Its volume figures cite an earlier work | CC BY 4.0 |
| 10 | [CoolProp](http://www.coolprop.org/) 8.2.0, default equations of state for water and ethanol at 101.325 kPa. Latent heats at each boiling point; heat capacities are means from 20 to 98 °C (water) and 20 to 77 °C (ethanol) | MIT |
| 11 | Sunamp, [A Large-Scale Phase Change Material Thermal Store](https://assets.publishing.service.gov.uk/media/607eb802d3bf7f01343a06e8/Sunamp_Phase_1_Feasibility_Report.pdf), GD 147, 15 March 2021, section 4. Typical values, tied to a pilot distillery | As [1] |

**Not used for values**

- [Ullmann, Spirits](https://doi.org/10.1002/14356007.a24_551.pub2): pointer from the issue, not read.
- [Quantifying the impact of increasing wash strength for Scotch malt whisky production: a modelling
  study](https://jib.cibd.org.uk/index.php/jib/article/view/97), *Journal of the Institute of Brewing and
  Distilling*: models stronger wash in Scotch malt distilling and is the closest match to this step. Licence CC BY-NC-ND 4.0, and the
  PDF link we tried failed.
- I. Leinonen et al., [greenhouse gas emissions of Scottish malt whisky](https://doi.org/10.3390/su10051473),
  *Sustainability* 10, 1473, 2018: both hosts tried refused automated access. Its material flows are **OPEN** to us.
