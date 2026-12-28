# Mica: dry-ground muscovite from weathered pegmatite

**Reference case proposed for [#756](https://github.com/ChemE-as-Code/process-library/issues/756)**: 1 t of dry-ground muscovite, 100-mesh joint-compound grade, from weathered pegmatite ore with 16.5% mica. The route is wet grinding, spirals and flotation, then drying and jet milling. Sheet mica is a separate product and is not modelled. The parent tracker is #174.

This is an unreviewed brief. No process ID is reserved, and tier, maturity and review status are not assessed. Numbers in parentheses such as (1) point to the [source register](#source-register). Every value without a source is **ASSUMED**, *calculated* here, or **OPEN**. Moistures are mass fractions on the wet basis; the sources do not name their basis, so this is **ASSUMED**.

**Main results:**

- **Ore demand is about 6.8 t per tonne of product**, dry basis. It rests on a pilot-plant balance and one industry figure for the grinding yield.
- **About 5.8 t of solid waste** leaves per tonne of product. Seven US plants reported 0.6–14.4 t (2, p. 134).
- **Drying and heated milling need up to about 1.65 GJ of gas per tonne**, from the burner ratings of an operating plant (3).
- **Jet-mill electricity is OPEN.** No open value for mica was found. It is probably the largest missing number.

## Sheet mica and ground mica

| | Sheet mica | Ground mica |
| --- | --- | --- |
| Feed | Large crystals ("books") found irregularly in pegmatite (2, p. 45) | Scrap and flake: small flakes from pegmatite, schist, kaolin or feldspar operations (2, p. 45; 4) |
| Processing | Careful small-scale mining that avoids breaking the crystals (2, p. 45), then hand dressing and splitting (scope notes in #756) | Mechanical concentration, drying, grinding, sizing |
| World mine output, 2025 estimate | Not available; India 1,000 t (4) | 350,000 t (4) |
| US unit value, 2025 estimate | Splittings 1,800 USD/t (4) | Dry-ground 320 USD/t, wet-ground 350 USD/t (4) |
| Yield basis | Usable sheet per tonne of rock or of crude mica: **OPEN** | Mica recovered per tonne of mica in the ore, then ground product per tonne of concentrate |
| Decision | Variant, not modelled | **Selected** |

Sheet mica is left out because its yield depends on crystal size and hand sorting, not on a unit operation that can be balanced. Its offcuts are one possible feed for grinding, so the two products must not share a yield.

## Boundary

| Item | Basis | Status |
| --- | --- | --- |
| Functional unit | 1,000 kg of ground mica at the plant gate, moisture near 0% | Choice; the mills dry the product to "close to" zero (3, review section 2) |
| Grade | Dry-ground, 100 mesh (about 150 µm), for joint compound | A listed trade grade (1, Table 16). The buyer's limit for oversize is **OPEN** |
| Mica content | 98.6%, as in the concentrate | **ASSUMED** unchanged by grinding |
| Ore | Weathered pegmatite, 16.5% muscovite; the rest mainly quartz, with kaolin and minor iron minerals | Pilot feed (1, Tables 1 and 6). It is close to the Alabama ore (16.4%), but the bulletin does not name the deposit used in Table 6 |
| Capacity | 4.5 t/h of product | 5 short tons/h, combined limit of three jet mills at Spruce Pine (3, permit section 1) |

**Inside:** ore at the plant, concentration, dewatering, drying, grinding, sizing, dust collection and bagging. **Outside:** mining, stripping, tailings pond construction, reclamation, and recovery of clay, feldspar or sand from the tailings.

**The reference case joins two sources.** The concentrator follows a US Bureau of Mines pilot plant fed with about 300 lb (136 kg) of ore per hour (1). The finishing section follows The Quartz Corp's KT Mica plant in Spruce Pine, North Carolina (3). That plant buys wet mica, mainly from a neighbouring feldspar plant, and does not run this concentrator.

## Routes

**Concentration.** Continuous pilot results from the Bureau of Mines (1). The last column is *calculated* with the grinding yield used below.

| Feed and method | Mica in ore, % | Concentrate, % of ore | Mica in concentrate, % | Mica recovery, % | Ore, t per t product |
| --- | ---: | ---: | ---: | ---: | ---: |
| **Pegmatite, spirals and alkaline flotation (Table 6)** | **16.5** | **15.4** | **98.6** | **91.9** | **6.8** |
| Pegmatite, acid flotation (Table 4) | 16.6 | 13.1 | 98.1 | 77.5 | 8.0 |
| Pegmatite, spirals and both methods (Table 8) | 16.4 | 14.5 | 98.6 | 87.0 | 7.2 |
| Graphitic mica schist, acid flotation (Table 10) | 33.6 | 28.3 | 98.7 | 83.1 | 3.7 |
| California mica schist, alkaline flotation (Table 12) | 44.1 | 32.3 | 95.6 | 70.1 | 3.2 |

- **Alkaline flotation is selected** for its higher recovery. It tolerates slimes, so less fine mica is lost in desliming (1, Table 3).
- **A washer plant with rolls and trommels** is the simplest alternative. It can lose 50% of the mica in the screen undersize (1, part 2, "Rolls and Trommels").
- **By-product mica from feldspar** comes from the first of three flotation steps (2, Figure 43, p. 195). Four of five US feldspar flotation plants made it (2, p. 194). No mica yield per tonne of feldspar ore was found, so this feed is a variant with **OPEN** yield and allocation.
- **Industrial use:** the bulletin states that both flotation methods were in commercial use (1, part 1, "Summary"). In the EPA survey, five of seven wet plants combined spirals with flotation and two used spirals only (2, p. 132).

**Grinding.**

| Method | Industrial evidence | Decision |
| --- | --- | --- |
| **Dry, jet mill with air classifier** | KT Mica: three mills with a gas-fired air preheater, supplying joint compound (3) | **Selected**; the best-documented plant |
| Dry, hammer mill with air separator | Widely used (1, part 2, "Dry Grinding"; 2, p. 45) | Alternative with the same feed and yield basis; power **OPEN** |
| Wet, chaser mill with wooden rollers | Batches of 6–8 h (1, part 2, "Wet Grinding"); three US plants (2, p. 130) | Variant for paint and rubber grades; keeps the sheen of the flakes |
| Micronised | Jet mills with steam or air, to 5–20 µm (2, p. 45) | Finer variant of the selected mill |

Dry grinding made 87% of US ground mica in 1969 (1, part 2, "Production"). No newer split was found.

## Unit steps and what sets their yield

1. **Wet grinding** in a rod mill with sodium hydroxide. Quartz breaks and mica stays flaky, so a 20-mesh trommel takes off nearly pure coarse mica: 16.8% of the mica at 99.5% grade (1, Table 6).
2. **Spirals.** They reject 54.5% of the ore weight and lose 3.0% of the mica. The flake shape drives the separation.
3. **Desliming** in a bowl-rake classifier. This is the largest single loss, 4.0% of the mica, as fine flakes that leave with the clay.
4. **Conditioning and flotation** with one rougher and three cleaner stages (1). The selected pilot test ran at pH 9.1–9.2 with a fatty acid to amine ratio of 1.67 to 1 (*calculated* from 1, Table 7). This is below the 2–3 to 1 that the bulletin recommends; see [collector ratio](#collector-ratio).
5. **Dewatering** by centrifuge (2, p. 132) to 25% moisture, the level at which KT Mica receives its feed (3).
6. **Rotary drying** to 8% moisture (3), with a bag filter that returns the dust.
7. **Jet milling and air classification.** Oversize returns to the mills. The yield depends on how much grit is rejected.
8. **Storage and bagging**, with bag filters.

## Balance per tonne of product

*Calculated* from these inputs:

| Input | Value | Source or status |
| --- | --- | --- |
| Grinding yield, product per dry concentrate | 95.5% | Middle of 95–96% for dry grinding of beneficiated scrap (2, p. 45). Use for flotation concentrate in jet mills is **ASSUMED** |
| Concentrate | 15.4% of ore at 98.6% mica | (1, Table 6) |
| Spiral tailing | 54.5% of ore at 0.9% mica | (1, Table 6) |
| Flotation tailing | 16.6% of ore at 1.1% mica | (1, Table 6) |
| Classifier overflow | 13.5% of ore at 4.9% mica | (1, Table 6) |

Dry concentrate is 1,000 / 0.955 = 1,047.1 kg. Dry ore is 1,047.1 / 0.154 = 6,799.5 kg.

| Dry solids, kg | In | Out | Mica in | Mica out |
| --- | ---: | ---: | ---: | ---: |
| Pegmatite ore | 6,799.5 | | 1,121.9 | |
| Ground mica | | 1,000.0 | | 986.0 |
| Rejects and losses in grinding | | 47.1 | | 46.5 |
| Spiral tailing | | 3,705.7 | | 33.4 |
| Flotation tailing | | 1,128.7 | | 12.4 |
| Classifier overflow, clay and slimes | | 917.9 | | 45.0 |
| **Total** | **6,799.5** | **6,799.5** | **1,121.9** | **1,123.2** |

- **Solids close by construction**, because the weights in Table 6 add up to 100.0%. This does not test the inputs.
- Totals use unrounded rows, so adding the rounded rows can differ by 0.1 kg.
- **Mica has a residual of −1.3 kg** (in minus out), or −0.1%. It comes from rounding in the published assays and is left open.
- Mica recovery from ore to product is 986.0 / 1,121.9 = **87.9%**.
- The grinding loss is counted at the concentrate grade, **ASSUMED**. EPA describes screen wastes of quartz and schist pebbles (2, p. 130). The product would then be slightly purer than 98.6%.

**Check against plants.** This balance gives 5.80 t of solid waste per tonne. EPA's plants reported 0.6, 2.6, 2.9, 4.0, 4.7, 6.3 and 14.4 t (2, p. 134). Three of these, at 0.6, 2.6 and 2.9 t, also recover clay or feldspar (2, p. 132). EPA's cost model uses 34,200 t/a ponded and 45,000 t/a stockpiled for 16,400 t/a of mica (2, p. 345), or 4.8 t/t. The result is within the range, but these are 1970s plants with different ores.

**Sensitivity**, *calculated*; inputs without a source are **ASSUMED** test values:

| Change | Ore, t | Solid waste, t |
| --- | ---: | ---: |
| **Reference** | **6.80** | **5.80** |
| Grinding yield 95% / 96% (2) | 6.84 / 6.76 | 5.84 / 5.76 |
| Grinding yield 90% | 7.22 | 6.22 |
| Ore with 10% mica (2, p. 343), recovery and grade as reference | 11.2 | 10.2 |
| Ore with 5% mica, low end in (2, p. 132), recovery and grade as reference | 22.5 | 21.5 |
| Recovery 50%, washer plant (1), grade as reference | 12.5 | 11.5 |

**Ore grade matters most.** The pilot ore is slightly above the 5–15% that EPA gives for ores in use.

**Flotation reagents**, from the doses per ton of ore in (1, Table 7):

| Reagent | Dose, kg per t ore | kg per t product, *calculated* |
| --- | ---: | ---: |
| Sodium hydroxide | 0.75 | 5.1 |
| Sodium carbonate | 0.50 | 3.4 |
| Lignosulfonate | 0.50 | 3.4 |
| Fatty acid (oleic and linoleic) | 0.25 | 1.7 |
| Amine (stearyl and oleyl) | 0.15 | 1.0 |

Together they add 14.6 kg, which is outside the solids table. How they split between product, tailings and water is **OPEN**.

### Collector ratio

The bulletin's recommended conditions and its actual pilot conditions are not the same:

| Fatty acid to amine, by mass | Ratio | Basis |
| --- | ---: | --- |
| **Recommended optimum** | 2–3 to 1 | General description of the alkaline method (1, part 1, "Flotation Methods"). It states that an appreciable change lowers grade and recovery, but shows no ratio series to support this |
| **Actual test, reference case** | **1.67 to 1** | *Calculated*: 0.5 / 0.3 lb per ton of ore (1, Table 7). Gave 91.9% recovery at 98.6% mica (1, Table 6) |
| Actual test, alkaline circuit of the combined method | 2.5 to 1 | *Calculated*: 0.5 / 0.2 lb per ton of ore (1, Table 9). Not a like-for-like comparison, because an acid circuit with its own amine is also used |

- **The balance keeps the Table 7 doses**, because its recovery and grade were measured with them. The bulletin does not explain why this test ran below its own optimum.
- **The effect of moving to the optimum is OPEN.** With the amine held at 0.15 kg/t ore (**ASSUMED**), 2–3 to 1 would need 0.30–0.45 kg of fatty acid per t of ore, or 2.0–3.1 kg per t of product instead of 1.7 (*calculated*). No gain in recovery is credited.
- The general description also gives 40–45% solids in conditioning and good recovery at pH 8.0–10.5. Table 7 confirms the pH of the test but does not list its solids content.

## Water

| Water, m³ per t product | Value | Basis |
| --- | ---: | --- |
| **Process water in the concentrator**, recycle included | 69.5–656, median 125 | Seven plants (2, p. 133). Use the median as an **ASSUMED** screening value |
| **Fresh make-up**, closed pond circuit | 2.8 | *Calculated*: 0.35 leaves with the concentrate at 25% moisture, 2.47 stays in 5,752 kg of tailings at 70% solids (**ASSUMED**) |
| Water evaporated in dryer and mills | 0.35 | *Calculated* below |

The make-up leaves out pond evaporation and seepage and takes no credit for ore moisture or rain; all are **OPEN**. **It is a lower estimate.** Four of the seven plants reported no process discharge, so recycle is proven. Plants 2052 and 2057, which also sell ceramic clay, discharged 75 and 86 m³/t (2, p. 133). They could not close the circuit, because the amine harms the clay (2, p. 271).

**Wet grinding is a separate case** and is not added above. Its two reported plants differ widely (2, p. 132):

| Plant | Water used, m³/t | Fresh make-up, m³/t | Recycled, *calculated* |
| --- | ---: | ---: | ---: |
| 2059 | 4.9 | 1.5 | 69% |
| 2055 | 12.5 | About 10 (80%) | 20% |

## Drying heat

| Step, per t product | Value |
| --- | ---: |
| Water with the concentrate: 1,047.1 × 0.25 / 0.75 | 349.0 kg |
| Water left at 8% moisture: 1,047.1 × 0.08 / 0.92 | 91.1 kg |
| Evaporated in the dryer | 258.0 kg |
| Evaporated in the heated mills, to 0% (**ASSUMED**) | 91.1 kg |
| Latent heat at 25 °C, 2,441.7 kJ/kg (5): dryer and mills | 0.63 + 0.22 = 0.85 GJ |
| Dryer burner at full load: 6.05 million Btu/h for 7.5 short tons/h (3) | 0.94 GJ per t of dried mica |
| × 1.138 t of dried mica, 8% moisture | **1.07 GJ** |
| Mill air preheater: 2.5 million Btu/h for 5 short tons/h (3) | **0.58 GJ** |
| **Gas, burner ratings** | **1.65 GJ** |

The ratings are maximum values, so 1.65 GJ is a design figure and not measured use. The tons are read as short tons, the dryer rate as dried mica, and the heating value as the higher one, all **ASSUMED**. Latent heat is 52% of the total, which leaves a believable share for warm exhaust and hot solids.

**Independent check.** The plant reported 0.63 short tons of NOx and 0.41 of CO in 2021 (3, review p. 1), for 8,910 short tons of dry mica (3, review section 6). If these came from the usual AP-42 factors for small gas burners, 100 lb NOx and 84 lb CO per million ft³ at 1,020 Btu/ft³ (6, Table 1.4-1), the gas use would be 1.68 and 1.30 GJ/t. The two do not agree with each other, so the plant may have used other factors. They support **1.3–1.7 GJ/t** as a range.

## Electricity

| Mill | Result | Energy, *calculated* | Source |
| --- | --- | ---: | --- |
| Wet muller, plant practice | 5–7 lb below 325 mesh per horsepower-hour | 235–329 kWh per t of minus 45 µm mica | (7, col. 2, ll. 23–27) |
| Bureau of Mines turbomill, wet, sand media, two tests | 52 and 57% below 2 µm | 335 and 353 kWh per t of feed | (8, PDF p. 3) |
| **Jet mill, 100 mesh** | | **OPEN** | |

**Do not use these values for the jet mill.** Both mills are wet and grind finer than 100 mesh, and the first figure may be shaft power. They only show that fine grinding of mica takes a few hundred kWh per tonne. In a jet mill the power goes to the air compressor, so it needs the air flow and pressure per tonne of mica.

Power for the rod mill, pumps, flotation cells, centrifuge and fans is also **OPEN**. The US Economic Census of 2002 reports 447 GWh for NAICS 212399 (9, Table 3), but this mixes mica with gypsum, talc, pumice and others. It cannot be assigned to mica.

## Emissions, wastes and hazards

| Topic | Evidence | Consequence |
| --- | --- | --- |
| Particulate factors | AP-42 chapter 11 has **no mica section** (10). Its section on pulverized minerals has general factors for dry equipment behind fabric filters. It names calcium carbonate, talc and barite as the main minerals, not mica (14, p. 11.19.2-1) | Used as a proxy, **ASSUMED** to apply to mica |
| PM10 after bag filters, finishing section | Dry grinding 0.0169, classifiers 0.0052 and product storage 0.0008 kg per t of throughput; ratings B, E and E (14, Table 11.19.2-3) | **0.023 kg/t**, *calculated* for one pass of 1 t through each step. Screening value only |
| PM10 from the dryer | The same table covers flash dryers only, at 0.0073 kg/t (14) | **OPEN** for the rotary dryer; not added above |
| VOC | 22.25 short tons in 2021 (3, review p. 1) | 2.5 kg/t, *calculated*. Yearly tests in 2012–2017 gave 2.4–6.7 kg/t (3, review section 6) |
| VOC origin | Diesel fuel left from flotation of the purchased mica (3) | **Not transferable** to the reference case, which uses fatty acid and amine. Its VOC is **OPEN** |
| Dust limit | US rule 40 CFR 60 subpart OOO names mica. Vented mills and baggers built since 22 April 2008 may emit 0.032 g per dry m³ (11) | Applies by equipment date; the dryer is outside this rule's list |
| Water limits | The federal subpart for mica is reserved, so it holds no limits (12). The 1979 document recommended no discharge of process wastewater for most plants (2, pp. 420–421) | State permits decide |
| Solid waste | 4.8 t of sand tailings and 0.9 t of slimes, *calculated* | Sale of sand, feldspar or clay would need an allocation |

**Hazards are not assessed.** Points to cover first are respirable crystalline silica, since the ore is mostly quartz; mica dust; sodium hydroxide; amine toxicity to water life; and pond stability. OSHA lists mica with under 1% crystalline silica at 20 million particles per cubic foot (13, Table Z-3). It is given for reference only: whether OSHA or the mine safety agency has authority must be confirmed for each site.

## Library interfaces

| Entry | Relation |
| --- | --- |
| [Industrial clay, #780](780-industrial-clay.md) | Its degritting step rejects sand and mica. That stream could feed this process; its mica content is **OPEN**. Set the boundary at the wet grit so that neither entry counts it twice |
| [Talc, #1702](1702-talc.md) | Same pattern of flotation, drying, dry milling and air classification |
| `quartz-sand-1` | The spiral tailing is mainly quartz, but it is not a qualified sand product |
| `chlor-alkali-1`, `soda-ash-1`, `fatty-amines-1` | Sodium hydroxide, sodium carbonate and an amine collector |
| Glass ceramics #757, pigments #1208 | Synthetic fluoromica and coated mica flakes belong there |

**Chemical registry.** `sodium-hydroxide`, `sodium-carbonate`, `oleic-acid`, `silicon-dioxide` and `sulfuric-acid` exist. A process entry would need **muscovite**, a **lignosulfonate** and a **stearyl/oleyl amine**. No mica dataset exists in `lci/open/`. Nothing is added here.

## Open points

1. Air flow, pressure and power of a jet mill on mica at 100 mesh, and the same for a hammer mill.
2. Grinding yield for flotation concentrate, with the mass and mica content of the rejects.
3. A named ore with mica content, size distribution and moisture, matched to a plant recovery.
4. Mica yield per tonne of feldspar ore, and an allocation rule for by-product mica.
5. Buyer limits for the joint-compound grade: oversize, grit, bulk density, colour, quartz.
6. Metered gas use, to replace the burner ratings.
7. Pond evaporation, seepage and tailings moisture, to replace the lower estimate for make-up.
8. Where the reagents end up, and the organic residue that evaporates in the dryer.
9. Current plant data outside the United States. The concentration data are from 1973 and 1979.
10. Particulate factors measured on mica, for the jet mills and the rotary dryer, to replace the AP-42 proxy.

**Next deliverable:** a block flow diagram with a stream table at 4.5 t/h of product, tracking mica, gangue and water separately, with two feed options: pegmatite ore, and purchased wet concentrate as at KT Mica. Point 1 should come first; until then the entry has no usable electricity value.

## Source register

All sources were accessed on 2026-12-28. US Government works are in the public domain in the United States.

1. J. S. Browning, *Mica Beneficiation*, US Bureau of Mines Bulletin 662, 1973. [NIOSH record](https://stacks.cdc.gov/view/cdc/236409). US Government work. **The original file refused automated download.** Text and tables were read in a [web reprint](https://www.911metallurgist.com/blog/mica-beneficiation/), which has no page numbers, so tables and headings are cited. Check them against the original before use in a process entry.
2. US EPA, [Development Document for Effluent Limitations Guidelines, Mineral Mining and Processing](https://19january2021snapshot.epa.gov/sites/static/files/2015-09/documents/mineral-mining_dd_1979.pdf), 1979. Printed pages; the PDF page is 13 higher. Mica: pp. 45, 130–134, 270–271, 343–348, 420–421. Feldspar: pp. 194–196. US Government work.
3. North Carolina Division of Air Quality, The Quartz Corp USA – KT Mica, Spruce Pine, 2023: [application review 6100016.22A](https://www.deq.nc.gov/media/42051/download) and [draft permit 04314T13](https://www.deq.nc.gov/media/42052/download). Public records of the state; **no open licence is stated**, so only single facts are restated. The feed moistures, gas ratings, VOC figures and NOx and CO check depend on this source alone.
4. US Geological Survey, [Mineral Commodity Summaries 2026, Mica (Natural)](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-mica.pdf), February 2026, both pages. US Government work. Values for 2025 are estimates.
5. Latent heat of water at 298.15 K from IAPWS-95 (Wagner and Pruß, 2002; not read here), computed with the Python package `chemicals` 1.5.2 (MIT) by the Clapeyron equation. Value taken from the [clay brief](780-industrial-clay.md), source 10.
6. US EPA, [AP-42 section 1.4, Natural Gas Combustion](https://www.epa.gov/sites/default/files/2020-09/documents/1.4_natural_gas_combustion.pdf), Table 1.4-1, uncontrolled small boilers. US Government work.
7. [US 2,547,336](https://patents.google.com/patent/US2547336A/en), Grinding mica, assigned to the Tennessee Valley Authority, 1951. Read from the page scan. The [USPTO terms of use](https://www.uspto.gov/terms-use-uspto-websites) state that patent text is typically not under copyright; facts only.
8. J. L. Hoyer, US Bureau of Mines, [paper on ceramic powder production with the turbomill](https://ntrs.nasa.gov/api/citations/19930016396/downloads/19930016396.pdf), NASA report server 19930016396. Work of a US Government employee.
9. US Census Bureau, *2002 Economic Census, All Other Nonmetallic Mineral Mining*, EC02-21I-212399, [archived copy](https://web.archive.org/web/20050515202704/http://www.census.gov/prod/ec02/ec0221i212399.pdf). US Government work.
10. US EPA, [AP-42 chapter 11 index](https://www.epa.gov/air-emissions-factors-and-quantification/ap-42-fifth-edition-volume-i-chapter-11-mineral-products-0). US Government work.
11. [40 CFR part 60, subpart OOO](https://www.ecfr.gov/current/title-40/part-60/subpart-OOO), § 60.671 and Table 2. US Government work.
12. [40 CFR part 436](https://www.ecfr.gov/current/title-40/part-436), subpart I, Mica and Sericite, reserved. US Government work.
13. [29 CFR 1910.1000](https://www.ecfr.gov/current/title-29/section-1910.1000), Table Z-3. US Government work.
14. US EPA, [AP-42 section 11.19.2, Crushed Stone Processing and Pulverized Mineral Processing](https://www.epa.gov/sites/default/files/2020-10/documents/c11s1902.pdf), August 2004, pp. 11.19.2-1, 11.19.2-2 and 11.19.2-15. US Government work.

**Not used for values:** the [Ullmann article](https://doi.org/10.1002/14356007.a16_551.pub2) named in #756 (all rights reserved, not read; scope notes in the issue only), and a 2023 laboratory study of [dry stirred-mill grinding of muscovite](https://doi.org/10.37190/ppmp/165854), whose licence could not be confirmed. It gives specific energy only in a chart.
