# Automotive catalytic converter: coated three-way catalyst monolith

**Reference case proposed for [#857](https://github.com/ChemE-as-Code/process-library/issues/857)**: 1 m³
(substrate volume) of accepted palladium–rhodium three-way catalyst on a cordierite honeycomb, sold
uncanned to the converter assembler. Parent trackers:
[#306](https://github.com/ChemE-as-Code/process-library/issues/306) (process development) and
[#174](https://github.com/ChemE-as-Code/process-library/issues/174) (future-process catalogue).

This is an unreviewed brief. **No process ID is selected or reserved.** **Calculation maturity and review
are not assessed.** Numbers such as (1) point to the [sources](#sources). A value without a source is
**ASSUMED**, *calculated* here, or **OPEN**.

**Main results, per m³ of accepted coated monolith:**

- **193 kg of washcoat on 506 kg of cordierite**, carrying **2.12 kg of precious metal** (1.91 kg Pd,
  0.21 kg Rh). A 2.2 L car set then holds 4.7 g, close to the 5 g per average US gasoline car in (4).
- **About 300 kg of water is evaporated**, more than the washcoat laid down. Drying needs more useful heat
  (0.88 GJ) than the two calcinations (0.50 GJ).
- **Fuel is about 3.0 GJ (835 kWh)** at ASSUMED efficiencies, with a range of 2.1–4.7 GJ. No open metered
  value was found.
- **Exhaust treatment may rival the ovens.** One permitted plant has a 2.2 MW reheater on the exhaust
  treatment of each of two lines (3). Its duty is not in the 3.0 GJ.

## Product and scope

"Automobile exhaust control" covers a product (the converter) and an operation (treating exhaust on the
vehicle). This brief takes the product. On-vehicle SCR shares its chemistry with stationary DeNOx
([#1554](https://github.com/ChemE-as-Code/process-library/issues/1554)) and is left there.

| Grade | Why it was or was not chosen |
| --- | --- |
| **Three-way catalyst, Pd–Rh, two layers** | **Reference.** (1) gives a full recipe, both slurry solids contents, the loading and both calcinations |
| Diesel oxidation catalyst | Same plant steps with other metals and oxides. Variant |
| Coated SCR catalyst | Same coating steps, zeolite washcoat, no precious metal. Variant |
| Extruded SCR catalyst | The honeycomb is itself the catalyst (7), so there is no coating step. Separate process |

**Inside:** precious-metal nitrate impregnation of the oxide powders, slurry mixing and wet milling, coating
and blow-off, drying, calcination, repetition for the second layer, inspection.

**Outside:** cordierite or metal-foil substrate manufacture, precious-metal refining and nitrate making,
canning, vehicle assembly, use, and recycling of slurry waste, rejects and spent converters.

**Why canning is excluded.** (2, pp. 25, 32–33) describes three separate manufacturers: substrate, coating,
then steel housing. The housing weighed 3.87 kg against 1.1 kg for the bare substrate, so including it
would hide the coating step in any per-kilogram result.

## Routes and demonstrated scale

| Route | Evidence | Scale found |
| --- | --- | --- |
| **Metal fixed on the powder, then coated** | (1), col. 14: nitrate solution mixed into the oxides, slurry applied, calcined, repeated | **Reference.** Laboratory example. No open source ties a plant tonnage to this order of steps |
| Oxides coated first, then impregnated | (5), cols. 6–8: coat, calcine, soak in Pd–Rh–Nd nitrate, calcine, soak in barium acetate, calcine | Patent examples only. Three calcinations for one catalyst layer, against one per layer in (1) |
| Extruded catalyst body | (7): sold by a named producer beside its coated type | Commercial; capacity **OPEN** |

Coated autocatalysts as a class are made at very large scale, by routes the sources do not disclose:

- BASF's Huntsville, Alabama site, opened in 1974, reported its 400 millionth converter in 2017 (6).
- Johnson Matthey announced a Shanghai plant for some 600,000 car and 1 million motorcycle catalysts a year (8).
  This is an announced capacity from 2000.
- Johnson Matthey's plant at Wayne, Pennsylvania holds a state permit issued in December 2024 (3). It lists
  powder handling, washcoat blending, two-stage dosing stations, dryers and calcining ovens. The operator must
  record the nitrate content of each coating (pp. 50–51). That fits nitrate in the slurry but does not
  prove the order of steps.

Demand: catalytic converters took about 92% of world rhodium and 83% of primary palladium in 2021 (9).

## Overlap with the library

| Entry | Relation |
| --- | --- |
| `alumina-1` | Smelter-grade oxide. **Not** a direct feed |
| `activated-alumina-1` | Closest library alumina, but it makes desiccant balls. Washcoat γ-alumina needs its own purity, particle size and thermal stability. **Proxy only** |
| [Technical ceramics](782-technical-ceramics.md) (#782) | Covers insulating sleeves. The cordierite honeycomb would be a new product |
| [Synthetic zeolites](759-synthetic-zeolites.md) (#759) | Feed family for the SCR variant. The detergent zeolite A chosen there is not suitable |
| [Spent hydroprocessing catalyst](1495-spent-hydroprocessing-catalyst-reclamation.md) (#1495) | Recovers Mo, V, Ni and Co from another catalyst. No shared route |
| Platinum group metals (#1141) | Would supply Pd and Rh and take back slurry waste, rejects and spent converters |
| `nox-n2o-abatement-1` | Design brief for nitric acid tail gas. A **user** of catalyst; its SCR chemistry also applies to the oven exhaust here |
| `demineralised-water-1`, `ammonium-hydroxide-1` | Feeds: slurry water, and reagent for the oven-exhaust SCR |

`coverage.yaml` has no entry for this product. Ceria–zirconia, lanthania, the zirconia binder and both nitrate
solutions have no matching library process.

## Proposed basis

| Quantity | Value | Basis |
| --- | --- | --- |
| Functional unit | 1 m³ of accepted coated monolith, by outer substrate volume | Choice |
| Substrate density | 1,114.04 g / 2.2 L = **506 kg/m³** | Weight (2, p. 70), volume (2, p. 25); one sample |
| Total washcoat | 3.16 g/in³ × 61.024 = **192.8 g/L** | (1), col. 14. Taken to include the metals (ASSUMED) |
| Precious metal | 60 g/ft³ ÷ 28.317 = **2.119 g/L** | (1), col. 14 |
| Slurry solids | About 41 wt% (layer 1), 37 wt% (layer 2) | (1), col. 14 |
| Calcination | 530 °C for 2 h, then 430 °C for 2 h | (1), col. 14 |
| Slurry not recovered | 2% of slurry made up | **ASSUMED** |
| Coated parts rejected | 1% of parts coated, after the last calcination | **ASSUMED** |
| Car set | 2.2 L | (2), p. 25 |
| Capacity | 600,000 car sets/a × 2.2 L = **1,320 m³/a** | Count from (8), size from (2). Combining them is **ASSUMED** |
| Operating time | 6,000 h/a, hence 0.22 m³/h or 100 sets/h | **ASSUMED** |
| Site | Generic, none chosen | **ASSUMED** |

### Splitting the washcoat between the layers

(1) gives the total loading and the two batch recipes, but not the loading of each layer. The metal content
fixes it. The batches sum to 1,500.1 g with 25.2 g Pd, and 2,000.0 g with 5.3 g Rh. With *x* and *y* the layer
loadings in g/L:

```text
x + y                                      = 192.83
(25.2 / 1500.1) x + (5.3 / 2000.0) y       = 2.119
x = 113.64 g/L (1.86 g/in³)    y = 79.20 g/L (1.30 g/in³)
Pd = 0.016799 x 113.64 = 1.909 g/L (54.1 g/ft³)
Rh = 0.002650 x  79.20 = 0.210 g/L ( 5.9 g/ft³)      Pd:Rh = 9.1:1
```

**Check on the loading:** 2.119 g/L × 2.2 L = **4.66 g per car set**. (4, p. 1) gives about 5 g for the average
US gasoline car.

## Mass balance per m³ accepted

Slurry water is *x* × 59/41 + *y* × 63/37 = 163.5 + 134.8 = **298.4 kg** on the accepted parts. Everything
charged as slurry is divided by 0.98 × 0.99, and the substrate by 0.99.

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Cordierite substrate | 511.50 | **Accepted coated monolith** | **699.22** |
| γ-Alumina (layer 1) | 94.29 | Rejected coated parts | 7.06 |
| Lanthania-stabilised γ-alumina (layer 2) | 21.75 | Slurry waste, solids and nitrates | 4.03 |
| Ceria–zirconia, 30% ceria (layer 2) | 55.93 | Slurry waste, water | 6.15 |
| Lanthania | 12.57 | Water vapour from the dryers | 301.39 |
| Nickel oxide | 5.79 | Nitrogen oxides, as NO₂ | 1.95 |
| Zirconia binder, both layers (2.51 + 3.73) | 6.24 | Oxygen from the nitrates | 0.68 |
| Pd(NO₃)₂, anhydrous (1.968 kg Pd) | 4.26 | | |
| Rh(NO₃)₃, anhydrous (0.216 kg Rh) | 0.61 | | |
| Water, including that in the nitrate solutions | 307.54 | | |
| **Total** | **1,020.48** | **Total** | **1,020.48** |

- **Precious metal:** 2.184 kg in = 2.119 kg in product + 0.065 kg (3.0%) in waste and rejects, all sent to
  reclaim. At 1,320 m³/a that is 2.9 t/a of metal bought, before any credit.
- **Nitrate decomposition** is written to the metal: Pd(NO₃)₂ → Pd + 2 NO₂ + O₂ and
  2 Rh(NO₃)₃ → 2 Rh + 6 NO₂ + 3 O₂. The patent states loadings as metal. The calcined catalyst holds
  oxides, which would keep about 0.3 kg of that oxygen (PdO, Rh₂O₃).
- **The NO₂ figure is a floor.** Free nitric acid in the solutions and any additive charged as a nitrate would
  add to it. All other solids are taken as dry oxides (ASSUMED).
- Cleaning water, dust to filters, additives and packing are **OPEN**.

## Heat

All parts coated are heated, so the accepted-basis masses are divided by 0.99. **ASSUMED:** feed at 25 °C, heat capacity of the
parts 1.0 kJ/(kg·K), drying at 100 °C, parts cooled to 25 °C between layers but not between dryer and oven. Water
takes 2.257 + 4.186 × 0.075 = 2.571 MJ/kg.

| Step | Calculation | Useful heat, MJ |
| --- | --- | ---: |
| Evaporation, both layers | 301.39 kg × 2.571 | 775 |
| Warming parts to 100 °C, twice | (626.3 + 706.3) kg × 75 K × 1.0 / 1000 | 100 |
| **Drying** | | **875** |
| Calcination 1, 100 → 530 °C | 626.3 kg × 430 K × 1.0 / 1000 | 269 |
| Calcination 2, 100 → 430 °C | 706.3 kg × 330 K × 1.0 / 1000 | 233 |
| **Calcination** | | **502** |

**Fuel input**, with **ASSUMED** efficiencies of 50% (drying) and 40% (calcination, covering exhaust air, walls and
the 2 h holds):

```text
drying        875 / 0.50 = 1750 MJ
calcination   502 / 0.40 = 1256 MJ
total                      3006 MJ/m³ = 835 kWh/m³ = 83 Nm³ natural gas (36 MJ/Nm³ LHV, ASSUMED)
per car set   3006 x 0.0022 = 6.6 MJ
```

Efficiencies of 70/60% give 2.1 GJ and 40/20% give 4.7 GJ. If the ovens are electric, as on line 15 in (3, p. 58),
calcination becomes 1,256 / 3.6 = **349 kWh of electricity** at the same efficiency, and drying 486 kWh. Milling,
mixing, vacuum, fans and air knives are **OPEN**. The one open life-cycle study found leaves out the
energy of applying the washcoat and metals (2, p. 15), so it cannot fill the gap.

## Emissions and plant-scale check

At 0.22 m³/h the model gives 111 kg/h of slurry, 184 kW of oven and dryer fuel, and 0.43 kg/h of NO₂ before
treatment. The Wayne permit (3) gives a sense of proportion, not a match:

| Permit item | Value | Page |
| --- | --- | --- |
| Washcoat blending tanks, listed throughput | 2,000 lb/h (907 kg/h); wet or dry not stated | 59 |
| Line 14 equipment | 2 dryers and 12 calcining ovens | 53 |
| NOx after treatment, per line | At most 13.4 lb/h (6.1 kg/h) and 11.0 short tons/a | 49, 54 |
| Line 14 treatment train | NOx scrubber on oven gas, then oxidation bed and ammonia SCR, then ammonia scrubber | 49, 53 |
| SCR reheater burner, per line | 7.5 MMBtu/h rated = 2.2 MW | 53, 57 |
| Line 15 flow to the SCR | At most 35,000 scfm, daily average | 58 |

The permitted NOx is well above the floor calculated here. Line size, free acid and other nitrates could each
explain that; the permit does not say. The reheater rating is a maximum, not a duty, but it is large enough that
**an entry without exhaust treatment could miss a major fuel use**.

**Hazards to assess:** nickel oxide and precious-metal dusts, acidic oxidising nitrate solutions, NOx, and ammonia
slip. Nickel oxide is in the patent recipe, where (5) uses it to suppress hydrogen sulfide.
Whether current grades still contain it is **OPEN**.

## Open questions

1. **A plant that runs this recipe.** Without a named plant, an entry could not claim representative loadings,
   yields, energy or the prevalence of this route.
2. **Metered gas and electricity** per litre or per part, including the exhaust-treatment reheater.
3. **Slurry recovery and reject rate.** Both are assumed. They set the precious-metal losses, so they matter most
   for cost and footprint.
4. **Current recipe.** The patent was filed in 2006. Current loadings, zoning and nickel content are needed.
5. **Nitrate solutions:** metal strength and free acid, which set NOx and the treatment duty.
6. **Substrate:** cell density, wall thickness and a supplier-independent density. One weighed sample is used.
7. **Precious-metal data** for Pd and Rh, primary and recycled, that may be published. They are likely to
   dominate the footprint; this is not calculated here.
8. **Acceptance test:** coating mass tolerance, adhesion and light-off specification.

**A Tier 1 entry** needs items 3 to 5 sourced or plainly assumed, a block flow diagram with both coating passes, and
an agreed treatment boundary. **A Tier 2 entry** also needs items 2, 6 and 7, measured drying and oven air flows, and a flowsheet with
the exhaust treatment closed.

## Sources

Accessed 2026-12-29. Only facts are used, restated in our own form; no text, table or figure is reproduced.

| No. | Source | Used for | Reuse |
| ---: | --- | --- | --- |
| 1 | BASF, [US 7,749,472 B2](https://patents.google.com/patent/US7749472B2/en), filed 2006. Example 7, Sample 7-1, col. 14, read from the [page scan](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/7749472) | Recipe, solids, loadings, calcination | US patent; facts only |
| 2 | S. Belcastro, [Life Cycle Analysis of a Ceramic Three-Way Catalytic Converter](https://vtechworks.lib.vt.edu/items/7c8f18be-6ae9-42fd-a67b-4e0d9a3d2082), MS thesis, Virginia Tech, 2012. Printed pp. 15, 25, 32–33, 70 | Substrate weight and volume, three-manufacturer chain, housing weight. Its database-derived inventory is **not** used | Copyright; facts only |
| 3 | Pennsylvania DEP, [State Only Operating Permit 15-00027](https://files.dep.state.pa.us/Air/AirQuality/AQPortalFiles/Permits/PermitDocuments/1480697%5B15-00027%5D_Issued_v1.pdf), Johnson Matthey, Wayne, issued 17 December 2024. Pages as cited | Equipment, exhaust treatment, limits | Public record; facts only |
| 4 | US DOE, [Program Record 16006](https://www.hydrogen.energy.gov/docs/hydrogenprogramlibraries/pdfs/16006_pgm_light_duty_vehicles.pdf), 2016, p. 1 | Precious metal per car | US government work |
| 5 | Johnson Matthey, [US 6,022,825 A](https://patents.google.com/patent/US6022825A/en), Comparative Example 1 and Example 1, cols. 6–8, read from the [page scan](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/6022825) | Coat-then-impregnate route, role of nickel oxide | US patent; facts only |
| 6 | BASF, [news release P-US-17-086](https://www.basf.com/us/en/media/news-releases/2017/08/P-US-17-086), 24 August 2017 | Scale only | Copyright; facts only |
| 7 | Johnson Matthey, [Selective catalytic reduction](https://matthey.com/products-and-services/mobile-emissions-control/diesel-applications/selective-catalytic-reduction) product page | That coated and extruded types are both sold | Copyright; facts only |
| 8 | DieselNet, [Johnson Matthey to build catalyst facility in China](https://dieselnet.com/news/2000/02jm2.php), 21 February 2000 | Announced capacity | Copyright; facts only |
| 9 | USGS, [Minerals Yearbook 2021, Platinum-Group Metals](https://pubs.usgs.gov/myb/vol1/2021/myb1-2021-platinum-group.pdf), p. 57.1, citing Cowley (2022) | Share of demand | US government work; facts only |

The [Ullmann article](https://doi.org/10.1002/14356007.a03_189.pub3) named in #857 is a scope pointer only. It was not
accessed, and no value from it is used.
