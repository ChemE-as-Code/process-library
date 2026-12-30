# Felt manufacture: pressed wool felt

[Issue #981](https://github.com/ChemE-as-Code/process-library/issues/981) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · priority P3

**Proposed brief, unreviewed.** Calculation maturity is not assessed and no process ID is reserved.

**Recommendation: model undyed pressed wool felt, made from scoured wool by carding, steam hardening, fulling, rinsing
and drying.** The reference grade is US federal class 16R1, 6.35 mm (1/4 inch) thick. One tonne of felt takes about
**1.10 t of scoured wool** and **213 m³ of water**. Drying needs about 2.1 GJ of heat before losses.

**The rinse decides the result.** Mills differ widely in water use, and warming the median rinse flow by only 10 °C
takes 8.9 GJ, more than four times the drying heat. The water data date from around 1980, and most fibre losses are
assumed, so current mill data are the main gap.

Numbers in brackets refer to the [source register](#source-register), with printed page numbers. **ASSUMED** marks our
own choices, *calculated* marks our arithmetic, and **OPEN** marks what we could not source. Tonnes are metric.

## Product

| Item | Reference case | Basis |
| --- | --- | --- |
| Grade | Class 16R1 mechanical-roll felt, listed as SAE F-1 | [1, Table I, p. 7] |
| Fibre | At least 95% wool, any wool grade | [1, Table I, p. 7, and 3.3.1, p. 4] |
| Thickness | 1/4 inch nominal, 5.99–6.71 mm allowed | [1, Table I, p. 7], converted |
| Mass per area | 3.80–4.20 lb/yd², or 2,061–2,278 g/m² | [1, Table I, p. 7], converted. Weighed on conditioned samples [1, 4.5.1.1, p. 34] |
| Density | 0.34 g/cm³ | *Calculated*: 2,170 g/m² / 6.35 mm |
| Colour | White, so no dyeing | [1, Table I, p. 7] |
| Solubles | At most 3.0% in total | [1, Table I, p. 7] |
| Form | Trimmed roll, 60 or 72 inches wide | [1, Table I, p. 7, and 3.4.1, p. 20] |
| Uses | Oil wicks, washers, polishing blocks, vibration pads | [1, Table XI, p. 39] |
| **Functional unit** | **1,000 kg of saleable felt at 12% moisture, wet basis** (880 kg dry, about 461 m²) | Moisture **ASSUMED**, as in the [wool scouring brief](820-wool-scouring.md) |

**Why this product.** The wet route is what separates felt from other nonwovens, it has open water and effluent data, and
its feed is the product of an existing brief. **The variant is needle-punched polyester filter felt**, which is dry and
closer to the nonwovens in [#1198](https://github.com/ChemE-as-Code/process-library/issues/1198). Its mass per area,
yield and power are **OPEN**.

## Routes and demonstrated scale

| Route | Demonstrated scale | Decision |
| --- | --- | --- |
| **Pressing and fulling of wool** | US shipments of pressed wool felt in 1982: 31.6 million lb, or **14,300 t**. Of this, 8,000 t was industrial felt of 1/8 inch or more, from six companies [2, Table 6a-1, p. 22F-21] | **Reference** |
| Needle punching | US shipments of wool and man-made fibre needle felt in 1982: 74.7 million lb, or **33,900 t**, without carpet and rug felts [2, Table 6a-1, p. 22F-21] | Variant. The larger route by mass, but no wet step |
| Both combined | US class 12N5 is a needled felt with at least 45% wool and 45% polyester [1, Table IV, p. 19]. Scale **OPEN** | Not selected |
| Hydroentangling | **OPEN** | Not selected, belongs with #1198 |

**Mill size.** Of 20 US felt mills surveyed in 1977–80, 15 gave their output: 13 made less than 9 t/d, one made 9–13 t/d
and one 45–68 t/d [3, Table III-6, p. 26].

**Still made today.** Textil Olius in Spain describes the same steps and processes more than 800 t/a of wool [4].
HEY-SIGN, named in the issue, sells wool felt from its own factory in Germany [5]. It gives no process data.

**The 1982 total is not all wool.** Felt goods mills used only 11.3 million lb of wool, animal fibre and wool waste
that year [2, Table 7, p. 22F-26], against 31.6 million lb of pressed wool felt shipped by all producers. Other fibres or
rags probably fill much of the gap. The split is **OPEN**.

## Boundary and process chain

**In:** scoured wool, carding oil, detergent, soda, water, steam and electricity.
**Out:** trimmed felt rolls, card waste, effluent and humid dryer exhaust.
**Outside:** sheep farming, wool scouring, dyeing, cut parts, impregnation and sewage treatment.

| Step | What happens | Reference value |
| --- | --- | --- |
| Opening and blending | Wool and returned trim are opened, mixed and oiled | Oil at 5% of the fibre, the level given for woollen spinning [6, p. 35]. Use for felt **ASSUMED** |
| Carding | Fibres are combed into a thin web | 6% of the fibre is lost. Given for blending, carding and spinning of wool yarn [7, p. 3]; use for felt **ASSUMED** |
| Lapping | Web is layered to the target weight | No loss (**ASSUMED**) |
| Hardening | Steam and heavy vibrating plates start the felting | Condensate is the only waste [3, p. 96]. Steam use **OPEN** |
| Fulling | Moisture, chemicals and mechanical action shrink and lock the felt | Surfactant 11.5 g/kg and soda 2.5 g/kg, midpoints of 3–20 and 0–5 [6, Table 20, p. 558]. Midpoints **ASSUMED** |
| Rinsing | Removes oil, detergent and loose fibre | 212.7 l per kg of product, median of 11 mills [3, Table V-1, p. 97] |
| Centrifuging | Removes free water | 1.0 kg of water per kg of dry fibre, reported for loose wool [6, p. 116]. Use for felt **ASSUMED** |
| Drying | Hot air, to 12% moisture | See [Energy](#energy) |
| Trimming | Edges are cut and returned to opening | 5% of the dried felt, all returned (**ASSUMED**) |

Fulling and rinsing together wash out 2.5% of the dry fibre (**ASSUMED**). This gives 24 kg/t, the same as the solids
load found from the median concentration below.

**Acid fulling is a variant.** Detergents, alkalis and acids are all used, and some mills must neutralise the acid
afterwards [3, p. 96]. For woollen fabric, both acid and alkaline fulling were becoming less common by 2003, because
newer agents work at neutral pH [6, p. 52]. Acid and neutraliser doses for felt are **OPEN**.

## Material balance

All values are *calculated* per 1,000 kg of saleable felt.

### Dry fibre

1. Dried felt before trimming: 880 / 0.95 = **926.3 kg**, so trim is 46.3 kg.
2. Fibre into fulling: 926.3 / 0.975 = **950.1 kg**, so 23.8 kg goes to the effluent.
3. Fibre into opening: 950.1 / 0.94 = **1,010.7 kg**, so card waste is 60.6 kg.
4. Fresh wool: 1,010.7 − 46.3 = **964.4 kg dry**, or 964.4 / 0.88 = **1,095.9 kg at 12% moisture**.

Check: 880.0 + 60.6 + 23.8 = 964.4 kg.

### Water

| Item | kg | Arithmetic |
| --- | ---: | --- |
| Moisture in the wool | 131.5 | 1,095.9 − 964.4 |
| Fresh water | 213,496.8 | By difference |
| **In** | **213,628.3** | |
| Moisture in the felt | 120.0 | 12% of 1,000 |
| Moisture in the card waste | 8.3 | 60.6 × 0.12 / 0.88 |
| Evaporated in the dryer | 800.0 | 926.3 × (1.0 − 0.12 / 0.88) |
| Effluent water | 212,700.0 | 212.7 l/kg at 1 kg/l |
| **Out** | **213,628.3** | |

EPA treats discharge as equal to water use [3, p. 96], so the source supports about 213 m³, not the digits after it.
Hardening steam is not counted.

### Whole process

| kg per t of felt | In | Felt | Card waste | Effluent | Dryer exhaust |
| --- | ---: | ---: | ---: | ---: | ---: |
| Dry fibre | 964.4 | 880.0 | 60.6 | 23.8 | – |
| Carding oil | 50.5 | – | 3.0 | 47.5 | – |
| Surfactant | 10.9 | – | – | 10.9 | – |
| Soda | 2.4 | – | – | 2.4 | – |
| Water | 213,628.3 | 120.0 | 8.3 | 212,700.0 | 800.0 |
| **Total** | **214,656.5** | **1,000.0** | **71.9** | **212,784.6** | **800.0** |

The internal trim return is 46.3 kg dry, or 52.6 kg moist. Oil is 5% of 1,010.7 kg, and 6% of it leaves with the card
waste. The rest is taken to wash out fully (**ASSUMED**); in reality some stays in the felt. Surfactant and soda are
dosed on 950.1 kg.

**The balance closes by construction**, because fresh wool and fresh water are found by difference. The effluent check
below is the independent test.

### Effluent check

| Load, kg per t of felt | Our balance | EPA median, untreated |
| --- | ---: | ---: |
| COD from oil | 137 | – |
| COD from surfactant | 25 | – |
| **COD, oil and surfactant** | **162** | **186** [3, Table V-13, p. 185] |
| BOD₅ | **OPEN** | 70 [3, Table V-13, p. 185] |
| Suspended solids | 24 | 24, 64 or 301, see below |

The COD factors are 2.89 kg/kg for oleic acid (25.5 × 32.0 / 282.5) and 2.30 kg/kg for a C12 alcohol ethoxylate with
seven ethoxy units (35.5 × 32.0 / 494.7). Both identities are **ASSUMED**.

**COD agrees to within 24 kg (13%), and washed-out fibre could explain that gap.** This is a plausibility check only. The
median covers mills with other fibres and with dyeing, and it hinges on the assumed oil dose.

**EPA's solids figures disagree.** The median concentration of 115 mg/l [3, Table V-12, p. 184] gives 24 kg/t at the
median flow (*calculated*). The median load is 64.1 kg/t [3, Table V-13, p. 185]. A later table gives 301.4 kg/t
[3, Table VIII-3, p. 390], for which we found no explanation. A loss of 301 kg/t would not fit our wool demand.

### Sensitivity

| Change from the reference (each **ASSUMED** unless cited) | Scoured wool, kg per t of felt |
| --- | ---: |
| **Reference** | **1,096** |
| Card waste 3% | 1,060 |
| Card waste 10%, as reported for recycled wool [8, p. 6] | 1,147 |
| Fulling and rinsing loss 0% | 1,067 |
| Fulling and rinsing loss 5% | 1,126 |
| Trim 10%, all returned | 1,101 |
| Trim 5%, none returned | 1,149 |

**Water is far less certain than wool.** The survey runs from 33.4 to 930.7 l/kg [3, Table V-1, p. 97]. The top value
matches a sampled mill that also weaves papermaker's felt [3, Table V-5, p. 112, and Table V-16, p. 193], so it is not a
pressed-felt figure.

## Energy

### Drying heat

| Item | Reference | Drier felt from the centrifuge |
| --- | ---: | ---: |
| Water in the felt, kg per kg dry | 1.0 | 0.4, reported for wool yarn hanks [6, p. 116] |
| Water evaporated, kg | 800.0 | 244.2 |
| Evaporation at 2,256.5 kJ/kg, GJ | 1.81 | 0.55 |
| Warming that water from 20 to 100 °C at 335.1 kJ/kg, GJ | 0.27 | 0.08 |
| **Heat before losses, GJ** | **2.07** | **0.63** |
| Heat if air heating takes 60% of the total, GJ | 4.51 | 1.38 |

- **Property values:** IAPWS-95 at 101.325 kPa, where water boils at 99.97 °C [9]. A real dryer evaporates below 100 °C,
  so the split is a simplification (**ASSUMED**).
- **Left out:** warming the fibre and the water that stays in it, and the extra heat to release bound water from wool.
- **Last row:** air heating can reach 60% of dryer energy when airflow is not monitored [6, p. 373]. We take evaporation
  as the other 40% (**ASSUMED**), so 1.81 / 0.4 = 4.51 GJ.
- **Temperature:** wool yarn is dried below 120 °C to avoid yellowing [6, p. 117].

### Rinse heat

Rinse temperature is **OPEN**. Each 10 °C of warming takes 212,700 kg × 41.8 kJ/kg = **8.9 GJ**, using [9] from 20 to
30 °C. At the lowest surveyed water use it takes 1.4 GJ. A model must therefore source the temperature and any heat
recovery before it reports an energy result.

### Electricity

Machine electricity for carding, hardening, fulling and centrifuging is **OPEN**. One old industry average gives the
order of magnitude: US felt goods mills bought 79.8 million kWh in 1982 [2, Table 3d, p. 22F-15]. Divided by the
48,200 t of pressed and needled felt in the route table, this is about **1.7 MWh/t** (*calculated*).

Do not use it as a process value. It mixes both routes. It leaves out hair and jute felts and the mills' own power, both
withheld in the source. The electricity covers felt goods mills only, while the shipments cover all producers.

## Library interfaces

This brief changes none of these files.

| Interface | Use |
| --- | --- |
| [Wool scouring brief](820-wool-scouring.md) | Supplies the feed at the same 12% moisture. At its 1,426 kg of greasy wool per tonne, 1 t of felt needs about 1,560 kg of greasy wool (*calculated*) |
| `lci/open/coverage/candidates.yaml`, `wool-greasy` | Uncovered. Farming is likely to dominate the footprint (**ASSUMED**), so a felt result needs it first |
| `polyester-fibre` in `lci/open/fibres-textiles.yaml` | Feed for the needle-punched variant |
| `soda-ash-1`, `fatty-alcohol-ethoxylates-1` | Possible suppliers of soda and surfactant |
| `lci/open/wastewater-treatment.yaml` | Built on municipal sewage. Scale to the COD load, not the volume |

Felt is the only product. Card waste is treated as waste here; if it is sold, [system model §2](../system-model.md#2-multi-functionality)
applies.

## Hazards and emissions

- **Fibre dust and fire.** Opening, carding and trimming release dust and fly, which can burn, and the carding oil adds
  fuel. Dust load and ignition data are **OPEN**. The US limit for otherwise unregulated dust is 15 mg/m³ total and
  5 mg/m³ respirable [10].
- **Noise.** The US limit is 90 dBA over eight hours [11]. Levels at cards, hardening plates and fulling mills are
  **OPEN**.
- **Machinery and hot surfaces.** Card rollers and fulling machines have nip points, and hardening uses live steam.
- **Chemicals.** The acid variant adds corrosive liquids and a neutralising step.
- **Effluent.** US rules for direct discharge from existing felt mills allow a 30-day average of 128.4 kg of COD, 17.6 kg
  of BOD₅ and 27.7 kg of solids per tonne [12]. The median untreated COD of 186 kg/t would need at least a 31% cut
  (*calculated*). Pesticide residues in the wool, covered in the scouring brief, may also reach the rinse water.
- **Air.** The dryer releases water vapour and possibly oil mist. Amounts are **OPEN**.
- **Heat-setting fumes** concern the polyester variant only. Amounts are **OPEN**.

## Open points

1. Water use, rinse temperature and heat recovery at a present-day pressed-felt mill.
2. Weighed fibre losses in carding, fulling and trimming, and what happens to the waste.
3. Carding oil type and dose for felt, and how much stays in the product.
4. Fulling chemistry for this hard grade: detergent, soda or acid, with doses.
5. Moisture after centrifuging a 6 mm felt, which sets the drying heat.
6. Hardening steam and electricity per machine.
7. Mass per area, yield and power for the polyester variant.

**Priority: keep P3.** The route is commercial, but tonnages are small and the wool feed has no farm dataset yet. Start a
process folder only once points 1 and 2 have mill data.

## Source register

Read on 29 December 2026. Only facts were taken, restated in our own words. No text, table or figure is copied.

| No. | Source | Used for | Reuse |
| --- | --- | --- | --- |
| 1 | US General Services Administration, [Federal Specification C-F-206G, Felt Sheet: Cloth, Felt, Wool, Pressed](https://everyspec.com/FED_SPECS/C/C-F-206G_13594/), 27 June 1989 | Grades, uses | US government work, marked for unlimited public release. A later revision exists and was not read |
| 2 | US Census Bureau, [1982 Census of Manufactures, Miscellaneous Textile Goods](https://archive.org/details/1982censusofma8222unse) | Route scale, wool use, electricity | US government work |
| 3 | US EPA, [Development Document for the Textile Mills category, EPA 440/1-82/022](https://19january2021snapshot.epa.gov/sites/static/files/2016-04/documents/textile-mills_dd_1982.pdf), 1982 | Process, mill size, water, effluent | US government publication |
| 4 | Textil Olius, [Wool felt manufacturing process](https://textilolius.com/manufacturing-process/) | Present-day route and scale | Company copyright, facts only |
| 5 | BWF Group, [HEY-SIGN felt manufacture](https://bwf-group.com/en/profiles/company/news/detail/hey-sign-felt-manufacture/), 2 October 2025 | Product is sold | Company copyright, facts only |
| 6 | European Commission, [Reference Document on BAT for the Textiles Industry](https://web.archive.org/web/2022/https://eippcb.jrc.ec.europa.eu/sites/default/files/2019-11/txt_bref_0703.pdf), July 2003, archived copy | Oil, fulling recipe, dewatering, drying | Commission document, reuse with acknowledgement under Decision 2011/833/EU. Superseded; the newer edition was not read |
| 7 | US NIST, [BEES: Generic Wool Carpet](https://ws680.nist.gov/bees/ProductListFiles/Generic%20Wool%20Carpet.pdf). It cites New Zealand wool research, not read | Card loss | US government work |
| 8 | Glasper et al., [Beyond a second life: Mechanical recyclability of woven fabrics containing recycled wool](https://doi.org/10.1016/j.susmat.2025.e01410), *Sustainable Materials and Technologies*, 2025. Read as the [repository copy](https://eprints.whiterose.ac.uk/id/eprint/226109/), PDF page number. It cites a personal communication from a mill | Card loss, high case | CC BY 4.0 |
| 9 | C. Bell and contributors, [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2, functions `iapws95_Tsat` and `iapws95_properties`. The IAPWS-95 formulation was not read | Water enthalpies | MIT |
| 10 | [29 CFR 1910.1000](https://www.ecfr.gov/current/title-29/section-1910.1000), Table Z-1 | Dust limit | US regulation |
| 11 | [29 CFR 1910.95](https://www.ecfr.gov/current/title-29/section-1910.95), Table G-16 | Noise limit | US regulation |
| 12 | [40 CFR 410.92](https://www.ecfr.gov/current/title-40/section-410.92), Felted Fabric Processing | Effluent limits | US regulation |

**Not used:** [Felts, Ullmann's Encyclopedia](https://doi.org/10.1002/14356007.a10_297) was not read and is a discovery
pointer only.
