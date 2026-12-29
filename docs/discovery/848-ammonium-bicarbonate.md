# Ammonium compounds: ammonium bicarbonate from ammonia and carbon dioxide

**Reference case proposed for [#848](https://github.com/ChemE-as-Code/process-library/issues/848)**: 1 t of dry, food-grade ammonium bicarbonate (ammonium hydrogen carbonate, NH₄HCO₃, E 503(ii)), made in a dedicated plant from ammonia, carbon dioxide and water. The parent trackers are [#306](https://github.com/ChemE-as-Code/process-library/issues/306) (process development) and [#174](https://github.com/ChemE-as-Code/process-library/issues/174) (future-process catalogue).

This is an unreviewed brief. No process ID is selected or reserved. Calculation maturity and review are **not assessed**. Numbers in parentheses such as (1) point to the [source register](#source-register). Every value without a source is **ASSUMED**, *calculated* here, or **OPEN**.

**Main results, per tonne of product:**

- **Ammonia: 215 kg. Carbon dioxide: 661 kg fed**, of which 562 kg is bound before drying.
- **Fresh water: 299 kg.** About 230 kg of it reacts and becomes part of the salt.
- **Mother liquor: about 2.3 m³ circulates.** It is a recycle, not a feed.
- **Reaction heat: about 1.6 GJ** to remove at 25 to 35 °C, close to cooling-water temperature.
- **Dryer losses are the main unknown.** The moist salt decomposes to ammonia, CO₂ and water even at ambient temperature.

## Why this compound

"Ammonium Compounds" is a class, not a product. This brief takes one salt that has a named producer, a published specification and a patent example with flows, and that no process folder makes.

| Library process | Its product | Why it does not cover this case |
| --- | --- | --- |
| `ammonium-sulfate-1` | Ammonium sulfate | Other salt; sulfuric acid feed |
| `ammonium-nitrate-1` | Ammonium nitrate and calcium ammonium nitrate | Other salt; nitric acid feed |
| `ammonium-hydroxide-1` | 25 wt% aqueous ammonia | No CO₂ and no solid; its absorption step is similar to stage 1 here |
| `diammonium-phosphate-1` | Diammonium phosphate | Other salt; phosphoric acid feed |
| `npk-fertilizers-1` | NPK 15-15-15 | Uses ammonia and CO₂ to convert calcium nitrate; the carbonate is consumed inside the plant |
| `uan-solution-1` | Urea and ammonium nitrate solution | Other products |
| `soda-ash-1` | Sodium carbonate | Ammonium bicarbonate occurs only as a dissolved intermediate, and the ammonia is recycled |

The library does hold a **Tier 0 estimate**, `ammonium-bicarbonate-ammonia-carbon-dioxide` in `lci/open/inorganics-gases-fertilisers.yaml`. It uses stoichiometric feeds and an ASSUMED 0.08 kWh/kg of electricity. This brief gives a basis for replacing it.

### Compounds not chosen

- **Ammonium chloride** is also sold (2) and has a Tier 0 estimate. It can come from a dedicated ammonia and hydrogen chloride plant, or as a co-product of soda ash in the Hou process, which `coverage.yaml` lists as a variant of soda ash. The Hou case needs allocation between two products, so it belongs with `soda-ash-1`. This brief treats neither.
- **Ammonium carbonate** is made in the same BASF plant (3). It could become a variant; the split between the two products is **OPEN**.
- **Ammonium fluoride** was not examined.

## Routes and demonstrated scale

| Route | Feed | Demonstrated scale | Decision |
| --- | --- | --- | --- |
| Three-stage carbonation with a pressure stage | Ammonia, CO₂, water | BASF's patent example runs at 9.2 t/h of salt (1), but does not say that it describes a built plant. BASF sells the food grade from Ludwigshafen (4) and announced a 30% expansion there, due by early 2013 (3). Neither source gives a capacity, and that the plant uses this patent is an inference | **Reference** |
| Two towers: carbonation, then bicarbonation | Ammonia, CO₂ from steam reforming, demineralised water | The patent application states a design range of 25 to 60 t/d (5). Operation is not shown | Used for capacity, dryer and dust recovery |
| Carbonation inside an ammonia plant, where the ammonia liquor also removes CO₂ from the synthesis gas | Coal gas | **The largest proven scale.** China had more than 1,300 small ammonia plants in 1980, typically 3 to 15 kt/a of ammonia, supplying mainly this salt as fertiliser (6, p. 1). A 2018 handbook puts its share of the Chinese nitrogen market at about 8% and falling (7) | Not selected: fertiliser grade, and it cannot be separated from the ammonia plant |
| Recovery from flue gas and ammonia-still vapour | Waste gases of a sodium bicarbonate plant | Patent only, with CO₂ at 0.6 to 1.2 MPa; no plant size (8) | Not selected |

**Deployment status.** The product and the carbonation chemistry are commercial. The exact three-stage arrangement is documented by a patent example only.

## Boundary

**Inside:** absorption of ammonia, two carbonation stages, crystallisation, centrifuge, dryer, dust and ammonia scrubbing, mother liquor return, CO₂ compression, cooling.

**Outside:** production of ammonia and CO₂, purification of raw CO₂, generation of steam, power and cooling water, treatment of the purge, packing, transport, and release of CO₂ when the product is used.

```text
fresh water ─> scrubber ─┐      (returns ammonia from the dryer)
                         v
ammonia ──────> 1 absorption ─> 2 carbonation ─> 3 pressure carbonation ─> centrifuge ─> dryer ─> product
                 25–35 °C        25–35 °C          4 at gauge, cooled         │  │          │
                     ^               ^                 ^    │                 │  └> purge   └> air to scrubber
                     │               └── unbound CO₂ ──┼────┘                 │
                     │                                CO₂                     │
                     └───────────────── mother liquor ───────────────────────┘
```

## Reported operation

All values are from the single example of the BASF patent (1). It was filed in 1943 and granted in 1954. The text was read as a machine transcription, not as a page image.

| Item | Value |
| --- | --- |
| Ammonia, gas or liquid | 2,000 kg/h |
| Mother liquor returned | 20.9 m³/h |
| Fresh water added to it | 2.2 m³/h, giving 23.1 m³/h of solution |
| Stage 1 | Stirred, cooled vessel under a packed tower, 25 to 35 °C; about 11% ammonia in the liquid leaving |
| Stage 2 | About 770 m³/h of CO₂, 25 to 35 °C |
| Stage 3 | About 3,100 m³/h of CO₂ at 4 at gauge, about 5 bar absolute, with cooling |
| Unbound CO₂ | Sent from stage 3 to the free ammonia of stage 2 |
| Product from the centrifuge | About 9.2 t/h, described as easy to dry |

**The example closes well** (*calculated*, with 79.055 g/mol for the salt):

| Check | Arithmetic | Finding |
| --- | --- | --- |
| Ammonia | 2,000 / 17.031 × 79.055 = 9,284 kg/h | 9.2 t/h is 99% of this limit |
| Water | 9,200 / 79.055 × 18.015 = 2,096 kg/h reacts | The 2,200 kg/h added leaves about 100 kg/h for moisture and loss |
| Ammonia in the stage 1 liquid | Liquor at 21.3 wt% salt (9) and 1.05 to 1.10 kg/L (**ASSUMED**) carries about 1.0 t/h of ammonia: about 3.0 / 26.4 | 11.2 to 11.5%, against "about 11%" |

The 9.2 t/h is before drying. If it includes 5% moisture, the dry yield falls to about 94%. The patent does not say.

**CO₂ use is ambiguous.** The gas conditions are not stated, nor whether the 770 m³/h is extra feed or the unbound gas from stage 3. The product binds 116.4 kmol/h:

| Reading | At 0 °C, 1 atm | At 20 °C, 1 at |
| --- | ---: | ---: |
| 770 m³/h is internal; 3,100 m³/h is fed | 84% | 93% |
| Both are fed; 3,870 m³/h in total | 67% | 75% |

## Proposed basis

| Item | Value | Status |
| --- | --- | --- |
| Functional unit | 1 t of dry product at the plant gate | Choice |
| Capacity | 20 kt/a, or 2.5 t/h | *Calculated* from 60 t/d, the top of the range in (5), at the hours below |
| Operating hours | 8,000 h/a | **ASSUMED**, as in `ammonia-1`; (5) says only that operation is continuous |
| Site | Generic European site next to an ammonia plant | **ASSUMED** |
| Ammonia | Refrigerated liquid from `ammonia-1`, taken as pure | **ASSUMED** |
| CO₂ | Process CO₂ of `ammonia-1`, purified to food quality, taken as pure and dry | **ASSUMED**; purification is **OPEN** |
| Water | Demineralised | (5) |
| Product assay | 99.5 wt% NH₄HCO₃ | **ASSUMED**; JECFA minimum 99.0% (10), BASF minimum 99.3% (4) |
| Product moisture | 0.5 wt% | **ASSUMED**; the dry salt tested in (11, Table 3) had this moisture |
| Anticaking agent | None | Choice; see below |
| Mother liquor | 21.3 wt% NH₄HCO₃, saturated at 30 °C | (9); excess dissolved ammonia or CO₂ neglected |
| Centrifuge cake moisture | 5 wt% water | (11, p. 6–7), about 5% without additive and 3.5% with surfactant |
| CO₂ uptake | 85% | **ASSUMED** within the 67 to 93% above |
| Salt decomposed in the dryer | 1% of the salt in the cake | **ASSUMED** |
| Ammonia recovered in the scrubber | 98%; no CO₂ recovered | **ASSUMED** |
| Purge | 20 kg of mother liquor per tonne | **ASSUMED**; the patent gives none |

**Two food grades exist.** BASF's product contains up to 0.55% magnesium carbonate against caking and is sold as a mixture of E 503(ii) and E 504 (4). JECFA allows at most 500 mg/kg of non-volatile residue in the pure salt (10). An additive-free product is therefore the simpler reference, but its storage life is shorter.

## Material balance

**Reaction:** NH₃ + CO₂ + H₂O → NH₄HCO₃, by way of ammonium carbonate in stage 2. In the dryer a small part runs backwards.

Molar masses in g/mol: NH₃ 17.031, CO₂ 44.009, H₂O 18.015, NH₄HCO₃ 79.055.

### Calculation per tonne of product

| Step | Arithmetic | Result, kg |
| --- | --- | ---: |
| Salt in the product | 1,000 × 0.995 | 995.00 |
| Salt in the cake | 995.00 / 0.99 | 1,005.05 |
| Salt decomposed | 1,005.05 − 995.00, or 0.1271 kmol | 10.05 |
| Water in the cake | 1,005.05 × 5 / 95 | 52.90 |
| Water evaporated | 52.90 − 5.00 | 47.90 |
| Salt in the purge | 20 × 0.213 | 4.26 |
| Salt formed | 1,005.05 + 4.26, or 12.767 kmol | 1,009.31 |
| Ammonia bound | 12.767 × 17.031 | 217.44 |
| Ammonia returned by the scrubber | 0.1271 × 17.031 × 0.98 | 2.12 |
| **Ammonia fed** | 217.44 − 2.12 | **215.32** |
| CO₂ bound | 12.767 × 44.009 | 561.87 |
| **CO₂ fed** | 561.87 / 0.85 | **661.03** |
| Water bound | 12.767 × 18.015 | 230.00 |
| **Fresh water** | 230.00 + 52.90 + 15.74 | **298.64** |

### Balance over the plant

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Ammonia | 215.32 | **Product**: 995.00 salt, 5.00 water | **1,000.00** |
| Carbon dioxide | 661.03 | Purge: 4.26 salt, 15.74 water | 20.00 |
| Fresh water | 298.64 | CO₂ vent of the carbonation | 99.15 |
| | | Dryer air, after the scrubber: water | 50.19 |
| | | Dryer air: CO₂ | 5.59 |
| | | Dryer air: ammonia | 0.04 |
| **Total** | **1,174.99** | **Total** | **1,174.97** |

The residual is 0.02 kg from rounding, and zero before rounding. The dryer water is 47.90 kg evaporated and 2.29 kg from decomposition. Ambient moisture in the drying air is left out.

| Element | In, kg | Out, kg |
| --- | ---: | ---: |
| Nitrogen | 177.08 | 176.29 product + 0.75 purge + 0.04 air = 177.08 |
| Carbon | 180.41 | 151.17 product + 0.65 purge + 28.59 vent and air = 180.41 |

**This closure only checks the arithmetic.** The independent evidence is the check of the patent example above.

### Water and liquor kept apart

| Stream, per tonne | Amount | Kind |
| --- | ---: | --- |
| Fresh water | 299 kg | Feed; passes the scrubber first, then joins the liquor |
| Separate cake wash | 0 | None is reported in (1). A wash would use part of the fresh water, not add to it, while it stays below 299 kg |
| Mother liquor returned | 2.27 m³ | Recycle; 20.9 / 9.2 from (1). Not in the plant balance |
| Liquor left on the cake | 67 kg | Internal; 52.9 kg water with 14.3 kg salt, which crystallises in the dryer and is part of the 1,005 kg |
| Purge | 20 kg | Waste |

The reaction uses water, so **the liquor loop needs no evaporator**. The water limit is real, though: a wash or scrubber above 299 kg/t would dilute the loop and create effluent.

### Sensitivity

Each row changes one assumption, except where two are named. Values are per tonne of product.

| Case | Ammonia fed, kg | CO₂ fed, kg | Fresh water, kg | CO₂ to air, kg | Ammonia to air, kg |
| --- | ---: | ---: | ---: | ---: | ---: |
| **Reference** | **215.3** | **661** | **299** | **105** | **0.04** |
| CO₂ uptake 67% | 215.3 | 839 | 299 | 282 | 0.04 |
| CO₂ uptake 93% | 215.3 | 604 | 299 | 48 | 0.04 |
| Dryer decomposition 5% | 215.5 | 689 | 310 | 133 | 0.23 |
| Dryer decomposition 5%, scrubber 90% | 216.4 | 689 | 310 | 133 | 1.13 |
| Cake moisture 3.5% | 215.3 | 661 | 282 | 105 | 0.04 |
| No purge | 214.4 | 658 | 282 | 104 | 0.04 |
| Purge 100 kg | 219.0 | 672 | 366 | 106 | 0.04 |

Ammonia use hardly moves. **CO₂ uptake decides the CO₂ feed, and the dryer with its scrubber decides the ammonia emission.**

## Heat and power

- **Reaction heat: 1.59 GJ/t** (*calculated*). Heats of formation at 25 °C (12) give −849.4 − (−45.6 − 393.5 − 285.8) = −124.5 kJ/mol, times 12.767 kmol. This is for gaseous ammonia and liquid water. Liquid ammonia feed lowers it by its heat of vaporisation.
- **The heat has little value and is hard to remove.** The first two stages run at 25 to 35 °C. Whether cooling water is cold enough all year, or chilled water is needed, is **OPEN**.
- **CO₂ compression needs at least 12 kWh/t** (*calculated*): ideal-gas isothermal work, RT ln(5/1.5), at 25 °C for all the CO₂ fed, from an **ASSUMED** 1.5 bar. A real machine needs more.
- **One published energy figure exists**, for the integrated Chinese fertiliser process: 1.0 × 10⁶ kcal per tonne of nitrogen for ammonia processing (6, Table II). That is about 0.74 GJ/t of salt (*calculated*). The source does not split it into steam and power, and it excludes a dedicated CO₂ supply. It is a comparison value only.
- Dryer heat, stirring, pumping and cooling power are **OPEN**.

## Decomposition, emissions and safety

- **Vapour pressure rises quickly.** Over nearly dry salt the total is about 61 mmHg at 25 °C and 379 mmHg at 49 °C. With 5.4% moisture it is about half as high again (11, Table 2).
- **Moist salt does not keep.** In one open-air test, salt with 4.3% moisture lost 18% of its mass in 4 hours, against 0.6% for salt with 0.5% moisture (11, Table 3). The loss includes water, and the test temperature is illegible in the scan. The test is not a dryer model, but it shows why the 1% loss needs data.
- **Dryer air needs a scrubber.** Source (5) uses a cyclone and a wet venturi scrubber and returns the recovered salt.
- **Main hazards to register:** ammonia release, CO₂ accumulation in closed rooms, and solid carbonate blocking cold vent lines and relief paths. The last is our own engineering judgement.
- **Carbon accounting:** the CO₂ is bound only until use. A later model must not claim permanent storage.

## Library interfaces

| Entry | Relation |
| --- | --- |
| `ammonia-1` | **Ammonia:** 538 kg/h, or 4.3 kt/a. **CO₂:** 1.65 t/h, about 2% of the roughly 72 t/h in its CO₂ vent. That stream is 95 mol% CO₂ with water |
| `carbon-capture-1` | Alternative CO₂ source |
| `utility-cooling-tower`, `utility-chiller` | Cooling |
| `sodium-bicarbonate-1` | Similar carbonation and centrifuge steps; its open point on CO₂ recycle to the dryer (I-03) is relevant here. No shared balance |

## Open questions

1. **Dryer:** type, air temperature, residence time, and the real loss of ammonia and CO₂. Can CO₂ in the drying gas suppress decomposition?
2. **CO₂ supply:** which reading of the patent is right, and what purity a food-grade plant needs.
3. **Purge:** which impurities build up (oil, iron, chloride, sulfate), and whether the purge can be sold as nitrogen solution.
4. **Carbonation rate and equilibrium:** NH₃–CO₂–H₂O speciation, solid carbamate and carbonate limits, and residence time in stage 3. The patent gives only a reactor volume of about 0.8 m³ per tonne, with no time basis.
5. **Cooling:** cooling water or chilled water, and fouling of the cooling surfaces by crystals.
6. **Deployment:** the capacity and process of an operating plant. No open figure was found for BASF.
7. **Ammonium chloride:** how to allocate between soda ash and ammonium chloride in a Hou process. Out of scope here.

## What a library entry would still need

- **Tier 1:** a sourced dryer loss, a CO₂ uptake with its gas conditions, sourced steam and power, and a stated emission factor for ammonia to air. The Tier 0 estimate can then be replaced.
- **Tier 2:** all of that, plus an electrolyte model for NH₃–CO₂–H₂O with solid formation, a solved liquor recycle, a crystalliser and dryer design, heat integration, equipment sizes and a safety register.
- **For both:** a reviewer's decision on the food grade as reference and on 20 kt/a.

## Source register

All sources were read on 2026-12-29. Facts and numbers are restated in our own form; no text, table or figure is copied.

| No. | Source | Locator | Reuse |
| --- | --- | --- | --- |
| 1 | BASF, [DE 910 409 C](https://patents.google.com/patent/DE910409C/en), production of ammonium bicarbonate, filed 1943, granted 1954 | Description: stages and reactor volume; the single example | Patent; facts only. Read as machine-transcribed German |
| 2 | BASF, [technical salts](https://chemicals.basf.com/global/en/Monomers/technical-salts) | Entries for ammonium bicarbonate, carbonate and chloride | Copyright; facts only |
| 3 | [BASF increases ammonium carbonate capacity](https://www.chemeurope.com/en/news/137526/basf-increases-ammonium-carbonate-capacity.html), chemeurope.com, 2012 | First paragraph | Copyright; facts only |
| 4 | BASF, [Ammonium Bicarbonate SH Food Grade, product specification](https://basf.com/dam/jcr:ab2cebaf-39fd-3255-8d97-d6f1d44cbdfd/basf/www/mx/documents/Bicarbonato%20de%20amonio%20TDS%20201223.pdf), revision 4, 2021-02-02 | Sections 1 and 2 | Copyright; facts only |
| 5 | [WO 2023/031682 A1](https://patents.google.com/patent/WO2023031682A1/en), methods for preparing ammonium bicarbonate | Description of the plant; claims 1 and 6 | Patent; facts only |
| 6 | Chen, Wang and Mai, UNIDO conference, [techno-economic evaluation of a 10,000 t/a ammonia plant](https://downloads.unido.org/ot/47/92/4792435/10001-15000_11612.pdf), document 11612, 1982 | Abstract and section I, p. 1; Table II | UNIDO fair-use notice; facts only, with credit |
| 7 | Yara, [Fertilizer Industry Handbook 2018](https://www.yara.com/siteassets/investors/057-reports-and-presentations/other/2018/fertilizer-industry-handbook-2018-with-notes.pdf) | Slide note 23 | Copyright; one fact restated |
| 8 | [CN 104355323 B](https://patents.google.com/patent/CN104355323B/en), food-grade ammonium bicarbonate from flue gas and ammonia-still vapour | Steps 1 to 8 | Patent; facts only. Read in machine translation |
| 9 | PubChem, [ammonium bicarbonate, CID 14013](https://pubchem.ncbi.nlm.nih.gov/compound/14013) | Solubility: 21.3% at 30 °C, read as wt% of solution | Facts only; the underlying handbook was not read |
| 10 | JECFA, [ammonium hydrogen carbonate](https://fao.org/fileadmin/user_upload/jecfa_additives/docs/Monograph1/Additive-024.pdf) | Assay; non-volatile residue | FAO copyright; facts only |
| 11 | Ding and Zhuang, UNIDO conference, [improving ammonium bicarbonate fertiliser](https://downloads.unido.org/ot/47/92/4792414/10001-15000_11595.pdf), document 11595, 1982 | Printed p. 4, 5 (Tables 1 to 3), 6 and 7 | UNIDO fair-use notice; facts only, with credit |
| 12 | [`chemicals` 1.5.2](https://github.com/CalebBell/chemicals), Python library | `Hfs` for the salt (CRC); default `Hfg` for ammonia and CO₂ and `Hfl` for water | MIT; the underlying tables were not read |

**Not read.** The Ullmann and Kirk-Othmer articles named in the issue are leads only. No text, table, figure or value from them is used.
