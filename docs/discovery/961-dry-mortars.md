# Dry mortars — bagged class C1 cement tile adhesive

Discovery brief for [#961](https://github.com/ChemE-as-Code/process-library/issues/961), under
[#174](https://github.com/ChemE-as-Code/process-library/issues/174). Priority P3.

**Unreviewed.** No process ID is reserved and maturity is not assessed. Numbers in brackets refer to the
source register. *Calculated* means derived here from the cited inputs, **ASSUMED** means our choice
without a source, and **OPEN** means no usable source was found.

## Summary

- **Product:** a grey or white cement tile adhesive of class C1 under EN 12004, in 25 kg paper bags.
- **Route:** dry and screen sand, store all powders in silos, weigh, mix in batches, bag and palletise. There is
  no chemical reaction in the plant.
- **Scale:** a named tile-adhesive and grout plant states a capacity of 100,000 t/a in its permit [1].
- **Main input:** cement. Its upstream CO₂ is about 268 kg per tonne of mortar, against about 12 kg from the gas
  that dries the sand (*calculated* below).
- **Main gaps:** a commercial recipe, metered electricity and measured losses.

## Product and class

EN 12004 grades cement adhesives by tensile adhesion after four storage conditions. Class C1 needs at least
0.5 N/mm² and class C2 at least 1.0 N/mm². A suffix T marks reduced slip ([2], col. 8, lines 14–23 and Table 1).
The standard itself was not read.

One product on sale is Ceresit CM 11 PLUS, declared as C1T, with its mixing water given per 25 kg [3]. Its recipe
is not public. The balance therefore uses a published recipe from a Dow patent, the comparative mix
without the invention's additive ([2], cols. 9–10, Table 2). That mix gave:

| Test | Result [2] | C1 limit [2] |
| --- | ---: | ---: |
| Adhesion, standard climate | 0.69 N/mm² | 0.5 |
| Adhesion after 20 min open time | 0.75 N/mm² | 0.5 |
| Adhesion after water, heat and frost storage | not reported | 0.5 |
| Slip | 5.40 mm | none for plain C1 |

The recipe meets the two C1 limits that were reported. **It is not shown to be a certified C1 product**, and its slip
is far above the 0.5 mm limit for reduced slip [3], so it is not a C1T product.

### Other classes, not selected

| Class | Why it is a variant |
| --- | --- |
| C2, and S1 or S2 deformable adhesive | Same plant, more polymer. One C1 S2 patent recipe has 11 wt% polymer powder ([4], Example 1, Table 1) |
| Masonry mortar in silos or tankers | No bagging line. Made at the Harlow plant below [5] |
| Machine-applied render | Usually brings hydrated lime and coarser sand. Recipe OPEN |
| Insulation-board adhesive and base coat | More limestone filler, less cement. Used below as the low-cement case [6] |
| Floor screed, grout, repair mortar | Other sand grading, pigments or special cements. Recipes OPEN |
| Gypsum plaster | Different binder, outside this brief |

## Route and demonstrated scale

| Site | What the public record shows | What it does not show |
| --- | --- | --- |
| Saint-Gobain Weber, Telford, UK, permit of 2010 [1] | Tile adhesives, grouts and plasters. Capacity 100,000 t/a, 17 silos, batches up to 2,500 kg mixed for about 180 s, weighed filling of paper sacks, palletiser and hood (pp. 2–3) | Actual output, energy, recipe per product. The equipment list has **no sand dryer**, and sand arrives in silos |
| CPI Mortars, Harlow, UK, permit of 2013 [5] | Undried sand hoppers, a Ventilex fluid-bed sand dryer with bag filter, cement silos, delivery by tanker or mobile silo (p. 4) | Throughput, dryer rating, fuel use. **No bagging** |
| FINOMIX, Chania, Greece, brochure of 2024 [7] | Dry-mortar plant running since 2008, range includes tile adhesives. States a capacity above 1,000 t/d (pp. 23–24) | Company statement only, no operating data |

Each step is therefore shown at industrial scale. The combination of on-site sand drying **and** adhesive bagging
in one plant is **ASSUMED** here. A plant that buys dried sand is an equally proven variant.

*Calculated:* 100,000 t/a in batches of 2,500 kg is 40,000 batches, or 2,000 h/a of mixing time at 180 s each. Filling,
discharge and cleaning time are OPEN, so this is not a plant rate.

**Whole-site check.** The Telford permit lists annual tonnages for 25 raw materials ([1], p. 4). They add up to 97,215 t,
which is 97 % of the stated capacity. This compares an input list with a capacity, so the gap is not a loss.
Grouped by us from the material names:

| Group, *calculated* from [1] | t/a | Share of inputs |
| --- | ---: | ---: |
| Seven named sands | 58,025 | 59.7 % |
| White, ordinary and rapid-hardening Portland cement | 16,300 | 16.8 % |
| Fordacal 200 and Trucal 10, ASSUMED to be calcium carbonate fillers | 15,932 | 16.4 % |
| Lime | 2,725 | 2.8 % |
| All others | 4,233 | 4.4 % |

The site makes many products, so its average cement share is lower than the 35 % of the adhesive recipe.

## Boundary and functional unit

- **Functional unit:** 1 t (1,000 kg net) of dry mortar in 40 paper bags of 25 kg, on pallets at the factory gate.
- **Purchased inputs:** cement, damp washed sand, limestone filler, hydrated lime, polymer powder, cellulose
  ether, fibres, bags, pallets, film, gas and electricity.
- **Inside:** sand reception, drying, cooling and screening, silos and their filters, weighing, mixing, bagging,
  palletising, dust collection and return of clean spillage.
- **Outside:** production of all purchased inputs, delivery to the site, water added on site, tiling, curing and disposal.
- **Changeover:** a batch plant. Cleaning mixes and returned bags are part of the loss line.

The steps in order: damp sand → fluid-bed dryer → cooler → screen → sand silo → weigh hoppers (with cement
and additives) → mixer → holding hopper → bagging → pallet hood.

## Screening balance per tonne

### Recipe

Mass fractions from [2], cols. 9–10, Table 2, comparative mix. The recipe is on the materials as weighed.

| Component | wt% | kg per 1,000 kg mixed |
| --- | ---: | ---: |
| Portland cement CEM I 52.5 R | 35.00 | 350.0 |
| Quartz sand, two grades (31.05 + 31.10) | 62.15 | 621.5 |
| Redispersible polymer powder | 2.00 | 20.0 |
| Cellulose ether (sold as a methylcellulose) | 0.45 | 4.5 |
| Cellulose fibres | 0.40 | 4.0 |
| Limestone filler | 0 | 0 |
| Hydrated lime | 0 | 0 |
| **Sum** | **100.00** | **1,000.0** |

Limestone filler and hydrated lime stay in the boundary because other recipes use them. An example is the
insulation-board formulation in [6] (table running from col. 4 to col. 5). Its parts by weight add up to 200, which gives
12.2 % cement, 34.15 % calcium carbonate, 48.85 % sand and 0.5 % calcium hydroxide (*calculated*).

### Assumptions

| Quantity | Value | Basis |
| --- | --- | --- |
| Moisture of damp sand | 6 wt% | "about 6 %" for quarried sand ([8], para. 3.8) and drained industrial sand ([9], p. 11.19.1-3). Wet basis is **ASSUMED** |
| Moisture of dried sand | 0.2 wt% | **ASSUMED**, inside the "less than 0.5 %" of [9], p. 11.19.1-3 |
| Oversize removed after drying | 1 % of dried sand | **ASSUMED** |
| Cleaning mixes, broken and rejected bags | 0.5 % of mix | **ASSUMED**, sent to waste |
| Dust leaving the dryer filter | 0.0053 kg per t dried | [9], Table 11.19.1-1, fabric filter |

### Mass balance

All figures *calculated* from the recipe and the assumptions above.

| Stream | kg per t bagged |
| --- | ---: |
| In: cement | 351.76 |
| In: damp sand (629.67 dry solids + 40.19 water) | 669.87 |
| In: polymer powder | 20.10 |
| In: cellulose ether | 4.52 |
| In: cellulose fibres | 4.02 |
| **Total in** | **1,050.27** |
| Out: bagged mortar, net, with 1.24 kg water from the sand | 1,000.00 |
| Out: water evaporated from sand | 38.93 |
| Out: sand oversize | 6.31 |
| Out: cleaning mixes and rejected bags | 5.03 |
| Out: dust from the dryer stack | 0.003 |
| **Total out** | **1,050.27** |

Steps: mix made = 1,000 / 0.995 = 1,005.03 kg. Sand weighed = 0.6215 × 1,005.03 = 624.62 kg. Sand leaving the
dryer = 624.62 / 0.99 = 630.93 kg. Damp sand = (630.93 × 0.998 + 0.003) / 0.94 = 669.87 kg.

**Closure residual: 0.00 kg, by construction**, because the feeds are set from the outputs. It checks the arithmetic and
is not evidence of plant performance. Dust from silo vents, mixer and packers is **OPEN**. Dust caught by the filters
is ASSUMED to return to the process, as the Telford plant does with bagging spillage where it can ([1], p. 3).

### Sand drying heat

| Step | MJ per t bagged |
| --- | ---: |
| Heat dry sand, 629.67 kg, from 15 to 105 °C | 45.6 |
| Heat and evaporate 38.93 kg water from 15 °C to vapour at 105 °C | 102.1 |
| Heat the water left in the sand | 0.5 |
| **Useful heat** | **148.2** |
| **Fuel at 70 % useful heat, net heating value** | **212** |

- The 15 °C feed is **ASSUMED**. The 105 °C outlet and the heat capacity equation of silica are those used in [10], section 2
  (mean *calculated* value 0.81 kJ/(kg·K)).
- Water enthalpies at 101.325 kPa are from IAPWS-95 [11]: 63.1 kJ/kg at 15 °C and 2,685.9 kJ/kg for vapour at 105 °C.
- **The 70 % is an ASSUMED round value checked against a real dryer.** An industrial fluid-bed dryer in Brazil uses 13 m³ of gas per tonne of
  dry sand at 8–10 % moisture and 27 t/h ([10], section 2.3). Its gas composition gives 35.35 MJ/m³ net at 20 °C and 1 atm
  (*calculated* from [10], Eq. 7, and [11]), so 13 m³ is 460 MJ. The same heat steps from 25 °C need 290 to 352 MJ,
  which is **63 to 77 %** of the fuel. One measured day at 11 m³/t and 8–9 % moisture gives 74 to 82 % ([10], section 3.4).
- Gas use is 212 / 35.35 = **6.0 m³ per tonne bagged**. Its CO₂ is **11.9 kg**, at 1.988 kg/m³ (*calculated* from the same composition).
- **Cross-check:** this is 18.9 kg CO₂ per tonne of sand dried. The US factor is 14 kg/t ([9], Table 11.19.1-1). Our
  figure is 35 % higher. The factor states no moisture, so the difference is unexplained.
- UK guidance gives a typical fluid-bed exhaust of about 48 °C ([8], para. 3.9), well below the 105 °C used here. A cooler outlet would lower the heat need.
- The same guidance says rotary dryers use about 40 % more energy than fluid beds ([8], para. 3.10). That would give about 296 MJ.

| Sand moisture, wt% wet | Water evaporated, kg | Fuel, MJ | CO₂, kg |
| ---: | ---: | ---: | ---: |
| 3 | 18.2 | 134 | 7.5 |
| 6, reference | 38.9 | 212 | 11.9 |
| 10 | 68.7 | 323 | 18.2 |

The 70 % is held constant in this table (**ASSUMED**).

### Electricity, packaging and other flows

| Item | Per t bagged | Status |
| --- | ---: | --- |
| Mixing, conveying and bagging | 3 kWh | **ASSUMED**, the same as the library's `mortar-cement` activity |
| Dryer drives and fans | 1.2 kWh | **ASSUMED**, the 20 kW per 10.1 t/h dried in `quartz-sand-1`, applied to 0.631 t |
| Measured plant electricity | – | **OPEN** |
| Paper bags | 40 bags, about 4 kg | **ASSUMED** at 0.1 kg per bag |
| Pallets, film and pallet returns | – | **OPEN** |
| Compressed air for filters and silo discharge | – | **OPEN** |
| Process water | 0 | **ASSUMED**, dry cleaning. Mixing water is added on site |

### Which input dominates: cement or sand drying?

**Cement dominates.** The library's clinker carries about 0.53 kg process CO₂ and 0.29 kg fuel CO₂ per kg [12], and its
`cement-cem-i` activity holds 0.93 kg clinker per kg [12].

| *Calculated* per t bagged | Cement | Sand drying | Ratio |
| --- | ---: | ---: | ---: |
| CO₂, reference recipe, kg | 351.76 × 0.93 × 0.82 = 268 | 11.9 | 23 |
| Fuel heat, reference recipe, MJ | 327.1 × 3.119 = 1,020 | 212 | 4.8 |
| CO₂, reference recipe, sand at 10 % moisture, kg | 268 | 18.2 | 15 |
| CO₂, low-cement recipe of [6], kg | 94 | 9.4 | 10 |

The cement figures count the clinker kiln only, not grinding power or transport. They use the library's CEM I 42.5 as a
stand-in for CEM I 52.5 R. **The rank of the polymer powder and cellulose ether is OPEN.** They are only 2.45 % of the mass,
but no matching production data were found for the powder. Inside the plant gate, sand drying is the largest energy use:
212 MJ of gas against about 15 MJ of electricity (4.2 kWh, **ASSUMED**).

## Library overlap

| Entry | Relation |
| --- | --- |
| `cement-1` | Design proposal for CEM I grinding. The natural cement supplier once built. Its strength class must be matched to 52.5 R |
| `cement-clinker-1` | One step further upstream. Reaches this product only through cement and must not be added again |
| `quartz-sand-1` | Washes, **dries** and screens silica sand to 1 % moisture. If it supplies the sand, remove the first drying step or this plant's, not count both. Its grading (nominal 0.1–1 mm, ASSUMED there) must be checked |
| `hydrated-lime-1` | Supplier for renders and lime mortars. Zero in the reference recipe |
| `lime-1` | Upstream of `hydrated-lime-1`. No direct use here |
| `mortar-cement` in `lci/open/cement-concrete.yaml` | Masonry mortar with 0.16 kg cement and 0.14 kg water per kg. It leaves out additives, bags and sand drying. A tile adhesive is a different product and should not replace it |
| [Concrete brief](928-concrete.md) | Wet, ready-mixed, with coarse stone and delivered by truck. Only weighing and mixing are similar |
| [Methylcellulose brief](720-methylcellulose-ethers.md) and `methyl-cellulose-chloromethane` | Possible cellulose ether supply. The substitution type of the adhesive grade must be checked |
| `ethylene-vinyl-acetate`, `vinyl-acetate-1`, `polyvinyl-alcohol-1` | Related polymers only. **No entry makes a spray-dried redispersible powder** |

## Dust and safety

**Not assessed.** Quartz sand brings respirable crystalline silica, and cement is strongly alkaline when wet. The Telford permit asks
for new silo filters designed for less than 10 mg/m³ ([1], p. 6). Workplace exposure, chromium in cement, dust explosion risk of the organic powders
and dryer firing safety are OPEN.

## Open points

1. A producer's recipe for a certified C1 adhesive, with all four adhesion results.
2. Metered electricity, split between drying, mixing and bagging.
3. Metered gas together with sand moisture and outlet temperature for a mortar plant's own dryer.
4. Actual annual output, changeovers, rejected bags and overfill. The 0.5 % loss has no source.
5. Dust from silo vents and packers, in kg per tonne.
6. A production route and energy data for redispersible polymer powder.
7. Whether adhesive plants usually dry sand themselves or buy it dry.

## Priority recommendation

**Keep P3.** The route is commercial and simple, but the plant only blends purchased materials, and most of the CO₂ counted here sits in
cement, which the library already covers. A process folder would add mainly sand drying and packing. A better first step
is an open screening activity for tile adhesive built from existing inputs, once the polymer powder has data. Raise the priority
only if a producer shares a recipe and metered energy.

## Source register

Read on 2026-12-29 unless marked. Patents and permits are used for facts, restated in our own form. The per-tonne balance uses no
number from sources without a stated open licence, except for the recipe, which comes from a US patent.

1. Borough of Telford & Wrekin, [permit 08/00092/PPCB, Saint-Gobain Weber Ltd (Telford)](https://www.telford.gov.uk/media/s30ph5mx/0800092ppcb____weber_permit_final.pdf), 25 March 2010, pp. 2–6. No reuse licence stated. Used for scale and the site check only.
2. Fengler, L. and Kiesewetter, R., [US 8,604,104 B2](https://patents.google.com/patent/US8604104B2/en), Cellulose ether composition for dry mortar formulations, Dow Global Technologies, 10 December 2013. Recipe in col. 9, lines 28–42, and Table 2, cols. 9–10. Table 1 prints the slip limit with a reversed sign, so the 0.5 mm limit is taken from [3].
3. Henkel, [Ceresit CM 11 PLUS technical data sheet](https://datasheets.tdx.henkel.com/CERESIT-CM-11-PLUS-en_GL.pdf), April 2026, pp. 1–3, for class and pack basis. Slip limit of 0.5 mm from the [CM 11 sheet](https://datasheets.tdx.henkel.com/CERESIT-CM-11-en_GL.pdf), technical data. All rights reserved. No recipe data in either.
4. [US 12,577,161 B2](https://patents.google.com/patent/US12577161B2/en), Dry mortar, in particular cementitious tile adhesive, Example 1, Table 1.
5. Harlow Council, [permit EPR 3/18 CPI, CPI Mortars Limited](https://www.harlow.gov.uk/sites/default/files/documents/CPI%20Mortars%20current%20permit.pdf), 26 February 2013, p. 4. No reuse licence stated. Used for equipment only.
6. Jodlbauer, F., Asen, F. and Kugel, M., [US 6,660,079 B2](https://patents.google.com/patent/US6660079B2/en), Dry mortars with improved processing properties, Wacker Polymer Systems and Brillux, 9 December 2003, test formulation from col. 4 to col. 5, line 5.
7. [FINOMIX dry mortars, company brochure](https://www.finomix.gr/wp-content/uploads/2024/03/Finobeton2024_EN.pdf#page=23), 2024, pp. 23–24. Linked in the issue. All rights reserved. Used for the scale statement only.
8. Defra, [Process Guidance Note 3/18(12), Statutory guidance for mineral drying and cooling](https://assets.publishing.service.gov.uk/media/5a749f4640f0b616bcb17fcd/mineral-drying-and-cooling-process-guidance-note-3-18_12_.pdf), September 2012, paras. 3.8–3.10. Open Government Licence.
9. US EPA, [AP-42, section 11.19.1, Sand and Gravel Processing](https://www.epa.gov/sites/default/files/2020-10/documents/c11s19-1.pdf), November 1995. US government work. The dryer factors are rated C to E in the table, so they are weak evidence.
10. Machado, M. V. S., de Carvalho Jr., J. A., Ávila, I., Nascimento, A. and de Carvalho, F. S., The Substitution of Natural Gas with Biomethane in an Industrial Fluidized Bed Sand Drying Process, Energies 18 (2025) 1364, [doi:10.3390/en18061364](https://doi.org/10.3390/en18061364). CC BY 4.0.
11. Bell, C. and contributors, [`chemicals` 1.5.2](https://github.com/CalebBell/chemicals), MIT licence. `iapws95_properties` for water (IAPWS R6-95, not read here), `Hfg` for gas-phase heats of formation (methods `ATCT_G`, and `CRC` for the 0.05 % pentane; underlying tables not read here).
12. This repository: `processes/cement-clinker-1/process.yaml` (CO₂) and its `DESIGN.md` (3,119 MJ/t kiln heat), `lci/open/cement-concrete.yaml` (`cement-cem-i`, `mortar-cement`), `processes/quartz-sand-1/DESIGN.md`, D-003, and `processes/cement-1/README.md`.

**Set aside, no values used:** environmental product declarations for dry mortars from Henkel. They rest on ecoinvent data and carry no open licence. Equipment
sellers' energy figures were also left out, because they disagree with each other and give no basis. The
[Ullmann article on dry mortars](https://doi.org/10.1002/14356007) named in the issue was not read.
