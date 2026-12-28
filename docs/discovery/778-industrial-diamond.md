# Industrial diamond: synthetic grit and natural recovery

**Reference case proposed for [#778](https://github.com/ChemE-as-Code/process-library/issues/778)**: 1 kg (5,000 ct) of synthetic saw-type diamond grit, 50/70 US mesh, made from graphite and an iron-nickel solvent in a cubic press at high pressure and high temperature (HPHT). Recovery of natural diamond from ore is a separate process with its own boundary. It is described here but not selected.

This is an unreviewed brief. No process ID is reserved, and tier, maturity and review status are not assessed. Numbers in parentheses such as (1) point to the [source register](#source-register). Every value without a source is **ASSUMED**, *calculated* here, or **OPEN**. One carat (ct) is 0.2 g, so 1 kg is 5,000 ct.

**Main results:**

- **Synthetic grit is the industrial product.** World output in 2025 was more than 15 billion ct, or 3,000 t, against 38 million ct, or 7.6 t, of natural industrial diamond (1).
- **The reference case needs 1.9 kg of graphite and 1.9 kg of metal per kg of grit** at 50% conversion. At 30%, which a patent gives as the usual upper end, it needs 3.2 kg of each.
- **Press electricity is uncertain by a factor of ten:** 43 kWh/kg for the figure used in a published life cycle study, and about 440 kWh/kg if the start-up pumps and cooling of a large press are added.
- **Sulfuric acid use is not established.** Two scenarios are given: 0.29 kg/kg as published, and 3.2 kg/kg from stoichiometry if all the metal is dissolved once without acid recovery. Neither is a limit.
- **Natural diamond needs 830–5,000 t of ore per kg** of rough, gem and industrial together, at the usual grades of 6 to 1 ct/t.
- **No energy ranking of the two products is given.** Their electricity estimates cover different products and boundaries, and are [reported separately](#two-electricity-estimates-not-compared).

## Two products, one unit

| | Synthetic industrial grit | Natural industrial diamond |
| --- | --- | --- |
| Origin | Made to order from graphite | By-product of mining gem-quality diamond (1) |
| World output, 2025 estimate | More than 15,000 million ct = 3,000 t (1) | 38 million ct = 7.6 t (1) |
| Main producers | China, United States, Russia (1) | Russia, DR Congo, Botswana, Zimbabwe, South Africa (1) |
| Size | US mesh fraction, or µm for powder | Stones, and bort crushed to grit |
| Strength class | Friability index, set by the synthesis conditions | Set by the deposit and by sorting |
| Unit value | 0.33 USD/ct = 1,600 USD/kg, *calculated* from US output of 160 million ct worth 52 million USD (1) | **OPEN** for industrial quality. All rough, gem included: 115 USD/ct in 2023 (2) |
| Yield basis | Diamond per kg of graphite charged | Carats per tonne of ore |
| Decision | **Selected** | Separate case, blocks only |

**Rules for comparing them:**

1. **Compare per kg of grit in the same mesh fraction and strength class.** A carat of stone and a carat of grit are the same mass but not the same product. US imports of industrial stones cost 6.70 USD/ct in 2025, and grit and powder 0.21 USD/ct (1).
2. **Natural stones must first be crushed and sized** to become grit. The yield of that step is **OPEN**.
3. **Mine burdens need an allocation** between gem and industrial stones. By mass, the industrial share was 36% in 2025, *calculated* from 38 million ct industrial and 69 million ct gem (1). By value it would be much lower, but no price for the industrial part was found.

**Strength class.** In the Friatest, a sized sample is shaken in a capsule with a steel ball and sieved again. The index rises with the shaking time that the grains survive, so a high index means low friability (3). Metal-bond and saw types are blocky and tough. Resin-bond types are irregular and friable (3). The reference grit is the saw type; its index is **OPEN**.

## Routes for synthetic diamond

| Route | Product | Evidence | Decision |
| --- | --- | --- | --- |
| **HPHT with a metal solvent** | Grit of about 0.1–1 mm; finer powder is mostly crushed grit (4, 5) | Established industrial route; large cubic presses are common in China (4) | **Selected**: it makes the commodity, and it has the best open data |
| HPHT, long growth | Gem crystals, about 40 ct in 12 days | About 36 kWh/ct (6) | Not grit. Do not use its energy per carat here |
| Chemical vapour deposition (CVD) | Films, plates and gem crystals | 77–215 kWh/ct for gem crystals (6) | Variant for films and windows, see #1302 |
| Detonation of TNT and RDX | Primary particles of 4–5 nm; soot is about 10% of the explosive charge, and 30–80% of the soot is diamond (7) | Commercial | Variant for polishing. Cannot make grit |
| Direct conversion or shock wave | Fine powder | Scope notes in #778 | Minor, not studied |

The diamond compact (diamond powder sintered with cobalt) is a downstream product and stays outside.

## Boundary of the reference case

| Item | Basis | Status |
| --- | --- | --- |
| Functional unit | 1 kg of graded grit at the plant gate | Choice |
| Size | 50/70 US mesh, about 300–212 µm | **ASSUMED**, matched to the hold time below |
| Purity | 95% diamond, 5% enclosed metal | (4), an assumption there; up to 10% metal is possible |
| Solvent | Iron with 35% nickel | Used in patent examples (5) |
| Pressure and temperature | About 5.2 GPa and 1,270 °C for this alloy | (5) |
| Hold time | 10 min | Assumption in (4), range 2–30 min |
| Output | 14 g (70 ct) per cycle from a 27.2 cm³ cell | (4), extrapolated there from other presses |

**Inside:** feed preparation, cell assembly, press cycle, crushing, digestion and cleaning, sizing and grading. **Outside:** graphite and metal powder production, anvil production, gasket mineral mining, spent acid treatment, metal coating, crushing to micron powder, and tool making. Anvils, gaskets and spent acid cross the boundary and must be counted.

**Hold time and size agree.** The patent gives 25 min for 40/50 mesh and 2 min for 100/120 mesh (5). Interpolating with a power law between these two gives 10 min for 50/70 mesh (*calculated*).

## Blocks of the synthetic route

1. **Feed preparation.** Graphite and metal powders are blended, with fine diamond seeds in some recipes, and pressed into a compact (8).
2. **Cell assembly.** The compact goes into a container with a heater and a gasket. Pyrophyllite and magnesia are typical cell materials (8). Mass per cycle is **OPEN**.
3. **Press cycle.** Load, heat until the metal melts, raise the pressure until diamond is the stable form, hold, cool, then unload. Carbon dissolves in the metal and deposits as diamond.
4. **Crushing** of the cake to about 1 mm (8).
5. **Digestion and cleaning.** Acid dissolves the metal. The residue of diamond and graphite is washed, dried and milled, and may be digested again (8). An alkaline step to remove gasket silicates is **ASSUMED**; its use and dose are **OPEN**.
6. **Sizing and grading** by sieve, then by shape and strength. Off-size and weak grit is sold as other grades. The split is **OPEN**; the balance counts all grit as product.

## Balance per kg of grit

*Calculated* from a graphite to metal ratio of 1:1 by mass and a conversion of 50%, both assumptions in (4). The 30% case uses the patent statement that conversion is most often up to about 30% (5).

| kg per kg of grit | 50% conversion, reference | 30% conversion |
| --- | ---: | ---: |
| **In:** graphite, 0.95 / conversion | 1.90 | 3.17 |
| **In:** iron-nickel solvent | 1.90 | 3.17 |
| **Total in** | **3.80** | **6.33** |
| **Out:** diamond | 0.95 | 0.95 |
| **Out:** metal enclosed in the grit | 0.05 | 0.05 |
| **Out:** unreacted graphite | 0.95 | 2.22 |
| **Out:** metal to digestion and recovery | 1.85 | 3.12 |
| **Total out** | **3.80** | **6.33** |

**The solids close by construction**, because the unreacted graphite and the dissolved metal are found by difference. This does not test the inputs. Seeds, gaskets, containers and handling losses are left out. The balance of the digestion step is still open; see [below](#digestion).

**Two checks on the conversion:**

- **Cell volume.** At 50%, one cycle holds 53 g of charge in 27.2 cm³. That fills 55% of the volume with solids. At 30% it holds 89 g and fills 92%. (Densities of 2.26, 7.87 and 8.9 g/cm³ for graphite, iron and nickel are **ASSUMED** handbook values.) A pressed compact should be dense, so **30% fits the stated output and cell better than 50%**.
- **Volume yield.** The output equals 2.6 ct/cm³. The patent gives 2–3 ct/cm³ as typical (5), so the output per cycle is credible.

**A second recipe, for 10–30 µm grit.** A patent example mixes 30 g of graphite, 103 g of iron and 44 g of nickel, to give at least about 15 g of diamond in a hold of about 60 s (8). This is 50% of the mixed graphite, but only 19% if the 49 g of graphite in the buffer discs is counted. The metal charge is 9.8 kg per kg of diamond, five times the reference. **The stated dimensions do not fit the masses:** the compact would be 19.8 cm³, but its solids alone take up 31 cm³. Use the mass ratios only.

### Digestion

| Per kg of grit, reference case | Value | Basis |
| --- | ---: | --- |
| Sulfuric acid, scenario A: published consumption | 0.29 kg | (4), citing a 2004 paper not read here |
| Potassium dichromate consumed, published | 0.04 kg | Same |
| Sulfuric acid, scenario B: 1.85 kg of iron-nickel dissolved once, no acid recovery | 3.2 kg | *Calculated* stoichiometry, as FeSO₄ and NiSO₄ |
| Hydrogen released in scenario B | 0.066 kg, about 0.8 m³ at 25 °C | *Calculated* |
| Dichromate to oxidise 0.95 kg of graphite to CO₂ | 15.5 kg | *Calculated* |
| Electrolysis instead of acid, at 7 V | 12 kWh | *Calculated*; cell voltage 6–8 V from (9), current efficiency 100% **ASSUMED** |

- **Scenario A, published: 0.29 kg.** This is stoichiometrically enough for 9% of the metal. The source says that acids are largely recovered (4), so the figure may be a make-up value. Dissolving metal turns acid into sulfate, so such recovery would need a step that splits the sulfate, such as electrolysis. The source describes neither that step nor its energy.
- **Scenario B, stoichiometric: 3.2 kg.** It assumes that sulfuric acid alone dissolves all the free metal, with no excess and no recovery. At 30% conversion the same assumptions give 5.4 kg (*calculated*).
- **The scenarios are not limits on consumption.** Excess acid, side reactions and handling losses could raise the use above B. Better recovery, another acid or electrolysis could bring it below A. Actual consumption is **OPEN** until a plant balance is found.
- **Most graphite must leave without oxidation.** The published dichromate covers 0.3% of it. A physical separation, by density or flotation, is therefore needed before the final cleaning. This is an inference; the step is **OPEN**.
- **Metal recovery is OPEN.** The study assumes that all of it is recycled and tests 85% (4). At 85%, 0.28 kg is lost, and make-up with the enclosed metal is 0.33 kg per kg of grit (*calculated*).

### Press electricity

One kg of grit takes 71 cycles at 14 g each.

| Case | kWh per cycle | kWh/kg | kWh/ct |
| --- | ---: | ---: | ---: |
| 3.6 kW for 2 min | 0.12 | 8.6 | 0.002 |
| **3.6 kW for 10 min, published basis** | **0.60** | **43** | **0.009** |
| 3.6 kW for 30 min | 1.8 | 129 | 0.026 |
| **With pumps and cooling** | **6.2** | **440** | **0.088** |

- The first three rows are *calculated* from the 3.4–3.8 kW and 2–30 min in (4). This power is close to the 3 kW of chamber heating in (6), so it probably **leaves out the hydraulic pumps**.
- The last row adds data for a large press with 850 mm cylinders: 29.5 kW of pumps for 10 min at the start, and 2 kW for cooling and general services (6), here for 20 min (**ASSUMED**). With 15 min of pumping the result is 630 kWh/kg.
- **The last row is a high case.** It puts the pump load of a large press on the output of a small cell. A large press should make more than 14 g per cycle.
- Power for crushing, washing, drying and sieving is **OPEN**. The study treats purification power as negligible (4).

**Capacity.** With a full cycle of 15 min (**ASSUMED**) and 8,000 h/a, one press makes 448 kg, or 2.2 million ct, per year (*calculated*). US output of 160 million ct (1) would need about 71 such presses.

### Anvils

Six cemented carbide anvils of 4.25 kg last about 100 cycles (4). This gives **18 kg of carbide per kg of grit** (*calculated*; the source rounds to about 19). The study finds that anvil production dominates every impact category it covers (4).

**This number cannot hold for the whole industry.** For 3,000 t/a of grit it gives 55,000 t/a of carbide with 47,000 t of tungsten, or 56% of the world mine output of 85,000 t (1). Recycling could cover a part, but longer anvil life or more grit per cycle is more likely. Current values for both should come before any impact assessment.

## Natural route: blocks and ore demand

1. **Mining**, mostly open pit or underground in kimberlite, or surface mining of alluvial gravel.
2. **Crushing and scrubbing** in stages, so that large stones survive. Alluvial ore generally needs no crushing (10).
3. **Dense-medium separation (DMS).** Diamond sinks with the heavy minerals. The coarse light fraction is crushed again.
4. **Recovery** from the concentrate by X-ray sorting, with grease tables for fine sizes and for X-ray rejects.
5. **Cleaning and sorting** into gem and industrial quality.

The Jericho plant in Canada shows this sequence at 2,000 t/d. It ends with a caustic fusion step to clean the stones (11).

**The ore grade governs everything**, because energy, water and tailings follow the tonnes and not the carats:

| Ore grade | Ore, t/ct | Ore, t/kg | Plant electricity, kWh/ct |
| --- | ---: | ---: | ---: |
| 6 ct/t, upper end for most ore bodies (1) | 0.17 | 830 | 2.5–3.3 |
| **1 ct/t** (1) | **1.0** | **5,000** | **15–20** |
| 0.127 ct/t, Karowe mine in 2024 (12) | 7.9 | 39,400 | 118–158 |

All values are *calculated*. Karowe is the average of four quarters: 361,673 ct from 2.85 million t, without carats from old tailings. Electricity uses 15–20 kWh/t for processing hard ore; alluvial ore takes 6–10 kWh/t (10, Tables 15 and 16). Tonnes are recovered carats per tonne treated, so diamond lost to tailings is already included. Diesel for mining is extra. Company reports put total energy at 96 kWh/ct for ALROSA and 150 kWh/ct for De Beers (6).

### Two electricity estimates, not compared

| Estimate | Value | Product | Included | Not included |
| --- | ---: | --- | --- | --- |
| Synthetic, press only | 43–440 kWh per kg of grit | Saw-type grit, 50/70 mesh, all grit counted as product | Press heating; pumps and cooling only in the high case | Purification and sizing power, anvils, graphite, metal |
| Natural, ore processing at 1 ct/t | 75,000–100,000 kWh per kg of rough | Unsorted rough, gem and industrial together | Processing of hard ore | Diesel, allocation to industrial stones, crushing and sizing to grit |

**These rows do not support a ratio, a difference or a ranking.** The products differ in grade and the boundaries do not match. A comparison needs three things first, all **OPEN**: data for natural grit of the same mesh fraction and strength class, including the yield from bort; an allocation between gem and industrial stones; and the same process steps on both sides.

**Outside the natural boundary:** exploration, stripping, tailings dams, closure, cutting and polishing. A mine case would also need grade, stone size distribution, liberation size and gem share for one named deposit.

## Emissions, wastes and hazards

| Topic | Synthetic | Natural |
| --- | --- | --- |
| Main waste | Metal sulfate solution, unreacted graphite, broken gaskets, worn anvils | Nearly all the ore: tailings and coarse rejects |
| Water | Wash water; amount **OPEN** | Fresh water 0.077 m³/ct at ALROSA in 2018, with 0.54–0.68 in 2014–2016 (6) |
| Toxic substances | Nickel salts, and chromium(VI) if dichromate is used | Caustic from cleaning |
| Process safety | Anvil failure under load; hydrogen from acid digestion; hot acid | Heavy plant, dust, X-ray sources |

**Hazards are not assessed.** These are only the points to cover first.

## Library interfaces

| Entry | Relation |
| --- | --- |
| [Natural graphite, #779](779-natural-graphite.md) and synthetic graphite, #1124 | Carbon feed. The patent examples use purified natural graphite (5); the choice is **OPEN** |
| [Cemented carbides, #1609](1609-cemented-carbides.md) | Anvils |
| [Bonded and coated abrasives, #1413](1413-bonded-coated-abrasives.md) | Uses diamond grit. Compare grades there by mesh and strength class |
| [Boron nitride, #747](747-boron-nitride.md) | Feed for cubic boron nitride, the other product of these presses |
| `sulfuric-acid-1` | Digestion acid |

**Chemical registry.** `nickel` and `sulfuric-acid` exist. A process entry would need **diamond**, **graphite** and **potassium dichromate**, and probably an **iron-nickel powder** and a **gasket mineral**. Nothing is added here.

## Open points

1. Output per cycle, cell volume and conversion for one current press, from the same source. This settles the 30% or 50% question.
2. Metered electricity per cycle, split into heating, pumps and cooling.
3. Anvil life and mass for the same press.
4. A full digestion balance: acid, regeneration, separation of graphite, metal recovered, water.
5. Gasket, container and heater mass per cycle.
6. Split of the grit by size and strength, with a value or use for each fraction.
7. The strength index and enclosed metal limit for the reference grade.
8. For the natural route: price and share of industrial stones for one named mine, as a basis for allocation; and the yield from bort to grit of the same mesh fraction and strength class as the reference. Until then the two electricity estimates stay separate.

**Next deliverable:** a batch block flow diagram with a table for one press cycle, tracking carbon, iron, nickel and sulfate separately. Points 1 and 2 should come first. Until then, report press electricity as a range and sulfuric acid as two scenarios, not as single values.

## Source register

All sources were accessed on 2026-12-28. Facts are restated in our own form.

1. US Geological Survey, [Mineral Commodity Summaries 2026](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026.pdf), February 2026: Diamond (Industrial), pp. 74–75; Gemstones, pp. 86–87; Tungsten, p. 201. US Government work. Values for 2025 are estimates. The ore grade range covers most diamond ore bodies; its "ton" is read as a metric ton.
2. Kimberley Process, [Annual Global Summary 2023](https://kimberleyprocessstatistics.org/static/pdfs/public_statistics/2023/2023GlobalSummary.pdf), totals row. No licence stated; one figure used.
3. [US 4,012,300](https://patents.google.com/patent/US4012300A/en), Method of altering the friability of abrasive particles. Description of the Friatest and of grit types.
4. A. Furberg et al., [Environmental and resource aspects of substituting cemented carbide with polycrystalline diamond](https://doi.org/10.1016/j.jclepro.2020.123577), *Journal of Cleaner Production* 277, 2020, 123577, sections 3.1 and 4.1. CC BY-NC-ND 4.0: single facts only, no text, table or figure. Its inventory is built from literature and is not plant data. Its impact results are not quoted, since they may rest on a licensed database.
5. C.-M. Sung, [US 7,404,857](https://patents.google.com/patent/US7404857B2/en), Superabrasive particle synthesis with controlled placement of crystalline seeds, background section and examples; the related [US 7,323,049](https://patents.google.com/patent/US7323049B2/en) has similar text. Its statements on typical practice serve to show an improvement, so they may be on the low side.
6. V. Zhdanov et al., [A Comparative Analysis of Energy and Water Consumption of Mined versus Synthetic Diamonds](https://doi.org/10.3390/en14217062), *Energies* 14, 2021, 7062, section 2 and Tables 1, 2 and 4. CC BY 4.0. The press data are for gem crystals.
7. A. Furberg and R. Arvidsson, [Life Cycle Assessment of Synthetic Nanodiamond and Diamond Film Production](https://doi.org/10.1021/acssuschemeng.3c05854), *ACS Sustainable Chemistry & Engineering* 12, 2024, 365–374. CC BY 4.0.
8. Element Six, [US 10,047,455](https://patents.google.com/patent/US10047455B2/en), Diamond grains, method for making same and mixture comprising same, 2018. Patent example, not plant data.
9. [US 3,969,489](https://patents.google.com/patent/US3969489A/en), Process for recovering synthetic diamonds from pressed runs. It removes graphite with bromine before the electrolysis; only the cell voltage is used here.
10. D. I. Bleiwas, US Geological Survey, [Open-File Report 2011-1253](https://pubs.usgs.gov/of/2011/1253/report/OF11-1253.pdf), electricity requirements for recovery of mineral commodities, Tables 15 and 16, pp. 43–44. US Government work. Hard-ore sites ranged from about 12 to 45 kWh/t; Diavik, at about 150 kWh/t, is excluded there.
11. *Canadian Mining Journal*, [Jericho Processing Plant](https://canadianminingjournal.com/featured-article/jericho-processing-plant), 1 February 2007. All rights reserved; described in our own words.
12. Lucara Diamond, [year-end 2024 results](https://www.prnewswire.com/sv/pressmeddelanden/lucara-announces-year-end-2024-results-new-annual-production-record-set-302382701.html), quarterly operating table. Company release; two figures per quarter used.

**Not used for values:** the two Ullmann articles named in #778 (all rights reserved, not read; scope notes in the issue only).
