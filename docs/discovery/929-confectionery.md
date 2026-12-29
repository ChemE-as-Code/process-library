# Confectionery – deposited lemon drops

[Issue #929](https://github.com/ChemE-as-Code/process-library/issues/929) · P3 ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174)

Unreviewed discovery brief. No process ID reserved. Calculation maturity and review
are both **not assessed**. Numbers in parentheses refer to the sources below.
**ASSUMED** marks a modelling choice, **OPEN** marks missing evidence, and
"calculated" marks our own arithmetic.

## Product and route choice

The product is a clear, unfilled hard-boiled sweet of sucrose and glucose syrup
with citric acid and lemon oil, 5 g per piece, each piece wrapped. The final
water content is 2.0 wt% (**ASSUMED**). Sources put hard candy at 1 to 2% (1, col. 1
l. 32–33), below 2% (2, "Hard-boiled sweets") and 2 to 3% (3, Introduction).
A buyer's moisture limit and the shelf life are **OPEN**.

No existing brief covers it. [Cocoa processing](751-cocoa-processing.md) ends at
cocoa ingredients and [chocolate manufacture](752-chocolate-manufacture.md) at bulk
chocolate. [Glucose syrup](729-glucose-syrup-dextrose.md) is a feed.
[Intense sweeteners](1535-intense-sweeteners.md) covers acesulfame K, which is not used here.

| Variant | Demonstrated scale | Decision |
| --- | --- | --- |
| Continuous vacuum cooking, then depositing into moulds | One vendor rates its continuous vacuum thin-film cookers at 120 to 2,800 kg/h (4) and its smallest depositor at up to 54 kg/h (5). These are equipment ratings. Output of a named site on this route is **OPEN**. | **Selected.** The water balance fixes most of the heat duty, the pieces are metered, and there is no starch loop. |
| Batch cooking in an open or steam-jacketed pan, then forming | A UK factory made its sugar confectionery by batch cooking (6, section 3.1.1). Its output is not given. Open-fire scale is **OPEN**. (2) lists the open pan as one of three boiling methods and says vacuum cookers are not generally used at small scale. | Not selected. No batch size, cycle time or fuel use was found. |
| Starch-mogul moulding of gumdrops | Tootsie Roll Industries, Chicago: the permit caps moulding starch at 185,000 short tons/year and candy from two mixing kettles at 70,000 short tons/year (7, condition 15). That is 167,829 and 63,503 t/year. These are limits, not output. | Not selected. It is the best documented site, but the product is a gelled sweet. It needs starch conditioning and recirculation as well. |

Hard candy is also proven at plant scale without its route being recorded. A US energy
audit of 1989 lists a Colorado plant with hard candy as principal product at
32,000,000 lb/year (8), which is 14,515 t/year. Whether it used vacuum cooking or
depositing is **OPEN**, so deployment of the selected route stays unverified.

The cleaner-production case on the issue, Cadbury Schweppes at Ringwood (9), reports
over 25,000 t/year of chocolate products. It says nothing about hard candy.

## Boundary and capacity

The functional unit is **1 t of packaged product**, measured as net candy at the
wrapper discharge. At 5 g each this is 200,000 pieces.

The screening capacity is that of the Colorado plant (8): 14,515 t/year in 4,680 h,
so 3.10 t/h. The cooker discharge is then 1.093 × 3.10 = 3.39 t/h, more than one of
the largest cookers in (4) delivers, so the case needs two.

Inside the boundary: ingredient receipt, dissolving, cooking, dosing, depositing,
cooling, wrapping and rework. Outside: making the ingredients and film, secondary
packing, distribution, and off-site treatment of waste and wastewater. Wrapping film
passes straight through and is **OPEN** in kg/t.

```text
sucrose, glucose syrup, water
        |
        v
    DISSOLVING <---------------- rework (clean rejects) <----+
        |  liquor, 20% water                                 |
        v                                                    |
 COOKING + VACUUM FLASH ----> water vapour to condenser      |
        |  hot mass                                          |
        v                                                    |
 ACID + FLAVOUR DOSING <---- citric acid, lemon oil          |
        |                                                    |
        v                                                    |
 DEPOSITING -> COOLING TUNNEL -> DEMOULDING + INSPECTION ----+
                                        |         |
                                        |         +--> discarded candy
                                        v
                            film ->  WRAPPING  -> packaged drops
```

Operating window from a patent on continuous hard-candy cooking (10). The liquor
enters at about 20% water (col. 4 l. 28–30). In the conventional sugar process the coil reaches
about 140 °C and 97% solids (col. 1 l. 31–34). A vacuum stage then brings the water
down to about 1.5% (col. 1 l. 41–42). For sugar substitutes it gives a vacuum of
0.05 bar absolute (col. 3 l. 2–3). The figure for sucrose liquor is **OPEN**.

## Mass balance per tonne

Inputs to the calculation:

- Sucrose to syrup is 50 to 25 by mass, from the optimised water-based trial in (11,
  section 2.2.3). This is a gram-scale recipe, not a plant recipe.
- Syrup dry substance is 80% (**ASSUMED**). The dissolved liquor holds 20% water (10).
- Citric acid is 1.0% of the candy (**ASSUMED**). Lemon oil is 0.2 mL/kg, from
  20 µL per 100 g in (11), at 0.85 kg/L (**ASSUMED**). The grade has no colour.
- Discarded candy is 4.1% of the candy made. This is the factory waste share for sugar
  products in (6, Table 2). Using it for this line is **ASSUMED**.
- Rework is 50 kg/t, dissolved again (**ASSUMED**).

The candy made is 1,000 / (1 − 0.041) = 1,042.75 kg. Its carbohydrate is
0.98 × 1,042.75 − 10.43 − 0.18 = 1,011.29 kg, split 50 : 20 on dry matter.

| Stream | Calculation | Total, kg | Water, kg |
| --- | --- | ---: | ---: |
| In – sucrose | 1,011.29 × 50 / 70 | 722.35 | 0.00 |
| In – glucose syrup | 1,011.29 × 20 / 70 = 288.94 dry, divided by 0.80 | 361.18 | 72.24 |
| In – dissolving water | 265.07 in the liquor − 72.24 − 1.00 in rework | 191.84 | 191.84 |
| In – citric acid | 0.010 × 1,042.75 | 10.43 | 0.00 |
| In – lemon oil | 0.2 × 0.85 × 1.04275 | 0.18 | 0.00 |
| In – colour | clear grade | 0.00 | 0.00 |
| Out – packaged candy, net | functional unit | 1,000.00 | 20.00 |
| Out – discarded candy | 1,042.75 − 1,000 | 42.75 | 0.86 |
| Out – water vapour | 265.07 − 0.02 × 1,092.75 | 243.22 | 243.22 |
| Internal – rework | leaves inspection, returns to dissolving | 50.00 | 1.00 |

The liquor holds 1,011.29 + 49.00 = 1,060.29 kg of dry matter, and so
1,060.29 × 0.20 / 0.80 = 265.07 kg of water.

- Total: in 1,285.98, out 1,285.97, residual **0.01 kg/t** (rounding).
- Water: in 264.08, out 264.08, residual **0.00 kg/t**.

Both close by construction, because vapour and dissolving water are found by
difference. They check the arithmetic, not a plant. Oil and water lost
between dosing and wrapping are taken as zero (**ASSUMED**). The unmixed recipe in
(11) holds 22.2% water. At 25% water in the liquor the vapour rises to 331.58 kg/t,
so the liquor strength is the figure to measure first.

**Sucrose inversion is OPEN** and set to zero in the table. Each mole of sucrose
split takes up one mole of water. So 1% of the sucrose inverted binds
7.22 × 18.015 / 342.30 = 0.38 kg of water per tonne, and the vapour falls by the
same amount. The vendor claims that short vacuum cooking prevents inversion (12).
No measured value was found. Dosing the acid after cooking limits it
(3, "Production method and process parameters"), but
rework carries acid back to the cooker. Test for reducing sugars before and after
cooking, less those of the syrup.

## Energy

| Duty per tonne | Basis | Result |
| --- | --- | ---: |
| Evaporation | 243.22 kg × 2,256.5 kJ/kg | 549 MJ, calculated |
| Heating the liquor | 1,325.37 kg × 2.5 kJ/(kg K) × (140 − 20) K, heat capacity and feed temperature **ASSUMED** | 398 MJ, calculated |
| Steam at 11 bar(a) | (549 + 398) MJ / 2.00 MJ/kg | 473 kg, calculated |
| Cooling the cooked mass | 1,092.75 kg × 2.0 kJ/(kg K) × (140 − 30) K, heat capacity and end temperature **ASSUMED** | 240 MJ, calculated |
| Condensing the vapour | equal to the evaporation duty, less any vapour vented | up to 549 MJ, calculated |
| Electricity for pumps, vacuum, tunnel, wrapping | no line data | **OPEN** |

The latent heats are for pure water from IAPWS-95 (13), at 101.325 kPa and 11 bar(a).
Boiling-point rise, heat of solution and heat losses are left out. The cooling duty is
an upper value, since the vacuum flash cools the mass before the tunnel.

US plant audits (8) give a check on whole-site use. The per-tonne values are calculated
from the listed annual output, electricity and natural gas (1 MMBtu = 1.055 GJ).

| Audit | Principal product | Output, t/year | Electricity, kWh/t | Gas, GJ/t |
| --- | --- | ---: | ---: | ---: |
| CO0170, 1989 | hard candy | 14,515 | 221 | 2.91 |
| MO0061, 1992 | soft and hard candy | 13,608 | 606 | 0.90 |
| TN0277, 1986 | hard and jelly candy, chocolate | 3,175 | 478 | 5.84 |
| WI0126, 1991 | chocolate and hard candy | 6,804 | 871 | 7.72 |
| AM0112, 1991 | hard candies | 816 | 3,189 | 31.58 |

CO0170 is the best match. Its gas is about three times the 0.95 GJ/t of process heat
above. Boiler losses, cleaning and space heating could explain the gap, but the split
is **OPEN**. MO0061 used less gas than our hard-candy duty, so its product mix or heat
source must differ. AM0112 is far from the others, so check its output entry before any use.
The audits are over 30 years old and none describes its process.

## Library links

Checked against `processes/`, `coverage.yaml` and `lci/open/` for this brief.

- [Glucose syrup](729-glucose-syrup-dextrose.md), itself fed by
  [native starch](725-native-starch-extraction.md): 288.94 kg dry substance per tonne.
  At #729's 71% dry substance this is 406.96 kg of syrup, and the dissolving water falls
  by 45.78 kg. That syrup is 95.5% dextrose. Whether it gives a stable glass is **OPEN**.
  A low-conversion syrup may be needed instead.
- Sucrose, 722.35 kg/t: no process entry or brief was found
  ([#1160](https://github.com/ChemE-as-Code/process-library/issues/1160)). The background row
  `sucrose-cane-sugar-footprint` exists in `lci/open/chemicals-feeds-w7.yaml`.
- Citric acid, 10.43 kg/t: background row `citric-acid-fermentation-glucose` in
  `lci/open/chemicals-organics-b3.yaml`. Lemon oil and wrapping film need a supplier.
- `utility-steam-ng-boiler`, saturated steam at 11 bar(a): 0.473 t/t.
- `utility-chiller`, water at 6 °C: 240 MJ/t is 66.8 kWh of cold, or 12.2 kWh of
  electricity at its COP of 5.46. This holds only if chilled water takes the whole duty.
- `demineralised-water-1`: at most 191.84 kg/t. Potable water may do, and the utility
  claims no food-grade quality. Its boiler make-up belongs to the steam entry.
- `utility-wwtp`: wash water in m³/t is **OPEN**. Its reference influent has a COD of
  381 g/m³. Sugar rinses will differ, so compare the load before linking.

No process in the library takes hard candy as a feed.

## Hazards

**Not assessed.** Topics to cover are sugar dust in receipt and handling, burns from the
mass at about 140 °C, steam and vacuum equipment, and food-safety control of rework.

## What is still missing

**Tier 1**

- One line or site that names this route, with saleable output.
- Steam (kg/t), electricity (kWh/t) and the share used by the cooker and the tunnel.
- Wash water and effluent (m³/t) and COD (kg/t), with the destination of the condensate.
- Film (kg/t), rework and discarded candy (kg/t) for hard candy alone.
- A supplier entry for sucrose, lemon oil and film.

**Tier 2**

- Plant recipe, syrup dry substance and dextrose equivalent, and liquor water content.
- Temperature, pressure and residence time through the cooker for sucrose liquor.
- Measured inversion, with and without acid-bearing rework.
- Heat capacity of the liquor and cooked mass, boiling-point rise and tunnel air load.
- Oil retention, moisture specification and shelf life.

## Sources

All were read on 2026-12-29. Only facts are restated here. Patent pages were read as scans.
No encyclopedia text or value was used.

| No. | Source | Part read | Reuse |
| --- | --- | --- | --- |
| 1 | Anders (Hamac-Hansella), [US 3,420,156, Discharge device for a vacuum cooker used to cook a sugar mass](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/3420156), 1969 | Columns 1 and 2 | US patent text, facts only |
| 2 | FAO, [Sugar confectionery](https://www.fao.org/4/x5434e/x5434e0a.htm), chapter 6 of publication X5434E | Principles, Types of sweets, Processing | No open licence found, facts only |
| 3 | Ozel et al., [Hard Candy Production and Quality Parameters: A review](https://pmc.ncbi.nlm.nih.gov/articles/PMC11214042/), Open Research Europe 4, 2024 | Introduction, Production method and process parameters, Moisture content, pH | CC BY 4.0 |
| 4 | Baker Perkins, [Microfilm Cooker](https://www.bakerperkins.com/confectionery/equipment/microfilm-cooker/) | Specifications, Output | Company page, facts only |
| 5 | Baker Perkins, [New flexible small batch confectionery depositor](https://www.bakerperkins.com/confectionery/new-flexible-small-batch-confectionery-depositor/), 2016 | Whole article | Company page, facts only |
| 6 | Miah et al., [Environmental management of confectionery products: life cycle impacts and improvement strategies](https://ora.ox.ac.uk/objects/uuid:6442103b-ae95-4336-a01d-012dbdb56add), Journal of Cleaner Production 177, 732–751, 2018 | Sections 1, 2 and 3.1.1, Table 2 | CC BY 4.0 |
| 7 | Illinois EPA, [operating permit 74010025, Tootsie Roll Industries](https://webapps.illinois.gov/EPA/WebSiteApi/api/PublicNotices/GetAirPermitDocument/8293), issued 2022-06-08 | Page 1, condition 15, Attachment A | State permit, reuse terms not checked, facts only |
| 8 | US Industrial Training and Assessment Centers database, records [CO0170](https://iac.university/assessment/CO0170), [MO0061](https://iac.university/assessment/MO0061), [TN0277](https://iac.university/assessment/TN0277), [WI0126](https://iac.university/assessment/WI0126), [AM0112](https://iac.university/assessment/AM0112) | Plant data, energy cost and usage | Reuse terms not checked, facts only |
| 9 | [Cleaner Production in Confectionery Manufacturing, Cadbury Schweppes](https://p2infohouse.org/ref/04/03324.htm), case prepared 1997 | Whole page, in an [Internet Archive copy](https://web.archive.org/web/20220128062010/https://p2infohouse.org/ref/04/03324.htm) | No open licence found, facts only |
| 10 | [US 5,167,981, Method of continuously producing hard-candy masses](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/5167981) | Columns 1 to 4 | US patent text, facts only |
| 11 | Souiy et al., [The Use of D-Optimal Mixture Design in Optimizing Formulation of a Nutraceutical Hard Candy](https://pmc.ncbi.nlm.nih.gov/articles/PMC10033211/), 2023 | Sections 2.2.3 and 3.4.1 | CC BY 4.0 |
| 12 | Baker Perkins, [Hard candy](https://www.bakerperkins.com/confectionery/products/hard-candy/) | Cooker description and questions on inversion | Company page, facts only |
| 13 | Bell et al., Python package [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2, module `iapws` | Saturated liquid and vapour enthalpies by IAPWS-95. The underlying paper, Wagner and Pruß 2002, was not read here. | MIT |
