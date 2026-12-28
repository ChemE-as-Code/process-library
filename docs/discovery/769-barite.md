# Barite concentrate, drilling-fluid grade

Sourcing brief for [#769](https://github.com/ChemE-as-Code/process-library/issues/769), under #174. Priority P2. No process ID is reserved, no folder or dataset is created, and calculation maturity and review are **not assessed**. Sources read on 2026-12-28.

**Proposed decision:** model one chain, from hard-rock barite ore by crushing, jigging, dewatering and dry grinding to a ground drilling-fluid grade. Saleable barite concentrate is the first boundary. Barium salts and barium metal stay outside.

Three findings matter most:

- **The library's ore ratio holds up.** Jigging at average hard-rock grade and recovery needs 1.89 t of dry ore per tonne of concentrate at 92 % BaSO₄ (calculated from [S1, p. 17] and [S4, p. 2]). The open library entry assumes 1.8.
- **The library's electricity may be about twice too high.** The US barite industry bought about 52 kWh per tonne of prepared barite in 1982 (calculated from [S2, pp. 14D-7 and 14D-11]), against an assumed 120. Its own generation is withheld, so this does not settle the value.
- **Jigging loses a quarter of the barite.** In this balance the tailings hold about 35 % BaSO₄. They are the main lever for a better process.

**Status words:** *calculated* shows its inputs, **ASSUMED** is our estimate, **OPEN** means no usable source was read.

## Product

The reference product is ground barite of the 4.2 density grade, sold dry in bulk.

| Property | Value | Status |
|---|---|---|
| Density | At least 4.2 g/cm³ | S3 (2012, p. 9.2), as specific gravity |
| Coarse limit | At least 97 % by mass passes 75 µm | S3 (2012 and 2019, p. 9.2) |
| Fines limit | At most 30 % by mass below 6 µm | S3 (2012 and 2019, p. 9.2) |
| Water-soluble alkaline earth metals | At most 250 mg/kg | S3 (2012 and 2019, p. 9.2) |
| BaSO₄ | 92 % of dry solids | Minimum used as a target in S4 (p. 2). S5 (p. D2) gives about 90 %. |
| Cadmium and mercury | Below 3 and 1 ppm | S3 (2012, p. 9.2), for barite in drilling waste discharged offshore in the US. Not a general product limit. |
| Moisture | 1 % of the sold mass | ASSUMED |

The density and size limits are those of the American Petroleum Institute standard as the US Geological Survey (USGS) reports them. The standard itself was not read; its current edition is **OPEN**.

**BaSO₄ content and density agree.** Barite at 4.5 [S6, p. 1] mixed with quartz at 2.65 (ASSUMED) gives 4.21 at 90 % BaSO₄ and 4.26 at 92 % (calculated). A heavier gangue such as siderite would allow a lower BaSO₄ content.

A second grade at 4.1 has existed since 2010 [S3, 2012, p. 9.2], and most Nevada production met that grade when S5 was written (p. D2). It is a later variant.

## Boundary and basis

- **Ore:** bedded or vein barite in hard rock with quartz or chert, at 65 % BaSO₄. This is the average that S1 (p. 17) gives for jigging at hard-rock deposits.
- **Inside:** crushing, screening, jigging, optional tables for the fines, dewatering, any drying, dry grinding with air classification, dust filters, silo, the water circuit, and tailings placement.
- **Recorded separately:** mining, haulage and waste rock.
- **Outside:** exploration, mine closure, bagging, transport to the user, and all barium chemicals.
- **Capacity:** 100 000 t/a of sold product over 7500 h/a, or 13.3 t/h (ASSUMED). Four Nevada grinding plants had 135 000 to 200 000 t/a each in the 1980s [S1, p. 15].
- **Geography:** Nevada, because it has the best open data. World production is led by India and China [S7, second page]; US mines are all in Nevada [S7, first page].

Barite is sold at two gates: as crude lump concentrate and as ground powder. The model should report both, because much of the world trade is in crude concentrate that is ground near the user [S3, 2022, pp. 9.1-9.2; S7, first page].

## Route choice

S1 (p. 17, Table 9) evaluated 60 deposits where barite is the main product:

| Method | Plants | Feed, % BaSO₄ | BaSO₄ recovery, % | Ore per product at 92 % BaSO₄, t/t | Ore per product from S1 tonnages, t/t | Product grade implied by the tonnages, % BaSO₄ |
|---|---:|---:|---:|---:|---:|---:|
| Run-of-mine, hand sorting, crushing | 19 | 78.7 | 96.6 | **1.21** | 1.18 | 90.0 |
| Jigs and other gravity methods | 26 | 31.2 | 65.5 | **4.50** | 3.82 | 78.1 |
| Flotation | 15 | 49.2 | 81.1 | **2.31** | 2.22 | 88.6 |

The last three columns are calculated:

- **At 92 % BaSO₄**, the product grade of this brief: 0.92 / (feed grade × recovery). Use this column to compare the routes with the mass balance below.
- **From S1 tonnages:** annual ore feed divided by total product, in thousand tonnes: 2120 / 1791, 9872 / 2582 and 3986 / 1795. S1 does not state a product grade in this table.
- **Implied grade:** ore feed × feed grade × recovery / product. For jigs it is well below drilling grade. S1 does not explain this. Averages weighted in different ways may be the cause, so the jig tonnage ratio should not be read as a ratio for drilling-grade product.

The jig row is pulled down by Missouri clay deposits with only 6 to 8 % BaSO₄. For hard rock the same page gives about 65 % feed grade and 75 % recovery. These are engineering estimates for deposits, not measured plant balances.

| | Gravity (jigs, tables) | Flotation |
|---|---|---|
| Fits | Coarse, liberated ore, usually above 70 % BaSO₄ and sometimes down to 60 %. Jigs take about 0.7 mm up to 10 to 20 mm, tables or spirals 0.1 to 0.7 mm [S1, p. 17]. | Barite too finely intergrown for gravity, and old tailings [S1, p. 17] |
| Recovery | Lower; fines are lost | Higher |
| Reagents | None [S8, p. 2-7] | Collector, dispersant or depressant, pH control |
| Drying | Need depends on the mill | Needed after filtration, hot enough to destroy reagents that would disturb drilling mud [S9, pp. 48, 137-138] |
| Operating cost of concentrate, 1984 | 11.04 USD/t, all ores [S1, p. 17, Table 9] | 13.06 USD/t [S1, p. 17, Table 9] |

**Selected: jigging.** It is the most common method in S1, needs no reagents, and leaves no organic residue on a product used in drilling mud. S5 (p. D2) describes crushing, sizing and jigging as enough for the high-grade Nevada deposits. The feed grade of 65 % is below the usual 70 %, so the ore must be shown to liberate at jig size.

**Flotation is the named variant**, for fine-grained ore or to treat the jig tailings.

## Process chain

| Step | Base case | Evidence |
|---|---|---|
| 1. Crushing and screening | To about 10 to 20 mm | S1, p. 17, jig feed size |
| 2. Jigging | Water and gravity only; concentrate to a bin | S8, §2.2.5.2, p. 2-7 |
| 3. Fines recovery | Tables or spirals, 0.1 to 0.7 mm; not credited in the balance | S1, p. 17 |
| 4. Water circuit | Ponds or a thickener, water returned | S8, pp. 2-13 to 2-14 |
| 5. Dewatering | Drained stockpile | ASSUMED |
| 6. Drying | Hot air in the mill, if needed | ASSUMED |
| 7. Dry grinding and air classification | Closed circuit with fabric filter | S9, p. 135 |

At the Rossi mine in Nevada the jig plant and the grinding mill are separate sites [S8, p. 2-7]. The model may place them together, but should keep the crude concentrate as a visible stream.

## Mass balance

**Basis: 1000 kg of dry concentrate at 92 % BaSO₄.** Feed grade (65 %) and recovery (75 %) come from S1, p. 17. The product grade comes from S4, p. 2.

Dry ore = 0.92 × 1000 / (0.65 × 0.75) = 1887.18 kg.

| Dry solids, kg | Total | BaSO₄ | Gangue |
|---|---:|---:|---:|
| **In:** ore | 1887.18 | 1226.67 | 660.51 |
| **Out:** concentrate | 1000.00 | 920.00 | 80.00 |
| **Out:** tailings | 887.18 | 306.67 | 580.51 |
| **In minus out** | 0.00 | 0.00 | 0.00 |

Tailings are found by difference, so the closure proves only the arithmetic. They contain 34.6 % BaSO₄. Grinding losses are taken as zero (ASSUMED); filter dust returns to the product. At 1 % moisture, a sold tonne holds 990 kg of dry solids and needs 1868 kg of dry ore.

**Sensitivity.** Each case changes only what is named; the rest stays at the base values, including 92 % BaSO₄ in the product.

| Case | Status of the changed input | Ore, kg | Tailings, % BaSO₄ |
|---|---|---:|---:|
| Base case | S1, p. 17; S4, p. 2 | 1887 | 34.6 |
| Recovery 65 % | ASSUMED, 10 points below base | 2178 | 42.1 |
| Recovery 85 % | ASSUMED, 10 points above base | 1665 | 24.4 |
| Feed 60 % BaSO₄ | ASSUMED, 5 points below base | 2044 | 29.4 |
| Feed 70 % BaSO₄ | ASSUMED, 5 points above base | 1752 | 40.8 |
| Product 90 % BaSO₄ | S5, p. D2 | 1846 | 35.5 |
| Flotation, 49.2 % feed and 81.1 % recovery | S1, p. 17, Table 9 | 2306 | 16.4 |

Ore and tailings values are calculated. The ASSUMED steps are round numbers chosen to show the effect. They are not measured ranges.

**Checks against plants:**

- **US washing and jigging plants, 1970s** [S9, p. 137]. Nine plants fall into two groups. Four recovered 54 to 63 % of the feed as product and one 77 %, or about 1.3 to 1.9 t of feed per tonne. Four others recovered 3.3 to 5.7 %, or about 18 to 30 t/t. We read this column as product mass per feed mass, because the same page gives wastes of 230 to 970 kg per tonne of feed, which match. The base case has a mass yield of 53 %, just below the first group.
- **US industry, 1982** [S2, p. 14D-11]. Crude barite mined, less crude shipped, was 1.32 t per tonne of prepared barite (calculated). Stock changes are ignored, and high-grade ore that needs no jigging is included.
- **Barite in tailings.** Two waste samples from a mill at Battle Mountain, Nevada, held 69.8 and 56.4 % BaSO₄ [S4, p. 5], and jig tailings from the Komsheche mine in Iran 64.8 % [S11, p. 12, Table 1]. Real tailings can therefore be richer than in this balance.

**Waste rock** is outside the balance. S1 (p. 17) gives 4 to 5 t per tonne of ore at US hard-rock pits and 2 to 3 at others. At the base ore rate the US range is about 7.5 to 9.4 t per tonne of concentrate (calculated).

## Energy

| Use | Value per tonne | Status |
|---|---|---|
| Purchased electricity, whole US barite industry, 1982 | 52 kWh | Calculated from S2, pp. 14D-7 and 14D-11 |
| Net grinding work, mill only | About 16 kWh | Calculated below |
| Crushing, jigging and pumping | | **OPEN** |
| Classifier, fans and conveying | | **OPEN** |
| Drying fuel | About 200 MJ | Calculated below, all inputs ASSUMED |
| Mine diesel | | **OPEN** |

**Industry electricity.** Barite establishments bought 67.6 million kWh [S2, p. 14D-7]. Prepared barite was 1422.2 thousand short tons, or 1290 thousand tonnes [S2, p. 14D-11]. Four limits apply:

- Electricity the sites generated themselves is withheld, so 52 kWh/t can be too low.
- The purchases also cover mining and crude barite sold unprepared, which makes the figure too high for the plant alone.
- Prepared barite includes material that was only crushed, or that was made in other mineral industries.
- Grinders without a mine are counted in another industry [S12, p. 1].

**Grinding.** Bond's equation with a work index of 8.72 kWh/t, measured on Komsheche jig tailings [S11, p. 13], gives 12.1 kWh/t from 10 mm to an 80 % passing size of 45 µm. A factor of 1.3 for dry grinding makes it 15.8 kWh/t. Both sizes and the factor are ASSUMED. The result excludes the classifier, fans and motor losses, and the work index is from another ore.

**Drying.** No plant figure was found. For 1000 kg sold at 1 % moisture and a drained cake at 5 %, 42.1 kg of water evaporates. At 2.44 MJ/kg this takes 103 MJ, and heating 990 kg of solids by 75 K at 0.5 kJ/(kg K) takes 37 MJ. At 70 % efficiency the fuel is 200 MJ, or 56 kWh. A cake at 8 % needs 318 MJ. The moistures, evaporation heat, heat capacity, temperature rise and efficiency are all ASSUMED. Flotation cake would be wetter, and heating to destroy reagents comes on top.

**Fuel statistics do not close the gap.** The 1982 census lists 45.5 thousand barrels of fuel oil and diesel [S2, p. 14D-13], about 5.6 L per tonne of prepared barite (calculated). Natural gas is withheld, and dryers and vehicles are not separated.

**Rossi mine.** The expansion was estimated to use 2 000 000 kWh/a [S8, p. ES-8]. It cannot be turned into a value per tonne, because the ore tonnage is confidential (p. 2-31).

## Water and reagents

| Item | Value | Source and limits |
|---|---|---|
| Process water, plants with 54 to 63 % yield | 62.6 to 140 m³/t product | S9, p. 137. Water used, mostly recycled; not make-up. |
| Process water, plant with 77 % yield | 7.2 m³/t product | S9, p. 137. Only 30 to 40 % of the ore was jigged. |
| Jig plant circulation, Rossi | Up to 3500 US gal/min, about 795 m³/h | S8, p. 2-13. No tonnage, so no value per tonne. |
| Jig plant water demand with the planned recycling system, Rossi | 39.5 US gal/min, about 9 m³/h | S8, pp. 2-13 to 2-14. Approved but not yet installed. |
| Make-up water per tonne | | **OPEN** |
| Reagents, base case | None in jigging. A flocculant for the fines is optional [S8, p. 2-13]; its dose is **OPEN**. | |

**Flotation variant, laboratory results only.** S4 (p. 5) floated the coarser Battle Mountain waste with 0.65 lb of sodium silicate and 1.35 lb of sodium cetyl-stearyl sulfate per short ton of feed, about 0.33 and 0.68 kg/t (converted). It recovered 96 % of the barite at 96.9 % BaSO₄ after three cleaning stages (p. 7, Table 6). The finer sample needed more than three times the collector and gave about 86 % (p. 5). Removing the reagents from the concentrate was not studied (p. 1). These doses come from fine waste, not from ground ore, and are not plant consumption.

## Tailings, water discharge and dust

- **Tailings.** Coarse jig tailings at Rossi become road base or go to the waste-rock area. Fines settle in ponds, are dug out and are used in reclamation [S8, pp. 2-7, 2-13].
- **Leaching.** In tests on Rossi jig tailings, average arsenic (0.012 mg/L) and manganese (0.12 mg/L) were slightly above the Nevada reference values of 0.01 and 0.1 mg/L. Ore and jig products were not predicted to form acid [S8, p. 3.4-31]. This is one site; soluble barium and heavy metals must be measured for each ore.
- **Acid tests can mislead.** Sulfate in barite can be counted as sulfide sulfur in standard acid-base tests [S8, pp. 3.4-30 to 3.4-31].
- **Discharge.** US rules allow no discharge of process waste water from dry barite processing [S13, § 436.102]. Limits for wet and flotation plants at a given site are **OPEN**.
- **Dust from the dry section.** US emission factors behind fabric filters are 0.0202 kg/t for dry grinding, 0.0112 for classifying, 0.0134 for flash drying and 0.0055 for product storage, as total particulate per tonne handled [S10, p. 11.19.2-15, Table 11.19.2-3]. One pass through each adds up to 0.050 kg/t (calculated). The chapter names barite as a pulverised mineral, but the factors are not specific to it and are rated C to E. Pit, crusher and haul-road dust is extra.
- **Workplace.** US limits for barium sulfate are 15 mg/m³ total and 5 mg/m³ respirable dust [S14, Table Z-1]. Quartz in the gangue has its own limit of 50 µg/m³ as respirable crystalline silica [S15, paragraph (c)]. Mines fall under separate mine-safety rules, which were not read. Health hazards are **not assessed** here.

## Library fit

Barite has no process folder. It has one background activity, `barite-mined-ground` in `lci/open/inorganics-gases-fertilisers.yaml`, a Tier 0 screening estimate. This brief does not edit it.

| Assumption in the entry | What the evidence says |
|---|---|
| 1.8 kg of ore per kg | **Supported** for jigged hard-rock ore: 1.89 here, 1.3 to 1.9 at five US plants [S9, p. 137]. It does not fit low-grade ore (18 to 30 at four plants, S9) or direct-shipping ore (1.21 at 92 % BaSO₄, S1). |
| "About 55 % recovery" in its notes | **Needs clearer wording.** 1/1.8 is the mass yield. With 65 % feed and 92 % product it means a BaSO₄ recovery of about 79 % (calculated). |
| 0.12 kWh per kg | **Probably high, not refuted.** Purchased electricity points to about 0.05. Withheld own generation and the missing split leave it open. |
| Crushed limestone as the ore proxy | **Open.** It does not represent 4 to 5 t of waste rock per tonne of ore [S1, p. 17]. |
| No drying heat | **Open.** About 0.06 kWh/kg if a 5 % cake is dried (ASSUMED inputs). |
| Tailings not counted | **Gap.** About 0.89 kg per kg of dry concentrate. |

**Neighbours:**

- [Barium titanate and capacitors](1556-barium-titanate-mlcc.md) buys high-purity barium carbonate and names #769 as its supply. This brief does **not** provide it: carbonate needs its own route.
- [Talc](1702-talc.md) and `quartz-sand-1` share drying, dry grinding, classification or dust capture.
- [Sodium sulfate and sodium sulfide](1364-sodium-sulfate-sodium-sulfide.md) is relevant if a soda-ash route to barium carbonate is studied.

## Downstream branches, not balanced

Each needs its own open route evidence, yields and energy. The outline below follows the reading note on the encyclopedia chapter in #769; the chapter was not read here.

| Branch | Route to verify | Main question |
|---|---|---|
| Barium sulfide | Reduction of barite with coke in a kiln, then hot leaching | How much barium do silica and iron in the concentrate lock up? |
| Barium carbonate | Precipitation from sulfide liquor with carbon dioxide or soda ash | Where does the sulfur go: hydrogen sulfide or sodium sulfide? |
| Barium chloride | Sulfide liquor with hydrochloric acid, then crystallisation | Hydrogen sulfide handling |
| Barium metal | Barium oxide reduced with aluminium under vacuum | Small batch process, lowest priority |

The drilling grade is not automatically a feed for these. S6 (p. 1) lists at least 94 % BaSO₄ for chemical use, with limits on iron oxide and strontium sulfate, and a much coarser size. A chemical-grade concentrate should leave the plant before fine grinding.

## Open items

1. **Electricity by section.** One plant with crushing, jigging and grinding metered separately, plus tonnage.
2. **A measured plant balance.** Grade and recovery here are averages over deposits, evaluated in the 1980s.
3. **Liberation and size.** Jig recovery by size class for ore at about 65 % BaSO₄.
4. **Moisture and drying.** Moisture of drained jig concentrate, and whether the mill needs added heat.
5. **Make-up water and flocculant** per tonne.
6. **Mine diesel and waste rock** for the chosen deposit.
7. **Impurities.** Cadmium, mercury, lead, soluble salts and quartz in ore, product and tailings.
8. **Current product standard.** Edition and limits, checked by someone with access.
9. **Geography.** India and China lead production, but the evidence here is mostly from the US and 40 to 50 years old.

## Next deliverable

**A one-page block flow diagram with a stream register** for the jig route at 100 000 t/a. It should show ore, crude concentrate, ground product, coarse tailings, fines, water and dust, and carry the status of each number. Review the 65 % feed grade, the 75 % recovery and the two product gates first. A Tier 1 inventory should wait until item 1 is answered.

## Sources

Facts are restated in our own words. No table, figure or passage is reproduced.

| No. | Source | Read | Reuse and limits |
|---|---|---|---|
| S1 | US Bureau of Mines (1986), [Barite Availability, Market Economy Countries, IC 9115](https://archive.org/details/bariteavailabili00coff) | pp. 14-17, Table 9 checked on the page image | US Government work. Evaluated deposits, 1984 costs. |
| S2 | US Census Bureau, [1982 Census of Mineral Industries, Chemical and Fertilizer Mineral Mining](https://archive.org/details/1982censusofmi8214214un) | Tables 3a, 6 and 7b (pp. 14D-7, 14D-11, 14D-13 to 14D-14), checked on page images | US Government work. Some values withheld. |
| S3 | USGS, Minerals Yearbook, Barite: [2012](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/barite/myb1-2012-barit.pdf), [2019](https://pubs.usgs.gov/myb/vol1/2019/myb1-2019-barite.pdf) and [2022](https://pubs.usgs.gov/myb/vol1/2022/myb1-2022-barite.pdf) | p. 9.2 of 2012 and 2019 (specification); pp. 9.1-9.2 of 2022 (grinding and trade) | US Government work. Reports the API limits second-hand. |
| S4 | Lamont and Sullivan (1982), [Recovery of High-Grade Barite From Waste Pond Materials, Bureau of Mines RI 8673](https://archive.org/details/micro_IA41152606_0240) | pp. 1-7; Nevada samples on pp. 5-7, Tables 5 and 6 | US Government work. **Laboratory flotation of pond waste.** |
| S5 | USGS (2017), [Professional Paper 1802, chapter D, Barite](https://pubs.usgs.gov/pp/1802/d/pp1802d.pdf) | p. D2 | US Government work |
| S6 | Harris (1988), [Barite Flotation, El Cuervo Butte, New Mexico Bureau of Mines OFR 336](https://geoinfo.nmt.edu/publications/openfile/downloads/300-399/336/ofr_336.pdf) | pp. 1-10 | State report, no open licence found: single facts only. Its **laboratory** tests are not used, since the author reports poor metallurgical balances (pp. 6, 9). |
| S7 | USGS (February 2026), [Mineral Commodity Summaries, Barite](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-barite.pdf) | Both pages | US Government work. 2025 values are estimates. |
| S8 | US Bureau of Land Management (2018), [Rossi Mine Expansion Project, draft environmental impact statement](https://archive.org/details/rossimineexpansi01unse) | pp. ES-8, 2-7 to 2-14, 2-31, 3.4-30 to 3.4-31, as scanned text | US Government document with contractor input. Operating mine and jig plant. |
| S9 | US EPA (1979), [Development Document, Mineral Mining and Processing](https://19january2021snapshot.epa.gov/sites/static/files/2015-09/documents/mineral-mining_dd_1979.pdf) | pp. 45-48, 135-139, 272-275, 350-353; water table checked on the page image | US Government work. Anonymous plants, 1970s. |
| S10 | US EPA, [AP-42 §11.19.2, Crushed Stone and Pulverized Mineral Processing](https://www.epa.gov/sites/default/files/2020-10/documents/c11s1902.pdf) | p. 11.19.2-1 (barite named), p. 11.19.2-15 (Table 11.19.2-3) | US Government work |
| S11 | Faramarz et al. (2024), [lead and barite from Komsheche jig tailings](https://doi.org/10.17794/rgn.2024.1.2) | Whole paper; values from p. 12 (Table 1) and p. 13 (work index) | CC BY according to OpenAlex. **Laboratory study.** |
| S12 | US Census Bureau (1979), [1977 Census of Mineral Industries, Barite, preliminary](https://archive.org/details/1977censusofmine141un) | p. 1, industry definition | US Government work. No quantity used. |
| S13 | [40 CFR 436, Subpart J](https://www.ecfr.gov/current/title-40/chapter-I/subchapter-N/part-436/subpart-J) | §§ 436.100 to 436.102 | US Government work |
| S14 | [29 CFR 1910.1000](https://www.ecfr.gov/current/title-29/section-1910.1000) | Table Z-1, barium sulfate | US Government work |
| S15 | [29 CFR 1910.1053](https://www.ecfr.gov/current/title-29/section-1910.1053) | Paragraph (c) | US Government work |

**Pointers, no value used:**

- *Barium and Barium Compounds*, Ullmann's Encyclopedia, [DOI 10.1002/14356007.a03_325.pub2](https://doi.org/10.1002/14356007.a03_325.pub2). Not read here; reading note in #769.
- Bureau of Mines RI 8668 on ultrafine barite from mill wastes, [CDC Stacks 237891](https://stacks.cdc.gov/view/cdc/237891). The server refused access.
- *Techno-Economic Analysis of Low-Grade Barite Beneficiation Using Aspen Simulation* (2026), [DOI 10.1002/eng2.70929](https://doi.org/10.1002/eng2.70929). The full text did not load. Read this first for item 1.
- *Production of Barium Sulfide from Low-Grade Barite Ores* (2025), [DOI 10.3390/min15060646](https://doi.org/10.3390/min15060646). Not read; a start for the sulfide branch.
