# Calcium metal: crowns by vacuum reduction of lime with aluminium

**Unreviewed discovery brief for [#881](https://github.com/ChemE-as-Code/process-library/issues/881) under tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** Library priority P3. No process ID is reserved. Calculation maturity and review: **not assessed**.

Numbers in brackets point to the [source register](#source-register). **ASSUMED** marks a value chosen here, **OPEN** a value without a usable source, and *calculated* our own arithmetic.

**Recommended first model:** commercial calcium metal, sold as crowns, made by reducing briquetted lime with aluminium powder in externally heated vacuum retorts.

Five findings shape the model:

1. **The route is industrial.** One review puts Chinese output by this route at 30,000–35,000 t in 2011, against 4,000–6,000 t by electrolysis [1].
2. **Much of the lime never becomes metal.** The patent's own reaction leaves 40% of the calcium in the residue, even at full conversion [2]. We calculate 2.9 t of residue per tonne of crowns.
3. **Aluminium is the main purchased burden.** The reference case uses 0.67 t per tonne of crowns (*calculated*).
4. **The quicklime of `lime-1` does not meet the feed limits.** It has too much magnesia and too many other impurities for the patent's process.
5. **The furnace energy is OPEN.** We found no metered figure, so no energy or carbon total is given.

## Product choice

| Candidate | Evidence | Decision |
| --- | --- | --- |
| **Commercial crowns** | 98.8% Ca in US practice [3]; about 99% at the Pfizer plant in Canaan, Connecticut [4] | **Selected.** It is the direct product of the retort, and it has the best data |
| Redistilled calcium | 99.5% Ca after redistillation [3] | **Variant.** One more vacuum step; its yield and energy are OPEN |
| Calcium-aluminium master alloy | Industrial. Two Chinese makers each state about 2,000 t/a [14, 15]. Sold in several blends for lead alloying [12] | **Variant.** Calcium metal is an input, so it belongs downstream |
| Calcium-silicon | Industrial, in arc furnaces. One Chinese group reports 7,986 t made in the first half of 2015 [16]. Another maker states 42,000 t/a from three 30 MVA furnaces [17] | **Variant.** A separate product that needs its own brief |

**How firm the alloy tonnages are**

- **Calcium-silicon.** The 7,986 t is reported output for a half year, published by the maker's state-owned parent group [16]. The 42,000 t/a is a company statement from an interview on 2019 and early 2020 business; it fits the 3,600 t per month given there [17]. The same interview puts the large furnaces of five Chinese makers at 100,000–120,000 t/a together. The charge is quartz, limestone and coal-based carbon [17], so no calcium metal is needed.
- **Calcium-aluminium.** Both figures are the makers' own claims, and we found no audited output. One is a stated capacity from 2022 [14]. The other is undated, and another sales page of the same firm gives only "over 1,000 t" a year for all its calcium alloys [15]. Total world output is OPEN.

**Functional unit:** 1 t of calcium crowns at 98.8 wt% Ca, at the plant gate, before crushing and packing. The guaranteed specification of a named seller is OPEN. One paper lists at least 98% Ca for commercial metal [5, Table 7].

### Overlap with the library

| Entry | What it covers | Why calcium metal is different |
| --- | --- | --- |
| [Ferrotitanium brief, #840](840-aluminothermic-ferrotitanium.md) | Aluminium reduces ilmenite in an open hearth, and the metal is tapped as a liquid | Here the reduction absorbs heat, runs under vacuum, and the metal leaves as vapour |
| [Primary magnesium brief, #787](787-primary-magnesium.md) | Ferrosilicon reduces calcined dolomite in vacuum retorts | Closest in equipment. The feed, reductant and residue differ, but a batch-retort block could serve both |
| [`aluminium-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/aluminium-1/DESIGN.md) | Primary aluminium ingot | Upstream supplier. Making powder from ingot is not covered |
| [`lime-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/lime-1/DESIGN.md) | Commercial quicklime | Upstream, but outside the feed limits (see [Feed](#feed)) |
| [`silicon-metal-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/silicon-metal-1/DESIGN.md) | Carbon reduces quartz in an arc furnace | No shared step. It would matter only for calcium-silicon |

## Route choice

| Route | Demonstrated scale | Decision |
| --- | --- | --- |
| **Aluminium reduction in vacuum retorts** | China 30,000–35,000 t in 2011; USA about 1,000–2,000 t/a [1]. Haley, Ontario: capacity about 900 t/a in 1995, part of it able to switch to magnesium [6] | **Selected.** Largest reported output, and open data on charge, cycle and crown weight |
| Electrolysis of molten calcium chloride | China 4,000–6,000 t in 2011 [1]. The older US process ran at 60% current efficiency and trapped salt in the metal [3] | **Rejected as the reference.** Industrial, but no open plant balance found |
| Electrolysis into liquid tin, then electrorefining | Laboratory only: 8 A and 4 A cells [3, Table 2] | **Rejected.** Not demonstrated at plant scale |
| Aluminium reduction in a molten slag at 1,500–1,800 °C | Patent proposal [7]. Industrial use OPEN | **Rejected** for lack of scale evidence |
| Induction-heated vacuum furnace | One patent example, 300 kg charge [8] | **Rejected.** The claimed output breaks the aluminium balance (see below) |

**Scale evidence is dated.** The Chinese figures are for 2011 and come from a review, not from the producers. Another paper estimates world capacity at 25,000–27,000 t/a [5], which is less than the Chinese output in [1]. In 1995 world production was put at only about 2,500 t/a [6]. Current output is OPEN.

**The rejected induction example.** It charges 300 kg with 9% aluminium and claims 80.83 kg of calcium [8]. Its 27 kg of aluminium can release at most 60 kg (*calculated*). The gap is not explained, so we use neither the yield nor the stated 15,000 kWh/t.

**Electricity of the laboratory cells.** From the reported voltages and current efficiencies [3, Table 2], electrowinning needs 1.337 × 4.5/0.91 = 6.6 kWh and electrorefining 1.337 × 1.6/0.85 = 2.5 kWh per kg Ca (*calculated*, direct current only). Heating is excluded.

**The two metals are not fully interchangeable.** One alloy supplier uses electrolytic calcium for its lead-battery grades with at most 0.10% Mg, and retort calcium where more magnesium is acceptable [12]. The reference case therefore represents the second market.

## Boundary

| | Content |
| --- | --- |
| Feeds | Low-magnesia quicklime, aluminium powder, furnace energy, electricity, cooling water, argon |
| Inside | Lime grinding, mixing, briquetting, vacuum reduction, condensation, argon break, crown removal, residue discharge, dust collection |
| Outside | Quarrying and calcination, aluminium smelting and powder making, redistillation, alloying, cored wire, packing, use of the residue |
| Outlets | Calcium crowns, magnesium-rich condensate, calcium aluminate residue, lime dust, vacuum pump exhaust, furnace flue gas |
| Scale | **ASSUMED** 900 t/a, to match the capacity reported for Haley [6] |

Calcination stays outside so that `lime-1`, or a purer variant of it, can supply the lime. Some plants calcine on site [4].

```text
 low-magnesia lime     aluminium powder
        |                     |
        v                     v
   [ grinding ] -----> [ mixing, briquetting ] ---> lime dust, recycled
                              |
                              v
  furnace energy ---> [ vacuum retort, 1170 C ] ---> calcium aluminate residue
                              |
                              | Ca vapour, some Mg
                              v
   cooling water ---> [ zoned condenser ] ---> Mg-rich condensate
                              |        \
                              |         +---> vacuum pumps ---> exhaust
                              v
        argon ------> [ vacuum break, crown removal ]
                              |
                              v
                      calcium crowns, 98.8% Ca
                              |
                              v
                  (variant) redistillation, 99.5% Ca
```

## Reported operation

| Item | Reported value | Source |
| --- | --- | --- |
| Lime fineness | About 70% through 200 mesh | [2], column 1 |
| Briquettes | 15–18 g, apparent density about 2.2 | [2], column 1 |
| Aluminium | 5–20% above the theoretical amount | [2], column 1 |
| Aluminium per part of quicklime | 0.15, 0.22 and 0.35 by mass in three examples | [9], examples 1, 3 and 2 |
| Charge per retort | 100 lb (45.4 kg) | [2], column 2 |
| Temperature | About 1,170 °C | [2], column 2 |
| | 1,100–1,200 °C | [4], section B |
| | 1,200–1,250 °C for an industrial rate | [5], p. 60 |
| | 1,050–1,300 °C | [9], step 5 |
| Pressure | 10 µm Hg (1.3 Pa) or lower | [2], column 2 |
| | Below 13 Pa | [4], section B |
| | About 0.001 atm (101 Pa) | [10] |
| Batch time | 12, 17 and 24 h of heating | [2], column 2 |
| | About 24 h | [4], section B |
| Calcium condenser zone | 680–740 °C | [2], column 2 |
| Magnesium condenser zone | 275–350 °C | [2], column 2 |
| Redistillation | 900–925 °C, below 6.6 Pa | [4], section B |
| Aluminium use | Only about 60% utilised | [3], p. 2 |

**Laboratory check.** Tests on magnesium-plant residue recovered 72% of the calcium at best, at 1,300 °C with 50% extra aluminium for 8 h [1]. At 1,200 °C it never exceeded 21%. That feed is not lime, so these figures do not set the reference case.

**Pressure limit.** An indexed abstract gives the equilibrium calcium pressure with tricalcium aluminate as 31.3 Pa at 1,373 K and 91.6 Pa at 1,460 K [11]. Interpolating gives about 75 Pa at 1,170 °C (*calculated*). The pumps must therefore hold a pressure well below that. We could not open the full paper.

## Feed

The patent asks for lime with no more than about 1% magnesia and 3% total impurities [2, claim]. Magnesium vaporises with the calcium and spoils the crown. Another source allows at most 0.2% loss on ignition [5, p. 61].

| Limit | Requirement | `lime-1` quicklime |
| --- | ---: | ---: |
| MgO | about 1% [2] | 1.6% |
| Everything except CaO | 3% [2] | 6.4% |
| Loss on ignition | 0.2% [5] | about 1.5%, as residual CO₂ |

A link to `lime-1` needs a purer stone and harder burning. The model must not take its present product unchanged. The reference feed is **ASSUMED** at 97% CaO, the patent's limit. Lime from acetylene production is named as another suitable feed [2].

## Reaction

Sources disagree on which aluminate forms. That choice sets the largest share of the calcium that can be recovered.

| Final aluminate | Reaction | Highest Ca recovery | Lowest CaO, t/t Ca |
| --- | --- | ---: | ---: |
| 3CaO·Al₂O₃ | 6 CaO + 2 Al → 3 Ca + 3CaO·Al₂O₃ | 50% | 2.80 |
| **2CaO·Al₂O₃, as written in [2]** | 5 CaO + 2 Al → 3 Ca + 2CaO·Al₂O₃ | **60%** | **2.33** |
| 12CaO·7Al₂O₃, used in [5] | 33 CaO + 14 Al → 21 Ca + 12CaO·7Al₂O₃ | 64% | 2.20 |

Recovery and lime demand are *calculated*. Every row needs at least 0.449 t of aluminium per tonne of calcium.

**Heat.** For 3 CaO + 2 Al → 3 Ca + Al₂O₃ at 298 K, the formation enthalpies [13] give 3 × 635.1 − 1,675.7 = +229.6 kJ, or 1.9 MJ per kg of solid calcium (*calculated*). The reaction absorbs heat, unlike most aluminium reductions. Heating the charge, vaporising the calcium, aluminate formation and furnace losses are not included.

## Yield basis

**The patent's recoveries cannot refer to all the calcium charged.** It reports 85.8, 92.0 and 96.0% [2], yet its own reaction allows only 60%. We read them as shares of the calcium that the reaction can release.

**The crown weights point to a lower yield.** The table below assumes the same 100 lb charge for those trials (**ASSUMED**; the patent does not say) and pure CaO and Al.

| Aluminium, % of theory | Cycle, h | Crown [2], lb | Share of releasable Ca, *calculated* | Al used, t/t crown, *calculated* | Al utilisation, *calculated* |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 100 | 12 | 18.1 | 50% | 0.89 | 50% |
| 100 | 16 | 23.2 | 65% | 0.70 | 65% |
| 110 | 12 | 21.0 | 59% | 0.83 | 54% |
| **110** | **16** | **26.2** | **74%** | **0.67** | **67%** |
| 120 | 12 | 21.7 | 62% | 0.86 | 52% |
| 120 | 16 | 24.1 | 69% | 0.78 | 58% |

The reference is the bold row: 110% aluminium for 16 h. Its aluminium utilisation of 67% is close to the 60% that the Bureau of Mines reports for industry [3]. The claimed 92% recovery at 17 h would mean 84%. The gap between the two sets of patent figures is unexplained.

## Mass balance

**Basis:** 1,000 kg of crowns, 110% aluminium, 26.2 lb of crown per 100 lb of CaO and Al. All values are *calculated*. For the balance the crown counts as pure calcium, which overstates its calcium by 1.2%.

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| CaO in lime | 3,150 | Calcium crowns | 1,000 |
| Other lime constituents, 3% | 97 | Al₂O₃ in residue | 848 |
| Aluminium powder, taken as pure | 667 | CaO in residue | 1,751 |
| | | Unreacted aluminium in residue | 218 |
| | | Lime impurities in residue | 97 |
| **Total** | **3,914** | **Total** | **3,914** |

**Residual: 0 kg, by construction.** The outputs follow from the inputs and the reaction, so closure is no proof of the yield. No source reports a weighed balance.

| Element | In, kg | Crown, kg | Residue, kg |
| --- | ---: | ---: | ---: |
| Calcium | 2,251 | 1,000 | 1,251 |
| Aluminium | 667 | 0 | 667 |

**What the balance leaves out**

- **Losses to vapour and side deposits.** Calcium and magnesium also condense outside the crown [2]. One laboratory run lost 3.86% of its aluminium as vapour [1]. Both are counted in the residue here.
- **Magnesium.** At the 1% limit the lime brings up to 32 kg of MgO, or 20 kg of Mg. How it splits between crown, condensate and residue is OPEN.
- **Upstream CO₂.** Calcining limestone to this much CaO releases 2,470 kg of CO₂ (*calculated*). It belongs to the lime supplier.

**Sensitivity per tonne of crowns, *calculated***

| Case | Lime, 97% CaO, t | Aluminium, t | Residue, t |
| --- | ---: | ---: | ---: |
| 110% Al, 12 h crown weight | 4.05 | 0.83 | 3.88 |
| 60% aluminium utilisation [3], same charge ratio | 3.64 | 0.75 | 3.39 |
| **Reference: 110% Al, 16 h crown weight** | **3.25** | **0.67** | **2.91** |
| 110% Al, claimed 92% recovery | 2.61 | 0.54 | 2.15 |

### Residue and by-products

- **Calcium aluminate residue.** The Pfizer plant stored it on land as non-reactive waste [4]. Others propose it for cement [5, 9]. The reference treats it as waste with **no credit**, because no sale was found.
- **Unreacted aluminium.** At 218 kg per tonne of crowns it makes up about 7% of the residue. Slag from a laboratory test was also described as a mixture of aluminium and alumina [5, Table 8]. Test the residue for hydrogen release in water before choosing its outlet.
- **Lime dust.** The Pfizer plant reported 40 t/a. The same source says both that it was dumped on land and that it was fully recycled [4].
- **Magnesium-rich condensate.** One patent reports 3.4% Mg in it, and 0.25% Mg on average in the crown [10]. Its outlet is OPEN.

## Retorts and energy

**Retort count.** One crown weighs 26.2 lb, or 11.9 kg. With 16 h of heating, 2 h to empty and refill (**ASSUMED**) and 8,000 h/a (**ASSUMED**), a retort makes 5.3 t/a. A 900 t/a plant then needs about 170 retorts (*calculated*).

| Energy item | Status |
| --- | --- |
| Reaction heat | 1.9 GJ/t of crowns at 298 K, *calculated*. A lower bound for the heat needed |
| Furnace fuel or electricity | **OPEN.** One patent says coal-heated retorts burn 6 t of coal per tonne of calcium [8]. It promotes a rival furnace and gives no data, so we do not use it |
| Vacuum pumps, grinding, briquetting | **OPEN** |
| Electricity in the aluminium | About 9.0 MWh/t of crowns, *calculated* from the 13.49 kWh/kg (direct current) of `aluminium-1`. Powder making is not included |

Do not borrow the furnace heat from the magnesium brief. The temperature, charge and crown weight all differ.

## Hazards

These points are our own engineering judgement unless a source is given.

- Calcium reacts with water and releases hydrogen [4]. Keep crowns dry, and use a dry extinguishing agent for metal fires.
- The vacuum is broken with argon [4]. Air could ignite the hot metal.
- A water-cooled condenser sits next to calcium. A leak could release hydrogen inside the retort.
- Fine aluminium powder can explode as dust. Mixing with lime must stay dry.
- Sodium and potassium from the lime condense at the cold end [10], and the deposit can ignite in air.

## Open questions

1. What does a current producer guarantee for commercial crowns: calcium, magnesium, aluminium and nitrogen?
2. What are the metered lime, aluminium, fuel and electricity use of a running plant?
3. What charge weight applied to the crown trials in [2]? This decides between the 74% and 92% yields.
4. Which aluminates form in industrial residue, and how much metallic aluminium remains?
5. Is the residue sold anywhere, and to what specification?
6. What do retorts cost per tonne of metal, and how long do they last?
7. What are the yield and energy of redistillation?
8. What is world output today, by route?

**Before modelling,** settle questions 2 and 3. Without them the model can carry a mass balance but no credible energy result.

## Source register

Facts only are used, in our own words. No text, table or figure is reproduced.

| No. | Source | Used for | Licence or status |
| --- | --- | --- | --- |
| 1 | [Taşyürek, Buğdaycı and Yücel, Metals 8, 383 (2018)](https://doi.org/10.3390/met8060383) | Output by route, laboratory recovery | Open access, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| 2 | [Pidgeon and McCatty, US 2,464,767 (1949)](https://patents.google.com/patent/US2464767A/en) | Charge, reaction, conditions, crown weights, lime limits | Expired US patent; facts only |
| 3 | [Lukasko and Murphy, US Bureau of Mines RI 9315 (1990)](https://stacks.cdc.gov/view/cdc/10456) | Purity, aluminium utilisation, electrolysis data | US federal work, public domain in the US |
| 4 | [US EPA, mineral processing sector report, Calcium Metal](https://archive.epa.gov/epawaste/nonhaz/industrial/special/web/pdf/id4-cal.pdf) | Pfizer plant, operation, wastes. Its process description cites an encyclopedia, so it is not independent plant data | US federal work; facts only |
| 5 | [Hoda et al., Kemija u industriji 62, 55–63 (2013)](https://hrcak.srce.hr/98103) | Reaction, temperature, lime limits, residue, world capacity | Free to read, licence not confirmed; facts only |
| 6 | [McCutcheon, Calcium, Canadian Minerals Yearbook 1995](https://bac-lac.wayback.archive-it.org/web/20061103034943/http:/nrcan.gc.ca/mms/cmy/content/1995/16.pdf) | Haley capacity, world production in 1995 | Government of Canada publication, no open licence assumed; facts only |
| 7 | [US 4,582,532 (Aluminum Company of America, 1986)](https://patents.google.com/patent/US4582532A/en) | Molten-slag route | Patent; facts only |
| 8 | [CN 101671780 A](https://patents.google.com/patent/CN101671780A/zh) | Induction furnace example, coal claim | Patent; facts only |
| 9 | [CN 1460726 A](https://patents.google.com/patent/CN1460726A/zh) | Charge ratios, conditions, residue use | Patent; facts only |
| 10 | [Timm, US 3,301,665 (1967)](https://patents.google.com/patent/US3301665A/en) | Magnesium separation, pressure | Expired US patent; facts only |
| 11 | [Jacob and Srikanth, High Temp. Mater. Process. 9, 77–92 (1990)](https://doi.org/10.1515/HTMP.1990.9.2-4.77) | Equilibrium pressures, read from the indexed abstract only | Licence not confirmed; facts only |
| 12 | [Mag Specialties, specialty metals brochure](https://www.magspecialtiesinc.com/wp-content/uploads/2017/08/specialty_metals.pdf) | Calcium-aluminium grades and the calcium behind them | Supplier document, no open licence; facts only |
| 13 | [Robie and Hemingway, USGS Bulletin 2131 (1995)](https://pubs.usgs.gov/bul/2131/report.pdf) | Formation enthalpies of lime and corundum | US federal work, public domain in the US |
| 14 | [LuCheng JinLiDa Metal Materials, company news (26 October 2022)](https://www.harvest-enterprise.com/news-show-47.html) | Calcium-aluminium capacity | Company web page, all rights reserved; facts only |
| 15 | Linzhou Hongrui Metals Process, [supplier profile](https://lzhr.suppliergo.com/) and [second sales page](https://www.made-in-china.com/showroom/198584/) | Calcium-aluminium output claim, and the lower claim for all calcium alloys | Company web pages, undated, no open licence; facts only |
| 16 | [Shaanxi Nonferrous Metals Holding Group, news of 24 August 2015 (in Chinese)](https://www.yousergroup.com/SubModule/Detail.aspx?id=4726&classId=47&channel_id=2) | Calcium-silicon output, first half of 2015 | Company web page, all rights reserved; facts only |
| 17 | [Asian Metal, interview with Ningxia Ketong New Material Technology (2020, in Chinese)](https://wap.asianmetal.cn/interview/2020/interview_zhangruipeng.shtml) | Calcium-silicon furnaces, output, raw materials, Chinese capacity | Trade press, all rights reserved; facts only |

**Atomic weights** are rounded values: Ca 40.078, Al 26.982 and O 15.999.

**Encyclopedia records** for the topic are the chapters named in the issue: [Kirk-Othmer](https://doi.org/10.1002/0471238961.0301120308090202.a01) and [Ullmann](https://doi.org/10.1002/14356007.a04_515.pub2). No values were taken from them directly.
