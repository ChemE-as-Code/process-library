# Zirconium compounds: yttria-stabilised zirconia powder from zircon sand

[Issue #1270](https://github.com/ChemE-as-Code/process-library/issues/1270) ·
[Coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[Parent tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306) · P3

**Unreviewed discovery brief.** No process ID is reserved. Calculation maturity is not assessed.

**ASSUMED** marks our own choices, *calculated* marks results of the script on this page, and **OPEN** marks what no source gave. Numbers in brackets point to the [source register](#source-register).

## Answer

- **Product:** 1 t of yttria-stabilised zirconia (YSZ) powder, the feed that the [dental](945-dental-materials.md) and [bioceramics](1183-bioceramics.md) briefs are missing.
- **Route:** fuse zircon sand with caustic soda, wash out the silicate, dissolve in hydrochloric acid and crystallise **zirconium oxychloride** (ZrOCl₂·8H₂O). Then dissolve it with yttria, precipitate with ammonia, calcine and mill.
- **Main result:** 1 t of powder takes about **1.8 t of zircon sand, 2.1–2.3 t of caustic soda, 1.6 t of hydrogen chloride and 0.5 t of ammonia** (*calculated*; ammonia as reported). This is **before effluent treatment**, where neutralising the waste acid takes about 0.2 t more caustic soda. About 79% of the zirconium reaches the product.
- **Demonstrated scale:** one Chinese producer made 56,191 t of oxychloride and 3,148 t of stabilised powder in 2025 [4, p. 1-1-52].
- **Weakest points:** no source gives a complete feed list for one plant. The balance joins data from several companies. The powder recipe dates from 2007, and its 900 m³ of pure water per tonne leaves an ammonium chloride effluent that no source describes.
- **Recommendation:** worth one process entry, with oxychloride as an intermediate that can also be sold. First get one plant's own feed list.

## Which product from zircon

| Family | Product | Made by | Status here |
| --- | --- | --- | --- |
| Chemical | Zirconium oxychloride, at least 36% (Zr,Hf)O₂ in the high-purity grade [5, p. 1-1-63] | Caustic fusion, acid, crystallisation | **Intermediate and second gate** |
| Chemical | Carbonate, sulfate, hydroxide, acetate | From oxychloride [1, p. 91] | Outside; same upstream |
| Ceramic | Unstabilised zirconia, 99.9% (Zr,Hf)O₂ [5, p. 1-1-63] | Calcining oxychloride, or precipitating first [5, p. 1-1-65] | Variant without yttria |
| **Ceramic** | **Yttria-stabilised zirconia powder** | Coprecipitation from oxychloride and yttria [5, p. 1-1-65] | **Selected** |
| Ceramic | Fused zirconia, mainly for refractories and ordinary glazes [4, p. 1-1-27] | Arc furnace | Other route, less pure product |
| Ceramic | Milled zircon (opacifier) | Milling only | Outside; no chemical step |
| Metal | Zirconium sponge and nuclear grade | Chlorination, hafnium removal, magnesium reduction | Belongs to [#792](792-hafnium.md) and [#1025](1025-hafnium.md) |

**Refining ends at the powder.** Adding binder, spray drying to press-ready granules, pressing, sintering and machining are fabrication and stay outside. The dental and bioceramics briefs buy *press-ready* powder, so granulation still sits between this gate and theirs.

### Reference grade

| Item | Value | Basis |
| --- | --- | --- |
| Functional unit | 1 t of stabilised powder, without binder, at the mill outlet | Choice |
| (Zr,Hf)O₂ | 93.3% | *Calculated* from the recipe [5, p. 1-1-180] |
| Y₂O₃ | 6.5%, or 3.7 mol% | *Calculated* from the same recipe |
| Al₂O₃ | 0.2% | Same |
| HfO₂, inside the (Zr,Hf)O₂ figure | 1.8% of it | *Calculated* from 2.1 kg Hf per 100 kg Zr, the ratio used in [#792](792-hafnium.md) |
| Particle size, surface area, chloride, radioactivity | **OPEN** | |

The composition assumes that zirconia, yttria and alumina are lost in equal shares (**ASSUMED**).

**Hafnium counts as product.** The producer states its assays as Zr[Hf]O₂ [5, p. 1-1-63]. A "99.9%" zirconia can therefore hold almost 2% HfO₂. All balances here count both metals together.

**Dental powder has less yttria.** At 3 mol%, the same oxychloride would need 61 kg of yttria instead of 75 kg (*calculated*). The dental brief quotes 4.5–6.0 wt% Y₂O₃ for one producer, slightly below this recipe.

## Routes and demonstrated scale

| Route | How it works | Evidence of scale | Decision |
| --- | --- | --- | --- |
| **Caustic fusion, acid, oxychloride** | Zircon and NaOH at about 700 °C, water wash, HCl, crystallisation [1, pp. 90–91] | **Demonstrated.** China made about 200,000 t of oxychloride in 2020, over 90% of the world total, in nearly 40 companies [3, section 3.1]. One of them made 56,191 t in 2025 [4, p. 1-1-52] | **Selected** |
| Thermal (electrofused) zirconia | Zircon and coke in an arc furnace at 2,800 °C. Silica leaves as SiO fume [1, p. 79] | **Demonstrated.** One producer: 10,884 t in 2024 and 6,598 t in 2025, capacity 16,000 t/a [4, p. 1-1-52] | Not selected. No slag removes impurities, so purity follows the feed [1, p. 80] |
| Carbochlorination | Zircon, coke and chlorine give ZrCl₄ and SiCl₄. Water turns ZrCl₄ into oxychloride [1, p. 96] | **Demonstrated for metal:** two US plants used it in 1982 [6, p. 2]. **For ceramic powder: unverified** | Not selected. See [#792](792-hafnium.md) for its balance |
| Caustic fusion, sulfuric acid, solvent extraction | Sulfate liquor is purified, then turned into oxychloride [7, PDF p. 163] | **Unverified.** An Indian demonstration plant was proposed for 1,900 t/a of zircon, on laboratory tests [7, PDF pp. 16 and 159] | Used as a yield check only |

**Why caustic fusion.** It makes the pure compounds that fine ceramics need [1, p. 90], it runs at the largest scale found, and it has the only usable set of open plant data. The price is a lot of salt and alkaline liquor.

## Boundary

```text
 zircon sand --+
 caustic soda -+-> [1 fusion ~700 C] -> [2 water wash] -> [3 acid conversion,] -> [4 dissolve,    ]
                        |                    |              [  filter         ]    [  filter silica]
                    water vapour        silicate lye         salt water                  |     |
                                                                                 silica residue |
                                                                                                v
 STABILISED <- [8 calcine,] <- [7 wash, ] <- [6 dissolve with yttria,] <- [5 concentrate,          ]
 POWDER        [  mill    ]    [  filter]    [  add ammonia          ]    [  crystallise, centrifuge]
                   |               |                                          |            |
               water vapour   NH4Cl effluent                              waste acid   OXYCHLORIDE
                                                                                        (second gate)
```

| | |
| --- | --- |
| **In** | Zircon sand, caustic soda, hydrochloric acid, yttria, alumina, ammonia, water, electricity, gas, steam, fuel oil |
| **Inside, and in the mass balance** | Steps 1 to 8, up to the untreated effluents |
| **Inside, but not in the mass balance** | Scrubbers and effluent treatment. The sources do not allow a closed balance; [what is known](#effluent-treatment-not-in-the-balance) is listed separately |
| **By-products** | Silicate lye and salt solution, both untreated |
| **Wastes leaving the mass balance** | Silica residue with undissolved zircon, waste acid, ammonium chloride effluent |
| **Wastes after treatment, not in the mass balance** | Sludge, mixed salt, treated water, spent scrubber liquor |
| **Outside** | Mining, yttria manufacture, upgrading the lye to a sodium silicate product, granulation, ceramic forming |

**Reactions** for zirconium and hafnium together. The first is from [6, p. 3]; the others are written here.

1. ZrSiO₄ + 4 NaOH → Na₂ZrO₃ + Na₂SiO₃ + 2 H₂O
2. Na₂ZrO₃ + 4 HCl + 6 H₂O → ZrOCl₂·8H₂O + 2 NaCl
3. ZrOCl₂ + 2 NH₃ + (1 + x) H₂O → ZrO₂·xH₂O + 2 NH₄Cl
4. YCl₃ + 3 NH₃ + 3 H₂O → Y(OH)₃ + 3 NH₄Cl, after dissolving Y₂O₃ in HCl

In practice, water washing already turns part of the sodium zirconate into hydrous oxide [6, p. 6]. The totals stay the same.

## Mass balance

**The balance ends where the effluents enter treatment.** Waste acid, salt water and ammonium chloride effluent are counted as they leave steps 3 to 7. No chemical, sludge or salt from treatment is in the stage 1, stage 2 or whole-chain tables.

### Inputs

| Quantity | Value | Source |
| --- | --- | --- |
| (Zr,Hf)O₂ in zircon sand | 65% | [8, footnote 1]. The source calls it ZrO₂; counting hafnium in it is **ASSUMED**. An Australian sand had 62.8% ZrO₂ and 1.2% HfO₂, 64.0% together [6, p. 3] |
| (Zr,Hf)O₂ in oxychloride | 36% | Lower limit of the high-purity grade [5, p. 1-1-63] |
| Caustic soda | 50% above theory | "More than 50%" [3, section 3.1]. Using exactly 50%, over 4 mol NaOH per mol zircon, is **ASSUMED** |
| Silicate lye | 5.75 t per t oxychloride | Middle of 5.5–6 t [3, section 3.1] |
| Undissolved residue | 268.07 t/a at 6,000 t/a oxychloride | Huantuo plant in Zibo, China [2, p. 3-12]. "Mainly zircon"; taken as dry and all zircon, **ASSUMED** |
| Silica in the slag | 476.07 t/a at the same plant | [2, p. 3-13] |
| Zirconium in the lye | 0.0244% | Middle of five samples [3, annex table 1] |
| Salt made in the acid step | 21,200 t per 60,000 t oxychloride | Design of a planned plant [4, p. 1-1-114] |
| Acid excess | 15% | A 2026 paper gives 10–20% [9, p. 143]. Applying it to all acid, with no recycle, is **ASSUMED** |
| Atomic weights | H 1.008, N 14.007, O 15.999, Na 22.990, Si 28.085, Cl 35.45, Y 88.906, Zr 91.222, Hf 178.49 | IUPAC abridged values, 2024 table [11]. Zirconium was revised in 2024; the older 91.224, still used elsewhere in this library, moves no flow by more than 0.02 kg per t of either stage's product (*calculated*) |
| Powder recipe, per t | 3 t oxychloride, 75 kg Y₂O₃, 2.5 kg Al₂O₃, 0.5 t liquid ammonia, 900 m³ pure water | [5, p. 1-1-180] |

### Stage 1: zircon to 1 t of oxychloride

*Calculated*, kg, before effluent treatment.

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Zircon sand | 603.1 | **Oxychloride, 36% (Zr,Hf)O₂** | **1,000.0** |
| Caustic soda, as NaOH | 757.8 | Silicate lye | 5,750.0 |
| Hydrochloric acid, as HCl | 496.7 | Sodium chloride | 353.3 |
| Net water | 5,561.0 | Water vapour from fusion | 105.0 |
| | | Silica in slag | 79.3 |
| | | Surplus HCl in waste acid | 64.8 |
| | | Undissolved zircon | 44.7 |
| | | Other sand minerals | 21.4 |
| **Total** | **7,418.5** | **Total** | **7,418.5** |

- **Zirconium recovery: 91.8%.** Of the loss, 7.7 points are undissolved zircon and 0.5 points leave in the lye. Zirconium in the sludge and waste acid is **OPEN**, so real recovery may be lower.
- **Closure.** Net water closes the total mass, so that total is no check. A separate hydrogen balance gives the same 5,561.0 kg of water, which confirms the arithmetic and formulas, not the plant data.
- **Net water** includes the water in the acid. It leaves out water that only passes through: the plant discharges 6.5 m³ of treated wastewater per tonne (see [effluent treatment](#effluent-treatment-not-in-the-balance)).
- Rows are rounded, so they add up within 0.1 kg.
- The acid is 1,602 kg at 31% or 1,505 kg at 33% (*calculated*).

### Cross-checks

Rows marked "input" compare a value the balance uses. The others were not used in it.

| Quantity | This balance | Reported | Reading |
| --- | ---: | ---: | --- |
| Na₂O in the lye | 6.95% | **6.09% at Huantuo**, the plant that supplies our residue data [2, annex 11] | **Balance is higher.** That value fits a caustic excess of 37%, or about 2,080 kg NaOH per t powder (*calculated*) |
| Same | 6.95% | 6.2–7.2% at a second plant; 6.7–7.8% in eight samples at a third [3, annex tables 1 and 2] | Agrees. Other samples hold 10–24%: these are stronger liquors |
| SiO₂ in the lye | 1.67% | **1.61% at Huantuo**; 1.7–1.9% at the second plant; 2.4–4.0% at the third | **Agrees with the first two.** The third plant may leave less silica in its slag |
| Silica in the Huantuo slag | 476 t/a, input | 338 t/a (*calculated*: 45.45% SiO₂ [2, annex 11] in 744.14 t/a [2, p. 3-13]) | **Does not agree.** One sample against a yearly figure. The lye analysis supports the larger number |
| Salt per t oxychloride | 353 kg, input | 339 kg for 2 Na per Zr (*calculated*) | The design figure fits reaction 2 |
| Sand per t oxychloride | 603 kg | 557 kg in the Indian design (*calculated*, 5,760 kg for 10,350 kg [7, PDF p. 24]) | That design expects 98.3% recovery, from laboratory work and by another acid route |
| Same | 603 kg | About 750 kg for China in 2020 (*calculated* from about 150,000 t and 200,000 t [3, section 3.1]) | **Does not agree.** Both national figures are rounded, but real plants may use more sand |

At 750 kg of sand, recovery would be only 74% (*calculated*). This is the largest uncertainty in the balance.

### Stage 2: oxychloride to 1 t of powder

*Calculated* from the recipe, kg, before effluent treatment.

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Oxychloride | 3,000.0 | **Stabilised powder** | **1,000.0** |
| Yttria | 75.0 | Oxide not in the product | 157.5 |
| Alumina | 2.5 | Ammonium chloride | 1,037.2 |
| HCl to dissolve the yttria, not in the recipe | 72.7 | Ammonia left over | 169.7 |
| Ammonia | 500.0 | Water from the oxychloride | 1,285.7 |
| **Total** | **3,650.2** | **Total** | **3,650.2** |

- **Residual: 157.5 kg of oxide, 13.6% of the oxides fed.** The source does not say where it goes. Fines in the wash water, rejects and recycled dust are possible. **OPEN.**
- Reported ammonia is 1.5 times the 330 kg that the chlorides need (*calculated*).
- The 900 m³ of pure water is left out of the table. It passes through.
- Rows are rounded, so they add up within 0.1 kg.

### Effluent treatment, not in the balance

The Huantuo plant neutralises its acid effluent with caustic soda, filters and settles it, and evaporates salt water [2, p. 3-4; radiological part, p. 16]. Below is what can be said for stage 1, in kg unless stated.

| Flow | Per t oxychloride | Per t powder | Basis |
| --- | ---: | ---: | --- |
| Surplus HCl to neutralise | 64.8 | 194 | *Calculated*, from stage 1 |
| Caustic soda needed, as NaOH | 71.1 | 213 | *Calculated*, 1 mol per mol HCl. No acid recycle and no other alkali is **ASSUMED** |
| Sodium chloride formed | 103.8 | 312 | *Calculated* |
| Water formed | 32.0 | 96 | *Calculated* |
| Sludge | 125 | 375 | *Calculated* from 750 t/a [2, p. 3-12]. Moisture is **OPEN** |
| Mixed salt recovered | 40.5 | 122 | *Calculated* from 243 t/a [2, p. 3-12] |
| Treated water discharged, m³ | 6.5 | 19.4 | *Calculated* from 38,858 m³/a [2, p. 3-11] |

- **With neutralisation, caustic soda rises from 2,273 to about 2,490 kg per t powder**, or 9% (*calculated*).
- **Do not add these rows to the balance.** The first four are our stoichiometry, the last three are plant totals, and they do not close. The recovered salt is far less than the 353 kg from step 3 plus the 104 kg formed here; where the rest goes at Huantuo is **OPEN**.
- The 353 kg of salt is a design figure. It is 14 kg above reaction 2, so it may already hold a little salt from neutralisation.
- **Scrubber liquor** is not quantified. The acid scrubbers use first-wash lye, which returns to the lye. Water from the caustic scrubbers ends in the wastewater [2, p. 2-12].
- **Stage 2** sends 1,037 kg of ammonium chloride and 170 kg of ammonia per t powder to treatment. Its chemicals, energy and products are **OPEN**.

### Whole chain, per tonne of powder

Before effluent treatment.

| Flow | Stoichiometric minimum | This balance | Basis of the right column |
| --- | ---: | ---: | --- |
| Zircon sand, kg | 1,435 | **1,809** | *Calculated*, stage 1 × 3 |
| Caustic soda, as NaOH, kg | 1,202 | **2,273** | *Calculated* |
| Hydrogen chloride, kg | 1,159 | **1,563** | *Calculated*: 1,490 + 72.7 |
| Yttria, kg | 64.8 | **75** | Reported [5] |
| Ammonia, kg | 285 | **500** | Reported [5] |
| Pure water in stage 2, m³ | – | **900** | Reported [5] |
| Silicate lye, t | – | **17.3** | *Calculated* |
| Sodium chloride, kg | – | **1,060** | *Calculated* |
| Silica in slag, kg | – | **238** | *Calculated* |
| Undissolved zircon, kg | – | **134** | *Calculated* |
| Ammonium chloride, kg | – | **1,037** | *Calculated* |
| Zirconium recovery | 100% | **79.3%** | 91.8% × 86.4% |

The minimum assumes full recovery of the metals in 1 t of powder, 4 mol NaOH and 4 mol HCl per mol of zirconium, 6 mol HCl per mol of Y₂O₃, and no excess.

**Extra purification is not included.** The producer makes the high-purity grade by reworking industrial oxychloride [5, p. 1-1-63]. Here the first crystallisation reaches 36% directly (**ASSUMED**). The yield and acid of the rework are **OPEN**.

### Sensitivity

*Calculated*, kg per t powder; base 1,809 sand, 2,273 NaOH and 1,490 HCl in stage 1.

| Change | Sand | NaOH | HCl |
| --- | ---: | ---: | ---: |
| Sand at 750 kg per t oxychloride | 2,250 | 2,827 | 1,490 |
| Sand with 64% (Zr,Hf)O₂ | 1,838 | 2,273 | 1,490 |
| Oxychloride with 35% (Zr,Hf)O₂ | 1,763 | 2,215 | 1,470 |
| Caustic 37% above theory | 1,809 | 2,076 | 1,490 |
| Acid excess 0 / 20% | 1,809 | 2,273 | 1,296 / 1,555 |

The caustic excess is uncertain between about 37% and 50%. The lower value comes from one lye sample, and assumes 5.75 t of lye.

## Energy

**The energy boundary is wider than the mass balance.** The Huantuo steam and electricity figures cover the whole project, including its effluent treatment. The report does not give the share of treatment.

**Oxychloride**, per tonne, *calculated* from yearly totals at 6,000 t/a. The plant is Huantuo. The report states before and after a retrofit; the "after" figures are plans.

| Use | Before | After | Source and limits |
| --- | ---: | ---: | --- |
| Natural gas, to melt the caustic | 110 m³ | 110 m³ | [2, pp. 2-10 and 3-9] |
| Steam, whole project | 3.0 t | 1.0 t | [2, p. 3-9]. Two-stage evaporation saves 2.0 t. Steam added for the silicate by-product is excluded |
| Electricity, whole project | 672 kWh | 744 kWh | [2, p. 3-9]. Equals the 560 kW load over 7,200 h, so probably a design figure. Includes the silicate unit |

| Step | Minimum or check | Status |
| --- | --- | --- |
| Fusion | Heating and reacting the zircon to 600 °C takes 798 kJ per kg of zircon [6, p. 4], or **0.43 GJ** per t oxychloride. The gas supplies about 4.0 GJ | *Calculated*; 36 MJ/m³ for gas is **ASSUMED** |
| Evaporation | 3.0 t of steam gives about 6.3 GJ and 1.0 t about 2.1 GJ | *Calculated*; 2.1 GJ per t steam is **ASSUMED** |
| Precipitation to milling | **7,000 kWh and 250 kg of fuel oil** per t powder for the section [5, pp. 1-1-180 to 1-1-181] | Reported. The oil is about 10 GJ at an **ASSUMED** 40 MJ/kg |
| Calcination alone | **OPEN** | Needs filter cake moisture and furnace type |
| Making 900 m³ of pure water | About 890 kWh at the 0.99 kWh/m³ of `demineralised-water-1` | *Calculated*. Whether the 7,000 kWh already covers it is **OPEN** |

**Per tonne of powder, before the retrofit:** 9,016 kWh of electricity, 330 m³ of gas, 9.0 t of steam and 250 kg of fuel oil (*calculated*). The two stages come from different companies and years.

**Heat of fusion: sources conflict.** The US Bureau of Mines finds the fusion exothermic, about −70 kJ/mol at 627 °C [6, table 2, p. 4]. A 2026 paper prints +286 kJ/mol for another reaction equation with 6 NaOH [9, p. 143]. We use the Bureau, which shows its basis.

## By-products and allocation

| Stream | What happens to it | Evidence |
| --- | --- | --- |
| Silicate lye | Sold, or made into sodium silicate with the silica slag and bought quartz | [2, pp. 3-6 and 3-10; 3, section 3.1] |
| Salt solution | Discharged after treatment, or salt recovered | A treatment unit recovers 243 t/a of mixed salts [2, p. 3-12]. The planned plant sells sodium chloride [4, p. 1-1-114] |
| Silica residue | Dissolved into silicate. The rest went to a brick maker | [2, p. 3-12] |

The planned plant expects 94% of its income from oxychloride and the rest from water glass, a concrete additive and salt (*calculated* from [4, p. 1-1-114]). Its prices per kg span a factor of 160. Under the [system model](../system-model.md#2-multi-functionality), a price ratio above 5 leads to economic allocation. Mass allocation would put most of the burden on the lye, which is mostly water. These are one company's forecast prices, so a study needs its own.

## Hazards, wastewater and radioactivity

A hazard study is **not done**. Points to start from:

| Hazard | Where | US workplace limit [10] |
| --- | --- | --- |
| Molten caustic at 600–700 °C, caustic mist | Fusion, first wash | NaOH 2 mg/m³ |
| Hydrogen chloride vapour | Acid steps, evaporation, crystallisation, acid tanks. All go to scrubbers [2, p. 2-11] | 5 ppm, ceiling |
| Ammonia | Precipitation, storage | 50 ppm |
| Zirconium and yttrium dust | Calcining, milling, packing | 5 mg/m³ as Zr; 1 mg/m³ for yttrium |

Water on molten caustic can boil violently, and strong acid meets residual alkali in step 3. Both need their own safeguards.

**Emissions to air** at the oxychloride plant are 1.1–1.3 t/a of HCl and 0.74 t/a of NOₓ [2, pp. 3-10 and 3-13], about 0.2 and 0.12 kg per t oxychloride (*calculated*). The report prints two totals for HCl.

**Wastewater, stage 1.** The plant neutralises its acid effluent with caustic. Iron hydroxide then carries thorium and uranium into the sludge. Filtering and salt evaporation follow [2, radiological part, p. 16]. The flows are under [effluent treatment](#effluent-treatment-not-in-the-balance).

**Wastewater, stage 2: a serious gap.** The recipe implies 1,037 kg of ammonium chloride and 170 kg of ammonia per t powder. That is **411 kg of nitrogen in about 900 m³**, with about 1.2 g/L of ammonium chloride (*calculated*). The 2007 filing mentions only a small amount of alkaline wastewater [5, p. 1-1-181]. Ammonia recovery and discharge limits are **OPEN**.

### Radioactivity

Zircon holds uranium and thorium. Melting it with caustic breaks the grains and releases them [1, p. 92].

Huantuo plant after its retrofit. Activities in Bq/g; flows as used in the nuclide check below.

| Material | Flow, t/a | Source of the flow | U-238 | Th-232 | Ra-226 | Activity is |
| --- | ---: | --- | ---: | ---: | ---: | --- |
| Zircon sand, sample 1 | 3,619, both samples | *Calculated*: 603.1 kg × 6,000 t/a | 3.966 | 0.976 | 3.188 | Measured |
| Zircon sand, sample 2 | | | 4.312 | 1.054 | 3.441 | Measured |
| Oxychloride | 6,000 | [2, table 3-3, p. 3-6] | 0.0616 | 0.291 | **1.821** | Measured |
| Sodium silicate solution | 11,000 | [2, table 3-3, p. 3-6] | 0.429 | 0.136 | 0.114 | **Calculated by the report** |
| Residue after dissolving the silica | 268.07 | [2, p. 3-12] | 22.221 | 3.261 | 1.153 | **Calculated by the report** |
| Effluent sludge | 750 | [2, p. 3-12] | **43.360** | 5.145 | 3.397 | Measured |

All activities are from [2, radiological part, table 2-16, p. 17], converted from Bq/kg. Its note says which ones are calculated, from a nuclide balance that the public version withholds. The others are single samples measured by gamma spectrometry [2, radiological part, p. 22]. Whether they refer to dry or wet material is **OPEN**.

**The 11,000 t/a stream** is the planned output of saleable sodium silicate solution after the retrofit. Before, the plant made 18,000 t/a to a company standard; the new product meets a national one. It is made from the lye, the silica slag and bought quartz, so it is not the 5.75 t of lye per t oxychloride in our balance.

The report compares with an exemption level of 1 Bq/g and stores sand, product and residues in separate locked sheds [2, radiological part, pp. 17–18].

- **The product is above 1 Bq/g for radium here.** The IAEA reports below 0.04 Bq/g of radium-226 for another oxychloride and 0.001 Bq/g or less for two zirconia powders [1, table 35, p. 93]. Purification makes the difference. Medical powder needs its own limit and test: **OPEN**.
- **Do not build a nuclide balance on this table.** With our sand demand, more activity leaves than enters (*calculated*):

    | GBq/a | U-238 | Th-232 | Ra-226 |
    | --- | ---: | ---: | ---: |
    | In, with the sand (mean of both samples) | 15.0 | 3.67 | 12.0 |
    | Out, oxychloride | 0.37 | 1.75 | 10.9 |
    | Out, silicate solution | 4.72 | 1.50 | 1.25 |
    | Out, residue | 5.96 | 0.87 | 0.31 |
    | Out, sludge | 32.5 | 3.86 | 2.55 |
    | Total out | 43.6 | 7.97 | 15.0 |
    | Out / in | 2.9 | 2.2 | 1.3 |

    Rows are rounded, so they may not add up in the last digit.

- **The sludge causes the uranium excess.** On its own it holds 2.2 times the uranium in the sand, and about as much thorium as the sand (*calculated*). Its activity is measured, so the values the report calculated are not the reason. A dry activity multiplied by a wet tonnage may explain part of it.
- **The plant before the retrofit gives the same totals.** With 18,000 t/a of solution, 610.43 t/a of slag and 225.35 t/a of residue [2, table 3-3; radiological part, p. 13] and the activities measured then [2, radiological part, p. 22], outputs agree within 0.1% (*calculated*). The report's calculated values therefore appear only to move the old activity into the new streams. We do not treat them as independent evidence.
- **Left out of the check:** 3 t/a of iron scrap, the discharged water (both below 0.2% of the output) and 38.89 t/a of settling residue from bought quartz, for which no activity is given.
- **Worker dose** in caustic dissolution is below 1 mSv/a in unpublished company data quoted by the IAEA [1, p. 94]. The 2026 paper reports 11 mSv/a for wastewater workers at one plant [9, p. 141]. Treat the effluent plant as the critical workplace.
- **Scale concentrates radium.** Deposits in one effluent tank exceeded 5,000 Bq/g [1, p. 94].

Sending this sludge to a brick maker, as the Huantuo report does for its general solid waste, should not be copied without a radiological permit.

## Library links

Checked in `processes/`, `coverage.yaml`, `chemicals/chemicals.yaml`, `lci/` and `docs/discovery/` on 30 December 2026. No library process makes a zirconium compound, and the chemicals registry has no zirconium or yttrium entry.

| Flow | Entry | Note |
| --- | --- | --- |
| Zircon sand | `zircon-sand` in `lci/open/metals-alloys.yaml` | Usable feed, climate change only. Its name says 50% Zr; 65% ZrO₂ is 48% Zr (*calculated*) |
| Zirconium metal | `zirconium` in the same file | **Not a proxy** for zirconia powder |
| Caustic soda | `chlor-alkali-1` | 50 wt% solution. 2,273 kg NaOH is 4,546 kg of it. The plants melt solid flakes, so drying it is an extra step |
| Hydrochloric acid | `hydrogen-chloride-1` | 33 wt% acid. 1,563 kg HCl is 4,736 kg of it |
| Ammonia | `ammonia-1` | Liquid |
| Pure water | `demineralised-water-1` | |
| Yttria | None | Same family as [rare-earth separation, #1228](1228-rare-earth-separation.md). **OPEN** |
| Silicate lye | [Sodium silicate, #1158](1158-sodium-silicate.md) | That brief uses soda ash and a furnace. This would be a second, weaker source |
| Ammonium chloride | Registry entry `ammonium-chloride` | Too dilute to sell as it leaves |

| Brief | Relation |
| --- | --- |
| [#792](792-hafnium.md), [#1025](1025-hafnium.md) | Nuclear zirconium and hafnium. See below |
| [#945](945-dental-materials.md) | Needs 1,056 kg of *press-ready* powder per t of blanks. This gate supplies it after granulation, at about 3 mol% yttria |
| [#1183](1183-bioceramics.md) | Needs stabilised zirconia for toughened alumina |
| [#983](983-pzt-powder.md), [#901](901-ceramic-colorants.md) | Need zirconia **without** yttria. The variant above fits |

**The hafnium rule of #792 does not apply here.** That rule splits the burden of the shared chlorination and extraction section between two separated metals. In this route hafnium is never separated: it stays in the oxychloride and the powder and is sold as zirconia. There is one product, so nothing is split. If a plant feeds this oxychloride to a hafnium separation, the rule starts at that plant, and the oxychloride enters it as a purchased feed.

**Open question for #792 and #1025.** #792 hands the purification of nuclear zirconium to #1270, and #1025 suggests drawing the shared plant under #1270. This brief covers neither. Someone must decide whether that plant stays with #792 or gets its own issue. The other briefs are not changed here.

## What a Tier 1 entry still needs

1. **One plant's feed list** for sand, caustic and acid. The Huantuo report withholds its list as confidential.
2. A second source for the **powder recipe**, newer than 2007, with water use and the fate of 13.6% of the oxides.
3. **Effluent treatment, to close the balance to the discharge point:** neutralising chemicals, sludge moisture and composition, and salt for stage 1; treatment, ammonia recovery and discharge limits for stage 2.
4. **Acid recycle** and the yield of the purification to 36% oxychloride.
5. **Calcination:** cake moisture, temperature, furnace and fuel.
6. An inventory for **yttria**.
7. **Radium** in the powder and a disposal route for the sludge.
8. A person's decision on the gate: stabilised powder, oxychloride, or both.

**Recommendation: keep P3 and open one process entry when points 1 to 3 are filled.** Model stages 1 and 2 as separate sections, so that oxychloride can also be an intermediate product for other zirconium chemicals. An entry that stops at oxychloride is possible earlier, because its silica and salt figures already agree between sources and its caustic within about 10%.

## Script

<details>
<summary>Script for the calculated values</summary>

```python
# kg and kmol. Bracketed numbers are the source register.
# Atomic weights: IUPAC abridged values, 2024 table [11].
Zr, Hf, Si, Y, Na, Cl, N, O, H = 91.222, 178.49, 28.085, 88.906, 22.990, 35.45, 14.007, 15.999, 1.008
W, HCl, NaOH, NaCl, NH3, NH4Cl = 2*H + O, H + Cl, Na + O + H, Na + Cl, N + 3*H, N + 4*H + Cl
SiO2, Na2O, Y2O3 = Si + 2*O, 2*Na + O, 2*Y + 3*O
h = 2.1/Hf/(100/Zr)                      # mol Hf per mol Zr: 2.1 kg per 100 kg (brief 792)
M = (Zr + h*Hf)/(1 + h); MO2 = M + 2*O   # one "metal" M = Zr + Hf

def zoc(assay=0.36, grade=0.65, caustic=1.5, acid=1.15, lye=5750, sand=None):
    """Zircon sand to 1,000 kg oxychloride."""
    n = 1000*assay/MO2                                 # kmol M in product
    res = 268.07/6                                     # undissolved residue, kg, taken as zircon [2]
    gel = 476.07/6                                     # silica in the slag [2]
    n_res, n_lye = res/(MO2 + SiO2), lye*0.000244/Zr   # 0.0244 % Zr in the lye [3]
    lost = 0 if sand is None else sand*grade/MO2 - n - n_res - n_lye
    nin = n + n_res + n_lye + lost
    sand = nin*MO2/grade
    n_oh = caustic*4*nin
    n_salt = 21200/60000*1000/NaCl                     # 21,200 t salt per 60,000 t product [4]
    n_acid = (2*n + n_salt)*acid
    na2o = (n_oh - n_salt)/2*Na2O
    si_lye = nin*SiO2 - n_res*SiO2 - gel
    vap = 2*(nin - n_res)*W
    zr_lye = n_lye*MO2
    ins = {"sand": sand, "NaOH": n_oh*NaOH, "HCl": n_acid*HCl}
    out = {"oxychloride": 1000, "lye": lye, "residue": res, "silica gel": gel, "NaCl": n_salt*NaCl,
           "surplus HCl": n_acid*HCl*(1 - 1/acid), "other minerals": sand - nin*(MO2 + SiO2), "vapour": vap, "lost MO2": lost*MO2}
    ins["net water"] = sum(out.values()) - sum(ins.values())
    # second route to the water: hydrogen atoms
    w_out = (1000 - n*(M + O + 2*Cl))/W + (lye - na2o - si_lye - zr_lye)/W + vap/W
    w_h = (2*w_out + n_acid*(1 - 1/acid) - n_oh - n_acid)/2*W
    return dict(ins=ins, out=out, n=n, nin=nin, rec=n/nin, na2o=na2o/lye*100, sio2=si_lye/lye*100, si=si_lye, na=na2o,
                w_h=w_h, minimum=(n*MO2/grade, 4*n*NaOH, 4*n*HCl), reacted=(nin - n_res)*(MO2 + SiO2), octa=n*(M + O + 2*Cl + 8*W))

def ysz(z=3000, y=75.0, al=2.5, nh3=500.0, assay=0.36):
    """3,000 kg oxychloride to 1,000 kg stabilised powder [5]."""
    n, ny = z*assay/MO2, y/Y2O3
    salt = 2*n + 6*ny
    ins = {"oxychloride": z, "Y2O3": y, "Al2O3": al, "HCl for Y2O3": 6*ny*HCl, "NH3": nh3}
    ox = n*MO2 + y + al
    out = {"powder": 1000, "oxide not in product": ox - 1000, "NH4Cl": salt*NH4Cl, "NH3 left": nh3 - salt*NH3,
           "water from oxychloride": z - n*(MO2 + 2*HCl)}
    return dict(ins=ins, out=out, close=sum(ins.values()) - sum(out.values()), yld=1000/ox, molY=ny/(ny + n), wtY=y/(y + n*MO2),
                nh3min=salt*NH3, y3=n*0.03/0.97*Y2O3, N=nh3*N/NH3, hfo2=h*(Hf + 2*O)/((1 + h)*MO2), metal=n*MO2/ox*1000, yox=y/ox*1000)

if __name__ == "__main__":
    f = lambda d: {k: round(v, 1) for k, v in d.items()}
    a, b = zoc(), ysz()
    print("OXYCHLORIDE, per t"); print(f(a["ins"]), round(sum(a["ins"].values()), 1)); print(f(a["out"]), round(sum(a["out"].values()), 1))
    print({k: round(a[k], 4) for k in ("n", "nin", "rec", "na2o", "sio2", "si", "na", "w_h", "reacted", "octa")}, "min", [round(x) for x in a["minimum"]])
    print("POWDER, per t"); print(f(b["ins"]), round(sum(b["ins"].values()), 1)); print(f(b["out"]), round(sum(b["out"].values()), 1))
    print({k: round(v, 4) for k, v in b.items() if k not in ("ins", "out")})
    print("CHAIN x3", {k: round(3*v) for k, v in a["ins"].items()}, {k: round(3*v) for k, v in a["out"].items()}, "Zr recovery", round(a["rec"]*b["yld"], 3))
    m = b["metal"]/MO2; ny = b["yox"]/Y2O3
    print("CHAIN minimum: sand", round(m*MO2/.65), "NaOH", round(4*m*NaOH), "HCl", round(4*m*HCl + 6*ny*HCl), "NH3", round((2*m + 6*ny)*NH3), "Y2O3", round(b["yox"], 1))
    for kw in (dict(assay=.35), dict(grade=.64), dict(caustic=1.37), dict(acid=1.0), dict(acid=1.2), dict(lye=5500), dict(lye=6000), dict(sand=750)):
        q = zoc(**kw); print(kw, "sand", round(3*q["ins"]["sand"]), "NaOH", round(3*q["ins"]["NaOH"]), "HCl", round(3*q["ins"]["HCl"]), "Na2O%", round(q["na2o"], 2), "SiO2%", round(q["sio2"], 2), "rec", round(q["rec"], 3))
    # effluent treatment, outside the balance: HCl + NaOH -> NaCl + H2O
    k = a["out"]["surplus HCl"]/HCl
    for name, v in (("surplus HCl", k*HCl), ("NaOH", k*NaOH), ("NaCl", k*NaCl), ("water", k*W), ("sludge", 750/6), ("mixed salt", 243/6)):
        print("TREATMENT", name, round(v, 1), "per t powder", round(3*v))
    print("NaOH with treatment", round(3*(a["ins"]["NaOH"] + k*NaOH)), "salt above reaction 2", round(a["out"]["NaCl"] - 2*a["n"]*NaCl, 1))
    # radionuclides, Bq/kg for U-238, Th-232, Ra-226. rp = radiological part of [2]
    sand = [(3966 + 4312)/2, (976 + 1054)/2, (3188 + 3441)/2]  # mean of two samples, rp table 2-16, p. 17
    zoc_, sludge = (6000, 61.6, 291, 1821), (750, 43360, 5145, 3397)  # t/a: table 3-3, p. 3-6; p. 3-12. Bq/kg: rp p. 17
    after = {"oxychloride": zoc_, "sludge": sludge,
             "silicate solution": (11000, 429, 136, 114),      # t/a: table 3-3, p. 3-6. Bq/kg: calculated by the report, rp p. 17
             "residue": (268.07, 22221, 3261, 1153)}           # t/a: p. 3-12. Bq/kg: calculated by the report, rp p. 17
    before = {"oxychloride": zoc_, "sludge": sludge,           # t/a: table 3-3, rp p. 13. Bq/kg: measured, rp p. 22
              "silicate solution": (18000, 62.0, 26.4, 27.1), "slag": (610.43, 13287, 2553, 1481), "residue": (225.35, 6441, 1474, 748)}
    for i, nuc in enumerate(("U-238", "Th-232", "Ra-226")):
        gin = a["ins"]["sand"]*6000*sand[i]/1e9                # GBq/a
        new, old = ({k: 1000*v[0]*v[i + 1]/1e9 for k, v in t.items()} for t in (after, before))
        print(nuc, "GBq/a in %.2f" % gin, {k: round(v, 2) for k, v in new.items()}, "out %.2f ratio %.2f" % (sum(new.values()), sum(new.values())/gin),
              "before retrofit %.2f" % sum(old.values()), "sludge/in %.2f" % (new["sludge"]/gin))
    print("energy per t oxychloride: fusion GJ", a["reacted"]*798e-6, "gas m3", 660/6, "kWh", 4032/6, 4464/6, "steam t", 18000/6000, 6000/6000, "wastewater m3", 38858.08/6000)
    print("NH4Cl g/L", b["out"]["NH4Cl"]/900, "demin kWh", 900*.99, "revenue share", 84955.75/90357.52, "HCl 31%/33% kg", a["ins"]["HCl"]/.31, a["ins"]["HCl"]/.33)
```

</details>

## Source register

Read on 30 December 2026. Facts are restated in our own words; no table, figure or text is copied. Chinese sources were read in Chinese. Page numbers are the printed ones unless "PDF p." is given.

| No. | Source | Used | Reuse terms |
| --- | --- | --- | --- |
| 1 | IAEA, [*Radiation Protection and NORM Residue Management in the Zircon and Zirconia Industries*](https://www-pub.iaea.org/MTCD/Publications/PDF/Pub1289_Web.pdf), Safety Reports Series 51, 2007 | Pp. 79–80, 90–96, table 35 | IAEA copyright. Facts only |
| 2 | [Environmental report for the oxychloride retrofit of Zibo Huantuo Biotechnology](https://qxb-img-osscache.qixin.com/qianlima/%E6%B7%84%E5%8D%9A%E5%B8%82%E7%94%9F%E6%80%81%E7%8E%AF%E5%A2%83%E5%B1%80%E5%85%B3%E4%BA%8E2022%E5%B9%B44%E6%9C%881%E6%97%A5%E5%BB%BA%E8%AE%BE%E9%A1%B9%E7%9B%AE%E7%8E%AF%E5%A2%83%E5%BD%B1%E5%93%8D%E8%AF%84%E4%BB%B7%E6%96%87%E4%BB%B6%E5%8F%97%E7%90%86%E6%83%85%E5%86%B5%E7%9A%84%E5%85%AC%E7%A4%BA-%E6%B7%84%E5%8D%9A%E7%8E%AF%E6%8B%93%E7%94%9F%E7%89%A9%E7%A7%91%E6%8A%80%E6%9C%89%E9%99%90%E5%85%AC%E5%8F%B8%E7%8E%AF%E8%AF%84%E5%85%AC%E7%A4%BA%E7%89%88.pdf), public version, disclosed April 2022; copy on a company-data site | Pp. 2-8 to 2-12, 3-4 to 3-13; radiological part pp. 12–18 and 22; annex 11 (handwritten laboratory sheet of 2021, read from the page image). Capacity figures; monitoring from 2020–2021 | Public disclosure document. No open licence found. Facts only |
| 3 | [Drafting notes for the association standard on by-product lye from oxychloride](http://www.cnsmq.com/uploadfile/2022/0919/20220919053335863.doc), written by four producers, 2022, no page numbers | Section 3.1 (first part of chapter 3), annex tables 1–4 | No open licence found. Facts only |
| 4 | [Guangdong Orient Zirconic, share offering prospectus](https://pdf.dfcfw.com/pdf/H2_AN202608061827721025_1.pdf), application draft, 2026 | Pp. 1-1-27, 1-1-52, 1-1-114. The 60,000 t/a plant is planned | Public filing. No open licence found. Facts only |
| 5 | [Guangdong Orient Zirconic, first prospectus](https://pdf.dfcfw.com/pdf/H2_AN201202270004112981_1.pdf), 2007 | Pp. 1-1-62 to 1-1-65, 1-1-180, 1-1-181. Recipe for a 2,000 t/a project, based on the process of the time | Public filing. No open licence found. Facts only |
| 6 | MacDonald, Guidotti and Henry, [*Method for Producing Zirconyl Sulfate Solution From Zircon Sand*](https://stacks.cdc.gov/view/cdc/237717/cdc_237717_DS1.pdf), US Bureau of Mines RI 8718, 1982. Laboratory work | Pp. 2–6. Equations and tables on pp. 3 and 4 read from the page image | US government work |
| 7 | [Environmental assessment annexures for a demonstration plant of Indian Rare Earths](https://environmentclearance.nic.in/writereaddata/Online/EDS/30_Apr_2018_105955663Q68RFH52AnnexureCoverLrandADSIREL.pdf), filed 2018. Proposed plant | PDF pp. 16, 24, 159, 163 | Government portal. No open licence found. Facts only |
| 8 | USGS, [Mineral Commodity Summaries 2026, Zirconium and Hafnium](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-zirconium-hafnium.pdf) | Footnote 1 | US public domain, except credited third-party data |
| 9 | Bai and others, [classification of pollutants from oxychloride production](https://doi.org/10.20237/j.issn.1007-7545.2026.01.014), *Nonferrous Metals (Extractive Metallurgy)* 2026 (1), 141–149, in Chinese | Pp. 141 and 143 | Journal copyright. Facts only |
| 10 | [29 CFR 1910.1000, table Z-1](https://www.govinfo.gov/content/pkg/CFR-2023-title29-vol6/xml/CFR-2023-title29-vol6-sec1910-1000.xml), 2023 edition | HCl, NaOH, ammonia, yttrium, zirconium compounds | US public domain |
| 11 | IUPAC Commission on Isotopic Abundances and Atomic Weights, [abridged standard atomic weights 2024](https://www.ciaaw.org/abridged-atomic-weights.htm) and its [zirconium page](https://www.ciaaw.org/zirconium.htm) | The nine values under [Inputs](#inputs). The table is the 2021 report with gadolinium, lutetium and zirconium revised in 2024 | Copyright of the Commission. Facts only |

**Set aside or not reached. No value was used from any of these.**

- **Chinese patents** CN 1460644 A, CN 103011278 B, CN 104556223 A and WO 2015/089829 A1. The patent site refused our request. Search results suggest that they state sand and acid consumption, so they should be read next.
- **Environmental report for a 10,000 t/a zirconium materials project** in Jiyuan, China. The government site refused our request.
- **Radiological report for a 150 t/a oxychloride project** in Zibo. The government site could not be reached.
- **Orient Zirconic, 2013 study on scandium from mother liquor.** The filing site returned no file.
- [US 4,256,463](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4256463), oxychloride from tetrachloride. Read, but it belongs to the chlorination route.
- [Ullmann, Zirconium and Zirconium Compounds](https://doi.org/10.1002/14356007.a28_543.pub2) and [Kirk-Othmer](https://doi.org/10.1002/0471238961): licensed pointers only, not consulted.
