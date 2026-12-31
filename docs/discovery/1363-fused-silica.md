# Fused silica: crushed grain from silica sand by electric arc fusion

[Issue #1363](https://github.com/ChemE-as-Code/process-library/issues/1363) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306) · priority P3

**Proposed brief, unreviewed.** Calculation maturity is not assessed and no process ID is reserved.

**Recommendation: start from natural silica sand and make crushed fused silica grain with at least 99.5% SiO₂, for
refractories.** An electric arc melts the sand into an ingot. The ingot is cleaned of its half-fused crust, crushed,
screened and bagged.

**Main results, per kg of packed grain:**

- **Sand:** 1.37 kg of fresh sand in the reference case, and 1.03–1.55 kg over the cases tested (*calculated*).
- **Electricity:** 1.5 kWh, **for melting only** (*calculated* from a 1964 patent [2]). Crushing and dust collection are
  **OPEN**.
- **Main gap:** all the yield and energy figures come from patents. No metered plant data were found.

Numbers in brackets refer to the [source register](#source-register). **ASSUMED** marks our own choices, *calculated*
marks our arithmetic, and **OPEN** marks what we could not source. Percentages are by mass.

## Feed and product

| | Selected | Basis |
| --- | --- | --- |
| **Starting material** | Natural quartz sand of glassmaking quality, dry, at least 99.5% SiO₂ | Glass-quality sand: [2, col. 7]. The 99.5% is **ASSUMED**, because no purification is credited in the furnace |
| Feed size | 60% retained on 200 mesh, 40% finer | *Calculated* from [2, col. 7] |
| **Finished product** | Crushed, screened grain in 50 lb (22.7 kg) bags | [1, p. 1] |
| Purity | At least 99.5% SiO₂, with at most 0.2% Al₂O₃, 0.03% Fe₂O₃ and 0.05% Na₂O | Preferred silica content and typical analysis for refractory grain [4, col. 4] |
| Crystalline silica | At most 1% quartz | Limit declared by one supplier [5]. A cristobalite limit is **OPEN** |
| Grain size | 40 µm to 1 mm | One common casting fraction [4, cols. 2 and 5]; choosing it is **ASSUMED** |
| Hydroxyl (OH) content | Not specified | It matters for optical glass. The value for arc-fused grain is **OPEN** |

**The functional unit is 1 kg of packed grain at the plant gate.** Transparent tube, optical blanks and semiconductor
parts are different products, with purity and OH limits that this route does not claim to meet.

## Route choice

| Route | What the open sources show | Decision |
| --- | --- | --- |
| **A. Sand, electric arc, ingot** | A named plant with ingot mass and cycle time [1]. A patent with a charge balance and electricity use [2] | **Reference** |
| B. Sand, graphite resistance heater, rotating vacuum furnace | 2 tons per batch, about 3 h of fusion, 0.4 kWh/lb, nearly complete fusion [3, cols. 6 and 9–10] | First alternative. Needs less power, but no plant using it was found |
| C. Sand, oxygen–gas burners, continuous | Molten silica runs into a water bath and breaks up, so no ingot is crushed [6, cols. 1–4] | Not selected. No yield or fuel figure in the patent |
| D. Silicon tetrachloride or siloxane, flame, glass boule | 60–70% was the best soot collection on large boules from the chloride [7, col. 6] | Not selected. A purer, different product |

**Why A:**

- **It has plant evidence.** Precision Electro Minerals (PEMCO) in Niagara Falls, New York, is permitted to make fused
  silica from silica sand this way [1]. Elkem describes the same route for its refractory grain [8].
- **Its balance can be closed from one source.** Patent [2] gives charge, ingot, returned sand and electricity.
- **It avoids chlorine.** Route D from silicon tetrachloride follows SiCl₄ + 2 H₂O → SiO₂ + 4 HCl. Each kg of glass would
  need 4.0–4.7 kg of SiCl₄ and form 3.5–4.0 kg of HCl at 60–70% collection (*calculated*). Without losses the figures are
  2.83 and 2.43 kg.

### Scale of the named plant

| Item | Value | Basis |
| --- | ---: | --- |
| Ingot | about 9,000 lb, or 4,080 kg | [1, p. 17] |
| Time per ingot | 6.5 h at full load | [1, p. 17] |
| Most ingots made | 25 in 7 days | [1, p. 17], given for furnaces 1 and 2 |
| Furnace capacity | 11.73 million lb/a, or 5,320 t/a, per pair of furnaces | [1, pp. 17–18] |
| Check: 25 × 9,000 lb × 52 weeks | 5,307 t/a | *Calculated*, agrees |

Furnaces work in pairs: one melts while the other cools and is reloaded [1, pp. 17–18]. Only furnaces 3 and 4 were
running, and 1 and 2 needed approval to restart [1, p. 1]. **The permit expired in May 2022. Whether the plant still runs
is OPEN.**

## Boundary and process steps

**In:** dry sand, graphite electrodes, electricity, bags.
**Out:** packed grain, crust, fines, furnace gas and dust.
**Outside:** sand mining and upgrading, electrode manufacture, slip casting and sintering of refractory parts, waste
treatment.

| Step | What happens | Condition |
| --- | --- | --- |
| Charging | Sand fills the furnace around two graphite electrodes | 1,200 lb per batch in the patent furnace [2, col. 7] |
| Arc fusion | A hollow ball of melt grows around the arc. Loose sand around it insulates the furnace wall | Melt at 1,728–2,228 °C; about 3 h (*calculated* from the stages in [2, cols. 8–9]) |
| Discharge and cooling | Ball and loose sand are dropped and separated. Quick cooling limits cristobalite | [2, cols. 3 and 9]. Cristobalite grows fastest at 1,200–1,300 °C [3, col. 7] |
| Sand return | Unmelted sand goes into a later batch | [2, col. 9] |
| Cleaning | The sintered crust is chipped off when high purity is needed | [2, cols. 2 and 9] |
| Crushing, screening, bagging | Jaw crusher, then mill in [2]; two crushers and two screens in [1] | About 2,500 lb/h, 16 h/day, 5 days/week [1, p. 17] |
| Dust collection | Separate bag filters for furnaces and crushing | [1, pp. 15 and 17–18] |

A large ingot may take days to cool [6, col. 1]. This plant size therefore differs from the patent's 500 lb ball, and using
the patent yield for it is **ASSUMED**.

## Mass balance

### Patent batch

| lb per batch | Mass | Share of charge (*calculated*) |
| --- | ---: | ---: |
| Sand charged | 1,200 | 100% |
| Fused ball, before cleaning | 500 | 41.7% |
| Sand recovered for reuse | 600 | 50.0% |
| Not accounted for | 100 | 8.3% |

All masses are from [2, cols. 9–10] and are approximate. The inventor supposes that much of the missing 100 lb was water
and the rest handling loss. **If it were all water, the 600 lb of fresh sand would have held 17% moisture, which is not
credible for free-flowing dry sand.** We keep it as an unexplained loss.

### Per kg of packed grain

Per kg of ball, the patent batch needs 1.2 kg of fresh sand, returns 1.2 kg and loses 0.2 kg. Two further losses are
**ASSUMED**: crust is 10% of the ball, and crushing fines are 3% of the cleaned ingot. Neither is sold.

- Cleaned ingot: 1 / 0.97 = 1.0309 kg
- Ball: 1.0309 / 0.90 = 1.1455 kg
- Fresh sand: 1.1455 × 1.2 = 1.3746 kg

| kg per kg of packed grain (*calculated*) | In | Out |
| --- | ---: | ---: |
| Fresh sand | 1.3746 | |
| Packed grain | | 1.0000 |
| Crust | | 0.1145 |
| Crushing fines | | 0.0309 |
| Not accounted for | | 0.2291 |
| **Total** | **1.3746** | **1.3746** |

The residual is zero before rounding; rows are rounded separately. Inside the boundary, another 1.3746 kg of sand
circulates, so the furnace charge is 2.749 kg. The balance leaves out electrode carbon and the small amount of silica that
it reduces to vapour. Both are **OPEN**.

**No reaction changes the silica mass.** Quartz and fused silica are both SiO₂. Oxide impurities are taken to stay in the
glass (**ASSUMED**), so the sand must already meet the product purity.

### Sensitivity

All changed inputs are **ASSUMED**, except the vacuum furnace electricity [3]. Results are *calculated*.

| Case | Fresh sand, kg/kg | Solid waste and loss, kg/kg | Melting electricity, kWh/kg |
| --- | ---: | ---: | ---: |
| **Reference** | **1.37** | **0.37** | **1.52** |
| Crust left on, lower grade | 1.24 | 0.24 | 1.36 |
| Crust 20% of the ball | 1.55 | 0.55 | 1.70 |
| Crushing fines 10% | 1.48 | 0.48 | 1.63 |
| Unexplained loss cut to 2% of the ball | 1.17 | 0.17 | 1.52 |
| Vacuum furnace, no crust, no furnace loss | 1.03 | 0.03 | 0.91 |

**The unexplained loss matters most for sand use, and the crust for electricity.** Selling crust or fines as a lower grade
would reduce waste, but no outlet was sourced.

## Energy

**Melting takes 1.32 kWh per kg of ball**, from about 300 kWh per 500 lb [2, col. 10]. That gives 1.52 kWh per kg of packed
grain. **This covers the furnace only**, not sand drying, crushing, fans or conveying.

| Check (*calculated*) | Result |
| --- | --- |
| Patent settings: 220 V, about 450 A, 3 h 5 min [2, cols. 7–9], power factor 1 (**ASSUMED**) | 305 kWh, agrees with 300 kWh |
| Heat to turn quartz at 25 °C into melt at 2,000 °C, a mid-range temperature (**ASSUMED**) [9] | 0.71 kWh/kg, so 53% of the arc electricity reaches the melt |
| Vacuum furnace: 0.4 kWh/lb [3, col. 10] | 0.88 kWh/kg |
| Its rating: 500 kVA for 3 h on two tons, taken as 4,000 lb [3, cols. 9–10] | 0.375 kWh/lb at power factor 1, agrees with 0.4 |
| Its heat need at 1,880 °C [9] | 0.66 kWh/kg, or 75% of its electricity |

The heat need uses 138.108 kJ/mol for liquid silica at 2,100 K relative to quartz at 298.15 K, a liquid heat capacity of
85.772 J/(mol K) [9] and 60.084 g/mol. At 2,000 °C it is 152.96 kJ/mol. Both furnaces use more than this minimum, as they
must.

**For the PEMCO ingot, the patent figure would mean 5,400 kWh per ingot, or 830 kW on average over 6.5 h** (*calculated*).
The plant's real use is **OPEN**. Patent [3, col. 1] says that arc furnaces overheat the silica and so waste energy, but
its inventors were promoting a rival furnace.

Electricity for crushing, screening and dust collection, and electrode use per kg, are **OPEN**.

## Difference from neighbouring briefs

Neither the selected product nor its boundary is covered elsewhere. This brief changes none of these files.

| Neighbour | Its product and boundary | Difference here |
| --- | --- | --- |
| [Synthetic amorphous silica, #1236](1236-synthetic-amorphous-silica.md) | Precipitated silica, 125 m²/g, from sodium silicate and acid. It leaves fumed silica to [#1097](1097-nanostructured-materials.md) | Dense glass grain melted from sand, not a fine powder made in water |
| [Hydrothermal quartz, #1577](1577-hydrothermal-quartz.md) | Quartz **crystals** grown in an autoclave. It names #1363 as the separate, glassy product | Glass, not crystal. Its nutrient needs a purer quartz than our sand |
| [Optical fibre, #985](985-optical-fibre.md) | Coated fibre. Doped glass is made on site from SiCl₄ and GeCl₄ | Undoped, not optical, no chlorides. Our grain is not a fibre feed |
| [Ethyl silicate, #1705](1705-ethyl-silicate.md) | Liquid binder with 40% silica | No shared step. Both can be used in refractory moulds |
| [Silicon tetrachloride, #1695](1695-silicon-tetrachloride.md) | Technical SiCl₄. It leaves flame hydrolysis and glass outside | A supplier only if route D is opened later |
| [`quartz-sand-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/quartz-sand-1), #1529 | Industrial sand, 98.5% SiO₂. Its [design decisions](https://github.com/ChemE-as-Code/process-library/blob/main/processes/quartz-sand-1/DESIGN.md) stop before fusion | We start where it stops, but **its sand is not pure enough** |
| [Glass manufacture, #1019](1019-glass-manufacture.md) | Soda-lime glass. It excludes fused silica | No fluxes, and a much hotter melt |

**Why `quartz-sand-1` cannot be linked as it is.** It contains 98.5% SiO₂, 0.5% oxides represented by Al₂O₃ and 1% water.
Dry, that is 99.49% SiO₂ and 0.51% Al₂O₃ (*calculated*). The alumina is about 2.5 times our 0.2% limit. Its assumed
0.1–1 mm cut is also coarser than the patent's feed, and grains above about 50 mesh hinder the electrodes [2, col. 7]. An upgraded sand
grade is a **supply gap**. [Graphite electrodes, #1124](1124-graphite-electrodes.md) covers much larger electrodes, so it
is a lead and not a direct link.

## Hazards

- **Crystalline silica dust** can arise from sand, crust and crushed grain. The permit requires bag filters and weekly
  removal of settled dust from equipment [1].
- **Carbon monoxide** forms when hot silica meets graphite, and silicon carbide can discolour the product [3, col. 1]. Gas
  flow and composition are **OPEN**.
- **Hot ingots of about 4 t**, arc current and heavy crushing need guarding and remote handling.

## Data needed before opening a folder

1. Metered electricity per ingot, and electrode use, at an arc furnace plant.
2. Weighed sand, ingot, crust, fines and dust for the same batches, to explain the missing 8.3% of the charge.
3. Sand moisture and analysis, and the grain analysis made from it.
4. Quartz and cristobalite limits, and the OH content of arc-fused grain.
5. Electricity for crushing, screening and dust collection.
6. Furnace gas flow, with CO and silica fume.
7. A library supply of sand with at most 0.2% Al₂O₃.

**Priority: keep P3.** The product is commercial and one route is documented at plant scale, but yield and energy rest on a
1964 patent. Items 1 and 2 would justify raising it.

## Source register

Read on 31 December 2026. Only facts were taken, restated in our own words. No text, table or figure is copied.

| No. | Source | Used for | Reuse |
| --- | --- | --- | --- |
| 1 | New York State DEC, [Air State Facility permit 9-2911-00148/00007](https://extapps.dec.ny.gov/data/dar/afs/permits/929110014800007_r1.pdf), Precision Electro Minerals, 19 May 2017 to 18 May 2022. Page 1 is the cover description; other pages are those printed in the condition section | Plant, ingot, cycle, capacity, crushing | Public permit, facts only |
| 2 | J. W. North, [US 3,151,964](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/3151964), Process of manufacturing fused silica, 6 October 1964 | Arc process, batch balance, electricity | Patent text, facts only |
| 3 | [US 4,040,795](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4040795), Method for the conversion of crystalline silica raw materials into amorphous silica | Vacuum furnace, cristobalite, arc by-products | Patent text, facts only |
| 4 | [US 5,389,591](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/5389591), Mixture of grains and particles of vitreous silica, 14 February 1995 | Grain purity and size | Patent text, facts only |
| 5 | Washington Mills, [Fused Silica safety data sheet](https://www.physics.purdue.edu/primelab/safety/MSDS/SDS/Fused%20Quartz%20(Silica)%20-%20Washington%20Mills.pdf), 8 June 2015, copy at Purdue University | Quartz limit | Company copyright, facts only |
| 6 | [US 10,604,437 B2](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10604437), Fused silica furnace system and method for continuous production of fused silica, 31 March 2020 | Gas-fired route, ingot cooling | Patent text, facts only |
| 7 | [US RE39,535 E](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/RE39535), Method of making fused silica by decomposing siloxanes, 3 April 2007 | Synthetic route and collection efficiency | Patent text, facts only |
| 8 | Elkem, [Fused silica](https://www.elkem.com/products/others/fused-silica/) | Commercial use of arc fusion | Company copyright, facts only |
| 9 | NIST-JANAF Thermochemical Tables, [silicon oxide, crystal and liquid, O-039](https://janaf.nist.gov/tables/O-039.html) | Enthalpy and heat capacity | NIST reference data, facts only |

The legal status of the patents was not checked. Molar masses use the atomic masses given in the
[#985 brief](985-optical-fibre.md).

**Could not be read, no values used:**

- The draft Title V permit of [Imerys Greeneville](https://www.tn.gov/content/dam/tn/environment/air/documents/publicnotices/apc_ppo-imerys-greeneville-inc-581394.pdf),
  Tennessee. The server reset our connection. It may hold data on a second plant.
- 3M product pages for fused silica grain. The site refused our request.
- *Silica, Vitreous*, [Kirk-Othmer Encyclopedia](https://doi.org/10.1002/0471238961), and the Ullmann chapters named in the
  issue were not read and are discovery pointers only.
