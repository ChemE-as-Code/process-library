# Malt from barley

**Unreviewed discovery brief for [#803](https://github.com/ChemE-as-Code/process-library/issues/803) under tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** No process ID is reserved. Calculation maturity and review are **not assessed**.

**Recommendation: model pale brewers' malt from cleaned barley in a pneumatic malthouse, with an indirectly heated kiln.** The base case is malthouse C in source 1, an Italian plant making 45,339 t of malt in 2023. It is the only plant found that reports moistures, rootlets, water, power and heat together.

Numbers in brackets point to the source register. **ASSUMED** marks our own choices, *calculated* marks results worked out here, and **OPEN** marks missing data.

Three results shape the model:

- **1 t of malt takes about 1.17 t of cleaned barley** at 12% moisture (*calculated* from plant C).
- **The dry balance does not close.** Plant C's barley and malt figures leave 26 kg too little dry matter for the usual losses. That is 2.5% of the dry feed, and it is reported below as a residual.
- **The kiln removes about 0.61 t of water per tonne of malt.** Evaporating it takes about 1.5 GJ, or 70–78% of the kiln heat in the base case.

## Basis and boundary

| Item | Reference case | Basis |
| --- | --- | --- |
| Functional unit | 1,000 kg of malt at 4.6% moisture, deculmed, in bulk at the plant gate | Moisture from [1], Table 4 |
| Feed | Cleaned and graded malting barley at 12% moisture (range 11–13%) | [1], Table 4 |
| Inside | Steeping, germination, kilning, cooling, deculming, rootlet collection, process heat and cooling | Scope of #803 |
| Upstream, outside | Barley farming, drying, transport, cleaning and grading | Scope of #803 |
| Downstream, outside | Malt transport, milling, brewing or distilling, rootlet pelletising | Choice |
| Scale | 45,339 t/a of malt | [1], Table 4 |

All moistures are mass fractions of the wet material. A producer group reports 3 million t/a of capacity in 25 plants [7], about 120,000 t/a each on average (*calculated*), so the base case plant is smaller than that average.

## Routes and products

| Route | Evidence | Decision |
| --- | --- | --- |
| Pneumatic malting | Bed of 70–150 cm on a perforated floor, with conditioned air blown through it [2, p. 652] | **Reference** |
| Floor malting | Bed of 5–15 cm, with air passing over it [2, p. 652] | Not selected, no plant balance found |
| Green malt used without kilning | Saves the kilning heat, but the wet malt does not keep and must be used nearby [1] | Not selected, because #803 asks for a storage-stable product |

Pale malt is the reference product. Coloured, roasted and peated malts need hotter kilning, a roasting drum or smoke [2, p. 653]. Distillers' malt is steeped wetter, at 45–49%, and dried cooler, at 49–60 °C [3, p. 106]. Each needs its own case.

## Process chain

| Step | Reference value | Source |
| --- | --- | --- |
| Steeping | Water at 19 °C: 8.5 h wet, 12 h dry, 6 h wet | Control batches in [4]: times col. 12, l. 37–39; temperature col. 12, l. 2–3, with l. 39–40 stating that the controls used the same |
| | 45% moisture at steep-out | [5], §2, about 45%. The EU range is 30–50% [2, p. 652]. |
| Germination | 5 days at 18 °C | Time **ASSUMED** within 96–200 h [2, p. 652]. Temperature from the generic step description in [1], §3.2.2. |
| | 40% moisture at the end (range 39–42%) | [1], Table 4 |
| Kilning, first stage | Air at about 60 °C until the malt reaches 12% moisture | [6], col. 3, l. 3–5. EU guidance starts at about 50 °C [2, p. 653]. |
| Kilning, curing | Air at 82 °C | **ASSUMED** within 70–85 °C for pale malt [2, p. 653] |
| | 4.6% moisture at the end (range 4.0–5.0%) | [1], Table 4 |
| Kilning time | 16–48 h, depending on the kiln | [2, p. 653] |
| Cooling | To 25–35 °C | [3, p. 106] |
| Deculming | Beaters or an air stream break off the brittle rootlets | [5] |

Malting is a batch process. The number of vessels, batch size and operating days are **OPEN**.

## Screening balance

### Barley inlet

Plant C processes 56,257.8 t/a of barley, or 1,240.8 kg per tonne of malt. It rejects 3.0% in cleaning and 2.9% in grading [1, Table 4]. We take the two rejects one after the other, on barley as received (**ASSUMED**):

1,240.8 × 0.970 × 0.971 = **1,169 kg of cleaned barley** per tonne of malt.

### Dry matter

Source 1 (Table 3) gives ranges for each loss, compiled from older papers. We use the midpoints and read them as percent of the cleaned barley weight (**ASSUMED**). Steeping and respiration losses are taken as dry matter. Rootlets are taken at 5% moisture (**ASSUMED**).

| Dry matter | kg per t malt | Arithmetic |
| --- | ---: | --- |
| **In:** barley | **1,029** | 1,169 × 0.88 |
| Malt | 954 | 1,000 × 0.954 |
| Rootlets | 39 | 1,169 × 3.5% = 41 kg as is, × 0.95 |
| Respiration loss | 47 | 1,169 × 4.0% |
| Steeping loss | 15 | 1,169 × 1.25% |
| **Out** | **1,055** | |
| **Residual, in − out** | **−26** | **−2.5% of the dry feed** |

**The residual is not fitted away.** Its size depends on the losses chosen:

| Losses used (steeping / respiration / rootlets) | Residual, kg | Cleaned barley that would close the balance, kg |
| --- | ---: | ---: |
| Low end: 1.0 / 3.0 / 3.0% | −5 | 1,176 |
| Midpoints: 1.25 / 4.0 / 3.5% | −26 | 1,201 |
| High end: 1.5 / 5.0 / 4.0% | −46 | 1,228 |

So plant C either runs near the low end of the loss ranges, or its barley, moisture and reject figures do not share one basis. One point of barley moisture alone is worth 12 kg.

**Plant C's own rootlet figure makes the gap clearer.** It reports 77 kg of rootlet waste per tonne of malt [1, Table 4], nearly twice our 41 kg. At 5% moisture that is 73 kg dry. Only 2 kg would then be left for respiration and steeping, which is not credible. The 77 kg may include dust, broken grain or moisture picked up after kilning. We therefore use 41 kg, and the true yield is **OPEN**.

### Malting loss

| Loss | kg dry | Share of dry barley |
| --- | ---: | ---: |
| Respiration | 47 | 4.5% |
| Rootlets | 39 | 3.8% |
| Steeping | 15 | 1.4% |
| **Sum of the parts** | **100** | **9.7%** |
| Loss from plant C's barley and malt figures | 75 | 7.3% |

The gap between the last two rows is the same 26 kg residual. The parts are rounded separately.

Respiration is written for starch: C₆H₁₀O₅ + 6 O₂ → 6 CO₂ + 5 H₂O. The 47 kg lost takes up 55 kg of oxygen and gives **76 kg of biogenic CO₂** and 26 kg of water (*calculated*).

### Water in the grain

**Water taken up in steeping and water removed in the kiln are different amounts.** Some leaves in the germination air.

| Water, kg per t malt | Amount | Arithmetic |
| --- | ---: | --- |
| In the barley | 140 | 1,169 × 0.12 |
| **Taken up in steeping** | **690** | To 45% moisture: (1,029 − 15) × 45/55 = 830, less 140 |
| Formed by respiration | 26 | From the reaction above |
| Lost to germination air, net of any spraying | 194 | 830 + 26 − 662 |
| In the green malt | 662 | (954 + 39) × 40/60 |
| Left in malt and rootlets | 48 | 46 + 2 |
| **Removed in the kiln** | **614** | 662 − 48 |

Steep-out water is calculated forwards from the barley, and green malt water backwards from the malt. The dry-matter residual therefore sits in the germination step.

### Checks against other plants

| Source | Barley per t malt, kg | Comment |
| --- | ---: | --- |
| Base case, plant C | 1,169 | Cleaned barley |
| Two control batches of about 100 t [4] | 1,161 and 1,166 | *Calculated* from yields of 86.1% and 85.8% on steeped barley (col. 13, l. 17). Malt moisture 4.7–4.8% (col. 12, l. 64). Batch size *calculated* from the total and specific water use (col. 13, l. 8–9). |
| Danish malthouse, 2005–2009 [1, Table 2] | 1,180–1,240 | Whether this is before or after cleaning is not stated |
| Great Britain, trade association figure [1, Table 2] | 1,300 | Whether this is before or after cleaning is not stated |
| US plants, 1970s average [8, Fig. 7] | 1,227 | *Calculated* from 815 kg of malt per 1,000 kg of barley |

The industrial batches in [4] (col. 13, l. 17) support the base case inlet to within 1%. The older US average supports the high-loss case. The British figure lies above every case here, even plant C's uncleaned barley at 1,241 kg. It also gives 54 kg of by-products per tonne of malt (*calculated*), between our 41 kg and plant C's 77 kg.

A US patent from 1964 gives higher ranges: respiration 5–8% and rootlets 3–5% of the barley weight, with about 1% lost in steeping [9, col. 1, l. 19–36]. Its respiration range would widen the residual.

## Water use

| Item | m³ per t malt | Basis |
| --- | ---: | --- |
| **Total intake** | **3.38** (2.9–4.0) | Plant C [1, Table 4] |
| Held by the grain after steeping | 0.69 | Balance above |
| **To drain** | **2.69** | *Calculated*. Assumes all other intake is drained, with no cooling tower loss (**ASSUMED**). |

One immersion takes 1.0–1.3 m³ per tonne of barley [4, col. 1, l. 58–59]. Two immersions therefore need 2.3–3.0 m³ per tonne of malt (*calculated*), which leaves 0.3–1.0 m³ for grain transfer, humidifying and cleaning. EU guidance allows for up to three changes of steep water [2, p. 652].

Other plants range widely: 1.75–2.59 m³/t in Denmark, 5.18 in Great Britain and 6.8 in China [1, Table 2]. The control batches in [4] used 3.35 and 3.8 m³ per tonne of grain (col. 13, l. 8–9), or 3.9 and 4.4 m³ per tonne of malt (*calculated*). Reusing steep water between tanks cut this to 2.52–2.70 m³ per tonne of grain [4, col. 13, l. 4–7].

**Effluent load:** about 5.9 kg BOD₅ per tonne of malt, *calculated* from the 1970s US average of 5.02 kg per tonne of barley [8, Fig. 7]. In 2.69 m³ this is 2.2 g/L. The US plants discharged 7.32 m³ per tonne of barley [8, Fig. 7], so their average was only about 0.7 g/L (*calculated*). Whether the old load holds at today's lower water use is **OPEN**. The first steep is the strongest, at up to 2,800 mg/L, against 900 mg/L in a fourth [8, p. 27]. Current COD, nitrogen and phosphorus loads are **OPEN**.

## Energy

### Kilning heat

Plant C uses 604.9 kWh, or **2,177 MJ, of natural gas heat per tonne of malt**, on the lower heating value [1, Table 4]. Its kiln share is not reported. Three Australian plants sent 88.9–98.9% of their gas to drying [1, Table 1], so we apply that range (**ASSUMED**).

| Item | Value | Basis |
| --- | ---: | --- |
| Kiln heat | 1,936–2,154 MJ/t (538–598 kWh/t) | 88.9–98.9% of 2,177 MJ |
| Heat to evaporate 614 kg of water | 1,504 MJ/t | At 2.45 MJ/kg (**ASSUMED**, latent heat near ambient temperature) |
| Share of the kiln heat | 70–78% | *Calculated* |
| Kiln heat per kg of water removed | 3.2–3.5 MJ/kg | *Calculated*. General dryer practice is 2.0–3.9 MJ/kg [3, p. 142]. |

The rest covers warm exhaust air, heating the malt, boiler and wall losses. The split is **OPEN**.

**The base case is treated as a kiln with heat recovery (ASSUMED).** Plant C does not state this. Its figure matches the patent values below only for kilns that recover exhaust heat. No further recovery credit may be taken on top of it.

| Kiln type [6] | Without heat recovery, MJ/t | With heat recovery, MJ/t |
| --- | ---: | ---: |
| Single floor (col. 1, l. 60–63) | 3,800 | 2,500 |
| Double floor (col. 2, l. 30–33) | 3,000 | 2,100 |

These are general figures from a patent of 1991, so use them only as a check.

**Green malt moisture drives the duty.** If the malt entered the kiln at 45% instead of 40%, evaporation would rise from 614 to 764 kg and its heat from 1.50 to 1.87 GJ (*calculated*).

### Electricity and cooling

Plant C uses **145.2 kWh of electricity per tonne of malt** [1, Table 4]. Its split is not given. The shares below come from the Tamworth plant [1, Table 1] and are applied to plant C as an **ASSUMED** split.

| Use | Share | kWh/t |
| --- | ---: | ---: |
| Drying, mainly fans | 40% | 58 |
| Germination | 26% | 38 |
| Refrigeration | 21% | 30 |
| Malt cleaning | 13% | 19 |

Plant C's total may also include barley cleaning, which lies outside this boundary and is not one of the Tamworth uses. Nothing is deducted. Conveying is not reported separately and is **OPEN**.

Respiration releases about 0.8 GJ per tonne of malt (*calculated* at 17 MJ/kg of starch, **ASSUMED**). Evaporation into the germination air takes about 0.5 GJ of that. Fresh air and refrigeration must remove the rest.

### Checks

| Plant | Heat, kWh/t | Electricity, kWh/t |
| --- | ---: | ---: |
| Base case, plant C | 605 | 145 |
| Danish malthouse, 2005–2009 | 552–656 | 83–90 |
| Perth, Australia | 713 | 113 |
| Great Britain | 750 | 150 |
| Tamworth and Port Adelaide, Australia | 1,043–1,105 | 156–171 |

All values are from [1], Tables 2 and 4. The base case heat is near the low end. Do not use it for an older plant.

## Rootlets and allocation

| Outlet | Amount per t malt | Treatment |
| --- | ---: | --- |
| Malt | 1,000 kg | Reference product |
| **Rootlets (malt culms)** | **41 kg** at 5% moisture | **Co-product, sold as animal feed** |
| Steep water and cleaning water | 2.69 m³ | Waste, to treatment |
| Respiration CO₂ | 76 kg | Emission, biogenic |

Rootlets hold 22.6–38.7% protein, more than the barley, and are usually pelletised with other malting residues for feed [5]. They take up moisture in storage, with 8.2–12.9% reported [5]. A sales figure must state its moisture.

**Allocation basis: economic**, following [system model §2](../system-model.md#2-multi-functionality):

1. **Subdivide.** Only rootlet handling after deculming serves one product. All earlier steps serve both.
2. **Physical relationship.** None is evident, since the products are not fuels or separation products.
3. **WBCSD rule.** Rootlets are above 1% of the output mass, so the price ratio decides. Source 1 (§3.2.3) found that economic allocation gives all by-products together less than 1%. With 77 kg of rootlets per tonne, the malt price per kg must then be more than 7 times the rootlet price (*calculated*: 99 × 0.077 = 7.6). That exceeds the limit of 5.

Rootlets would therefore carry less than 1% of the burden. Mass allocation would give them 41 / 1,041 = 3.9%. Both prices are **OPEN**, and a dataset needs them stated.

## Library interfaces

Nothing in the files below is changed by this brief.

| Interface | Link | What a sourced malt entry would replace or add |
| --- | --- | --- |
| [Beer brief, #739](739-beer-brewing.md) | Direct user of this product. Its 16.98 kg of dry malt per hL is 17.8 kg at 4.6% moisture, so 1 t of malt serves about 56 hL (*calculated*). | The purchased malt input, including its water content |
| [Bread brief, #758](758-bread-production.md) | No malt in its recipe today. Malts are used in breads [2, p. 652]. | Only an optional minor ingredient |
| [Dairy powders](762-dairy-powders.md) and [market milk](760-market-milk-cream.md) briefs | No malt stream. Malted milk drinks are a possible use [2, p. 652]. | Nothing at present. The spray drying there is not a model for a deep-bed kiln. |
| `bioethanol-1` | Uses corn and purchased enzymes, not malt. Its grain handling, starch reactions and co-product feed are useful design references. | Nothing. Do not swap malt for its enzymes without a new yield basis. |
| `lci/open/coverage/candidates.yaml` | `barley` is listed as uncovered, with an unverified intensity. It has no malt row. | A sourced barley dataset is needed first. A malt dataset would be new. |
| `lci/open/` | `corn-grain-farm-assumed` exists, but maize is not a stand-in for barley. | Water, wastewater treatment, heat and power entries can supply the utilities once their conditions match. |

## Hazards and emissions

- **Carbon dioxide.** Steeping and germination release CO₂ in vessels that people enter. The 76 kg per tonne of malt needs extraction, gas monitoring and entry control. CO₂ is extracted during dry steeping stages [2, p. 652].
- **Dust and fire.** Fine material that falls through the kiln floor is a fire hazard and must be cleaned out regularly [5]. Grain dust can also explode, so deculming and conveying need an explosion assessment.
- **Nitrosamines.** Rootlets can be a source when stored badly [5]. The reference kiln is heated indirectly, which keeps combustion gases with NOₓ away from the malt. This is a design choice (**ASSUMED**), not a reported feature of plant C.
- **Mould toxins.** Husks and rootlets carry the highest risk, which can limit feed use [5]. Test barley and rootlet lots.
- **Air emissions.** Combustion CO₂ and NOₓ, dust, odour, volatile organics, and SO₂ where it is used in kilning or fuel oil is burned [2, p. 653]. Fossil CO₂ from the gas is about 122 kg per tonne of malt, *calculated* at the 0.0561 kg/MJ already used in `lci/open/heat.yaml`. The other emissions are **OPEN**.
- **Water emissions.** Steep water is often treated before discharge or sent to a treatment works [2, p. 653].

The malting section of the 2019 EU reference document gives no figures for specific energy or water use [2, pp. 652–653]. Its dust limit for malt handling (Table 17.7) sits under brewing, so it is not applied here.

## Open points

1. A weighed dry balance from one plant: cleaned barley, malt and rootlets, each with its moisture. This would settle the 26 kg residual.
2. Rootlet yield and moisture at the deculmer, separate from dust and screenings.
3. Kiln air flow, exhaust temperature and humidity, and the heat recovered.
4. Kiln share of heat and power at plant C, with barley cleaning power taken out.
5. Water split between steeping, transfer, humidifying, cooling and cleaning.
6. Current effluent analysis, including COD, nitrogen and phosphorus.
7. Malt and rootlet prices for one region and year.
8. A sourced barley dataset, which is likely to dominate the footprint. Farming makes up 79–92% of the environmental score in [1, §4].

**Next bounded deliverable:** a batch balance of steeping, germination and kilning built from one plant's weighed data. Start a process folder only once its dry matter closes within about 1% (**ASSUMED** target) and its kiln duty is measured.

## Source register

All sources were accessed on 2026-12-28. Facts are restated in our own form. No text, tables or figures are reused.

| # | Source | Read | Licence and reuse |
| --- | --- | --- | --- |
| 1 | [Moresi and Cimini, Sustainability 17, 5077 (2025)](https://www.mdpi.com/2071-1050/17/11/5077), §§2–4, Tables 1–4 | Article text. Its loss ranges and foreign plant data are cited there from other works, which were not read. | CC BY 4.0 |
| 2 | [Giner Santonja et al., BAT Reference Document for the Food, Drink and Milk Industries (2019)](https://web.archive.org/web/20230111042609/https://eippcb.jrc.ec.europa.eu/sites/default/files/2020-01/JRC118627_FDM_Bref_2019_published.pdf), EUR 29978 EN, archived copy, §16.9, pp. 652–653, and Table 17.7, p. 675 | Those pages | © European Union 2019, free reuse with acknowledgement under Decision 2011/833/EU |
| 3 | [European Commission, Reference Document on BAT in the Food, Drink and Milk Industries (August 2006)](https://web.archive.org/web/20230111152344/https://eippcb.jrc.ec.europa.eu/sites/default/files/2020-03/superseded_fdm_bref_0806.pdf), archived copy, pp. 105–106 and 142 | Those pages. Superseded by source 2, used only where that is silent. | Commission document. Decision 2011/833/EU allows reuse with acknowledgement. The document itself states no terms, so facts only |
| 4 | [US 11,459,532 B2, Malting process for steeping grain comprising a water circulation step](https://patents.google.com/patent/US11459532B2/en), col. 1, l. 58–59; col. 12, l. 2–3, 37–40 and 64; col. 13, l. 4–9 and 17 | Background and examples. Lines counted on the page images of the granted patent. | US patent, text typically free of copyright under the USPTO terms of use, facts only |
| 5 | [Neylon et al., Fermentation 6, 117 (2020)](https://www.mdpi.com/2311-5637/6/4/117), malting, by-product and rootlet composition sections | Those sections | CC BY 4.0 |
| 6 | [US 4,982,511, Process and apparatus for kiln-drying malt](https://patents.google.com/patent/US4982511A/en), col. 1, l. 60–63; col. 2, l. 30–33; col. 3, l. 3–5 | Background section. Lines counted on the page images of the granted patent. | US patent, text typically free of copyright under the USPTO terms of use, facts only |
| 7 | [Boortmalt home page](https://www.boortmalt.com/) | Capacity statement only | Company copyright, used for scale only |
| 8 | [Joyce et al., State of the Art: Wastewater Management in the Beverage Industry, EPA-600/2-77-048 (1977)](https://www.osti.gov/servlets/purl/7220934), Section IV, pp. 23–36 | That section. Its survey data are about 50 years old. | US government report by EPA staff, public domain |
| 9 | [US 3,134,724, Malting process](https://patents.google.com/patent/US3134724A/en), col. 1 | Column 1, from the page image. The online text drops the hyphens in both loss ranges. | US patent, text typically free of copyright under the USPTO terms of use, facts only |

**Leads not used.** The review by Evans et al. behind the loss ranges in source 1 is under a CC BY-NC-ND licence, so it is cited only through source 1. An FAO handbook on [barley, malt and beer (2009)](https://www.fao.org/3/i1003e/i1003e.pdf) restricts commercial reuse and gave no plant balance. [Beer, Ullmann's Encyclopedia](https://doi.org/10.1002/14356007.a03_421.pub2) is a discovery pointer only and was not read for this brief.
