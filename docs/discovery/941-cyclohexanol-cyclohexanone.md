# Cyclohexanone and KA oil by air oxidation of cyclohexane

[Issue #941](https://github.com/ChemE-as-Code/process-library/issues/941) · P3 ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174)

**Recommendation: use cyclohexanone of 99.95 wt% as the reference product, made by air oxidation of cyclohexane, decomposition of the hydroperoxide, distillation, and dehydrogenation of the cyclohexanol.** This is the main route missing from the library: `cyclohexanone-1` starts from phenol. KA oil, the mixture of cyclohexanol and cyclohexanone, is an intermediate that can also be sold.

One tonne of product needs about **1,071 kg of fresh cyclohexane** at the 80% yield reported for conventional plants, and about 27.6 t of recycled cyclohexane. The best stream data come from one patent (1). Its own claim of 1,001 kg is not used, because it is too low to supply the carbon in the products and wastes the patent reports.

No process ID is selected or reserved. Calculation maturity and review are both **not assessed**. This is an unreviewed discovery brief, not a design.

Numbers in parentheses such as (1) point to the [sources](#sources). **ASSUMED** marks a choice or estimate without a source, **OPEN** a gap, and *calculated* a value derived here. t is a metric tonne.

## Product and grade

| Property | Basis | Status |
| --- | --- | --- |
| Reference product | Cyclohexanone, C6H10O, 99.95 wt% | Product of the patent example (1, ¶0036); same purity as `cyclohexanone-1` |
| Sold grade | Technical grade: at least 99.50%, cyclohexanol at most 0.50%, water at most 0.08 wt% | Distributor data sheet (2). The reference product meets the purity limit |
| KA oil, sold | 20–80% of each of the two, water at most 4.0% | AdvanSix data sheet (3). It calls these typical values |
| KA oil, this route | 40.8 wt% cyclohexanol and 59.2 wt% cyclohexanone, on a cyclohexane-free basis | *Calculated* from (1, ¶0035); falls inside (3) |

**Why cyclohexanone and not KA oil.** Both library consumers take cyclohexanone, and the consumption data are given per tonne of cyclohexanone. A KA oil plant would stop before the dehydrogenation and suits adipic acid only.

The alcohol share depends on how the hydroperoxide is decomposed. `adipic-acid-1` quotes a ketone to alcohol ratio of 1 : 2 for cobalt-catalysed plants and 1 : 10 for the borate route (its DESIGN.md, D-002). The patent example gives about 1.5 : 1.

## Routes and demonstrated scale

| Route | Demonstrated scale | Process evidence | Decision |
| --- | --- | --- | --- |
| **Cyclohexane air oxidation, then hydroperoxide decomposition** | About **1.68 Mt/a** of cyclohexanone capacity in China in 2019 (4, PDF p. 18). One 150 kt/a plant approved in 2017 (5); whether it runs is **OPEN** | Stream data for 13.2 t/h of cyclohexanone (1, ¶0023–0037); consumption per tonne (4, Table 2) | **Selected** |
| Cyclohexane oxidation with boric acid | **OPEN** | 4–25% conversion at 140–180 °C; borate esters are hydrolysed and the boric acid is recycled (6, columns 1–2) | Variant with a solids loop |
| Benzene to cyclohexene, then hydration | **170 kt/a** of cyclohexanol in Mizushima, Japan, in 2018; started at 60 kt/a in 1990 (7) | 1.067 t of benzene per t of cyclohexanone, with 0.259 t of cyclohexane as co-product (4, Tables 2 and 3) | Main alternative |
| Benzene to cyclohexene, then esterification and hydrogenation | **2 × 200 kt/a** of cyclohexanone in Hunan, started in December 2023 and May 2024 (8) | About 95% carbon use; makes ethanol from acetic acid (8) | Newest route; no stream data found |
| Phenol hydrogenation | **OPEN.** AdvanSix sells KA oil with a phenol limit (3), but no plant capacity was found | `cyclohexanone-1`, modelled at 89.8 kt/a | Already in the library |

**Why cyclohexane oxidation.** It fills a named gap, it has the most stream data, and its feed and both consumers are in the library. A 2012 patent says it made 90% of the world's cyclohexanone (9, column 1); that share is likely lower today.

**The case against it.** It is the least efficient of the benzene-based routes. Sinopec puts its carbon use at about 80%, against about 95% for the two cyclohexene routes (8). Sinopec sells a competing technology, but the 80% agrees with the other sources below. New plants may well choose another route, so this entry would describe the existing industry rather than the best available one.

## Proposed basis and battery limits

| Item | Basis | Status |
| --- | --- | --- |
| Functional unit | 1 t of cyclohexanone at 99.95 wt%, at the plant gate | Selected |
| Capacity | 89.8 kt/a, 8,000 h/a, 11.2 t/h | **ASSUMED**, equal to `cyclohexanone-1`. The patent example is 13.175 t/h, or 105 kt/a at the same hours |
| Cyclohexane | 99.86 wt% from `cyclohexane-1`; counted as pure below | Purity needed by the oxidation is **OPEN** |
| Overall molar yield | 80% of fresh cyclohexane to cyclohexanone | Conventional plants (1, ¶0003–0004) |
| Conversion per pass | 3.7% | *Calculated* below |
| Oxidation | About 155–166 °C and about 9 bar | 166 °C (1, ¶0023); 155 °C and 8.8 bar at Flixborough (10) |
| Caustic soda | 334 kg/t at 32 wt% | (1, ¶0037) |

**Inside:** oxidation, off-gas scrubbing, hydroperoxide decomposition, washing, cyclohexane recycle, product distillation, dehydrogenation, storage.

**Outside:** benzene hydrogenation, caustic soda production, incineration of the waste lye, and use of the light and heavy oils and of the hydrogen.

```text
             ┌──────────────── cyclohexane recycle, 27.6 t/t ───────────────┐
             ▼                                                              │
cyclohexane ─►[1 Oxidation]─►[2 Decomposition 1]─►[3 Decomposition 2, 3]─►[4 Cyclohexane
        air ─►  ~166 °C           ~90 °C            caustic soda, wash       columns]
                 │                                        │                 │ KA oil
                 ▼                                        ▼                 ▼
              off-gas                                waste lye       [5 KA distillation]─► cyclohexanone
                                                   to incineration     │      │      ▲
                                                                       ▼      ▼      │
                                                                 light and  cyclohexanol
                                                                 heavy oil     │      │
                                                                               ▼      │
                                                               hydrogen ◄─[6 Dehydrogenation]
```

This outline is our own arrangement of the steps described in (1).

1. **Oxidation.** Air oxidises liquid cyclohexane without a catalyst. The main product is cyclohexyl hydroperoxide, 3.4 wt% in the outlet, not the alcohol or ketone (1, ¶0023).
2. **First decomposition.** A chromium catalyst at 10 ppm decomposes 90% of the hydroperoxide. The heat boils off cyclohexane, which goes back to the oxidation (1, ¶0023–0025).
3. **Second and third decomposition.** Caustic soda decomposes the rest, neutralises acids and splits esters. The spent lye is drawn off at the first of these two stages (1, ¶0027–0033).
4. **Cyclohexane columns.** Cyclohexane is distilled off and recycled.
5. **KA distillation.** This gives cyclohexanone, light oil, heavy oil and a cyclohexanol cut (1, ¶0036).
6. **Dehydrogenation.** Cyclohexanol becomes cyclohexanone and hydrogen. Conditions can be taken from `cyclohexanone-1`.

Most plants use a simpler decomposition: either chromium alone or cobalt in caustic soda, each in one step (1, ¶0002–0005). The three-step example is used because it has stream data.

## Mass balance per tonne

### Conversion, selectivity and yield are three different numbers

The outlet of the oxidation in the example is 381.788 t/h (1, ¶0023):

| Species | wt% | t/h | kmol/h |
| --- | ---: | ---: | ---: |
| Cyclohexane, unreacted | 95.27 | 363.73 | 4,321.8 |
| Cyclohexyl hydroperoxide | 3.40 | 12.98 | 111.7 |
| Cyclohexanol | 0.37 | 1.41 | 14.1 |
| Cyclohexanone | 0.26 | 0.99 | 10.1 |
| Sum of the three products | | | **136.0** |

- **Fresh cyclohexane at 80% yield:** 999.5 / 98.145 / 0.80 × 84.162 = **1,071.4 kg/t**, or 167.7 kmol/h at 13.175 t/h.
- **Conversion per pass:** 167.7 / (167.7 + 4,321.8) = **3.7%**.
- **Selectivity in the oxidation:** 136.0 / 167.7 = **81%** to hydroperoxide, alcohol and ketone together.
- **Overall yield: 80%.** It is nearly as high as the selectivity because splitting esters returns some cyclohexanol.
- **Recycle:** 363.73 / 13.175 = **27.6 t per t**.

These combine the outlet composition of the example with the yield of conventional plants, so they are *calculated* and **ASSUMED** to fit together. With the patent's own cyclohexane figure, the conversion is 3.5% and the selectivity 87%.

### Which yield to use

| Source | Cyclohexane, kg/t | Yield |
| --- | ---: | ---: |
| Patent example, claimed (1, ¶0037) | 1,001 | 85.6% |
| Two-step decomposition, several plants (1, ¶0005) | 1,045 | 82% |
| **Conventional plants (1, ¶0003–0004); Sinopec, carbon use (8)** | **1,071** | **80%** |
| Broker report, from 1.029 t of benzene per t (4, Table 2) | 1,109 | 77.3% |

Cyclohexane or yield is *calculated* from the other where the source gives only one. The broker figure starts from benzene, so it includes small losses in the hydrogenation.

**The claimed 85.6% does not close.** The example reports its wastes, so its carbon can be counted per tonne of product:

| Carbon, kg/t | |
| --- | ---: |
| In with 1,001.3 kg of cyclohexane | 857.4 |
| Out: cyclohexanone | 734.3 |
| Out: organic sodium salts in the lye | 117.6 |
| Out: sodium carbonate in the lye | 3.9 |
| Out: heavy and light oil | 32.8 |
| **Missing, before any carbon in the off-gas** | **−31.2** |

The stand-in species below do not explain the gap. Even if all salts were disodium adipate, the most carbon-poor of the likely salts, the outlets would exceed the feed by about 12 kg. At 80% yield, 28.8 kg of carbon is left for the off-gas and losses, which is plausible.

### Waste lye

The example discharges 18 t/h of lye, or 1,366 kg/t: 19% organic sodium salts, 0.5% sodium hydroxide, 2.5% sodium carbonate and 78% water (1, ¶0028).

- **Sodium in:** 334.0 × 0.32 = 106.9 kg of NaOH, holding 61.4 kg of sodium.
- **Sodium in the organic salts:** 61.4 − 3.9 − 14.8 = 42.7 kg, in 259.6 kg of salts. That is 139.8 g of salt per mole of sodium.
- **Check:** this lies between disodium adipate (95.1) and sodium 6-hydroxycaproate (154.1). Both acids have been recovered from this lye (9, column 2, citing US 6,063,958). The patent's lye analysis is therefore consistent with its caustic soda use.
- **Stand-ins, ASSUMED:** 42.8 kg of disodium adipate and 216.8 kg of sodium 6-hydroxycaproate, the mix that matches both mass and sodium. The real lye also holds other acids; the split is **OPEN**.

### Base case

Further choices, all **ASSUMED**: heavy oil counts as C12H18O and light oil as pentanol; the carbon that is left leaves as CO2; the product counts as pure cyclohexanone; the by-products of the example also apply at 80% yield. Water and oxygen then follow from the hydrogen and oxygen balances.

| Per t of product | Total, kg | C, kg | H, kg | O, kg | Na, kg |
| --- | ---: | ---: | ---: | ---: | ---: |
| Fresh cyclohexane | 1,071.37 | 917.39 | 153.98 | 0.00 | 0.00 |
| Sodium hydroxide, in 334 kg of 32% solution | 106.87 | 0.00 | 2.69 | 42.75 | 61.43 |
| Water: 227.1 with the caustic soda, 759.0 for washing | 986.11 | 0.00 | 110.35 | 875.76 | 0.00 |
| Oxygen reacted | 487.47 | 0.00 | 0.00 | 487.47 | 0.00 |
| **In** | **2,651.82** | **917.39** | **267.03** | **1,405.98** | **61.43** |
| Cyclohexanone product | 1,000.00 | 734.28 | 102.71 | 163.01 | 0.00 |
| Lye: organic sodium salts | 259.58 | 117.58 | 17.41 | 81.91 | 42.68 |
| Lye: sodium hydroxide and carbonate | 40.99 | 3.87 | 0.17 | 18.20 | 18.74 |
| Lye: water | 1,065.65 | 0.00 | 119.25 | 946.40 | 0.00 |
| Other wastewater | 129.14 | 0.00 | 14.45 | 114.69 | 0.00 |
| Heavy oil (400 kg/h in the example) | 30.36 | 24.55 | 3.09 | 2.72 | 0.00 |
| Light oil (160 kg/h in the example) | 12.14 | 8.27 | 1.67 | 2.20 | 0.00 |
| Off-gas: CO2 | 105.68 | 28.84 | 0.00 | 76.84 | 0.00 |
| Hydrogen from dehydrogenation | 8.28 | 0.00 | 8.28 | 0.00 | 0.00 |
| **Out** | **2,651.82** | **917.39** | **267.03** | **1,405.98** | **61.43** |

**Residual: 0.00 kg in total and per element, by construction.** CO2, water and oxygen were solved to close the balance, so this does not confirm plant performance. The independent tests are the sodium check above and the oxygen check below. Rows may differ from totals by 0.01–0.02 kg through rounding.

Nitrogen passes through and is left out of the table. The example also uses about 0.23 kg/t of chromium in its catalyst (100 kg/h at 3 wt%) and 0.23 kg/t of scale inhibitor (1, ¶0023).

### Air and off-gas

| Carbon left over leaves as | Oxygen reacted, kg/t |
| --- | ---: |
| CO2 (base case) | 487 |
| CO | 449 |
| Unburnt cyclohexane, lost | 372 |
| **Broker report: 1.7085 t of air per t (4, Table 2), all oxygen used** | **395** |

The reported air supply lies inside this range, near the lower end. This suggests that part of the lost carbon is cyclohexane or CO rather than CO2, so the CO2 figure is an upper estimate. EPA confirms that the scrubbed off-gas contains CO, CO2 and organic compounds (11, section 6.2.3). Measured composition is **OPEN**.

With 1.7085 t of air, the off-gas carries about 1.31 t of nitrogen and argon per t of product (*calculated*).

### Sensitivity

| Case | Fresh cyclohexane, kg/t | Carbon left for off-gas and losses, kg/t |
| --- | ---: | ---: |
| Patent claim, 85.6% | 1,001 | −31 (does not close) |
| 82% | 1,045 | 7 |
| **Base, 80%** | **1,071** | **29** |
| 77.4% | 1,107 | 60 |

- **By-product amounts stay fixed here.** In practice a lower yield also means more acids and lye.
- **Caustic soda is uncertain.** The broker report gives 575.5 kg/t of lye without a strength (4, Table 2). The patent claims its process saves caustic soda, so a conventional plant likely needs more than 334 kg/t.
- **Heavy and light oil** are 53 and 39 kg/t in the broker report (4, Table 3), against 30 and 12 here.

## Energy

- **Reaction heat: about 3.2 GJ released per t**, for the product formed as 40.3 mol% cyclohexanol and 59.7 mol% cyclohexanone (*calculated*). With liquid formation enthalpies (12), the oxidation gives −191.8 kJ/mol to cyclohexanol and −400.6 kJ/mol to cyclohexanone. By-products and CO2 release more.
- **Cyclohexane evaporation: about 11 GJ per t**, if all 27.6 t of recycle is evaporated once at 408 kJ/kg (*calculated* from (12), at 25 °C). This is the largest duty in the plant. How much is recovered between columns, or supplied by reaction heat, is **OPEN**.
- **Dehydrogenation:** 77.0 kJ/mol absorbed (*calculated*, liquid phase), or about 0.32 GJ per t of product.

Steam, power and fuel per tonne are **OPEN**. Incinerating a lye with 78% water also needs fuel.

## Library links

Checked against `processes/`, `coverage.yaml` and the discovery briefs.

| Entry | Relation |
| --- | --- |
| `cyclohexanone-1` | **Same product, other route.** Phenol hydrogenation with cyclohexanol dehydrogenation, 89.8 kt/a. Its open input O-7 asks for this route as a second entry. Its dehydrogenation data can be reused, but 40 mol% of the KA here is cyclohexanol, so that section is much larger |
| `cyclohexane-1` | **Feed.** At 1.071 t/t, 89.8 kt/a needs 96.2 kt/a of cyclohexane: **96% of its 100 kt/a** |
| `caprolactam-1` | **Consumer.** 0.897 kg/kg at 100.1 kt/a, or 89.8 kt/a of cyclohexanone |
| `adipic-acid-1` | **Consumer.** 0.724 kg/kg at 100 kt/a, or 72.4 kt/a. It could also take KA oil, which would raise its nitric acid use and N2O formation (its DESIGN.md, D-002) |
| `chlor-alkali-1` | Caustic soda; about 9.6 kt/a as pure NaOH |
| `cyclopentanone-1` | No direct link. It starts from adipic acid |
| `cyclohexylamine-1` | Neighbour in the C6 ring family; no link checked in detail |
| [Hydrogenation and dehydrogenation brief](1452-hydrogenation-section.md) | Shares the dehydrogenation step |

**One plant cannot supply both consumers.** Together they need 162.2 kt/a. The proposed 89.8 kt/a covers `caprolactam-1` alone, or `adipic-acid-1` with 17.4 kt/a to spare. Supplying both would need about 174 kt/a of cyclohexane, more than `cyclohexane-1` makes.

## Hazards to address in a design

**Not assessed.** The points below are a starting list.

- **Vapour cloud explosion: the defining hazard.** At Flixborough in 1974, a temporary bypass between two oxidation reactors failed. An estimated 40–60 t of hot cyclohexane escaped at 155 °C and 8.8 bar, and 28 people died (10, 13). The modification had not been fully assessed (13).
- **Why the inventory is large.** With 3.7% conversion per pass, about 28 t of hot cyclohexane circulates for each tonne of product. Its boiling point is 81 °C (14), so a leak flashes at once. Inventory, isolation valves and control room location belong in the first safety review.
- **Flammability.** Cyclohexane has a flash point of −18 °C and explosive limits of 1.3–8.4 vol% (14). Cyclohexanone: 44 °C and 1.1–9.4 vol% at 100 °C (15). Cyclohexanol: 68 °C and 2.4–12 vol% (16).
- **Oxygen in the off-gas.** Air meets cyclohexane vapour, so unreacted oxygen can form an explosive mixture above the liquid. Limiting oxygen concentration and trip settings are **OPEN**.
- **Hydroperoxide.** About 13 t/h flows to the decomposition in the example (*calculated*), and its breakdown releases a large amount of heat (1, ¶0017). If it survives, it reacts on in the hot columns (1, ¶0003). Decomposition kinetics and the safe temperature are **OPEN**.
- **Chromium.** The example uses a chromate catalyst. Its fate in lye and heavy oil, its toxicity and its permit status are **OPEN**. Cobalt is the established alternative (1, ¶0002).
- **Waste lye.** Its chemical oxygen demand reaches several hundred thousand mg/L (9, column 2). It is usually neutralised or burnt. Molten sodium carbonate from the incinerator can explode on contact with water (9, columns 6–7).

## What is still missing

**For Tier 1** (sourced route, basis and mass balance):

1. Measured cyclohexane, caustic soda and air use for a running plant. The environmental report for the 150 kt/a plant (5) should hold them, but only the approval could be read.
2. Off-gas flow and composition: CO, CO2, oxygen and cyclohexane.
3. Acids in the waste lye, and the make-up of heavy and light oil.
4. By-products and yield from the same plant. Here they come from different ones.
5. Steam, power, cooling and incinerator fuel per tonne.
6. The demonstrated scale of phenol hydrogenation and of the boric acid route.
7. A product specification from a producer, instead of a distributor.

**For Tier 2** (flowsheet and simulation):

1. **Kinetics** of the oxidation and of side reactions at 150–170 °C, with oxygen transfer from the gas.
2. **Kinetics of the hydroperoxide decomposition** with chromium or cobalt and with caustic soda, and the resulting ketone to alcohol ratio.
3. **Phase equilibria** for cyclohexane, water, cyclohexanone and cyclohexanol, including azeotropes, and for oil and lye.
4. Reactor number, size and oxygen profile, which set the hot inventory.
5. Heat integration of the cyclohexane columns.
6. Properties of the hydroperoxide and of the by-product acids and esters.

## Sources

Only facts are used, restated in our own form; no text, table or figure is reproduced. All sources were read on 29 December 2026.

| No. | Source | Read |
| --- | --- | --- |
| 1 | Z. Xiao, [EP 2 821 384 A1](https://data.epo.org/publication-server/rest/v1.2/patents/EP2821384NWA1/document.html), cyclohexanol and cyclohexanone by cyclohexane oxidation, priority 2012 | Whole text. ¶0023–0037 describe one example; the patent does not say it is a running plant |
| 2 | Alliance Chemical, [cyclohexanone, technical grade](https://docs.alliancechemical.com/tds/cyclohexanone-technical-grade) | Specification table |
| 3 | AdvanSix, [KA Oil data sheet](https://www.advansix.com/wp-content/uploads/2025/05/KA-Oil.pdf), 2025 | Page 1 |
| 4 | Zheshang Securities, [adipic acid and cyclohexanone industry report](https://pdf.dfcfw.com/pdf/H3_AP201905231331720419_1.PDF), May 2019, in Chinese | PDF pp. 5, 14–15 and 18; Tables 2 and 3. Secondary source, comparison made for plants of about 100 kt/a |
| 5 | Pingdingshan Environmental Protection Bureau, [approval of the 150 kt/a cyclohexanone project of Shenma Nylon Technology](https://sthjj.pds.gov.cn/upload/files/2018/5/794953849.doc), 15 June 2017, in Chinese | Whole document |
| 6 | [US 4,322,558](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4322558), Oxidation process | Columns 1–2 |
| 7 | Asahi Kasei, [press release](https://www.asahi-kasei.com/news/2015-2021/2018/e180410), 10 April 2018 | Whole page |
| 8 | Sinopec News, [cyclohexanone from cyclohexene by esterification and hydrogenation](http://www.sinopecnews.com.cn/xnews/content/2025-05/07/content_7124680.html), 7 May 2025, in Chinese | Whole page. Company source |
| 9 | [US 8,221,634 B2](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8221634), waste alkali from cyclohexane oxidation, 2012 | Columns 1–2, 5–8 and 11–12 |
| 10 | French Ministry of the Environment, [ARIA 5611](https://www.aria.developpement-durable.gouv.fr/fiche_detaillee/5611_en/?lang=en), Flixborough | Whole page |
| 11 | US EPA, [AP-42 section 6.2, Adipic Acid](https://gaftp.epa.gov/ap42/ch06/s02/final/c06s02_1995.pdf), 1995 | Sections 6.2.2 and 6.2.3 |
| 12 | C. Bell and contributors, [`chemicals`](https://github.com/CalebBell/chemicals), MIT licence | `Hfl` for cyclohexane −156.4, cyclohexanone −271.2, cyclohexanol −348.2 and water −285.8 kJ/mol; `Hfg` for cyclohexane −122.1 kJ/mol |
| 13 | HSE, [Flixborough case study](https://www.hse.gov.uk/comah/sragtech/caseflixboroug74.htm) | Whole page |
| 14 | ILO and WHO, [ICSC 0242, Cyclohexane](https://chemicalsafety.ilo.org/dyn/icsc/showcard.display?p_version=2&p_card_id=0242) | Whole card |
| 15 | ILO and WHO, [ICSC 0425, Cyclohexanone](https://chemicalsafety.ilo.org/dyn/icsc/showcard.display?p_version=2&p_card_id=0425) | Whole card |
| 16 | ILO and WHO, [ICSC 0243, Cyclohexanol](https://chemicalsafety.ilo.org/dyn/icsc/showcard.display?p_version=2&p_card_id=0243) | Whole card |
| 17 | This library: the process folders, briefs and `coverage.yaml` named above | December 2026 |

The [thesis linked in the issue](https://pure.tue.nl/ws/portalfiles/portal/152452889/20200708_Gao.pdf) (section 1.3.1, PDF pp. 13–14) names the same three routes. It covers laboratory catalysts for oxidising cyclohexanol, not a plant.

**Not read:** the Ullmann chapter linked in the issue. No value from it is used here.
