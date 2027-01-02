---
stage: design-brief/v1
issue: 1183
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: out-of-taxonomy
family_note: medical devices
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: present
---
# Bioceramics: zirconia-toughened alumina femoral heads

**Unreviewed discovery brief for [#1183](https://github.com/ChemE-as-Code/process-library/issues/1183) under [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** No process ID is reserved. Calculation maturity and review are **not assessed**.

**ASSUMED** marks our own choices, *calculated* marks values derived here, and **OPEN** marks what no source gave. Numbers in brackets point to the [source register](#source-register).

## Answer

- **Product:** the ceramic ball of an artificial hip joint, made of alumina toughened with zirconia (ZTA). It is sold as a finished, inspected part to the implant maker.
- **Route:** press oxide powder, turn the soft blank, sinter, densify by hot isostatic pressing (HIP), grind, polish, inspect every part.
- **Plant record:** a 2024 permit report in Suzhou plans **40 t of oxide powder a year for 500,000 parts** (1, printed pp. 43 and 78). That is 80 g of powder per part (*calculated*). These are planned figures, not output.
- **Balance:** **1,099 kg of oxide powder per tonne of heads** (*calculated*). The largest loss, 67 kg of grinding swarf, rests on an **ASSUMED** grinding allowance.
- **Deployment:** CeramTec in Germany stated in 2014 that it makes **more than one million** hip components a year (2, p. 13).
- **Main gap:** energy. No furnace or HIP figure was found, and the permit's electricity figure looks low.
- **Recommendation:** keep **P3**. The tonnage is small, and the library has no zirconia or medical-grade alumina powder to feed the process.

## Which bioceramic

| Member of the class | Factory step | Evidence found | Decision |
| --- | --- | --- | --- |
| **ZTA femoral head** | Forming, sintering, HIP, grinding | Producer output (2), plant feed and part count (1), sold composition (3) | **Selected** |
| ZTA cup insert | Same line | 150,000 of the 500,000 parts in the permit (1, p. 43) | Same process, different shape |
| Pure alumina head | Same steps, one oxide | No plant balance found | Variant |
| Yttria-zirconia head | Same family of steps | A Chinese product was registered in November 2024 (4). No plant balance found | Variant. Powder and firing overlap with [#945](945-dental-materials.md) |
| Hydroxyapatite powder | Precipitation, drying, calcining | Merz Biomaterials offers grams to metric tons (5). No plant balance found | Best second choice: it is real chemistry and could use `lime-1` and `phosphoric-acid-1` |
| Hydroxyapatite coating | Plasma spraying onto a metal stem | Customers of (5) use its powder this way. Spray yield **OPEN** | Separate surface-treatment process |
| Bone cement powder, bioactive glass | Blending; melting or sol-gel | Plant scale **OPEN**, not searched further | Not taken |

The Ullmann chapter (6) was used only through the scope notes in #1183, to list the class. No value comes from it.

## Product and boundary

| Item | Choice |
| --- | --- |
| Composition | 82 vol% alumina, 17 vol% yttria-stabilised zirconia, 0.5 vol% each of chromium and strontium oxide, as reported for BIOLOX delta heads (3, section 2) |
| By mass | About 23.5% zirconia (*calculated*, with the additives counted as alumina) |
| Density | 4.32 g/cm³ (*calculated* from 3.98 for alumina and 5.98 for zirconia powder in 7, table 1) |
| Reference piece | 36 mm head, short neck, 12/14 taper bore. FDA lists 32 and 36 mm heads with this taper (8, p. 2) |
| Piece mass | **72 g** (*calculated*). Geometry **ASSUMED**: a ball cut flat 7.2 mm below its centre, with a 13 mm bore 19 mm deep |
| Functional unit | **1,000 kg of accepted heads**, about 13,900 pieces (*calculated*) |
| Acceptance | Every part is inspected. Strength, roundness and roughness limits are **OPEN**: ISO 6474-2 was not read |

| Stage | Inside | Outside |
| --- | --- | --- |
| Supply | Receiving press-ready alumina and zirconia powders | Making, wet milling and spray drying the powders |
| Shaping | Dry mixing, isostatic pressing, turning | Making moulds and tools |
| Heat treatment | Binder burnout, sintering, HIP, re-oxidation in air | Argon supply |
| Finishing | Grinding, polishing, laser marking, washing, proof test, inspection, packing | Metal stem, liner band, sterilisation, surgery |
| Waste | Dust filters, oil-mist filters, wash-water evaporator | Off-site treatment of coolant, oil and residue |

There is no saleable co-product. Whether scrap can return to a medical-grade powder is **OPEN**.

**Where the powder is mixed matters.** CeramTec's patent mills the oxides in water and spray dries them (9, para. 27, p. 5:41–51). The Suzhou report lists powder mixing with a small dust emission (1, p. 78), and its water balance shows no water for a slurry (1, p. 56). So the boundary here starts at press-ready powder.

```text
 alumina + zirconia --> [dry mix] --> [isostatic press] --> [turn soft blank] --> turnings, dust
 powder with binder                                                |
                                                                   v
 burnt binder <-- [burnout and sinter in air] --> [HIP in argon] --> [re-oxidise in air]
                                                                   |
                                                                   v
 waste coolant, swarf, oil <-- [grind and polish] --> [laser mark] --> [wash]
                                                                   |
                                                                   v
                  rejects <-- [proof test, dye check, inspect] --> [clean, pack] --> FEMORAL HEADS
```

## Evidence for each step

| Step | What a source says | What stays open |
| --- | --- | --- |
| Order of steps | CeramTec: mill, spray dry, press, turn, pre-fire, HIP, fire in air, grind and polish, temper (9, para. 27, p. 5:38 to p. 6:12) | This patent covers a related ZTA. It does not say it is the recipe of the sold head |
| Press | Axial or isostatic (9, para. 27, p. 5:55). In Suzhou the pressing coolant circulates in a sealed pressure vessel and does not touch the blank (1, p. 92), which fits isostatic pressing (our reading) | Pressure, cycle time |
| Turn | The blank is cut close to its final shape, allowing for shrinkage (9, para. 27, p. 5:57–58) | Turning loss at a plant with recycling |
| Sinter | Pre-fire to about 98% of full density, until the remaining pores are closed (9, para. 27, p. 6:1–2). Laboratory ZTA: 1,450–1,600 °C for 2 h in air, heated at 3 K/min (7, section 2.2 and tables 2–4) | Plant temperature and cycle |
| HIP | About 1,200 atmospheres and above 1,400 °C for medical ceramics (10, section 2.3). Laboratory ZTA: 1,300 °C, 200 MPa, 2 h in argon (7, section 2.3) | Whether Suzhou uses HIP: its process section is redacted |
| Grind and polish | Diamond grinding, then polishing. A hip part can need up to 60 machining steps (11, "Manufacturing techniques") | Stock removed |
| Inspect | A fluid pressurises the taper bore. 100% of the parts can be tested without destroying them (10, section 2.3) | Proof-test reject rate |

Laboratory conditions in (7) are for slip-cast cutting tools. They show that the material densifies, not how a head is fired.

**Shrinkage.** Pressed laboratory alumina-zirconia bars had 48–52% of full density (12, section 2). From an **ASSUMED** 50% to full density, the linear shrinkage is 1 − 0.50^(1/3) = **20.6%** (*calculated*; 19.6–21.7% over that range). A fired ball of 36.5 mm therefore starts as a turned blank of about 46 mm.

## Balance

### What the plant record shows

The Suzhou plant is planned for 350,000 heads and 150,000 inserts a year, 28 to 40 mm (1, p. 43). All solids below are in tonnes a year.

| Item | t/a | Source |
| --- | ---: | --- |
| Alumina and zirconia powder used | 40 | (1, p. 78) |
| Turnings | 1 | (1, p. 113), company estimate |
| Dust caught in filters | 0.071 | *calculated* from the capture and filter rates in (1, p. 78) |
| Dust released indoors | 0.025 | (1, pp. 77–78) |
| Rejects at the dye check | 0.039 | (1, p. 113), about 1 in 1,000 |
| **Left as product, at most** | **38.9** | *calculated* by difference |

This leaves 78 g per part. Our 28 to 40 mm heads weigh 28 to 103 g (*calculated*), so the record is plausible in size. Three cautions apply:

- **Grinding swarf is missing.** The waste coolant is listed as coolant and water only (1, p. 92). The 38.9 t is therefore an upper limit.
- **Its filter dust does not add up.** The report prints 0.0857 t of filter dust (1, p. 113), but its own rates give 0.071 t.
- **Turnings of 2.5% look low** for parts cut from a pressed blank. See the sensitivity below.

### Reference balance per tonne of heads

- **From the permit:** turnings, dust and reject rates.
- **ASSUMED:** 0.25 mm ground off every surface, and 3 kg of binder per 100 kg of oxide, the same as in [#945](945-dental-materials.md).

| In | kg | Out | kg | Basis |
| --- | ---: | --- | ---: | --- |
| Oxide powder | 1,098.52 | Accepted heads | 1,000.00 | Functional unit |
| Binder | 32.96 | Rejects | 1.00 | 0.1% of tested parts |
| | | Grinding swarf, dry | 67.43 | 6.3% of the fired part |
| | | Turnings, oxide | 27.46 | 2.5% of the powder |
| | | Dust caught, oxide | 1.95 | 0.071 / 40 |
| | | Dust released, oxide | 0.68 | 0.0248 / 40 |
| | | Binder in turnings and dust | 0.90 | 3% of these |
| | | Binder burnt | 32.05 | Rest of the binder |
| **Total** | **1,131.48** | **Total** | **1,131.47** | |

**Closure residual: 0.01 kg, from rounding.** The powder demand is worked back from the product, so closure checks our arithmetic only. The powder is about 840 kg of alumina with its additives and 259 kg of stabilised zirconia. Moisture, combustion air and gas uptake are left out.

With this swarf loss, 40 t of powder would give 36.4 t of parts, or 73 g each (*calculated*).

| Case, one change at a time | Oxide powder, kg | Swarf, kg |
| --- | ---: | ---: |
| Reference | 1,099 | 67 |
| 0.1 mm ground off | 1,057 | 27 |
| 0.5 mm ground off | 1,168 | 135 |
| 5% rejected | 1,155 | 71 |
| 10% rejected | 1,219 | 75 |
| 25% of the powder lost as turnings | 1,429 | 67 |

All changed inputs are **ASSUMED**. Turning losses matter most, so ask a producer for them first.

### Water and waste

*Calculated* from the permit, per tonne of its 38.9 t. Real figures per tonne would be higher, because that tonnage is an upper limit.

| Flow | Plant, t/a | Per tonne | Source |
| --- | ---: | ---: | --- |
| Process water | 861.8 | 22.2 t | (1, p. 56) |
| Of which rinsing after the dye check | 600 | 15.4 t | (1, p. 56) |
| Evaporator residue, hazardous waste | 48.7 | 1.25 t | (1, p. 114) |
| Waste coolant, two streams | 9.28 | 0.24 t | (1, p. 113) |
| Waste polishing oil | 0.589 | 0.015 t | (1, p. 113) |

Most of the water washes off inspection dye, not ceramic. The plant evaporates its dirty wash water and sends the clean condensate to the sewer (1, p. 98).

## Energy

- **Plant electricity:** 500,000 kWh a year is planned (1, p. 41), or **12.9 kWh per kg** of the 38.9 t and 1 kWh per part (*calculated*).
- **Do not design with it.** Over 7,200 h (1, p. 57) it averages 69 kW for the whole plant. The listed air compressor delivers 12.6 m³/min (1, p. 41). At an **ASSUMED** 6.5 kW per m³/min it would alone draw 82 kW at full load. Furnaces, grinders and clean rooms come on top.
- **Heat floor:** warming the ceramic from 25 to 1,450 °C once takes about 0.44 kWh/kg, with an **ASSUMED** mean heat capacity of 1.1 kJ/(kg K). Sintering, HIP and re-oxidation each need a heating. Furnace walls and supports are not included.
- **OPEN:** sintering, HIP and grinding electricity, argon per HIP cycle, and how much argon is recovered.

The kiln data in [#782](782-technical-ceramics.md) are for large gas-fired porcelain kilns. The sintering data in [#1609](1609-cemented-carbides.md) are for vacuum furnaces. Neither fits this electric air furnace, so no proxy is used.

## Deployment

| Evidence | What it shows | What it does not show |
| --- | --- | --- |
| CeramTec, 2014 review (2, pp. 13 and 15) | More than one million components a year; Marktredwitz plant enlarged in 2014 | Tonnes, or the split between heads and inserts |
| CeramTec website (13) | More than 28 million components made to date | A current yearly rate |
| FDA approval P150030, October 2016 (8, pp. 1–2) | A US-approved hip system uses heads made of BIOLOX delta | Output, or how the heads are made |
| Suzhou Chentai permit report, October 2024 (1) | Planned capacity of 500,000 parts a year | Approval, start-up or output |
| Park operator's article, November 2024 (14) | States that the Suzhou line is built | A December 2024 article says new funds will build the line (15). Status **OPEN** |

One million parts at 72 g would be about 72 t a year (*calculated*). This is an illustration, since the size mix is unknown.

The recipe evidence (7, 9, 12) and the output evidence (2) come from different sources. No source gives the conditions, yield and output of one plant together.

## Library crosswalk

Checked in `processes/`, `coverage.yaml`, `chemicals/chemicals.yaml`, `lci/` and `docs/discovery/` on 30 December 2026. No library process or brief makes ceramic implants.

| Library item | What it means here |
| --- | --- |
| `alumina-1` | Makes smelter-grade alumina. Medical-grade, sub-micrometre powder needs purification and milling that no library process covers |
| `quartz-sand-1` | No link. Silica is not an ingredient |
| [Dental zirconia blanks, #945](945-dental-materials.md) | Closest neighbour. Shares pressing, burnout and the missing zirconia powder. It stops at a porous blank; this product is fully dense, HIPed and ground |
| [Technical ceramics, #782](782-technical-ceramics.md) | Clay-based porcelain, extruded wet and fired once in gas. Shares the shrinkage method only |
| [Cemented carbides, #1609](1609-cemented-carbides.md) and [cermets, #962](962-cermets.md) | Also press, sinter and grind, but with a metal binder that melts, and no firing in air |
| Zirconium compounds, #1270 | Should supply yttria-stabilised zirconia powder |
| `asu-1` and `argon` in `lci/open/steel-feeds.yaml` | `asu-1` has no argon column. The open record can stand in |
| `zircon-sand` and `zirconium` in `lci/open/metals-alloys.yaml` | Ore and metal. Neither is a proxy for zirconia powder |
| `lime-1`, `phosphoric-acid-1` | Feeds for the hydroxyapatite route, not for this one |

## Safety

**Not assessed.** Points to start from:

- HIP holds argon at high pressure and temperature. The stored energy, and the risk of suffocation from a leak, need a study.
- The permit lists fine oxide dust, oil mist and hazardous waste coolant (1, pp. 63–65). Exposure at the machines is **OPEN**.
- Binder fumes and their flammable limits are **OPEN**, because the binder is not named.

## Open points

1. Turning loss, grinding stock and proof-test rejects at a running plant.
2. Furnace and HIP load, cycle and electricity. Argon use.
3. Binder type and amount, and the powder supplier's specification.
4. Inventory for medical-grade alumina and stabilised zirconia powder.
5. Whether the Suzhou plant was approved, started and uses HIP.

**Next step:** look for the acceptance report of the Suzhou plant, which should give measured output, power and waste. Do not open a process folder before point 4 has a source.

## Source register

Facts are restated in our own words, and no table, figure or text is reproduced. "No open licence" means that none was found; only single facts are used from those sources. Chinese and German sources were read in the original. All were read on 30 December 2026.

1. [Environmental report for a medical ceramic materials project](http://www.sz-epia.cn/UpLoad/202410/2024101752891945.pdf), Suzhou Chentai New Materials Technology, October 2024. Printed page numbers (PDF page minus 4). The published copy hides the main raw materials, the main equipment and the process description. The site's security certificate had expired, so the link uses http. No open licence.
2. [Annual review 2014](https://www.ceramtec-group.com/fileadmin/user_upload/Corporate/06_About_Us/01_Investor_Relations/IR_Portal/Annual_Reports/Annual_review_2014.pdf), CeramTec. Company statement. No open licence.
3. Pezzotti et al., [In Vitro versus In Vivo Phase Instability of Zirconia-Toughened Alumina Femoral Heads](https://doi.org/10.3390/ma10050466), *Materials* 10 (2017) 466. CC BY 4.0. A second paper gives [17% zirconia with 3% strontium aluminate and 0.6% chromium oxide](https://doi.org/10.3390/ma13020350) (Tateiwa et al., *Materials* 13 (2020) 350, section 2.1, CC BY 4.0).
4. [Report on the registration of a zirconia femoral head](https://news.cnpowder.com.cn/80239.html), China Powder Network, 23 November 2024. Trade news. No open licence.
5. [Merz Biomaterials](https://merzbiomaterials.com/), home page. Company statement. No open licence.
6. [Ceramics, Bioceramics](https://doi.org/10.1002/14356007.p06_p01), *Ullmann's Encyclopedia of Industrial Chemistry*. Licensed. Classification only, from the notes in #1183.
7. Thakur et al., [Optimizing woodcutting with zirconia-toughened alumina](https://doi.org/10.1016/j.heliyon.2025.e41785), *Heliyon* 11 (2025) e41785. CC BY 4.0. Laboratory cutting tools.
8. US FDA, [Summary of Safety and Effectiveness Data, P150030](https://www.accessdata.fda.gov/cdrh_docs/pdf15/P150030b.pdf), 2016. US government publication.
9. [EP 2 513 010 B1](https://data.epo.org/publication-server/rest/v1.2/patents/EP2513010NWB1/document.html), CeramTec. In German. Paragraph 27, **page 5, line 38 to page 6, line 12** of the [printed patent (PDF)](https://data.epo.org/publication-server/rest/v1.2/patents/EP2513010NWB1/document.pdf). The patent is printed in one full-width text column without column numbers, so the exact place is given as page:line, counted with the printed line numbers in the margin. No open licence for the text.
10. Kurtz, [Ceramics encyclopedia, chapter 2](https://biomed.drexel.edu/orthoceramics/Encyclopedia/chapter2.html), Drexel University Implant Research Center, 2020. No open licence.
11. Turger et al., [Manufacturing conditioned roughness and wear of biomedical oxide ceramics](https://doi.org/10.1186/1475-925X-12-84), *BioMedical Engineering OnLine* 12 (2013) 84. CC BY 2.0.
12. Naglieri et al., [Elaboration of Alumina-Zirconia Composites](https://doi.org/10.3390/ma6052090), *Materials* 6 (2013) 2090. CC BY 3.0.
13. CeramTec, [The Manufacturing of BIOLOX Ceramics](https://www.ceramtec-medical.com/en/biolox/bioloxr-basics/the-manufacturing-revolution-of-bioloxr). Undated company statement. No open licence.
14. [Article on Suzhou Chentai](https://bydrug.pharmcube.com/news/detail/46d4a4bf4ff9c13722a5f0838aaffcce), Medpark, 22 November 2024. Promotional. No open licence.
15. [Article on Suzhou Chentai's funding](https://news.qq.com/rain/a/20241216A05GBF00), Tencent News, 16 December 2024. No open licence.
