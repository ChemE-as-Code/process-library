# Bread production: sliced white pan loaf

**Defined brief for [#758](https://github.com/ChemE-as-Code/process-library/issues/758)** (parent tracker #174, priority P3). **Reference product: a sliced, bagged white pan loaf of 680 g at 36.4% whole-loaf moisture, made by the sponge-and-dough process.**

This is an unreviewed brief. It reserves no process ID; maturity and review are not assessed. Numbers in brackets such as [1] point to the source register. **ASSUMED** marks our own choices, *calculated* marks results worked out here, and **OPEN** marks what is still missing.

Three findings shape the model:

- **1 t of good bread takes about 635 kg of flour**, with 2% of the loaves rejected (*calculated*; the reject rate is **ASSUMED**).
- **Loaf moisture sets the yield.** Between 35% and 38% moisture, flour demand moves by about 5%. Ethanol and CO2 take only about 0.6% of the loaf mass, as a low estimate.
- **Oven energy is not settled.** Two records in one source differ by a factor of about seven, so both stay out of the balance.

## Reference product and boundary

| Item | Proposal | Status |
| --- | --- | --- |
| Functional unit | 1 t of saleable bread, net of bag, at the bakery gate | Choice |
| Loaf | White pan bread, 680 g net, sliced, in a closed plastic bag, at ambient temperature | **ASSUMED** |
| Whole-loaf moisture | 36.4%, crumb and crust together, at packing. **This is the balance basis** | Food composition value for commercial white bread [2a]. The record does not split crumb and crust; use for the whole loaf at packing is **ASSUMED** |
| Crumb moisture | **OPEN** for this loaf; not used in the balance | See the laboratory indication below |
| Whole-loaf moisture limit | At most 38% (at least 62% total solids) | US standard of identity [3] |
| Process | Sponge and dough, with 65% of the flour in the sponge | [1], Table 2-1, p. 2-3 |
| Scale | One large US bread bakery: up to 300,000 lb/day, or 136 t/day, over many varieties | [1], p. 2-2; conversion *calculated*. The size of one line is **OPEN** |

**Crumb and whole-loaf moisture are not interchangeable.** The crust dries in the oven, so the crumb is wetter than the loaf average. One laboratory study measured 45.0% in the crumb and 17.8% in the crust, 2 h after baking. After one day at 25 °C the values were 44.0% and 27.2%, as water moved into the crust ([10], Table 5, control bread).

Those loaves were made from 280 g of dough with 7.5% chickpea flour in the flour blend, so the values only show the size of the difference. They are not a specification for the reference loaf. Using 45% in place of 36.4% would overstate the water left in the bread and understate the flour demand.

US rules define the product because the recipe is a US one. Other countries set other limits.

**Inside:** receipt of flour and ingredients, mixing, fermentation, dividing, proofing, baking, depanning, cooling, slicing and bagging. **Outside:** wheat milling and ingredient manufacture (upstream), and distribution, retail and unsold bread returned from shops (downstream).

**The route is industrial.** In 1992 about half of US white pan bread was made by sponge and dough ([1], p. 2-4). A current share is **OPEN**.

## Process steps

Temperatures and times are from [1], at the pages given.

1. **Sponge.** Part of the flour and water is mixed with all the yeast, then fermented for about 4.5 h (range 3.5–5 h; pp. 2-4 to 2-5).
2. **Dough.** The sponge returns to the mixer with the remaining ingredients. It then rests for at most 45 min (p. 2-5).
3. **Make-up.** Dough is divided, rounded, rested for 4–12 min, moulded and panned (p. 2-7).
4. **Final proof.** 55–65 min (p. 2-7), mostly at 41–43 °C (p. 2-9).
5. **Baking.** About 26 min in zones that reach 238 °C (460 °F; p. 2-7). The loaf is done when its centre reaches 90–94 °C (p. 2-14). Ovens are of tunnel, lap or spiral type, and 85–90% are fired directly with gas (p. 2-9).
6. **Cooling, slicing, bagging.** Cooling runs on spiral or looped conveyors (pp. 2-11 to 2-14). Cooling time and slicing temperature are **OPEN**.

**Main variant: no-time dough.** Intensive mixing replaces bulk fermentation. It needs 0.5–1.0 points more yeast and 1.0–2.0 points less sweetener, in baker's percent ([1], p. 2-6). The Chorleywood process named in #758 is of this kind. Its mixing energy is **OPEN**.

## Recipe and dough solids

Amounts are per 100 kg of flour, from the representative formula in [1], Table 2-1.

| Ingredient | kg | Solids taken here | Solids, kg |
| --- | ---: | --- | ---: |
| Flour | 100.00 | 86.6% [2b] | 86.60 |
| Water | 64.00 | 0 | 0.00 |
| Yeast | 2.75 | 31%, compressed yeast [2c]; the form is **ASSUMED** | 0.85 |
| Salt | 2.10 | 100%, **ASSUMED** | 2.10 |
| Sweetener | 7.25 | Stated as solids [1] | 7.25 |
| Shortening | 2.30 | 100%, **ASSUMED** | 2.30 |
| Improver and other minors | 3.95 | 100%, **ASSUMED** | 3.95 |
| **Dough** | **182.35** | 56.5%, *calculated* | **103.05** |

"Improver and other minors" adds up six lines of the source: 2.0 dairy blend, 0.5 yeast food, 0.5 emulsifier, 0.5 dough strengthener, 0.25 protease and 0.2 preservative, which is 3.95. The source marks everything below salt as optional. Its additives need a check against current food law before use.

## Fermentation loss

Yeast turns sugar into ethanol and CO2. Reference [1] gives 49 kg ethanol, 47 kg CO2 and 4 kg other products per 100 kg of sugar (p. 2-15). It also gives an equation for the oven's volatile organic emission, which [4] recommends too. With no yeast added after the sponge (p. 2-20):

- E = 0.95 × yeast + 0.195 × time + 1.90, in lb per short ton of bread, with yeast in baker's percent and time in hours.
- Time is 4.5 h sponge + 0.75 h rest + 0.13 h intermediate proof + 1.0 h final proof = 6.4 h. The choice within the ranges above is **ASSUMED**.
- E = 0.95 × 2.75 + 0.195 × 6.4 + 1.90 = 5.76 lb/ton = **2.88 kg/t** (*calculated*).

All of it is taken as ethanol, the main component (p. 1-2). CO2 then follows as 2.88 × 47 / 49 = **2.76 kg/t**, from 5.9 kg of sugar.

**This is a low estimate of the fermentation.** Ethanol that stays in the bread, and the sugar and CO2 that go with it, are not counted. More than 90% of the emission comes from the oven ([1], p. 2-16); the rest is not added. Tests on 16 ovens gave 0.6–14.0 lb of ethanol per ton of bread ([1], p. 1-3), so the result lies in the measured range.

## Screening balance

*Calculated* from dry solids. Bread at 36.4% moisture holds 636.0 kg of solids per tonne. Adding the 5.64 kg lost as ethanol and CO2 gives 641.6 kg of dough solids. Divided by 1.0305 kg of solids per kg of flour, this is 622.6 kg of flour. Water loss closes the total mass.

| kg | Per t of baked bread, in | Out | Per t of good bread, 2% rejects, in | Out |
| --- | ---: | ---: | ---: | ---: |
| Flour | 622.6 | | 635.3 | |
| Water | 398.5 | | 406.6 | |
| Yeast, compressed | 17.1 | | 17.5 | |
| Salt | 13.1 | | 13.3 | |
| Sweetener solids | 45.1 | | 46.1 | |
| Shortening | 14.3 | | 14.6 | |
| Improver and other minors | 24.6 | | 25.1 | |
| Good bread | | 1,000.0 | | 1,000.0 |
| Rejected bread | | 0.0 | | 20.4 |
| **Water evaporated** | | **129.7** | | **132.4** |
| Ethanol | | 2.9 | | 2.9 |
| CO2 | | 2.8 | | 2.8 |
| **Total** | **1,135.3** | **1,135.4** | **1,158.5** | **1,158.5** |

The 0.1 kg gap is rounding. Closure follows from the method, so it does not validate the inputs. The balance leaves out:

- pan oil, dusting flour, slicing crumbs and lost dough, whose amounts are **OPEN**;
- the bag, whose mass is **OPEN**;
- the small amount of water that sugar and starch take up when they split.

**Water loss is 11.4% of the dough and the total loss is 11.9%.** This covers fermentation, proofing, baking and cooling together. The split between oven and cooler is **OPEN**.

Independent checks:

- **Bake loss.** Pilot-plant loaves went from 450 g of dough to 400 g, a loss of 11.1% ([5], section 5.2). Recipe and loaf size differ from ours.
- **Sodium.** The salt gives 0.51 g of sodium per 100 g of bread (13.08 kg/t × 39.3%). Commercial white bread has 0.49 g [2a].
- **Protein.** Flour and yeast give 7.6%, against 8.9% in [2a]. Dairy protein is not counted, and the gap is not resolved.

**Whole-loaf moisture is the value to measure first:**

| Whole-loaf moisture | Flour, kg/t baked | Water evaporated, kg/t baked | Total loss from dough |
| --- | ---: | ---: | ---: |
| 35.0%, **ASSUMED** | 636.2 | 154.5 | 13.8% |
| **36.4%** [2a] | **622.6** | **129.7** | **11.9%** |
| 38.0%, US limit [3] | 607.1 | 101.4 | 9.7% |

## Rejected and returned bread

These are two different flows:

| Flow | Evidence | Treatment here |
| --- | --- | --- |
| **Rejects** at the bakery: loaves that fail the quality check | Production-section losses of 1.56% and 1.85% of goods produced, 2017 and 2018, in a survey of 48 Polish firms ([6], Table 2) | **2% of baked mass, ASSUMED**, leaving after cooling at loaf moisture |
| **Returns** from shops | Total bread losses of 10.4–13.4% of production at three bakeries making 8–45 t/day; these include returns ([7], section 3.1) | Outside the boundary, but they raise the bread that must be made per tonne eaten |

The survey covers all bakery goods and mostly micro and small firms, so 2% is a placeholder for a plant value. At 5% rejects (**ASSUMED**), flour rises to 655.4 kg and rejects to 52.6 kg per tonne of good bread (*calculated*).

**The balance puts all inputs on the good bread.** Whether rejects should carry a share is left **OPEN**, because it depends on where they go. In the survey, 52% (2017) and 68% (2018) of production-section losses went to animal feed ([6], section 3.3). A future entry would follow [`docs/system-model.md`](../system-model.md):

| Route for rejects | Rule in the system model |
| --- | --- |
| Sold as a feed co-product | Section 2: mass or economic allocation, by the price ratio. Prices are **OPEN** |
| Sent to material or energy recovery, including a by-product sold for use | Section 3: cut-off, with no burden and no credit |
| Treated without recovery | Section 3: treatment stays with the bread |
| Reworked into new dough | Internal loop, no allocation. The safe share is **OPEN** |

Sections 2 and 3 can both apply to bread sold as feed. The entry must state which one it uses and why.

## Heat and electricity

**No value is selected.** The table converts the bread-and-rolls record in [8], Table 3, p. 6 (1 Btu/lb = 2.326 kJ/kg). The source calls its figures representative, not absolute, and adapts them from a 2003 study that we did not read.

| Per t of product | Btu/lb [8] | GJ/t | kWh/t |
| --- | ---: | ---: | ---: |
| Oven fuel | 1,533.3 | 3.57 | 991 |
| Steam, all steps | 582.1 | 1.35 | 376 |
| Electricity | 517.6 | 1.20 | 334 |

**The same report has a much lower record.** A roll bakery measured 205.2 Btu of oven fuel per lb of **dough** ([8], Table 2). At our 1,135 kg of dough per tonne, that would be 0.54 GJ/t of bread (*calculated*), about one seventh of the value above. Rolls are not loaves, so this only shows the spread.

That table also needs care. It lists 125.0 Btu/lb of steam under baking, but its percentage column only fits if this steam belongs to proofing: (125.0 + 6.8) / 516.7 = 25.5%, the share printed for proofing.

**Minimum oven heat, *calculated*:**

- Warming 1,135 kg of dough from 40 to 92 °C at 2.8 kJ/(kg K): 0.165 GJ. All three inputs are **ASSUMED**, guided by the proof and centre temperatures above.
- Evaporating 129.7 kg of water at 2,256 kJ/kg [9]: 0.293 GJ. Taking all of it in the oven is **ASSUMED** and too high, since some water leaves in proofing and cooling.
- Total: **0.46 GJ/t, or 127 kWh/t**. Pans, crust heating, exhaust air and wall losses are left out.

The two records are 1.2 and 7.8 times this heat. The low one leaves little room for losses and the high one implies very large losses. **Oven fuel stays OPEN** until a metered figure for one pan-bread line is found, with product, period and boundary stated.

## Emissions and hazards

- **Ethanol to air:** 2.9 kg/t before any control (*calculated* above). About 23 US ovens had emission control in 1992 ([1], p. 1-2). Removal by catalytic or regenerative oxidisers in current plants is **OPEN**.
- **CO2 from fermentation** is biogenic. CO2 and NOx from the oven follow the fuel, so they are **OPEN**.
- **Wastewater and cleaning:** **OPEN**.
- **Hazards: not assessed.** A future entry must cover flour dust (explosion and breathing), ethanol vapour and burner safety in ovens, allergens, and the use of additives.

## Library interfaces

| Input or output | Library link | Gap |
| --- | --- | --- |
| Wheat flour | #1121 | `lci/open/coverage/candidates.yaml` lists it as uncovered; it is the largest input |
| Baker's yeast | #1269 | `lci/mappings.yaml` has a screening proxy, `yeast-purchased`, with **ASSUMED** inputs. Its dry or cream basis must be matched to compressed yeast |
| Sugar; shortening | #1160; #804 | The kind of sweetener is **OPEN** |
| Steam for fermentation and proofing | `utility-steam-ng-boiler`, saturated at 11 bar(a) | Amount **OPEN**. Direct steam into dough rooms needs food-grade quality |
| Natural gas for the oven | Burned in the oven, not taken from the boiler | Amount **OPEN** |
| Electricity | Grid supply | Amount and split **OPEN** |
| Other bakery goods | [#1384 yeast-leavened](1384-yeast-leavened-bakery-products.md), #1383 chemically leavened | Share mixing and oven blocks; recipes and energy do not carry over |

## Open points

1. Metered oven fuel, steam and electricity for one pan-bread line, with its output.
2. Whole-loaf moisture and crumb moisture at packing, each measured separately, with dough scaling weight and cooled weight, from the same line.
3. Split of the water loss between proofing, oven and cooling.
4. Reject rate at the bakery, separate from returns, and the route and price of rejects.
5. A current recipe: the one used dates from 1992 and its additives may have changed.
6. Bag mass, pan oil, crumbs, dough scrap, and water for cleaning.
7. Ethanol left in the bread, to close the sugar balance.

**Next deliverable:** a block flow diagram and stream table for one line, with a dough-to-loaf solids balance and an oven heat balance that includes exhaust air. Items 1 and 2 come first.

## Source register

All sources were accessed on 2026-12-28.

1. US Environmental Protection Agency, *Alternative Control Technology Document for Bakery Oven Emissions*, EPA-453/R-92-017, December 1992, [EPA file](https://www3.epa.gov/ttnchie1/ap42/ch09/related/rel_c09s0906.pdf), read as its Internet Archive copy. Chapters 1 and 2. US Government report; Table 2-1 cites an outside source, so its amounts are regrouped and restated as facts.
2. US Department of Agriculture, [FoodData Central](https://fdc.nal.usda.gov/), SR Legacy: (a) 174924 commercial white bread, (b) 168896 white bread flour, enriched, 13.4% water, (c) 175042 compressed baker's yeast, 69.0% water. Public domain. Food composition averages, not plant data.
3. US Code of Federal Regulations, [21 CFR 136.110(a)](https://www.ecfr.gov/current/title-21/section-136.110). Public domain. The eCFR flags an amendment, 91 FR 65060 of 13 October 2026, from a rule on salt substitutes; its text was not read.
4. US Environmental Protection Agency, [AP-42, section 9.9.6, Bread Baking](https://www.epa.gov/sites/default/files/2020-10/documents/c9s09-6.pdf), February 1997. US Government work.
5. Stadler et al., [Toxins 2019, 11, 317](https://doi.org/10.3390/toxins11060317), CC BY 4.0. Section 5.2. Pilot plant.
6. Goryńska-Goldmann et al., [Agriculture 2021, 11, 19](https://doi.org/10.3390/agriculture11010019), CC BY 4.0. Sections 2.3, 3.1 and 3.3, Table 2. Declared values, not measurements.
7. Goryńska-Goldmann et al., [Agriculture 2021, 11, 936](https://doi.org/10.3390/agriculture11100936), CC BY 4.0. Section 3.1. Mass-balance monitoring at three bakeries.
8. Masanet, Therkelsen and Worrell, [LBNL-6112E](https://eta-publications.lbl.gov/sites/default/files/baking_guide_final_28dec2012c.pdf), December 2012, section 2, Tables 2 and 3, pp. 5–6. US Government-funded laboratory report; no open licence is stated, so only single facts are used.
9. Latent heat of water at 100 °C from IAPWS-95 (Wagner and Pruß, 2002; not read here), computed with the Python package `chemicals` 1.5.2 (MIT) as vapour minus liquid enthalpy at saturation: 2,675.6 − 419.2 = 2,256.4 kJ/kg.
10. Nouska et al., [Foods 2023, 12, 3112](https://doi.org/10.3390/foods12163112), CC BY 4.0. Sections 2.7, 2.8 and 3.9, Tables 2 and 5. Laboratory bread; only the control made with baker's yeast is used.

**Named in #758, not used for values:** [Ullmann's chapter](https://doi.org/10.1002/14356007.a04_331.pub3) (all rights reserved, not read), Agribalyse (a lead only), and the Grupo Bimbo report and Rademaker page (company publications, not read).

**Library records:** the files named above, as of this brief. Data under CC BY 4.0.
