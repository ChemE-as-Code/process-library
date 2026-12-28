# Dairy spreads and desserts: half-fat butter spread

**Defined brief for [#766](https://github.com/ChemE-as-Code/process-library/issues/766)** (parent tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174), priority P3). The issue names two variants, which stay apart here:

- **Emulsified dairy spread: the reference case, sized below.** A water-in-milk-fat spread with 40% milk fat, made from cream in a scraped-surface line and packed in tubs. In the EU this is half-fat butter.
- **Formulated dairy dessert: described, not sized.** The named product is ready-to-eat vanilla pudding.

This is an unreviewed brief. It reserves no process ID and claims no tier or maturity. Numbers in brackets such as [1] point to the source register. **ASSUMED** marks our own choices, *calculated* marks results worked out here, and **OPEN** marks what is missing.

## Result in brief

- **1 t of spread takes 944 kg of cream at 42.4% fat**, 27 kg of skim milk powder and 29 kg of salt and additives. **No liquid water is added:** the cream brings 492 of the 493 kg of water.
- **Pasteurising at 95 °C needs 309 MJ/t** (86 kWh). Up to 183 MJ/t can come back from cooling the product to 35 °C.
- **The scraped-surface chiller must remove 38 kWh/t** between 35 and 10 °C: 21 for cooling, 9 for fat crystallisation and 8 for shaft work.
- **The recipe is a patent example, not a plant record.** Two of its additives are not on the Codex list as written, and its protein figure does not fit ordinary milk solids.
- **Losses, cleaning, packaging and metered energy are OPEN.** No open plant value was found for either product.

## Why the spread is the reference case

A comment on #766 suggests a named dessert first. The later plan asks for one of the two, with a crystallisation train. The spread fits that better: one patent example gives its recipe, pasteurisation and chilling together [1], and fat crystallisation separates it from the milk products already in the library. The dessert has a named plant and a patent recipe too, so it can follow as a second case.

## Product and boundary

| Item | Reference case | Source |
| --- | --- | --- |
| Functional unit | 1 t of packed spread at 3 °C at the gate, net of packaging | Choice |
| Milk fat | 40.0 wt% | **ASSUMED**, middle of the EU range |
| EU name and limits | Half-fat butter: 39–41% milk fat. Outside that range, and below 60%, the name is "dairy spread X%" | [2], Appendix II, part A |
| Codex limits | Dairy fat spread: milk fat at least 10% and below 80%, and at least two thirds of the dry matter | [3], section 3.3 |
| Structure | Water-in-oil emulsion, solid at 20 °C | [3], section 2 |

**Inside:** cream and powder receipt, mixing, homogenising, pasteurising, chilling and phase inversion, tub filling, cold store, rework and cleaning. **Outside:** milk separation, powder and additive manufacture, packaging manufacture, wastewater treatment, distribution.

**How the neighbouring briefs differ**

| Brief | Fat phase | Fat | How the emulsion forms |
| --- | --- | --- | --- |
| [Butter and anhydrous milk fat](765-butter-anhydrous-milk-fat.md) (#765) | Milk fat | 81% (butter) | Churning. Buttermilk drains off as a co-product |
| **This brief** (#766) | Milk fat only | 40% | Chilling and working invert the cream. **Nothing drains off** |
| [Margarine and shortening](804-margarine-shortening.md) (#804) | Refined vegetable oils | 80.7% (margarine) | Water phase mixed into oil, then chilled |

Blends of milk fat and vegetable oil belong to none of the three yet.

## Commercial evidence

- **Kirkby Creamery (England)** made spreads in 2014 by blending a water phase with vegetable oils and, in some recipes, cream and butter. The emulsion is pasteurised, chilled and packed, with two ammonia plants for cooling. Capacity was almost 250,000 t/a and output almost 60,000 t/a ([4a], p. 2). Its permit describes mainly **vegetable fat spreads**, so it proves the line type and scale, not this recipe. Its present state is **OPEN**.
- **Aurivo (Ireland)** sells a half-fat butter that it describes as real Irish butter [5]. This shows that the product is on sale. No plant or tonnage is given.

**Model size: 3.2 t/h**, the 7,000 lb/h of one scraped-surface chiller in a butter-spread patent ([6], col. 3, lines 16–20). At 6,000 h/a (**ASSUMED**) that is 19 kt/a. The balance is per tonne and does not depend on it.

## Route

| Step | Operating value | Source |
| --- | --- | --- |
| 1. Warm the cream, then add powder, alginate, salts and sorbate | 50 °C | [1], col. 5, lines 45–52. Adding milk powder: col. 6, lines 24–27 |
| 2. Heat and add the monoglyceride emulsifier | 70 °C | [1], col. 5, lines 52–56 |
| 3. Homogenise in two stages | 2,000 and 500 psi (138 and 34 bar), fat droplets of 2–3 µm | [1], col. 5, lines 56–60 |
| 4. Pasteurise | **95 °C for about 30 s** | [1], col. 5, lines 60–62 |
| 5. Plate cooler | **95 → 35 °C** | [1], col. 5, lines 62–63 |
| 6. Stir slowly in a jacketed tank | Fat starts to crystallise. Time and outlet temperature **OPEN** | [1], col. 5, lines 1–5 and 64–65 |
| 7. Scraped-surface chiller with two units | **35 → 10 °C** (range 9–12 °C). Here the emulsion inverts to water-in-oil, with no liquid separating | [1], col. 5, lines 6–13 and 66–68 |
| 8. Fill tubs, then hold in the cold store | 2–4 °C for 36 h. 3 °C is used here | [1], col. 6, lines 1–2 |

The chiller inlet is taken as 35 °C, as if the tank in step 6 removed no heat (**ASSUMED**). Any cooling there moves duty from the chiller to the tank jacket.

**Other routes**

- **From butter.** Melt butter at no more than 98 °F (37 °C), mix in a water phase pasteurised at 160–165 °F (71–74 °C) for 10–15 s, and chill to 70 °F (21 °C) ([6], col. 3, lines 1–20). Its example has 64% fat. It allows 40% for tubs, with emulsifiers helpful below 60% (col. 2, lines 2–4 and 55). Here liquid water becomes a real input, see below.
- **From cultured cream with gelatin.** Pasteurise at 85 °C for 15 s, cool to 13 °C, work to 21 °C and chill to 14 °C ([7], col. 5, lines 34–42). The inventors chose it because the route in [1] keeps all the lactose and can taste too sweet ([7], col. 1, lines 36–44). This is a product risk of our reference case.

## Recipe and water balance

**Basis:** Example 1 of [1] (col. 5, lines 45–56), by parts: 97 cream with 40% fat and 8% milk solids, 1.2 salt, 0.9 distilled monoglycerides, 0.5 sodium alginate, and 0.1 each of sodium tetrapyrophosphate, sodium citrate and potassium sorbate. The parts add up to 99.9.

**Two changes were needed.**

1. **Fat.** As written, the example gives 97 × 0.40 / 99.9 = **38.8% fat**, just below the EU range for half-fat butter. We raise the cream fat to reach 40.0%. The result, 42.4%, is close to the "about 42%" in claim 15 of [1].
2. **Milk solids.** Natural cream does not hold 8% solids-not-fat. With the serum of #765 (9.47% solids), cream at 40% fat has 60 × 0.0947 = 5.7%. Skim milk powder makes up the difference.

**Method.** Additives keep the amounts of [1] per 100 kg of product. The cream mix is the other 971 kg, with 400 kg of milk fat and 8% × 971 = 77.68 kg of milk solids-not-fat. Skim milk powder has 3.16% water and 0.77% fat [8a]. Total mass, fat and solids then fix the cream mass, the cream fat and the powder mass. Additives are taken as dry, and loss as zero (both **ASSUMED**).

| kg per t of spread | Total | Water | Milk fat | Milk solids-not-fat | Other |
| --- | ---: | ---: | ---: | ---: | ---: |
| Cream, 42.36% fat | 943.76 | 492.46 | 399.79 | 51.51 | 0 |
| Skim milk powder | 27.24 | 0.86 | 0.21 | 26.17 | 0 |
| Liquid water added | 0 | 0 | 0 | 0 | 0 |
| Salt | 12.00 | 0 | 0 | 0 | 12.00 |
| Distilled monoglycerides | 9.00 | 0 | 0 | 0 | 9.00 |
| Sodium alginate | 5.00 | 0 | 0 | 0 | 5.00 |
| Sodium tetrapyrophosphate | 1.00 | 0 | 0 | 0 | 1.00 |
| Sodium citrate | 1.00 | 0 | 0 | 0 | 1.00 |
| Potassium sorbate | 1.00 | 0 | 0 | 0 | 1.00 |
| **Total in** | **1,000.00** | **493.32** | **400.00** | **77.68** | **29.00** |
| **Spread out** | **1,000.00** | **493.32** | **400.00** | **77.68** | **29.00** |

The balance closes by construction, so closure says nothing about the recipe. Colour and flavour are left out, because [1] gives no amount.

**Where the water comes from**

| kg per t of spread | Cream route (reference) | Butter route |
| --- | ---: | ---: |
| Cream | 943.8 | 0 |
| Butter of #765 (81% fat, 15.9% water, 1.5% solids, 1.6% salt) | 0 | 493.1 |
| Skim milk powder | 27.2 | 73.2 |
| Salt added | 12.0 | 4.1 |
| Other additives | 17.0 | 17.0 |
| **Liquid water added** | **0** | **412.6** |
| Water from cream or butter | 492.5 | 78.4 |
| Water from the powder | 0.9 | 2.3 |
| **Water in the spread** | **493.3** | **493.3** |

The butter route is *calculated* for the same composition. No source confirms that this recipe is stable when made that way.

**Upstream milk.** With 3.9% fat in raw milk and 0.05% in skim milk, as in #765, the cream needs 943.76 × (0.4236 − 0.0005) / (0.039 − 0.0005) = **10.4 t of raw milk** and leaves 9.4 t of skim milk. Both stay in the [market milk brief](760-market-milk-cream.md) (#760).

**Loss.** Start-up, flushing and changeover losses are **OPEN**. Each 1% of product lost adds 9.4 kg of cream and sends 4 kg of milk fat to rework or wastewater.

### Checks on the recipe

| Check | Result | Verdict |
| --- | --- | --- |
| EU milk fat, 39–41% [2] | 40.0% | Met |
| Codex: milk fat at least two thirds of dry matter [3] | 400 / 506.7 = 78.9% | Met |
| Codex: potassium sorbate at most 2,000 mg/kg as sorbic acid below 59% fat ([3], section 4) | 1,000 × 112.13 / 150.22 = 746 mg/kg | Met |
| Codex: monoglycerides, sodium alginate ([3], section 4) | Allowed at good-practice level | Met |
| Codex: tetrapyrophosphate and citrate ([3], section 4) | The list has disodium diphosphate, and mono- and disodium citrate. **Tetrasodium diphosphate is not listed.** The patent does not say which citrate it means. The standard does not foresee sequestrants | **Not met as written.** A replacement and its effect on pH are **OPEN** |
| Protein | 29 kg/t (2.9%), at 36.16 / 96.07 of the milk solids [8a]. The patent counts protein as 65% of milk solids (col. 6, lines 27–28) and claims at least 4% (claim 18) | **Below the claim.** Ordinary milk solids cannot give both 8% solids and 4% protein |
| Alginate | [1] needs more alginate at lower protein: 0.70% at 3.9% protein against 0.50% at 5.2% (Table 2) | The dose of 0.5% may be too low. **OPEN**, needs a trial |

Additive rules of the EU and other markets were not checked and are **OPEN**.

## Heating and cooling

**Properties**

| Input | Value | Source |
| --- | --- | --- |
| Specific heat | Mass-weighted sum of component equations in temperature. Mean for the spread: 3.04 kJ/(kg K) from 4 to 95 °C, 3.02 from 10 to 35 °C | [9], equations 4 and 6 and table 2, p. 7, which restate Choi and Okos (1986; not read here) |
| Composition used | Water 49.33%, fat 40.90%, protein 2.92%, carbohydrate 4.70%, ash 2.14% | *Calculated*. Monoglycerides count as fat, alginate as carbohydrate, salts as ash (**ASSUMED**) |
| Heat of crystallisation of milk fat | 80.7 kJ per kg of fat | [10], Table 2: melting enthalpy of clarified butter, measured by calorimetry from 10 to 100 °C (section 2.6). Used for crystallisation, all of it above 10 °C (**ASSUMED**) |
| Shaft work of the chiller | 8.2 kWh/t: 100 hp for 20,000 lb/h, all turned into heat in the product (**ASSUMED**) | [11], col. 2, lines 24–25. A shortening line, as used in #804 |

**Duties per tonne**

| Step | Calculation | MJ/t | kWh/t |
| --- | --- | ---: | ---: |
| Heat the mix, 4 → 95 °C | 1,000 × 3.040 × 91 | 276.7 | 76.9 |
| Melt the fat | 400 × 80.7 | 32.3 | 9.0 |
| **Heating before recovery** | | **309.0** | **85.8** |
| **Plate cooler, 95 → 35 °C** | 1,000 × 3.052 × 60 | **183.1** | **50.9** |
| Chiller: cool, 35 → 10 °C | 1,000 × 3.020 × 25 | 75.5 | 21.0 |
| Chiller: crystallise the fat | 400 × 80.7 | 32.3 | 9.0 |
| Chiller: remove shaft work | 8.2 × 3.6 | 29.6 | 8.2 |
| **Chiller, total cold** | | **137.4** | **38.2** |
| **Cold store: 10 → 3 °C** | 1,000 × 3.008 × 7 | **21.1** | **5.8** |

The cream arrives at 4 °C (**ASSUMED**). *Energy check:* 309.0 + 29.6 = 338.6 MJ go in and 183.1 + 137.4 + 21.1 = 341.6 MJ come out. The difference of 3.0 MJ is the product leaving 1 K colder than it came.

**Heat recovery.** The plate cooler could supply at most 183 MJ/t, which would warm the feed to about 54 °C. The steam duty then falls to **126 MJ/t (35 kWh)**. This is an upper bound: cream is mixed at 50 °C and homogenised at 70 °C between the two duties, so a water loop is needed. At Kirkby, product is preheated with water from the pasteuriser's cooling section ([4b], p. 6). The fraction recovered there is not given and is **OPEN**.

**How firm is the chiller duty?**

| Change | Cold, kWh/t |
| --- | ---: |
| **Base case** | **38.2** |
| Heat of crystallisation 22.2 kJ/kg: milk fat cooled at 1 °C/min ([12], Table 2) | 31.7 |
| Heat of crystallisation 118 kJ/kg: the reduced-fat butter sample in [10], Table 2, taken per kg of fat (**ASSUMED**) | 42.3 |
| Shaft work 1.0 kWh/t: low-pressure line ([11], col. 2, lines 25–28) | 31.0 |
| Chiller outlet 12 °C, the upper end in [1] | 36.5 |

The two studies of milk fat differ by a factor of almost four, so this property should be measured on the chosen fat. In [10] the lactose-free, salted and reduced-fat butters took up more heat on melting than clarified butter although they hold less fat. That is not explained there.

**Check on the heat of crystallisation.** In [7], a spread leaves the cooler at 13 °C and warms to 21 °C in the working unit (col. 5, lines 36–40). It holds 66.7% cream of at least 50% fat (col. 4, line 45, and col. 5, line 27). With the same specific heats, 8 K is 26 kJ per kg of spread, or **at most 79 kJ per kg of fat** (*calculated*). This includes shaft work and leaves out jacket cooling and any crystals formed earlier, so it checks the size only.

**Electricity, *calculated***

| Item | Calculation | kWh/t |
| --- | --- | ---: |
| Homogeniser | 13.8 MPa at 970 kg/m³ and 85% efficiency (density and efficiency **ASSUMED**) | 4.6 |
| Chiller shaft | As above | 8.2 |
| Refrigeration | (38.2 + 5.8) × 0.358, the compressor power per unit of cold of `utility-brine-minus-15` [13] | 15.7 |
| **Sum** | | **28.6** |

Filling, pumps, stirring, cold-store heat gain, condenser fans and site services are missing, so the real figure is higher. The homogeniser also warms the product by about 4 K, which is not credited to the heating duty.

**No benchmark applies.** The EU energy levels for dairies cover market milk, cheese, powder and fermented milk, not spreads or desserts. The English regulator set them aside for a dessert plant for that reason ([14b], p. 16). They must not be used to fill the gaps here.

## Cleaning, wastewater and waste

| Item | Status |
| --- | --- |
| Cleaning method | In place for most equipment, with some manual cleaning ([4a], p. 3) |
| Cleaning water, chemicals, temperature, frequency | **OPEN**. The Kirkby permit asks the operator to report water and energy per tonne of product but prints no value ([4a], p. 17) |
| Wastewater | Effluent treatment on site before the sewer ([4a], p. 2). Volume and load **OPEN** |
| Fat to wastewater | 4 kg per tonne for each 1% of product lost that is not reworked (*calculated*) |
| Rework | [7] returns product to the mixing tank when the packing machine stops (col. 5, lines 43–47). Share **OPEN**. It adds heating and cooling, not net feed |
| Tubs, lids and cases | Mass **OPEN** |

**There is no buttermilk**, so the spread line needs no allocation of its own. The split between cream and skim milk belongs to #760 and should use the rule chosen there.

## Second variant: vanilla pudding

**Commercial evidence.** Ambrosia Creamery (England) makes custard, semolina, rice pudding and pot desserts. It can process 420,000 litres a day, runs 24 hours on six days a week, and receives milk, cream, sugar and starch in bulk ([14a], p. 2). Eurodesserts, named in #766, states that it makes milk desserts on indirect and direct ultra-high-temperature lines [15]. Neither source gives a recipe, a yield or an energy figure.

**Recipe and conditions** from one patent example ([16], col. 6, lines 37–62):

| Ingredient | wt% |
| --- | ---: |
| Low-fat milk, 2% fat | 66.09 |
| Water | 18.10 |
| Sucrose | 10.10 |
| Starch | 4.10 |
| Flavour | 0.36 |
| Sodium alginate | 0.23 |
| Sodium stearoyl lactylate | 0.20 |
| **Sum as printed** | **99.18** |

The missing 0.82% is not explained in the source. With milk at 1.98% fat and 89.21% water [8b], the pudding holds about **1.3% milk fat and 77% water**: 59.0 points from milk and 18.1 added, before the moisture in the starch (*calculated*).

1. Mix at 43 °C, warm to 57 °C and homogenise at 2,500 and 500 psi (172 and 34 bar).
2. Cool to 7 °C (45 °F; the patent prints 5.6 °C).
3. Heat to **138 °C and hold for 20 s**. This cooks the starch and sterilises the mix.
4. Cool to **24 °C** and fill plastic cups.

**How it differs from the spread.** Water stays the continuous phase, starch and gum give the structure, and fat crystallisation hardly matters. The heavy duties are the ultra-high-temperature heating and the cooling of a thick product. They are **not calculated here**. Plant evidence must come before a balance.

## Library interfaces

| Flow | Library link | Gap |
| --- | --- | --- |
| Cream, 42.4% fat | #760, which separates cream at 40% | Fat target must be raised |
| Butter, for the other route | #765 | Brief only |
| Skim milk powder | [Dairy powders](762-dairy-powders.md) (#762) | Brief only |
| Sodium alginate | [Alginates](709-alginates.md) (#709) | Brief only |
| Potassium sorbate | [Sorbic acid and sorbates](813-sorbic-acid.md) (#813) | Brief only |
| Monoglycerides | `glycerol-1` as a feed | No emulsifier entry |
| Salt | `sodium-chloride` in `lci/mappings.yaml` | Food grade not covered |
| Phosphate and citrate | None matched | Choice **OPEN** |
| Cold | `utility-brine-minus-15`, `utility-ice-water` | Ammonia evaporating in the chiller jacket is not an existing utility |
| Steam | `utility-steam-ng-boiler` | Recovery **OPEN** |
| Wastewater | `utility-wwtp` | Needs fat removal first |

## Hazards

**Not assessed.** A later entry must cover at least ammonia next to a food line, pressure in a blocked chiller, hot product and steam at 95 °C, cleaning chemicals, and milk as an allergen. Food safety needs its own study: the pasteurisation values above are what the patent reports, not a validated kill step.

## What does not close

1. **The recipe.** The patent's protein share does not match ordinary milk solids, and its sequestrants do not match the Codex list. A pilot recipe with measured fat, water, protein and pH comes first.
2. **Plant data.** No metered energy, water or yield was found for a dairy spread or a dessert line. All duties above are *calculated*.
3. **Heat of crystallisation**, uncertain by a factor of almost four between two studies.
4. **Heat recovery**: between none and 183 MJ/t.
5. **Losses, rework, cleaning, packaging and wastewater load.**
6. **Operating hours, and a plant that makes this product.** The site found with process data makes mainly vegetable spreads.
7. **Dessert:** a plant recipe, the heating and cooling duty, and the choice between sterilising before or after filling.

**Next deliverable:** a block flow diagram with a stream table for one 3.2 t/h spread line, with rework as a recycle and the pasteuriser as a heat-recovery loop. Items 1 and 2 come first.

## Source register

All sources were accessed on 2026-12-28. Only single facts are used, in our own form.

| No. | Source and location | Reuse terms | Used for |
| --- | --- | --- | --- |
| 1 | US 4,307,125, *Low fat butter-like spread*, 1981, Gay-Lea Foods Co-operative, [scan](https://patentimages.storage.googleapis.com/pdfs/US4307125.pdf), cols. 4–8 | US patent text, see note | Recipe, temperatures |
| 2 | [Regulation (EU) No 1308/2013, Annex VII](https://www.legislation.gov.uk/eur/2013/1308/annex/VII), Appendix II, part A. Read as the UK-hosted copy | Legislation; EU texts are free to reuse under Decision 2011/833/EU | Names, fat limits |
| 3 | Codex Alimentarius, *Standard for dairy fat spreads*, CXS 253-2006, version amended in 2018, FAO and WHO, [archived copy](https://web.archive.org/web/2022id_/https://www.fao.org/fao-who-codexalimentarius/sh-proxy/en/?lnk=1&url=https%253A%252F%252Fworkspace.fao.org%252Fsites%252Fcodex%252FStandards%252FCXS%2B253-2006%252FCXS_253e.pdf). The [list of standards](https://www.fao.org/fao-who-codexalimentarius/codex-texts/list-standards/en/) shows a later revision of 2023, not read | FAO and WHO copyright; limits restated only | Compliance checks. No input to the balance |
| 4 | Environment Agency, Kirkby Creamery, permit EPR/VP3234NX, 2 June 2014: (a) [permit](https://assets.publishing.service.gov.uk/media/5a7e00e0e5274a2e8ab4535f/Permit.pdf), (b) [decision document](https://assets.publishing.service.gov.uk/media/5a7e47a8ed915d74e6225457/Decision_document.pdf). PDF pages | GOV.UK publication, [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/) unless stated otherwise | Line type, scale |
| 5 | Aurivo, [Consumer foods](https://www.aurivo.ie/consumer-foods/) | Company page, no open licence. No numerical input | Product on sale |
| 6 | US 5,133,985, *Fat spread and the process of manufacture*, 1992, Saffola Quality Foods, [scan](https://patentimages.storage.googleapis.com/pdfs/US5133985.pdf), cols. 2–3 | As [1] | Line size, butter route |
| 7 | US 5,149,559, *Process for the preparation of a low calorie butter spread*, 1992, [scan](https://patentimages.storage.googleapis.com/pdfs/US5149559.pdf), cols. 1, 4 and 5 | As [1] | Cultured route, heat check, rework |
| 8 | US Department of Agriculture, [FoodData Central](https://fdc.nal.usda.gov/), SR Legacy, April 2018 file: (a) 170877, dry nonfat milk, regular; (b) 172205, reduced-fat milk, 2% | Public domain | Compositions |
| 9 | M. E. Castell-Perez, [*Freezing of Food*](https://doi.org/10.21061/IntroBiosystemsEngineering/Freezing_Food), Introduction to Biosystems Engineering, 2020 | CC BY 4.0 | Specific heats |
| 10 | [*The Influence of Different Butter Type, Their Fatty Acid Composition and Melting Enthalpy on the Viability Rate of* Lacticaseibacillus rhamnosus *GG*](https://doi.org/10.3390/foods13233803), Foods 2024, 13, 3803 | CC BY 4.0 | Heat of crystallisation |
| 11 | US 4,439,461, 1984, [scan](https://patentimages.storage.googleapis.com/pdfs/US4439461.pdf), col. 2. Taken from the [#804 brief](804-margarine-shortening.md), not read again | As [1] | Shaft work |
| 12 | T. Izsó, L. Somogyi, A. Soós and I. Zeke, [Periodica Polytechnica Chemical Engineering 2018, 62(2), 182–187](https://doi.org/10.3311/PPch.10470), section 2.2.2 and Table 2 | Creative Commons Attribution | Sensitivity |
| 13 | This library, `processes/utility-brine-minus-15/process.yaml`: 152.7 + 205.1 = 357.8 kWh per 1,000 kWh of cold, brine pump left out. Concept stage, unreviewed | CC BY 4.0 | Refrigeration power |
| 14 | Environment Agency, Ambrosia Creamery, EPR/EP3334KC/V005, September 2023: (a) [variation notice](https://assets.publishing.service.gov.uk/media/6502f272702634000d89b855/Variation_Notice_EP3334KC-V005.pdf), (b) [decision document](https://assets.publishing.service.gov.uk/media/6502f282702634000d89b856/Decision_Document_EP3334KC-V005.pdf) | As [4] | Dessert plant, benchmarks |
| 15 | The Dairy Food Group, [Eurodesserts](https://thedairyfoodgroup.com/en/eurodesserts/) | Company page, no open licence. No numerical input | Dessert manufacture |
| 16 | US 5,238,699, *Ready-to-eat, low/no-fat puddings and process*, 1993, [scan](https://patentimages.storage.googleapis.com/pdfs/US5238699.pdf), col. 6, Example 2 | As [1] | Pudding recipe |

**US patents:** the [US Patent and Trademark Office](https://www.uspto.gov/terms-use-uspto-websites) states that patent text and drawings are typically not subject to copyright, apart from marked parts.

**Conversions:** 1 lb = 0.45359 kg; 1 hp = 0.7457 kW; 1 psi = 6.895 kPa; molar masses 112.13 (sorbic acid) and 150.22 g/mol (potassium sorbate).

**Not used for values:** the [Ullmann chapter](https://doi.org/10.1002/14356007.a16_589.pub3) named in #766 (all rights reserved, not read).
