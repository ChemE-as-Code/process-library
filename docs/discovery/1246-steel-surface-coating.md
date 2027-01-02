---
stage: design-brief/v1
issue: 1246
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
# Steel surface coating: hot-dip galvanising and coil coating per m² of strip

**Unreviewed discovery brief for [#1246](https://github.com/ChemE-as-Code/process-library/issues/1246) under trackers [#174](https://github.com/ChemE-as-Code/process-library/issues/174) and [#306](https://github.com/ChemE-as-Code/process-library/issues/306).** Priority P3. No process ID is reserved and calculation maturity is not assessed.

**Recommendation: use 1,000 m² of 0.6 mm steel strip as the common basis. Model continuous hot-dip galvanising (Z275) first, and coil coating as a second step on top of it.**

Numbers in brackets point to the [source register](#source-register). **ASSUMED** marks our own choices, *calculated* marks our arithmetic, and **OPEN** marks missing data.

**Main results per 1,000 m² of strip** (*calculated*):

| | Metallic: zinc, Z275 | Organic: polyester paint, 37.5 µm in total |
| --- | ---: | ---: |
| Coating on the product | 275 kg | 56 kg |
| Coating material bought | 299 kg zinc | 128 kg wet paint |
| Fuel | 5.1 GJ | 4.7 GJ |
| Electricity | 446 kWh | 195 kWh |

These are rounded. The [zinc balance](#balance-per-1000-m2) shows the exact sum.

- **These are two layers, not two equal options.** The paint goes on top of the zinc, and its zinc is not counted again in the right-hand column.
- **Service life and corrosion protection are not equalised.** No source we read supports a conversion, so the table does not say which coating is better.
- **Main gap:** no open source gives area, gauge, coating mass, energy and scrap for one and the same line.

## Product and basis

| Item | Reference | Basis |
| --- | --- | --- |
| Steel grade | **DX51D** (EN 10346), ordered with this coating as DX51D+Z275 | **ASSUMED**, see [below](#reference-steel-grade) |
| Substrate | Cold-rolled strip of that grade, 0.60 mm without coating | Usual minimum for steel roof panels in a US federal guide specification [1, § 2.1.1, p. 19] |
| Metallic coating | Z275: at least 275 g/m² of zinc, **both faces together** | Same specification. Definition in [2, pp. 1 and 3]. We take exactly 275 g/m² |
| Zinc thickness | 19 µm per face | *Calculated*: 275 / 7.14 / 2, with zinc at 7,140 kg/m³ [2, p. 5] and an equal split |
| Organic coating, front | 5 µm primer and 20 µm polyester topcoat | Tested on hot-dip galvanised steel in [3, Example g] |
| Organic coating, back | 5 µm primer and 7.5 µm backing coat | Layer thicknesses from [1, note to § 2.1.4.1, p. 21], written there for a fluoropolymer system |
| Paint colour, gloss | **OPEN** | Buyer's specification |

The four paint layers lie within the usual ranges for primers (4–9 µm), polyester topcoats (18–25 µm) and backing coats (4–15 µm) [4, Table 6.4, p. 201].

**Where the product fits:** the same specification offers Z275 only for mild sites (corrosivity C1 and C2) and prefers an aluminium-zinc coating at harsher or humid ones [1, pp. 18–20].

**What 1,000 m² means:** the area of the strip, measured on **one** face. Both faces are coated, so 2,000 m² of surface is treated. US wastewater rules use the second meaning: their "area processed" usually counts both sides [5, § 465.02(d)].

### Reference steel grade

**ASSUMED: DX51D+Z275 to EN 10346**, a low-carbon steel for cold forming. The roofing specification names the ASTM A653M coating, but no steel grade for the panel [1, § 2.1.1].

- **Why this grade:** one producer lists hot-dip galvanised steels for roofing and cladding, offers DX51D+Z at 0.60 mm, and gives commercial steel (CS) as its ASTM A653 counterpart [20, pp. 3, 6 and 10]. "Counterpart" does not mean identical.
- **Composition limit:** at most 0.18 % carbon and 1.20 % manganese [20, p. 20].
- **Alternative:** a structural grade such as S280GD+Z, where the panel carries load. At the same gauge and density, the mass balance does not change. The annealing temperature, and so the fuel, may differ (**OPEN**).
- **Match with the data:** none of the energy, scrap or dross sources states this grade. We apply their figures to it (**ASSUMED**).

### From tonnes to square metres

| Step (*calculated*) | Per 1,000 m² |
| --- | ---: |
| Steel: 1,000 m² × 0.00060 m × 7,850 kg/m³ | 4,710 kg |
| Zinc: 1,000 m² × 0.275 kg/m² | 275 kg |
| **Galvanised strip** | **4,985 kg** |
| Dry paint film (see below) | 56.25 kg |
| **Painted strip** | **5,041 kg** |

**Three factors turn a figure per tonne into one per 1,000 m²**, depending on which tonne the source counts:

| Source counts tonnes of | Factor, t per 1,000 m² |
| --- | ---: |
| Uncoated strip fed to A, including scrap | 4.798 |
| Galvanised strip | 4.985 |
| Painted strip | 5.041 |

- One tonne of galvanised strip is 1,000 / 4.985 = 200.6 m².
- Every process figure per tonne below is shown with its factor. We left out figures that we could not convert consistently. Yearly tonnages of sites and markets stay in tonnes.
- **ASSUMED:** figures from lines with another or unknown gauge are converted as if they applied per tonne at 0.6 mm.
- Steel density, 7,850 kg/m³, is rounded from measurements of 7,848 kg/m³ at 0.09 % carbon and 7,857 kg/m³ at 0.16 % [6, Table 2, p. 459], both within the carbon limit of the reference grade.
- The factors hold **only for this gauge**. See [Sensitivity](#sensitivity).

## Why these two coatings

| Option | Decision |
| --- | --- |
| **Continuous hot-dip galvanising** | **Selected.** 81 % of the hot-dip coated strip in the EU was plain galvanised when the 2001 reference document was written [7, Figure B.1-1, p. 257] |
| **Coil coating with solvent-borne polyester** | **Selected.** Topcoats were 62 % of the paint used by European coil coaters in 2016, and polyester was 67 % of the topcoats [4, Table 6.5, p. 202] |
| Zinc-aluminium alloys, galvannealed strip | Variants. Other bath, or an extra alloying furnace |
| Electrogalvanising | Not selected. See zinc plating, [#1335](https://github.com/ChemE-as-Code/process-library/issues/1335) |
| Batch galvanising of finished parts | Not selected. Area per tonne depends on the part |
| Powder coating, thermal spraying | Out of scope: [#1306](https://github.com/ChemE-as-Code/process-library/issues/1306) and [#1307](https://github.com/ChemE-as-Code/process-library/issues/1307) |
| Insulating coating on electrical steel | Covered in the [electrical steel brief, #1637](1637-electrical-steel.md) |

**Deployment: both routes are commercial. This exact product at a named plant is not confirmed.**

- **Shotton, Wales:** two galvanising and two paint lines on one site, about 700,000 t/a in total. Cold-rolled coil is galvanised, then either painted or sold as it is [8, introductory note].
- **Contrisson, France:** one site rolls, galvanises and paints strip [9]. A second site paints strip continuously and used 2,247 t of paint in 2022 [10, p. 7].
- **Europe, galvanising:** 92 continuous hot-dip lines in the EU and UK in 2019, and 26.7 Mt of hot-dip coated sheet in 2021 [19, § 5.1, p. 375].
- **Europe, painting:** 137 coil coating lines [4, Table 6.1, p. 194]. European coil coaters processed 5,205 kt of steel in 2016 [4, Table 6.2, p. 194].

## Boundary

```text
cold-rolled strip → clean → anneal → zinc bath → air knives → cool, temper → galvanised strip   (A)
                                                                                    |
      painted strip ← topcoat + back coat, cure, quench ← primer, cure ← pretreat ← clean        (B)
                                        |
                              oven air → thermal oxidiser → stack
```

| | Inside | Outside |
| --- | --- | --- |
| **A. Galvanising** | Cleaning, in-line annealing, bath, air knives, cooling, light rolling, post-treatment, water treatment | Steelmaking, hot and cold rolling, pickling, zinc production ([#1169](1169-primary-zinc.md)), dross recycling |
| **B. Coil coating** | Cleaning, pretreatment, two coating and curing stages, quench, solvent destruction, water treatment | Paint making, forming into panels, solvent recovery off site |

- **No double counting:** galvanised strip enters B as a finished input. B reports only what B adds.
- **One line or two:** some plants join both steps in a single line [4, § 6.2.1.2, p. 199]. We assume two separate lines.
- **Pretreatment** as a topic belongs to the [metal surface finishing brief, #1089](1089-metal-surface-finishing.md), which selected aluminium anodising. Here it is one step of B with its chemicals listed.

## A. Hot-dip galvanising

**Route** ([7, pp. 262–265]):

1. Degrease in hot alkaline solution, 70–95 °C.
2. Anneal in a furnace with 3–20 % hydrogen in nitrogen, up to 830 °C. This softens the steel and removes surface oxide.
3. Cool to 450–480 °C and dip into zinc at 440–490 °C.
4. Blow off surplus zinc with air or nitrogen jets. This sets the coating mass.
5. Cool, roll lightly, then oil or passivate.

A fuel-heated furnace with an open flame can burn off the oil, so it needs no degreasing step. We assume radiant tubes with degreasing.

### Balance per 1,000 m²

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Cold-rolled strip | 4,798.313 | Galvanised strip: steel | 4,710.000 |
| Zinc | 298.933 | Galvanised strip: zinc | 275.000 |
| | | Scrap: steel | 88.313 |
| | | Scrap: zinc on it | 5.156 |
| | | Dross | 18.777 |
| **Total** | **5,097.246** | **Total** | **5,097.246** |

**Zinc in the balance** (*calculated*):

| Zinc | Arithmetic | kg |
| --- | --- | ---: |
| On the product | 1,000 m² × 0.275 kg/m² | 275.000 |
| On scrap | 18.75 kg/t × 4.985 t × 275 / 4,985 | 5.156 |
| In dross | (3.54 + 4.10 + 3.66) / 3 kg/t × 4.985 t | 18.777 |
| **Zinc bought** | **Sum** | **298.933** |

So 92 % of the zinc bought ends on the product.

**Rounding:** three decimals are shown only so that the displayed rows add up. They do not mean that the data are this precise. Rounded to one decimal, the rows are 275.0 + 5.2 + 18.8 = 299.0, while the unrounded sum rounds to 298.9. Elsewhere we quote 299 kg, and calculate with unrounded values.

The balance closes **by construction**: strip and zinc inputs are the sums of the outputs.

- **Scrap:** 18.75 kg/t, the middle of 1.5–36 kg/t [7, Table B.3-1, p. 276]. × 4.985 t = 93.5 kg, with a range of 7.5–179 kg. **ASSUMED:** the range is per tonne of product, and all scrap already carries zinc.
- **Dross:** 3.54, 4.10 and 3.66 kg/t in 2016, 2015 and 2014 at an EU line for cold-rolled strip [19, Table 5.3, p. 407]. × 4.985 t = 17.6, 20.4 and 18.2 kg, mean 18.8 kg. **ASSUMED:** the figures are per tonne of product, and dross counts as pure zinc. In reality it holds iron from the strip, aluminium from the bath and some oxide, so our zinc demand is slightly high.
- **Other dross figures:** 0–4.5 kg/t for all zinc-containing material in 2001 [7, Table B.3-1], × 4.985 t = 0–22.4 kg. Another line skimmed about 21 kg of top dross per 20 t coil [11, p. 43]: 21 / 20 × 4.985 = 5.2 kg.
- **Range:** with the 2001 low ends for scrap and residues the line needs 275 + 0.4 + 0 = 275.4 kg of zinc, with the high ends 275 + 9.9 + 22.4 = 307.3 kg.
- **Aluminium in the bath, air oxidation and zinc to air: OPEN.**

### Energy and utilities

| Item | Per tonne, as in the source | Per 1,000 m² (× 4.985 t) | Basis |
| --- | ---: | ---: | --- |
| **Fuel, reference** | 1.02 GJ | **5.08 GJ** | Median of four US sites [12], table below |
| Fuel, 2001 range | 0.80–1.30 GJ | 3.99–6.48 GJ | [7, Table B.3-1, p. 276] |
| **Electricity, reference** | 89.5 kWh | **446 kWh** | Median of the same four sites |
| Electricity, 2001 range | 12–39 kWh (44–140 MJ) | 61–194 kWh | [7, Table B.3-1, p. 276] |
| Hydrogen | 0.75–2.5 Nm³ | 3.7–12.5 Nm³ | Same table |
| Nitrogen | 13–80 Nm³ | 65–399 Nm³ | Same table |
| Fresh water | 0.167–0.4 m³ | 0.83–2.0 m³ | Same table |
| Degreasing agent | Below 0.45 kg | Below 2.2 kg | [7, Table B.3-3, p. 277], one plant |

**US energy audits** [12], *calculated*: yearly energy / yearly output × 4.985 t. Latest audit of each site:

| Audit | Year | Product as recorded | Output, t/a | Electricity, kWh per 1,000 m² | Gas, GJ per 1,000 m² |
| --- | ---: | --- | ---: | ---: | ---: |
| WV0619 | 2022 | Aluminum galvanized steel | 635,000 | 81.3 × 4.985 = 405 | 1.04 × 4.985 = 5.18 |
| WV0581 | 2019 | Galvanized steel sheets | 272,000 | 36.6 × 4.985 = 182 | 1.00 × 4.985 = 4.99 |
| UD0808 | 2009 | Galvannealed coil | 408,000 | 97.7 × 4.985 = 487 | 0.90 × 4.985 = 4.49 |
| MS0225 | 2003 | Galvanized and galvalume steel | 272,000 | 118.8 × 4.985 = 592 | 1.07 × 4.985 = 5.33 |

- **Medians:** (405 + 487) / 2 = 446 kWh and (4.99 + 5.18) / 2 = 5.08 GJ.
- **Conversions:** 1 short ton = 0.90718 t, 1 MMBtu = 1.05506 GJ. Gas is multiplied by 0.90 to go from the higher to the lower heating value (**ASSUMED**).
- **Fuel agrees** with the 2001 range at all four sites.
- **Electricity does not.** Three of four sites use two to three times the upper end of the 2001 range. The audits cover whole sites, and some include galvannealing or other coatings. Which loads explain the gap is **OPEN**.
- **CO₂ from the gas:** about 284 kg per 1,000 m² (*calculated*: 5.08 / 0.90 / 1.05506 × 53.06 kg per MMBtu [13]).
- **Furnaces take most of the fuel.** 25 EU lines, two of them for wire, used 731–2,180 MJ of energy per tonne of feed for heating it before the bath [19, § 5.3.2, p. 392]. × 4.798 t = 3.5–10.5 GJ. Our reading of the median is about 960 MJ/t [19, Figure 5.11, p. 393], × 4.798 t = 4.6 GJ. The EU benchmark is 700–1,100 MJ/t [14, Table 1.3], × 4.798 t = 3.4–5.3 GJ.
- **Water** use at 17 EU plants spans 0.08–13.9 m³/t [19, p. 396], × 4.985 t = 0.4–69 m³. That is far wider than the 2001 range in the table.

## B. Coil coating on the galvanised strip

**Route** ([4, pp. 195–199]): clean, apply a conversion coating, dry, roll on primer to both faces, cure, quench, roll on the topcoat and backing coat, cure, quench, and rewind.

- **Curing:** strip temperature of 216–224 °C for the primer and 224–232 °C for the topcoat [3, Example g].
- **Overspray: none.** Rollers apply the paint, and transfer is taken as close to 100 % [15, p. 4.2.2.10-3]. Losses are leftover paint and cleaning solvent.

### Paint applied

| Layer | Dry film, µm | Dry film, kg | Solids in wet paint | Wet paint, kg | Solvent, kg |
| --- | ---: | ---: | ---: | ---: | ---: |
| Primer, both faces | 10 | 15.0 | 38 % [3, Example g] | 39.5 | 24.5 |
| Polyester topcoat, front | 20 | 30.0 | 53.9 %, *calculated* from the recipe in [3] | 55.7 | 25.7 |
| Backing coat, back | 7.5 | 11.25 | 40 %, middle of 30–50 % [4, Table 6.4, p. 201] | 28.1 | 16.9 |
| **Sum** | **37.5** | **56.25** | 45.6 % | **123.3** | **67.0** |

- **Film density: 1,500 kg/m³, ASSUMED.** The topcoat recipe gives about 1,490 with **ASSUMED** densities of 1.2 g/cm³ for the binder, 2.0 for silica, 1.8 for carbon black, 4.5 for the yellow pigment, 5.2 for iron oxide and 4.1 for titanium dioxide.
- **Topcoat solids:** resin 29.4 + melamine 7.0 + epoxy 1.0 + pigments and silica 16.5 = 53.9 per 100 of paint.
- **Vapour from the curing reaction** (water, alcohols) is ignored and **OPEN**.
- **The patent's primer contains a trial pigment.** It stands for a chromate-free primer. The commercial recipe is **OPEN**.

### Balance per 1,000 m²

One percent of the product is **ASSUMED** to become scrap after painting (coil ends, colour changes). No source gave a figure for strip scrap. The line therefore coats 1,010 m².

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Galvanised strip, 1,010 m² | 5,034.850 | Painted strip: galvanised steel | 4,985.000 |
| Paint: solids | 58.476 | Painted strip: dry film | 56.250 |
| Paint: solvent | 69.341 | Painted scrap, of which 0.56 film and 2.75 zinc | 50.413 |
| Cleaning solvent | 8.822 | Waste paint, half solids and half solvent | 3.327 |
| | | Waste cleaning solvent | 8.822 |
| | | Solvent destroyed in the oxidiser | 65.136 |
| | | Solvent to air: fugitive 2.345, stack 0.196 | 2.541 |
| **Total** | **5,171.489** | **Total** | **5,171.489** |

As in A, the decimals only make the displayed rows add up.

- **Paint in = 58.476 + 69.341 = 127.8 kg.** Solids: 56.2500 on the product + 0.5625 on scrap + 1.6636 in waste paint = 58.4761 kg. So 96 % of the solids end on the product.
- **Solvent in = 69.341 in paint + 8.822 for cleaning = 78.163 kg.** Out: 65.136 destroyed + 8.822 + 1.664 as liquid waste + 2.541 to air = 78.163 kg.
- **Waste paint:** 0.66 kg/t, the middle of 0.02–1.3 kg/t, with 50 % solvent (40–60 %) [4, Table 6.12, p. 222]. × 5.041 t = 3.3 kg, with a range of 0.1–6.6 kg.
- **Waste solvent:** 1.75 kg/t, the middle of 0.6–2.9 kg/t [same table]. × 5.041 t = 8.8 kg, with a range of 3.0–14.6 kg. We count it as pure, and **assume** that none of it evaporates.
- **Effect on layer A:** 1 % painted scrap raises the galvanised strip needed by 1 %. For the finished product, total zinc is 298.9 × 1.01 = 301.9 kg.
- **The destroyed solvent row** is the mass sent to combustion. Combustion air and flue gas are left out.

**Checks**

| Check | Result |
| --- | --- |
| Solvent share of paint | Ours is 54 %. Contrisson reported 720 t of solvent in 2,247 t of paint, or 32 % [10, p. 7]. Its paint mix is unknown. Plastisol paints with under 10 % solvent would lower the share. See [Sensitivity](#sensitivity) |
| Paint per area | European coil coaters used 203,025 t of paint in 2016 [4, Table 6.5]. Spread over 5,205 kt of steel at our gauge, that is 203,025 t / (5,205,000 t / 5.041 t × 1,000 m²) = 197 g/m² (*calculated*). The true figure is lower, because aluminium was painted too. Ours is 128 g/m² |
| Published paint use | The reference document gives 32–53 g/m² for films of 50–60 µm and calls it approximate [4, Table 6.8, p. 204]. We could not match this to a film mass: 50 µm at 1,500 kg/m³ is already 75 g/m². **Not used** |

### Energy and utilities

| Item | Per 1,000 m² | Basis |
| --- | ---: | --- |
| **Total energy, reference** | **1,500 kWh** | Our reading of the median of 18 steel-only plants without in-line galvanising, 2013–2015 [4, Figure 6.4, p. 207] |
| Total energy, EU benchmark | 200–2,500 kWh | [4, Table 18.3, p. 831] |
| **Electricity** | **195 kWh** | 13 % of the total, median share at five US coil coating sites [12] |
| **Gas** | **4.70 GJ** | The rest: 1,305 kWh |
| Water | Below 1.3 m³ at 16 of 21 plants | [4, p. 206] |
| Alkaline cleaner | 1.6 kg | [4, Table 6.9, p. 205] |
| Chromium-free pretreatment, no rinse | 0.4 kg | Same table |

- **Area basis: ASSUMED.** The source says "per m² of coated coil" without stating one or both faces. We read it as strip area. If it counts both faces, energy per strip area doubles.
- **Electricity share at the five sites** (IC0354, LE0154, ND0227, ND0236, RU0114): 13, 38, 11, 13 and 13 %, with gas at the lower heating value. One site also paints aluminium.
- **Solvent is a fuel.** The destroyed solvent holds about 2.3 GJ at 35 MJ/kg (**ASSUMED**), about half of the purchased gas. Lines that return this heat to the ovens need less gas.
- **CO₂ from the gas:** about 263 kg (*calculated* as for A). CO₂ from the solvent comes on top and is **OPEN**, because it depends on the solvent blend.

## Comparison on the same area

Per 1,000 m² of saleable strip. The last column is the painted product. Its inputs, energy and scrap are A × 1.01 + B, because 1 % of the painted strip becomes scrap.

| | A. Zinc layer | B. Added by paint | Painted product |
| --- | ---: | ---: | ---: |
| Coating on product, kg | 275 | 56 | 331 |
| Zinc bought, kg | 299 | 0 | 302 |
| Wet paint and cleaning solvent, kg | 0 | 137 | 137 |
| Fuel, GJ | 5.08 | 4.70 | 9.83 |
| Electricity, kWh | 446 | 195 | 646 |
| Scrap strip, kg | 93 | 50 | 145 |
| Organic solvent to air, kg | **OPEN** | 2.5 | 2.5 + **OPEN** |

**How to read it**

- **Annealing is inside A.** It softens the steel and is needed for most uncoated sheet too. Continuous annealing of plain cold-rolled strip takes 0.775–1.483 GJ/t of fuel [7, Table A.3-17, p. 84]. × 4.798 t = 3.7–7.1 GJ per 1,000 m², which spans the 5.08 GJ of our whole galvanising line. So A is far from the energy of the zinc layer alone. The EU benchmark for that annealing step is 600–1,200 MJ/t [19, Table 9.2], × 4.798 t = 2.9–5.8 GJ. The exact split within one line is **OPEN**.
- **B can also be applied to bare cold-rolled steel.** That product would skip A but needs annealed strip and a different pretreatment. It is another product, not a cheaper version of this one.
- **Energy basis differs.** A comes from US sites and is converted from tonnes at our gauge. B comes from European plants and is reported per m². The gap between 5.1 and 4.7 GJ is too small to rank them.
- **Upstream burdens are missing.** Making zinc and paint is outside this table.

## Comparison with the open activity

`steel-galvanised-sheet` in `lci/open/steel-routes.yaml` is a screening estimate per kg of sheet, from the 2001 reference document [7]. **This brief does not change it.** Scaled with 4,985 kg:

| Per 1,000 m² | Open activity | This brief | Why they differ |
| --- | ---: | ---: | --- |
| Zinc, kg | 0.0365 × 4,985 = 182 | 299 | 275 − 182 = 93 kg: thinner coating per area. 299 − 275 = 24 kg: our dross and scrap |
| Fuel, GJ | 1.05 × 4,985 = 5.23 | 5.08 | 3 % apart. The activity then takes 0.87 of this as heat, 4.55 GJ |
| Electricity, kWh | 0.0256 × 4,985 = 128 | 446 | 2001 range against later US site audits |
| Cold-rolled strip, kg | 1.0 × 4,985 = 4,985 | 4,798 | See below |

- **Its zinc does not cover Z275 at this gauge.** The source gives 25–48 kg/t, × 4.985 t = 125–239 kg per 1,000 m². Z275 alone needs 275 kg. With zinc on the strip only, 0.0365 kg per kg gives 275 kg when 1,000 m² of sheet weigh 275 / 0.0365 = 7,534 kg. That is a gauge of (7,534 − 275) / 7,850 = 0.92 mm. The estimate therefore suits thicker sheet or thinner coatings, not this product.
- **Strip input.** For 1,000 m² the activity takes 4,985 kg of strip and 182 kg of zinc, so 182 kg more goes in than comes out. It treats line scrap as nil net. We need 4,710 kg of steel on the product plus 88 kg for scrap.
- **Suggested follow-up, not done here:** give the activity a stated gauge and coating mass, or add a variant per m².

No open activity for coil coating was found in `lci/open/`.

## Sensitivity

**Gauge, layer A, Z275 fixed** (*calculated*):

| Gauge, mm | Sheet, kg | Area of one tonne, m² | Zinc bought, kg | Fuel, GJ | Electricity, kWh |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 0.4 | 3,415 | 293 | 293 | 3.5 | 306 |
| **0.6** | **4,985** | **201** | **299** | **5.1** | **446** |
| 1.0 | 8,125 | 123 | 311 | 8.3 | 727 |
| 1.5 | 12,050 | 83 | 326 | 12.3 | 1,078 |

Energy per tonne is held constant (**ASSUMED**), so fuel is 1.02 GJ/t and electricity 89.5 kWh/t times the sheet mass. Zinc bought is 275 × 1.01875 + 3.77 kg/t × the sheet mass. Zinc per m² moves by about 11 %, while energy per m² follows the steel mass. **A comparison per tonne would hide this**, because the area of one tonne changes with gauge.

**Paint, layer B.** The whole balance was recalculated for each case, and each closes:

| Case (*calculated*) | Wet paint, kg | Solvent destroyed, kg | Solvent to air, kg |
| --- | ---: | ---: | ---: |
| **Reference** | **128** | **65** | **2.5** |
| 32 % solvent in all paints, as at Contrisson | 87 | 26 | 1.2 |
| Film density 1,300 / 1,700 kg/m³ | 111 / 144 | 56 / 74 | 2.2 / 2.8 |
| Heavier system for humid sites: 20 + 20 µm front, 10 + 10 µm back [1, p. 21] | 217 | 118 | 4.4 |
| Fugitive share 1 % / 7.33 % | 128 | 67 / 62 | 1.0 / 5.9 |
| Painted scrap 3 % (**ASSUMED**) | 130 | 66 | 2.6 |

## Emissions, wastes and hazards

**Hazards are not assessed.** This section lists what the sources show.

**Solvent emissions (VOC) from B**

- Without control, all applied solvent would escape: 68 kg per 1,000 m². US factors give 60 kg uncontrolled and 6.0 kg controlled for a 46 µm film [15, Tables 4.2.2.10-1 and -2].
- Our 2.5 kg uses a fugitive share of 3 % of the solvent input, the upper end of the EU benchmark [4, Table 18.14, p. 841], and a stack loss of 0.3 %. The stack loss is Contrisson's 2.127 t from 720 t treated in 2022 [10, p. 7].
- Contrisson's fugitive share was 7.33 % in 2022 [10, p. 7]. The inspectors found the 2023 solvent balance inconsistent and asked for a new one (p. 12). Fugitive figures are calculated by difference and uncertain.
- About 90 % of the solvent leaves in the ovens, 8 % at the coater and 2 % at the quench [4, p. 208].

**Zinc and other water emissions**

| Source | Value in the source | Per 1,000 m² (*calculated*) |
| --- | --- | ---: |
| Galvanising, zinc after treatment | 0.005–0.05 g/t [7, Table B.3-8, p. 281] | × 4.985 t = 0.025–0.25 g |
| Galvanising, US limit for zinc, 30-day average | 0.5 g/t [16, § 420.122(a)] | × 4.985 t = 2.5 g |
| Coil coating of galvanised strip, US limit for new plants, zinc, monthly average | 0.15 mg/m² processed [5, § 465.23] | × 2,000 m² = 0.3 g |

US limits show what a permit may allow, not what a plant emits. **Zinc to air from the bath and air knives is OPEN.**

**Wastes**

- **Zinc residues** from A are sold for zinc recovery [11, p. 43]. The [Waelz oxide brief, #1714](1714-waelz-oxide.md) covers a different, zinc-poor feed.
- **Cleaning baths:** spent degreaser and rinse water go to water treatment [7, p. 262]. Treatment sludge is 0.1–1.5 kg/t [7, Table B.3-1], × 4.985 t = 0.5–7.5 kg per 1,000 m². Bath life is **OPEN**.
- **Pickling acid: none in this boundary.** Pickling is needed for hot-rolled strip [7, Figure B.3-1, p. 275]. Spent acid is covered in [#1599](1599-pickling-acid-regeneration.md).
- **Waste paint and solvent** leave as hazardous waste [4, Table 6.12, p. 222]. Contrisson had 161 t of solvent regenerated off site in 2022 [10, p. 7].

**Main hazards**

- **Hydrogen** in the annealing furnace: fire and explosion if air enters. Nitrogen: asphyxiation. Inventories and purge rates are **OPEN**.
- **Molten zinc** at 440–490 °C: burns, and violent eruption if wet material enters. The US workplace limit for zinc oxide fume is 5 mg/m³ [17].
- **Solvent vapour in ovens:** plants work at about 22 % of the lower explosive limit of 40 g/m³ [4, p. 209]. Loss of oven ventilation is the key upset.
- **Hexavalent chromium** was used for passivation of galvanised strip [7, p. 265] and in paint pretreatment and primers. In the EU these uses now need authorisation [4, pp. 197 and 203]. The US limit in air is 5 µg/m³ [18]. We assume a chromium-free line; whether chosen products meet the corrosion tests is **OPEN**.
- **Moving strip:** roll nips, cuts and coil handling.

## Links to the library

| Entry | Relation |
| --- | --- |
| `steel-cold-rolled-coil` in `lci/open/steel-routes.yaml` | Input to A. **Risk of double counting:** it already includes 1.129 GJ/t of annealing fuel, and A anneals in line. That would add 1.129 × 4.798 t = 5.4 GJ per 1,000 m². The feed here is unannealed strip |
| [Primary zinc, #1169](1169-primary-zinc.md) | Zinc for the bath. Alloying to galvanising grades is outside that brief |
| [Paints and coatings, #1135](1135-paints-coatings.md) | Models a waterborne wall paint. It cannot stand in for baked, solvent-borne polyester coil paint |
| [Electrical steel, #1637](1637-electrical-steel.md) | Points to this issue for coating equipment, but uses its own insulating coating |
| [Metal surface finishing, #1089](1089-metal-surface-finishing.md) | Cleaning, rinsing and bath care |
| [`hydrogen-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hydrogen-1), [`asu-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/asu-1) | Hydrogen and nitrogen for the furnace |

## What a first (Tier 1) entry still needs

1. **One galvanising line:** strip area, steel grade, gauge mix, coating mass, zinc bought, dross and scrap for the same year.
2. **Metered gas and electricity** for that line, split into furnace, zinc pot, drives and utilities.
3. **Energy share of annealing**, so that a coated and an uncoated sheet can be compared.
4. **Hydrogen and nitrogen** use at a stated gauge and strip speed.
5. **One coil coating line:** area, paint bought by layer, solids, solvent balance, gas and electricity.
6. **The area definition** behind energy per m² of coated coil.
7. **Strip scrap** in coil coating.
8. **A current polyester coil paint recipe**, chromium-free primer, film density and solvent blend.
9. **Zinc to air**, and the composition of the dross.
10. **Service life** of both products in one stated environment, before any claim about which coating performs better.

## Decision and next step

**Keep P3.** Both routes are commercial, and the area basis works. The data suit a screening entry, not a process design.

**One bounded next step:** ask one operator of a site with both lines for a single year of data on points 1, 2 and 5. The performance indicators in the Shotton permit already require yearly production, energy, solvent and water figures [8, Tables S4.2 and S4.3], so such data exist. If they can be published, add one open activity per m² for coil coating, with gauge and film mass as stated parameters. Do not start a process folder before that.

## Source register

Read on 30 December 2026. All facts are restated in our own words and units. No text, table or figure is copied.

| No. | Source | Used for | Reuse terms |
| ---: | --- | --- | --- |
| 1 | US Department of Defense, [UFGS 07 61 14, *Steel Standing Seam Roofing*](https://www.wbdg.org/FFC/DOD/UFGS/UFGS%2007%2061%2014.pdf), August 2025 | Gauge, zinc designation, paint thickness | US government work |
| 2 | GalvInfo Center, [*GalvInfoNote 1.1, Metallic-Coated Products and Specifications*](https://www.galvinfo.com/wp-content/uploads/sites/8/2021/01/GalvInfoNote-1-1-Rev-4-0.pdf), rev. 4.0, December 2020 | Meaning of Z275, zinc density | No open licence found. Definition and one property used as facts |
| 3 | [US 6,083,308](https://patents.google.com/patent/US6083308A/en), *Anti-corrosive pigment and compositions formulated with such pigments*, 4 July 2000 | Layer thickness, curing, paint solids | US patent text, typically not under copyright (USPTO terms). The online text has no column numbers, so the example is cited |
| 4 | European Commission JRC, [*Best Available Techniques Reference Document on Surface Treatment Using Organic Solvents including Preservation of Wood and Wood Products with Chemicals*](https://publications.jrc.ec.europa.eu/repository/handle/JRC122816), JRC122816, 2020. Read in the [Internet Archive copy](https://web.archive.org/web/2022id_/https://publications.jrc.ec.europa.eu/repository/bitstream/JRC122816/jrc122816_sts_2020_final.pdf). Printed page numbers | Coil coating: route, paint, energy, waste, VOC | CC BY 4.0. Its tables credit industry associations; single facts only |
| 5 | [40 CFR Part 465](https://www.ecfr.gov/current/title-40/part-465), *Coil Coating* | Area definition, zinc limit | US government work |
| 6 | Cross, H. C. and Hill, E. E., [*Density of Hot-Rolled and Heat-Treated Carbon Steels*](https://nvlpubs.nist.gov/nistpubs/scientificpapers/nbsscientificpaper562vol22p451_a2b.pdf), Scientific Papers of the Bureau of Standards 562, vol. 22 | Steel density | US government work |
| 7 | European Commission, *Reference Document on Best Available Techniques in the Ferrous Metals Processing Industry*, December 2001, Part B. Read in the [copy of the Spanish environment ministry](https://prtr-es.miteco.gob.es/Data/images//Metalurgia-ferrea.pdf). Printed page numbers | Galvanising: route, consumption, waste | Commission reuse policy, [Decision 2011/833/EU](https://eur-lex.europa.eu/eli/dec/2011/833/oj), with acknowledgement. Its tables credit EUROFER and others; single facts only |
| 8 | Natural Resources Wales, [permit EPR/BR7321IK/V007, Tata Steel Colors, Shotton](https://cdn.cyfoethnaturiol.cymru/684857/v007-permit.pdf?rmode=pad) | Deployment, reporting duties | Public permit. No open licence confirmed; facts only |
| 9 | DREAL Grand Est, [report on the inspection of 28 June 2023, ArcelorMittal CF, Contrisson, site 1](https://www.georisques.gouv.fr/webappReport/ws/installations/inspection/OL7sxNDdAyi2aPozTbYlMa5FTMEqsqCe), in French | Deployment | Public inspection report on Géorisques. Licence of the single document not stated; facts only |
| 10 | DREAL Grand Est, [report on the inspection of 9 December 2024, ArcelorMittal CF, Contrisson, site 2](https://www.georisques.gouv.fr/webappReport/ws/installations/inspection/HPIMF4gzlKb6gSx4YTcylA7XeH3Xdbr2), in French. Page numbers as printed | Paint and solvent use, VOC | As [9] |
| 11 | Bright, M. and Ellis, S., [*Minimizing Zinc Consumption in Hot-Dip Galvanizing Lines*](https://koreascience.kr/article/JAKO201121161894203.pdf), Corrosion Science and Technology 10 (2011) 43–46 | Check on dross | No open licence confirmed. One figure used as a check, not in the balance |
| 12 | Smegal, J. (US Department of Energy) and Muller, M. (Rutgers University), Industrial Training and Assessment Centers, [database](https://itac.university/download), file of 30 December 2026 | Plant energy | [CC BY 4.0 by its OpenEI record](https://data.openei.org/submissions/281). Changes: converted to metric units and divided by output |
| 13 | [40 CFR Part 98, Table C-1](https://www.ecfr.gov/current/title-40/part-98/subpart-C/appendix-Table%20C-1%20to%20Subpart%20C%20of%20Part%2098) | CO₂ factor for natural gas | US government work |
| 14 | [Commission Implementing Decision (EU) 2022/2110](https://eur-lex.europa.eu/eli/dec_impl/2022/2110/oj), read in the [INERIS copy](https://aida.ineris.fr/sites/aida/files/documents-bref/CELEX_32022D2110_EN_TXT.pdf) | Energy benchmark | As [7] |
| 15 | US EPA, [*AP-42*, section 4.2.2.10, *Metal Coil Surface Coating*](https://www.epa.gov/sites/default/files/2020-10/documents/c4s02_2k.pdf), August 1982, reformatted January 1995 | Paint transfer, VOC factors | US government work |
| 16 | [40 CFR Part 420, Subpart L](https://www.ecfr.gov/current/title-40/part-420/subpart-L), *Hot Coating* | Zinc limit | US government work |
| 17 | [29 CFR 1910.1000](https://www.ecfr.gov/current/title-29/section-1910.1000), Table Z-1 | Exposure limit | US government work |
| 18 | [29 CFR 1910.1026](https://www.ecfr.gov/current/title-29/section-1910.1026), *Chromium (VI)* | Exposure limit | US government work |
| 19 | European Commission JRC, [*Best Available Techniques Reference Document for the Ferrous Metals Processing Industry*](https://publications.jrc.ec.europa.eu/repository/handle/JRC131649), JRC131649, 2022. Read in the [Internet Archive copy](https://web.archive.org/web/2023id_/https://publications.jrc.ec.europa.eu/repository/bitstream/JRC131649/JRC131649_01.pdf). Printed page numbers | Dross, furnace energy, deployment | CC BY 4.0 |
| 20 | ArcelorMittal Flat Carbon Europe, [*E20, Hot dip galvanised steels*](https://ssc.arcelormittal.com/IMG/pdf/mc_hot_dip_galvanised_steel_-_e20-2.pdf), product catalogue, undated. PDF page numbers | Steel grade, composition limit, gauge offered | No open licence found. Designation and single limits used as facts |

**Could not be read (OPEN)**

- The public-enquiry file for the Contrisson site: its consultation page is closed and the document links return "not found".
- The US patent office server answered with a rate limit, so patent [3] was read on Google Patents only.
- The steel specification standards behind Z275 are sold and were not read. This includes EN 10346, so the grade data come from a producer catalogue [20].
- Product pages for DX51D at two other producers, Tata Steel Nederland and SSAB, did not answer our request.

**Pointers only, not opened:** *Steel, 4. Surface Coating* and *Metals, Surface Treatment* in Ullmann's Encyclopedia. No value comes from them or from a licensed database. Freedom to operate was not checked.
