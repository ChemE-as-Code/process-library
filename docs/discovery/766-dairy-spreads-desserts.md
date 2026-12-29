# Dairy spreads and desserts: dulce de leche

**Defined brief for [#766](https://github.com/ChemE-as-Code/process-library/issues/766)** (parent tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174), priority P3). The issue names two variants, which stay apart here:

- **Formulated dairy dessert: the reference case, sized below.** The named product is **dulce de leche** (*doce de leite* in Brazil): milk and sugar boiled down to a brown paste.
- **Emulsified dairy spread: described, not sized.** No plant evidence for a dairy spread was found, see [below](#second-variant-dairy-spread).

This is an unreviewed brief. It reserves no process ID and claims no tier or maturity. Numbers in brackets such as [1] point to the source register. **ASSUMED** marks our own choices, *calculated* marks results worked out here, and **OPEN** marks what is missing.

## Result in brief

- **1 t of dulce de leche takes 2,458 kg of whole milk and 492 kg of sugar.** This uses an industrial recipe [3] and the mean loss of 11.8% measured over 37 industrial batches [2].
- **1,818 kg of water boil off per tonne.** No water is added: all of it comes with the milk.
- **The pan needs 5.1 GJ/t of heat, or 2.4 t of steam.** That is 1.30 kg of steam per kg of water boiled off, inside the 1.1–1.3 kg reported for open pans [3].
- **One factory reports 16.7 GJ/t of firewood heat** [1], 2.2 times the fuel calculated here. The gap is **OPEN**.
- **The same factory's milk and sugar figures do not fit its output.** They hold too few solids for a legal product, so they serve as a comparison and not as the recipe.

## Why dulce de leche

The maintainer asked for a named dessert first, with industrial evidence for that product. Dulce de leche has it, in openly licensed sources:

| Evidence | What it gives |
| --- | --- |
| Factory in Viçosa, Brazil, average month in the first half of 2021 ([1], pp. 3–8) | **158.4 t of dulce de leche a month**, with milk, sugar, electricity, firewood, water, cleaning agents and packaging for this product |
| 37 industrial batches, Brazil ([2], pp. 181–182) | **Yield 88.2% ± 3.3%**, and where the product is lost |
| Industrial practice in South America ([3], pp. 4–13; [4], pp. 2–8) | Recipe, equipment, temperatures, steam use |

Source [1] calls the product "a dessert made by boiling milk and sugar" (p. 3). It names the town but not the company. Laticínio Viçosa, in the same town, says that it makes more than 115 t a month [6]. Whether it is the factory in [1] is **OPEN**.

**Other industrial desserts, not sized**

| Producer | Evidence | Missing |
| --- | --- | --- |
| Eurodesserts, Belgium, named in #766 | Makes custard and mousse in plastic cups, by ultra-high-temperature treatment and aseptic filling [7]. A supplier describes a line with coil heat exchangers, tested on its custard [8] | Recipe, tonnage, energy |
| Limelco, Belgium, same group | A permit decision describes a department that makes desserts, fills cans and sterilises them ([9], p. 26) | Dessert tonnage and energy: the permit covers the whole dairy |
| Ambrosia, England | Permit for custard, semolina and rice pudding, 420,000 litres a day ([10], p. 2) | Recipe, split by product |

## Product and boundary

| Item | Reference case | Source |
| --- | --- | --- |
| Functional unit | 1 t of dulce de leche paste, packed, net of packaging | Choice |
| Water | 30.0 wt%, the legal maximum in Brazil and Mercosur | [4], pp. 2–3 |
| Milk fat | 7.2 wt% (limit: at least 6.0) | [3], Figure 1; [4], p. 2 |
| Protein | 7.2 wt% (limit: at least 5.0) | As above |
| Ash | 1.9 wt% with bicarbonate (limit: at most 2.0) | As above, *calculated* |
| Sucrose and lactose | 43.3 and 10.4 wt% | *Calculated* |
| Storage | Room temperature | [3], p. 7 |

Water at the limit gives the highest yield, which is what [2] advises (p. 183). A real plant needs a margin below it.

**Inside:** cold standardised milk, mixing, boiling down, cooling, filling, cleaning. **Outside:** raw milk, separation and pasteurising, sugar, packaging manufacture, wastewater treatment, distribution.

**How the neighbouring briefs differ**

- [Sweetened condensed milk](761-evaporated-condensed-milk.md) (#761) uses nearly the same milk and sugar, but is evaporated under vacuum and stays pale. **Dulce de leche needs hot, slow cooking**, because browning reactions between milk protein and sugar make its colour and taste ([3], pp. 13–14).
- [Butter and anhydrous milk fat](765-butter-anhydrous-milk-fat.md) (#765) and [margarine and shortening](804-margarine-shortening.md) (#804) are fat products. They matter for the spread, not for this case.

## Route

**Reference: batch boiling in open steam-jacketed pans.** It is the most common process in Brazil ([3], p. 8).

| Step | Operating value | Source |
| --- | --- | --- |
| 1. Mix whole milk, sugar and sodium bicarbonate | Milk at 5 °C (**ASSUMED**). Bicarbonate lowers acidity, so that the protein does not clump | [3], p. 2 |
| 2. Boil in the pan with constant stirring | Steam at 100–600 kPa (gauge or absolute not stated), stirrer at 72–80 rpm, 30 minutes to 4 hours. Pans hold 25–1,500 litres | [3], pp. 10–11 |
| 3. Stop at the end point | Above 66 °Brix. The product reaches at most **110 °C** | [3], p. 7; 110 °C from a 15 kg pan trial ([5], section 2) |
| 4. Cool and fill hot | **75–80 °C**, into cans or glass filled to the top | [3], p. 7 |
| 5. Store | Room temperature, 160–180 days | [3], p. 7 |

Many plants add the milk in portions. This limits foam and lets one pan process more than its own volume ([3], p. 11). There is **no separate pasteurising step** in this balance: the milk arrives pasteurised, and then boils for at least half an hour. Whether this is a validated kill step is not assessed here.

**Other route: vacuum evaporator first, pan last.** The mix is concentrated to 62–66 °Brix at 48–70 °C and then finished in the pan for 20–40 minutes ([3], pp. 13–14; [4], p. 7). It is common above 30,000 kg of milk a day ([3], p. 13). The reference case takes 17.7 t of milk a day (see [plant size](#plant-size)), so it stays with open pans. Which route the factory in [1] uses is **OPEN**.

## Recipe and water balance

**Basis**

- **Recipe:** 1,000 kg of milk and 200 kg of sucrose ([3], Figure 1). The milk holds 877.9 kg of water, 48.0 lactose, 33.0 fat, 33.0 protein and 8.1 ash.
- **Sodium bicarbonate:** 0.8 kg per 1,000 kg of milk, from the pan trial ([5], section 2: 12 g for 15 kg). It counts as solids, as in equation 1 of [2] (p. 181).
- **Yield:** 88.2% of the product that the solids could give ([2], p. 182). The rest is taken as finished product lost after boiling (**ASSUMED**). The source names transfers of milk, and above all from pan to filler, as the main losses.

**Calculation.** Solids: 122.1 + 200 + 0.8 = 322.9 kg. At 70% solids this gives 461.3 kg of product, and 461.3 × 0.882 = 406.9 kg in stock. All flows are then scaled by 1,000 / 406.9 = 2.458.

| kg per t of product | Total | Water | Fat | Protein | Lactose | Sucrose | Ash and bicarbonate |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Whole milk | 2,457.9 | 2,157.8 | 81.1 | 81.1 | 118.0 | 0 | 19.9 |
| Sucrose | 491.6 | 0 | 0 | 0 | 0 | 491.6 | 0 |
| Sodium bicarbonate | 2.0 | 0 | 0 | 0 | 0 | 0 | 2.0 |
| **Total in** | **2,951.4** | **2,157.8** | **81.1** | **81.1** | **118.0** | **491.6** | **21.9** |
| **Dulce de leche** | **1,000.0** | **300.0** | **71.5** | **71.5** | **104.1** | **433.6** | **19.3** |
| Product lost | 133.8 | 40.1 | 9.6 | 9.6 | 13.9 | 58.0 | 2.6 |
| Water boiled off | 1,817.6 | 1,817.6 | 0 | 0 | 0 | 0 | 0 |
| **Total out** | **2,951.4** | **2,157.7** | **81.1** | **81.1** | **118.0** | **491.6** | **21.9** |

Differences of 0.1 come from rounding. **The water boiled off is found by difference, so closure is not a check.** Water and carbon dioxide formed by browning and by the bicarbonate are ignored.

**Independent check on the yield.** The balance needs 2.46 kg of milk per kg of product. Source [3] gives about 2.5 litres per kg as a general figure (p. 7). The two agree within 5%, whatever the exact milk density.

**What moves the balance**

| Change | Milk, kg/t | Sugar, kg/t | Water boiled off, kg/t |
| --- | ---: | ---: | ---: |
| **Base case** | **2,458** | **492** | **1,818** |
| No loss | 2,168 | 434 | 1,603 |
| Same loss, but all of it before boiling | 2,458 | 492 | 1,603 |
| Product at 28% water | 2,528 | 506 | 1,902 |
| Milk solids of 12.21 g per 100 mL, not per 100 g | 2,536 | 492 | 1,896 |

The last row matters because [3] prints the milk solids both ways (p. 4). It uses a milk density of 1.0317 kg/L ([1], p. 7).

## The factory record, and why it is not the recipe

| Per t of product | Factory in [1], Table 4 | Reference case |
| --- | ---: | ---: |
| Whole milk, kg | 2,293 | 2,458 |
| Sugar, kg | 341 | 492 |
| Sugar per kg of milk | 0.149 | 0.200 |
| Solids in, kg | 621 | 794 |
| Solids needed at 30% water, no loss, kg | 700 | 700 |

The factory's solids are *calculated* with the milk of [3]. **They fall 79 kg short of a legal product, even with no loss at all.** One tonne would hold 37.9% water. With the loss of 11.8%, the inputs give only 782 kg.

The label points the same way. The product is listed with 10.0% protein ([1], Table 1), but 2,293 kg of milk at 3.3% protein brings only 76 kg, or 7.6%. Fat fits: at 3.0% in the milk ([1], p. 7) it is at most 6.9%, against 6.5% on the label.

Possible reasons, none confirmed: an ingredient that is not listed, such as glucose syrup ([4], p. 5, names it as usual) or milk powder; output or milk booked differently; or a wetter product, which [4] says is common with portioned filling of the pan (p. 7). This is **OPEN**. Until it is settled, the record sets the plant size and the utility comparison only.

## Heating and cooling

**Properties**

| Input | Value | Source |
| --- | --- | --- |
| Specific heat | Mix: 3.488 kJ/(kg K), mean from 5 to 100 °C. Product: 2.487 from 100 to 110 °C, 2.476 from 75 to 110 °C, 2.435 from 25 to 75 °C | Mass-weighted component equations: [11], equations 4 and 6 and table 2, p. 7, which restate Choi and Okos (1986; not read here). Bicarbonate counts as ash (**ASSUMED**) |
| Heat of evaporation | 2,256.5 kJ/kg at 99.97 °C and 101.325 kPa | [12] |
| Steam at 300 kPa absolute (**ASSUMED**, inside the range in [3] whether that is gauge or absolute) | 133.5 °C. Condensing heat 2,163.5 kJ/kg, steam enthalpy 2,724.9 kJ/kg | [12] |
| Condensate returned to the boiler | 87.5 °C, middle of 85–90 °C ([3], p. 10). 366.5 kJ/kg | [12] |

A measured heat capacity of industrial dulce de leche exists ([Barbosa et al., 2013](https://www.scielo.br/j/cta/a/HNZ5qrRJGvCLbQfkFVJgPdS/?lang=en)). Its page shows a non-commercial licence, so its values are not used.

**Pan heating per tonne of product**

| Step | Calculation | Heat to product, MJ | Steam, kg | Boiler heat, MJ |
| --- | --- | ---: | ---: | ---: |
| Heat the mix, 5 → 100 °C | 2,951.4 × 3.488 × 95 | 977.9 | 452.0 | 1,066.0 |
| Boil off water | 1,817.6 × 2,256.5 | 4,101.5 | 1,895.8 | 4,470.8 |
| Heat the product, 100 → 110 °C | 1,133.8 × 2.487 × 10 | 28.2 | 13.0 | 30.7 |
| **Total** | | **5,107.6** | **2,360.8** | **5,567.6** |
| **Total, kWh** | | **1,419** | | **1,547** |

Steam is heat divided by 2,163.5 kJ/kg. Boiler heat is steam times (2,724.9 − 366.5) kJ/kg.

Simplifications, all **ASSUMED**: the water leaves at 100 °C as if it were pure, and heat losses from the pan, the heat of dissolving sugar and the stirrer's work are zero.

**Check against practice.** 2,360.8 / 1,817.6 = **1.30 kg of steam per kg of water boiled off**. Open pans use 1.1–1.3 kg ([3], p. 13). The source does not say whether heating the mix is included.

**Steam pressure.** The steam must be hotter than the product, which ends at 110 °C. Saturated steam reaches 110 °C at 143 kPa absolute, so the jacket has to run above that. The source gives 100–600 kPa without saying gauge or absolute ([3], p. 10). As absolute pressure, its lower end is only 99.6 °C and could not finish the batch. As gauge pressure, the range is about 200–700 kPa absolute, and all of it can. The sensitivity therefore covers 200–700 kPa absolute:

| Jacket pressure, kPa absolute | Steam temperature, °C | Above the product at 110 °C, K | Condensing heat, kJ/kg | Steam, kg/t | kg of steam per kg of water boiled off |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 200 | 120.2 | 10.2 | 2,201.5 | 2,320 | 1.28 |
| **300 (reference)** | 133.5 | 23.5 | 2,163.5 | 2,361 | 1.30 |
| 600 | 158.8 | 48.8 | 2,085.8 | 2,449 | 1.35 |
| 700 | 165.0 | 55.0 | 2,065.8 | 2,472 | 1.36 |

*Calculated* with saturated steam from [12] and the same heat to the product, 5,107.6 MJ/t. **Pressure changes the steam need by less than 5% from the reference.** It matters more for boiling time: a smaller temperature difference transfers heat more slowly. Boiling time is not calculated here.

**Cooling per tonne of product**

| Step | Calculation | MJ | Taken up by |
| --- | --- | ---: | --- |
| Pan to filler, 110 → 75 °C | 1,133.8 × 2.476 × 35 | 98.3 | Cooling water, or further evaporation while the product cools ([2], p. 183). Split **OPEN** |
| Filled packs, 75 → 25 °C | 1,000 × 2.435 × 50 | 121.8 | Room air. No refrigeration |

**The cooling duty is only 4% of the heating duty.** Refrigeration is needed for the milk, not for the product. In [1], dulce de leche takes 4% of the site's ammonia (Table 3).

**Heat recovery.** The vapour from an open pan carries 4.1 GJ/t and is lost to the air. The vacuum route avoids most of this:

| Route, end of vacuum stage at 64 °Brix | Boiled off under vacuum, kg/t | Boiled off in the pan, kg/t | Steam, kg/t |
| --- | ---: | ---: | ---: |
| Open pan only | 0 | 1,818 | 1,999–2,363 |
| Vacuum evaporator, then pan | 1,757 | 61 | 243–606 |

*Calculated* with 0.1–0.3 kg of steam per kg of water in the evaporator and 1.1–1.3 kg in the pan ([3], p. 13). Total solids follow from °Brix by equation 3 of [2] (p. 182): 1.02 × 64 + 1.15 = 66.4%.

## Metered utilities, water and waste

Per tonne of product, from Table 4 of [1]. The site shares in Table 3 of [1] were estimated by the factory team, so these figures are **allocated, not sub-metered**.

| Item | Factory in [1] | Share of the site | Note |
| --- | ---: | ---: | --- |
| Heat from firewood | 16,669 MJ (1.77 m³) | 70% | Fuel heat: volume × 9,430 MJ/m³ ([1], p. 7) |
| Electricity | 361 kWh | 64% | Not split by use |
| Cleaning and other tap water | 2.65 m³ | 25% | The table prints kg. Read as m³, because wastewater has the same number in m³ |
| Wastewater | 2.65 m³ | 25% | Load not given |
| Nitric acid | 1.42 kg | 25% | Strength not given |
| Sodium hydroxide | 0.95 kg | 25% | Strength not given |
| Packaging: cans, cardboard, polyethylene film | 78.5, 14.3 and 13.7 kg | 100%, 60% and 70% | The source says "tin". Read as tinplate (**ASSUMED**) |

**Heat: factory against calculation.** At a boiler efficiency of 75% (**ASSUMED**), the pan needs 5,568 / 0.75 = 7,423 MJ of fuel per tonne. **The factory reports 2.2 times as much.** Hot water for cleaning, steam leaks, lost condensate, wet wood, a lower efficiency or the 70% share could explain it. A steam meter on the pans would settle this. Until then, take 7.4 GJ/t as the calculated need and 16.7 GJ/t as the one reported plant value.

**Water in total**

| Flow | kg/t | Goes to |
| --- | ---: | --- |
| Water in the milk | 2,158 | 300 in the product, 40 in lost product, 1,818 to the air |
| Steam | 2,361 | Condensate. Many plants reuse it for the boiler or for cleaning ([2], p. 180) |
| Cleaning and other water | 2,650 | Wastewater |

**Lost product is the main waste.** The 134 kg/t hold 94 kg of solids, with 58 kg of sucrose and 9.6 kg of fat. If all of it reached the 2.65 m³ of wastewater, that would add 35 kg of solids per m³. The real split between drain, animal feed and rework is **OPEN**.

## Plant size

| Item | Value |
| --- | ---: |
| Output, from [1] | 158.4 t/month (1.9 kt/a) |
| Operating time (**ASSUMED**) | 22 days of 16 hours a month |
| Product | 450 kg/h |
| Milk | 1,106 kg/h (17.7 t/day) |
| Water boiled off | 818 kg/h |
| Steam | 1,062 kg/h |

At 8 hours a day, all hourly rates double. The mix is 21.3 t/day, or about 14 full charges of a 1,500-litre pan at 1 kg per litre (**ASSUMED**). Portioned filling needs fewer.

## Second variant: dairy spread

**Not sized.** The dairy spread needs its own plant evidence, and none was found.

| Source | What it shows | Why it is not enough |
| --- | --- | --- |
| Kirkby Creamery, England, permit of 2014 ([13], p. 2) | An industrial line that blends, pasteurises, chills and packs spreads | The permit describes mainly **vegetable fat spreads**. It does not establish a dairy-spread route |
| Aurivo, Ireland [14] | A half-fat butter is on sale | A retail listing gives no plant, route or tonnage |
| US patent 4,307,125 [15] | One recipe for a spread made from cream | A patent example, not a plant record |

**What defines the product.** A dairy spread is a water-in-oil emulsion whose fat is milk fat. In the EU, half-fat butter has 39–41% milk fat. Outside the reserved fat ranges, the name is "dairy spread X%" ([16], Appendix II, part A). Added vegetable fat makes it a blend, which is a different product.

**How it differs from the dessert.** Fat is the continuous phase, so chilling and fat crystallisation in a scraped-surface cooler take the place of boiling down. The water balance is set by the recipe and not by evaporation.

**Needed before sizing:** a plant that makes a dairy spread, with its recipe, fat and water content, pasteurising and chilling temperatures, throughput, losses, and metered energy.

## Library interfaces

| Flow | Library link | Gap |
| --- | --- | --- |
| Whole milk, 3.3% fat | [Market milk and cream](760-market-milk-cream.md) (#760) | Brief only |
| Sucrose | `sucrose` in `lci/mappings.yaml` | No process entry |
| Sodium bicarbonate | `sodium-bicarbonate-1` | Food grade not checked |
| Steam | `utility-steam-ng-boiler` | The factory burns firewood |
| Wastewater | `utility-wwtp` | High sugar load |
| Vacuum evaporation | [Evaporated and condensed milk](761-evaporated-condensed-milk.md) (#761) | Brief only |

## Hazards

**Not assessed.** A later entry must cover at least steam jackets under pressure, burns from hot sticky product, foam boiling over, nitric acid and caustic soda for cleaning, wood smoke, and milk as an allergen. Food safety needs its own study.

## What does not close

1. **The factory's solids balance:** 79 kg/t short, before any loss.
2. **The factory's heat:** 2.2 times the calculated need, with no steam meter behind it.
3. **One consistent plant.** Recipe, yield and utilities come from three sources. No single factory gives all of them.
4. **Loss:** where it occurs, and what happens to the lost product.
5. **Electricity by use, wastewater load, operating hours.**
6. **The dairy spread:** no plant evidence.

**Next deliverable:** a block flow diagram with a stream table for one 450 kg/h open-pan line, and the vacuum route as an option. A batch record with milk, sugar, all other ingredients, product mass, water content and condensate would settle items 1 to 3.

## Source register

Sources [1] to [12] were accessed on 2026-12-29, the others on 2026-12-28. Only single facts are used, in our own form.

| No. | Source and location | Reuse terms | Used for |
| --- | --- | --- | --- |
| 1 | L. d. L. C. d. Santos, N. d. S. Renato, T. J. Florindo, A. P. Rosa and A. C. Borges, [*Life Cycle Assessment of Dairy Products: A Case Study of a Dairy Factory in Brazil*](https://doi.org/10.3390/su14159646), Sustainability 2022, 14, 9646, MDPI. Table 1 (p. 4), Table 3 (p. 7), Table 4 (p. 8). Its ecoinvent-based results are not used | CC BY 4.0 | Output, metered inputs |
| 2 | A. C. P. de Oliveira, S. M. Pinto, A. F. Carvalho, P. Schuck, Í. T. Perrone and L. R. Abreu, [*Parâmetros industriais da produção de doce de leite*](https://doi.org/10.14295/2238-6416.v71i3.540), Revista do Instituto de Laticínios Cândido Tostes 2016, 71(3), 179–185 | CC BY 4.0 | Yield, solids from °Brix |
| 3 | R. Stephani, J. Francisquini, Í. T. Perrone, A. F. de Carvalho and L. F. C. de Oliveira, [*Dulce de Leche—Chemistry and Processing Technology*](https://doi.org/10.5772/intechopen.82677), in Milk Production, Processing and Marketing, IntechOpen, 2019. Chapter pages | Creative Commons Attribution | Recipe, route, steam use |
| 4 | C. B. dos A. Pinto, U. Schwarzenbolz, T. Henle, A. F. Wolfschoon-Pombo, Í. T. Perrone and R. Stephani, [*Doce de Leite Production: An Overview of the Different Industrial Production Technologies*](https://doi.org/10.3390/dairy6020010), Dairy 2025, 6(2), 10, MDPI. It restates Brazilian Ordinance 354 of 1997 and Mercosur Resolution GMC 137/96, which were not read here | CC BY 4.0 | Legal limits, routes |
| 5 | J. d'A. Francisquini, J. P. F. Pereira, M. da S. Pinto, A. F. Carvalho, Í. T. Perrone and P. H. F. da Silva, [*Evolution of soluble solid content and evaporation rate curves during the manufacture of dulce de leche*](https://doi.org/10.1590/fst.26617), Food Science and Technology 2019, 39, 78–82. Trials with 15 kg of milk | CC BY 4.0 | Bicarbonate dose, end temperature |
| 6 | Funarbe, [*Doce de Leite Viçosa chega à maior feira de importações da China*](https://funarbe.org.br/2026/11/10/doce-de-leite-vicosa-chega-a-maior-feira-de-importacoes-da-china/), 10 November 2026 | Company page, no open licence. Not used in the balance | Commercial evidence |
| 7 | The Dairy Food Group, [Eurodesserts](https://thedairyfoodgroup.com/en/eurodesserts/) and [Long-life custard and rice pudding](https://thedairyfoodgroup.com/en/long-life-custard-and-rice-pudding/) | Company pages, no open licence. No numerical input | Commercial evidence |
| 8 | Tetra Pak, [*Successful trials lead to easy scale up for European dessert manufacturer*](https://www.tetrapak.com/insights/cases-articles/easy-scale-up-dessert-manufacturer) | Company page, no open licence. No numerical input | Commercial evidence |
| 9 | Flemish Minister for the Environment, [decision on Limelco, Zonhoven](https://gpbv.omgeving.vlaanderen.be/api/view/vergunningsbesluiten/bestand?uniekeSleutel=e408d12e-b7a1-4aeb-ba5d-f10a40d9078e), file OMV/2021080828, 2023. PDF pages | Official act, no copyright under Belgian law (Code of Economic Law, art. XI.172 § 2) | Commercial evidence |
| 10 | Environment Agency, Ambrosia Creamery, [variation notice EPR/EP3334KC/V005](https://assets.publishing.service.gov.uk/media/6502f272702634000d89b855/Variation_Notice_EP3334KC-V005.pdf), September 2023. PDF pages | [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/) | Commercial evidence |
| 11 | M. E. Castell-Perez, [*Freezing of Food*](https://doi.org/10.21061/IntroBiosystemsEngineering/Freezing_Food), Introduction to Biosystems Engineering, 2020 | CC BY 4.0 | Specific heats |
| 12 | C. Bell and contributors, Python package [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2, functions `iapws95_Tsat`, `iapws95_Psat` and `iapws95_properties` in `chemicals.iapws`. Method: IAPWS-95, by Wagner and Pruß (2002; not read here) | MIT | Water and steam |
| 13 | Environment Agency, Kirkby Creamery, [permit EPR/VP3234NX](https://assets.publishing.service.gov.uk/media/5a7e00e0e5274a2e8ab4535f/Permit.pdf), 2 June 2014. PDF pages | As [10] | Spread, evidence gap |
| 14 | Aurivo, [Consumer foods](https://www.aurivo.ie/consumer-foods/) | Company page, no open licence. No numerical input | Spread, evidence gap |
| 15 | US 4,307,125, *Low fat butter-like spread*, 1981, Gay-Lea Foods Co-operative, [scan](https://patentimages.storage.googleapis.com/pdfs/US4307125.pdf), col. 5 | The [US Patent and Trademark Office](https://www.uspto.gov/terms-use-uspto-websites) states that patent text is typically not subject to copyright, apart from marked parts. No values used | Spread, evidence gap |
| 16 | [Regulation (EU) No 1308/2013, Annex VII](https://www.legislation.gov.uk/eur/2013/1308/annex/VII), Appendix II, part A. Read as the UK-hosted copy | EU texts are free to reuse under Decision 2011/833/EU | Spread, names and fat limits |

**Not used for values:** the [Ullmann chapter](https://doi.org/10.1002/14356007.a16_589.pub3) named in #766 (all rights reserved, not read).
