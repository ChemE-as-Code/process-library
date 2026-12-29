# Cermets: Ti(C,N) cutting inserts with a cobalt binder

[Issue #962](https://github.com/ChemE-as-Code/process-library/issues/962) ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · P2.
No process ID is reserved. Calculation maturity and review: **not assessed**.

**Recommendation: model one tonne of as-sintered, uncoated, indexable turning inserts made from titanium carbonitride, Ti(C,N), with cobalt as the only binder metal.** The powder is wet milled with polyethylene glycol (PEG), spray dried, pressed in dies, dewaxed in hydrogen and sintered at 1480 °C in a controlled N₂-CO-Ar atmosphere. **Grinding, edge treatment and coating stay downstream, outside the boundary.**

**Main result.** One tonne of accepted inserts, about 300,000 pieces, needs about **1,050 kg of fresh powder**. This is a calculated design case, and its scrap rates are ASSUMED. Published patents fix the recipe and the furnace cycle. **No open source gives the output, yield or energy use of a cermet plant.**

**ASSUMED** marks our own choices, *calculated* marks our arithmetic, and **OPEN** marks what we could not source. Numbers in brackets point to the source register. Patent locations are column:line.

## Product

| Item | Selection | Basis |
| --- | --- | --- |
| Ceramic hard phase | Ti(C₀.₅₈N₀.₄₂), with NbC and WC that form a mixed carbonitride phase in sintering | [1, 5:7–10 and 5:24–26] |
| Metal binder | Cobalt, no nickel added | [1, 1:13–14 and 5:11] |
| Powder charge, wt% | 56.6 Ti(C,N), 11.7 NbC, 17.4 WC, 14.3 Co | [1, 5:7–11] |
| Finished form | Dense insert, style TNMG160408-PF: triangular, with a central hole | [1, 5:12–13] |
| Density | **6.55 g/cm³**, *calculated* below | Measured value **OPEN** |
| Intended use | Finishing and semi-finishing turning of steel and cast iron | [1, 1:14–16] |

**Why this grade.** One patent example gives the full powder recipe, the insert style and the sintering step. A nickel-free binder also keeps nickel powder out of the feeds. The patent compares the grade with a commercial cermet that has tantalum in place of niobium [1, 5:36–40]. The recipe itself is a patent example, not a confirmed commercial grade.

**Nickel-cobalt variant.** Many cermets use both metals. One patent describes an established coated grade with 8.3 at% Co and 4.25 at% Ni, which also contains Ti, Ta, Nb, W and Mo [2, 6:65–7:4]. Model it second, with its own density and nickel controls.

**Density.** The tantalum twin of our grade, with the same atomic percentages, measured 7.20 g/cm³ [3, 3:47–48 and table at 4:4–7]. Swapping 4.5 at% Ta for Nb at equal atomic volume (**ASSUMED**) lowers the mean atomic mass from 44.13 to 40.17 g/mol, so 7.20 × 40.17 / 44.13 = 6.55. Mixing the four powders by volume gives 6.53, with ASSUMED densities of 5.1, 7.8, 15.6 and 8.9 g/cm³.

**Composition check.** The powder charge gives 37.2 at% Ti, 4.5 Nb, 3.5 W and 9.7 Co, close to the patent's nominal values. It also gives C/(C+N) = 0.65. The example prints 0.62 as N/(N+C) [1, 5:5], while the patent's general range and its second alloy use C/(C+N) [1, 3:9 and 7:27]. We read 0.62 as C/(C+N). The specification must settle this value.

## Routes

| Route | Evidence | Decision |
| --- | --- | --- |
| **Wet milling, spray drying, die pressing, dewaxing, sintering under controlled gas** | Producer patents with worked examples [1–4]. The patent's commercial comparison grade was made the same way [1, 5:36–40] | **First model** |
| The same, finished by sinter-HIP (gas pressure in the sintering furnace) | An outgassing study states that most industrial cermet processes include a hot isostatic pressing step [5, §4]. Laboratory example: 1510 °C, 60 min, 5 MPa argon, 99.8% dense [6, methods and results] | Main variant. Gas and power demand **OPEN** |
| Vacuum sintering only | Laboratory: 1400 °C for 80 min was the best of five cycles [7, abstract] | Not selected. Nitrogen loss can leave pores [5, §4] |
| Cold isostatic pressing | No cermet insert example found | Not selected. Gives no net shape for small holed inserts (our judgement) |
| Extrusion | Named as an option beside press moulding by a cermet producer [8, 11:24–26] | For rods, not for inserts |
| Injection moulding | No open cermet plant data found | Not selected. Evidence **OPEN** |
| Spark plasma sintering | Laboratory: 7 g charge in a graphite die [9, methods]; best at 1450 °C, 25 MPa, 16 min [9, abstract] | Rejected: no production evidence found |

**Scale.** Kyocera sells cermets for cutting tools, wear-resistant tools and sliding parts [S1]. The page gives no plant size, recipe or process. Cermet inserts are therefore commercial, but **plant scale is OPEN**.

## Basis and boundary

- **Functional unit:** 1 t of accepted, as-sintered, uncoated inserts at the plant gate.
- **Pieces:** a TNMG1604 insert has nominal dimensions of 9.525 mm inscribed circle, 4.76 mm thickness and 3.81 mm hole (**ASSUMED**). Ignoring corner radii and chip grooves, that is 0.507 cm³ or 3.32 g, hence about 301,000 inserts per tonne (*calculated*).
- **Capacity:** 50 t/a, or about 15 million inserts, over 300 days (both **ASSUMED**).
- **Inside:** weighing, wet milling, spray drying with solvent recovery, pressing, dewaxing, sintering, inspection, dust filters and off-gas treatment.
- **Outside, upstream:** production of all powders, PEG, ethanol and gases.
- **Outside, downstream:** grinding, edge treatment, coating, packing, tool use and scrap refining. The patent applies an edge treatment after sintering [1, 5:16–17]; its losses are not counted here.

## Process steps

| Step | Conditions from open sources | For the model |
| --- | --- | --- |
| 1. Wet milling | 50 h in a ball mill, in ethanol/water 90/10, for a TiC-based cermet [4, 6:55–59] | Attritor option [4, 6:2–4]; its time is **OPEN**. PEG 2 wt% of powder, from the 1–2 wt% in [10, 5:36 and table at 6:6] |
| 2. Spray drying | Hot gas, for instance nitrogen [4, 6:7–12] | Closed nitrogen loop. Temperatures **OPEN** |
| 3. Pressing | 130 MPa [2, 5:23–25]; 98 MPa in a second producer's examples [8, 19:61–62] | 130 MPa |
| 4. Dewaxing | In hydrogen below 350 °C [2, 5:25–27; 11, 4:46–48] | Same furnace. Time and gas flow **OPEN** |
| 5. Sintering | See the cycle below | N₂-CO-Ar at 8 mbar [11, 4:56–64] |
| 6. Inspection | Size, porosity, magnetic values | Limits **OPEN** |

**Shrinkage.** A related Ti-W-C-N-Co insert shrank about 5% in length by 1200 °C, 11% by 1350 °C and 18% by 1400 °C, when it was nearly at its final size [2, 6:15–24]. With 18% (**ASSUMED** for our grade), the pressed part has a relative density of 0.82³ = 0.55. That is about 3.6 g/cm³ without the PEG (*calculated*).

**Furnace cycle.** The base patent refers to EP 1 052 297 for sintering [1, 5:15]. Its US family member gives the cycle for the tantalum twin [11, 4:44–67]:

| Segment | Rate or hold | Time, min (*calculated*) |
| --- | --- | ---: |
| 350 to 1050 °C, vacuum | 10 °C/min | 70 |
| 1050 to 1300 °C, vacuum | 2 °C/min | 125 |
| 1300 °C, vacuum | hold | 30 |
| 1300 to 1480 °C, gas mixture from 1310 °C | 2 °C/min | 90 |
| 1480 °C, 29.2% CO, 12.5% N₂, rest Ar (by volume) | hold | 90 |
| 1480 to 1200 °C, gas mixture | 35 °C/min | 8 |
| **Total without dewaxing and final cooling** | | **413 (6.9 h)** |

**Gas control is the key difference from hard metal.** Oxides in the powder react with carbon and leave as CO. The carbonitride releases nitrogen as the temperature rises, which can leave pores [5, §4]. In a comparative test with too high a CO and N₂ pressure, gas was trapped and the core stayed porous [2, 6:44–61]. The gas pressures also control how evenly cobalt is spread [2, 6:30–42].

## Material balance

The rates below are **ASSUMED**, except the oxygen data:

- 5% of the dried powder becomes green scrap or fines and returns to the mill.
- 3% of the sintered inserts are rejected and leave for recycling.
- 1% of the mill discharge is caught as dust and leaves for recycling.
- The powder charge holds 0.55 wt% oxygen and the sintered part 0.10 wt%. A CC BY study reports 0.5–0.6 wt% in the starting powder and less than 0.1 wt% after heating, for a Ti(C,N)-Co/Ni model alloy [5, §3.1]. Applying this to our grade is **ASSUMED**.

**Loss as CO.** Removing 0.45 wt% oxygen takes 0.45 × 12.011 / 15.999 = 0.338 wt% carbon, so the part loses 0.788% of its mass. Nitrogen loss is left out (**OPEN**).

| Step | Arithmetic | kg |
| --- | --- | ---: |
| Sintered inserts before inspection | 1000 / 0.97 | 1030.93 |
| Pressed inserts, without PEG | 1030.93 / (1 − 0.00788) | 1039.11 |
| Dried powder | 1039.11 / 0.95 | 1093.80 |
| Mill discharge | 1093.80 / 0.99 | 1104.85 |
| Returned green scrap | 1093.80 − 1039.11 | 54.69 |
| **Fresh powder** | 1104.85 − 54.69 | **1050.16** |

**PEG.** 2 wt% on powder puts 20.78 kg into the furnace and 0.22 kg into the dust. Returned scrap brings its own PEG back.

**Milling liquid.** The amount per kg of cermet powder is **OPEN**. We hold the liquid-to-solids volume ratio of the [cemented carbide brief](1609-cemented-carbides.md), which uses 0.3 L/kg for a powder of about 14.9 g/cm³ (density **ASSUMED**): 0.3 × 14.9 / 6.55 = 0.68, rounded to 0.7 L/kg. That gives 773 L or 634 kg per tonne, at 0.82 kg/L (**ASSUMED**). With 95% recovery (**ASSUMED**) and the 90/10 ratio read as mass (**ASSUMED**), the make-up is 28.54 kg ethanol and 3.17 kg water.

**Overall balance, kg per 1000 kg of accepted inserts** (*calculated*)

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Ti(C,N) powder | 594.39 | Accepted inserts | 1000.00 |
| NbC powder | 122.87 | Sintered rejects, to recycling | 30.93 |
| WC powder | 182.73 | Filter dust, to recycling | 11.05 |
| Cobalt powder | 150.17 | CO from oxide reduction | 8.19 |
| PEG | 21.00 | PEG vapour and fragments, to oxidiser | 20.78 |
| | | PEG with the dust | 0.22 |
| Ethanol and water make-up | 31.71 | Ethanol and water losses | 31.71 |
| **Sum** | **1102.87** | **Sum** | **1102.88** |

The 0.01 kg difference is rounding. The table closes by construction, because every stream follows from the chosen rates. It shows consistent arithmetic, not a measured yield. Process gases, moisture, nitrogen loss and wear of the milling balls are left out. Wear of WC-Co balls would add tungsten and cobalt.

**Sensitivity to scrap** (all rates **ASSUMED**, dust held at 1%):

| Green scrap | Sintered rejects | Fresh powder, kg/t |
| ---: | ---: | ---: |
| 2% | 1% | 1,029 |
| **5%** | **3%** | **1,050** |
| 10% | 5% | 1,073 |

Green scrap changes the milling load far more than the powder purchase, because it returns to the mill.

**Furnace load.** 50 t/a over 300 days with 3% rejects is 172 kg of inserts a day. One charge per furnace and day is **ASSUMED**, so furnace count depends on the charge mass, which is **OPEN**.

## Energy

No open energy figure for a cermet line was found. The only step values are for solid WC-Co milling tools made in Germany [12, Table 1]. They are used here as an **ASSUMED proxy**:

| Step | Proxy, kWh/kg [12, Table 1] | Applied to, kg | kWh per tonne |
| --- | ---: | ---: | ---: |
| Powder milling | 2.00 | 1,104.85 | 2,210 |
| Forming (extrusion value) | 0.30 | 1,039.11 | 312 |
| Sintering | 4.01 | 1,030.93 | 4,134 |
| **Sum** | | | **about 6,660** |

- **Sintering energy is OPEN and could be much higher.** A furnace is filled by volume, and a cermet has under half the density of hard metal. If energy scales with volume, sintering takes 4,134 × 14.5 / 6.55 = 9,150 kWh/t (hard-metal density **ASSUMED**).
- **Electricity or primary energy is unclear.** The paper calculates with a primary energy factor of 1.8 [12, §1] but does not say whether Table 1 includes it. See the [cemented carbide brief](1609-cemented-carbides.md) for this and other limits of the data.
- **Drying is not in the proxy.** Evaporating 571 kg ethanol and 63 kg water takes about 190 kWh/t of latent heat, at 0.92 and 2.44 MJ/kg (**ASSUMED**). Gas heating, fans and the condenser come on top.

## Emissions, hazards and end of life

**Not assessed** beyond this list.

- **Cobalt dust.** The US limit for cobalt metal, dust and fume is 0.1 mg/m³ [13]. The lower EU limits are recorded in the [cemented carbide brief](1609-cemented-carbides.md). Weighing, mill charging, dryer discharge, pressing and dust filters need enclosure. Measured levels in cermet plants are **OPEN**.
- **Fine powders.** Dust explosion data for Ti(C,N), NbC and cobalt powders are **OPEN**.
- **Furnace gases.** Hydrogen and CO are flammable, and CO is toxic. Changing from hydrogen to vacuum and to the CO mixture needs purging and interlocks.
- **CO₂.** Full oxidation of the PEG in the furnace gives 41.5 kg CO₂ per tonne (as C₂H₄O units), and of the CO from oxide reduction 12.9 kg (*calculated*). CO from the gas mixture and its flow are **OPEN**.
- **Solvent.** The dryer handles flammable ethanol vapour and must stay inert.
- **Recycling.** Cermet scrap should be kept apart from hard metal: its nitrogen survives hard-metal recycling and can make the product unsuitable [14, 2:11–20]. The yield of a separate cermet route is **OPEN**. Rejects and dust leave the boundary without credit.

## Links to the library

- **[Cemented carbides, #1609](1609-cemented-carbides.md)** covers WC with 6 wt% cobalt. The two lines share mills, dryer and presses. This brief differs in the hard phase, a density less than half as high, more solvent and furnace volume per tonne, and a sintering gas that must balance both nitrogen and CO. One process with a grade switch would hide these differences. Shared unit models are sensible.
- **Tungsten:** [tungsten concentrate, #800](800-tungsten-concentrate.md) stops before carbide. Carburisation belongs to [#887](https://github.com/ChemE-as-Code/process-library/issues/887) and [#1263](https://github.com/ChemE-as-Code/process-library/issues/1263).
- **Cobalt:** [cobalt refining, #776](776-cobalt-refining.md) makes sulfate, with metal as a variant. Conversion to fine powder is missing.
- **Niobium:** [ferroniobium, #785](785-ferroniobium.md) is not a source of NbC powder.
- **Other ceramics:** `silicon-carbide-1`, `alumina-1` and [technical ceramics, #782](782-technical-ceramics.md) make other materials and supply no feed here.
- **Gases:** `hydrogen-1` can supply hydrogen and `asu-1` nitrogen. `asu-1` has no argon column.
- **Issues:** [#1184](https://github.com/ChemE-as-Code/process-library/issues/1184) covers ceramic-metal systems in general and [#1220](https://github.com/ChemE-as-Code/process-library/issues/1220) powder metallurgy.

**Life cycle inventory gaps.** The open background has cobalt, tungsten, niobium, titanium and argon. It has **no Ti(C,N), NbC, WC or fine cobalt powder**. Ti(C,N) is 57% of the charge, so its synthesis is the first gap to close. Metal entries must not stand in for these powders without the carburising or nitriding step.

## Open points

| Gap | Needed for |
| --- | --- |
| Output, yield and scrap rates of a cermet plant | Capacity, material balance |
| Metered furnace energy with charge mass, cycle and gas flows | Energy, furnace count |
| Measured density, C/(C+N) and oxygen of the selected grade | Specification, carbon control |
| Nitrogen loss and carbon correction in sintering | Balance, porosity |
| Milling liquid per kg, milling energy and ball wear | Solvent loop, composition |
| Dewaxing time, hydrogen flow and PEG breakdown products | Off-gas treatment |
| Production routes for the powders, Ti(C,N) first | Life cycle result |
| Grinding loss for inserts | Finished-tool case |

**Next step:** a block flow diagram with this balance as its stream table, after a producer confirms scrap rates and furnace loading.

**Questions for the reviewer:** cobalt-only or cobalt-nickel binder; as-sintered inserts as the functional unit; 50 t/a.

## Source register

All sources were read online on 2026-12-29 in the parts named. Only facts are used, in our own words. No text passage, table or figure is copied. The USPTO states that patent text is typically free of copyright. Patents serve as technical literature; freedom to operate was not assessed.

1. Sandvik, [US 7,157,044 B2](https://patents.google.com/patent/US7157044B2/en), Ti(C,N)-(Ti,Nb,W)(C,N)-Co alloy for finishing and semifinishing turning cutting tool applications, 2007. **Base recipe.**
2. Sandvik, [US 5,976,213 A](https://patents.google.com/patent/US5976213A/en), Titanium-based carbonitride alloy with improved thermal shock resistance, 1999. Pressing, dewaxing, shrinkage, gas control.
3. Sandvik, [US 6,344,170 B1](https://patents.google.com/patent/US6344170B1/en), Ti(C,N)-(Ti,Ta,W)(C,N)-Co alloy for general finishing cutting tool applications, 2002. Example 1: density of the tantalum grade.
4. Sandvik, [US 8,968,642 B2](https://patents.google.com/patent/US8968642B2/en), Cermet body and a method of making a cermet body, 2015. Milling and drying, for a TiC-based grade.
5. V. Schwarz, F. Scagnetto, W. Lengauer, [Sintering of Ti(C,N)-WC/Mo₂C-(Ta,Nb)C-Co/Ni Cermets Investigated by CO and N₂ Outgassing](https://doi.org/10.3390/met9040427), *Metals* 9 (2019) 427. CC BY 4.0. Laboratory.
6. N. Lin, Y. He, X. Kang, [Enhanced Interface Structure and Properties of Titanium Carbonitride-Based Cermets with the Extra Solid Phase Reaction](https://doi.org/10.3390/ma10091090), *Materials* 10 (2017) 1090. CC BY. Laboratory.
7. K. Ji, Y. Meng, F. Wang, Y. Li, [Influence of Sintering Process on Microstructure and Mechanical Properties of Ti(C,N)-Based Cermet](https://doi.org/10.3390/ma13183938), *Materials* 13 (2020) 3938. CC BY. Laboratory.
8. Kyocera, [US 7,413,591 B2](https://patents.google.com/patent/US7413591B2/en), Throw-away tip and cutting tool, 2008. Shaping options and pressing pressure for TiCN cermet inserts.
9. M. Qiao, Z. Zhao, G. Zhang, H. Zheng, [Effects of Mo₂C on Microstructures and Comprehensive Properties of Ti(C,N)-Based Cermets Prepared Using Spark Plasma Sintering](https://doi.org/10.3390/molecules30030492), *Molecules* 30 (2025) 492. CC BY. Laboratory.
10. Huazhong University of Science and Technology, [US 9,222,153 B2](https://patents.google.com/patent/US9222153B2/en), Ti(C,N)-based cermet with Ni₃Al and Ni as binder and preparation method thereof, 2015. Used for the PEG charge only.
11. Sandvik, [US 6,290,902 B1](https://patents.google.com/patent/US6290902B1/en), Method for producing Ti(C,N)-(Ti,Ta,W)(C,N)-Co alloys for cutting tool applications, 2001. Family member of EP 1 052 297. **Furnace cycle.**
12. B. Denkena, B. Bergmann, T. Geschwind, L. Luthe, [Advancing Sustainable Manufacturing for Cutting Tools](https://doi.org/10.3390/jmmp10040140), *J. Manuf. Mater. Process.* 10 (2026) 140. CC BY. Hard metal, not cermet.
13. US OSHA, [29 CFR 1910.1000](https://www.ecfr.gov/current/title-29/section-1910.1000), Table Z-1. US government text.
14. Sandvik, [US 9,770,720 B2](https://patents.google.com/patent/US9770720B2/en), Method for sorting a collection of bodies comprising cemented carbide bodies and non-cemented carbide bodies, 2017.

**Product evidence only, no values used:** [S1] Kyocera Fineceramics Europe, [Cermets](https://www.kyocera-fineceramics.de/en/materials/cermets), product page.

**Pointer, not read here:** [Ceramics, Ceramic-Metal Systems](https://doi.org/10.1002/14356007.a06_055), Ullmann's Encyclopedia, known only through the notes in the issue. It supplies no number.

Atomic masses come from the Python package `chemicals` 1.5.2 (MIT licence).
