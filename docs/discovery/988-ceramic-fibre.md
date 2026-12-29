# Ceramic fibre: aluminosilicate wool blanket

[Issue #988](https://github.com/ChemE-as-Code/process-library/issues/988) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · priority P3

**Proposed brief, unreviewed.** Calculation maturity is not assessed and no process ID is reserved.

**Recommendation: model needled blanket of aluminosilicate wool, melted from alumina and silica sand in an electric
furnace and spun into fibre.** The route is commercial, and `alumina-1` and `quartz-sand-1` can supply both feeds. One
tonne of blanket takes about 1.40 t of batch. By analogy with a similar melt, melting takes about 2,200 kWh of
electricity. The yield from melt to product decides both figures, and its published range is wide (55–95 %).
**The product is classified in the EU as a carcinogen by inhalation**, so fibre control belongs in the first design.

Numbers in brackets refer to the [source register](#source-register). **ASSUMED** marks our own choices, *calculated*
marks our arithmetic, and **OPEN** marks what we could not source. Tonnes are metric.

## Why this product

"Ceramic fibre" covers several unrelated products. The wool has the best public data and a clear link to library feeds.

| Candidate | Decision |
| --- | --- |
| **Aluminosilicate wool (ASW), also called refractory ceramic fibre (RCF)** | **Selected** |
| Aluminosilicate-zirconia wool | Variant: same line, with 15–17 % ZrO₂ [1, Table 2.10, p. 74] |
| Alkaline-earth silicate (AES) wool | Main variant: same line, melted below 1,600 °C [1, p. 74]. Different classification, see [Fibre inhalation](#fibre-inhalation) |
| Polycrystalline alumina wool | Separate process: sol-gel spinning and firing |
| Silicon carbide, boron and boron nitride filaments, whiskers | Separate processes from chlorosilanes, boron halides or furnace reactions. Scale **OPEN** |

AES wool deserves a second look. NIOSH recommends replacing RCF with less durable fibres [2, p. 5]. We chose ASW because its
furnace data and its two library feeds are better documented. This is a modelling choice, not advice to use the product.

## Product and boundary

| Item | Reference case | Basis |
| --- | --- | --- |
| Product | Needled blanket, lubricant burned off, cut, rolled and packed | Process [1, p. 76] |
| Composition | 47 % Al₂O₃ and 53 % SiO₂ before impurities | ASSUMED, within 46–48 % and 52–54 % for a commercial spun grade [3, Example 4] |
| Form | 128 kg/m³ | ASSUMED, the density tested for that grade [3, Example 4] |
| Shot left in the blanket | 50 % by mass, particles above 45 µm | "About 50 %" [3, Example 4] |
| **Functional unit** | **1 t of saleable blanket, including its shot**, packaging not counted | |

**Shot** is melt that solidified as grains instead of fibre. Some falls out at the spinner and is waste. The rest stays in the
blanket and is sold with it. One tonne of this blanket therefore holds about 500 kg of true fibre (*calculated*).

- **Inside:** batch storage and mixing, melting, spinning, collection, needling, lubricant burn-off, trimming, packing,
  dust capture and cooling water.
- **Outside:** making alumina, sand and lubricant; electricity supply; boards, papers and shaped parts; installation,
  use and removal; waste treatment.

## Routes and demonstrated scale

| Route | How it works | Demonstrated scale | Decision |
| --- | --- | --- | --- |
| **Melt spinning** | Melt falls on fast rotating wheels | Commercial [1, p. 76; 3, Example 4]. Good results at 250–800 kg/h on 20 cm rotors [3, "Pour Rate"] | **Reference** |
| Melt blowing | A high-pressure air jet breaks up the melt | Commercial [1, p. 76; 3, Example 5]. Tonnage by route **OPEN** | Variant for bulk wool. Shorter fibre, typically more than 50 % shot, hard to make into blanket [3, Example 5] |
| Sol-gel or precursor spinning | An aluminium salt solution is spun and fired. One patent fires at about 700–2,000 °C [4, claim 2] | Commercial. One producer reported about 6,000 t/a of alumina fibre capacity in 2014 [5]. World total **OPEN** | Separate process |

**Industry size**

- **EU, 2005:** about 42,750 t of melted high-temperature wool. Four plants were running in 2010 [1, p. 33]. This is
  ASW and AES together. The split is **OPEN**.
- **United States:** 107.7 million lb of RCF in 1997 and an estimated 80 million lb a year around 2004 [2, p. 18]. That is
  48,900 t and 36,300 t (*calculated*).

The deployment evidence can therefore be recorded as **verified, commercial**, for melting with spinning or blowing.
The current tonnage is **OPEN**.

**Proposed size: 10,000 t/a of blanket**, ASSUMED. It is close to the EU average of 10,700 t per plant
(42,750 / 4, *calculated* from two different years).

## Process steps

| Step | Reference case | Sources and range |
| --- | --- | --- |
| 1. Batch | Alumina and sand from silos, weighed and mixed | [1, p. 74] |
| 2. Melting | Electric resistance furnace, about 2,000 °C, open top covered by unmelted batch | Furnace 2–3 m wide and about 1 m deep [1, p. 74] |
| 3. Fibre forming | Two 20 cm rotors | Preferred tap temperature 1,950–2,200 °C for aluminosilicates [3, tap stream temperature] |
| 4. Collection | Fibre drawn onto a moving belt by vacuum | [1, p. 76]. Loose shot and short fibre fall into a waste chute [3, description of FIG. 1] |
| 5. Needling | Lubricant added at collection, then needle felting | Polyethylene glycol solution [1, p. 158]. Dose **OPEN** |
| 6. Burn-off | Oven removes the lubricant | [1, p. 76]. Temperature and fuel **OPEN** |
| 7. Finishing | Cooling in drawn air, trimming, rolling, packing | [1, p. 304] |
| 8. Dust capture | Fabric filters on the furnace and all fibre steps | [1, pp. 158, 304] |

When spinning stops, the melt keeps flowing. It is quenched in water and reused where practicable [1, p. 76].

## Balance per tonne

**Yields.** The EU reference document gives two: more than 90 % from raw materials to melt, and 55–95 % from melt to
product. It calls the second an estimate, with the lowest values for difficult products [1, p. 157]. We use 95 % and 75 %,
the middle of each range (ASSUMED).

**Feeds.** Alumina: 0.40 % Na₂O and 0.60 % loss on ignition [6], so 99.0 % Al₂O₃ by difference. Sand:
98.5 % SiO₂, 0.5 % accessory oxides counted as Al₂O₃, and 1 % water [7].

**Steps** (*calculated*):

- Melt = 1,000 / 0.75 = 1,333.3 kg. Batch = 1,333.3 / 0.95 = 1,403.5 kg.
- With alumina *A* and sand *S*: *A* + *S* = 1,403.5 and
  (0.990 *A* + 0.005 *S*) / (0.985 *S*) = 47 / 53. This gives *A* = 655.9 kg and *S* = 747.6 kg.

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Alumina | 655.9 | **Blanket, including 500 kg of shot** | **1,000.0** |
| Silica sand, 1 % water | 747.6 | Loose shot and quenched melt | 200.0 |
| | | Trim and rejected blanket | 100.0 |
| | | Collected fibre dust | 33.3 |
| | | Water and ignition loss from the feeds | 11.4 |
| | | Other batch losses | 58.8 |
| **Total** | **1,403.5** | **Total** | **1,403.5** |

**Closure residual: 0.0 kg, by construction.** The losses follow from the two yields, so this does not test plant losses.

- **The split of the 333.3 kg lost after melting is ASSUMED:** 60 % shot and quenched melt, 30 % trim, 10 % dust. No source
  splits it. Only the total rests on a published range.
- **Water and ignition loss:** 0.006 × 655.9 + 0.01 × 747.6 = 11.4 kg.
- **Other batch losses:** 70.2 − 11.4 = 58.8 kg, by difference. Their form is **OPEN**.
- **Lubricant** is added and burned off, so it is outside this table. Its mass and combustion gases are **OPEN**.
- **Process CO₂:** none from the batch, because neither feed is modelled with carbonate.

**Oxide check** (*calculated*), with every loss except water and ignition loss at melt composition:

| Oxide | In feeds, kg | Blanket | Lost after melting | Other batch losses | Sum out |
| --- | ---: | ---: | ---: | ---: | ---: |
| Al₂O₃ | 653.1 | 469.1 | 156.4 | 27.6 | 653.1 |
| SiO₂ | 736.4 | 529.0 | 176.3 | 31.1 | 736.4 |
| Na₂O | 2.6 | 1.9 | 0.6 | 0.1 | 2.6 |

**Sensitivity to the melt yield** (*calculated*, 95 % from batch to melt):

| Melt to product | Melt, kg/t | Batch, kg/t | Alumina | Sand | Lost after melting |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 55 % | 1,818 | 1,914 | 894 | 1,020 | 818 |
| **75 %** | **1,333** | **1,404** | **656** | **748** | **333** |
| 95 % | 1,053 | 1,108 | 518 | 590 | 53 |

**Recycling.** Waste goes back to the furnace or into products where possible, but fibrous waste must first be processed,
and filter dust generally does not return to the furnace [1, p. 159]. If all shot, quenched melt and trim (300 kg) returned as
melt, the fresh batch would fall to (1,333.3 − 300) / 0.95 = 1,087.7 kg (*calculated*). Melting would still handle
1,333 kg. The real recycled share is **OPEN**.

## Melting energy

Melting is exclusively electric in this sector [1, p. 158], but the chapter gives no consumption per tonne.

**Nearest production data.** A Manville patent reports two production runs in a full-size open-top electric furnace. Both
melts contain about 14 % zirconia, so they are **an analogy**, not data for our grade.

| Run | Melt rate | Power | *Calculated*, kWh/kg melt | *Calculated*, kWh/t blanket at 75 % |
| --- | --- | ---: | ---: | ---: |
| P1, 49 % SiO₂, 37 % Al₂O₃ [8, col. 9 l. 56–66] | 1,083 lb/h = 491 kg/h | 800 kW | 1.63 | 2,170 |
| P2, 62 % SiO₂, 24 % Al₂O₃ [8, col. 9 l. 59–61; col. 10 l. 25–28] | 1,066 lb/h = 484 kg/h | 800 kW | 1.65 | 2,210 |

- **Reference estimate: about 2,200 kWh/t of blanket** (7.9 GJ/t). The plant value for our grade is **OPEN**.
- **It may be too low.** The patent says zirconia melts run faster than alumina-silica melts at the same energy input
  [8, col. 2 l. 40–44].
- **Yield matters more.** At 1.63–1.65 kWh/kg, a melt yield of 95 % gives 1,710–1,740 kWh/t and 55 % gives
  2,960–3,010 kWh/t (*calculated*).

**Theoretical lower check** (*calculated*). Heating the pure oxides from 25 °C to a liquid at 2,000 °C:

| Oxide | Heat, kJ/kg | Share | kJ/kg of melt |
| --- | ---: | ---: | ---: |
| Al₂O₃, corundum to liquid | 3,531 | 0.47 | 1,660 |
| SiO₂, quartz to liquid | 2,541 | 0.53 | 1,347 |
| **Melt** | | | **3,006 = 0.835 kWh/kg** |

That is about 1,110 kWh/t of blanket, half of the estimate above. The enthalpies come from the NASA polynomials [9]. Pure alumina
melts at 2,054 °C, so its liquid curve is extrapolated 54 K downwards. Heat of mixing, feed moisture and furnace
losses are left out. **This is a check on the order of magnitude, not a plant value.**

**Furnace size check.** Another Manville patent reports 733–804 lb/h, or 332–365 kg/h, for 54 % silica and 45 % alumina
in a commercial-size electric furnace [10, col. 4 l. 41–57]. The power is not given. For 10,000 t/a, 13,333 t of
melt over 8,000 h (ASSUMED) is 1,667 kg/h (*calculated*):

- at the zirconia-run rates of 484–491 kg/h: 3.4 furnaces, so **four**;
- at 332–365 kg/h: 4.6–5.0 furnaces, so **five or six**.

**Other energy.** Fans, compressors, rotors, needling and burn-off fuel are **OPEN**. Natural gas is often used
downstream, mainly for drying [1, p. 158].

## Fibre inhalation

**Exposure and risk for this design are not assessed.** This brief gives the legal status and what a design must provide.

| Topic | Selected product (ASW/RCF) | AES variant |
| --- | --- | --- |
| EU entry | Index 650-017-00-8: at most 18 % alkali and alkaline-earth oxides [11, Annex VI, Table 3] | Index 650-016-00-2: more than 18 % [11, Annex VI, Table 3] |
| EU harmonised classification | **Carcinogen, category 1B, H350i**: may cause cancer by inhalation | Carcinogen, category 2, H351 |
| Notes | A and R. Note R exempts fibres above a set diameter | A, Q and R. Note Q lifts the classification if specified tests are passed |

Our product holds about 0.2 % Na₂O (*calculated* above), far below the 18 % limit. The reference document says AES
wools are exonerated [1, p. 35]. That rests on test results for each fibre, and it is **not a statement that they are safe**.

**Exposure limits**

| Jurisdiction | Value | Status |
| --- | --- | --- |
| European Union | 0.3 fibres/ml, 8-hour average, for RCF classified as carcinogenic | Binding limit [12, Annex III]. Member States may be stricter; national values **OPEN** |
| United States | 0.5 fibres/cm³, average over up to 10 h/day and 40 h/week | NIOSH recommendation, not a legal limit [2, p. 1] |

- **The limits do not remove the risk.** NIOSH states that cancer risk may remain at its recommended limit and asks for less
  than 0.2 fibres/cm³. Even there, it estimates 0.03 to 0.47 lung cancers per 1,000 workers [2, p. 100].
- **Evidence.** Long-term inhalation caused lung cancer in rats and mesothelioma in hamsters. Studies of production workers
  found pleural changes and breathing symptoms, but no increase in deaths from these cancers at that time [2, p. 101].
- **Sale to the public.** The entry is on the EU list behind the restriction on supplying category 1B carcinogens to the general
  public [11, Article 57, amending REACH Annex XVII, point 28]. Current scope and exemptions must be checked.
- **REACH authorisation status** is **OPEN**: ECHA's own pages could not be opened during this work.

**What the design must include**

- Enclosed fibre forming, collection and needling under suction, and extraction at every cutting and packing point.
- Fabric filters. EU best-practice levels are 1–5 mg/Nm³ of dust from downstream steps, with the lower end for
  ASW/RCF, and <5–20 mg/Nm³ from the furnace [1, Tables 5.54 and 5.55, pp. 375–376]. Air flows are **OPEN**, so emissions
  per tonne cannot be calculated.
- Sealed handling of the 33 kg of fibre dust and 100 kg of trim per tonne. Both are fibrous waste.
- Safe filter changes and furnace rebuilds. Electrodes and lining need work about every three months [1, p. 35], and the
  lining is replaced about every six [1, p. 159].
- Fibre monitoring, respirators where controls are not enough, and health checks [2, pp. 1–7].

**Other hazards to study:** melt near 2,000 °C meeting quench or cooling water, high electric current, respirable quartz
from the sand (EU limit 0.1 mg/m³ [12, Annex III]), and burn-off fumes. Removing used linings can also release
crystalline silica [2, p. 4]. That is outside the gate, but users need to be told.

## Water

Cooling circuits, usually closed, and cleaning are the main uses. Losses are evaporation and purge [1, pp. 157, 159]. All
quantities are **OPEN**, including the quench water.

## Library overlap

Checked on 29 December 2026.

| Entry | Relation |
| --- | --- |
| `alumina-1` | Supplies smelter-grade alumina. One patent lists a metallurgical-grade alumina as suitable [10, col. 3 l. 17–22]. The reference plant needs 6,560 t/a, about two days of its 3,000 t/d output |
| `quartz-sand-1` | Supplies sand. Plant demand is 7,480 t/a, against about 80,000 t/a at 10 t/h and 8,000 h. **Its iron content is not established**, and the limit for this melt is **OPEN** |
| [Industrial clay, #780](780-industrial-clay.md) | Calcined kaolin is the other common feed [2, p. 2]. A variant with more iron and titanium to account for |
| `lime-1`, `dolomite-quarry-crushed` (open dataset) | Possible feeds for the AES variant, which would add process CO₂ if carbonates are used |
| `glass-wool` and `stone-wool` in `lci/open/glass.yaml` | Lower-temperature insulation wools, made in other furnaces. **Not a proxy** for this product |
| `refractory-bricks` in `lci/open/building-products.yaml` | Another furnace lining material. No duplication |
| [Synthetic mullite, #1694](1694-synthetic-mullite.md) | Same oxides, but a sintered grain |
| [Technical ceramics, #782](782-technical-ceramics.md) | Shaped and fired parts, no fibre forming |

No process, brief or open dataset for ceramic fibre was found. **Missing upstream data:** low-iron sand, polyethylene glycol
lubricant, furnace electrodes, and zirconia for the zirconia variant.

## Open points

1. Metered electricity per tonne of melt for an alumina-silica grade.
2. Melt yield for blanket, and the real split into shot, trim, quenched melt and dust.
3. Air flows, fan power and measured fibre emissions.
4. Lubricant dose, burn-off fuel and exhaust gas.
5. Recycled share, and the treatment of fibrous waste.
6. Iron and alkali limits for the feeds.
7. Current production by fibre type and by spinning or blowing.
8. **For a maintainer:** whether ASW or AES should be the first process. AES would avoid the category 1B entry but needs its own
   batch, yield and furnace data.

**Priority: keep P3.** The route is proven and both feeds are in the library, so a concept process is feasible. But the volume is
small, and the two numbers that decide the result (points 1 and 2) are not yet plant data. Obtain those before building.

## Source register

Read on 29 December 2026. Facts were taken and restated in our own words. No text, table or figure is copied.

| No. | Source | Used for | Reuse |
| --- | --- | --- | --- |
| 1 | Scalet et al., European Commission JRC, *Best Available Techniques Reference Document for the Manufacture of Glass*, EUR 25786 EN, 2013. [Commission page](https://bureau-industrial-transformation.jrc.ec.europa.eu/reference/manufacture-glass-0); read from [this copy](https://mepr.gov.ua/wp-content/uploads/2023/05/GLS_Adopted_03_2012_0_ENG.pdf). Printed page numbers | Route, yields, EU scale, dust levels | Free re-use under Decision 2011/833/EU, except third-party parts |
| 2 | NIOSH, *Criteria for a Recommended Standard: Occupational Exposure to Refractory Ceramic Fibers*, publication 2006-123, May 2006. [Archived chapters 1](https://webarchive.library.unt.edu/web/20090506163555/http:/www.cdc.gov/niosh/docs/2006-123/pdfs/2006-123Ch1.pdf), [3](https://webarchive.library.unt.edu/web/20090506163555/http:/www.cdc.gov/niosh/docs/2006-123/pdfs/2006-123Ch3.pdf) and [8](https://webarchive.library.unt.edu/web/20090506163555/http:/www.cdc.gov/niosh/docs/2006-123/pdfs/2006-123Ch8.pdf) | US scale, health evidence, recommended limit | US government work |
| 3 | Thermal Ceramics, [US 10,894,737 B2](https://patents.google.com/patent/US10894737B2/en), melt-formed inorganic fibres. Web text without column numbers, so cited by heading | Composition, shot, pour rate, tap temperature | US patent, facts only |
| 4 | [US 4,159,205](https://patents.google.com/patent/US4159205A/en), polycrystalline oxide fibres | Sol-gel variant | US patent, facts only |
| 5 | MONOist, [news item on Mitsubishi Plastics' alumina fibre](https://monoist.itmedia.co.jp/mn/articles/1408/27/news054.html), 27 August 2014, in Japanese | Scale of the sol-gel variant only | No open licence, one fact cited. Not used in any calculation |
| 6 | This library, `processes/alumina-1/DESIGN.md`, product basis | Alumina composition | CC BY 4.0 |
| 7 | This library, `processes/quartz-sand-1/DESIGN.md`, product basis | Sand composition | CC BY 4.0 |
| 8 | Manville Service Corporation, [US 4,555,492](https://patents.google.com/patent/US4555492A/en), high temperature refractory fiber, 1985 | Melt rate and power | US patent, facts only |
| 9 | NASA Glenn, CEA [`thermo.inp`](https://github.com/nasa/cea/blob/main/data/thermo.inp), records `AL2O3(L)` and `SiO2(L)`, enthalpy from 298.15 K. The records cite Gurvich et al., 1991 and 1996, not read here | Theoretical melting heat | Repository licence Apache-2.0, coefficients not copied |
| 10 | Johns-Manville Corporation, [US 4,251,279](https://patents.google.com/patent/US4251279A/en), alumina-containing fiber, 1981 | Furnace melt rate, alumina grade | US patent, facts only |
| 11 | [Regulation (EC) No 1272/2008](https://eur-lex.europa.eu/eli/reg/2008/1272/oj), consolidated text of 1 February 2025 | Classification, notes, link to REACH | EU law, Decision 2011/833/EU |
| 12 | [Directive 2004/37/EC](https://eur-lex.europa.eu/eli/dir/2004/37/oj), consolidated text of 8 April 2024. The fibre limit was added by [Directive (EU) 2017/2398](https://eur-lex.europa.eu/eli/dir/2017/2398/oj) | Exposure limits | EU law, Decision 2011/833/EU |

**Not used:** the Ullmann chapters named on the issue were not read. No value comes from them or from a licensed database.
Later changes to sources 11 and 12 were not checked.
