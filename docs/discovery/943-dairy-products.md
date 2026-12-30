# Spray-dried non-dairy coffee creamer

**Unreviewed discovery brief for [#943](https://github.com/ChemE-as-Code/process-library/issues/943) under [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** No process ID is reserved. Calculation maturity and review are **not assessed**.

## Answer

Read “Dairy Products” as **imitation dairy**, following the title of the originating encyclopedia record (5). Select regular powdered coffee whitener made with vegetable fat. Santos Premium Krimer markets a regular grade with 28–35% fat for coffee and tea (1). Its production equipment includes spray dryers (2).

The estimated dryer load is **625 kg of water per tonne of packed powder** at the assumed feed concentration below. Keep this at discovery priority P3 pending line data. Commercial production is documented, but the producer has not confirmed this balance.

## Boundary and product

Start with purchased glucose syrup, vegetable fat, sodium caseinate, emulsifiers, buffer salts and water (1, 3, 4). Caseinate comes from milk, so the trade description “non-dairy” does not imply a vegan product.

Prepare the aqueous phase, melt and disperse the fat with emulsifier, heat treat and homogenise the emulsion, then atomise into hot air and collect powder (4). Include cooling and bagging (ASSUMED finishing sequence). End at sealed industrial bags of creamer, measured as net contents. Moist exhaust, escaped fines and cleaning wastewater also cross the boundary. Exclude ingredient manufacture, bag manufacture, distribution and beverage preparation.

## Routes and demonstrated scale

| Candidate | Scale evidence | Decision |
| --- | --- | --- |
| Spray drying a formulated emulsion | Santos Premium Krimer, Sidoarjo, Indonesia, reported 80,000 t/year production capacity in April 2025 (1). This is producer nameplate across grades. Its technology page identifies spray drying (2). Actual output and the share of capacity for regular powder are OPEN. | Select the commercial route. |
| Soy isolate and caseinate blend in the same dryer route | The 1977 patent (4), Example I, reports formulation trials. Laboratory evidence only for this comparison, with no identified commercial line or annual output for the blend. | Use the drying endpoint as a sensitivity basis only. No soy substitution assumed. |

Liquid and frozen creamers stop at different saleable outlets. Imitation cheese and plant milks serve different uses. None is an alternative route to the specified powder. The conventional dairy products excluded as duplicates are listed below.

## Balance per tonne

Use a retained-solids basis. Take 30% fat in the powder (ASSUMED within the regular range in 1), 2.5% final moisture (ASSUMED transfer from the trial in 4) and 60% total solids in the emulsion (ASSUMED for screening). Count water in purchased syrup together with added water.

| Stream | kg per tonne | Status |
| --- | ---: | --- |
| Packed powder out | 1,000 | ASSUMED basis |
| Fat in, as retained fat | 300 | *calculated* from product fat fraction |
| Other dry matter in, as retained solids | 675 | *calculated* by difference after fat and 25 kg retained water |
| Water in emulsion | 650 | *calculated* from 975 × (1 / 0.60 − 1) |
| Emulsion to dryer, internal | 1,625 | *calculated* as 975 / 0.60 |
| Net water to exhaust | 625 | *calculated* as 650 − 25 |
| Gross purchases, individual nonfat ingredients, fresh make-up water | OPEN | Need recipe, syrup concentration and losses |
| Fines, rejects, cleaning water and effluent | OPEN | Need collection and wash records |
| Drying air, thermal energy, electricity and cooling water | OPEN | Need air states and metered duties |
| Bags and packaging waste | OPEN | Need pack specification |

**Closure residual** (*calculated*) = 300 + 675 + 650 − 1,000 − 625 = **0 kg/t**. This closes only the material associated with saleable powder. Gross plant closure and recovery remain OPEN. At 50% feed solids (ASSUMED sensitivity), the same calculation gives 950 kg/t evaporated, so a feed solids measurement matters for dryer sizing.

## Library overlap

Checked 2026-12-29.

| Location | Finding |
| --- | --- |
| `processes/` | No coffee whitener producer. `lactic-acid-1` consumes glucose syrup for fermentation. |
| `coverage.yaml` | No non-dairy creamer route. The glucose syrup references concern other products. |
| `chemicals/chemicals.yaml` | Glucose has a glucose syrup synonym. That identity alone cannot specify syrup solids composition. No creamer or sodium caseinate entry found. |
| `lci/mappings.yaml` | No dedicated creamer or caseinate mapping found. |
| [#760](760-market-milk-cream.md), [#761](761-evaporated-condensed-milk.md) | Market milk and cream, evaporated and condensed milk are liquid dairy outlets. |
| [#762](762-dairy-powders.md), [#763](763-powdered-infant-formula.md) | Skim and whole milk powders share drying operations. Infant formula shares formulation steps. Neither supplies a vegetable-fat coffee whitener. |
| [#764](764-cultured-dairy-products.md), [#765](765-butter-anhydrous-milk-fat.md), [#766](766-dairy-spreads-desserts.md) | Cultured dairy, butter and anhydrous milk fat, and dulce de leche have different product specifications and finishing operations. |

## Open points

Obtain a regular-grade production run with ingredient assays, feed solids, packed moisture, fines recycle and net bag weights. Match dryer heat and fan power to that run and allocate cleaning water and wastewater over the campaign. Confirm whether the line agglomerates the powder before cooling.

## Source register

1. Santos Premium Krimer, [producer report, 21 April 2025](https://santos-krimer.co.id/news-event/santos-premium-krimer/), regular grade, ingredients, location, packing and capacity.
2. Santos Premium Krimer, [production technology](https://santos-krimer.co.id/id/teknologi-id/), spray drying and wastewater treatment.
3. Santos Premium Krimer, [product range](https://santos-krimer.co.id/product/), vegetable oils for regular creamer.
4. [US4025659A](https://patents.google.com/patent/US4025659A/en), general preparation and Example I, trial ingredients and powder moisture.
5. [Ullmann, Dairy Products, Imitation](https://doi.org/10.1002/14356007.a08_239.pub2), licensed scope pointer only.
