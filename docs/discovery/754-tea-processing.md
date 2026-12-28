# Black tea from fresh leaf

**Unreviewed discovery brief for [#754](https://github.com/ChemE-as-Code/process-library/issues/754) under tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** No process ID, tier or maturity is claimed.

**Recommendation: model CTC (crush, tear, curl) black tea, from fresh leaf at the factory door to graded tea in bulk.** Green tea stays a separate variant, because its enzymes are stopped by heat early on and it has no oxidation step. Instant tea and other extracts are downstream processes.

Numbers in brackets point to the source register. **ASSUMED** marks our own choices, *calculated* marks results worked out here, and **OPEN** marks missing data.

Three results shape the model:

- **1 t of tea takes about 4.64 t of fresh leaf** at 78% moisture (*calculated*). Leaf moisture is the main lever: 75–80% moves the figure from 4.1 to 5.1 t.
- **About 3.6 t of water is evaporated per tonne of tea:** 1.2 t in withering and 2.4 t in firing.
- **The energy data do not agree with each other.** The best survey found reports 23.9 GJ of heat per tonne for drying, but the coal and diesel it lists supply only about 16 GJ. Both figures are kept below.

## Basis and boundary

| Item | Reference case | Basis |
| --- | --- | --- |
| Functional unit | 1,000 kg of graded CTC black tea at 3.0% moisture, in bulk at the factory gate | Upper end of the 2.5–3.0% reached in a factory run [1, col. 12, l. 47–49] |
| Feed | Fresh green leaf at 78% moisture (range 75–80%) | [2, col. 1, l. 49, and col. 12, l. 9–12]. The source is Japanese, so its use for CTC leaf is **ASSUMED**. |
| Plucking standard | Two leaves and a bud | **ASSUMED**. The source for the CTC run says only "standard quality" leaf [1, col. 12, l. 33–34]. |
| Inside | Withering, rotorvane and CTC cutting, oxidation, firing, fibre removal, sorting and grading, process heat | Scope of #754 |
| Reported separately | Packing | Energy given on its own line below |
| Upstream, outside | Cultivation, plucking, leaf transport | Scope of #754 |
| Downstream, outside | Blending, tea bags, instant tea, decaffeination, brewing | Scope of #754 |
| Line size | 1,500 kg/h of withered leaf through one rotorvane, or about 440 kg/h of tea | [1, col. 12, l. 35–37]; tea rate *calculated* at the 71% moisture used below |

All moistures are mass fractions of the wet material. "Made tea" is the trade name for the dried product. Annual output and operating hours are **OPEN**.

## Routes

| Route | Industrial evidence | Main difference | Decision |
| --- | --- | --- | --- |
| **CTC black** | Factory-scale run by Brooke Bond Kenya, using a rotorvane and a coarse CTC cutter [1, col. 12, l. 32–56]. CTC factories in Tamil Nadu, India, were surveyed in [3]. | Light wither, usually to 70–72% moisture [1, col. 5, l. 24–26] | **Reference** |
| Orthodox black | Factories in Tamil Nadu [3] | Hard wither, below 60% and often near 50% moisture [1, col. 5, l. 22–24]. Leaf is rolled, not cut. | Variant |
| Green, steamed | Conventional Japanese sencha process [2, col. 1, l. 49–59]; small plants in Hanzhong, China [4] | Steam stops the enzymes at once. No oxidation. | Variant |
| Green, pan-fired | Longjing tea made at Hangzhou Tea Factory Co., Ltd., China: leaf fixed by pan-firing at 180–200 °C for about 4 min, then panned twice more to below 6.5% moisture [10, §2.1]. Xinyang Maojian tea made by Xinyang Yunzhen Tea Co., Ltd., China, in a study at industrial scale: leaf fixed for 120 s in a roller machine at 200 °C that also uses hot air [11, §2.1]. | A hot metal surface replaces steam. No oxidation. | Variant, no balance found |

CTC is chosen because its withering, oxidation and firing conditions all come from one factory run. That run used a modified process: it withered to 68% moisture and cut the leaf coarsely to imitate orthodox tea. We keep its oxidation and firing data, but use 71% as the wither target, the middle of the conventional CTC range.

**Withering variants.** Leaf may be withered in ambient air or in warmed air. The amount of water removed is the same, but the heat demand is not. One Yunnan line withers on troughs with air at 35 °C for 6–8 h, in a bed 15–20 cm deep [6, Table 2].

## Process chain

| Step | Reference value | What sets the loss |
| --- | --- | --- |
| Withering | 16 h [1, col. 12, l. 34], to 71% moisture | Water removed depends on leaf moisture and wither target. Respiration consumes some dry matter. |
| Cutting | Rotorvane, then CTC rollers. Conventional rollers have 8–10 teeth per inch [1, col. 6, l. 30–31]. | Leaf juice and leaf stuck to machines. Amount **OPEN**. |
| Oxidation ("fermentation") | 125 ± 10 min at 22 ± 2 °C in humidified air [1, col. 12, l. 43–47] | Time and temperature set quality. The time is comparable to conventional CTC practice [1, col. 7, l. 1–4]. No kinetics were found. |
| Firing | Fluid bed dryer to 2.5–3.0% moisture [1, col. 12, l. 47–49] | Inlet moisture sets the water load. Exhaust air and furnace losses set the fuel. |
| Fibre removal and grading | 2.6 mm screen, charged rollers for fibre, then graded screens [1, col. 12, l. 49–56] | Fibre, stalk and sweepings leave the product. Amount **OPEN**. |

**Firing air temperature needs a check.** Source 1 states an air *outlet* temperature of 180 ± 5 °C. That is very high for exhaust air and may mean the air entering the bed, so do not use it to size a dryer. An industrial chain-plate dryer in Guangdong used inlet air at 120 °C for 12 min and then at 100 °C for 20 min [7, §2.2]. Fluid bed inlet and outlet temperatures are **OPEN**.

**Grades are one product here.** In source 1, material below 0.4 mm is classed as dust and the next size, 0.4–0.5 mm, as fine leaf [1, col. 8, Table 1]. Both are sold grades and count as tea. Only fibre, stalk and sweepings count as rejects.

## Screening balance

Two dry losses are **ASSUMED**, since no openly licensed plant value was found:

- **Respiration and oxidation:** 3% of the dry leaf, placed in withering and written as sugar burned to CO₂ and water (C₆H₁₂O₆ + 6 O₂ → 6 CO₂ + 6 H₂O).
- **Rejects:** 2% of the fired tea.

Dry leaf needed: 970 / (0.97 × 0.98) = 1,020 kg. Fresh leaf: 1,020 / 0.22 = **4,638 kg**.

| Total mass, kg per t tea | In | Out |
| --- | ---: | ---: |
| Fresh leaf | 4,638 | |
| Oxygen for respiration | 33 | |
| Graded tea | | 1,000 |
| Rejects, at 3% moisture | | 20 |
| CO₂, biogenic | | 45 |
| Water evaporated in withering | | 1,213 |
| Water evaporated in firing | | 2,393 |
| **Sum** | **4,671** | **4,671** |

This balance closes because both losses are assumed. It is not evidence that a real plant closes.

| Water, kg per t tea | Amount | Arithmetic |
| --- | ---: | --- |
| In fresh leaf | 3,618 | 4,638 × 0.78 |
| Formed by respiration | 18 | From 31 kg of sugar |
| **Evaporated in withering** | **1,213** | 3,618 + 18 − 2,423 |
| In withered leaf | 2,423 | 990 kg dry × 71/29 |
| **Evaporated in firing** | **2,393** | 2,423 − 31 left in tea and rejects |

Water lost between cutting and firing is counted under firing.

### Comparison with reported leaf use

| Case | Fresh leaf, kg per kg tea |
| --- | ---: |
| Base case | 4.64 |
| Leaf at 75% / 80% moisture, same losses | 4.08 / 5.10 |
| No dry loss at all, leaf at 78% | 4.41 |
| Tamil Nadu factories, all tea types [3, p. 3] | 4 |
| Hanzhong green tea [4, §2.2.2] | 4.5 |

The base case lies inside the 4–5 kg/kg range named in the plan for this issue. The Tamil Nadu average of 4 cannot be met with leaf at 78% moisture, even with no losses. It would need leaf at 74.5% with our losses, or 75.8% with none (*calculated*). Drier leaf or a rounded average could explain the gap. A moister product would also lower the ratio, but on its own it would have to hold 12% moisture with no losses, or 16% with ours (*calculated*), which is far above the 3% used here.

Surface water cannot explain the gap, because it works the other way. Rain or dew on the leaf adds to the weighed leaf but not to the tea, so it raises the reported ratio. If the Tamil Nadu leaf was weighed wet, the gap for the leaf itself is wider still. Measured moistures of leaf and tea, with the leaf's surface water noted, would settle it.

### Sensitivity

| Change | Fresh leaf, kg | Withering water, kg | Firing water, kg |
| --- | ---: | ---: | ---: |
| Base case | 4,638 | 1,213 | 2,393 |
| Wither to 70% | 4,638 | 1,327 | 2,279 |
| Wither to 72% | 4,638 | 1,091 | 2,515 |
| Orthodox, wither to 55% (**ASSUMED**, within the range above) | 4,638 | 2,426 | 1,179 |
| Rejects 5% instead of 2% | 4,785 | 1,251 | 2,468 |

**The wither target decides where the water leaves.** Orthodox tea halves the firing load and doubles the withering load at the same leaf use.

### Check on the firing step

The Guangdong dryer took tea from 58.33% to 4.63% moisture [7, §2.1]. Its sample weights fall from 42.69 g to 18.65 g [7, Table 7], which matches those moistures exactly (*calculated*). It evaporated 1.29 kg of water per kg of tea, because its leaf entered much drier than CTC leaf.

The same paper gives a run total of about 180 kg in and 45 kg out [7, §2.2]. At the stated moistures, 180 kg should give 79 kg. The run totals are therefore not used.

## Energy

### Heat and electricity per tonne of tea

Source 8 surveyed tea estates and factories in Assam and Darjeeling, India. It gives one average and does not separate CTC from orthodox tea.

| Step | Heat, MJ | Electricity, kWh |
| --- | ---: | ---: |
| Withering | 2,837 | 87 |
| Rolling or cutting | 575 | 190 |
| Oxidation | 29 | 90 |
| Drying | 23,869 | 103 |
| Sorting | 134 | 53 |
| **Inside the boundary** | **27,444** | **523** |
| Packing | 27 | 9 |

Step values are from [8, Table 5]; the sums are *calculated*. Use them as a screening case, not as a CTC design value.

### Does the drying heat make sense?

| Item | Value | Basis |
| --- | ---: | --- |
| Heat to evaporate 2,393 kg | 5.9 GJ | At 2.45 MJ/kg (**ASSUMED**, latent heat near ambient temperature) |
| Reported drying heat | 23.9 GJ | [8, Table 5] |
| Reported heat per kg of water | 10.0 MJ | *Calculated* |
| Share used for evaporation | 25% | *Calculated* |
| Heat in the listed fuels | 16.3 GJ | 630.22 kg of coal and 16.08 L of diesel [8, step iv], at 25 MJ/kg and 36 MJ/L (both **ASSUMED**) |

The listed coal would need a heating value of 37 MJ/kg to supply the reported heat (*calculated*). That is too high for coal. The survey also names firewood, natural gas and biomass briquettes as heat sources, so the table probably includes fuels that the text leaves out. **Use 16–24 GJ per tonne as the range for drying heat.** Nearly all of the listed fuel is coal, but the real mix is **OPEN**.

Withering heat works out at 2.3 MJ per kg of water, slightly less than the latent heat. This is plausible, because unsaturated ambient air does part of the drying.

Two more figures in the survey are not carried over:

- **Heat share.** It states that heat is about 86% of the energy used. Its own table gives 93% with electricity at 3.6 MJ/kWh. The stated share fits only if electricity is counted at about 8.7 MJ/kWh (*calculated*).
- **Drying CO₂.** It gives 2,762 kg per tonne of tea, or 0.116 kg/MJ (*calculated*). This rests on the unresolved fuel mix, so fossil CO₂ is **OPEN**.

### Other reported values

These are averages quoted by the papers below from older studies that were not read.

| Region | Heat, GJ/t | Electricity, kWh/t | Quoted in |
| --- | ---: | ---: | --- |
| India | 16.0–24.6 | 400–700 | [8], text after Table 5 |
| Malawi | 48.3 | 640 | [9, p. 202] |

Heat is converted from kWh/kg (*calculated*). The survey total of 27.4 GJ lies 11% above the top of the Indian range. Malawi's figure shows how far a plant can drift.

## Green tea variant

| Difference | Black tea, CTC | Green tea, steamed |
| --- | --- | --- |
| First step | Wither for 16 h | Steam for 0.5–1.0 min [2, col. 1, l. 49–51] |
| Oxidation | About 2 h | None |
| Leaf moisture through the line | 78 → 71 → 3% | 78 → 78 → 50 → 26 → 12 → 5% [2, col. 1, l. 49–59; the 26% from col. 12, l. 26–28] |
| Where water leaves | Withering and firing | Mostly during heated rolling |
| Product | Graded black tea | Crude tea, which is then sieved and cut |

With 2% rejects (**ASSUMED**) and no respiration loss, 1 t of green tea at 5% moisture takes 4,406 kg of leaf (*calculated*). The reported 4.5 kg/kg [4, §2.2.2] would mean a total dry loss of 4% at the same leaf moisture.

**Pan-fired route.** One round green tea run gives moistures along the line: 78% in fresh leaf, 70% after spreading for 12 h, then 27.5, 15 and 10% after three pannings and 7.5% after the first drying [12, Materials and Methods]. Its 80 cm roller fixed 120 kg/h of leaf at 300 °C for 120 s. Of the water removed down to 7.5%, about 35% leaves during spreading, 56% from fixation to the end of the first panning, and 9% later (*calculated* at constant dry matter). The run started from 25 kg lots and names no commercial plant, so it shows how the route works but is not factory evidence. No weighed balance or energy use was found for sources 10–12.

**Energy at the Hanzhong plants**, *calculated* from machine loads and hourly capacities [4, Table 2] at 4.5 kg of leaf per kg of tea and the middle of each range:

| Per kg of green tea | Amount |
| --- | ---: |
| Coal | 3.0 kg, of which steaming 1.2, drying 1.3 and baking 0.6 |
| Biomass pellets | 1.5 kg |
| Electricity | 2.0 kWh |

With the paper's own emission factors this gives 7.93 kg CO₂e per kg, against its published 7.94, so the table is read correctly. The paper describes old, separately fired machines in small plants. **Do not use these figures for a modern factory.** In Tamil Nadu, green tea drying used 1.25 kg of firewood per kg of tea [3, Table 3], but no moistures are given.

## By-products and allocation

| Outlet | Amount per t tea | Treatment |
| --- | ---: | --- |
| Graded tea, all sizes | 1,000 kg | Only product |
| Fibre, stalk and sweepings | 20 kg (**ASSUMED**) | Waste in the base case |
| Respiration CO₂ | 45 kg | Biogenic emission |
| Wash water | **OPEN** | Machine and floor cleaning |

With rejects as waste, the process has a single output and needs no allocation. If a plant sells them, they are about 2% of the output mass, so the price rule in [system model §2](../system-model.md#2-multi-functionality) applies. Both prices are **OPEN**.

## Library interfaces

This brief changes none of the files below.

| Interface | Link |
| --- | --- |
| [Caffeine and theophylline brief, #1521](1521-caffeine-theophylline.md) | Covers synthetic caffeine. Tea rejects could feed an extraction route, which would be a separate process. |
| [Malt brief, #803](803-malt.md) | Closest match for method: a biological step at controlled moisture followed by hot-air drying |
| `lci/open/fuels-supply.yaml` | `fuelwood-supply` and `wood-pellets-supply` can supply a biomass-fired furnace |
| `lci/open/steam-boilers.yaml` | Its coal and biomass boilers make steam. A tea factory heats air in a furnace, so they fit only the steam for green tea. |
| `lci/open/coverage/candidates.yaml` | No tea leaf entry. A sourced leaf dataset is needed before any footprint. |

## Hazards and emissions

**Not assessed.** The sources show only the following:

- **Dust.** Airborne tea dust was measured during withering, panning and rolling in four Taiwanese factories, in a study of workers' lung function [5]. CTC sorting is likely to need its own data. Explosion properties of tea dust are **OPEN**.
- **Combustion gases.** Coal and wood furnaces emit CO, NOₓ, SO₂ and particulates. If flue gas touches the tea, contamination must be checked. Whether the surveyed dryers are heated directly or indirectly is **OPEN**.
- **Moving machinery and hot surfaces.** Rotorvanes, CTC rollers and dryers need guarding. No incident data were reviewed.

## Open points

1. A weighed balance from one CTC factory: fresh leaf, withered leaf, fired tea and rejects, each with its moisture.
2. Dry matter lost in withering and oxidation, to replace the assumed 3%.
3. Fibre and sweepings per tonne of tea, to replace the assumed 2%, and where they go.
4. Dryer air flow with inlet and outlet temperatures and humidity.
5. Metered fuel by type, with heating values, split between withering and firing.
6. Electricity for CTC alone, separate from orthodox tea.
7. Annual output, season length and operating hours.
8. A weighed balance and metered energy for a pan-fired green tea factory.
9. A sourced dataset for fresh tea leaf.

**Next bounded deliverable:** a one-factory CTC balance covering withering and firing, with measured moistures and metered fuel. Start a process folder only once the dry matter closes within about 2% (**ASSUMED** target) and the drying heat is traced to named fuels.

## Source register

All sources were accessed on 2026-12-28. Facts are restated in our own form. No text, tables or figures are reused.

| # | Source | Read | Licence and reuse |
| --- | --- | --- | --- |
| 1 | [US 7,108,877 B2, Black tea manufacture (2006)](https://patents.google.com/patent/US7108877B2/en) | Cols. 5–8 and 12, lines counted on the page images | US patent, text typically free of copyright under the USPTO terms of use, facts only |
| 2 | [US 6,627,244 B2, Green tea composition and molding matter thereof (2003)](https://patents.google.com/patent/US6627244B2/en) | Cols. 1 and 12, lines counted on the page images | As source 1 |
| 3 | [Premalatha et al., Plant Science Today 11(sp4), 1–9 (2024)](https://doi.org/10.14719/pst.5374) | Processing sections, p. 3, and Table 3, p. 5 | CC BY 4.0 |
| 4 | [He et al., Agronomy 13, 364 (2023)](https://www.mdpi.com/2073-4395/13/2/364) | §2.2.2, Tables 2 and 3, and the processing results | CC BY 4.0 |
| 5 | [Shieh et al., BMC Public Health 12, 121 (2012)](https://doi.org/10.1186/1471-2458-12-121) | Table 3 and methods | CC BY 2.0 |
| 6 | [Zhang et al., Frontiers in Earth Science 10, 1046052 (2023)](https://doi.org/10.3389/feart.2022.1046052) | Table 2, withering entry | CC BY |
| 7 | [Zeng et al., Entropy 24, 655 (2022)](https://doi.org/10.3390/e24050655) | §§2.1–2.2 and Table 7 | CC BY 4.0 |
| 8 | [Aditya et al., Frontiers in Sustainable Food Systems 7, 1220775 (2023)](https://doi.org/10.3389/fsufs.2023.1220775) | Factory steps (i)–(v), Table 5 and the text after it | CC BY |
| 9 | [Hadipour Zimsara et al., Energy Equipment and Systems 6(2), 201–209 (2018)](https://doi.org/10.22059/ees.2018.31537) | The passage quoting the Malawi study | CC BY according to OpenAlex. The article PDF states no licence. |
| 10 | [Wang et al., Food Chemistry: X 25, 102069 (2025)](https://doi.org/10.1016/j.fochx.2024.102069) | §2.1 | CC BY-NC-ND 4.0, facts only |
| 11 | [Yin et al., Foods 11, 2682 (2022)](https://doi.org/10.3390/foods11172682) | Title and §2.1 | CC BY 4.0 |
| 12 | [Wang et al., Frontiers in Nutrition 9, 877132 (2022)](https://doi.org/10.3389/fnut.2022.877132) | Materials and Methods, tea processing | CC BY |

**Not used for values.** These identify the product family or show that plants exist, but no number here comes from them:

- [Tea, Ullmann's Encyclopedia](https://doi.org/10.1002/14356007.a26_171.pub2), named in the issue. All rights reserved, not read for this brief.
- [World Bank agro-industry profile on tea](https://documents1.worldbank.org/curated/en/164561467989544368/pdf/FAU15000Agro0industry0profiles000tea.pdf), named in the issue. It confirms that black, oolong and green routes are commercial. No open licence was found in it.
- [Energy audit of the Ludhua tea factory, Tripura, India (CAG, 2024)](https://www.cag.org.in/sites/default/files/database/Ludhua%20TF%20DEA_Final.pdf). It is a named CTC factory with audited energy use, and the best lead for open points 1 and 5. Its CC BY-NC-SA licence does not fit this library, so its numbers need the publisher's permission.
- [Energy use in Kenyan tea factories, PLOS Climate (2024)](https://doi.org/10.1371/journal.pclm.0000329), CC BY. Its fuel and emission figures carry units that could not be reconciled.
