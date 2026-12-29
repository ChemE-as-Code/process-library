# Natural cork wine stoppers from cork bark

[Issue #930](https://github.com/ChemE-as-Code/process-library/issues/930) · P3 ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174)

**Recommendation: use the natural, one-piece punched wine stopper, 24 × 44 mm, visual Grade B, as the reference case.** It is the only cork product found with an open, measured split of the bark into product and every by-product (1). A separate industrial site report gives yearly water, power and chemical use (2).

**In the measured lots, only about a tenth of the bark becomes stoppers.** The rest is mostly granulate for other cork products, so the treatment of by-products decides any footprint. Other sources give 19% and 27% on other bases, and the difference is not resolved (see [yield check](#check-of-the-yield)).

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
| Moisture | 6% of dry mass; delivered lots average 4–8% | Target 6 ± 2% (16, section 8.4), lot average (14). That the 6% is on dry mass is **ASSUMED** |
| Packaging | 1,000 pieces in a plastic bag with sulfur dioxide, plus cardboard | (1, section 2.5.3) |
| Visual grade | **Grade B** of the Natural Cork Council (NCC) | Selected (14), see [grade](#selected-grade) |
| Size tolerance | ±0.5 mm on diameter, ±1.0 mm on length | (14) |
| Releasable TCA | Below 1.0 ng/L in every group soak, lot accepted at AQL 2.5 | Selected (15) |

TCA is 2,4,6-trichloroanisole, the main cause of cork taint. Releasable TCA is what a group of stoppers gives off into a wine soak. AQL is the acceptance quality limit of the ISO 2859 sampling plans.

### Selected grade

**Grade B is the middle of three visual grades that NCC members, US cork suppliers, use to sell wine corks** (14). Its main limits, in our words:

| Feature | Grade B limit (14) |
| --- | --- |
| Porosity | Moderate; no hole or pore above 5 mm |
| Cracks from the ends | Up to 18% of the length, closed |
| Cracks in the body | Up to 25% of the length, closed |
| Not allowed | Greenwood, deformed stoppers, lenticels or cross cracks that open on bending |
| Tolerated | Very small chips, and side worm marks in the middle of the body |

- **Why B?** It has no major visual flaw, so it suits a stopper sold without pore filling. Grade A allows pores up to 2 mm only. Grade C allows major cosmetic flaws, and stoppers with the most pores tend to be colmated instead (2, p. 15).
- **Other names.** European trade uses about eight visual levels, such as Extra, Super and 1st to 4th (16, section 7). No open conversion to A, B and C was found. A sale is settled against an agreed reference sample in both systems.
- **TCA.** The limit is the acceptance rule of the Cork Quality Council, another US supplier group, since the end of 2021 (15). The older 2007 buying guide allows 3 to 4 ng/L (16, section 8.11). One producer states below 0.5 ng/L for 99% of its treated natural stoppers and at most 1.0 ng/L for the rest (17).

**The mass balance does not depend on the grade, but the output of Grade B does.** The stoppers in (1) are sorted into grades only after polishing, and the share of each grade is not given. The balance is therefore for 1 t of sorted stoppers of all grades. It is applied to Grade B by mass, because all grades pass the same steps (**ASSUMED**). If Grade B is a fraction *g* of the output, making 1 t of it takes 9,551 / *g* kg of bark and also yields (1 − *g*) / *g* t of other grades. ***g* is OPEN.**

**Why not the other two products?** Both are real, saleable products, but neither has an open bark balance:

- **Agglomerated stopper:** no open source was found for the granulate, binder and additive amounts.
- **Expanded cork board:** one plant's fuel and power use is open, but not its bark input (4).

## Routes and demonstrated scale

| Route | Demonstrated scale | Process evidence | Decision |
| --- | --- | --- | --- |
| **Boil and stabilise planks, then punch stoppers** | One site finished 440 million stoppers of 45 × 24 mm in a year; the stopper production took in 7,724 t/a of treated cork (2, pp. 33–35). A smaller Spanish maker states a capacity of 50 million stoppers a year, types not separated (5) | Ten measured lots of 365 kg (1) and yearly site data (2) | **Selected** |
| Granulate plus binder, moulded into technical stoppers | The maker states 2 billion corks a year across the group after an expansion that cleans 3,600 t/a more cork flour (6). The linked plant has three 8.5 m³ and three 12 m³ extractors (3) | Equipment sizes only. Binder type and dose, moulding conditions and yield are **OPEN** | Main alternative; takes the by-product granulate |
| Steam-expanded pure agglomerate for insulation | Industrial: two Portuguese plants supplied 2014 production data (7). Output is **OPEN**. One of them, Silves, was to be moved to the other site from June 2025 (8) | Steam at 300–350 °C, no binder. **1,374 kg of raw cork dust and 96 kg of black dust burnt, and 80 kWh of power, per t of board** (*calculated* from (4, Table 2) at 115 kg/m³) | Not selected: bark input missing |

**Why the punched route.** The mass split comes from measured lots and covers every by-product. Three weak points remain:

- **No second source confirms the yield.** The other published figures use different bases, and the closest one is more than twice as high (see [yield check](#check-of-the-yield)).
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
| `utility-steam-ng-boiler` | Heat from bought fuel, which the sites in (2) still need (see [energy](#energy)) |
| `waste-incineration-1` | Built for mixed municipal waste. Not a model for clean cork dust burnt on site |
| `hydrogen-peroxide-1`, `chlor-alkali-1` | Supply of peroxide and caustic soda for washing |
| `lci/open`: sulfamic acid, liquid sulfur dioxide, silicone oil, paraffin wax | Tier 0 supply of the other chemicals |
| `lci/open`: polyethylene film, corrugated board | Packaging |

Electricity comes from the site's grid mix by default, as for other processes.

## Proposed basis and battery limits

| Item | Basis | Status |
| --- | --- | --- |
| Functional unit | 1 t of finished 24 × 44 mm stoppers, about 302,500 pieces. The tonne is cork at 6% moisture; coating and packaging are listed on top. Inventory of the sorted output, applied to Grade B by mass | Selected |
| Capacity | 500 t/a, about 151 million pieces, from about 4,780 t/a of bark | **ASSUMED**, about a third of the natural stoppers in (2); all visual grades together |
| Bark | Reproduction cork planks from the third stripping onwards, seasoned, 2–5 cm thick (9) | Grade limits **OPEN** |
| Bark moisture | 6% of dry mass, the air-dry value (9) | Selected |

The plant has two sections, each with its own balance:

| Section | Inside | Balance |
| --- | --- | --- |
| **A. Manufacturing** | Plank reception, seasoning, sorting, boiling, resting, cutting, punching, polishing, sorting, washing, drying, coating, packing and dust collection | [Manufacturing balance](#manufacturing-balance-section-a) |
| **B. Boiler** | Burning of cork waste and bought fuel | [Boiler balance](#boiler-balance-section-b) |

**Only cork waste and heat pass between the sections.** Cork waste is an output of A and an input of B. Combustion air, bought fuel, flue gas and ash belong to B only. Both sections are inside the plant, and [the whole plant](#whole-plant) adds them up.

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
                                 │                           ▼
                                 │            [6 Washing, TCA control]◄── water, chemicals
                                 ▼                    │      │
bought fuel, air ─►[9 Cork-waste boiler]─► flue gas,  │      │
                                 │         ash        │      │
                                 ▼                    │      ▼
                           heat to 2 and 7            │  [7 Drying]─► water vapour
                                                      ▼      │
                                          washing effluent   ▼
                       ink, silicone, paraffin ─►[8 Coating, packing]─► packed stoppers
                                                             ▲
                                   SO2, plastic, cardboard ──┘
```

This outline is our own arrangement. By-products leave from steps 3 to 5; they are drawn as one stream. Step 9 is section B; all other steps are section A.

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

### Manufacturing balance (section A)

**Combustion is not in this table.** Biomass leaves section A as a solid by-product; [section B](#boiler-balance-section-b) burns it.

Washing amounts are the site's yearly figures (2, p. 33) divided by its stopper output of 7,723.7 t × 0.325 = 2,510 t. The washing water is the whole site's water use, so it is an upper value for washing alone.

**The 2,510 t include colmated stoppers**, which are not the selected product. The washing figures here, and the site's power and fuel under [energy](#energy), are therefore averages over natural and colmated stoppers. Figure 4 of (2) draws colmated stoppers as 40% of the output, which leaves about 1,506 t of natural ones. If natural stoppers caused all of the use, each figure would be 67% higher (*calculated* limit). The real split is **OPEN**.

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
| Sawdust | Sold as filler for colmated stoppers, or burnt on site. The split is **OPEN** |
| Biomass | Burnt on site in section B (**ASSUMED** for all of it). It does not cover the cork waste burnt at the sites in (2) |

The first three outlets, and biomass as a fuel, are named in (1, section 1.2). The sites in (2) burn about 388 kg more cork waste per t of stoppers than the biomass share provides (see [energy](#energy)). Which by-product supplies it is **OPEN**; burning it would reduce the amounts sold.

### Boiler balance (section B)

Two cases, per t of stoppers. **Case 1** burns only the biomass of section A and is the base case. **Case 2** burns the fuel mix of the sites in (2), from the [fuel table](#fuel).

| kg per t of stoppers | Case 1: own biomass | Case 2: site fuel mix |
| --- | ---: | ---: |
| Biomass from section A | 682.1 | 682.1 |
| Further cork waste from section A | 0 | 387.9 |
| Bought wood | 0 | 23.4 |
| Bought propane | 0 | 46.2 |
| Bought natural gas | 0 | 28.4 |
| Dry combustion air | 6,330.0 | 11,969.3 |
| **In** | **7,012.1** | **13,137.3** |
| CO2, biogenic | 1,209.7 | 1,939.2 |
| CO2, fossil | 0 | 216.9 |
| Water vapour | 422.3 | 816.6 |
| Nitrogen, with argon | 4,864.1 | 9,196.8 |
| Oxygen left over | 489.5 | 925.6 |
| Sulfur dioxide | 0.4 | 0.6 |
| Ash | 26.0 | 41.7 |
| **Out** | **7,012.0** | **13,137.4** |
| Heat released, lower heating value | 3.40 MWh | 6.43 MWh |
| Useful heat at 80% efficiency | 2.72 MWh | 5.15 MWh |

All flows are *calculated*. The 0.1 kg differences are rounding. The basis:

- **Fuel analysis, dry mass:** hydrogen 6.29%, nitrogen 0.46%, sulfur 0.03%, ash 4.34% and lower heating value 20.77 MJ/kg. These are means of three samples of cork granulate dust (18, Table 3). Using them for bark and stopper waste is **ASSUMED**.
- **Carbon** is 55.14%, as in [biogenic carbon](#biogenic-carbon), so that carbon also closes between the sections. The dust samples average 51.7%, which would lower the biogenic CO2 by 6%. Oxygen is the remainder, 33.74%.
- **Moisture:** 14% of dry mass, as for all by-products. The wet biomass then has 17.9 MJ/kg.
- **Combustion is complete, with 50% excess air** (**ASSUMED**), which leaves about 7% oxygen in the dry flue gas. Air is 23.2% oxygen by mass. At 25% excess, case 1 needs 5,275 kg of air.
- **Efficiency:** 80%, the middle of the 75–85% stated for biomass boilers (19, PDF p. 3).
- **Bought fuels:** wood is treated like cork waste, propane as pure C3H8 at 46.4 MJ/kg, and gas as pure methane at 0.717 kg/m³ and 50 MJ/kg (**ASSUMED**). All of it is counted as burnt in the boiler, although (2) does not state its use.
- **Not included, OPEN:** NOx, CO, dust, methane and N2O; boiler feed water, blowdown and treatment chemicals. The water and steam loop is taken as closed.

In case 2 the further 387.9 kg must come from sawdust, granulate or thin planks. **Sales of these then fall by the same amount.** Section A does not change.

### Whole plant

Cork waste sent to the boiler is an internal stream here, so it drops out on both sides.

| kg per t of stoppers | Case 1 | Case 2 |
| --- | ---: | ---: |
| Into section A | 35,344.8 | 35,344.8 |
| Bought fuel | 0 | 98.0 |
| Combustion air | 6,330.0 | 11,969.3 |
| **In** | **41,674.8** | **47,412.1** |
| Out of section A | 35,344.9 | 35,344.9 |
| Less cork waste burnt | −682.1 | −1,070.0 |
| Flue gas | 6,986.0 | 13,095.7 |
| Ash | 26.0 | 41.7 |
| **Out** | **41,674.8** | **47,412.3** |

### Check of the yield

| Check | Result |
| --- | --- |
| Inventory against yield | 9.552 kg of planks × 0.1047 = 1.000 kg of stoppers (1), consistent |
| Mass of a packed bag | 1,000 pieces × 3.31 g × 1.047 = 3.46 kg, against about 3.5 kg stated (1) |
| Water per t of bark | 2.04 m³ in (1), 2.96 m³ in (10) and 1.40 m³ at a treatment site (2, p. 31) |

**No independent source confirms the 10.47%.** The published figures measure different things:

| Figure | What it covers | Like for like with 10.47%? |
| --- | --- | --- |
| **10.47%** (1, Table 2) | Natural stoppers from lots of raw planks, including the plank selection loss | Base |
| **9.75%** = 0.30 × 0.325 (2, p. 15) | Natural **and colmated** stoppers, as a share of all treated cork | **No** |
| **5.9%** = 0.0975 × 0.60 (*calculated* from (2, p. 24)) | The same without colmated stoppers | **No**, the 30% remains |
| **19%** (1, section 3.1); 186 kg per t in (13, p. 168) | Natural stoppers from all cork taken from the forest; a further 41% becomes champagne stoppers | **No**, a sector-wide split |
| **27%** (1, section 3.1); 3.7 t from 13.8 t in (13, pp. 84–85) | Natural stoppers from cork already judged suitable for stoppers; average of four Catalan companies | **Closest, but contrary** |

- **The 30% in (2) is a routing share, not a process yield.** It is the part of the treated cork sent to stopper production; the other 70% goes to other products. The stopper site itself turns 32.5% of the cork it receives into stoppers, or 19.5% into natural ones (*calculated*).
- **Colmated stoppers** are the 40% branch in Figure 4 of (2). If they were the 26% branch instead, 5.9% would become 7.2%.
- **The 27% is for natural stoppers.** (1) quotes it as the share for cork stoppers in general, but the thesis behind it surveyed natural stoppers only (13, pp. 76–85). The use of cork varied from 74% to 150% of the average between companies.

**Why 10.47% and 27% differ is OPEN.** Sorting before the first weighing is a likely cause: (13, p. 84) says its 13.8 t were only 30% of the cork extracted, the rest being unsuitable. On all extracted cork that gives 8.0% (*calculated*). But the same thesis reports 19% on what appears to be the same basis, so it does not settle the question. Its stoppers are also heavier, 3.7 g against 3.31 g.

The base stays at 10.47% because only (1) splits the bark into every by-product. **It may be low for well-sorted planks.**

**One inconsistency in (2) is unresolved.** It assigns 34% of the stopper mass to the 45 × 24 mm size, or about 853 t. But 440 million pieces of 3.5 g weigh 1,540 t. The finishing line may also handle stoppers from elsewhere. **OPEN.** The washing amounts above depend on the 2,510 t.

### Sensitivity to the yield

Everything but the yield is held constant, and the by-products keep their proportions.

| Yield, % | Case | Bark, kg | Granulate, kg | Biomass, kg | Boiling effluent, kg |
| ---: | --- | ---: | ---: | ---: | ---: |
| 8.97 | 26 × 44 mm, turned (1) | 11,148 | 8,869 | 809 | 15,500 |
| 9.54 | Base minus one standard deviation | 10,482 | 8,287 | 756 | 14,574 |
| **10.47** | **Base** | **9,551** | **7,473** | **682** | **13,280** |
| 11.40 | Base plus one standard deviation | 8,772 | 6,792 | 620 | 12,196 |
| 19.00 | Upper case: share of forest cork (1, section 3.1) | 5,263 | 3,726 | 340 | 7,318 |
| 26.79 | Pre-sorted cork, four companies (13, pp. 84–85) | 3,733 | 2,388 | 218 | 5,190 |

**One standard deviation of yield moves the bark demand by about −8% to +10%.** Bark, effluent and by-products all scale with it.

**The choice of source matters far more.** At 19% the bark demand falls by 45%, and at 26.8% by 61%. Both rows apply a yield from another basis to the by-product split of (1), so they show the size of the uncertainty, not a plant.

### What the balance hides

- **Dissolved matter.** Boiling changed the dry cork mass by less than 1% in the laboratory (9). That limit is still up to about 90 kg per t of stoppers, far above the residual. The treatment site reports 1.1 kg of COD per t of bark (*calculated* from (2, pp. 31–32)). Whether that was measured before or after its water treatment is not stated.
- **Peroxide decomposition.** Part of it leaves as oxygen gas and water. It is counted in the washing effluent here.
- **Washing water held by the stoppers** and dried off again is not shown.
- **Different plants.** Cork shares, moisture and washing data come from four sources and were never measured together. (1) lists only 0.003 L of water per kg of stoppers for the steps that include washing, against 5.9 L here.

## Energy

| Item | Per t of stoppers | Source |
| --- | ---: | --- |
| Heating the boiling water once, 15 to 100 °C, water alone | 1.93 MWh of heat | *Calculated*: 19,497 kg × 4.19 kJ/(kg K) × 85 K. The start temperature is **ASSUMED** |
| Cutting, punching, polishing, washing | 0.62 MWh of power | (1, Table 1, phase 2) |
| Coating, printing, packing | 0.06 MWh of power | (1, Table 1, phase 3) |
| Whole stopper production site | 2.56 MWh of power | *Calculated* from (2, p. 33), natural and colmated stoppers together |
| Whole chain, four Catalan companies | 2.09 MWh of power | *Calculated* from (13, p. 85), 27,821 MJ per 3.7 t |

**The electricity reported for boiling in (1) must not be used.** It is 0.079 kWh per kg of stoppers. Heating the stated water needs about 1.9 kWh, some 24 times more. The two-piece study reports 394 kWh per t of bark for the same phase (10, Table 1), above the 293 kWh/t needed to heat its own water by 85 K (*calculated*).

### Fuel

Yearly fuel use in (2), *calculated* per t of stoppers:

| Fuel | Treatment site (p. 31) | Stopper site (p. 33) | Together |
| --- | ---: | ---: | ---: |
| Cork waste, kg | 764 | 306 | **1,070** |
| Wood, kg | 4 | 20 | 23 |
| Propane, kg | 46 | none listed | 46 |
| Natural gas, m³ | none listed | 40 | 40 |

- **Treatment site:** 859,580 kg of cork waste, 4,250 kg of wood and 52,031 kg of propane for 10,751 t of bark, times 9.551 t of bark per t of stoppers. These figures scale with the yield.
- **Stopper site:** 769,000 kg of cork waste, 49,300 kg of wood and 99,538 m³ of gas for 2,510 t of stoppers, colmated ones included.
- Forklift diesel is left out. What the propane and gas are used for is not stated.

**Can the biomass supply all the heat? Not on this evidence.**

- **It is too little.** The two sites burn about 1,070 kg of cork waste per t of stoppers. The balance has 682 kg of biomass, or 64% of that. At a yield of 19% the gap remains: about 727 kg burnt against 340 kg.
- **Bought fuel is still used**, on top of the cork waste.
- **Sawdust could just close the gap in mass:** 682 + 409 = 1,091 kg. It would then not be sold, and the propane and gas would still be needed.
- **Four Catalan companies fired their boilers with diesel**, about 440 kg per t of stoppers for two boils (*calculated* from (13, p. 90)).

A design should therefore include bought fuel, or show by a heat balance that it can do without. Case 1 is a mass balance for the biomass, not proof that it is enough.

**Heating the boiling water is covered; the total boiling duty is OPEN.** Heating the water once takes 1.93 MWh, and case 1 of the [boiler balance](#boiler-balance-section-b) gives 2.72 MWh of useful heat. The site fuel mix in case 2 gives 5.15 MWh. The 1.93 MWh is for the water alone. It leaves out:

- the sensible heat of the cork and the moisture it brings in,
- evaporation from the tank,
- heat losses while the tank is held at 100 °C.

These add to the boiling duty, so the useful heat that remains for washing, drying and room heat is also **OPEN**. In case 1 it is less than the difference of 0.79 MWh, because the items above come off first.

**Drying heat has no figure of its own.** The stoppers are dried in ovens or with sterilised air at the stopper site (2, p. 15). That site's 306 kg of cork waste, 20 kg of wood and 40 m³ of gas per t cover drying and every other fuel use there, so they are an upper value for fuel-fired drying. The share used for drying is **OPEN**.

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
- **Burning the biomass** releases about 1,210 kg of biogenic CO2 per t (*calculated*, full combustion; case 1 of the [boiler balance](#boiler-balance-section-b)). Burning the 1,070 kg of cork waste of the sites in (2) would release about 1,896 kg, if it also holds 14% moisture (**ASSUMED**). The bought wood adds 42 kg. Fossil CO2 from propane and natural gas, about 217 kg in case 2, comes on top and must be counted. Methane and N2O from the boiler still count and are **OPEN**.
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

1. A bark specification, and **the share of Grade B in the sorted stoppers**.
2. The moisture basis of the shares in (1), and moisture data for each by-product.
3. Dissolved solids, COD and phenols in raw boiling water, and the number of boils per filling.
4. **Steam or heat, fuel, power, water and effluent per tonne** from one plant, split by step and between natural and colmated stoppers.
5. Washing recipe, peroxide strength and effluent, measured for natural stoppers.
6. **A TCA control step** with its removal, steam or CO2 use, and emissions.
7. An allocation rule for stoppers, thin planks and granulate.
8. Current plant data. The site figures are about 20 years old.
9. **A yield on a stated basis:** how the bark was sorted before weighing, to reconcile 10.47%, 19% and 27%.

**For Tier 2** (flowsheet and simulation):

1. Boiling and drying rates against plank thickness, to size tanks and stores.
2. Heat balance with the total boiling duty, water reuse, heat recovery and drying air.
3. Heating value and ash of the plant's own cork waste, and NOx, CO, dust, methane and N2O from its boiler.
4. Loss at each cutting and punching step, by plank thickness and quality.
5. Effluent treatment design for phenol-rich water.
6. Dust collection, explosion protection and a hazard study.
7. Core has no models for boiling, resting or punching cork; fixed splits would be needed.

## Sources

Only facts are used, restated in our own form; no text, table or figure is reproduced. All sources were read on 29 December 2026.

| No. | Source | Read |
| --- | --- | --- |
| 1 | Flor-Montalvo et al., [Environmental Impact Analysis of Natural Cork Stopper Manufacturing](https://doi.org/10.3390/agriculture12050636), Agriculture 2022, 12, 636, CC BY; [copy read](https://investigacion.unirioja.es/documentos/62897519ffc02649ba30719b/f/628b687da659e14253bf88dc.pdf) | Sections 1.2–4, Tables 1–6 |
| 2 | PricewaterhouseCoopers/Ecobilan for Corticeira Amorim, [life cycle of cork, aluminium and plastic wine closures](https://www.eco-conception.fr/data/sources/users/8/evaluation-of-the-environmental-impacts-of-cork-stoppers-versus-aluminium-and-plastic-closures.pdf), October 2008 | Pp. 15, 23–24, 31–35, and the moisture assumption. Commissioned by a producer |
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
| 13 | J. Rives Boschmonart, doctoral thesis, Universitat Autònoma de Barcelona, 2011, [Environmental evaluation of the cork sector in Southern Europe (Catalonia)](https://ddd.uab.cat/pub/tesis/2011/hdl_10803_51440/jrb1de1.pdf), the work behind the Rives figures quoted in (1) | Printed pp. 76–90, 109–110, 157 and 168 (PDF page = printed page + 36). Only facts used; all rights with the author |
| 14 | Natural Cork Council, [visual grading standards](https://natural-cork-council.squarespace.com/ncc-visual-grading) and [quality standards](https://natural-cork-council.squarespace.com/ncc-quality-standards) (dated 12 November 2023 or 11 December 2023; the date format is not stated) | Both pages. Supplier association; limits restated, no text copied |
| 15 | Cork Quality Council, [Group cork soaks predict tainted wines](https://cdn.shopify.com/s/files/1/1158/6548/files/SPME-Screening_for_TCA2023.pdf), January 2023 | Pp. 1–3. Supplier association |
| 16 | Natural Cork User Group, [International guide for buying cork stoppers for still wines](https://www.ivdp.pt/pt/docs/Guia%20Internacional%20ROLHAS(1).pdf), version 1, May 2007 | Sections 7 and 8.2–8.4, 8.11. Copyright of the group; only facts used |
| 17 | Amorim Cork, [technical sheet for natural stoppers treated with Naturity](https://www.amorimcork.com/xms/files/Naturity_Xpur/FT_Natural_final.pdf), version 10/2020 | Specification table. Supplier information |
| 18 | Montero et al., [Analysis of Pelletizing of Granulometric Separation Powder from Cork Industries](https://doi.org/10.3390/ma7096686), Materials 2014, 7, 6686, CC BY; [copy read](https://pmc.ncbi.nlm.nih.gov/articles/PMC5456161) | Section 2.2 and Table 3 |
| 19 | Nepomuceno Pereira et al., [Energy use of cork residues in the Portuguese cork industry](https://fenix.ciencias.ulisboa.pt/downloadFile/844562369088030/EnergyuseofcorkresiduesinthePortuguesecorkindustry.pdf), conference paper, October 2017 | Introduction and Tables 5–6 |

**Not read:** Ullmann, Cork (lead from the issue, not accessed); the journal papers by Rives et al. cited in (1), only the thesis; the papers on cork boiling water treatment, a lead for COD and phenol data.
