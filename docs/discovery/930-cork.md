# Natural cork wine stoppers from cork bark

[Issue #930](https://github.com/ChemE-as-Code/process-library/issues/930) · P3 ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174)

**Recommendation: use the natural, one-piece punched wine stopper, 24 × 44 mm, as the reference case.** It is the only cork product found with an open, measured split of the bark into product and every by-product (1). A separate industrial site report gives yearly water, power and chemical use (2).

**Only about a tenth of the bark becomes stoppers.** The rest is mostly granulate for other cork products, so the treatment of by-products decides any footprint.

**The plant linked in the issue does not demonstrate this product.** It cleans cork granulate with supercritical CO2, for agglomerated stoppers (3).

No process ID is selected or reserved. Calculation maturity and review are both **not assessed**. This is an unreviewed discovery brief, not a design.

Numbers in parentheses such as (1) point to the [sources](#sources). **ASSUMED** marks a choice or estimate without a source, **OPEN** a gap, and *calculated* a value derived here. t is a metric tonne.

## Selected product

| Property | Basis | Status |
| --- | --- | --- |
| Product | Natural one-piece stopper for still wine, punched, not colmated (pores not filled with cork dust) | Selected |
| Size | 24 mm diameter, 44 mm long | (1, section 2.2) |
| Mass | 3.31 g per piece, from 166.07 kg/m³ and 19.905 cm³ | *Calculated* from (1, section 2.4) |
| Pieces | 302.5 per kg, or **about 302,500 per t** | *Calculated*; (1) rounds to 300 per kg |
| Finish | Ink print, silicone and paraffin coating | (1, section 2.5.3) |
| Moisture | 6% of dry mass | **ASSUMED**. A producer-commissioned study uses 5% at disposal (2, p. 41) |
| Packaging | 1,000 pieces in a plastic bag with sulfur dioxide, plus cardboard | (1, section 2.5.3) |
| Visual grade and TCA limit | **OPEN** | No open specification was read |

TCA is 2,4,6-trichloroanisole, the main cause of cork taint.

**Why not the other two products?** Both are real, saleable products, but neither has an open bark balance:

- **Agglomerated stopper:** no open source was found for the granulate, binder and additive amounts.
- **Expanded cork board:** one plant's fuel and power use is open, but not its bark input (4).

## Routes and demonstrated scale

| Route | Demonstrated scale | Process evidence | Decision |
| --- | --- | --- | --- |
| **Boil and stabilise planks, then punch stoppers** | One site finished 440 million stoppers of 45 × 24 mm in a year; the stopper production took in 7,724 t/a of treated cork (2, pp. 33–35). A smaller Spanish maker states a capacity of 50 million stoppers a year, types not separated (5) | Ten measured lots of 365 kg (1) and yearly site data (2) | **Selected** |
| Granulate plus binder, moulded into technical stoppers | The maker states 2 billion corks a year across the group after an expansion that cleans 3,600 t/a more cork flour (6). The linked plant has three 8.5 m³ and three 12 m³ extractors (3) | Equipment sizes only. Binder type and dose, moulding conditions and yield are **OPEN** | Main alternative; takes the by-product granulate |
| Steam-expanded pure agglomerate for insulation | Industrial: two Portuguese plants supplied 2014 production data (7). Output is **OPEN**. One of them, Silves, was to be moved to the other site from June 2025 (8) | Steam at 300–350 °C, no binder. **1,374 kg of raw cork dust and 96 kg of black dust burnt, and 80 kWh of power, per t of board** (*calculated* from (4, Table 2) at 115 kg/m³) | Not selected: bark input missing |

**Why the punched route.** The mass split comes from measured lots, not from one plant's sales figures, and a second source supports it (see [yield check](#check-of-the-yield)). Two weak points remain:

- The lots are small, and the paper's shares add up to exactly 100%. Losses such as dissolved matter are therefore not visible.
- The larger data set (2) was commissioned by a cork producer. Its yearly data are from about 2005.

**Turning instead of punching** is a variant. For 24 × 44 mm it gave 10.13% stoppers instead of 10.47% (1, Table 2).

## Library links

Checked against `processes/`, `coverage.yaml` and `lci/`. **No library process makes cork**, and none of these places mentions it.

| Entry | Relation |
| --- | --- |
| `utility-wwtp` | **Does not fit without a check.** It is built for municipal-type water with 381 g COD/m³. Cork boiling water carries phenolic tannins (9), and the treatment site's COD load is about 790 g per m³ of water taken in (*calculated* from (2, pp. 31–32)) |
| `anaerobic-wastewater-pretreatment-1` | Possible pretreatment, but based on brewery water. Behaviour with cork tannins is **OPEN** |
| `lci/open`: steam boiler, wood chips | **Closest match for burning cork dust.** Fuel properties and emissions must be replaced |
| `utility-steam-ng-boiler` | Back-up heat |
| `waste-incineration-1` | Built for mixed municipal waste. Not a model for clean cork dust burnt on site |
| `hydrogen-peroxide-1`, `chlor-alkali-1` | Supply of peroxide and caustic soda for washing |
| `lci/open`: sulfamic acid, liquid sulfur dioxide, silicone oil, paraffin wax | Tier 0 supply of the other chemicals |
| `lci/open`: polyethylene film, corrugated board | Packaging |

Electricity comes from the site's grid mix by default, as for other processes.

## Proposed basis and battery limits

| Item | Basis | Status |
| --- | --- | --- |
| Functional unit | 1 t of finished 24 × 44 mm stoppers, about 302,500 pieces. The tonne is cork at 6% moisture; coating and packaging are listed on top | Selected |
| Capacity | 500 t/a, about 151 million pieces, from about 4,780 t/a of bark | **ASSUMED**, about a third of the output in (2) |
| Bark | Reproduction cork planks from the third stripping onwards, seasoned, 2–5 cm thick (9) | Grade limits **OPEN** |
| Bark moisture | 6% of dry mass, the air-dry value (9) | Selected |

**Inside:** plank reception, seasoning, sorting, boiling, resting, cutting, punching, polishing, sorting, washing, drying, coating, packing, dust collection and the dust-fired boiler.

**Outside:** forest work and bark transport, use of granulate and thin planks, effluent treatment, ash disposal, making of chemicals and packaging.

**Packaging boundary:** packed stoppers at the factory gate. Pallets and outer transport packaging are excluded.

```text
bark planks ─►[1 Reception, seasoning]─►[2 Boiling]─►[3 Resting, sorting]
                                         ▲      │            │      │
                                water ───┘      │            │      └─► water vapour
                              boiling effluent ◄┘            ▼
                                             [4 Cutting into strips]
                                                             │
                                                             ▼
        thin planks, granulate, biomass, sawdust ◄──[5 Punching, polishing, sorting]
                                 │                           │
                                 ▼                           ▼
                       [9 Dust-fired boiler]     [6 Washing, TCA control]◄── water, chemicals
                                 │                    │      │
                                 ▼                    │      ▼
                           heat to 2 and 7            │  [7 Drying]─► water vapour
                                                      ▼      │
                                          washing effluent   ▼
                       ink, silicone, paraffin ─►[8 Coating, packing]─► packed stoppers
                                                             ▲
                                   SO2, plastic, cardboard ──┘
```

This outline is our own arrangement. By-products leave from steps 3 to 5; they are drawn as one stream.

1. **Boiling.** About 1 h at 100 °C. In the measured lots the water was used for two boils in a row (1, section 2.5.1).
2. **Resting.** Usually about 15 days, up to several months (1). A study of the two-piece variant aims at about 14% moisture (10, section 2.5.1).
3. **Mechanical steps.** By-products arise mainly at plank selection (19%), cutting into strips (32%) and punching (34%) (1, Figure 4 and text).
4. **Washing.** Hydrogen peroxide bleaches and disinfects the stoppers (2, p. 15).

### TCA control

**No quantified TCA step for natural stoppers was found, so its performance and utilities are OPEN.**

- One producer removes volatile organics such as TCA from the boiling water continuously (2, p. 15). Removal is not quantified there.
- Supercritical CO2 brings granulate below a measurable limit of 0.2 ng/L, by the supplier's own account (3). That plant treats granulate. Whether whole planks or stoppers can be treated the same way is **OPEN**.

## Mass balance per tonne

### Basis

- **Yield: 10.47 kg of stoppers per 100 kg of bark**, the mean of ten lots, with a standard deviation of 0.93 (1, Table 2).
- **Other shares:** granulate 72.75%, biomass 6.64%, thin planks 6.16%, sawdust 3.98%. The five shares add up to 100.00%.
- **The shares are applied to dry cork.** (1) does not state a moisture basis. **ASSUMED.**
- **Moisture, per dry mass:** bark 6% and 75% after 1 h of boiling (9). After resting 14% (10); that source gives no basis, so dry mass is **ASSUMED**. By-products leave at 14% (**ASSUMED**).
- **Boiling water:** 19.497 L per kg of stoppers (1, Table 1), counted at 1 kg/L.
- **Dissolved matter is set to zero.** **ASSUMED.** See [what the balance hides](#what-the-balance-hides).

Dry stoppers are 1,000 / 1.06 = 943.4 kg, so **dry bark is 943.4 / 0.1047 = 9,010.5 kg**.

### Water in the cork

| Step | Calculation | Water, kg |
| --- | --- | ---: |
| In the bark | 9,010.5 × 0.06 | 540.6 |
| Taken up in boiling | 9,010.5 × (0.75 − 0.06) | +6,217.2 |
| Lost in resting | 9,010.5 × (0.75 − 0.14) | −5,496.4 |
| Leaves with by-products | (9,010.5 − 943.4) × 0.14 | −1,129.4 |
| Lost in final drying | 943.4 × (0.14 − 0.06) | −75.5 |
| **Left in the stoppers** | 943.4 × 0.06 | **56.6** |

The steps add up to 56.5 kg; the 0.1 kg difference is rounding.

### Screening case

Washing amounts are the site's yearly figures (2, p. 33) divided by its stopper output of 7,723.7 t × 0.325 = 2,510 t. The washing water is the whole site's water use, so it is an upper value for washing alone.

| Per t of stoppers | Calculation | kg |
| --- | --- | ---: |
| Bark | 9,010.5 × 1.06 | 9,551.1 |
| Boiling water | 19.497 × 1,000 | 19,497.0 |
| Washing water | 14,771 m³ / 2,510 t | 5,884.4 |
| Hydrogen peroxide, strength not stated | 248,115 kg / 2,510 t | 98.8 |
| Hydrogen peroxide, 35% | 3,315 kg / 2,510 t | 1.3 |
| Caustic soda solution, 9% | 144,849 kg / 2,510 t | 57.7 |
| Caustic soda solution, 0.08% | 276,420 kg / 2,510 t | 110.1 |
| Sulfamic acid | 244,647 kg / 2,510 t | 97.5 |
| Ink, silicone, paraffin | 0.19 + 1.21 + 6.05 | 7.5 |
| Sulfur dioxide | 0.86 | 0.9 |
| Cardboard and plastic | 34.2 + 4.3 | 38.5 |
| **In** | | **35,344.8** |
| Stoppers | | 1,000.0 |
| Coating, sulfur dioxide and packaging on the product | 7.5 + 0.9 + 38.5 | 46.9 |
| Granulate | 9,010.5 × 0.7275 × 1.14 | 7,472.8 |
| Biomass (bark and stopper waste) | 9,010.5 × 0.0664 × 1.14 | 682.1 |
| Thin planks | 9,010.5 × 0.0616 × 1.14 | 632.8 |
| Sawdust | 9,010.5 × 0.0398 × 1.14 | 408.8 |
| Water vapour, resting | from the table above | 5,496.4 |
| Water vapour, final drying | from the table above | 75.5 |
| Boiling effluent | 19,497.0 − 6,217.2 | 13,279.8 |
| Washing effluent | all washing water and chemicals | 6,249.8 |
| **Out** | | **35,344.9** |

**Residual: −0.1 kg/t, from rounding.** The balance closes because the effluents and vapour are found by difference. It shows that the arithmetic is consistent, not that a plant performs this way.

**Binder: none.** A one-piece stopper contains no glue.

**Where the by-products go:**

| Stream | Destination |
| --- | --- |
| Granulate | Sold for agglomerated stoppers |
| Thin planks | Sold for multi-piece stoppers |
| Sawdust | Sold as filler for colmated stoppers |
| Biomass | Burnt on site (**ASSUMED** for all of it) |

The first three outlets, and biomass as a fuel, are named in (1, section 1.2).

### Check of the yield

| Check | Result |
| --- | --- |
| Inventory against yield | 9.552 kg of planks × 0.1047 = 1.000 kg of stoppers (1), consistent |
| Second source | 30% of treated cork goes to stoppers, of which 32.5% becomes stoppers (2, p. 15): 0.30 × 0.325 = **9.75%**, close to 10.47% |
| Mass of a packed bag | 1,000 pieces × 3.31 g × 1.047 = 3.46 kg, against about 3.5 kg stated (1) |
| Water per t of bark | 2.04 m³ in (1), 2.96 m³ in (10) and 1.40 m³ at a treatment site (2, p. 31) |

**One inconsistency in (2) is unresolved.** It assigns 34% of the stopper mass to the 45 × 24 mm size, or about 853 t. But 440 million pieces of 3.5 g weigh 1,540 t. The finishing line may also handle stoppers from elsewhere. **OPEN.** The washing amounts above depend on the 2,510 t.

### Sensitivity to the yield

Everything but the yield is held constant, and the by-products keep their proportions.

| Yield, % | Case | Bark, kg | Granulate, kg | Biomass, kg | Boiling effluent, kg |
| ---: | --- | ---: | ---: | ---: | ---: |
| 8.97 | 26 × 44 mm, turned (1) | 11,148 | 8,869 | 809 | 15,500 |
| 9.54 | Base minus one standard deviation | 10,482 | 8,287 | 756 | 14,574 |
| 9.75 | Second source (2) | 10,256 | 8,089 | 738 | 14,260 |
| **10.47** | **Base** | **9,551** | **7,473** | **682** | **13,280** |
| 11.40 | Base plus one standard deviation | 8,772 | 6,792 | 620 | 12,196 |
| 15.00 | Hypothetical (**ASSUMED**) | 6,667 | 4,952 | 452 | 9,269 |

**One standard deviation of yield moves the bark demand by about −8% to +10%.** Bark, effluent and by-products all scale with it.

### What the balance hides

- **Dissolved matter.** Boiling changed the dry cork mass by less than 1% in the laboratory (9). That limit is still up to about 90 kg per t of stoppers, far above the residual. The treatment site reports 1.1 kg of COD per t of bark (*calculated* from (2, pp. 31–32)). Whether that was measured before or after its water treatment is not stated.
- **Peroxide decomposition.** Part of it leaves as oxygen gas and water. It is counted in the washing effluent here.
- **Washing water held by the stoppers** and dried off again is not shown.
- **Different plants.** Cork shares, moisture and washing data come from four sources and were never measured together. (1) lists only 0.003 L of water per kg of stoppers for the steps that include washing, against 5.9 L here.

## Energy

| Item | Per t of stoppers | Source |
| --- | ---: | --- |
| Heating the boiling water once, 15 to 100 °C | 1.93 MWh of heat | *Calculated*: 19,497 kg × 4.19 kJ/(kg K) × 85 K. The start temperature is **ASSUMED** |
| Cutting, punching, polishing, washing | 0.62 MWh of power | (1, Table 1, phase 2) |
| Coating, printing, packing | 0.06 MWh of power | (1, Table 1, phase 3) |
| Whole stopper production site | 2.56 MWh of power | *Calculated* from (2, p. 33) |

**The electricity reported for boiling in (1) must not be used.** It is 0.079 kWh per kg of stoppers. Heating the stated water needs about 1.9 kWh, some 24 times more. The two-piece study reports 394 kWh per t of bark for the same phase (10, Table 1), above the 293 kWh/t needed to heat its own water by 85 K (*calculated*).

**Can the dust supply the heat?** Probably, but it is not proven. The 682 kg of biomass would need to yield about 10.2 MJ/kg of useful heat for boiling alone (*calculated*). The treatment site burns 80 kg of cork waste per t of bark (2, p. 31), equal to about 764 kg per t of stoppers. The heating value of cork dust, the drying heat and the boiler efficiency are **OPEN**.

## Biogenic carbon

**The stoppers hold about 520 kg of biogenic carbon per t, equal to 1,906 kg of CO2** (*calculated*). This uses 55.14 wt% carbon, measured on virgin cork and cited in (4, PDF p. 40). Applying it to reproduction cork, and to dry mass, is **ASSUMED**.

| Per t of stoppers | Carbon, kg |
| --- | ---: |
| Bark in | 4,968.4 |
| Stoppers | 520.2 |
| Granulate | 3,614.5 |
| Biomass | 329.9 |
| Thin planks | 306.1 |
| Sawdust | 197.7 |
| **Out** | **4,968.4** |

- **Accounting** follows [the system model](../system-model.md). The library's open climate method counts biogenic CO2 as 0. No uptake credit is taken here; the carbon content is reported separately.
- **Burning the biomass** releases about 1,209 kg of biogenic CO2 per t (*calculated*, full combustion). Methane and N2O from the boiler still count and are **OPEN**.
- **Published values disagree for expanded board:** 64.55 wt% (4) against 44.6 wt% (*calculated* from 51.29 kg of carbon in 115 kg (11)). Stopper-grade cork needs its own measurement.
- **Land use, soil carbon and bark regrowth are outside this brief. OPEN.**

**Allocation is OPEN and will dominate the result.** Stoppers are 10.5% of the cork mass, but (1, Table 4) assigns them 82.5% of the impacts by market value.

## Hazards to address in a design

**Not assessed.** Starting points, from general engineering knowledge:

- **Cork dust** is combustible. Dust explosion data for collection, storage and boiler feed are **OPEN**.
- **Hydrogen peroxide** decomposes with heat and contamination. Keep it apart from cork dust and caustic soda.
- **Sulfur dioxide** in packing is toxic. Ventilation and residue limits are **OPEN**.
- **Resting planks** can grow mould, which is a worker health and TCA risk.

## What is still missing

**For Tier 1** (sourced route, basis and mass balance):

1. A bark and stopper specification: visual grade, moisture and TCA limit.
2. The moisture basis of the shares in (1), and moisture data for each by-product.
3. Dissolved solids, COD and phenols in raw boiling water, and the number of boils per filling.
4. **Steam or heat, power, water and effluent per tonne** from one plant, split by step.
5. Washing recipe, peroxide strength and effluent, measured for natural stoppers.
6. **A TCA control step** with its removal, steam or CO2 use, and emissions.
7. An allocation rule for stoppers, thin planks and granulate.
8. Current plant data. The site figures are about 20 years old.

**For Tier 2** (flowsheet and simulation):

1. Boiling and drying rates against plank thickness, to size tanks and stores.
2. Heat balance with water reuse, heat recovery and drying air.
3. Heating value, ash and emissions of cork dust in a boiler.
4. Loss at each cutting and punching step, by plank thickness and quality.
5. Effluent treatment design for phenol-rich water.
6. Dust collection, explosion protection and a hazard study.
7. Core has no models for boiling, resting or punching cork; fixed splits would be needed.

## Sources

Only facts are used, restated in our own form; no text, table or figure is reproduced. All sources were read on 29 December 2026.

| No. | Source | Read |
| --- | --- | --- |
| 1 | Flor-Montalvo et al., [Environmental Impact Analysis of Natural Cork Stopper Manufacturing](https://doi.org/10.3390/agriculture12050636), Agriculture 2022, 12, 636, CC BY; [copy read](https://investigacion.unirioja.es/documentos/62897519ffc02649ba30719b/f/628b687da659e14253bf88dc.pdf) | Sections 1.2–4, Tables 1–6 |
| 2 | PricewaterhouseCoopers/Ecobilan for Corticeira Amorim, [life cycle of cork, aluminium and plastic wine closures](https://www.eco-conception.fr/data/sources/users/8/evaluation-of-the-environmental-impacts-of-cork-stoppers-versus-aluminium-and-plastic-closures.pdf), October 2008 | Pp. 15, 31–35, and the moisture assumption. Commissioned by a producer |
| 3 | Natex, [cork cleaning plant Diam 1 + 2](https://natex.at/projects/cork-cleaning-plant-diam-1-2/) | Whole page. Supplier information |
| 4 | A. S. S. Tártaro, master's thesis, University of Porto, 2016, [life cycle assessment methodology of ICB and cork powder](https://repositorio-aberto.up.pt/bitstream/10216/94651/2/176502.pdf), with data of an expanded cork plant for 2010 | Sections 3.2–3.3, PDF pp. 32–46 |
| 5 | Parramon Exportap, [company page](https://parramonexportap.com/en/home) | Capacity statement. Company information |
| 6 | Diam Bouchage, [new plant Diamant III](https://diam-corchos.com/en/ennouvelle-usine-diamant-iii-au-coeur-du-languedoc-roussillon) | Whole page. Company information |
| 7 | Amorim Isolamentos, [environmental product declaration DAP 002:2016](https://cdn.shopify.com/s/files/1/0754/5684/0023/files/EPD-Korkisolering-expanded-insolation-cork-board.pdf), expired 2021 | Sections 1.7 and 2.1 |
| 8 | O Digital, [transfer of expanded cork production from Silves to Vendas Novas](https://odigital.sapo.pt/corticeira-amorim-transfere-producao-de-cortica-expandida-de-silves-para-vendas-novas/), in Portuguese | Article text |
| 9 | Rosa, Pereira and Fortes, [Effects of hot water treatment on the structure and properties of cork](https://wfs.swst.org/index.php/wfs/article/download/479/479), Wood and Fiber Science 22(2), 1990 | Introduction, experimental part and discussion |
| 10 | Flor-Montalvo et al., [2-Piece Cork Stoppers as Alternative for Valorization of Thin Cork Planks](https://doi.org/10.3390/foods10040873), Foods 2021, 10, 873, partly the same authors as (1); [journal page, not opened](https://www.mdpi.com/2304-8158/10/4/873); [copy read](https://investigacion.unirioja.es/documentos/609c21461aec1f036bb1be1a/f/6168012073746f034fb1a5be.pdf) | Sections 2.2–2.5.1, Tables 1–4 |
| 11 | Amorim Cork Solutions, [environmental product declaration HUB-0281](https://www.amorimcorkinsulation.com/xms/files/EPD_HUB-0281_2025_Amorim_Cork_Solutions_ICB_Expanded_Insulation_Corkboard.pdf), 2025 | Product data and biogenic carbon content |
| 12 | This library: the process folders, `coverage.yaml` and `lci/open/` files named above | December 2026 |

**Not read:** Ullmann, Cork (lead from the issue, not accessed); the doctoral thesis by Rives on Catalan cork production (the server did not respond), which is the best next lead for a second bark balance; the papers on cork boiling water treatment, a lead for COD and phenol data.
