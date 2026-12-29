# Colloids: 30% colloidal silica sol from sodium silicate

**Unreviewed discovery brief for [#927](https://github.com/ChemE-as-Code/process-library/issues/927) under tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** Priority P3. No process ID is reserved. Calculation maturity: **not assessed**.

**Recommendation: model a sodium-stabilised silica sol with 30% SiO₂ by mass and particles of about 12 nm.** "Colloids" is a state of matter, not a product, so this brief picks one colloid that is sold by the tonne. The plant buys solid sodium silicate, swaps its sodium for hydrogen on an ion exchange resin, grows the silica into particles and concentrates the sol by ultrafiltration. The functional unit is **1,000 kg of sol as sold, holding 300 kg of SiO₂**.

**Main results** (per 1,000 kg of sol, scaled from the permit report of a Chinese project [1] unless stated):

- **Sodium silicate: 414 kg of solid glass.** 94% of its silica reaches the product.
- **Acid: 168 kg of HCl and 18 kg of H₂SO₄**, both as pure acid. That is 1.6 times what the sodium in the silicate needs.
- **Salt: about 300 kg of dissolved salt leaves in 25 m³ of waste water.** It weighs as much as the silica in the product, so it belongs in the first flowsheet.
- **Water removed: 5,000 kg** (*calculated*), to go from 5% to 30% SiO₂.
- **Energy: about 2.4 t of steam and 506 kWh of electricity.** A second project claims far less electricity. The gap is not explained.

Numbers in brackets point to the [source register](#source-register). **ASSUMED** marks our own choices, *calculated* marks our arithmetic, and **OPEN** marks missing data. Page numbers are those printed in the reports. Percentages are by mass and tonnes are metric.

## Product

| Item | Reference case | Basis |
| --- | --- | --- |
| Solids | 30% SiO₂ | Our choice. A named commercial grade, LUDOX HS-30, has 30% solids [3] |
| Particle size | 12 nm | As LUDOX HS-30 [3]. The Ningbo project plans 10 to 20 nm [1, p. 65] |
| Specific surface | About 230 m²/g | *Calculated* for smooth 12 nm spheres at 2.2 g/cm³ (**ASSUMED**) |
| pH | 9 to 10 | Specification of a sodium-stabilised sol [2, p. 50] |
| Stabilising counter-ion | Sodium, at most 0.3% as Na₂O | Limit in both projects [1, p. 65; 2, p. 50] |
| Viscosity | At most 7 mPa·s at 25 °C | Limit for a 37 to 40% sol [1, p. 65]. The value at 30% is **OPEN** |
| Density | About 1.19 g/cm³ | *Calculated* from water and silica at 2.2 g/cm³ |
| Form | Liquid in tank trucks or drums | [1, p. 64] |

**State the solids with every figure.** One tonne can mean sol as sold or dry SiO₂. The Ningbo project counts its 8,000 t/a as SiO₂ [1, p. 64], and the Fujian project counts its 30,000 t/a as sol with 20.5% SiO₂ [2, p. 50].

**The sol must not freeze.** Freezing makes it gel for good. One producer advises about 20 °C and accepts 5 to 35 °C [4].

**Why silica sol, and not another colloid:**

- It is one defined product, sold by mass and by solids content.
- Its feed is a commodity, and several producers name their plants.
- Two public permit reports give feeds, steam, power and waste water.

Latex, pigment dispersions and gelatin are also colloids, but each is sold and tracked under its own name.

## Routes and demonstrated scale

| Route | How it works | Demonstrated scale | Decision |
| --- | --- | --- | --- |
| **Sodium silicate, ion exchange** | Resin in the hydrogen form takes up the sodium. The silicic acid is then grown on seed particles | **Commercial.** Hubei Jinwei, 50,000 t/a of sol (solids not stated), with waste water measured at its acceptance test [2, p. 70]. Projects of 8,000 t/a SiO₂ at Ningbo [1] and 30,000 t/a of sol in Fujian [2] | **Selected** |
| Sodium silicate, electrodialysis | An electric field removes the sodium, so less regenerant is needed | Described in patents [5, 6]. Plant scale **OPEN** | Later variant, to cut the salt |
| Silicon metal and water | Silicon powder reacts with water and a base, and hydrogen is released | Described in patents [7, 8]. Plant scale **OPEN** | Not selected |
| Alkoxysilane | Hydrolysis and condensation, for high purity | Named as a known route [8]. Plant scale **OPEN** | Not selected. A different product and price class |

The ion exchange step goes back to a 1941 patent [9]. Growth by feeding fresh silicic acid to a hot heel of existing particles was patented in 1951 [10]. A 1969 patent ran growth with evaporation in a vessel of about 1,400 US gallons, fed at about 400 gallons an hour for 12 hours [11].

**Producers and plants**

| Plant | What is known | Annual tonnage |
| --- | --- | --- |
| Hubei Jinwei (CN) | Silicate, HCl and NaOH as feeds; cation exchange, growth, concentration [2, p. 70] | 50,000 t of sol |
| Ace Nanochem (KR) | Makes its own silicate, also 60,000 t/a [12] | 60,000 t, company figure, basis not stated |
| Innovative Chemical Technologies, Augusta (US) | Announced for 2021 [13]. Start-up not confirmed | 4,000 "dry tons" of SiO₂ |
| Nouryon, Green Bay (US) | Capacity raised by nearly 50%; one of eight sites [14] | **OPEN** |
| Nouryon, Bohus (SE) | Expansion for surface-modified sol announced in 2017 [15] | **OPEN** |
| Grace, Worms (DE) and East Chicago (US) | The Worms plant was said to double the company's capacity [16] | **OPEN** |

The route of the last five plants is not stated in these sources.

**Our main source is a design, not a running plant.** Reference 1 is the report filed in December 2017 to get a permit for AkzoNobel's Ningbo project. Whether the plant was built, and how it runs, is **OPEN**.

**Reference capacity: 8,000 t/a of SiO₂, or 26,667 t/a of 30% sol**, over 7,680 hours a year. Both follow the Ningbo project [1, pp. 64–65].

## Boundary and process chain

**In:** solid sodium silicate, hydrochloric and sulfuric acid, caustic soda, sodium aluminate for the waste water, water, steam, electricity and resin.
**Out:** silica sol, salty waste water, a little clean ultrafiltration water, silica and alumina sludge, spent resin and undissolved residue.
**Outside:** the silicate furnace, acid and caustic production, drying of the sol, surface modification and the ammonia-stabilised grade.

| Step | What happens | Reference value |
| --- | --- | --- |
| 1 Dissolving | Lumps of silicate glass dissolve in hot water under pressure | About 25% solution; molar SiO₂:Na₂O of 3.5 [1, pp. 68 and 77] |
| 2 Dilution and filtration | Diluted with returned process water, then a filter press | About 6% SiO₂ [1, p. 77] |
| 3 Cation exchange | Strong acid resin takes up sodium | Five units with 10.5 m³ of resin each, three on line; 4 h per cycle [1, p. 79] |
| 4 Anion exchange | Strong base resin removes impurity anions | 2 m³ of resin per unit; about 5% SiO₂ leaves [1, pp. 78–79] |
| 5 Seeding | Part of the silicic acid is heated and held | 90 °C for 1 h [1, p. 78] |
| 6 Growth | The rest is fed slowly | 85 to 92 °C, pH 9.0 to 9.7, then a 30 min hold [1, p. 78] |
| 7 Cooling and ultrafiltration | Water passes the membrane and returns to step 2 | Cooled to about 30 °C. The project goes to 38% SiO₂ [1, p. 78]; we stop at 30% |
| 8 Finishing | pH and biocide adjusted, then stored | [1, p. 78] |
| 9 Resin regeneration | Pre-rinse, about 4% HCl with some H₂SO₄, then a long rinse; about 4% NaOH for the anion resin | 115 m³ of water per cation cycle and 24 m³ per anion cycle [1, pp. 79–80] |

**Three points for the flowsheet:**

- **Silicic acid does not keep.** It is unstable and condenses to particles [1, p. 77], so step 4 should feed step 6 without long storage.
- **Feed slowly in step 6.** Feeding too fast starts new particles instead of growing the old ones [17].
- **Small particles are hard to concentrate.** An alkanolamine sol gelled at about 30% solids, and the patent blames the small particle size [17].

**Growth vessels.** Feeding 160,000 t/a of 5% sol is about 21 m³/h (*calculated*). The project's three 50 m³ reactors [1, p. 67] then allow at most about 7 h per batch, with filling and emptying included.

## Material balance

All values are per 1,000 kg of sol. Plant figures are divided by 8,000 t/a of SiO₂ and multiplied by 300 kg.

**Inputs to the calculation**

- **Yearly use at 8,000 t of SiO₂:** 11,052 t of silicate, 13,978 t of 32% HCl, 500 t of 98% H₂SO₄, 7,258 t of 32% NaOH and 900 t of 38.5% sodium aluminate solution [1, p. 68].
- **Silica in the silicate:** 8,510 t, so the yield is 8,000 / 8,510 = **94%** [1, pp. 84–85].
- **Strengths:** 6% SiO₂ before exchange and 5% before ultrafiltration [1, pp. 77–78].
- **Sodium in the product:** 42.2 t/a [1, p. 85], or 2.1 kg of Na₂O per tonne of sol. The project's average includes ammonia grades, so an all-sodium grade may hold more, up to the 3 kg limit.
- **Membrane:** no silica passes, and it returns water to step 2 (**ASSUMED**).

**Process water loop** (*calculated*)

1. Silicate solution: 319.1 / 0.06 = 5,319 kg, which needs **4,904 kg of water**.
2. The exchange itself forms 27 kg of water.
3. Sol at 5%: 300 / 0.05 = **6,000 kg**. This takes 766 kg of fresh pure water.
4. Sol at 30%: 1,000 kg. Ultrafiltration removes **5,000 kg**.
5. 4,904 kg of that goes back to step 1 and 96 kg is bled off.

**The loop nearly closes at these strengths.** The project's own figures do not: they add up to about 191,000 t/a of ultrafiltration water [1, p. 82], while going from 5% to 38% would give 139,000 t/a. The report would fit a sol of about 3.8% SiO₂. Diafiltration or extra rinsing could explain it, but the report does not say.

**Overall balance**

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Solid sodium silicate | 414.5 | **Silica sol, 30%** | **1,000.0** |
| Hydrochloric acid, 32% | 524.2 | Ultrafiltration bleed | 95.7 |
| Sulfuric acid, 98% | 18.8 | Waste water: water | 24,993.8 |
| Caustic soda, 32% | 272.2 | Waste water: Na⁺, Cl⁻ and SO₄²⁻ | 302.0 |
| Sodium aluminate solution, 38.5% | 33.8 | Waste water: free alkali, as OH⁻ | 6.2 |
| Pure water to the process | 766.5 | Waste water: silica and alumina | 0.8 |
| Water to regeneration and rinsing | 24,478.1 | Sludge at 75% water | 108.0 |
| | | Undissolved residue | 0.1 |
| **Total** | **26,507.9** | **Total** | **26,506.6** |

**Residual: 1.3 kg, or 0.005% of the total.** Rinse water sits on both sides and hides errors, so the residual is better read against the 701 kg of dry feed, where it is 0.2%. The residue line counts only its silica and sodium. The report also lists 3 kg of insoluble matter that it does not place in the silicate analysis.

**Component balances**

| kg | In | Sol | Waste water | Sludge and residue |
| --- | ---: | ---: | ---: | ---: |
| SiO₂ | 319.1 | 300.0 | 0.6 | 18.6 |
| Sodium | 124.4 | 1.6 | 122.0 | 0.8 |
| Chloride | 163.1 | 0.0 | 162.0 | 1.2 |

The sodium comes from the silicate (70.7 kg), the caustic soda (50.1 kg) and the aluminate (3.6 kg). These balances close to within 0.1 kg because the report closes them. They check our scaling, not the plant.

### Checks

- **Acid.** The silicate brings 3.08 kmol of sodium and the acids bring 4.98 kmol of H⁺, a ratio of 1.62. Most of the surplus meets the caustic soda.
- **Charge.** The waste water holds 0.36 kmol more sodium than chloride and sulfate. We book the gap as free alkali. Where it really goes is **OPEN**.
- **Resin.** 4,800 regenerations a year of 10.5 m³ take up 1.6 mol of sodium per litre of resin.
- **Rinse water.** 4,800 cycles of 115 and 24 m³ give 667,200 m³/a, the same as the report's waste water from regeneration [1, p. 81].

### The two projects compared

| Per 300 kg of SiO₂ in the product | Ningbo [1] | Fujian [2] |
| --- | ---: | ---: |
| Sodium silicate, kg | 414 | 390 |
| HCl, pure, kg | 168 | 108 |
| Steam, kg | 2,390 | 1,900 |
| Electricity without salt evaporation, kWh | 506 | 73 |
| Electricity for salt evaporation, kWh | none | 132 |
| Fresh water, m³ | 33.5 | 7.8 |

**Use Ningbo as the reference.** Fujian's silicate holds about 6,095 t of SiO₂ a year (*calculated* from its formula), but its product needs 6,150 t. That is a yield of 101%, which is impossible. Its acid is also only 0.99 of what the sodium needs. Both figures look like ideal values without losses.

**The Ningbo water use is probably high for a general grade.** It rinses each resin charge with 11 bed volumes of pure water because its sol goes to electronics [1, p. 79]. A foundry or paper grade may need much less.

## Energy

| Item | Per 1,000 kg of sol | Basis |
| --- | ---: | --- |
| Steam, whole project | 2,390 kg, or about 4.8 GJ | [1, p. 68]; 2,014 kJ/kg at 180 °C [18], steam pressure **ASSUMED** |
| Electricity, whole project | 506 kWh | [1, p. 68] |
| Heat to dissolve the silicate, 25 to 150 °C | 0.8 GJ | *Calculated* for a 25% solution at 4.0 kJ/kg K. Temperatures **ASSUMED** |
| Heat to warm the 5% sol from 30 to 90 °C | 1.5 GJ | *Calculated* at 4.1 kJ/kg K (**ASSUMED**) |

- **The steam is about twice the ideal heat of 2.3 GJ.** Holding, losses and no heat recovery could explain it. About 4% of the steam goes to an ammonia stripper [1, p. 86] that our grade does not need.
- **Recover heat between steps 7 and 6.** Hot sol is cooled to 30 °C while cold silicic acid is heated to 90 °C.
- **The electricity has no breakdown.** It covers a cooling tower, a chiller, 136 pumps and the waste water plant [1, p. 67]. The share for ultrafiltration is **OPEN**.

**Why ultrafiltration.** Boiling off the same 5,000 kg takes 11.3 GJ in one effect, or at best 3.8 GJ in three (*calculated* with 2,256 kJ/kg at 100 °C [18]). One effect alone would need more than twice the steam of the whole project. Older patents grow and evaporate in one vessel [11], which suits large particles.

## Wastes and hazards

| Outlet | Amount per 1,000 kg of sol | Route |
| --- | --- | --- |
| Regeneration waste water | 25 m³ with about 12 g/L of salt, mostly NaCl | Ningbo planned a sea outfall after treatment [1, p. 82]. Fujian plans membranes and an evaporator, with the concentrate sent off site [2, pp. 62–63] |
| Silica and alumina sludge | 108 kg wet, 27 kg dry | Waste class to be tested [1, p. 95]. Reuse **OPEN** |
| Undissolved silicate | 3.4 kg wet | Sold for reuse [1, pp. 94–95] |
| Spent resin | 0.9 kg | Hazardous waste in China. Replaced every 2 years at Ningbo [1, pp. 94–95] and 5 years in Fujian [2, p. 84] |
| HCl vapour from tanks | Small | Caustic scrubber [1, p. 87] |

**The salt decides where the plant can stand.** A site without a sea outfall has to evaporate the brine or avoid it. Fujian budgets 60 kWh per tonne of water evaporated [2, p. 53], more than half of its electricity.

**Sulfuric acid is an alternative.** It would give sodium sulfate instead of chloride. Whether calcium or silica would foul the resin is **OPEN**.

**Hazards for the design:** concentrated HCl and H₂SO₄, caustic soda, hot alkaline solution under pressure, gelled silica blocking resin and membranes, and dust from dried sol. No safety study or exposure limit was read.

## Links to the library

**Overlap check: none found.** No folder in `processes/` makes a silica sol or sodium silicate, and no other brief covers one.

| Neighbour | Relation |
| --- | --- |
| `quartz-sand-1` | Makes dry quarried sand. It can feed the silicate furnace, two steps upstream |
| `silicon-metal-1` | Makes silicon and microsilica. Microsilica is a furnace dust, not a sol. The silicon could feed the route we did not select |
| `soda-ash-1` | The other feed of the silicate furnace |
| `hydrogen-chloride-1` | Hydrochloric acid at 33% |
| `sulfuric-acid-1`, `chlor-alkali-1` | Sulfuric acid and caustic soda |
| `demineralised-water-1` | Pure water for rinsing and make-up |
| `utility-steam-ng-boiler` | Steam |
| [Sodium silicates, #1158](https://github.com/ChemE-as-Code/process-library/issues/1158) | The missing feed. `sodium-silicate-solid-glass-furnace` in `lci/open/` can stand in for screening |
| [Synthetic zeolites, #759](759-synthetic-zeolites.md) | Buys the same silicate but makes a crystalline powder |
| [Aerogels, #831](831-aerogels.md) | A dry silica gel from an alkoxysilane, not a sol |

**Gaps:** sodium silicate, sodium aluminate as a product, ion exchange resin and membranes.

## Open points

1. Whether the Ningbo plant was built, and measured feed, water and energy from any running plant.
2. The strength of the sol before ultrafiltration, and where the extra ultrafiltration water comes from.
3. Electricity for ultrafiltration, cooling and waste water, each on its own.
4. Rinse water and acid for a general grade.
5. Growth time, seed share and feed rate that give 12 nm.
6. Where the sodium in the product enters: caustic soda or silicate.
7. Silica lost on the resin, and whether it can be recovered.
8. Tonnage and route of the named European and US plants.
9. Buyer limits for 30% sol: viscosity, chloride, sulfate and shelf life.

**Next deliverable: a block flow diagram with balances on silica, sodium, chloride, sulfate and water.** Settle points 2 to 4 first. No 3D work follows from this brief.

**Priority: keep P3.** The route is commercial and the balance is good enough to start. It would test the library on ion exchange cycles, particle growth and membranes. It should wait for sodium silicate (#1158), which is its main feed, and for one set of measured plant data.

## Source register

Read on 29 December 2026. Only facts were taken, restated in our own words. No text, table or figure is copied. Two reports are in Chinese and were read in the original.

| No. | Source | Used for | Reuse |
| --- | --- | --- | --- |
| 1 | Zhejiang Renxin Environmental Research Institute, [environmental impact report for the 8,000 t/a silica sol project of Akzo Nobel Chemicals (Ningbo)](https://zjjcmspublic.oss-cn-hangzhou-zwynet-d01-a.internet.cloud.zj.gov.cn/jcms_files/jcms1/web3428/site/attach/0/b7b82e0f85c140c2be9f65098f392527.pdf), version for approval, December 2017 (in Chinese). Sections 3.2 to 3.4 read | Process, feeds, energy, water, wastes | No open licence stated. Single facts only |
| 2 | [Environmental impact report for the 30,000 t/a silica sol project of Fujian Anrong New Materials](http://nd.hjxxgs.com/uploads/allimg/20241129/1-24112ZT15K05.pdf), consultation draft, 2024 (in Chinese). Chapter 2 read | Comparison, sodium grade, Hubei Jinwei plant | As source 1 |
| 3 | ChemPoint, [LUDOX HS-30 product page](https://chempoint.com/products/grace/ludox-monodispersed-colloidal-silica/ludox-colloidal-silica/ludox-hs-30) | Solids and particle size of a commercial grade | All rights reserved. Facts only |
| 4 | Nouryon, [Handling of colloidal silica in bulk](https://nouryon.com/globalassets/inriver/resources/brochure-handling-of-colloidal-silica-in-bulk-en_us.pdf) | Storage temperature, freezing | As source 3 |
| 5 | [US 3,668,088](https://patents.google.com/patent/US3668088A/en), Method of producing colloidal silica by electrodialysis of a silicate, 1972, Du Pont | Electrodialysis route | US patent text, generally free of copyright under USPTO terms. Facts only |
| 6 | [US 4,410,405](https://patents.google.com/patent/US4410405A/en), Silica sol process, 1983, Du Pont | Electrodialysis route | As source 5 |
| 7 | [US 2,614,994](https://patents.google.com/patent/US2614994A/en), Preparation of silica sols from finely divided silicon, 1952, Du Pont | Silicon route | As source 5 |
| 8 | [WO 2008/072637](https://patents.google.com/patent/WO2008072637A1/en), Method for producing colloidal silica, 2008, Fuso Chemical. Machine translation read | Silicon and alkoxysilane routes | Facts only |
| 9 | [US 2,244,325](https://patents.google.com/patent/US2244325A/en), P. G. Bird, 1941 | Origin of the ion exchange step | As source 5 |
| 10 | [US 2,574,902](https://patents.google.com/patent/US2574902A/en), Chemical processes and composition, 1951, Du Pont | Growth on a heel | As source 5 |
| 11 | [US 3,440,174](https://patents.google.com/patent/US3440174A/en), 1969 | Growth with evaporation | As source 5 |
| 12 | Ace Nanochem, [company page](https://ace-nanochem.lifeapp.kr/1902674006) | Capacity | As source 3 |
| 13 | Innovative Chemical Technologies, [Colloidal silica](https://www.ictchemicals.com/blog/colloidal-silica/) | Announced capacity | As source 3 |
| 14 | Nouryon, [release on the Green Bay expansion](https://www.nouryon.com/news-and-events/news-overview/2024/nouryon-completes-50-site-capacity-expansion-for-levasil-colloidal-silica-in-the-us/), 2024 | Plant list | As source 3 |
| 15 | AkzoNobel, [release on the Bohus expansion](https://www.nouryon.com/newsroom/news-overview/archived/2017/akzonobel-expand-colloidal-silica-capacity-sweden/), 2017 | Plant list | As source 3 |
| 16 | PCI Magazine, [Grace opens plant in Europe](https://www.pcimag.com/articles/107596-grace-opens-plant-in-europe-doubles-colloidal-silica-capacity) | Plant list | As source 3 |
| 17 | [US 4,806,665](https://patents.google.com/patent/US4806665A/en), Preparation of silica sol, 1989 | Feed rate and gelling | As source 5 |
| 18 | Bell, C. et al., [`chemicals` 1.5.2](https://github.com/CalebBell/chemicals), module `iapws` (IAPWS-95) | Heat of evaporation at saturation | MIT licence |

**Not used for any value:**

- Colloids ([Ullmann](https://doi.org/10.1002/14356007) and [Kirk-Othmer](https://doi.org/10.1002/0471238961)) are pointers only. The articles were not read.
- The [Colloids Ltd listing](https://estc.info/members/colloids-ltd/) in the issue is an entry in a synthetic turf association. The page refused our request, so it was not read.
- A 27,000 t/a silica sol expansion by Nalco in Nanjing turned up in a search. Its report refused our request, so no figure is used.
