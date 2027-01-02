---
stage: design-brief/v1
issue: 1184
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: out-of-taxonomy
family_note: metal finishing
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: present
---
# Ceramic-metal systems: porcelain-enamelled steel sheet

[Issue #1184](https://github.com/ChemE-as-Code/process-library/issues/1184) ·
[Coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[Parent tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306) · P3.

**Unreviewed discovery brief.** No process ID is reserved. Calculation maturity: *not assessed*.

**ASSUMED** marks our own choices, *calculated* marks our arithmetic, and **OPEN** marks what we could not source.
Numbers in brackets point to the source register.

## Summary

- **Selection:** steel sheet with one white, titania-opacified enamel coat on each side, fired once ("direct-on white"), including the smelting of its frit.
- **Functional unit:** 1 t of accepted enamelled sheet: 0.8 mm steel with 130 µm of enamel per side. That is 145 m² of sheet, or 291 m² of coated surface (*calculated*).
- **Why this product:** open sources give the frit batch, iron loss, nickel deposit, coating thickness and firing temperature for the same route.
- **Main result** (*calculated*): 1 t needs about 941 kg of steel, 119 kg of raw frit batch, 16 kg of sulfuric acid and 3.2 GJ of furnace fuel.
- **No carbonate CO₂ from this frit:** the selected batch contains no carbonate. A ground-coat batch with soda ash releases 38 kg CO₂ per tonne of frit.
- **Acid use depends on the iron limit of the pickling bath.** Keeping the bath at 2 g/L iron by discarding it would take about 270 kg of acid instead of 16 kg.
- **Deployment:** the route is described by a steel producer [1]. A current plant running it, with its output, was not found: **unverified**.
- **Main gaps:** wet overspray, reject rate, fluoride lost in smelting, and metered energy of an enamelling line.

## Routes

The encyclopedia chapter is a survey of unrelated ways to join or combine ceramics and metals. Its route list is taken from the notes in the issue; the chapter itself was not read.

| Branch | Decision |
| --- | --- |
| **Porcelain enamel on steel sheet** | **Selected.** Weighable factory product, clear chemical boundary, public data on pretreatment and wastewater |
| Cermets | Left in the [cermets brief, #962](962-cermets.md), which covers Ti(C,N) inserts from powder to sintered part |
| Cemented carbides | Left in the [cemented carbides brief, #1609](1609-cemented-carbides.md). Powder milling, spray drying, pressing and sintering are described in these two briefs and not repeated here |
| Metal matrix composites | Left in the [metal matrix composites brief, #1083](1083-metal-matrix-composites.md) |
| Metallised and brazed ceramic parts, glass-to-metal seals | Not selected. Piece goods in many shapes; no open plant balance was looked for |
| CVD, sputtered and sprayed coatings | Not selected. A reusable operation, not one product |

Four enamelling routes for cold-rolled sheet were compared, all from [1]:

| Route | Pretreatment | Coats and firings | Decision |
| --- | --- | --- | --- |
| **Direct-on white** | Degrease, strong pickle, nickel | One coat, one firing; 130 µm [1, pp. 22 and 24] | **First model.** Has the largest chemical section |
| Two-coat, one-fire | Degrease only | Ground coat of at most 30 µm plus 100 µm cover coat, one firing [1, p. 24] | **Main variant.** Same result with simpler pretreatment [1, p. 23] |
| Conventional | Degrease; light pickle if the ground coat has no adhesion oxides | About 100 µm ground coat, then about 130 µm cover coat, two firings [1, p. 24] | Not selected: two firings |
| Ground coat only | As conventional | One coat, one firing, dark colours only [1, p. 22] | Not selected; used for oven cavities and similar parts |

The producer itself calls the direct-on surface preparation complex, costly and not very environmentally friendly, and the route needs decarburised steel [1, p. 23]. **The first model is therefore the best documented case, not necessarily the most common or the cleanest one.** The variant removes the acid and nickel lines, but its ground coat needs cobalt or nickel oxide [1, p. 24].

## Product

| Item | Selection | Basis |
| --- | --- | --- |
| Substrate | Cold-rolled low-carbon steel for enamelling, EN 10209, decarburised | [1, pp. 23 and 48]. EN 10209 itself was not read |
| Steel thickness | 0.8 mm, 7,850 kg/m³ | **ASSUMED** |
| Enamel | White, titania-opacified, one coat | [1, p. 22]; frit batch from [2, Table 3.49, p. 160] |
| Enamel thickness | 130 µm per side after firing | [1, p. 24]; applying it to **both** sides is **ASSUMED** |
| Enamel density | 2,500 kg/m³, pores included | **ASSUMED** |
| Coating weight | 325 g/m² per side, 9.5% of the product | *Calculated* |

**Checks on the coating weight**

- A maker of enamelled baths states 7% enamel in the finished product [3, p. 7]. Ours is higher because the sheet is thin: at 1.5 mm steel it falls to 5.3% (*calculated*).
- The US agency estimated 57 million lb of frit a year for 153 million m² of coated area [4, pp. 41 and 67]. That is 169 g/m² per coat (*calculated*), about half of our 334 g/m² of frit. The US figure mixes base metals and counts each coat separately, and here one coat replaces two. It is not a check on this product.

**Scale.** The average US steel enameller coated 1.40 million m² a year [4, p. 41]. With two coated sides this is about 4,800 t/a of our sheet (*calculated*). The figure dates from 1982. Enamel frits are only about 5% of EU frit production [2, p. 37], which was 1.25 million t in 2005 [2, p. 36], so roughly 60,000 t/a (*calculated*).

## Boundary

| | Inside | Outside |
| --- | --- | --- |
| **Frit section** | Weighing, mixing, smelting, quenching, off-gas filter and fluoride scrubbing | Mining and manufacture of quartz, borax, titania, nitrate, fluorosilicates and phosphate |
| **Enamelling section** | Degreasing, pickling, nickel deposition, rinses, neutralisation, slip milling, spraying, overspray recovery, drying, firing, inspection | Steelmaking, rolling, decarburising, cutting and forming of the sheet |
| **Waste section** | Precipitation of iron and nickel, sludge dewatering | Final disposal; remelting of rejects |

**Purchased:** formed or flat steel blanks, frit raw materials, clay, sulfuric acid, nickel sulfate, degreaser, lime, natural gas and power.
**Leaves as waste:** rejected sheet, filter dust, frit fines, enamel sludge, metal hydroxide sludge and treated wastewater. **There is no co-product.** Rejected sheet goes to scrap without credit.

In practice the frit is usually bought. In the US survey most enamellers purchased their coating materials and milled them on site [4, p. 34]. The frit section can therefore be cut off cleanly: its product is 100 kg of frit per tonne of sheet.

## Process steps

| Step | Conditions | Source |
| --- | --- | --- |
| 1. Smelt frit | Gas-fired furnace, 1,100–1,300 °C, about 1 h | [1, pp. 6–7] |
| 2. Quench | Water-cooled rolls and a cooler, or a water quench | [1, p. 6] |
| 3. Mill slip | Ball mill with clay, electrolyte and water. 1,000 frit : 60 clay : 10 borax : 425 water by mass | Recipe from a laboratory **ground** coat [5, Table II, p. 8]; use for this white coat is **ASSUMED** |
| 4. Degrease | Alkaline, 45–50 g/L, 60–90 °C, 15 min by immersion | [1, p. 12] |
| 5. Pickle | 7% H₂SO₄, 70–75 °C, 10–15 min. **Iron loss 25 g/m² per side** | [1, pp. 13 and 22] |
| 6. Acid rinse | pH 2.5–3.2, then 3.5–4 | [1, p. 14] |
| 7. Nickel | 12–15 g/L NiSO₄, pH 2.8, 70 °C, 7 min. **1–2 g/m² nickel per side** | [1, p. 14] |
| 8. Neutralise and dry | pH 10.5–11.5, 70 °C, 7 min | [1, p. 14] |
| 9. Spray and dry | Wet electrostatic spraying; dry at 70–120 °C | [1, pp. 15–16] |
| 10. Fire | About 830 °C in an oxidising atmosphere | [1, pp. 16 and 25] |

One page gives a wider iron loss of 25–50 g/m² per side for this route [1, p. 14]. We use 25, which is given as the optimum on p. 22.

## Frit batch and smelter losses

The glass BREF gives one indicative enamel frit batch [2, Table 3.49, p. 160]. Its high titania content matches a white opaque enamel. The match to a direct-on coat is our reading.

| Raw material | % of batch | Leaves as gas | Loss, % of batch (*calculated*) |
| --- | ---: | --- | ---: |
| Quartz | 42 | – | 0 |
| Borax, taken as decahydrate (**ASSUMED**) | 19.1 | Water | 9.02 |
| Titanium dioxide | 18.9 | – | 0 |
| Sodium nitrate | 7.8 | Nitrogen oxides, N₂ and O₂, as N₂O₅ | 4.96 |
| Potassium fluorosilicate | 7.8 | Some fluoride, **OPEN**, taken as 0 | 0 |
| Sodium phosphate, taken as anhydrous (**ASSUMED**) | 3.2 | – | 0 |
| Sodium fluorosilicate | 1.2 | Some fluoride, **OPEN**, taken as 0 | 0 |
| **Sum** | **100.0** | | **13.98** |

- **Yield:** 0.860 t of glass per tonne of batch.
- **Borax form:** the BREF does not name it. With the pentahydrate the yield is 0.891, and the glass holds 10.2% B₂O₃ instead of 8.1%. The mass fractions come from the [boric acid brief](772-boric-acid.md).
- **Carbonate CO₂: zero.** No raw material in this batch contains carbonate, so all smelter CO₂ is from fuel.
- **Comparison, ground coat:** a US laboratory batch for steel has 9.16 parts of soda ash in 128.18 parts, giving 100 parts of glass [5, Table I, p. 8]. Stoichiometry gives 9.16 × 44.01 / 105.99 = 3.80 parts, or **38 kg CO₂ per tonne of frit**.
  Removing borax water (20.90), nitrate gases (3.27) and CO₂ (3.80) leaves 100.2 parts, against the stated 100. This confirms the method and decahydrate borax for that batch.
- **Nitrogen oxides:** the BREF puts the nitrate conversion to NO₂ at 30–80% of the maximum [2, p. 161]. For this batch the maximum is 49 kg/t frit, so 15–39 kg/t before treatment (*calculated*).
  The BREF average for the sector is 12 kg/t melt, for mixed batches with and without nitrate [2, Table 3.50, p. 161]. This batch would exceed it.
- **Fluoride:** the glass would hold 55 kg F per tonne if none escaped (*calculated*). The BREF calls fluoride probably the main environmental impact of enamel frit making [2, p. 278]. The share that escapes is **OPEN**.
  Published factors are after gas cleaning and differ widely: below 0.025 kg/t melt as HF [2, Table 3.50] and 0.44 kg fluoride per tonne of feed with a fabric filter only [6, Table 11.14-2].
- **Dust:** 8 kg per tonne of feed before control and 0.01 kg/t after a fabric filter [6, Table 11.14-1; lowest quality rating, E]. We send the caught dust to waste.
- **Quench fines:** 0.5–3% of production is waste, mostly frit from the water circuits, and is not usually recycled [2, p. 163]. We use 1.5% of the melt (**ASSUMED**).

## Mass balance per tonne

**Choices**

| Quantity | Value | Basis |
| --- | --- | --- |
| Share of sprayed enamel that lands on the sheet | 70% | **ASSUMED** |
| Share of overspray that is recovered and reused | 80% | **ASSUMED**; possible with a single colour [4, p. 256] |
| Rejected after firing | 3% | **ASSUMED**; repair by recoating is left out |
| Nickel deposit | 1.5 g/m² per side | Midpoint of [1, p. 22] |
| Drag-out from the acid and nickel baths | 0.1 L per m² of surface | **ASSUMED** |

**Enamel losses.** 141 kg of dry solids are sprayed, 98.6 kg land and 33.8 kg are recovered. **8.5 kg is lost, or 7.9% of the fresh enamel** (*calculated*).
In six US plants, 0.3–21% of the toxic metals in the enamel materials went to wastewater [4, p. 67], so our loss is inside the observed range.
A producer using dry electrostatic powder reports only about 40% transfer, but total recovery of the overspray [7, pp. 2 and 8].

| In (*calculated*) | kg | Out (*calculated*) | kg |
| --- | ---: | --- | ---: |
| Steel sheet | 941.39 | **Accepted enamelled sheet** | **1,000.00** |
| Quartz | 50.02 | Rejected sheet, to scrap | 30.93 |
| Borax, frit batch | 22.74 | Iron dissolved in pickling | 7.50 |
| Titanium dioxide | 22.51 | Iron dissolved in the nickel bath | 0.86 |
| Sodium nitrate | 9.29 | Enamel lost in milling and spraying, dry | 8.46 |
| Potassium fluorosilicate | 9.29 | Frit fines | 1.52 |
| Sodium phosphate | 3.81 | Smelter dust | 0.95 |
| Sodium fluorosilicate | 1.43 | Water from borax, smelter | 10.66 |
| Clay | 6.01 | Nitrate gases, smelter | 5.85 |
| Borax, mill addition | 1.00 | Water lost by clay and borax in firing | 1.21 |
| Nickel deposited | 0.45 | | |
| **Sum** | **1,067.94** | **Sum** | **1,067.94** |

- **Open residual: 0.00 kg, by construction.** Every stream follows from the choices above. The balance shows consistent arithmetic, not a measured yield.
- **Not in the balance:** fluoride lost in smelting and firing, oxygen taken up by the steel in firing, wear of the milling balls, and process water. If 5% of the fluorine escaped (**ASSUMED**), about 0.3 kg would move from product to gas.
- **Firing loss:** 1.2% of the dry coat, from 13.96% water in the clay (as kaolinite, **ASSUMED**) and the water of the added borax.
- **Slip water:** 66 kg evaporates if water is 40% of the wet coat, the low end of [1, p. 16]. The recipe in [5] holds only about 28%, so the slip for this coat is **OPEN**.

## Pretreatment chemicals and effluent

Per tonne of product, for 300 m² of surface including rejects (all *calculated*):

| Chemical | Calculation | kg |
| --- | --- | ---: |
| H₂SO₄ to dissolve iron | 7.50 kg Fe × 98.08 / 55.85 | 13.16 |
| H₂SO₄ in the nickel bath | One mole per mole of nickel, from the reaction in [1, p. 14] | 0.75 |
| H₂SO₄ in drag-out | 30 L at 73 g/L (7%, density 1.045 **ASSUMED**) | 2.19 |
| **H₂SO₄, 100% basis** | | **16.10** |
| Nickel sulfate hexahydrate | 0.45 kg Ni deposited plus 0.15 kg Ni in drag-out | 2.70 |
| Lime, Ca(OH)₂ | One mole per mole of sulfate | 12.93 |
| Degreaser | Consumption | **OPEN** |

**This acid figure is a minimum.** It assumes that iron leaves the bath without taking free acid with it. The producer lists 2 g/L iron as a standard bath condition [1, p. 13]. If that were held by discarding bath, 7.50 kg of iron would need 3.7 m³ of bath with 274 kg of acid, 17 times the minimum.
The real iron limit and any acid recovery are **OPEN**. This is the first number to ask a plant for.

| Effluent item (*calculated*) | Amount per tonne |
| --- | ---: |
| Rinse water, metal preparation, at 40.04 L/m² [4, p. 364] | 12.0 m³ |
| Wastewater, coating, at 8.10 L/m² [4, p. 364] | 2.4 m³ |
| Iron, as Fe(OH)₂ in sludge, dry | 13.4 kg |
| Nickel, as Ni(OH)₂ in sludge, dry | 0.24 kg |
| Sulfate in the preparation water | 1.4 g/L |
| Gypsum, if all sulfate precipitated | 30 kg |
| Hydrogen from the baths | 0.29 kg |

- **Water:** the flows are means of visited US plants, published in 1982, after excluding high users. Plant days ranged from about 8 to 155 L/m² for preparation [4, p. 108]. Using them for this route is **ASSUMED**.
- **Gypsum:** 12 m³ of water can dissolve about 30 kg (2.0 g/L as CaSO₄, **ASSUMED**). Most of it may stay in solution, so sludge from this step could be mainly metal hydroxide.
- **Nickel:** drag-out carries about 510 mg per m². US pretreatment rules for existing sources allow at most 56.5 mg/m² per day for metal preparation [8]. Treatment must therefore remove at least 89% (*calculated*), if this drag-out is right. EU limits are **OPEN**.

## Energy

| Item | Basis | GJ per tonne (*calculated*) |
| --- | --- | ---: |
| Frit smelting | 13 GJ/t melted frit [2, p. 164] × 0.102 t | 1.32 |
| Firing | 1.51 MJ/kg of ware [9] × 1,031 kg | 1.56 |
| Drying the slip | 66 kg water × 2.6 MJ/kg at 50% efficiency (both **ASSUMED**) | 0.34 |
| **Fuel, sum** | | **3.22** |
| Heating of degreasing, pickling and nickel baths | | **OPEN** |
| Electricity for milling, spraying, fans and pumps | | **OPEN** |

At 56.1 kg CO₂/GJ (natural gas, **ASSUMED**) the fuel gives about 181 kg CO₂ per tonne.

- **Smelting range:** the BREF gives above 13 GJ/t for air firing and 9–13 GJ/t with oxygen, before the energy to make the oxygen [2, p. 164].
  The BREF equates 13 GJ/t with 300 Nm³ of gas. At 36 MJ/Nm³ (**ASSUMED**) that is only 10.8 GJ, so the two figures do not agree.
  The US factor of 650 kg CO₂ per tonne of feed [6, Table 11.14-1] corresponds to about 13.8 GJ/t frit if it is all from gas, which supports the higher figure.
- **Firing range:** a study of 23 furnaces found an average of 1,950 kJ/kg with brick lining and 1,510 kJ/kg with ceramic fibre [9]. Only the abstract was read, so whether the mass includes hangers is **OPEN**.
  A furnace builder quotes 400 Btu/lb, or 930 kJ/kg, for one indirect-fired line [10]. That is a supplier claim.
- **Lower bound:** heating steel from 25 to 830 °C takes about 520 kJ/kg (mean heat capacity 0.65 kJ/(kg·K), **ASSUMED**).

## Sensitivity

All rows are *calculated* and change one choice at a time.

| Case | Frit, kg/t | Steel, kg/t | Fuel, GJ/t | Enamel lost, % of fresh |
| --- | ---: | ---: | ---: | ---: |
| **Reference** | **100** | **941** | **3.22** | **7.9** |
| Steel 0.6 mm | 130 | 915 | 3.71 | 7.9 |
| Steel 1.5 mm | 56 | 981 | 2.48 | 7.9 |
| Enamel 100 µm per side | 79 | 962 | 2.86 | 7.9 |
| Enamel 180 µm per side | 134 | 908 | 3.78 | 7.9 |
| No overspray recovery | 132 | 941 | 3.64 | 30.0 |
| 40% transfer, 98% recovery | 95 | 941 | 3.15 | 2.9 |
| 10% rejects | 108 | 1,015 | 3.47 | 7.9 |
| Smelter at 9 GJ/t | 100 | 941 | 2.81 | 7.9 |
| Firing at 1.95 MJ/kg | 100 | 941 | 3.67 | 7.9 |

The 40% case changes only the enamel loss. A real dry line would also need no slip drying, and its powder is different. **Thickness of steel and enamel matter most**, so results per tonne must always state both. Results per m² are easier to compare.

## Library crosswalk

| Entry | Relation |
| --- | --- |
| `iron-steel-1` | Ends at crude steel. `steel-cold-rolled-coil` in `lci/open/steel-routes.yaml` is the closer feed; decarburising is not covered |
| `quartz-sand-1` | Quartz for the frit. Milling to frit grade is not checked |
| `titanium-dioxide-1` | Makes raw rutile before finishing. Whether it suits frit is **OPEN** |
| `soda-ash-1` | Not needed for the selected frit; feed of the ground-coat variant |
| `sulfuric-acid-1`, `hydrated-lime-1` | Pickling acid and neutralisation |
| [Boric acid, #772](772-boric-acid.md) | Borate data. Borax itself has no process here |
| [Sodium nitrate, #1652](1652-sodium-nitrate.md) | Nitrate for the frit |
| [Primary nickel, #786](786-primary-nickel.md) | Upstream of nickel sulfate |
| [Sodium silicate, #1158](1158-sodium-silicate.md) | Similar melting of a silicate glass, but from soda ash and at larger scale. No feed link |
| [Glass manufacture, #1019](1019-glass-manufacture.md) | Neighbouring glass sector |
| [Metal surface finishing, #1089](1089-metal-surface-finishing.md) | Shares drag-out, rinsing and neutralisation methods; covers anodised aluminium |
| [Pickling acid regeneration, #1599](1599-pickling-acid-regeneration.md) | Covers hydrochloric acid and leaves sulfuric liquor to a separate brief |
| [Cermets, #962](962-cermets.md) and [cemented carbides, #1609](1609-cemented-carbides.md) | Other ceramic-metal branches; no shared step except ball milling |
| `enamel-frit` in `lci/open/coverage/candidates.yaml` | Listed as uncovered, with assumed volume and intensity. The frit section here could supply it |

No process, schema or coverage file is changed. Fluorosilicates, enamelling clay and nickel sulfate were not checked for coverage.

## Hazards

**Not assessed.** Points from the sources:

- Nickel sulfate baths, nickel sludge and nickel in rinse water need control.
- Fluorosilicates in the batch and hydrogen fluoride in the smelter gas need enclosure and scrubbing.
- Pickling releases hydrogen and acid mist.
- Hydrogen taken up by the steel can later break the enamel ("fish scale") [1, p. 19]; this is why enamelling grades are specified.
- Enamel makers have stopped using nickel oxide as an adhesion agent, for food-contact and REACH reasons [1, p. 6]. The same document still names it as an option elsewhere [1, p. 24].

## Open points

| Gap | Needed for |
| --- | --- |
| A named plant running direct-on white today, with output | Deployment, capacity |
| Iron limit and disposal or recovery of the pickling bath | Acid use, sludge |
| Transfer and recovery for wet electrostatic spraying | Frit demand, enamel sludge |
| Reject and recoating rates | Steel and energy |
| Fluoride and nitrogen oxides from this batch, before treatment | Off-gas treatment |
| Borax form and phosphate species in the batch | Smelter loss |
| Mill recipe and slip water for the white coat | Drying energy |
| Metered gas and power of a line, with ware and hanger mass | Energy |
| Measured enamel density and coating weight | Functional unit |

**Next step:** ask an enameller for the pickling-bath limit, overspray and reject rates, then draw the block flow diagram with this balance as its stream table.

**Questions for the reviewer:** direct-on white or two-coat, one-fire as the first model; mass or area as the functional unit; frit section inside the process or as its own entry.

## Source register

Sources were read on 2026-12-30 in the parts named. Only facts are used, in our own words. No text passage, table or drawing is copied. The frit batch appears here with our own loss calculation.

1. ArcelorMittal Europe – Flat Products, [Steel for enamelling and enamelled steel, user manual](https://industry.arcelormittal.com/repository/fce/Brochures/Steelforenamelling_usermanual_EN.pdf), issue 09/2026. All rights reserved: facts only.
2. European Commission, JRC, *Best Available Techniques Reference Document for the Manufacture of Glass*, 2013, EUR 25786 EN, [doi:10.2791/69502](https://doi.org/10.2791/69502). Reuse allowed with acknowledgement under Decision 2011/833/EU, except third-party parts (legal notice, PDF page 2). The JRC link we tried returned no PDF, so the file was read from [a copy on a Ukrainian ministry site](https://mepr.gov.ua/wp-content/uploads/2023/05/GLS_Adopted_03_2012_0_ENG.pdf). Page numbers are the printed ones. The frit data come from the industry association ANFFECC and an institute; only single facts are used.
3. BLB / Laufen, [Environmental Product Declaration, steel products](https://res.cloudinary.com/laufen-dam/image/upload/v1736866301/Homologations%20and%20Certifications/LAUFEN_EPD_Steel_Products_EN.pdf), reference year 2017. No reuse licence found: one fact used. Its impact results rest on a licensed database and are not used.
4. US EPA, [Development Document for Effluent Limitations Guidelines and Standards for the Porcelain Enameling Point Source Category](https://19january2021snapshot.epa.gov/sites/static/files/2017-05/documents/porcelain-enameling_dd_1982.pdf), EPA 440/1-82/072, November 1982. US government work. Printed page numbers; the PDF page is 16 higher.
5. J. C. Richmond, D. G. Moore, H. B. Kirkpatrick, W. N. Harrison, [Relation Between Roughness of Interface and Adherence of Porcelain Enamel to Steel](https://ntrs.nasa.gov/api/citations/19930092194/downloads/19930092194.pdf), NACA Report 1166. US government work. Laboratory.
6. US EPA, [AP-42, Section 11.14, Frit Manufacturing](https://www.epa.gov/sites/default/files/2020-10/documents/c11s14.pdf), June 1997. US government work. Factors converted from lb/ton.
7. M. Fumagalli, [article on ELBA's enamelling plant](https://cdn.wagner-group.com/fileadmin/industrie/customer-references/Elba/ELBA_Italy_IPCM_95_EN.pdf), *ipcm* 95, September/October 2025, hosted by the equipment supplier Wagner. All rights reserved: facts only. Page numbers of the PDF.
8. [40 CFR 466.14](https://www.law.cornell.edu/cfr/text/40/466.14), pretreatment standards for existing sources, steel. US government text.
9. L. N. Smith, The economics of ceramic-fiber insulation in enameling furnaces, *Ceram. Eng. Sci. Proc.* 4 (5–6), [abstract at OSTI](https://www.osti.gov/biblio/6111238). **Abstract only.**
10. [High-efficiency furnace case study](https://www.pcimag.com/articles/94839-case-study-high-efficiency-furnace-solves-porcelain-enameling-problem), *PCI Magazine*, 1 January 2007. Supplier claim; facts only.

**Pointer, not read:** [Ceramics, Ceramic–Metal Systems](https://doi.org/10.1002/14356007.a06_055), Ullmann's Encyclopedia, known only through the notes in the issue. It supplies no number.
