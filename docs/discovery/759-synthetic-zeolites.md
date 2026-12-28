# Detergent-grade zeolite A (NaA) powder by the hydrogel route

**First model proposed for [#759](https://github.com/ChemE-as-Code/process-library/issues/759)** (tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174)): sodium silicate and sodium aluminate solutions are mixed, the gel crystallises to zeolite A at about 90 °C, and the crystals are filtered, washed and dried. The mother liquor is concentrated and dissolves fresh aluminium hydroxide. The product is a **sodium-form, hydrated, unshaped powder** sold as a detergent builder. Candidate name `zeolite-a-1`; no process ID is reserved. This is a discovery brief only, unreviewed. Numbers in parentheses such as (1) point to the source register, which also states the reuse terms. Every design value without a source is **ASSUMED** or left **OPEN**.

## Decisions

| Question in #759 | Proposal |
| --- | --- |
| Framework | Zeolite A (LTA), Na₂O·Al₂O₃·2SiO₂·4.5H₂O |
| Saleable grade | Detergent builder powder, 22.2 wt% water, 77.8 wt% anhydrous zeolite (1) |
| Ion exchange on site? | **No.** The builder is sold in the sodium form, because its sodium is what it exchanges for calcium in the wash (2, section 7.10.1.5.1) |
| Binder, granulation or extrusion on site? | **No.** Shaped products are for adsorption and catalysis (2, sections 7.10.2.2 and 7.10.4.2). A builder needs fine loose crystals |
| Activation (calcination) on site? | **No.** The powder keeps its zeolitic water; only free water is dried off |

**Why this grade first**

- It is the largest use. European CEFIC members made 500,000 t of zeolite A in 2002, against 75,000 t of zeolite Y; the figure for X was not published (2, Table 7.62). Current volumes are **OPEN**.
- It has the best open data: a patent example with a complete recycle balance (1).
- It uses no organic template and no pressure vessel.

**The adsorbent grade named in #759.** Zeochem reports making molecular sieves since 1973 (9), which is industrial evidence for that product but gives no operating data. The adsorbent plant adds steps after the wet filter cake: exchange with potassium or calcium salts, granulation with clay, and activation (2, Figure 7.34). It should follow as a second case on the same front end. No open balance for those steps was found.

### Variants, outside this balance

| Product | What differs | Status |
| --- | --- | --- |
| Zeolite A slurry | Sold as a stabilised suspension instead of dried powder. One patent prefers 30–55% aluminosilicate with 0.1–1% surfactant (11, col. 9 l. 50–55) | Close variant; its market share is **OPEN** |
| 3A, 4A and 5A adsorbent beads | Exchange for 3A and 5A only; binder, granulation and activation for all | Second case |
| Zeolite X | Process comparable to zeolite A (2, section 7.10.2.2.3) | Out of scope |
| Zeolite Y | Seeded gel, 12–48 h at 85–100 °C, then ion exchange (2, section 7.10.2.2.2) | Out of scope; see #1296 |
| ZSM-5 | Pressure vessels at 120–180 °C, with or without a template that is burnt out (2, section 7.10.2.2.3) | Out of scope |

## Grade

| Property | Reference case | Evidence |
| --- | --- | --- |
| Composition of 1,000 kg | 329 kg SiO₂, 279 kg Al₂O₃, 170 kg Na₂O, 222 kg H₂O | Example 1 of 1 (col. 4 l. 42–48). Molar ratio 1.00 Na₂O : 1 Al₂O₃ : 2.00 SiO₂ : 4.50 H₂O (calculated) |
| Water content | 22.2 wt% | Same. Two patents dry at 90 °C for 6 h to 16.8% (7, Example 5, col. 6 l. 51–54; 8, Example 2, col. 5 l. 22–24) |
| Particle size | 95% between 1 and 5 µm | Example 1 of 1 (col. 4 l. 49–50) |
| Calcium exchange | 105 mg Ca per g of product | Example 1 of 1 (col. 4 l. 51). Another patent reports 150–175 mg CaO per g of active substance (4, cols. 9–10, table, l. 8–14; method: col. 8 l. 38–44). The test methods differ, so these are not directly comparable |
| Oversize (grit), whiteness, residual alkali, bulk density | **OPEN** | A product specification must be agreed. One patent aims at 99.8% or more below 25 µm (4, col. 3 l. 44–46) |

Water content must always travel with the number. This brief counts per 1,000 kg of powder as sold and gives the plant streams per 1,000 kg of **anhydrous** zeolite as well.

## Route choice

| Route | What the sources show | Decision |
| --- | --- | --- |
| Hydrogel from silicate and aluminate solutions | The main commercial route (2, section 7.10.2.2.1) | **Selected** |
| Calcined kaolin | Commercial, of minor importance (2, section 7.10.2.2.1); practised in Asia (10) | Variant |
| Aluminate liquor borrowed from an alumina plant | The spent liquor returns to that plant, so no evaporator is needed at the zeolite site (1, Example 3, col. 5 l. 43 to col. 6 l. 13) | Variant. Attractive next to `alumina-1` |
| Silica gel from fluorosilicic acid | Replaces the silicate liquor (1, Example 2, col. 5 l. 5–42) | Variant |

**Batch or continuous.** Source 1 mixes and crystallises continuously. Sources 4 and 5 are continuous too. Sources 8 and 11 work batchwise, in a 2 m³ tank (8, col. 4 l. 58) and a 5 m³ vessel (11, col. 10 l. 41). The reference case takes continuous mixing and crystallisation, because its balance comes from 1.

## Proposed basis and battery limits

| Item | Basis | Evidence |
| --- | --- | --- |
| Functional unit | 1,000 kg of powder at 22.2 wt% water, at the plant gate; also reported per 1,000 kg anhydrous | Product from 1; unit **ASSUMED** |
| Capacity | **OPEN** | |
| Site, operating hours | **OPEN** | |

**Unit sequence**

1. **Silicate dilution.** Purchased sodium silicate liquor and water.
2. **Aluminate preparation.** Moist aluminium hydroxide dissolves in the concentrated, caustic-topped recycle liquor at 100–102 °C for 1 h (1, col. 5 l. 1–2).
3. **Gel mixing.** The two solutions meet in a small turbine-stirred reactor.
4. **Crystallisation.** Stirred, 90 °C, 6 h in total (1, col. 4 l. 35–37).
5. **Filtration and washing.** 1,500 kg of water per 1,000 kg of product, on the filter (1, col. 4 l. 40–41).
6. **Liquor recycle.** Mother liquor and wash water are combined, evaporated and topped up with sodium hydroxide.
7. **Drying.** Source 1 uses a screw dryer; European plants spray-dry (2, Figure 7.34; 10). A spray dryer with a bag filter is proposed (**ASSUMED**).
8. **Powder storage and loading.**

| Stream or step | In or out |
| --- | --- |
| Steps 1–8, condensate handling, dust filter | Inside |
| Making sodium silicate, aluminium hydroxide and sodium hydroxide | Outside. Purchase is **ASSUMED** |
| Ion exchange, binder, granulation, activation | Outside: not done on site |
| Detergent making, use and disposal | Outside |

## Operating conditions reported

These are evidence, not design values.

| Condition | 1, Example 1 | 4 and 5 (Henkel and Degussa) | 8, Example 1 | 11, Example 1 |
| --- | --- | --- | --- | --- |
| Scale | 1,000 kg of product (col. 4 l. 42–43) | 2,492 and 2,664 kg/h of gel made (4, col. 8 l. 5–8; 5, cols. 17–18, Table 5, rows 5f and 5i, l. 50–53); part-streams of 250–420 kg/h crystallised in the column (4, cols. 9–10, table, Examples 2a–2d, l. 11–14) | 2 m³ tank (col. 4 l. 58) | 4,593 kg of gel per batch (calculated from col. 10 l. 34 and l. 41) |
| Gel, mol per mol Al₂O₃: Na₂O / SiO₂ / H₂O | 2.96 / 1.71 / 137 (calculated from col. 4 l. 23–34) | 3.6 / 1.8 / 80 and 4.4 / 1.8 / 100 (4, col. 8 l. 1–3; 5, Table 5, rows 5f and 5i) | Not stated | 3.6 / 1.8 / 80 (col. 10 l. 59) |
| Mixing temperature | 40–90 °C (general text, col. 2 l. 17–20) | 65 °C (4, col. 8 l. 13–14; 5, col. 18 l. 36–38) | 50 °C, feeds at 70–80 °C (col. 4 l. 61 to col. 5 l. 3) | 60 °C (col. 10 l. 34–43) |
| Crystallisation | 90 °C, 6 h (col. 4 l. 35–37) | 85–95 °C in a continuous column (4, cols. 9–10, table, Examples 2a–2d, l. 11–14) | 87 °C, 3 h (col. 5 l. 5–6) | Heated in 5 min to about 90 °C, held 50 min (col. 10 l. 65 to col. 11 l. 3) |
| Heating | Not stated | Steam injected into the gel (4, col. 8 l. 13–16) | Not stated | Steam blown into the gel (col. 10 l. 65–68) |
| Mother liquor | Fully recycled after evaporation (col. 4 l. 52–68) | Can be recycled (4, col. 7 l. 5–6) | Not stated | Used to make up the silicate solution (col. 10 l. 34–37) |

Two points matter for the design. The more concentrated Henkel gel carries about 40% less water per mole of alumina than the reference gel, so it needs less evaporation. Its crystallisation is also much faster: another Henkel patent reports a constant calcium capacity after 40 min at 90 °C (11, Example 1, col. 11 l. 30–38). The reference case keeps the slower and more dilute gel of 1 only because that is the one with a closed balance.

## Balance per 1,000 kg of powder

**Reaction**, written for the anhydrous framework:

2 Na⁺ + 2 Al(OH)₄⁻ + 2 SiO₂ (as silicate) → Na₂O·Al₂O₃·2SiO₂ + 4 H₂O

Molar masses (g/mol) are calculated from Na 22.990, Al 26.982, Si 28.085, O 15.999 and H 1.008: Na₂O 61.979, Al₂O₃ 101.961, SiO₂ 60.083, H₂O 18.015, NaOH 39.997, Al(OH)₃ 78.003.

### Inside the loop

All values are from Example 1 of 1 (col. 4 l. 20 to col. 5 l. 2), except where marked calculated.

| Stream, kg | SiO₂ | Al₂O₃ | Na₂O | H₂O | Total |
| --- | ---: | ---: | ---: | ---: | ---: |
| Diluted silicate solution | 329 | – | 113 | 2,278 | 2,720 |
| Aluminate solution | 3 | 330 | 480 | 5,700 | 6,513 |
| **Gel** (calculated) | 332 | 330 | 593 | 7,978 | 9,233 |
| Wash water | – | – | – | 1,500 | 1,500 |
| Product | 329 | 279 | 170 | 222 | 1,000 |
| Mother liquor and wash water | 3 | 51 | 423 | 8,500 | 8,977 |
| Water removed in drying (calculated) | – | – | – | 756 | 756 |

SiO₂, Al₂O₃ and Na₂O close exactly in the patent's own figures. The dryer water is the difference in the water column: 7,978 + 1,500 − 222 − 8,500 = 756 kg. It inherits the rounding of the 8,500 kg figure, perhaps ±50 kg.

Results (calculated):

- **Yield per pass:** 99% of the SiO₂, 85% of the Al₂O₃ and 29% of the Na₂O leave in the product. The rest returns with the liquor.
- **Wet filter cake:** 1,756 kg with 43% free water, or 44% anhydrous solids. This lies inside the 30–55% range of source 11 for suspensions (col. 9 l. 50–55).

### Plant boundary

The loop is taken as fully closed: no purge, no product loss, no wastewater (**ASSUMED**, following 1). Sodium hydroxide enters as a 50 wt% solution (**ASSUMED**, the strength sold by `chlor-alkali-1`); 1 states only 57 kg as Na₂O (col. 4 l. 58–60).

1. NaOH: 57 / 61.979 × 2 × 39.997 = 73.57 kg, or 147.14 kg of 50% solution.
2. Aluminium hydroxide: 279 / 101.961 × 2 × 78.003 = 426.89 kg dry. The patent's 516 kg of wet hydrate (col. 4 l. 66–68) therefore holds 89.11 kg of free moisture (17.3%).
3. Silicate liquor: 1,360 kg with 442 kg of solids (32.5%) and a molar SiO₂/Na₂O of 3.00.
4. Evaporator water, from the total water balance: 918 + 1,360 + 1,500 + 237 + 90.14 − 222 − 756 = 3,127.14 kg. The terms are silicate water, dilution water, wash water, water in the wet hydrate, water in and from the caustic, product water and dryer water.

| Stream | kg per 1,000 kg of powder | kg per 1,000 kg anhydrous |
| --- | ---: | ---: |
| *In* | | |
| Sodium silicate liquor, 32.5% solids | 1,360.00 | 1,748.07 |
| Aluminium hydroxide, wet (426.89 dry) | 516.00 | 663.24 |
| Sodium hydroxide solution, 50 wt% | 147.14 | 189.12 |
| Dilution water | 1,360.00 | 1,748.07 |
| Wash water | 1,500.00 | 1,928.02 |
| **Total in** | **4,883.14** | **6,276.52** |
| *Out* | | |
| Zeolite A powder | 1,000.00 | 1,285.35 |
| Water evaporated in the dryer | 756.00 | 971.72 |
| Water evaporated from the liquor | 3,127.14 | 4,019.46 |
| **Total out** | **4,883.14** | **6,276.52** |

Closure residual: **0.00 kg** at the displayed precision (columns may differ by 0.01 from rounding). The evaporator water is fixed by this balance, so the total proves only the arithmetic. The independent check is on the oxides:

| Oxide, kg | In with feeds | In product | Residual |
| --- | ---: | ---: | ---: |
| SiO₂ | 329 | 329 | 0 |
| Al₂O₃ | 279 | 279 | 0 |
| Na₂O | 113 + 57 = 170 | 170 | 0 |

**Two inconsistencies in the patent**

- It names 542 kg of sodium silicate in the 1,360 kg of liquor (col. 4 l. 20–22), but its own oxides add up to 442 kg. Only 442 kg closes with the 2,278 kg of water, so 442 kg is used.
- It evaporates to 5,550 kg of water (col. 4 l. 65), a drop of 2,950 kg. The balance above removes 177 kg more. Of this, 90 kg is the water brought by 50% caustic. The other 87 kg is close to the free moisture of the hydrate, which the patent seems to leave out.

### Check against plant data

**OPEN.** No plant inventory with clear reuse terms was found, so the balance is checked only against the oxides of its own patent example. No licence was found in the producers' inventory (3), and none of its values are used. The raw material figures in 2 (Table 7.63) are not used as a check either, because they may rest on the same survey (our inference).

### If the loop is not closed

Chloride and carbonate from commercial raw materials build up in a recycled liquor (12, col. 1 l. 29–36), so a real plant needs a purge or a removal step. The size is **OPEN**. Each case below discards a share of the combined liquor.

| Liquor discarded | NaOH lost, kg | Al₂O₃ lost, kg |
| --- | ---: | ---: |
| 0% (reference) | 0 | 0 |
| 1% | 5.5 | 0.5 |
| 5% | 27.3 | 2.6 |
| 10% | 54.6 | 5.1 |
| 100% (no recycle) | 546.0 | 51.0 |

NaOH is the full Na₂O content expressed as hydroxide, per 1,000 kg of powder. Without recycle the caustic demand would rise from 74 to about 620 kg. The recycle loop therefore decides the caustic demand and the effluent.

## Energy

No design duty is proposed. The figures below show what the model must explain.

| Item | Value | Basis |
| --- | --- | --- |
| Latent heat, liquor evaporation | 7.1 GJ per 1,000 kg of powder | Calculated: 3,127 kg × 2,256 kJ/kg (13). Single effect; no sensible heat, boiling point rise or losses |
| Latent heat, drying | 1.7 GJ per 1,000 kg of powder | Calculated: 756 kg, same basis |
| Plant fuel and electricity | **OPEN** | No figure with a clear boundary and clear reuse terms was found |

- **Evaporation.** The liquor evaporator needs about four times the latent heat of the dryer. Multiple effects, vapour recompression or a more concentrated gel would cut its steam demand. The choice is **OPEN** and matters more than any other energy decision.
- **A warning on the BREF range.** Source 2 (Table 7.64) gives 11.2–26.7 GJ/t for detergent zeolite. The range covers slurry and powder together, and the table does not say whether upstream energy is included or how much water the product holds. It should not be used as a plant duty.

## Overlap with the library

`coverage.yaml` has no entry for zeolite production and no process makes it. `lci/open/coverage/candidates.yaml` ranks `zeolite` 735, with **ASSUMED** volume and intensity and the status `open-activity`.

That activity is `zeolite-a-from-alumina-sodium-hydroxide-silica` in `lci/open/chemicals-tier0.yaml`, a Tier-0 estimate per kg of anhydrous zeolite. It serves the `adsorbent` mapping in `lci/mappings.yaml`, also for 13X and activated alumina. It assumes 5 MJ/kg of heat and 0.3 kWh/kg of electricity, includes activation at 550 °C, and takes all sodium as caustic with sand as the silica source. A model of this brief would replace those assumptions for the powder, but not for activated beads.

| Existing entry or issue | Relation |
| --- | --- |
| `alumina-1` | **Upstream.** It precipitates gibbsite but calcines it and sells no hydrate. Its aluminate liquor would suit the borrowed-liquor variant |
| `aluminium-hydroxide-from-alumina` in `lci/open/chemicals-feeds-c1.yaml` | **Feed**, as a screening proxy |
| `chlor-alkali-1` | **Feed.** 50 wt% sodium hydroxide |
| `sodium-silicate-solid-glass-furnace` in `lci/open/inorganics-gases-fertilisers.yaml`; [#1158](https://github.com/ChemE-as-Code/process-library/issues/1158) | **Feed**, as a screening proxy for solid glass. |
| `quartz-sand-1`, `soda-ash-1` | Upstream of the silicate only |
| `activated-alumina-1`, [#1433](https://github.com/ChemE-as-Code/process-library/issues/1433) | **Comparison.** A competing sorbent with forming and activation steps; no material exchange |
| `sodium-tripolyphosphate-1` | **Comparison.** The builder that zeolite A replaced in Western Europe (2, section 7.10.1.4) |
| [#1062](https://github.com/ChemE-as-Code/process-library/issues/1062) laundry detergents | **Downstream** user of this grade |
| `asu-1`, `natural-gas-processing-1`, `bioethanol-1`, `p-xylene-1` | Use molecular sieves or faujasite adsorbents: users of the later adsorbent case, **not** of this powder |
| `fcc-1`, `hydrocracking-1`, `ethylbenzene-1`, `cumene-1`; [#1296](https://github.com/ChemE-as-Code/process-library/issues/1296) | Use other zeolites as catalysts. Not covered here |

## Open points

- **Effluent.** The BREF gives an average of 17.7 and a range of 3.6–28.2 m³/t (2, Table 7.66). These figures cover all kinds of zeolite, not only zeolite A. The reference loop has none, which is a limit, not a prediction.
- **Purge and impurities.** Purge rate, chloride and carbonate levels, and their effect on the product.
- **Washing.** 1.5 kg of water per kg of product comes from one example. Residual alkali in the cake was not reported, and counter-current washing was not assessed.
- **Evaporator.** Number of effects, boiling point rise and silicate scaling.
- **Crystalliser.** Kinetics, residence time distribution, heat of crystallisation and overrun to other phases. Steam injection would add water that the balance does not contain.
- **Dust.** The BREF gives about 0.8 kg/t for zeolite A powder and sets the best available technique below that (2, Table 7.65 and section 7.10.5). It is not in the balance.
- **Safety. Not assessed.** Hot strong caustic and aluminate, possible hydrogen release where they touch aluminium or zinc (**ASSUMED**), gelling in lines, and nuisance dust.
- **Plant data.** The BREF is from 2007. Current volumes, grades, raw material use and energy use were not found in open sources. If EMPA or the producers' group confirms reuse terms for source 3, it could supply the missing plant check.

## Next deliverable

A flowsheet of steps 1–8 with the liquor loop as a tear and three unknowns solved for: evaporator duty, caustic make-up and purge. Check it against Example 1 of 1, and against plant data once a source with clear reuse terms is found. Before that, agree on the grade, the capacity, the dryer type and whether the more concentrated Henkel gel should be the base case. No 3D work is proposed.

## Source register

Entries 1, 2, 4, 5, 7, 8 and 11 are numerical sources. Entry 13 is a calculation tool. Entries 9, 10 and 12 are qualitative. Entries 3, 6 and 14 are pointers, **not used for values**. Patent locators give the printed column and line of the scan, counted against the line numbers in the margin; in tables set in small type they can be off by a line. All facts are restated in our own words; no text, table or figure is reproduced.

1. Deabriges (Produits Chimiques Ugine Kuhlmann), [US 4,314,979, Industrial process for continuous production of zeolite A](https://patents.google.com/patent/US4314979A/en), 1982. Columns 1–6 read in the scan. Taken: Example 1 (all balance data, col. 4 l. 19 to col. 5 l. 4), Examples 2 and 3 (variants, col. 5 l. 5 to col. 6 l. 13), mixing temperature (col. 2 l. 17–20). Reuse: see the patent note.
2. European Commission, [Reference Document on Best Available Techniques for the Manufacture of Large Volume Inorganic Chemicals – Solids and Others](https://eippcb.jrc.ec.europa.eu/reference/large-volume-inorganic-chemicals-solids-and-others-industry), August 2007, section 7.10, printed pages 474–486. Read in the [copy of the Czech Ministry of Industry and Trade](https://mpo.gov.cz/assets/cz/prumysl/prumysl-a-zivotni-prostredi/ippc-integrovana-prevence-a-omezovani-znecisteni/referencni-dokumenty-bref/2017/1/lvic-s_bref_0907.pdf). Taken: volumes, unit steps, raw material, energy, dust and wastewater figures. It credits industry data and Ullmann's; single facts only.
3. M. Fawer, [Life Cycle Inventory for the Production of Zeolite A for Detergents](https://www.dora.lib4ri.ch/empa/dload/empa:16431/PDF/Fawer-1996-Life_cycle_inventory_for_the-%28published_version%29.pdf), EMPA report 234, St. Gallen, 1996, commissioned by the producers' group ZeoDet. **Not used for values:** freely readable, but no licence or reuse terms were found in the report (the repository record could not be read), so its figures are left out.
4. Christophliemk and others (Henkel, Degussa), [US 4,371,510, Process for the continuous crystallization of zeolitic sodium aluminosilicates of smallest particle size](https://patents.google.com/patent/US4371510A/en), 1983. Scan read. Taken: particle size aim (col. 3 l. 44–46), liquor recycle (col. 7 l. 5–6), gel and heating (col. 8 l. 1–16), test method (col. 8 l. 38–44), table (cols. 9–10 l. 8–14). Reuse: see the patent note.
5. Christophliemk and others (Henkel, Degussa), [US 4,267,158, Continuous process for the production of amorphous sodium aluminosilicate](https://patents.google.com/patent/US4267158A/en), 1981. Scan read. Taken: Table 5, Examples 5f and 5i, the gel used in 4 (cols. 17–18 l. 50–53); precipitation temperature (col. 18 l. 36–38). Recalculating 5f from its flows returns the stated 3.6 / 1.8 / 80. Reuse: see the patent note.
6. Carduck and others (Henkel, Degussa), [CA 1,148,919, Process for the production of finely-divided, low grit, zeolitic sodium aluminosilicates](https://patents.google.com/patent/CA1148919A/en), 1983. **Not used for values:** a Canadian patent, which the patent note below does not cover; its reuse terms were not established and no scan was available for locators.
7. Roebke and others (Degussa), [US 4,073,867, Process for the production of crystalline zeolitic molecular sieves of type A](https://patents.google.com/patent/US4073867A/en), 1978. Scan read. Taken: Example 5, water content after drying (col. 6 l. 51–54). Reuse: see the patent note.
8. Strack and others (Degussa), [US 4,303,629, Crystalline zeolite powder of type A (I)](https://patents.google.com/patent/US4303629A/en), 1981. Scan read. Taken: Example 1 (col. 4 l. 58 to col. 5 l. 6), Example 2, water content after drying (col. 5 l. 22–24). Reuse: see the patent note.
9. Zeochem, [company history](https://zeochem.com/why-zeochem/history/), named in #759. Company website, all rights reserved; it shows only that molecular sieves are made industrially.
10. ZEODET (CEFIC), [Zeolites for Detergents](https://euzepa.eu/images/3.ZEODETbrochure.pdf), January 2000, printed page 13 and the section on production. Copyright CEFIC; route description only.
11. Wuest and others (Henkel, Degussa), [US 4,271,135, Preparation of finely-divided, water-insoluble silicate cation-exchangers with a narrow particle size spectra](https://patents.google.com/patent/US4271135A/en), 1981. Scan read. Taken: suspension strength (col. 9 l. 50–55), Example 1 (col. 10 l. 34 to col. 11 l. 3), its calcium capacity against time (col. 11 l. 30–38). Reuse: see the patent note.
12. J. M. Huber Corporation, [US 4,330,518, Removal of contaminants from zeolite mother liquors](https://patents.google.com/patent/US4330518A/en), 1982. Scan read, background section (col. 1 l. 27–41): impurities in the recycled liquor. Reuse: see the patent note.
13. [CoolProp](https://github.com/CoolProp/CoolProp), [MIT licence](https://github.com/CoolProp/CoolProp/blob/master/LICENSE): heat of vaporisation of water at 100 °C, 2,256 kJ/kg. Only the result is used.
14. [Zeolites, Ullmann's Encyclopedia of Industrial Chemistry](https://doi.org/10.1002/14356007.a28_475.pub2), listed in #759. All rights reserved; not accessed for this brief.

Library records at the time of writing: `coverage.yaml`, `lci/mappings.yaml`, the `lci/open/` files and the process folders named above, under CC BY 4.0.

Patent note: the [USPTO terms of use](https://www.uspto.gov/terms-use-uspto-websites) state that the text of a US patent is typically not subject to copyright restrictions, except where it carries a notice under 37 CFR 1.71(d). No such notice was seen in the parts read. Whether any patent listed here is still in force was not checked.
