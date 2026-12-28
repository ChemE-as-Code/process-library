# Manufactured abrasive grain: white fused alumina

**Reference case proposed for [#768](https://github.com/ChemE-as-Code/process-library/issues/768)** (tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174)): calcined Bayer alumina is melted in an electric arc furnace, cooled, crushed and screened to loose abrasive grain. Wheels, belts and other bonded or coated products belong to [#1413](https://github.com/ChemE-as-Code/process-library/issues/1413) and are not modelled here.

This is an unreviewed brief. No process ID is reserved, and maturity is not assessed. Numbers in parentheses such as (1) point to the source register. *Calculated* marks our own arithmetic. A value without a source is **ASSUMED** or **OPEN**.

## Main results

- **Furnace electricity:** 1,622 kWh per tonne of product is the best open figure (1). With fines remelted, our balance needs about **1,730 kWh per tonne of graded grain** (*calculated*).
- **Direct CO₂:** about **14 kg per tonne**, from the electrodes only. White fused alumina has no carbothermic reduction step.
- **Grit size matters more than furnace yield.** Crushing everything below 0.3 mm to favour F60 grain raises the electricity to about 2,400 kWh per tonne, because a third of the crushed material becomes fines (*calculated* from an **ASSUMED** size distribution).
- **Main gap:** no open plant record gives the size distribution after crushing, or the fate of the fines.

## Why white fused alumina

| Candidate | For | Against |
| --- | --- | --- |
| **White fused alumina** (chosen) | Published inventory for the furnace (1); simple chemistry; feed made by `alumina-1` | Purer and more specialised than brown grain |
| Brown fused alumina (variant) | Made from bauxite, with a metal by-product worth modelling | Furnace data only from a patent and a 1951 circular; metal, fume and gas flows not measured |
| Silicon carbide (variant) | Large, established route | Furnace already modelled in `silicon-carbide-1` |

Scale is not in doubt. The USGS puts world capacity in 2025 at about 1.3 Mt/a for fused aluminium oxide and 1.0 Mt/a for silicon carbide, with China at 0.8 and 0.45 Mt/a (2). It does not split white from brown.

**How this differs from existing library entries:**

| Entry | Ends at | Relation to this brief |
| --- | --- | --- |
| `alumina-1` | Smelter-grade alumina powder | Possible feed supplier. Its product has 0.40 wt% Na₂O, so soda must be checked |
| `activated-alumina-1` | Porous adsorbent balls | Different product: never melted, high surface area |
| `silicon-carbide-1` | Crushed crude SiC, before washing, magnetic separation and sizing into grits | The sizing section below could later be reused after it |

## Product and boundary

| Item | Basis | Status |
| --- | --- | --- |
| Functional unit | 1 t of dry, loose, graded grain from 63 µm to 3 mm, unpacked, with the size cuts stated | Choice |
| Reported grit | FEPA F60, nominal 212–300 µm (3) | Choice |
| Typical analysis | 99.7% Al₂O₃, 0.14–0.20% Na₂O (3) | One supplier |
| Capacity | 10 kt/a of graded grain | **ASSUMED** |

**Inside:** alumina handling, furnace, cooling, breaking, crushing, magnetic cleaning, screening, dust collection and remelting of fines. **Outside:** alumina and electrode production, power generation, mould manufacture, packing, and all bonding or coating.

F60 is a sieve grade with tolerances, not a sharp cut. The 212–300 µm band is used here only to split the mass.

## Process steps

1. **Fusion.** Alumina melts in an arc furnace at about 2,040 °C (4). The melt is cast into iron moulds (1) or solidifies in the furnace shell as one block.
2. **Cooling.** Cooling rate sets the crystal size. The cooling time is **OPEN**.
3. **Crushing.** One producer uses a jaw crusher to 0–100 mm, then a roller crusher to 0–3 mm, then sieves (4). Oversize returns to the rolls.
4. **Cleaning.** Magnetic separators remove iron-bearing material. Grain may be washed and dried first if needed (5). The reference case is dry (**ASSUMED**).
5. **Sizing.** Screens make the grit cuts. Below about 0.1 mm, air classification or settling in water replaces screens (5).

## Balance per tonne of graded grain

**Inputs to the calculation**

- Fresh alumina is 1,050 kg per tonne of product. Source (1) assumes this from a 95% yield; it is not a measurement.
- The feed loses 0.75% on ignition, the middle of the 0.6–0.9% typical of one smelter-grade alumina (4).
- The other 42.1 kg of loss is split equally between furnace dust and the cleaning reject (**ASSUMED**).
- Electricity and electrodes scale with the furnace charge: 1,622 / 1,050 = 1.545 kWh and 3.6 / 1,050 = 0.00343 kg per kg (1). Source (1) does not say whether its figure already includes remelting.
- Electrodes are pure carbon and burn fully to CO₂, as in (1).
- After the rolls, the share finer than size *x* is (*x* / 3 mm)^0.7. The form and exponent are **ASSUMED**. All material below 63 µm is remelted (**ASSUMED**).

**Fines and furnace charge**

- Fines share: (0.063 / 3)^0.7 = 6.69%.
- Fines remelted: 1,000 × 0.0669 / (1 − 0.0669) = 71.7 kg.
- Furnace charge: 1,050 + 71.7 = 1,121.7 kg.
- Furnace electricity: 1,121.7 × 1.545 = **1,733 kWh**.

| Overall balance, kg | In | Out |
| --- | ---: | ---: |
| Fresh calcined alumina | 1,050.0 | |
| Graphite electrodes | 3.8 | |
| Oxygen from air for the electrodes | 10.2 | |
| Graded grain | | 1,000.0 |
| Water from ignition loss | | 7.9 |
| Furnace dust | | 21.1 |
| Cleaning reject | | 21.1 |
| CO₂ from electrodes | | 14.1 |
| **Total** | **1,064.1** | **1,064.1** |

Rounded rows may differ from the total by 0.1. The 71.7 kg of fines is an internal loop and does not cross the boundary. Because the losses were set by difference, closure does not validate them. Crusher wear metal is left out: **OPEN**.

| Size cut | Share after rolls | kg per t graded grain |
| --- | ---: | ---: |
| Coarse, 0.3–3 mm | 80.0% | 857.9 |
| **F60 band, 212–300 µm** | 4.3% | **46.1** |
| Fine, 63–212 µm | 9.0% | 96.0 |
| Fines below 63 µm, remelted | 6.7% | (71.7) |

**Is the fines share plausible?** The curve puts 5.7% below 50 µm. Milling a 1–3 mm white fused alumina feed gave 9.7% below 50 µm in an industrial ball mill and 5.4% in a laboratory press (4). These are different machines, so this supports the order of magnitude only.

## Off-specification material

| Fraction | Where it goes in the reference case | Alternative |
| --- | --- | --- |
| Oversize, above 3 mm | Back to the rolls | — |
| Coarse cut without a buyer | Sold as coarse grit | Crushed again, which makes more fines |
| Fines below 63 µm | Remelted | Classified to microgrit, or sold down-grade, for example to refractories |
| Unfused or impure skin of the block | Back to the furnace, not counted | Amount **OPEN** |
| Cleaning reject and furnace dust | Leaves as waste | Dust return to the furnace, limited by soda; **OPEN** |

Remelting has a precedent in a related product: a patent says that fused alumina-zirconia grain too fine for heavy grinding is remelted (6). It gives no amount, and white fused alumina may differ.

**Sensitivity** (*calculated* with the same method and fixed losses of 50 kg):

| Case | Fines, kg per t grain | F60, kg per t grain | Furnace electricity, kWh per t grain |
| --- | ---: | ---: | ---: |
| **Reference: exponent 0.7, top size 3 mm** | 71.7 | 46.1 | 1,733 |
| Exponent 0.5 | 169.5 | 58.9 | 1,884 |
| Exponent 0.9 | 31.9 | 34.9 | 1,671 |
| All grain crushed below 0.3 mm, exponent 0.7 | 504.6 | 324.6 | 2,402 |

The last row assumes the curve keeps its shape at the smaller top size. A plant would re-crush in stages and screen between them, which should make fewer fines. **F60 therefore cannot be modelled as the only product**: the balance needs either buyers for the other cuts or a measured re-crushing yield.

**If the fines are sold instead**, 1 t of graded grain comes with 71.7 kg of fines. The plant then takes 1,125 kg of fresh alumina and 1,738 kWh for both products together.

## Energy check

- **Minimum heat** to bring alumina from 25 °C to a melt at 2,327 K is 365.9 kJ/mol, or **997 kWh/t** (*calculated* from 7). The feed is treated as α-alumina; real feed contains other phases, which changes this slightly.
- The furnace figure of 1,545 kWh per tonne of charge is 1.55 times that minimum, so about 65% of the electricity ends up in the melt.
- A Hungarian producer paper reports 1,200 kWh/t (4). That would mean about 83% efficiency. Its basis is not stated, so it serves as the low case.
- Crushing takes under 1% of the total energy according to (1). Fans, dust collection and screens are **OPEN**.
- Nearly all the melt heat is lost in cooling. Its recovery is an option to test, not an assumption.

## Emissions

- **Process CO₂:** 3.85 kg of electrode carbon × 44.009 / 12.011 = 14.1 kg per tonne. It is fossil if the electrodes are petroleum-based.
- **Carbon monoxide:** electrodes may burn partly to CO. The split is **OPEN**.
- **Soda:** 1,050 kg of feed at 0.30–0.35% Na₂O (4) carries about 3.4 kg, and the product at 0.14% (3) holds 1.4 kg. About 2 kg must leave with the dust or the reject (*calculated*; feed and product come from different suppliers).
- **Dust:** the 21.1 kg above is a loss before the filter, not an emission. Filter efficiency and stack dust are **OPEN**.

## Allocation of the size cuts

All cuts above 63 µm are saleable, so they are co-products. Following [section 2 of the system model](../system-model.md#2-multi-functionality):

1. **Subdivide** first. Extra crushing, classification or washing belongs only to the cut that needs it.
2. **Fusion and first crushing are shared.** No physical relationship other than mass separates the cuts, so use the price rule: mass allocation, unless the highest price per kg is more than five times the lowest.
3. **Provisional choice: mass.** The shares are 85.8% coarse, 4.6% F60 and 9.6% fine. Prices by grit size are **OPEN**. US import values in 2025 were about 699 $/t for crude and 1,500 $/t for ground and refined fused alumina (2), a ratio of 2.1, but this does not compare grit sizes.
4. **Remelted fines get no burden** because they stay inside. Fines that are sold become a co-product with 6.7% of the output mass, above the 1% limit, and enter the same price test.

## Variants

### Brown fused alumina

Calcined bauxite is melted with coke or anthracite and iron. Iron, silicon and part of the titanium oxides are reduced. The metal sinks as a magnetic ferrosilicon and the grain holds about 95% Al₂O₃ (8). This route **does** have process CO.

*Calculated* from Example 3 of a Chinese patent (9): 47.5 t of bauxite mix, 4.4 t of anthracite and 0.6 t of iron give 29 t of first-grade brown alumina with 2,780 kWh/t.

| Per tonne of brown alumina | Value |
| --- | ---: |
| Bauxite mix | 1,638 kg |
| Anthracite, 78.95% carbon | 152 kg |
| CO from Fe₂O₃ + 3 C → 2 Fe + 3 CO and SiO₂ + 2 C → Si + 2 CO, both complete | 189 kg |
| The same CO burned to CO₂ | 296 kg |
| CO₂ if all anthracite carbon is oxidised | 439 kg |
| Metal at complete reduction, about 16% silicon | 214 kg |

Working: the mix holds 14.13% Fe₂O₃ and 4.37% SiO₂, which release 2.655 + 1.455 = 4.109 kmol of CO per tonne of mix. Multiplied by 1.638 t/t and 28.01 kg/kmol, this gives 189 kg. Titanium oxide is left out because part of it stays in the grain. Complete reduction is an upper limit for both reactions.

As a cross-check, the 1951 circular gives 500–800 kW for about 24 h to fuse a block of 8–10 tons (8). This is 1,300–2,600 kWh/t (*calculated*, short tons). The patent figure lies just above this range.

### Silicon carbide

Start from the crude product of `silicon-carbide-1` and add washing, magnetic separation, drying and sizing. Do not build a second furnace model. Boron carbide ([#746](746-boron-carbide.md)) and boron nitride ([#747](747-boron-nitride.md)) have their own briefs.

## Open points

1. Measured size distribution after the roller crusher, and after re-crushing to F60.
2. What producers do with fines: remelt, microgrit or sale, with amounts.
3. Basis of the furnace electricity: per tonne melted, cast or sold, and with or without remelting.
4. Measured yield, to replace the 95% assumed in (1), and the split between dust, skin and reject.
5. Block size, cooling time, and the share of unfused material.
6. Dust and CO emissions. No BREF section on fused alumina was found in a short search.
7. Prices by grit size, for the allocation test.
8. For the brown route: measured metal, fume and off-gas flows.

**Next deliverable:** a block flow diagram and stream table for 10 kt/a, with the fines loop and a crushing model fitted to one measured size distribution. Point 1 should come first.

## Source register

All sources were accessed on 2026-12-28. Facts are restated in our own words; no table or figure is reproduced.

1. Badioli et al., "Life Cycle Assessment of Refractory Alumina Products", [Sustainability 2026, 18, 2790](https://doi.org/10.3390/su18062790), CC BY. Section 2.2.1 and Table 2. Literature inventory: its furnace energy and electrode use come from a conference paper by P. Cichy, not read here. Its background results use ecoinvent and are not used.
2. US Geological Survey, [Mineral Commodity Summaries 2026, Abrasives (Manufactured)](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-abrasives.pdf). US public domain. 2025 values are estimates.
3. Kuhmichel, [White Fused Alumina](https://www.kuhmichel.com/en/products/white-fused-alumina/), product page. All rights reserved: single facts only.
4. L. Tamás and Á. Rácz, [Multidiszciplináris Tudományok 2021, 11(5), 59–67](https://doi.org/10.35925/j.multi.2021.5.6). Sections 2 and 3.1. Free to read, licence not stated: single facts only. The feed analysis is quoted there from the supplier Alumina d.o.o. Zvornik.
5. US EPA, [AP-42, section 11.31, Abrasives Manufacturing](https://www.epa.gov/sites/production/files/2020-10/documents/c11s31.pdf), 1995. US public domain. Its furnace text describes brown fused alumina, so only the grain processing is used here.
6. [US 4,252,544](https://patents.google.com/patent/US4252544A/en), Alumina abrasive grains and method for manufacturing the same. Patent text, single fact only.
7. NIST Chemistry WebBook, [aluminium oxide, condensed phase](https://webbook.nist.gov/cgi/cbook.cgi?ID=C1344281&Units=SI&Mask=2), Shomate coefficients after Chase 1998. Copyright US Secretary of Commerce: coefficients not reproduced, only our result.
8. US National Bureau of Standards, [Letter Circular 1007, Artificial Abrasives and Abrasive Products](https://doi.org/10.6028/nbs.lcirc.1007), 1951. US government work. Historical data.
9. [CN 104229842 A](https://patents.google.com/patent/CN104229842A/en), smelting brown fused alumina from high-iron bauxite. The unit of the electricity figure was checked in the Chinese text (kWh per tonne). Patent examples, not verified plant data.

**Not used for values:** the [Ullmann's article on abrasives](https://doi.org/10.1002/14356007.a01_001.pub2) named in #768 (all rights reserved, not read).

**Library records:** `alumina-1`, `activated-alumina-1` and `silicon-carbide-1`, as of this brief. Data under CC BY 4.0.
