# Processed cheese: pasteurized process American cheese loaf

**Reference case proposed for [#749](https://github.com/ChemE-as-Code/process-library/issues/749)**: a sliceable block of pasteurized process American cheese in a 5 lb (2.27 kg) loaf, made from purchased Cheddar by direct-steam cooking, flash cooling and hot filling. Slices, cheese food and spreads are variants. The parent tracker is #174.

This is an unreviewed hand balance. No process ID, tier or maturity is claimed. Numbers in parentheses such as (1) point to the source register. Values without a source are **ASSUMED**, *calculated* here, or **OPEN**.

## Result in brief

One tonne of product needs about **922 kg of Cheddar**, 23 kg of emulsifying salt, 3 kg of salt and **70 kg of injected steam**, of which 18 kg flashes off again. The cooking duty is **167 MJ/t**. In this formulation the condensate supplies all the added water, and the product reaches 39.6% moisture against a limit of 40%. **Zero liquid water is a choice for the reference case, not a necessity**: the margin is 0.4 points, and any additional water requires recalculating the coupled balance of cheese, steam, flash vapour and moisture. The temperature and moisture of the cheese entering the cooker can use up that margin.

## Product and boundary

| Item | Reference case | Status |
| --- | --- | --- |
| Functional unit | 1,000 kg net of filled, chilled loaves | Choice |
| Package | 5 lb loaf, six per 30 lb case (2, section 1.4). *Calculated*: 441 loaves or 73.5 cases per tonne | Cited |
| Identity | Pasteurized process cheese, 21 CFR 133.169 (1a) | Cited |
| Moisture | At most 40% for a Cheddar-type blend (1a); the USDA purchase specification sets the same limit (2) | Cited |
| Fat in dry matter | At least 47% in all cases, and not below the minimum of the cheese used (1a), which is 50% for Cheddar (1b). USDA: at least 50% (2) | Cited |
| Emulsifying salt | Listed phosphates, citrates and tartrates; their solids at most 3% of the product (1a) | Cited |
| Salt and pH | At most 2.0% salt, pH 5.3–5.8 (2) | Cited |
| Heat treatment | At least 150 °F (65.6 °C) for 30 s (1a); USDA asks for 165 °F (73.9 °C) for 30 s (2) | Cited |

**Why this loaf.** It has a legal identity with numeric limits, a public purchase specification that names the package, and a patent example with measured moisture and temperature before and after steam cooking (3). No comparable open data set was found for a spread.

**Why the US standard.** The Codex dairy committee decided in 2010 to revoke its processed cheese standards (8). Limits in other markets differ, so a plant elsewhere needs its own check.

**Inside:** tempering, trimming and grinding of purchased cheese, blending, cooking, flash cooling, filling, chilling, and cleaning in place. **Outside:** cheesemaking, manufacture of the salts and packaging materials, steam and power supply, cold storage after chilling, and wastewater treatment.

**Upstream.** Cheese arrives as the ripened block from the [cheesemaking brief](748-cheesemaking.md) (#748): 37% water, 34.11% fat, 23.68% protein. Milk, whey and ripening burdens stay there and must not be counted again. [Whey fractionation](750-whey-fractionation.md) (#750) could supply whey solids to the cheese food and spread variants only.

## Scale evidence

- Bongards' Creameries announced in August 2026 an expansion of its Minnesota plant by 180 million lb of process cheese per year (7), *calculated* as 81,600 t/a. This is a planned addition, not measured output.
- The continuous steam cooker in (3) is described for 20–400 lb/min, *calculated* as 0.5–10.9 t/h.
- Tetra Pak offers continuous and batch lines for spreadable processed cheese (6, p. 3). They support the spread variant, not this loaf.

Plant capacity, hours and utilisation are **OPEN**. The balance is per tonne and does not depend on them.

## Route

1. **Tempering and cleaning.** Bring cold cheese to 24 °C, then remove wrapping, rind and defects. The blend in (3) entered at about 75 °F.
2. **Comminution.** Grind or shred the cheese. Plants blend young and aged cheese; one textbook prefers an average age of about three months (4).
3. **Blending.** Mix in the emulsifying salt and salt. The salt binds calcium, which makes the casein more soluble and lets it hold water and fat (4).
4. **Cooking by direct steam.** Inject saturated steam into the moving blend to reach 88 °C (190 °F in (3)). The steam condenses into the cheese. A holding section must prove the 30 s.
5. **Flash cooling.** Expand into a vacuum vessel at 74 °C (165 °F in (3)). This removes water and air.
6. **Homogenisation** is optional for process cheese and advised for spreads (4). It is not used here.
7. **Hot filling** into lined loaf cartons, then sealing.
8. **Chilling.** USDA asks for 100 °F (37.8 °C) or less within 24 h, then a cooler near 40 °F (4.4 °C) (2). Tetra Pak also advises slow cooling for blocks and fast cooling for spreads (5).

**Batch alternative.** Steam-jacketed cookers with direct injection run at 70–95 °C, usually under vacuum, for about 4–5 min for blocks and 10–15 min for spreads (5).

## Formulation and balance

**Inputs.** Cheese as above. Emulsifying salt: 20 kg of anhydrous trisodium citrate, or 2.0% of the product (**ASSUMED**), between the 1.5% phosphate in the blend of (3) and the legal 3%. It is dosed as the dihydrate, which carries 2.79 kg of water. Salt added: 3 kg (**ASSUMED**). Product loss: zero (**ASSUMED**).

**Method.** The steam comes from the energy balance in the next section. Liquid water is set to zero (reference-case choice), the cheese mass is solved to give 1,000 kg of product, and the moisture is a result.

| Stream, kg per tonne of product | Total | Water | Fat | Protein | Other solids | Dry matter |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Cheddar in | 922.27 | 341.24 | 314.59 | 218.39 | 48.05 | 581.03 |
| Trisodium citrate dihydrate in | 22.79 | 2.79 | 0 | 0 | 20.00 | 20.00 |
| Salt in | 3.00 | 0 | 0 | 0 | 3.00 | 3.00 |
| Liquid water in | 0 | 0 | 0 | 0 | 0 | 0 |
| Steam condensed in | 69.65 | 69.65 | 0 | 0 | 0 | 0 |
| **Total in** | **1,017.71** | **413.68** | **314.59** | **218.39** | **71.05** | **604.03** |
| Flash vapour out | 17.71 | 17.71 | 0 | 0 | 0 | 0 |
| **Product out** | **1,000.00** | **395.97** | **314.59** | **218.39** | **71.05** | **604.03** |
| In minus out | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Closure deviation is 0.00 kg (0.00%) on total mass, water, fat and dry matter at the precision shown. This tests the arithmetic only, because the product is calculated from the inputs.

**Check against the limits**

| Quantity | *Calculated* | Limit | Result |
| --- | ---: | ---: | --- |
| Moisture | 39.6% | at most 40% | Met, margin 0.4 points |
| Fat in dry matter | 314.59 / 604.03 = 52.1% | at least 50% | Met |
| Emulsifying salt solids | 2.0% | at most 3% | Met |
| Salt | 1.9% | at most 2.0% | Met, narrow margin |
| pH | **OPEN** | 5.3–5.8 | Needs a trial |

The salt value includes 15.6 kg brought in by the cheese, from the 1.8 kg retained in 106.318 kg in #748.

**Butter and milk powder are not in the recipe.** The identity standard lists cream, anhydrous milkfat and dehydrated cream as fat sources, with their fat below 5% of the product, and it does not list milk powder (1a). The cheese alone meets the fat limit.

**Loss.** Trimmings, cooker hold-up and start-up product are **OPEN**. USDA allows limited rework (2). A net loss of 1% would raise the cheese demand to 932 kg.

## Cooking: steam as heat and as water

Specific heat is the mass-weighted sum of component values (9, table 2, p. 7), with other solids and salts treated as ash (**ASSUMED**). Steam is dry saturated at 90 psig, the pressure in (3), with an enthalpy of 2,764 kJ/kg. Condensate at 88 °C holds 369 kJ/kg (10). Heat losses, fat melting and heat of mixing are neglected (**ASSUMED**).

| Step | Calculation | Result |
| --- | --- | ---: |
| Blend before steam | 922.27 + 22.79 + 3.00 | 948.06 kg |
| Cooking duty, 24 to 88 °C | 948.06 kg × 2.750 kJ/(kg K) × 64 K | 166.8 MJ |
| Steam injected | 166.8 MJ / (2,764 − 369) kJ/kg | 69.7 kg |
| Flash vapour, 88 to 74 °C | 1,017.71 kg × 2.866 kJ/(kg K) × 14 K / 2,305 kJ/kg | 17.7 kg |
| Net water added by steam | 69.65 − 17.71 | 51.9 kg |

The steam brings 192.5 MJ: 166.8 MJ heats the blend, and 25.7 MJ stays in the condensate.

**Check against a measured case.** In Example I of (3) the moisture rose from 41.4% to 45.5% on steam heating from 75 to 190 °F, then fell to 44.6% after flashing to 165 °F. The dry-matter balance on those figures gives 7.5 kg of steam and 1.7 kg of vapour per 100 kg of blend. The method above predicts 7.7 kg and 1.9 kg. The net addition is 5.8 kg measured against 5.7 kg predicted. The dry-matter split of that blend is not reported, so the Cheddar split was used (**ASSUMED**). The textbook figure of about 10% of the batch as condensate (4) is higher; its inlet temperature is not stated.

**What moves the moisture.** Each row changes one input and solves again for 1,000 kg of product.

| Case | Cheese, kg | Steam, kg | Vapour, kg | Moisture | Within 40%? |
| --- | ---: | ---: | ---: | ---: | --- |
| Reference | 922.3 | 69.7 | 17.7 | 39.6% | Yes |
| Cheese enters at 4 °C, not tempered | 902.8 | 89.2 | 17.9 | 40.8% | No |
| No flash, filled at 88 °C | 905.8 | 68.4 | 0 | 40.6% | No |
| Cook at 95 °C, flash to 74 °C | 922.8 | 78.4 | 26.9 | 39.6% | Yes |
| Cheese at 38% moisture | 921.9 | 70.2 | 17.8 | 40.5% | No |
| Cheese at 39%, the Cheddar maximum (1b) | 921.5 | 70.7 | 18.0 | 41.5% | No |

With flashing, the net water depends on the blend inlet and flash outlet temperatures, hardly on the cooking temperature. Reference (3) makes the same point.

**Indirect heating.** A jacket or scraped-surface exchanger adds no water. Heating the same blend from 24 to 74 °C takes 130 MJ, and about 52 kg of liquid water must then be added to reach the same product. Mixed jacket and steam heating is the control handle when cheese is cold or moist.

## Utilities

| Item, per tonne of product | Value | Status |
| --- | ---: | --- |
| Tempering cheese from 4 to 24 °C | 51 MJ | *Calculated*; 4 °C inlet **ASSUMED**. Heat source **OPEN** |
| Heat to raise the injected steam from water at 15 °C | 188 MJ | *Calculated*, before boiler and pipe losses. Steam is not returned, and it must be food grade |
| Flash condenser duty | 41 MJ | *Calculated* |
| Cooling loaves, 74 to 37.8 °C | 102 MJ | *Calculated*, to ambient air where possible |
| Cooling loaves, 37.8 to 4.4 °C | 93 MJ | *Calculated*, refrigeration load. Fat crystallisation is excluded and adds to it: **OPEN** |
| Electricity for grinding, pumping, vacuum, filling and refrigeration | **OPEN** | No processed cheese value found |
| Cleaning water, chemicals and wastewater | **OPEN** | No processed cheese value found |
| Loaf film and cases | **OPEN** | Material and mass not given in (2) |

Do not fill the gaps with cheesemaking averages: they include milk and whey handling.

## Variants

| Variant | What changes |
| --- | --- |
| Ribbon-sliced loaf, 5 lb with 160 slices of half an ounce (2) | Same recipe. The melt is cast on chill rolls and cut (3), then stored at or below 40 °F straight after packing (2) |
| Individually wrapped slices | Same cooking, different forming and more film. Film mass **OPEN** |
| Process cheese food (21 CFR 133.173) or spread (133.179) | Separate identities that need their own balance. Food: at most 44% moisture and at least 23% fat (1c). Spread: more than 44% and at most 60% moisture, at least 20% fat (1d). Extra dairy solids and more water are possible, so liquid water becomes a real input. Spreads are homogenised (4) and cooled fast (5) |
| Cheese analogue | Casein and vegetable fat replace cheese. Belongs to #943 |

## Open items and next deliverable

1. Plant or pilot data for this loaf: weighed ingredients, steam, vapour, and moisture before and after cooking.
2. Emulsifying salt type and dose that meet the pH and melt requirements, with the cheese age blend.
3. Trim, hold-up and rework rates.
4. Electricity, refrigeration, cleaning and packaging data.
5. Holding-tube design that proves the time and temperature.

The next deliverable is a process folder with a mixer, a direct-steam heater, a flash and a cooler. It should reproduce Example I of (3) before it runs the reference recipe.

## Source register

Accessed 2026-12-28. Facts and numbers only, restated and recalculated. No text, table or figure is copied.

1. US Code of Federal Regulations, Title 21 Part 133, eCFR version of 2025-01-01: (1a) [§ 133.169](https://www.ecfr.gov/current/title-21/section-133.169), paragraphs (a), (c) and (d); (1b) [§ 133.113](https://www.ecfr.gov/current/title-21/section-133.113), paragraph (a)(1); (1c) [§ 133.173](https://www.ecfr.gov/current/title-21/section-133.173); (1d) [§ 133.179](https://www.ecfr.gov/current/title-21/section-133.179).
2. USDA Agricultural Marketing Service, [Commodity Requirements, Pasteurized Process American Cheese and Kosher Certified Process Cheese Product](https://www.ams.usda.gov/sites/default/files/media/PasteurizedProcessAmericanCheeseandKosherCertifiedProcessCheeseProductMay2023.pdf), May 2023, section 1.1 B–E (pp. 3–5) and section 1.4 (p. 10).
3. Bosy et al., [US patent 4,112,131](https://patents.google.com/patent/US4112131A/en), Method for manufacture of process cheese, description and Example I. A patent example, not a plant record.
4. University of Guelph, Cheese Making Technology e-Book, [Processed Cheese](https://books.lib.uoguelph.ca/cheesemakingtechnologyebook/chapter/8-7-processed-cheese/), sections 3, 4 and 7.
5. Tetra Pak, Dairy Processing Handbook, [Cheese](https://dairyprocessinghandbook.tetrapak.com/chapter/cheese), section on processed cheese. Supplier source.
6. Tetra Pak, [Best-practice lines for spreadable cheese](https://www.tetrapak.com/content/dam/tetrapak/media-box/global/en/processing/processing-categories/prepared-food/spreadable-cheese/documents/best-practice-lines-for-speadable-cheese.pdf), 2022-02, p. 3. Supplier source.
7. Prepared Foods, [Bongards Invests $135M in Cheese Plant Expansion](https://www.preparedfoods.com/articles/131812-bongards-invests-135m-in-cheese-plant-expansion), 2026-08-12.
8. FoodNavigator, [Codex committee drops processed cheese standards](https://www.foodnavigator.com/Article/2010/02/09/Codex-committee-drops-processed-cheese-standards/), 2010-02-09. A news report; the Codex record itself was not checked.
9. Castell-Perez, [Freezing of Food](https://doi.org/10.21061/IntroBiosystemsEngineering/Freezing_Food), in Introduction to Biosystems Engineering, 2020, equation 6 and table 2, p. 7. It restates the Choi and Okos (1986) component equations.
10. NIST Chemistry WebBook, [Thermophysical Properties of Fluid Systems](https://webbook.nist.gov/chemistry/fluid/), water, saturation properties at 7.22 bar and 74–91 °C.

The [Ullmann chapter](https://doi.org/10.1002/14356007.a06_163.pub2) named in the issue was used only as a pointer to the product family. No value is taken from it.
