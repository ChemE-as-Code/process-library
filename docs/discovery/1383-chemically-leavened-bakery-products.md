# Chemically leavened bakery products

**P3 discovery brief for [#1383](https://github.com/ChemE-as-Code/process-library/issues/1383)** under [#306](https://github.com/ChemE-as-Code/process-library/issues/306) and [#174](https://github.com/ChemE-as-Code/process-library/issues/174).

## Product and evidence

Count **one tonne of accepted, cooled wheat animal crackers** at the bakery gate, plain, unfilled and intact in sealed one-ounce packs. Weigh the food net of packaging. [Ferrero Professional, Keebler Animal Crackers](https://www.ferreroprofessional.com/us/en/products/keebler-cookies/keebler-animal-crackers-1oz) documents this pack format. Its ingredient declaration (item 07293, accessed 2026-12-31) lists baking soda and ammonium bicarbonate as leaveners. Release limits for moisture, breakage and seal integrity are **OPEN**, as is deployment of the specific line below at a named bakery.

Treat these as sweet cookies. The [#1384 yeast-leavened bread route](1384-yeast-leavened-bakery-products.md) requires sponge fermentation and proofing. Here the mixer incorporates air and both bicarbonates supply gas during baking. Omit yeast, proofing and slicing. Fermented saltines are outside this boundary.

## Route from receipt to dispatch

Select sheeting and cutting **ASSUMED** because the [open cookie study, §2.2.1](https://doi.org/10.1155/2024/3648845) demonstrates rolling and cutting a soda-only dough. Sheetability of the commercial whole-wheat dough with both leaveners remains **OPEN**. Continuous equipment and the following scale-up choices are **ASSUMED**.

1. Receive, screen and meter purchased whole-wheat and enriched [wheat flour](1121-wheat-flour-milling.md). Buy sugar, soybean oil with TBHQ, salt, sodium bicarbonate, ammonium bicarbonate, soy lecithin and natural flavours. The linked brief #1121 covers bread flour. The soft-wheat cookie grade specification remains **OPEN**. Include process water. Exclude milling, oil refining and ingredient manufacture.
2. Cream the fat phase with sugar, salt and soda, incorporate water, ammonium bicarbonate and other minor ingredients, then mix in flour. Sheet the dough, stamp animal shapes and return usable trim to sheeting. Record discarded trim separately.
3. Bake on a continuous band, then cool on a conveyor. The study baked at 205 °C for 10 minutes and cooled at room temperature. Belt speed, oven profile and cooling time for the smaller shaped pieces remain **OPEN**.
4. Inspect for breakage and colour, portion, seal in purchased moisture-barrier film, check weight and seals, and case-pack. Include film and cartons through dispatch. Exclude distribution and consumer disposal.

## Screening yield per tonne

Use only the control in [the study, §2.2.1 and Tables 1 and 4](https://doi.org/10.1155/2024/3648845). It uses refined flour and shortening and omits the commercial minor ingredients. The soda-only laboratory control omits the commercial ammonium bicarbonate, so neither the input table nor the measured loss represents the commercial leavening system. Its 100% sugar designation means the full control dose. Sugar is 130/225 = 57.8% on flour or 130/472.6 = 27.5% of wet dough.

Taking 49 mL water as 49 g **ASSUMED**, the batch weighs 472.6 g. The reported mean baking loss of 6.22% gives 472.6 × 0.9378 = 443.2 g baked. **ASSUMED** no additional cooling, handling or reject loss for this conversion. Multiply each charge in grams by 1,000 / 443.20428 to obtain kg per tonne of accepted cookies.

| Control input | kg charged per tonne |
| --- | ---: |
| Wheat flour | 507.67 |
| Sugar | 293.32 |
| Shortening | 144.40 |
| Added water | 110.56 |
| Salt | 4.74 |
| Sodium bicarbonate | 5.64 |

The 1,066.33 kg dough charge yields 1,000 kg cookies and 66.33 kg total loss. These input rates cannot establish finished mass fractions. In particular, flour brings moisture and soda reacts. For a discarded fraction r of cooled output, scale charges by 1/(1 − r) if all other yields hold. Actual recipe, net yield and rework rates are **OPEN**.

**Moisture check.** Table 2 of the same study reports 7.0% moisture for the baked control, or 70 kg water per tonne on a wet basis. Even if all 66.33 kg lost were water, the allowance for ingredient moisture and reaction water would be only 70 + 66.33 − 110.56 = 25.77 kg. CO₂ release reduces that allowance in the control. In a separate commercial balance, both NH₃ and CO₂ reduce the corresponding allowance. Incoming flour moisture and paired dough and cooled weights are **OPEN**. Verify these and measure commercial baking loss before sizing the oven.

## Other streams at the gate

- **Oven and cooler.** Track evaporated water and leavening gases separately. [USDA sodium bicarbonate review, p. 6](https://www.ams.usda.gov/sites/default/files/media/2025_TR-Sodium_Bicarbonate-Handling_508.pdf#page=6) describes heating soda without added acid. For 2 NaHCO₃ → Na₂CO₃ + CO₂ + H₂O, carbonate stays in the cookie. Reaction extent, residual moisture and the exhaust split are **OPEN**. For commercial dough, include NH₃, CO₂ and H₂O from NH₄HCO₃ → NH₃ + CO₂ + H₂O in the oven exhaust balance. The ammonium bicarbonate dose and any NH₃ abatement are **OPEN**.
- **Utilities and cleaning.** **ASSUMED** purchased electricity for drives, fans and packing, natural gas and combustion air for oven heat, and water and detergent for sanitation. Account separately for combustion exhaust, flour dust and washings to wastewater treatment. Metered demands and discharge loads are **OPEN**.
- **Waste.** Weigh screenings, unrecovered dough, crumbs, rejected packs and packaging scrap separately, separating food from wrappers. **ASSUMED** no saleable co-product or recovery credit pending evidence of a buyer and dispatch weights.

## Encyclopedia scope

[Gélinas, Kirk-Othmer, pub3, 2 April 2024](https://doi.org/10.1002/0471238961.0308051303082114.a01.pub3) identifies gas sources and leavening acids in its abstract. The issue cross-reference points to [Ullmann, Bread and Other Baked Products, pub3](https://doi.org/10.1002/14356007.a04_331.pub3), §10.3 for chemistry and §§16.1–16.2.1 for equipment and cookie forming. Full section review remains **OPEN**. Neither chapter supplies numerical inputs here.
