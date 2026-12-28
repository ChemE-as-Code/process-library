# Beryllium extraction and refining

**Unreviewed discovery brief for [#770](https://github.com/ChemE-as-Code/process-library/issues/770) under tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** Priority P3. No process ID, tier or maturity is claimed.

Numbers in parentheses point to the [source register](#source-register). **ASSUMED** marks a value chosen here, **OPEN** a value without a usable source, and *calculated* our own arithmetic.

**Reference case: bertrandite ore from Spor Mountain, Utah, leached with sulfuric acid and purified by solvent extraction to beryllium hydroxide.** The hydroxide is the recovered intermediate the issue asks for. Refining it to metal is a second, separate section. Copper-beryllium alloy and beryllia ceramics stay outside.

Three findings matter most:

1. **Acid goes to the gangue, not to beryllium.** The reference leach takes about 170 t of sulfuric acid per tonne of beryllium. Beryllium itself needs 13.6 t, or 8% (*calculated*).
2. **Water and tailings are very large.** One tonne of beryllium needs about 565 t of ore and discards about 2,250 m³ of raffinate.
3. **Only the overall recovery is sourced.** The Bureau of Mines gives about 80% for this plant (2). Most of the split of the losses below is assumed.

## Boundary and functional unit

| Decision | Section A, ore to hydroxide (reference) | Section B, hydroxide to metal (separate) |
| --- | --- | --- |
| Functional unit | 1,000 kg of contained Be in drummed Be(OH)₂, which is 4,774 kg of dry Be(OH)₂ (*calculated*) | 1,000 kg of Be in vacuum-cast ingot |
| Feed | Delivered bertrandite ore with **0.614% BeO** (2, p. 15), or 0.221% Be (*calculated*) | The hydroxide from section A |
| Inside | Wet grinding, acid leaching, thickening and washing, solvent extraction, stripping, iron and aluminium removal, carbonate precipitation, hydrolysis, filtration | Fluoride conversion, magnesium reduction, slag leaching, vacuum melting and casting |
| Leaving | Hydroxide, leach tailings, raffinate, iron-aluminium cake, barren filtrates | Ingot, magnesium fluoride, purification sludges, dross, condensate bleed |
| Outside | Mining, haulage, tailings pond operation | Powder making, hot pressing, machining |

**Intermediate gates.** Basic beryllium carbonate can be drummed or sold before hydrolysis (3, PDF p. 6; 4, p. 3642). Report it as an optional gate. In section B, report pebbles (about 97% Be) before vacuum melting (3, PDF p. 7).

**Outside both sections:**

| Product | How it is made from the hydroxide |
| --- | --- |
| Copper-beryllium master alloy, about 4% Be | With copper and carbon in an electric arc furnace (3, PDF p. 9) |
| Beryllium oxide for ceramics | Through beryllium sulfate crystals, calcined at about 1,100 °C (4, p. 3643) |

This separation matters for use of the data. In the 1980s EPA put about 80% of beryllium use in master alloy, with the rest split about equally between oxide and metal (4, p. 3641). Most beryllium therefore never passes through section B.

**Scale.** USGS estimates 2025 mine production at 230 t of contained Be in the United States and 430 t worldwide (1). One company in Utah mines bertrandite and makes hydroxide from it and from imported beryl. Its Ohio plant makes metal, oxide and master alloy (1).

## Route selection

| Route | Industrial evidence | Decision |
| --- | --- | --- |
| Bertrandite, sulfuric acid leach and solvent extraction | Delta mill, Utah, running since 1969 (2, p. 12). It treated about 95,000 short tons of bertrandite ore in 1985 (4, p. 3641). | **Reference.** Public flowsheet, feed grade, recovery and wastewater flows. |
| Beryl, melting, quenching and acid treatment | Same mill, about 2,200 short tons of beryl in 1985 (4, p. 3641) | Variant. Melting at about 1,625 °C needs rich ore, on average 11% BeO (2, p. 13). It joins the reference route at solvent extraction. |
| Beryl, fluoride roasting | Commercial in the past, above 90% extraction (2, p. 13). A present site is **OPEN**. | Not selected |
| Secondary scrap | One 1980s plant recovered scrap by both routes below, and Elmore, Ohio, is a named recycling site. Present operation of either route at a named site is **OPEN**. See [scrap evidence](#secondary-scrap-evidence). | Variant. It joins at the hydroxide or at vacuum melting. |

At 80% recovery, one tonne of beryllium needs about 32 t of beryl with 11% BeO, against 565 t of bertrandite ore (*calculated*). Beryl saves tailings but needs a melting furnace. No open metered fuel figure was found for it in this search.

The plant blends both feeds. **The reference case is therefore pure bertrandite, not the plant's average feed.** The present beryl share is OPEN.

### Secondary scrap evidence

| Question | Evidence | Status |
| --- | --- | --- |
| Was scrap processed at an industrial plant? | EPA's plant 1111 reported 230 m³ of wastewater per tonne of Be in hydroxide made from scrap and residues, and 7.75 m³ per tonne of metal chips treated (4, pp. 3664–3665). | Sourced, 1980s |
| By which routes? | Low-grade material was dissolved in sulfuric acid and precipitated with caustic soda. Clean metal chips were washed in nitric acid and vacuum cast with pebbles (4, pp. 3660–3661). | Sourced, 1980s |
| Which site? | EPA does not name plant 1111. It is probably Elmore, Ohio: the code also covers pebbles and oxide, and USGS places metal, oxide and alloy making at Elmore (16, p. P7). | Our inference |
| Is there evidence that names a site? | A US health agency reported that Elmore had stopped smelting pure beryllium because it was recycling stockpiled metal (15, PDF p. 4). USGS adds that fabricators returned clean scrap to Brush Wellman, the operator, and that new alloy scrap is charged when master alloy is remelted (16, pp. P3 and P7). | Sourced, 2000s. The process used for the stockpiled metal is not given. |
| How much? | EPA called the customer-scrap share of plant output very small (4, p. 3644). USGS now says recycling may supply 20–25% of US consumption, and that the leading producer recovers about 40% of the beryllium in alloy scrap (1). | National or company figures, not site data |
| Which routes run today, where, and with what throughput, yield and reagents? | No source found in this search | **OPEN** |

Remelting alloy scrap belongs to the copper-alloy chain, outside both sections.

## Unit steps and reactions

**Section A:**

1. Wet grinding to below 840 µm (3, PDF p. 4).
2. Leaching at about 95 °C (3, PDF p. 4).
3. Thickening and counter-current washing. The clear liquor holds 0.5–0.6 g/L Be (4, p. 3642).
4. Extraction with di(2-ethylhexyl) phosphoric acid in kerosene. About eight mixer-settler stages with at least 20 minutes of mixing each were reported (5, p. 2).
5. Stripping with ammonium carbonate to 4–5 g/L Be (4, p. 3642). The organic phase is then treated with sulfuric acid.
6. Heating to about 70 °C, which precipitates iron and aluminium (3, PDF p. 6).
7. Heating to 95 °C, which precipitates basic beryllium carbonate (3, PDF p. 6).
8. Hydrolysis in deionised water at 165 °C under pressure, then filtration and drumming (3, PDF p. 6).

**Section B** (3, PDF pp. 6–7):

1. Dissolution in ammonium bifluoride, then removal of aluminium, manganese, chromium and heavy metals.
2. Crystallisation of ammonium fluoroberyllate and its decomposition in an induction furnace. Ammonium fluoride is recycled.
3. Reduction with magnesium at about 900 °C, then heating to about 1,300 °C so that the metal separates.
4. Crushing and wet milling. Unreacted beryllium fluoride dissolves and returns to step 1.
5. Vacuum induction melting and casting to ingots of 150–200 kg.

In the equations, H₂X₂ is the dimer of the extractant.

| Step | Balanced equation |
| --- | --- |
| Leach | Be₄Si₂O₇(OH)₂ + 4 H₂SO₄ → 4 BeSO₄ + 2 SiO₂ + 5 H₂O |
| Leach, calcite in the ore | CaCO₃ + H₂SO₄ + H₂O → CaSO₄·2H₂O + CO₂ |
| Leach, fluorite in the ore | CaF₂ + H₂SO₄ + 2 H₂O → CaSO₄·2H₂O + 2 HF |
| Extraction | BeSO₄ + 2 H₂X₂ → BeH₂X₄ + H₂SO₄ |
| Stripping | BeH₂X₄ + 2 (NH₄)₂CO₃ → BeCO₃ + H₂CO₃ + 4 NH₄X |
| Organic regeneration | 4 NH₄X + 2 H₂SO₄ → 2 H₂X₂ + 2 (NH₄)₂SO₄ |
| Hydrolysis | 2BeCO₃·Be(OH)₂ + 2 H₂O → 3 Be(OH)₂ + 2 CO₂ |
| Fluoride dissolution | Be(OH)₂ + 2 NH₄HF₂ → (NH₄)₂BeF₄ + 2 H₂O |
| Decomposition | (NH₄)₂BeF₄ → BeF₂ + 2 NH₄F |
| Reduction | BeF₂ + Mg → Be + MgF₂ |
| Scrap route | BeSO₄ + 2 NaOH → Be(OH)₂ + Na₂SO₄ |

The solvent extraction equations follow the stoichiometry in (5). Dissolved beryllium carbonate is shown in simple form; in the liquor it is an ammonium complex.

## Screening balance, section A

### Splits

| Outlet | Share of feed Be | Basis |
| --- | ---: | --- |
| Be(OH)₂ | 80% | About 80% reported for bertrandite at this plant (2, p. 12) |
| Undissolved in tailings | 5% | **ASSUMED** equal to a laboratory result: about 95% dissolved from most samples (6) |
| Dissolved in tailings liquor | 9% | **ASSUMED** |
| Raffinate | 4% | **ASSUMED** |
| Iron-aluminium cake, net of recycle | 1% | **ASSUMED**. One patent example nets 0.6% after retreating the cake (7). |
| Barren filtrates | 1% | **ASSUMED** |

### Beryllium, *calculated*

- Be in ore = 1,000 / 0.80 = **1,250 kg**
- Ore grade = 0.614% × 9.012 / 25.011 = 0.2212% Be
- Dry ore = 1,250 kg / 2.212 kg/t = **565 t**

| Stream | Be (kg) |
| --- | ---: |
| **In: ore** | **1,250.0** |
| Beryllium hydroxide | 1,000.0 |
| Tailings, undissolved | 62.5 |
| Tailings, dissolved | 112.5 |
| Raffinate | 50.0 |
| Iron-aluminium cake | 12.5 |
| Barren filtrates | 12.5 |
| **Out** | **1,250.0** |

The residual is zero **by construction**, because the assumed splits fill the gap to 80%. Closure does not validate them. One percentage point of recovery changes the ore demand by about 7 t.

### Checks

- **Extraction feed.** The feed holds the dissolved beryllium less the washing loss: 1,187.5 − 112.5 = **1,075 kg Be**. At 0.5–0.6 g/L (4, p. 3642) this is 1,790–2,150 m³ of liquor. EPA's raffinate flow is 2,246 m³ per tonne of Be in precipitated carbonate (4, p. 3758), which is 4–25% more. At that flow, the feed would hold only 0.48 g/L, just below the reported range (*calculated*, taking feed and raffinate volumes as equal and 1,000 kg Be in the carbonate). **The check misses narrowly and does not support the assumed split.** At 0.5 g/L the feed would carry 1,123 kg Be, so the washing loss would be at most 64.5 kg, and the raffinate would have to carry more. Recycled cake liquor or added water could also explain the gap.
- **Washing.** With tailings at 35% solids, the 112.5 kg would mean about 107 mg/L Be in 1,049 t of liquor (*calculated*). This is a target for a washing model.
- **Newer recovery.** The company's 2021 mine plan lists 350,000 lb/a of total Be and 311,150 lb/a sold, a ratio of 88.9% (8, Appendix A). The second column is headed BeO. The first agrees with contained Be in the reserves, so the ratio is a recovery only if that heading is a slip. At 88.9%, ore demand falls to 508 t. This is a cross-check and is not used in the balance.

## Reagents and utilities, section A

| Item | Per 1,000 kg Be | Basis |
| --- | ---: | --- |
| Sulfuric acid, leaching | **170 t** (127–226 t) | *Calculated* from 600 lb per short ton of ore, or 300 kg/t (6). Low: 900 lb for 4,000 lb of ore in a pilot run (9, Example I). High: 800 lb/ton, also tested in (6). |
| Sulfuric acid, organic regeneration | 22.3 t | *Calculated*, 2 mol per mol of Be **stripped**, which is 1,025 kg (feed 1,075 kg less raffinate 50 kg), not the 1,000 kg of product. It covers beryllium only: iron, aluminium and recycled cake liquor add to it. Free acid in the leach liquor may replace part of it (5). |
| Ammonia make-up | at least 7.7 t | *Calculated*, 4 mol per mol of Be stripped (1,025 kg), see below |
| Flocculant | 57–226 kg | *Calculated* from 0.2–0.8 lb per ton of ore (6). The rate depends on the acid dose. |
| Heat for the leach slurry | 390–610 GJ | *Calculated* from 15 to 95 °C at 35% and 25% solids, with 4.19 and **ASSUMED** 0.9 kJ/kg·K for water and ore. No heat recovery and no credit for acid dilution. |
| Heat for the strip liquor | about 67 GJ | *Calculated* for 228 m³ (1,025 kg Be at 4.5 g/L) from 25 to 95 °C, without evaporation |
| Raffinate | 2,246 m³ | (4, p. 3758) |
| Carbonate filtrate | 214.5 m³ | (4, p. 3758) |
| Hydroxide filtrate | 136 m³ | (4, p. 3759) |
| Extractant and kerosene losses | **OPEN** | |
| Electricity, autoclave steam, fresh water | **OPEN** | |

**Ammonia is not fully recycled.** Stripping moves four ammonium ions onto the organic phase for each beryllium. Regeneration turns them into 30 t of ammonium sulfate per tonne of Be. Only ammonia supplied above this amount can return from the off-gas. Iron and aluminium on the organic phase raise the demand further.

**The slurry sets the heat demand.** Leach slurries thicker than about 35% solids could not be mixed properly in the laboratory (6). Heat exchange between leached and fresh slurry is therefore an important design choice. Whether the plant does this is OPEN.

The three wastewater flows are regulatory rates from the 1980s, not current measurements. EPA states the first two per tonne of Be in precipitated carbonate. They are applied here to 1,000 kg, which understates them by at most 1.3% if all the filtrate loss occurs after precipitation.

## Screening balance, section B

| Step | Value | Basis |
| --- | ---: | --- |
| Net loss in fluoride purification | 1% | **ASSUMED** |
| Magnesium per mol BeF₂ charged | 0.7 mol | (3, PDF p. 7) |
| Unreacted BeF₂ returned | 100% | **ASSUMED** |
| Net loss of reduced metal | 2% | **ASSUMED** |
| Loss in vacuum melting | 3% | **ASSUMED**, after scrap return |

*Calculated*, per 1,000 kg of cast Be:

- Pebbles: 1,000 / 0.97 = 1,030.9 kg of contained Be
- Gross pebble mass at about 97% Be (3, PDF p. 7): 1,030.9 / 0.97 = **1,062.8 kg**. The two factors of 0.97 are separate: one is the assumed melting yield, the other the pebble purity.
- Reduced: 1,030.9 / 0.98 = 1,052.0 kg Be
- Charged as BeF₂: 1,052.0 / 0.7 = 1,502.8 kg Be, of which 450.8 kg circulates
- Hydroxide feed: 1,052.0 / 0.99 = **1,062.6 kg Be**

| Stream | Be (kg) |
| --- | ---: |
| **In: hydroxide** | **1,062.6** |
| Cast ingot | 1,000.0 |
| Purification sludges | 10.6 |
| Magnesium fluoride residue | 21.0 |
| Dross and melting dust | 30.9 |
| **Out** | **1,062.5** |

The residual of 0.1 kg is rounding. Through both sections, recovery is 0.80 / 1.0626 = 75.3% and ore demand is 600 t.

| Item | Per 1,000 kg cast Be | Basis |
| --- | ---: | --- |
| Magnesium | 2.84 t | *Calculated*, 1 mol per mol of reduced Be |
| BeF₂ charged, including recycle | 7.84 t | *Calculated* |
| Magnesium fluoride waste | 7.27 t | *Calculated* |
| Fluorine make-up, as HF | at least 4.7 t | *Calculated*, 2 mol per mol of reduced Be, because this fluorine leaves as MgF₂ |
| Process water discharge | about 186 m³ | *Calculated* from 174.8 m³ per tonne of pebbles produced (4, p. 3760) and the gross pebble mass of 1,062.8 kg |
| Electricity and evaporator steam | **OPEN** | |

**Checks:**

- **Slag.** A ratio of 0.7 leaves a slag with 24% BeF₂ (*calculated*). An early patent expects about 25–30% at the same ratio (10, Example 1).
- **Fluoride furnace.** Example 5 of (11) gives 350 lb of BeF₂ from 190 lb of BeO, or 98% of theory (*calculated*). That example dries a bifluoride mixture directly and skips crystallisation, so it uses less bifluoride than the reference route.
- **Metal yield.** With sodium fluoride added to the slag, (12, Example) reports 85.2 parts of metal from 10 mol of BeF₂, or 94% (*calculated*). That route avoids the BeF₂ recycle and is a variant.

## Emissions and safety

- **Beryllium dust, fume and mist are the main hazard.** The US workplace limit is 0.2 µg/m³ over 8 hours and 2.0 µg/m³ over 15 minutes (13). Dry handling of hydroxide, fluoride, pebbles and dross needs enclosure and filtration.
- **Air.** US rules limit covered plants to 10 g of beryllium in 24 hours, with an ambient alternative of 0.01 µg/m³ over 30 days (14). Which steps of this model are covered was not checked. Actual stack emissions are OPEN.
- **Fluoride.** Fluorite in the ore can release hydrogen fluoride during leaching. Section B handles bifluoride and ammonium fluoride vapour throughout.
- **Tailings.** EPA reports about 370,000 t of bertrandite thickener slurry and 380,000 t of raffinate sent to the pond in 1992 (3, PDF pp. 10–11). The mill was a zero-discharge site in a net evaporation area (4, p. 3645). "Discharge" flows therefore go to the pond, not to a river.
- **Uranium.** It dissolves from the ore and leaves in the first barren filtrate, from which it was sometimes recovered (3, PDF p. 6). Its amount and present fate are OPEN.

## Co-products and allocation

- **Section A has one product**, beryllium hydroxide. Treat uranium as a residue unless a sale is documented. If it is sold, apply [section 2 of the system model](../system-model.md#2-multi-functionality).
- **Section B has one product.** Magnesium fluoride goes to disposal in EPA's description (4, p. 3644).
- **Beryl blending** is a second feed, not a co-product. Model it as a separate front end so that its melting energy is not spread over bertrandite.

## Links to the library

| Neighbour | Hand-over |
| --- | --- |
| `sulfuric-acid-1`, `ammonia-1`, `hydrogen-fluoride-1` | Can supply reagents once grade and form match. Acid is by far the largest. |
| [Primary magnesium, #787](787-primary-magnesium.md) | Supplies the reductant for section B |
| [#1474](https://github.com/ChemE-as-Code/process-library/issues/1474) | Copper-alloy mill, a possible user of master alloy. Making the master alloy has no owner in this brief. |
| `beryllium` in `lci/open/metals-alloys.yaml` | An existing screening factor for the metal, climate change only. It does not represent the hydroxide, so do not link hydroxide users to it. |

`chemicals/chemicals.yaml` has no entry yet for beryllium or its compounds.

## What a Tier 1 entry still needs

1. **Current recovery and feed mix.** Resolve the BeO heading in (8) and find the beryl share.
2. **A closed plant balance:** beryllium in tailings solids, tailings liquor, raffinate, cake and filtrates.
3. **Plant acid consumption** with ore calcium, fluorine, iron and aluminium. The 300 kg/t is a laboratory dose.
4. **Site energy:** electricity, leach steam, autoclave steam and any heat recovery.
5. **Ammonia, carbon dioxide and extractant losses** from a running circuit.
6. **A hydroxide specification:** moisture and impurity limits.
7. **For section B:** furnace electricity, evaporator steam, and measured losses in each step.
8. **A distribution model** for Be, Al and Fe between sulfate liquor and extractant, and a property basis for the ammonium carbonate liquor.
9. **Evidence for a second site**, to test how specific this case is to Utah. The issue names Ulba in Kazakhstan, but no process data were found.
10. **For the scrap variant:** a named site running today, its route, throughput, yield and reagent use.

**Next bounded deliverable:** a block flow diagram and stream table for section A at 200 t/a of contained Be (**ASSUMED** capacity), with items 1 to 3 settled first. Start section B only when item 7 has sources.

## Source register

All sources were accessed on 2026-12-28. Facts are restated in our own form. No text, tables or figures are reused.

| # | Source | Read | Reuse |
| --- | --- | --- | --- |
| 1 | [USGS, Mineral Commodity Summaries 2026, Beryllium](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-beryllium.pdf) | Full, 2 pages | US government public domain |
| 2 | [Soja and Sabin, Beryllium Availability: Market Economy Countries, Bureau of Mines IC 9100](https://stacks.cdc.gov/view/cdc/235664), 1986 | Printed pp. 10–15 in part, machine-read text of a scan | US government work |
| 3 | [US EPA, Mineral Processing Sectors and Waste Streams, Beryllium](https://archive.epa.gov/epawaste/nonhaz/industrial/special/web/pdf/id4-ber.pdf), undated, 1990s data | Full, 14 PDF pages. It quotes Kirk-Othmer for several operating conditions. | US government work, facts only |
| 4 | [US EPA, Development Document, Nonferrous Metals Manufacturing, Vol. VII](https://19january2021snapshot.epa.gov/sites/static/files/2015-10/documents/nfmm_dd_1989_vol_7.pdf), 1989, Primary Beryllium | Printed pp. 3641–3645, 3653, 3658–3665 and 3757–3761, machine-read text of a scan | US government work |
| 5 | [Rosenbaum, George and May, Metallurgical Application of Solvent Extraction, Part 2, Bureau of Mines IC 8502](https://stacks.cdc.gov/view/cdc/206236), 1971 | Beryllium passages, pp. 2–3, and its chemistry section | US government work |
| 6 | [Crocker, Dannenberg and Bridges, Acid Leaching of Beryllium Ore from Spor Mountain, Utah](https://www.osti.gov/biblio/4161015), Bureau of Mines, 1963 | **Abstract only** | US government work |
| 7 | [US 3,259,456, high-purity basic beryllium material](https://patents.google.com/patent/US3259456A/en), Example, Table II. Feed liquor from beryl. | Description and Example | Public patent disclosure, facts only |
| 8 | [Gustavson Associates, Spor Mountain Technical Report Summary, effective 2021-12-31](https://minedocs.com/25/Spor-Mountain-TR%28602-78%29-12312021.pdf), Appendix A | Selected passages in a third-party copy. The [SEC original](https://www.sec.gov/Archives/edgar/data/1104657/000110465722000021/mtrn-ex96_20211231.htm) could not be opened. Section 14 on the mill was not available. | Copyright, facts only, cross-check only |
| 9 | [US 3,704,091, Extraction of beryllium from ores](https://patents.google.com/patent/US3704091A/en), Example I. Pilot batch of 2 tons with 0.67% BeO. | Description and Example I | Public patent disclosure, facts only |
| 10 | [US 2,381,291](https://patents.google.com/patent/US2381291A/en), Example 1, magnesium reduction | Example 1 | Public patent disclosure, facts only |
| 11 | [US 3,205,035, high-purity beryllium fluoride](https://patents.google.com/patent/US3205035A/en), Example 5 | Examples 1–9 | Public patent disclosure, facts only |
| 12 | [US 2,982,644](https://patents.google.com/patent/US2982644A/en), Example, reduction with sodium fluoride | Description and Example | Public patent disclosure, facts only |
| 13 | [OSHA, 29 CFR 1910.1024](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.1024), paragraph (c) | Exposure limits | US government work |
| 14 | [40 CFR 61.32](https://www.law.cornell.edu/cfr/text/40/61.32) | Paragraphs (a) and (b), in the Cornell copy | US regulation, facts only |
| 15 | [ATSDR, Health Consultation, Brush Wellman, Elmore, Ohio](https://www.atsdr.cdc.gov/HAC/PHA/brush_wellman/BrushWellmanHCRevised120106.pdf), 2002, revised 2006 | Background section, PDF p. 4 | US government work |
| 16 | [USGS, Beryllium Recycling in the United States in 2000, Circular 1196-P](https://pubs.usgs.gov/circ/c1196p/c1196p.pdf) | Printed pp. P3 and P7 | US government work |

**Leads not used.** Bureau of Mines RI 6469 covers a larger solvent extraction trial on this ore; its page could not be opened. Ullmann's [beryllium chapter](https://doi.org/10.1002/14356007.a04_011.pub3), cited in the issue, was not read for this brief and supplies no data.
