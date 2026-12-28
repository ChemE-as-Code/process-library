# Native guar gum from guar seed by splitting, dehusking and milling

**First model proposed for [#714](https://github.com/ChemE-as-Code/process-library/issues/714)** (tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174)): guar seed is split, the germ is sieved off, the husk is loosened with heat and rubbed off, and the remaining endosperm halves ("splits") are hydrated, flaked, ground, dried and sieved to powder. The product is unmodified **food-grade** guar gum (E 412). The germ and the husk cut leave as two separate feed co-products. Candidate name `guar-gum-1`; no process ID is reserved. This is an unreviewed brief: maturity is unassessed, and grade, capacity and allocation await agreement. Numbers in parentheses such as (1) point to the source register, which also states the reuse terms. Every design value without a source is **ASSUMED** or left **OPEN**.

**Main findings**

- About 3.5 t of seed give 1 t of powder, with 1.05 t of germ cut and 1.30 t of husk cut.
- The husk cut (37% of the seed) is about twice the husk in the seed (14–20%). It carries endosperm, and by our balance germ as well. Hull, germ and endosperm fractions of the seed must therefore not be used as product yields.
- Drying the hydrated splits is the largest calculated heat demand, at least 2.5 GJ per tonne of powder. The published 71 kWh/t of electricity for this dryer (2, 3) covers at most about a fifth of that heat.
- The listed electricity is 221 kWh per tonne of powder, without flaking and dust filters. The dryer is 65% of it, so the unclear basis of its published value matters most.

## Grade and variants

| Grade | Description | Decision |
| --- | --- | --- |
| Food grade, native | Splits freed from husk, then milled. Legal purity limits exist (4, 5) | **Selected**: it is the unmodified gum the issue asks for first, and the only grade here with a public specification |
| Industrial grade, native | Same line, milled finer for oil and gas use (2, p. 9), or made from splits with husk left on (1, col. 6 l. 63–67) | Variant of the milling section |
| Washed or clarified gum | Alcohol wash, or dissolution and alcohol precipitation (4; 5, section 3.1.3) | Variant; needs a solvent loop |
| Hydroxypropyl, carboxymethyl, cationic, depolymerised | Chemical or enzymatic modification of splits or powder | Recorded only; each needs its own reaction basis |

## Feed and product

**Seed composition**

| Part of the seed | Range | Measured, three genotypes (6, Table 3) |
| --- | --- | --- |
| Germ | 40–46% (1, col. 3 l. 42–43) | 43.4–44.2% |
| Endosperm | 38–45% (1, col. 3 l. 43–44) | 36.0–39.9% |
| Hull (husk) | 14–20% (1, col. 3 l. 44–45) | 13.5–14.1% |
| Moisture of whole seed | 13.5% in a plant model (2, Table A.4) | 9.05–12.4%, mean 11.1% (6, Table 2) |

The ranges in 1 are on a dry basis (col. 3 l. 45–47). In 6 the parts were oven dried before weighing.

**Product specification (proposed)**

| Property | Value | Evidence |
| --- | --- | --- |
| Galactomannan | At least 75% | EU assay (5, Table 1). Refined splits are graded at 80% gum or more (7, p. 36) |
| Moisture | 10%; legal limit 15% (105 °C, 5 h) | **ASSUMED** inside 8–12% (8, col. 4 l. 1–3); batches measured 8.9–9.8% (5, section 3.1.2); limit from 4 and 5 |
| Protein (N × 6.25) | At most 10% | 4; 5, Table 1 |
| Acid-insoluble matter | At most 7% | 4; 5, Table 1 |
| Ash | At most 1.5% (4), 5.5% in the EU (5, Table 1) | The two texts differ; the stricter value is proposed |
| Pentachlorophenol | At most 0.01 mg/kg | 5, Table 1; set after contaminated batches were found |
| Particle size | All below 100 US mesh (0.15 mm) | **ASSUMED**; the screen used before the viscosity test in 8 (col. 4 l. 45–49). Powder averages 10–100 µm (1, col. 4 l. 63–65) |
| Viscosity | **OPEN**; about 3,900 mPa·s as a marker | One batch flaked in the conventional way gave 3,940 mPa·s (8, Example II). Test basis: 0.9% dry gum in water, 25 °C, Brookfield RVT, spindle 5, 20 rpm (8, col. 4 l. 17–45) |

Viscosity is only comparable on one test basis. The food texts (4, 5) set no numerical viscosity limit.

## Boundary and functional unit

| Item | Basis | Evidence |
| --- | --- | --- |
| Functional unit | 1 t of native food-grade guar gum powder at 10% moisture (900 kg dry), at the plant gate | **ASSUMED** |
| Start | Threshed guar seed at the mill gate | **ASSUMED**; guar farming and transport are outside |
| Included | Seed cleaning, splitting, germ sieving, heating and dehusking, hydration, flaking, grinding, drying, sieving, dust filters | 1 (col. 3 l. 51 to col. 4 l. 67), 7 (p. 104) |
| Excluded | Farming, germ and husk toasting or pelleting, alcohol wash, modification, packing, use | **ASSUMED** |
| Capacity | **OPEN**. Comparison: a model plant for 22,680 t/a of seed on 350 days (2, p. 8), about 6,400 t/a of powder at the yield below (calculated) | 2 describes a model, not an operating plant |

**First flowsheet.** Cleaner → splitting mill → germ sieve → heated drum → dehusking machine and sieve → hydration mixer → flaking rolls → hammer mill → flash dryer → product sieve, with oversize back to the mill. Dust filters serve all milling and sieving steps.

An industry profile gives the same order, with grinding before drying (7, p. 104 and 107). Another practice dries the flakes in the mill with hot air (1, col. 4 l. 56–63).

## Operating conditions reported

| Step | Reported | Source |
| --- | --- | --- |
| Heating before dehusking | Rotating drum heated from outside by steam or flame; the husk dries, shrinks and loosens | 1, col. 6 l. 27–35 |
| | Alternative: raise the moisture from 13.5% to 30% with steam | 2, p. 8 and Table A.4 |
| | 80 °C, 15 min | 3, Table 6 |
| Hydration | 80–120 kg splits per 100 kg water, preferred 100–110; 30 min to several hours | 1, col. 4 l. 45–49 |
| | 75–125 kg water per 100 kg splits, total moisture 50–60% (for extrusion); 20–80 °C, 30 min to 2 h | 8, col. 2 l. 31–64 |
| | To 45% moisture; 35–55% is acceptable | 2, p. 8 |
| Flaking | Two rolls at different speeds; the shear heats the flakes | 1, col. 4 l. 49–56 |
| Drying | Flash dryer, air inlet 112–132 °C, after wet grinding | 8, col. 5 l. 7–8 |

Excessive heat lowers the viscosity (8, col. 2 l. 53–55), which limits the splits and gum temperature in every step. The 425 °C drying temperature in 3 (Table 6) has no stated location; it is not used.

## Mass balance per tonne of powder

**Yields.** Conventional milling gives about 30% germ, 37% husk and 29% dehusked splits (1, col. 6 l. 50–55). An Indian industry profile gives 29% splits, 30% and 37% for the two by-products, and 4% others (7, p. 106). The two agree.

**Inputs**

1. Yields of 29% splits, 30% germ cut, 37% husk cut and 4% other, applied to dry solids (**ASSUMED** basis).
2. The 4% is foreign matter, dust and unaccounted solids, taken out at cleaning (**ASSUMED** place).
3. Moisture: seed 11% (**ASSUMED**, rounded mean of 6), splits 10% (upper end of 8–10%, 8, col. 2 l. 23–24), germ and husk cuts 10% (value cited in 6, p. 54 and 56), powder 10%.
4. Hydration with 1.00 kg water per kg of splits (Example I of 8, inside the range of 1), all absorbed (**ASSUMED**).
5. Dust loss from splits to powder 1.5% of dry solids (**ASSUMED**: about 0.3% per operation, 2, Table A.4, for five operations).

**Calculation.** Dry splits: 900 / (1 − 0.015) = 913.7 kg. Dry seed: 913.7 / 0.29 = 3,150.7 kg. Seed as received: 3,150.7 / 0.89 = 3,540.1 kg.

| Stream | Dry solids, kg | Water, kg | Total, kg |
| --- | ---: | ---: | ---: |
| *In* | | | |
| Guar seed, 11% moisture | 3,150.7 | 389.4 | 3,540.1 |
| Hydration water | 0.0 | 1,015.2 | 1,015.2 |
| **Total in** | **3,150.7** | **1,404.6** | **4,555.3** |
| *Out* | | | |
| Guar gum powder | 900.0 | 100.0 | 1,000.0 |
| Germ cut | 945.2 | 105.0 | 1,050.2 |
| Husk cut | 1,165.8 | 129.5 | 1,295.3 |
| Foreign matter and unaccounted solids | 126.0 | 15.6 | 141.6 |
| Dust loss, splits to powder | 13.7 | 1.5 | 15.2 |
| Water vapour, splitting and dehusking | 0.0 | 37.8 | 37.8 |
| Water vapour, product dryer | 0.0 | 1,015.2 | 1,015.2 |
| **Total out** | **3,150.7** | **1,404.6** | **4,555.3** |

Closure residual: **0.0 kg** on total mass and on dry solids, from unrounded values. The two vapour rows are found by difference in water, so this checks consistency, not the yields.

**Intermediate streams.** Undehusked splits: 2,079.5 kg dry, 2,336.5 kg at 11% moisture. Dehusked splits: 1,015.2 kg. Hydrated splits: 2,030.5 kg at 55% moisture.

### What the cuts contain

Per 100 kg of dry seed, with **ASSUMED** 16 kg of hull:

- Dehusked splits are about 90% endosperm and 10% husk (1, col. 4 l. 11–15): 26.1 kg and 2.9 kg.
- The husk cut then holds the other 13.1 kg of hull. At 33% endosperm (**ASSUMED**, inside the 25–40% of 1, col. 4 l. 24–25), it holds 12.2 kg of endosperm.
- The remaining 11.7 kg of the husk cut must be germ. With the 30 kg germ cut, the seed holds 41.7 kg of germ and 38.3 kg of endosperm, plus the 4 kg of other solids.

These totals lie inside the seed ranges of 1. The yields and the composition are therefore compatible, if the husk cut contains germ fragments. No source read here confirms that; an assay of the husk cut is **OPEN**.

About 32% of the endosperm is lost with the husk cut (12.2 / 38.3). Reference 1 reports a gum loss of 25–35% (col. 6 l. 48–49).

### Sensitivity to yield and water

| Case | Seed, kg/t | Hydration water, kg/t | Dryer evaporation, kg/t |
| --- | ---: | ---: | ---: |
| Reference | 3,540 | 1,015 | 1,015 |
| Splits yield 32.5%, as in the model of 2 (Table A.4) | 3,159 | 1,015 | 1,015 |
| Hydration to 45% moisture (2) | 3,540 | 646 | 646 |
| Hydration to 35% moisture, lower end of 2 | 3,540 | 390 | 390 |

Water fed and water evaporated are equal here because splits, dust and powder are all taken at 10% moisture.

## Energy, water and dust

**Product dryer.** The latent heat of water is 2.442 MJ/kg at 25 °C (9). Evaporating 1,015.2 kg takes at least 2,479 MJ (689 kWh) per tonne of powder. With an **ASSUMED** dryer demand of 4.0 MJ per kg evaporated, the fuel is 4.1 GJ/t. At 45% moisture the same figures are 1,577 MJ and 2.6 GJ/t; at 35% they are 953 MJ and 1.6 GJ/t.

**Dehusking heat.** Heating 2,336.5 kg of undehusked splits from 20 to 80 °C, with an **ASSUMED** heat capacity of 1.8 kJ/(kg K), takes 252 MJ. Evaporating the 26.0 kg of water lost there takes 63 MJ. The sum is 316 MJ/t before losses, about 0.6 GJ/t of fuel at an **ASSUMED** 50% efficiency. The steam route needs about 630 kg of absorbed water per tonne to reach 30% moisture (calculated), and the husk cut must then be dried.

**Electricity.** The specific values below come from model inputs and equipment suppliers, not plant measurements. One rule is **ASSUMED** for every section: the value applies to each tonne of moist solids entering it, from the mass balance above. Reference 2 gives kWh/tonne without naming the stream. Reference 3 heads its table per tonne of guar gum, but takes over several values of 2 unchanged.

| Section | Specific value, kWh/t | Solids entering | Inlet, t | kWh per t of powder |
| --- | --- | --- | ---: | ---: |
| Cleaning | 3.01: air conveyor and shaker (2, Table A.4) | Seed | 3.540 | 10.7 |
| Splitting and germ sieve | 11.675: conveyor, hammer mill and sifter (2, Table A.4) | Cleaned seed | 3.399 | 39.7 |
| Dehusking | 3.855: conveyor, hopper, polisher and sifter (2, Table A.4) | Undehusked splits | 2.336 | 9.0 |
| Hydration | 5 (3, Table 6) | Dehusked splits, before water is added | 1.015 | 5.1 |
| Flaking | **OPEN** | Hydrated splits | 2.030 | **OPEN** |
| Grinding | 5: hammer mill (3, Table 6) | Hydrated flakes | 2.030 | 10.2 |
| Dryer | 71.11 (2, Table A.4; 3, Table 6) | Wet ground gum | 2.030 | 144.4 |
| Sieving and conveying | 2.205 (2, Table A.4) | Dried gum, before dust loss | 1.015 | 2.2 |
| Dust filters and fans outside the dryer | **OPEN** | | | **OPEN** |
| **Listed total** | | | | **221, a lower figure** |

The total is summed from unrounded values.

**Limits of the inlet rule.** No listed section departs from it. Three points need care:

- **Hydration.** The added water (1.015 t) is a separate feed and is not counted as solids. Counting it would give 10.2 instead of 5.1 kWh.
- **Machines in one section.** All use the section inlet, although a sieve or conveyor after a mill may handle less. Recycled oversize is not counted, as its rate is unknown.
- **Dust.** The whole 1.5% loss is placed after the dryer, at the product sieve (**ASSUMED**), so the dryer and mill inlets include it.

**Sensitivity of the total**

| Case | Dryer, kWh/t of powder | Listed total, kWh/t of powder |
| --- | ---: | ---: |
| Reference: inlet basis, 55% moisture | 144.4 | 221 |
| Inlet basis, 45% moisture (mill and dryer inlet 1.661 t) | 118.1 | 193 |
| Exception: dryer value read per tonne of powder, as the heading of 3 suggests | 71.1 | 148 |

**Cross-checks**

- Reference 3 adds its steps to 105 kWh per tonne of gum without scaling them to the mass each step handles. It also lists 0.39 and 0.37 as kWh for the conveyor and agitator, where 2 has the same numbers in horsepower. That total is not used.
- On the inlet basis the dryer takes 144 kWh of electricity per tonne of powder, about 21% of the 689 kWh of latent heat. Per tonne of powder (the exception above) it is about 10%. Either way another heat source must supply most of the drying.
- We treat the dryer electricity as fan and drive power (**ASSUMED**). Neither source says what it covers. Reference 2 (p. 20) states only that the dryer uses both electricity and natural gas. If part of it is electric heating, the fuel estimate above is too high by that share.
- Reference 2 (p. 16) reports costs of $0.03 for gas and $0.02 for electricity per kg of gum. With its prices of $0.0051/MJ (Table A.6) and $0.059/kWh (p. 11), that is 5.9 GJ and 340 kWh per tonne (calculated). Rounding of the costs alone allows 4.9–6.9 GJ and 250–420 kWh.
- Our fuel estimate, 4.1 + 0.6 = 4.7 GJ/t, is just below that range. The electricity total of 221 kWh/t is also below its range, by at least 30 kWh/t. The open flaking and dust-filter power could explain this, but no source confirms it.

**Working range: 220–340 kWh/t** for the reference case, until plant data are found. The lower end is the listed total and the upper end the value derived from the costs in 2. The two lower cases, 193 and 148 kWh/t, are sensitivities outside this range. This check is not independent, because the specific values also come from 2.

**Water.** The hydration water is 1.0 m³ per tonne of powder. No liquid effluent is counted, as all water is absorbed and evaporated. Washing the splits would add an effluent (**OPEN**).

**Dust.** The 13.7 kg/t of dry solids is a loss, not an emission to air. The share caught by filters and the emission after them are **OPEN**.

## Co-products and allocation

`docs/system-model.md` (section 2) asks first for subdivision, then a clear physical relationship, then the price-ratio rule.

1. **Subdivide.** Hydration, flaking, grinding, drying and sieving serve only the gum and carry no allocation. Dehusking serves the splits and the husk cut. Only seed, cleaning and splitting are shared by all three products.
2. **Physical relationship.** None is clear. Gum is sold as a thickener and the meals as feed protein, so exergy and energy content do not describe the split.
3. **Price ratio.** Above 5 the rule gives economic allocation, otherwise mass.

| Price basis | Gum | Feed co-product | Ratio (calculated) |
| --- | --- | --- | ---: |
| India, wholesale, April 2026 (10) | 10,600–10,700 INR per 100 kg | Churi: 3,350–3,450 INR per 100 kg | 3.1 |
| US, model inputs (2, p. 11 and 23) | $0.99/kg, five-year average import price | Guar meal: $0.31/kg | 3.2 |

**Proposed: mass allocation at the splits**, as both ratios are below 5. Seed, cleaning and splitting go 30.2% to the splits, 31.3% to the germ cut and 38.5% to the husk cut (dry mass, 29 : 30 : 37). Dehusking goes 43.9% to the splits and 56.1% to the husk cut. Foreign matter gets no share.

This is provisional for three reasons:

- No price for the germ-rich meal (korma) was found with an open, dated source. With a price missing, the build reports the allocation as unresolved.
- The comparison needs the price of splits, where the products separate. Whether the wholesale "guar gum" price refers to splits or powder is not stated in 10.
- Economic allocation would shift the result strongly. With the US prices, gum would carry about 58% of the shared burden (calculated for powder against 2,346 kg of meals). This is the sensitivity case.

Reference 2 credits the meal against soybean meal instead (p. 13). In this library such credits belong only to the substitution variant.

**Names.** The trade sells two meals, churi and korma. The germ cut is taken as korma and the husk cut as churi (**ASSUMED**). Reference 7 is not consistent: its ranges on p. 22 (korma 30–35%, churi 35–40%) fit this reading, while p. 106 gives korma 37% and churi 30%.

## Library fit

A search for guar, galactomannan, locust and carob found the following at the time of writing.

| Place | Result |
| --- | --- |
| `processes/` | No guar process. `copper-sx-ew-1` **uses** guar as a smoothing agent (0.25–0.29 kg in its DESIGN.md reagent table) and lists it as an unlinked gap. That is a possible first consumer |
| `coverage.yaml`, `chemicals/`, `lci/` | No entry. A guar seed supply dataset would be needed upstream |
| `docs/discovery/` | No guar or locust bean brief. The [native starch](725-native-starch-extraction.md) and [plant protein](1668-plant-protein-concentrates.md) briefs also treat seed or grain fractionation |

**Shared with locust bean gum ([#716](https://github.com/ChemE-as-Code/process-library/issues/716)).** Splitting, germ sieving, hydration, flaking, grinding, drying and sieving could use the same unit models. Husk removal differs and needs its own data. That issue is not scoped here.

## Open items

- **Plant data.** Measured electricity, fuel and dust from an operating mill. All energy values above are model or supplier values.
- **Dryer electricity**: whether 71 kWh/t refers to wet feed or powder, and whether it includes any heating.
- **Flaking and fine grinding power**, and its dependence on moisture and particle size.
- **Dehusking route**: dry heated drum or steam conditioning, with its fuel, final moisture and endosperm loss.
- **Assay of the germ and husk cuts**: protein, gum, moisture and price.
- **Dry or wet basis** of the 29 : 30 : 37 : 4 yields, and the place where the 4% leaves.
- **Viscosity target** and test method for the food grade, and its loss on heating.
- **Guar seed supply**: no farming dataset exists in the library.
- **Hazards. Not assessed.** Points to resolve: combustible seed and gum dust in mills, dryer and filters; slippery wet gum; microbial growth in hydrated splits, which 8 warns about (col. 3 l. 1–8); pentachlorophenol in the seed supply.

## Next deliverable

A block flow diagram of the ten steps above, with a component balance on endosperm, hull, germ and water. It should close with an assayed husk cut, compare both dehusking routes and reproduce the 29% splits yield. First agree on the grade, the capacity and mass allocation at the splits. No 3D work is proposed.

## Source register

**Numerical sources**

1. R. G. Morgan, L. R. Norman and R. L. Morgan (Halliburton Energy Services), [US 7,585,819, Methods for producing a guar gum comprising undehusked guar and for using the guar gum in treating a subterranean formation](https://patents.google.com/patent/US7585819B2/en), 2009. Columns 1–8 read in the scan. Its account of conventional milling is used, not the claimed method. Reuse: see the patent note.
2. H. Summers, [Evaluating the sustainability of agricultural systems using life cycle assessment and techno-economic analysis](https://api.mountainscholar.org/server/api/core/bitstreams/0c77422e-3c9f-48d0-b6e8-5148a830978d/content), PhD dissertation, Colorado State University, 2021. Chapter 2 and Appendix A; printed page numbers. All rights reserved: single facts cited, nothing copied. Its ecoinvent-based results are not used.
3. M. A. Kumar, A. A. B. Moghal, K. V. Vydehi and A. Almajed, [Embodied energy in the production of guar and xanthan biopolymers](https://www.mdpi.com/2075-5309/13/9/2304), *Buildings* 13 (2023) 2304. Table 6, which credits equipment suppliers. CC BY 4.0.
4. JECFA, [Guar gum](https://www.fao.org/fileadmin/user_upload/jecfa_additives/docs/monograph5/additive-218-m5.pdf), FAO JECFA Monographs 5, 2008. FAO terms were not checked: limits cited as facts.
5. EFSA ANS Panel, [Re-evaluation of guar gum (E 412) as a food additive](https://doi.org/10.2903/j.efsa.2017.4669), *EFSA Journal* 15 (2017) 4669. Table 1 (limits of Regulation (EU) No 231/2012) and sections 3.1.2 and 3.1.3. CC BY-ND 4.0: facts only. The regulation itself and later amendments were not checked.
6. G. E. El-Daw, [A study of guar seed and guar gum properties](https://www.osti.gov/etdeweb/servlets/purl/20082078), MSc thesis, University of Khartoum, 1998. Tables 2 and 3 and pages 54 and 56 (printed numbers), read from a scan. No licence stated: facts only.
7. APEDA, [Agri Exchange ready reckoner: guar gum](https://apeda.gov.in/sites/default/files/2024-04/Guargum_final_Profile.pdf), Government of India, April 2011. Printed page numbers. Reuse terms not checked: facts only.
8. M. W. Rutenberg and T. R. Molnar (National Starch and Chemical), [US 4,269,975, Preparation of guar gum](https://patents.google.com/patent/US4269975A/en), 1981. Columns 1–6 read in the scan, the rest of Example II in the web text. Reuse: see the patent note.
9. [CoolProp](https://github.com/CoolProp/CoolProp), water, enthalpy of vaporisation at 298.15 K. MIT licence.
10. Commodity Board, [Guar seed slides as crude corrects while feed by-product tightens](https://commodity-board.com/guar-seed-slides-as-crude-corrects-while-feed-by-product-tightens), 13 April 2026. Trade news, not an official price series. All rights reserved is assumed: two price ranges cited as facts.

Patent note: the [USPTO terms of use](https://www.uspto.gov/terms-use-uspto-websites) state that the text of a US patent is typically not subject to copyright restrictions, except where it carries a notice under 37 CFR 1.71(d). No such notice was seen in the parts read. Google Patents lists 1 as lapsed for unpaid fees; 8 is past its term by its date. Neither is a legal opinion.

**Scope pointers, not used for values**

11. [Kirk-Othmer chapter](https://doi.org/10.1002/0471238961.0721131902010918.a01.pub2) and [Polysaccharides, Ullmann's Encyclopedia of Industrial Chemistry](https://doi.org/10.1002/14356007.a21_a25.pub2), both listed in #714. All rights reserved; not accessed for this brief.
