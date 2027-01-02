---
stage: design-brief/v1
issue: 1256
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: out-of-taxonomy
family_note: textiles
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: absent
---
# Textile dyeing and finishing: reactive dyeing of cotton knit

[Issue #1256](https://github.com/ChemE-as-Code/process-library/issues/1256) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent #306](https://github.com/ChemE-as-Code/process-library/issues/306)

**Unreviewed discovery brief · P3 · no process ID reserved** · maturity and review *not assessed*

**Recommendation.** Textile dyeing is a family of fibre-specific routes, not one process. Use
**batch exhaust dyeing of cotton single jersey with reactive dyes** as the reference case: dark navy,
3.76 % dye on mass of fabric, liquor ratio 6.7:1, in an overflow dyeing machine, followed by
softener padding, drying and compacting. The functional unit is **1,000 kg of finished, dried fabric
at the mill gate**.

- **Water and effluent (calculated):** 67.7 m³ of water in and 67.1 m³ of effluent out per tonne of
  finished fabric, with 489 kg of salt and about 124 kg of COD in the effluent.
- **How the baths are cooled matters most among the changes tested.** Cooling by overflowing fresh water takes
  35.8 m³/t, more than all bath fills together (31.7 m³/t). Avoiding it gives the lowest water use
  in the [sensitivities](#sensitivities).
- **Why this case:** one patent example at commercial batch size gives the charge, bath volumes,
  temperatures, dyes and salt [2]. Reactive dyes are also the class most used for cotton knit [1, pp. 136–137].
- **Deployment:** batch reactive dyeing of cotton knit is shown at a named mill [6]. The selected
  recipe and machine settings are **unverified** in industrial use.

Numbers in square brackets point to the [source register](#source-register). *Calculated* marks our
own arithmetic, **ASSUMED** our own choice and **OPEN** data we could not source.

## Boundary

| Step | Inside or outside | Note |
|---|---|---|
| Greige fabric (fibre, spinning, knitting) | outside | purchased feed |
| Dye, salt and auxiliary manufacture | outside | purchased feeds |
| Alkaline scour | inside | no bleach, because the shade is dark |
| Dyeing, rinsing, soaping | inside | six baths |
| Squeezing, softener padding, drying, compacting, cutting | inside | the finishing in this case |
| Peroxide bleach | outside the base case | shown as a sensitivity |
| Resin finish, coating, flame retardants, raising | outside | separate chemistry and emissions |
| Printing | outside | issue [#1257](https://github.com/ChemE-as-Code/process-library/issues/1257) |
| Steam boiler, water softening | outside | linked as utilities; boiler fuel is estimated below |
| Effluent treatment | outside | see the [textile dye wastewater brief](958-textile-dye-wastewater.md) |

Effluent below means untreated liquor leaving the dyehouse.

## Fibre-specific routes

Liquor and temperature data are typical ranges from the EU reference document [1]; they are not one plant.

| Fibre | Dye class and method | Dyeing temperature | Main auxiliaries | Dye not fixed |
|---|---|---|---|---|
| **Cotton** and other cellulose | reactive, batch exhaust | 40–80 °C at pH 9.5–11.5 [1, pp. 65–66] | salt, 80–100 g/L for dark shades [1, Table 2.19, p. 88]; alkali; soaping agent | 20–45 %, or above 50–60 %, depending on the data set [1, Table 2.16, p. 84] |
| Cotton | reactive, cold pad-batch | ambient | alkali; no salt in the example [7, Table 3] | 15–20 % (*calculated* from 80–85 % fixation [8, Table 5]) |
| **Polyester** | disperse, batch under pressure | 125–135 °C at pH 4–5 [1, pp. 75–76] | dispersant, acetic acid; reductive clearing for dark shades | 5 % [1, Table 2.16] |
| **Wool** | acid, batch | at the boil [1, Table 2.10, p. 71] | formic acid 1–3 %, sodium sulfate 5–10 % | 5–15 % [1, Table 2.16] |
| **Polyamide** | acid, disperse or metal-complex, batch | near the boil [1, Table 2.11, p. 74] | acid; synthetic tanning agent after-treatment at 70–80 °C [1, p. 75] | 20 % for acid dyes [1, Table 2.16] |

Indigo on cotton warp, raised on the issue, dyes yarn and not fabric. It needs its own case; the
library has a brief on [the dye itself](1042-indigo-dyes.md).

### Water and effluent per tonne of finished fabric

The second column keeps each figure on the basis its source uses. The next three columns hold only
values per tonne of **finished** fabric, converted as follows:

- **Per kg of product:** 1 L/kg equals 1 m³/t. The product of a finishing mill is taken as finished
  fabric (ASSUMED); the sources do not state its moisture.
- **Per kg of greige cotton:** multiplied by 1.048, the greige-to-finished ratio calculated below.
- **Per tonne of ready-for-dyeing fabric:** not converted, so **OPEN**. The source gives no finished
  mass, moisture or losses after dyeing [7, pp. 5–6]. It also reports water and effluent in kg and gives no
  effluent density, so the effluent volume is OPEN too.

| Route | Source figure, on the source's basis | Water, m³/t finished | Effluent, m³/t finished | COD, kg/t finished | Scope and conversion |
|---|---|---|---|---|---|
| Cotton knit, mill average | 90 ± 16 L water/kg product [4, Table 1] | 90 ± 16 | OPEN | OPEN | whole mill; product as finished |
| Cotton knit, one mill's bath sequence | 8 baths at 1:10, 80 L/kg greige [6, p. 7]; COD for the mixed mill, see [effluent load](#effluent-load) | at least 84 (*calculated*) | OPEN | about 139 (*calculated*) | water × 1.048, two overflows not counted; COD per t of mill production, taken as finished (ASSUMED) |
| Cotton knit, dyeing only, 1:7, turquoise | 55,255 kg water and 55,932 kg effluent per t ready-for-dyeing fabric [7, Table 3] | OPEN | OPEN | OPEN | pretreatment, boiler water and softener bath excluded; not converted |
| Cotton knit, cold pad-batch, red | 21,748 kg water and 21,700 kg effluent per t ready-for-dyeing fabric [7, Table 3] | OPEN | OPEN | OPEN | same exclusions; not converted |
| **Cotton knit, reference case** | recipe per 180 kg batch [2] | **67.7** (*calculated*) | **67.1** (*calculated*) | **about 124** (*calculated*) | scour to compacting; balance below |
| Cotton woven, mill average | 134 ± 58 L water/kg product [4, Table 1] | 134 ± 58 | OPEN | OPEN | whole mill; product as finished |
| Synthetic knit, mill average | 61 ± 9 L water/kg product [4, Table 1] | 61 ± 9 | OPEN | OPEN | whole mill; product as finished; the fibre is not split into polyester and polyamide |
| Polyester, one mill's bath sequence | 6 baths at 1:10, 60 L/kg fabric fed [6, p. 9] | about 62 (*calculated*) | OPEN | OPEN | ÷ 0.97 for 3 % scouring loss [6, p. 15]; moisture change and cutting waste neglected (ASSUMED) |
| Wool woven, mill average | 345 ± 262 L water/kg product [4, Table 1] | 345 ± 262 | OPEN | OPEN | whole mill; product as finished |
| Wool finishing, US mills | median 304 (124–879) L effluent/kg product [5, Table V-1, p. 97]; 205 kg COD/t product [5, Table V-19, p. 196] | OPEN | 304 (124–879) | 205 | whole mill; product as finished; data from before 1982 |
| Knit finishing, simple, US mills | median 118 (8–388) L effluent/kg product [5, Table V-1]; 84 kg COD/t product [5, Table V-19] | OPEN | 118 (8–388) | 84 | whole mill, all fibres; product as finished |
| Polyamide | none found for polyamide alone | OPEN | OPEN | OPEN | |

Three reference points, per tonne or kg of textile as each source counts it and not converted to
finished fabric:

- The EU survey reports 0.4–175 m³/t for batch fabric dyeing alone, all fibres [1, pp. 279–280].
- The EU indicative level is 10–150 m³/t for batch dyeing of fabric and 5–15 m³/t for batch scouring
  of cellulosic fabric [10, Table 1.1].
- Across 18 factories in Bangladesh, mean dyehouse water use was 136 L/kg and wastewater 119 L/kg [9].

On these data wool needs the most water. Cotton and synthetic knits differ less than two cotton
methods do: cold pad-batch uses 39 % of the water of the exhaust example in the same source
(*calculated*, 21,748/55,255, both per tonne of ready-for-dyeing fabric), though the two shades differ. Polyester effluent is known only as a
concentration: 2,850 mg/L COD in the dye bath at the Sri Lankan mill, against 1,800 mg/L for cotton
dyeing and 4,365 mg/L for the cotton scour [6, p. 18].

## Reference case

| Item | Value | Source |
|---|---|---|
| Fabric | 180 kg cotton jersey per batch | [2, 13:51–54] |
| Machine | overflow dyeing machine, 1,200 L, 6.7:1 | [2, 13:51–54] |
| Shade | 2.62 % black, 0.74 % yellow, 0.40 % red; 3.76 % in total | [2, 14:4–6] |
| Scour | at the boil for 10 min; cooled indirectly to 80 °C, then by overflow to 40 °C | [2, 13:55–60] |
| Dye bath | starts at 30 °C; 70 g/L NaCl on 1,200 L; 60 °C; 45 min after alkali; overflow to 35 °C | [2, 13:60–64, 14:8–19] |
| Cold rinse | one bath | [2, 14:17–19] |
| Soaping | 1,800 L at 95 °C for 15 min; cooled to 80 °C, then by overflow to 40 °C | [2, 14:20–25] |
| Hot rinse | 70 °C, overflow to 35 °C | [2, 14:26–27] |
| Final rinse | cold; the source keeps this bath for the next scour | [2, 14:28–30] |
| Cycle | about 280 min for dark shades | [2, col. 12] |

The patent is evidence of a recipe at commercial batch size, not of continuing operation. At an
ASSUMED four batches a day and 300 days a year, one machine makes about 206 t/a (*calculated*).

### Assumptions of the balance

| Quantity | Value | Basis |
|---|---|---|
| Volume of cold, hot and final rinse baths | 1,200 L each | ASSUMED; the patent does not print them |
| Fresh water temperature | 20 °C | ASSUMED |
| Overflow cooling | ideally mixed bath, no heat loss | ASSUMED |
| Water kept by the fabric after a drain | 3 L/kg dry fabric | [1, p. 344] |
| Moisture of greige and finished cotton | 7 % of moist mass | natural moisture of cotton [1, Table 4.9]; moist-mass basis ASSUMED |
| Scouring loss | 7 % of dry fabric | [6, p. 15], second-hand there |
| Heat capacity of fabric | 1.4 kJ/(kg K) | [6, p. 15] |
| Dye fixed | 70 % of the dye product | reactive exhaust data, 65–75 % [8, Table 5]; transfer to this navy ASSUMED |
| Moisture after squeezing | 52 % of dry mass | read from a chart [1, Figure 4.6, p. 364] |
| Pick-up after softener padding | 70 % of dry mass | [1, p. 106] |
| Softener solids | 0.6 % of dry fabric | 24 kg product per t [7, Table 3]; 25 % solids ASSUMED |
| Cutting waste | 1 % | ASSUMED |

Dye powders contain only 30–50 % dye [1, Table 2.18, p. 87]. The balance applies fixation to the whole
product, so it overstates dye on the fabric and understates diluent in the effluent.

### Water balance, per tonne of finished fabric

All values are calculated.

| Bath | Fresh fill, m³ | Overflow, m³ | Drained, m³ | Start, °C | Heating, MJ | Salt left on fabric, kg |
|---|---:|---:|---:|---:|---:|---:|
| Scour | 6.91 | 8.01 | 12.28 | 20.0 | 2,443 | 0 |
| Dye | 4.27 | 7.15 | 11.42 | 28.3 | 968 | 68.4 |
| Cold rinse | 4.27 | 0 | 4.27 | 26.2 | 0 | 26.6 |
| Soap | 7.76 | 11.85 | 19.61 | 21.7 | 3,310 | 2.2 |
| Hot rinse | 4.27 | 8.78 | 13.04 | 28.3 | 1,274 | 0.2 |
| Final rinse | 4.27 | 0 | 4.27 | 26.2 | 0 | 0.1 |
| **Sum** | **31.74** | **35.78** | **64.88** | | **7,995** | |

The fabric carries 2.72 m³ from each bath to the next. That liquor replaces fresh fill, so it is not
counted twice.

| Water in, t | | Water out, t | |
|---|---:|---|---:|
| Bath fills | 31.74 | Bath drains and overflow | 64.88 |
| Overflow cooling | 35.78 | Liquor from the squeezer | 2.23 |
| Softener bath | 0.17 | Evaporated in drying | 0.59 |
| Moisture in greige fabric | 0.07 | Moisture in product and cuttings | 0.07 |
| **Total** | **67.76** | **Total** | **67.76** |

Fresh water is 67.7 m³ and effluent 67.1 m³ (drains 64.88 plus squeezer 2.23). Water in purchased
liquid auxiliaries, bath evaporation, machine cleaning and general mill use are left out. The balance
closes **by construction**, because each drain is calculated from what enters. It is not a
measured closure.

Two independent checks:

- The calculated dye-bath start is 28.3 °C; the patent states 30 °C [2, 13:60–64].
- The patent claims 6–7 US gal/lb of cotton [2, 4:33–38], or 50–58 L/kg, which is 52–61 m³/t finished
  (*calculated*). Our result is higher. Ideal mixing, a colder supply or the reused last rinse could
  explain the gap; the source does not settle it.

### Mass balance for fabric and chemicals

Values are per tonne of finished fabric and calculated from the recipe. One batch makes 171.8 kg of
finished fabric, so batch masses are multiplied by 5.822.

| Solids, dry, kg | In | On product | In cuttings | To effluent |
|---|---:|---:|---:|---:|
| Fabric | 974.6 | 897.3 | 9.1 | 68.2 |
| Dye product | 39.4 | 27.3 | 0.3 | 11.8 |
| Softener solids | 5.4 | 5.4 | 0.1 | 0 (ASSUMED) |
| Sodium chloride | 489.0 | < 0.1 | < 0.1 | 489.0 |
| **Sum** | **1,508.4** | **930.0** | **9.4** | **569.0** |

Moist masses: 1,048 kg of greige fabric enters, with 73 kg of moisture. The product is 930 kg of dry
matter and 70 kg of water; cuttings are 10.1 kg moist. Rounding accounts for differences of 0.1 kg.
Closure is again by construction. The salt left in the final squeezed fabric rests on ideal rinsing.

| Auxiliary, all ASSUMED to reach the effluent | kg/t finished | Dose in the source |
|---|---:|---|
| Alkali blend (NaOH 6.9, KOH 8.1, H₃PO₄ 2.8, EDTA 1.4, polyacrylate 2.3 kg active) | 46.2 | 0.9 mL/L in the scour, 4 mL/L in the dye bath [2, 13:55–59, 14:13]; first recipe column [2, 10:3–25]; density 1.35 kg/L ASSUMED |
| Levelling agent | 31.4 | 3 % on fabric [2, 13:67] |
| Soaping agent | 12.6 | 1.2 % on fabric [2, 14:20–24] |
| Detergent product | 8.4 | 1.2 g/L [2, 13:55–59] |
| Lubricant | 7.0 | 1 g/L [2, 13:55–59] |
| Acetic acid | 5.1 | 0.13 g/L on 1,200 L (base volume ASSUMED) and 0.4 g/L on 1,800 L [2, 13:60–64, 14:20–24] |
| Antifoam | 1.4 | 0.2 g/L [2, 13:55–59] |

### Effluent load

| Load | kg/t finished | Basis |
|---|---:|---|
| Fibre material removed in the scour | 80.8 COD | 68.2 kg × 1.185, as cellulose (ASSUMED) |
| Unfixed dye | 11.8 COD | 1.0 kg COD/kg, ASSUMED |
| Polyacrylates | 13.7 COD | 13.5 kg × 1.02, theoretical |
| Detergent, after substitution | 6.5 COD | 2.8 kg active × 2.33, as a C13 alcohol with 7 ethoxylate units (ASSUMED) |
| Acetic acid | 5.4 COD | 5.1 kg × 1.066, theoretical |
| Nitrobenzenesulfonate in the leveller | 3.9 COD | 5.0 kg × 0.78, theoretical, nitrogen to ammonia |
| EDTA | 1.3 COD | 1.4 kg × 0.93, theoretical |
| **COD, sum** | **about 124** | 1.8 g/L in 67.1 m³ |
| Lubricant and antifoam | OPEN | compositions not disclosed |
| **Sodium chloride** | **489** | 7.3 g/L; as chloride 297 kg, 4.4 g/L |
| Colour | OPEN | no absorbance data for the unfixed dyes; US simple-knit mills had a median of 390 APHA units [5, Table V-12, p. 184] |

Three-quarters of the calculated COD rests on two ASSUMED factors, for fibre material and dye. For
comparison, the US medians are 84 kg/t for simple and 122 kg/t for complex knit finishing [5, Table V-19],
and the Sri Lankan mill gives 139 kg/t (*calculated*: 1,760 mg/L × 4,900 m³ ÷ 61.9 t
[6, pp. 4, 14, 18]). These are whole mills with other fibres and recipes, so the agreement is of size only.

The chloride concentration is 3.7 times the 1,200 mg/L discharge limit used in the
[wastewater brief](958-textile-dye-wastewater.md) (*calculated*). Its iron-based treatment does not
remove chloride, so salt needs its own answer.

### Heat and electricity

| Per tonne finished | Value | Basis |
|---|---:|---|
| Bath heating | 7,995 MJ | *calculated*, table above |
| Steam to the baths | 4,791 kg | 6 bar(a), 2,085.8 kJ/kg latent heat [14]; 20 % distribution loss ASSUMED |
| Boiler fuel | 13,334 MJ (LHV) | feed water at 80 °C ASSUMED; 87 % efficiency from [`utility-steam-ng-boiler`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/utility-steam-ng-boiler) |
| Heat for drying | 1,609 MJ | 658 kg water heated from 30 °C (ASSUMED) to 100 °C, 587 kg evaporated, fabric heated by 70 K |
| Dryer fuel | 3,219 MJ | 50 % dryer efficiency ASSUMED |
| **Fuel, sum** | **16.6 GJ, or 4.6 MWh** | |
| Indirect cooling of the baths | 1,289 MJ | cooling-water flow OPEN |
| Electricity | about 520 kWh | ASSUMED transfer: 0.29 kWh/kg, the middle of 0.26–0.32 for a 1:8 machine [1, Table 4.73, p. 671], plus 233 kWh/t for finishing [7, Table 3], per t of ready-for-dyeing fabric and used here without conversion |

Comparison with step figures:

- **Dyeing and wash-off:** without the scour, bath heating is 5,552 MJ/t, or 2.7 kg steam per kg before
  losses. The EU document gives 2–3 kg/kg at 1:8 and 1.5–2.5 kg/kg at 1:6 [1, Table 4.73].
- **Drying:** 3,219 MJ is 0.89 MWh/t, inside the EU indicative range of 0.5–4.4 MWh/t for thermal
  treatment [10, Table 1.2].
- **Whole mill:** cotton-knit mills averaged 11.3 ± 6 kg steam per kg and 1.58 ± 1.3 kWh/kg
  [4, Tables 3 and 4]. Our lower values cover fewer steps and no space heating or idle load.

## Sensitivities

Each row reruns the whole balance with one change; all other inputs stay the same.

| Change | Water, m³/t | Effluent, m³/t | Bath heating, MJ/t | Salt, kg/t |
|---|---:|---:|---:|---:|
| **Base case** | **67.7** | **67.1** | **7,995** | **489** |
| Cooling only by heat exchanger, no overflow | 31.9 | 31.3 | 7,995 | 489 |
| Last rinse reused for the next scour, uncooled at 26.2 °C | 63.4 | 62.8 | 7,884 | 489 |
| Liquor ratio 5:1 | 47.7 | 47.1 | 5,903 | 367 |
| Liquor ratio 8:1 | 83.7 | 83.1 | 9,662 | 587 |
| Liquor ratio 10:1 | 107.6 | 107.0 | 12,156 | 734 |
| One more 70 °C rinse with overflow | 80.7 | 80.1 | 9,332 | 489 |
| Peroxide bleach in the scour plus an 80 °C rinse | 82.1 | 81.5 | 9,638 | 489 |
| Fresh water at 10 °C | 58.7 | 58.1 | 9,058 | 489 |
| Fresh water at 30 °C | 89.2 | 88.6 | 6,933 | 489 |
| Fabric keeps 2 L/kg after a drain | 72.2 | 71.6 | 8,187 | 489 |
| Fabric keeps 4 L/kg after a drain | 63.2 | 62.6 | 7,789 | 489 |
| Fixation 60 % | 68.0 | 67.4 | 8,029 | 491 |
| Fixation 80 % | 67.4 | 66.8 | 7,962 | 487 |

What they mean:

- **No overflow:** halves the water but raises heat removed by exchangers from 1,289 to 6,150 MJ/t. It
  also gives less rinsing: whether fastness still holds is OPEN. That heat could warm fresh water;
  no recovery is credited here.
- **Last rinse reused:** the 4.27 m³/t recovered leaves the rinse at 26.2 °C, not at the 20 °C of fresh water.
  It starts the scour at 23.6 °C and saves 111 MJ/t of bath heating. This ASSUMES no heat loss in the
  holding tank; if the liquor cools to 20 °C there, heating returns to 7,995 MJ/t. The water saving is
  the same either way. The trace of salt and dye carried back is neglected.
- **Warm supply water:** saves steam but needs far more overflow to reach 35–40 °C.
- **More retained liquor:** lowers fresh fill, but carries more salt and unfixed dye into the next bath.
- **Fixation:** barely changes water in this model. Real recipes with more unfixed dye need more rinsing.
- **Bleach:** follows a light-shade example [2, 16:4–46]; its chemicals are not added to the COD.

A second patent gives wash-off volumes of 27.5, 40 and 60 L/kg for a 4 % red on cotton at 1:7.5
[3, 6:58–67, 7:1–48]. Put in place of our wash-off, they give 55.3, 68.4 and 89.4 m³/t of water. Our own
wash-off is 39 L/kg of greige fabric (*calculated*, 41.2 m³/t), close to the middle trial. Water
fastness was grade 4–5, 3–4 and 5 [3, Table 1], so the trial with the least water, which added fresh
liquor at a falling rate, did better than the middle one. How the rinse is run matters as well as its volume.

## Hazards and regulated substances

This section lists what official sources say. It is not a hazard assessment.

| Subject | What the source says | Consequence here |
|---|---|---|
| Nonylphenol ethoxylates | EU rules bar them at 0.1 % or more in textile processing, except with no release to waste water, and limit them to below 0.01 % in washable textile articles [12, entries 46 and 46a] | The detergent in the patent is such a product and also contains toluene [2, 10:3–25]. It must be replaced; an alcohol ethoxylate is ASSUMED, equal performance OPEN |
| Azo dyes | EU rules cover textiles with skin contact whose dyes release listed aromatic amines above 30 mg/kg [12, entry 43] | Dye identity and test data are needed for each dye; OPEN for the three dyes used |
| Sodium hydroxide, acetic acid, hydrogen peroxide | US workplace limits: 2 mg/m³; 10 ppm; 1 ppm [13, Table Z-1] | The last applies only with bleaching |
| Reactive dye powders | hazard classification, including any respiratory sensitisation, OPEN | The UK guidance page we tried was not available |
| Dichromate in dyeing | classified as carcinogenic, mutagenic and toxic to reproduction, and listed in REACH Annex XIV [1, p. 88] | Not used in this case; relevant to wool, where it has served as a mordant |
| Cotton dust | the US cotton dust standard does not apply to handling woven or knitted materials [13, §1910.1043(a)(2)] | Lint fire and dust: not assessed |
| Hot liquor and polyester dyeing under pressure | not assessed | Scour and soap run at 95–100 °C here |

Effluent rules, for scale only; which rule applies depends on the site:

- **EU:** direct discharge of COD at 40–100 mg/L as a daily average (for batch discharge, over the
  release), with up to 150 mg/L under stated conditions [10, Table 1.3]. The calculated raw effluent has 1,800 mg/L.
- **US:** knit fabric finishing, best available technology: COD 30 kg/t as a monthly average and
  60 kg/t as a daily maximum [11, §410.53(a)]. The calculated raw load is about four times the
  monthly figure. Subcategory additions are not assessed.

## Industrial deployment

- **Route, shown at a named mill:** a UNIDO audit describes **Oacianic Knitters (Pvt) Ltd, Ratmalana,
  Sri Lanka** (spelling as in the source). In 1994 it dyed cotton, polyester and blends in
  winches and jets of 150–600 kg at 1:7 to 1:17, with reactive dyes among its stock [6, p. 7 and
  annex D]. Whether it still operates is OPEN.
- **Route, in the EU:** the EU document says reactive dyes are the most used class for cotton knit
  [1, pp. 136–137] and lists Acatel, Barcelos (PT099) and Riopele (PT114) among the plants that
  reported data [1, p. 942]. PT099 dyes, prints and finishes several fibres including cotton
  [1, p. 487]; it is not shown to run this shade or recipe.
- **Selected configuration:** navy at 3.76 %, 6.7:1, six baths with the listed products: **unverified**.
  The only evidence is the patent example.

## Library links

Checked in `processes/`. A link means the product exists there, not that its grade is qualified for dyeing.

| Need | Library entry | Gap |
|---|---|---|
| Softened water | `water-softening-1` | designed for about 10 m³/h |
| Steam | `utility-steam-ng-boiler` | none for the estimate above |
| Effluent treatment | `utility-wwtp`; [textile dye wastewater brief](958-textile-dye-wastewater.md) | neither removes salt |
| Sodium hydroxide, potassium hydroxide | `chlor-alkali-1`, `potassium-hydroxide-1` | the second has no inventory yet |
| Soda ash as the usual alkali | `soda-ash-1` | not used in this recipe |
| Acetic acid | `acetic-acid-1` | none known |
| Peroxide for light shades | `hydrogen-peroxide-1` | sensitivity only |
| Polyacrylate auxiliaries | `polyacrylic-acid-1` | sodium salt and molecular weight must be matched |
| Replacement detergent | `fatty-alcohol-ethoxylates-1` | design documents only, no `process.yaml` |
| Salt | [sodium chloride brief](1157-sodium-chloride.md) | no process |
| Dyes | [azo](863-azo-dyes.md), [disperse](953-disperse-dyes.md), [metal-complex](1084-metal-complex-dyes.md) briefs | no process for the three reactive dyes |
| Softener | [silicone polymers brief](1237-silicone-polymers.md) | softener chemistry OPEN |
| Greige cotton jersey | none | purchased feed without inventory |

[Wool scouring](820-wool-scouring.md) covers the step before wool dyeing and is not repeated here.

## Data needed before a folder starts

1. Metered water for each bath and overflow at one mill dyeing cotton knit, with supply temperature.
2. The missing volumes of the cold, hot and final rinse, and the number of baths for this shade.
3. Measured fixation, colour, salt and COD of each drained bath.
4. Disclosed composition and biodegradation data for every auxiliary, with a nonylphenol-free detergent.
5. Safety data and amine test results for the three dyes.
6. Submetered steam, electricity and dryer fuel; the heat-exchanger duty and its cooling water.
7. Fastness results when overflow cooling is replaced.
8. Measured scouring loss, moisture and cutting waste for the chosen fabric.
9. For polyester, wool and polyamide: single-fibre water, effluent and COD on one stated basis.

**Decision.** Suitable as a proposal for one reactive cotton-knit case. A process folder should wait
for items 1 to 4. Polyester should be the second case, because it uses other dyes, no salt and pressure
equipment.

## Calculation

Python 3.12, standard library only. It prints the bath table, the loads, the heat figures and every
sensitivity above.

```python
from math import exp, log

def run(m=180.0, lr=1200/180, supply=20.0, hold=3.0, soap=1.5, overflow=True, reuse=False,
        extra=0, bleach=False, fix=0.70, trial=None, show=False):
    """One batch of m kg greige jersey. Volumes in L (1 L = 1 kg), heat in MJ, temperatures in degC."""
    dry = m * 0.93 * 0.93                       # 7 % moisture, then 7 % scouring loss
    v, cf = lr * m, dry * 1.4 / 4.19            # machine volume; heat capacity of the fabric as L of water
    # name, machine volume, hot temperature, start and end of cooling by overflow
    baths = [("Scour", v, 100, 80, 40), ("Dye", v, 60, 60, 35), ("Cold rinse", v, 0, 0, 0),
             ("Soap", soap * v, 95, 80, 40), ("Hot rinse", v, 70, 70, 35)]
    if bleach:
        baths.insert(1, ("Rinse after bleach", v, 80, 80, 35))
    baths += [("Extra hot rinse", v, 70, 70, 35)] * extra + [("Final rinse", v, 0, 0, 0)]
    if trial:
        baths = baths[:2]                       # wash-off replaced by a published rinse volume, L/kg
    held, t, salt, rows = 0.07 * m, supply, 0.0, []
    for name, vol, hot, start, end in baths:
        fill = vol - held
        t0 = (fill * supply + (held + cf) * t) / (vol + cf)
        if name == "Dye":
            salt += 0.070 * v
        c = (vol + cf) * 4.19 / 1000
        heat, indirect, q, t = max(0, hot - t0) * c, 0.0, 0.0, t0
        if hot:
            t = end
            if overflow:                        # ideally mixed: fresh water displaces warm liquor
                q, indirect = (vol + cf) * log((start - supply) / (end - supply)), (hot - start) * c
                salt *= exp(-q / vol)
            else:
                indirect = (hot - end) * c
        salt *= hold * dry / vol                # drain and fill, BREF p. 344
        rows.append([name, fill, q, vol - hold * dry + q, t0, heat, indirect, salt])
        held = hold * dry
    if reuse:                                   # free liquor of the last rinse fills the next scour, uncooled
        saved = min(rows[0][1], rows[-1][3])
        rows[0][1] -= saved
        rows[-1][3] -= saved
        warm = saved * (rows[-1][4] - supply)   # L times K above fresh water
        rows[0][4] += warm / (v + cf)
        rows[0][5] -= warm * 4.19 / 1000
    cloth = dry + fix * 0.0376 * m + 0.006 * dry  # dry fibre, fixed dye, softener solids
    k = 1000 / (cloth * 0.99 / 0.93)            # 1 % cutting waste, 7 % moisture; per t finished
    s = lambda i: sum(r[i] for r in rows) * k
    squeezed, pad = (hold * dry - 0.52 * cloth) * k, 0.18 * cloth * k
    evap = (0.70 - 0.07 / 0.93) * cloth * k
    wash = (trial or 0) * m * k
    water, effluent = s(1) + s(2) + pad + wash, s(3) + squeezed + wash
    residual = water + 0.07 * m * k - effluent - evap - 0.07 / 0.93 * cloth * k
    if show:
        for r in rows:
            print(f"{r[0]:12s}", *[f"{x * k / 1000:6.2f}" for x in r[1:4]], f"{r[4]:5.1f}",
                  *[f"{x * k:7.1f}" for x in r[5:]])
        batch = lambda kg: kg * k               # kg per batch to kg per t finished fabric
        loss, unfixed = batch(m * 0.93 * 0.07), batch((1 - fix) * 0.0376 * m)
        det, lev, soaping = batch(0.0012 * v), batch(0.03 * m), batch(0.012 * m)
        alkali = batch((0.9 + 4) / 1000 * v * 1.35)
        acetic = batch((0.13 * v + 0.4 * soap * v) / 1000)
        acrylate = 0.10 * det + 0.20 * lev + 0.80 * 0.40 * soaping + 0.05 * alkali
        cod = dict(fibre=loss * 1.185, dye=unfixed * 1.0, detergent=det * 0.826 * 0.40 * 2.33,
                   acetic=acetic * 1.066, acrylate=acrylate * 1.02,
                   leveller=lev * 0.797 * 0.20 * 0.78, edta=alkali * 0.03 * 0.93)
        print({a: round(b, 1) for a, b in cod.items()}, "COD", round(sum(cod.values()), 1))
        print("detergent %.1f leveller %.1f soaping agent %.1f alkali %.1f acetic %.1f acrylate %.1f"
              % (det, lev, soaping, alkali, acetic, acrylate))
        dry_heat = (0.70 * cloth * k * (419.1 - 125.7) + evap * 2256.5 + cloth * k * 1.4 * 70) / 1000
        steam = s(5) / 2.0858 / 0.8             # kg at 6 bar(a), 20 % losses
        fuel = steam * (2756.1 - 335.0) / 1000 / 0.87
        print("greige %.0f dry fibre %.1f loss %.1f unfixed %.1f evaporated %.0f squeezed %.0f"
              % (batch(m), batch(dry), loss, unfixed, evap, squeezed))
        print("drying %.0f MJ, steam %.0f kg, boiler fuel %.0f MJ, dryer fuel %.0f MJ"
              % (dry_heat, steam, fuel, dry_heat / 0.5))
    return dict(water=water / 1000, effluent=effluent / 1000, bath_heat=s(5), indirect=s(6),
                salt=0.070 * v * k, residual=residual)

cases = {"base": {}, "no overflow": dict(overflow=False), "last rinse reused": dict(reuse=True),
         "ratio 5": dict(lr=5), "ratio 8": dict(lr=8), "ratio 10": dict(lr=10),
         "extra hot rinse": dict(extra=1), "peroxide bleach": dict(bleach=True),
         "supply 10": dict(supply=10), "supply 30": dict(supply=30), "hold 2": dict(hold=2),
         "hold 4": dict(hold=4), "fixation 0.6": dict(fix=0.6), "fixation 0.8": dict(fix=0.8),
         "trial I": dict(trial=27.5), "trial II": dict(trial=40), "trial III": dict(trial=60)}
run(show=True)
for name, change in cases.items():
    print(f"{name:18s}", *[f"{a}={b:.1f}" for a, b in run(**change).items()])
```

The constants 419.1, 125.7, 2,256.5, 2,085.8, 2,756.1 and 335.0 kJ/kg are water properties [14]:
liquid at 100 °C, liquid at 30 °C, latent heat at 100 °C, latent heat at 6 bar(a), steam at 6 bar(a)
and liquid at 80 °C.

## Source register

Read on 30 December 2026. Numbers are restated in our own form; no table, figure or passage is copied.
Patent references are column:line, with an uncertainty of about one line.

| No. | Source | Where used | Read status | Reuse |
|---|---|---|---|---|
| 1 | Roth et al. (2023), *Best Available Techniques Reference Document for the Textiles Industry*, EUR 31392 EN, [doi:10.2760/355887](https://doi.org/10.2760/355887) | Tables 2.8–2.12, 2.16, 2.18, 2.19, 4.9, 4.73; Figure 4.6; pp. 65–88, 106, 136–137, 279–280, 344, 364–366, 487, 667–671, 942 | cited pages read in an archived copy of the official PDF | CC BY 4.0 (PDF p. 2) |
| 2 | Herrera, [US 6,193,764 B1](https://patentimages.storage.googleapis.com/pdfs/US6193764.pdf) (2001) | Example 2, 13:51–14:36; recipes 10:3–25; process times col. 12; Example 7, 16:4–46 | cited columns read | US patent; facts only |
| 3 | Eckrodt et al., [US 5,659,912](https://patentimages.storage.googleapis.com/pdfs/US5659912.pdf) (1997) | 6:58–7:48; Table 1, cols 7–8 | cited columns read | US patent; facts only |
| 4 | Kır et al. (2024), *Environ. Sci. Pollut. Res.* 31, 25312–25328, [doi:10.1007/s11356-024-32768-2](https://doi.org/10.1007/s11356-024-32768-2); 44 facilities in Türkiye | Tables 1–4 | tables read | CC BY 4.0 |
| 5 | US EPA (1982), [*Development Document, Textile Mills*, EPA 440/1-82/022](https://19january2021snapshot.epa.gov/sites/static/files/2016-04/documents/textile-mills_dd_1982.pdf) | Table V-1, p. 97; Table V-12, p. 184; Table V-19, p. 196 | tables checked, V-1 and V-19 as page images | US government work |
| 6 | UNIDO, [waste audit of Oacianic Knitters](https://downloads.unido.org/ot/48/08/4808804/20001-_22018.PDF); audit data 1994–1995 | pp. 4, 7, 9, 14, 15, 18; annex D | cited pages read; its production totals disagree by 3 % and it cannot allocate about half the water | UNIDO fair-use policy, not an open licence; facts only |
| 7 | Murugesh and Selvadass (2013), [*J. Textile and Apparel, Technology and Management* 8(2)](https://jtatm.textiles.ncsu.edu/index.php/JTATM/article/view/3396) | Table 3, p. 6 | table read | copyright of the journal, no open licence; facts only |
| 8 | Jalil et al. (2026), *Discover Chemistry* 3:94, [doi:10.1007/s44371-026-00475-1](https://doi.org/10.1007/s44371-026-00475-1) | Table 5, p. 13 | table read; its water data were not used, because Tables 1 and 9 disagree on chemicals | CC BY 4.0 |
| 9 | Uddin et al. (2023), *PLOS Sustain. Transform.* 2(7), e0000072, [doi:10.1371/journal.pstr.0000072](https://doi.org/10.1371/journal.pstr.0000072) | dyehouse water and wastewater means | results read | CC BY 4.0 |
| 10 | [Commission Implementing Decision (EU) 2022/2508](https://eur-lex.europa.eu/eli/dec_impl/2022/2508/oj/eng) | Tables 1.1, 1.2 and 1.3 | read in the INERIS copy of the Official Journal text | reuse allowed with source under Decision 2011/833/EU |
| 11 | [40 CFR Part 410, Subpart E](https://www.ecfr.gov/current/title-40/chapter-I/subchapter-N/part-410/subpart-E) | §410.53(a) | text of 1 December 2026 read | US government work |
| 12 | [REACH, Annex XVII](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:02006R1907-20231201), consolidated 1 December 2023 | entries 43, 46, 46a | entries read in an archived copy; later amendments not checked | reuse allowed with source under Decision 2011/833/EU |
| 13 | [29 CFR 1910.1000 and 1910.1043](https://www.ecfr.gov/current/title-29/subtitle-B/chapter-XVII/part-1910/subpart-Z) | Table Z-1; §1910.1043(a)(2) | text of 1 December 2026 read | US government work |
| 14 | IAPWS-95 equation of state, run with the open `chemicals` package 1.5.2 | water and steam enthalpies | calculated by us | package under the MIT licence |

**Not reached or set aside (OPEN).** The UK Health and Safety Executive page on textile dyes returned
"not found". Google Patents refused an automated request for WO 97/14840, which was not tried again.
A 2024 life cycle paper (doi:10.1007/s11367-024-02323-9) is not open access and none of its values are used.
