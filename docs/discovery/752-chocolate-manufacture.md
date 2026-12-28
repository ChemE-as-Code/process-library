# Chocolate manufacture: tempered bulk dark chocolate

Discovery brief for [#752](https://github.com/ChemE-as-Code/process-library/issues/752), tracked under [#174](https://github.com/ChemE-as-Code/process-library/issues/174). Library priority on the issue: P3. No process ID is reserved, and maturity and review are unassessed. This is a hand balance for scoping: no simulator calculation or engineering review took place. Numbers in square brackets refer to the source register.

## Decisions proposed

- **Product: dark couverture chocolate in bulk**, tempered, at the outlet of the tempering unit. The basis is 1 tonne of it.
- **Feed: purchased cocoa liquor, cocoa butter, sugar and lecithin.** The [cocoa processing brief](751-cocoa-processing.md) covers beans to liquor and butter.
- **Route: roll refining and batch conching.** One industry review says most European producers use it [1].
- **Moulded, enrobed, filled and packaged products are outside.** Moulding, cooling tunnels, demoulding, wrapping and their losses would form a separate downstream section.
- **Milk chocolate is a variant**, with milk powder or crumb as an added feed. Dark chocolate comes first because it needs no milk solids.

**Two bulk forms exist.** Chocolate can also leave as an untempered liquid from the storage tank. For that product, stop the model before tempering.

## Product specification

| Property | Reference value | Status |
| --- | --- | --- |
| Total dry cocoa solids | 59.1% of dry matter | Calculated below |
| Cocoa butter (all fat except lecithin) | 39.8% of dry matter | Calculated below |
| Dry non-fat cocoa solids | 19.4% of dry matter | Calculated below |
| Moisture | 0.8 wt% | ASSUMED. Patent [2] gives about 1% or less after dry conching |
| Fineness | 22 µm | ASSUMED design target. A supplier rates its five-roll refiner on dark chocolate at this value [3], and [1] gives usually below 30 µm |

**Legal minimum contents.** A dark chocolate sold as "couverture" must meet the second row. That row replaces the general "chocolate" minimums in the first row, which are shown for comparison. The third row applies in addition, and only if the name carries a quality claim. The recipe passes all three.

| Rule | Total dry cocoa solids | Cocoa butter | Dry non-fat cocoa solids | Result |
| --- | ---: | ---: | ---: | --- |
| "Chocolate", Directive 2000/36/EC, Annex I, A(3)(a) [4] | 35% | 18% | 14% | Pass |
| "Couverture", same Directive, Annex I, A(3)(b) [4] | 35% | 31% | 2.5% | Pass |
| "Couverture chocolate" with a quality claim, Article 3(5) [4] | none added | none added | 16% | Pass |

- Codex CXS 87, Sections 2.1.1 and 2.1.3, sets the same minimums for chocolate and couverture, on dry matter [5].
- Article 2(1) of the Directive allows up to 5% of certain other vegetable fats [4]. This recipe contains none.
- The Directive gives no moisture or fineness limit in the sections used here. Those two are customer specifications.

## Reference recipe

The base is an open research recipe for dark chocolate with 45% liquor, 40% sugar and 15% butter [6]. Replacing 0.4 points of butter with lecithin is ASSUMED.

| Ingredient | Share of charge | Added in |
| --- | ---: | --- |
| Cocoa liquor | 45.0% | Mixer |
| Sugar (sucrose) | 40.0% | Mixer |
| Cocoa butter | 14.6% | Conche and standardising tank |
| Lecithin | 0.4% | Conche, near the end |
| **Total** | **100.0%** | |

**Check on the split.** Liquor and sugar alone give a refiner paste with 29.1% fat. The source reports 29% fat in its refined flakes [6]. A real plant may move some butter to the mixer to set the paste consistency.

## Unit sequence

1. **Mixing.** Blend warm liquor and sugar to a paste.
2. **Refining.** A two-roll refiner crushes the sugar to below 100 µm, then a five-roll refiner grinds to final size [1]. The product is a dry flake.
3. **Conching.** Knead the flakes for hours under ventilation. This removes water and volatile acids and coats the particles with fat. The trials in [6] ran at 60 and 80 °C. The model value of 70 °C is ASSUMED.
4. **Standardising.** Add the remaining butter and the lecithin, then adjust fat and viscosity. Melted rework returns here.
5. **Tempering.** Cool the mass with shear to form stable cocoa butter crystals, then warm it slightly. **The boundary is the temperer outlet.**

Refiners run continuously and conches in batches, so plants connect several of each [1]. A model needs buffer time or an averaged conche.

## Balance per tonne of finished chocolate

**Inputs and assumptions**

- **Liquor composition** comes from the [#751 balance](751-cocoa-processing.md): 2.6% water, 54.9% fat and 42.5% fat-free solids. The calculation uses the ratios of the masses printed in its liquor row (21.6, 453.5 and 351.3 kg in 826.4 kg), without rounding the percentages: **2.61375% water, 54.87657% fat and 42.50968% fat-free solids**. Use these to reproduce the tables. With the one-decimal percentages, the water removed becomes 4.03 kg instead of 4.09 kg.
- **Sugar** holds 0.05% water. Butter and lecithin are water-free. ASSUMED.
- **Lost product is 2% of the chocolate made**, ASSUMED. An LCA of UK chocolate assumed the same share for ingredient losses, without plant data [7]. The loss is counted at finished composition.
- **Rework is 30 kg**, ASSUMED. It is finished chocolate that is melted and returned to standardising. The loop is internal, so it does not change the overall balance.
- **Acetic acid:** in [6] the content fell by 42.3% from the first to the last sample at 80 °C. Applied to 7.52 mg/kg, the highest value reported in any trial, this gives 3.2 mg/kg. The two values come from different trials, so this is an order of magnitude only.

**Overall balance** (*Calculated*)

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Cocoa liquor | 461.03 | **Tempered bulk chocolate** | **1,000.00** |
| Sugar | 409.80 | Lost product | 20.41 |
| Cocoa butter | 149.58 | Water removed in conching | 4.09 |
| Lecithin | 4.10 | Acetic acid removed | 0.003 |
| **Total** | **1,024.51** | **Total** | **1,024.50** |

**Residual: in minus out is 0.00 kg (0.00%) before rounding.** The 0.01 kg between the printed totals is rounding. The feed is solved from the product, so closure does not validate the inputs.

**Component balance**, kg per tonne of finished chocolate (*Calculated*)

| Component | In | Finished chocolate | Lost product | Conche vent |
| --- | ---: | ---: | ---: | ---: |
| Water | 12.25 | 8.00 | 0.16 | 4.09 |
| Cocoa butter, including fat in the liquor | 402.57 | 394.52 | 8.05 | 0.00 |
| Fat-free cocoa solids | 195.98 | 192.06 | 3.92 | 0.003 |
| Sugar, dry | 409.60 | 401.40 | 8.19 | 0.00 |
| Lecithin | 4.10 | 4.02 | 0.08 | 0.00 |
| **Total** | **1,024.50** | **1,000.00** | **20.40** | **4.09** |

**What the balance shows**

- **Nearly all the water arrives with the liquor** (12.05 of 12.25 kg). Drier liquor directly shortens the drying task. The flakes hold 1.4% water in this model, which ignores any drying or moisture uptake during refining.
- **Acetic acid does not matter for mass closure.** It matters for flavour and vent odour. The figure misses acid lost in the first hour and the other volatiles, which are OPEN.

**Sensitivity**, one input changed at a time, kg per tonne of finished chocolate:

| Case | Liquor | Sugar | Butter | Water removed |
| --- | ---: | ---: | ---: | ---: |
| **Reference** | **461.0** | **409.8** | **149.6** | **4.09** |
| Product moisture 0.5% | 462.4 | 411.0 | 150.0 | 7.19 |
| Product moisture 1.0% | 460.1 | 409.0 | 149.3 | 2.03 |
| No lost product | 451.8 | 401.6 | 146.6 | 4.01 |
| Lost product 5% | 475.6 | 422.7 | 154.3 | 4.22 |

## Energy per tonne of finished chocolate

### Electricity

The LCA in [7] lists electricity per kilogram processed, attributed to a machine builder. The table converts those figures with this balance: 870.8 kg through mixing and refining, 1,024.5 kg through conching, and 1,050.4 kg through tempering, including rework.

| Step | Source value, MJ per kg processed [7] | MJ per tonne | kWh per tonne | Share |
| --- | ---: | ---: | ---: | ---: |
| Mixing | 0.0211 | 18.4 | 5.1 | 7% |
| Refining | 0.132 | 114.9 | 31.9 | 41% |
| Conching | 0.13 | 133.2 | 37.0 | 47% |
| Tempering | 0.0135 | 14.2 | 3.9 | 5% |
| **Total** | | **280.7** | **78.0** | **100%** |

**Conching and refining dominate, at 88% together.** Conching is slightly larger here, but the gap is well inside the spread of the sources:

| Check | kWh per tonne, basis of the source | Note |
| --- | ---: | --- |
| Conching, patent [8] | about 30 and 80 | An earlier power curve and the claimed one, for chocolate made from crumb |
| Conching, continuous unit [1] | 70–90 | Supplier information |
| Five-roll refiner, supplier sheet [3] | 61–87 | Calculated: connected load over throughput, 92 kW at 1,500 kg/h and 78 kW at 900 kg/h. An upper limit, not a measurement |

Taking 80 kWh for conching and 87 kWh for refining, each per tonne processed, the two steps would need 158 kWh per tonne of finished chocolate instead of 69. Use this as the high case. Pumps, storage agitators, ventilation, chillers and building services are not included and are OPEN.

**One open source is not usable.** The Ghanaian LCA in [9] lists 27.7 kWh per kilogram for chocolate manufacture. That is about 350 times the total above. Its dark chocolate ingredients also add up to 1.76 kg per kilogram of product. Both point to an error or another basis, so neither is used.

### Heat and cooling

No open source with measured heat demand was found. The duties below are *Calculated* from ASSUMED properties and temperatures:

- specific heat 1.6 kJ/(kg K) for chocolate and 1.25 kJ/(kg K) for sugar
- heat of evaporation 2.35 MJ/kg, and heat of melting 150 kJ per kg of fat
- liquor and butter arrive liquid, and their transport and storage heat is excluded.

| Duty | Temperatures | MJ per tonne |
| --- | --- | ---: |
| **Warm water:** heat the sugar | 20 to 40 °C | 10.2 |
| **Warm water:** reheat after tempering | 28 to 31 °C | 5.0 |
| **Warm water:** melt the 30 kg of rework | 20 to 45 °C | 3.0 |
| **Warm water, total before losses and rounding** | | **18.3** |
| **Cooling water:** cool from conche to storage | 70 to 45 °C | 40.8 |
| **Chilled water:** cool in the temperer | 45 to 28 °C | 28.6 |

- **The warm-water total is a lower bound.** Jackets on tanks and pipes keep chocolate liquid around the clock. Their heat loss is OPEN and may be larger than the total above.
- **The conche needs no net heat in steady operation.** Heating the mass from 40 to 70 °C takes 49.2 MJ and evaporation 9.6 MJ, together 58.8 MJ. The motor supplies 133.2 MJ, if all of it ends up in the mass. The surplus of about 74 MJ leaves through the jacket and the vent air. Start-up still needs warm water.
- **Refiner rolls need cooling** of up to 114.9 MJ, if all motor work becomes heat.
- **The tempering duty leaves out** crystallisation heat and shear heat. Both add to the cooling load.

## Library interfaces

| Item | Interface |
| --- | --- |
| [Cocoa processing brief](751-cocoa-processing.md) (#751) | Supplies liquor and butter. At its yields, the liquor here needs 558 kg of beans. The butter needs the pressing of a further 367 kg, which also gives 154 kg of cocoa powder. That brief leaves the allocation between butter and powder open, so the burden of the butter used here is OPEN too. |
| `sucrose` in `lci/open/coverage/candidates.yaml` | Listed as covered by an open activity. Check that its grade and region fit before use. |
| `milk-powder-whole` in the same file | Needed only for the milk variant. Listed as uncovered. |
| Lecithin | No library producer identified. At 4.1 kg per tonne, use a purchased input or state the cut-off. |

There is one product, so this section needs no allocation. If lost product is sold as feed, it becomes a co-product and needs a decision.

## Scale

Barry Callebaut calls its Wieze site in Belgium the biggest chocolate factory in the world [10]. This confirms industrial production, but not the recipe, the route or a unit size. Two supplier figures help with sizing: five-roll refiners handle 900 to 1,500 kg/h of dark chocolate at 22 µm [3], and [1] mentions a 6-tonne conche. Plant capacity for a reference design is OPEN.

## Open points

- **Metered electricity** for refining and conching of one dark recipe, with fineness, conching time and batch size.
- **Heat losses** of tanks and pipes, and the chiller duty with its electricity demand.
- **Water balance:** measured moisture of liquor, flakes and finished chocolate, and the vent air flow and humidity.
- **Volatiles:** acetic acid before conching, other acids, and odour treatment of the vent.
- **Losses and rework** at the bulk boundary. The 2% and 30 kg are placeholders.
- **Tempering:** temperatures, crystal content and residence time for this fat content.
- **Cleaning.** Water must stay out of the product, so clarify dry cleaning, fat flushing and recipe changes.
- **Safety.** Treat sugar dust as explosive. The review in [1] gives the dust explosion risk of sugar mills as a reason to prefer two-roll refiners.
- **Contaminants:** cadmium and mineral oil limits belong in the ingredient specifications.

## Next deliverable

Recommend a Tier 2 concept process with this recipe, once refining and conching power are confirmed from one metered line. Model the solids as components with a single fineness value, and treat conching as a dryer with a set final moisture and power input. Add moulding and packaging later as a separate section.

## Source register

All links were accessed on 2026-12-28. Only facts are used, in our own form.

1. S. Bolenz, *Chocolate mass: an overview on current and alternative processing technologies*, [New Food](https://www.newfoodmagazine.com/chocolate-mass-an-overview-on-current-and-alternative-processing-technologies/2445037.article), 27 October 2014. Sections on roller refining and conching, and on continuous conching. Based on information from manufacturers. No open licence found: facts only.
2. [US 5,589,216 A](https://patents.google.com/patent/US5589216A/en), description, paragraph on dry conching after refining. The patent is about reduced-calorie fats. Legal status not checked.
3. PROBAT, [*FRF Fine Refiner*](https://www.probat.com/products/machines/grinding-refining-dry-grinding-wet-grinding/fine-refiner/), table of versions. Supplier data for dark chocolate. Facts only.
4. [Directive 2000/36/EC](https://eur-lex.europa.eu/eli/dir/2000/36/oj) on cocoa and chocolate products. Articles 2(1) and 3(5), Annex I, Sections A(3) and C. EUR-Lex did not load for automated access, so the text was read in the [FAOLEX copy](https://faolex.fao.org/docs/pdf/eur34904.pdf) of the Official Journal and, for Annex I, on [legislation.gov.uk](https://www.legislation.gov.uk/eudr/2000/36/annex/I). Check the current consolidated version before relying on it.
5. Codex Alimentarius, [CODEX STAN 87-1981, Rev. 1-2003](https://www.fao.org/input/download/standards/67/CXS_087e.pdf), chocolate and chocolate products. Sections 2.1.1 and 2.1.3. FAO/WHO copyright: limits cited as facts. A later amendment may exist.
6. Y. Guckenbiehl et al., *Conching of dark chocolate – Processing impacts on aroma-active volatiles and viscosity of plastic masses*, Current Research in Food Science (2024), [PMC11585642](https://pmc.ncbi.nlm.nih.gov/articles/PMC11585642/), **CC BY 4.0**. Section 2.1 and Table 1 for recipe and conditions in a 200 kg conche, and the results section on acetic acid.
7. A. Konstantas et al., *Environmental impacts of chocolate production and consumption in the UK*, Food Research International (2018), [doi:10.1016/j.foodres.2018.02.042](https://doi.org/10.1016/j.foodres.2018.02.042), [accepted manuscript](https://pure.manchester.ac.uk/ws/portalfiles/portal/65560111/Environmental_impacts_of_chocolates.pdf). Table 2 for electricity, Table 4 for losses. Rights retained: facts only. Its background data come partly from licensed databases, and none of those are used here.
8. [US 5,460,840 A](https://patents.google.com/patent/US5460840A/en), *Chocolate conching*, description of Figures 3, 5 and 6. Legal status not checked.
9. K. A. Boakye-Yiadom et al., *Environmental Performance of Chocolate Produced in Ghana Using Life Cycle Assessment*, [Sustainability 13(11) (2021) 6155](https://doi.org/10.3390/su13116155), **CC BY 4.0**. Table 6, chocolate manufacturing rows.
10. Barry Callebaut, [news release of 5 February 2026](https://www.barry-callebaut.com/system/files/2026-02/Barry%20Callebaut%20Press%20Release%20-%20Masterplan%20Investments%20EN.pdf), page 1. Facts only.

**Scope pointer, no values used.** Ullmann's Encyclopedia of Industrial Chemistry, [Cocoa and Chocolate](https://doi.org/10.1002/14356007.a07_023.pub3), as identified by the issue. Licensed and proprietary, not accessed for this brief.

**Library records.** The files named above. Data under CC BY 4.0.
