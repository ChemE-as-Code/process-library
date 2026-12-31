# Yeast-leavened bakery products

**P3 discovery brief for [#1384](https://github.com/ChemE-as-Code/process-library/issues/1384)** under #306 and #174. Treat this candidate as a family with [#758, sliced white pan bread](758-bread-production.md) as its first product. Keep the recipe, yield and energy assessment in that brief. No additional process ID is proposed.

## Product and route

Count one tonne of accepted, cooled, sliced white bread in closed bags at the bakery gate. Weigh the bread net of packaging. The 680 g loaf and use of 36.4% whole-loaf moisture at packing are **ASSUMED** as in [#758](758-bread-production.md#reference-product-and-boundary). Measure crust and crumb together for yield.

Select **sponge and dough** because the US EPA documented both commercial white pan bread production and a matching formulation in [EPA-453/R-92-017](https://www3.epa.gov/ttnchie1/ap42/ch09/related/rel_c09s0906.pdf), chapter 2, pp. 2-3 to 2-14 (via [#758](758-bread-production.md#process-steps), direct file access **OPEN**). Historical industrial use is supported. A current named line matching this product and route remains **OPEN**.

1. Receive and meter ingredients. Ferment a sponge made with yeast and part of the flour and water. Return it to the mixer and add the remaining ingredients.
2. Rest the mixed dough, divide and round it, allow an intermediate rest, then mould and pan. Proof in the pan before baking.
3. Bake, remove the loaves from the pans, cool and inspect. Slice and bag accepted bread. Return empty pans within the line.

The bakery makes its own sponge and purchases yeast. A straight-dough line would omit the separate sponge stage. Frozen dough would leave before baking and require a freezing boundary. Rolls and fermented crackers need separate product specifications and loss data before using this balance.

## What crosses the bakery gate

The following accounting choices are **ASSUMED** for screening. The [bread balance](758-bread-production.md#screening-balance) covers dough ingredients and their products only.

| Stream | Treatment |
| --- | --- |
| Purchased ingredients | Receive white wheat flour from milling [#1121](1121-wheat-flour-milling.md), compressed baker’s yeast (#1269), water, salt, sweetener, shortening and minor ingredients including dairy blend and improvers. Exclude milling, yeast propagation and manufacture of other supplies. Bran and germ leave at the mill. |
| Supplies and utilities | Include bags, closures, pan oil, dusting flour, cleaning agents and wash water. Import electricity and steam and burn purchased natural gas in the oven. Include combustion air. Quantities are **OPEN**. |
| Product | Bags and closures leave with good bread. Exclude distribution, retail and returns from shops. |
| Air emissions | Track fermentation CO2, ethanol released during baking and water vapour separately from combustion products. [EPA AP-42 §9.9.6](https://www.epa.gov/sites/default/files/2020-10/documents/c9s09-6.pdf) addresses oven VOC estimation. Actual exhaust controls and residual emissions are **OPEN**. |
| Solid waste | Count discarded dough, crumbs, rejected loaves and packaging scrap separately. Weigh any internal rework before subtracting it from gross rejects. |
| Liquid waste | Include equipment and floor washings to wastewater treatment. Flow, organic load and treatment location are **OPEN**. |

**No saleable co-product is assumed.** [Goryńska-Goldmann et al. (2021), §3.3](https://www.mdpi.com/2077-0472/11/1/19) report feed use of production losses in Polish bakeries. That evidence does not establish a sale at the reference bakery. Obtain dispatch weights, destination and contract terms before classifying rejects as a feed co-product or recovery stream under the [system model](../system-model.md). Until then retain the production burden on good bread and give no recovery credit.

## Encyclopedia scope

- [Kirk-Othmer, Bakery Processes, Yeast-Leavened Products](https://doi.org/10.1002/0471238961.2505011916151420.a01.pub3), pub3, 2 April 2024. Crossref metadata checked 2026-12-31. Section-level review remains **OPEN**.
- [Ullmann, Bread and Other Baked Products](https://doi.org/10.1002/14356007.a04_331.pub3), pub3. The #1384 cross-reference points to §9 for route selection, §§10.2 and 10.4 for fermentation and gas retention, §§11–12 for proofing and baking, and §16.3 for crackers. Independent full-text review remains **OPEN**.

Neither encyclopedia supplies design values here.
