# Cosmetics — effervescent bath tablets

**Unreviewed P3 discovery brief.** Maturity is not assessed. No process ID is reserved.
[Candidate #1317](https://github.com/ChemE-as-Code/process-library/issues/1317) ·
[Coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[Parent #306](https://github.com/ChemE-as-Code/process-library/issues/306).

## Product choice and gate

Loose bath salts (patent Example 1) would avoid pressing but require a separate powder dosing basis.
Select the effervescent bath tablet (Example 2) because the complete formulation can be tied to a discrete fill and chipped units can be counted separately. This bath additive is distinct from the
[balm](1240-skin-care-cosmetic-formulation.md), [ointment](946-dermatologicals.md),
[hair preparation](1026-hair-preparations.md) and [toothpaste](1638-toothpaste.md).
No efficacy or safety in use is inferred.

The functional unit is **1,000 kg net filled product** (issue basis).
Use the 40 g tablet described immediately after patent Example 2. ASSUMED one tablet per printed, heat-sealed foil laminate sachet with 2 g tare.
Calculated shipment is 25,000 packs including 50 kg of packaging.
The gate starts at receipt of weighed ingredients, ready-made sachets, cleaning supplies and utilities.
It ends at accepted packs, segregated waste and the wastewater header. Ingredient and packaging manufacture,
secondary packing, distribution, use and waste treatment are outside. No co-product or rework credit.

## Purchased formulation

All fractions are wt% from US5342535, Example 2. Charges are calculated as fraction times the
1,010 kg gross batch derived below. Grouping by handling step is ASSUMED.

| Charge group | Purchased material | wt% | kg charged |
|---|---|---:|---:|
| Dry base | Citric acid | 37.15 | 375.215 |
| Dry base | Sodium bicarbonate | 36.99 | 373.599 |
| Dry base | Potassium polymetaphosphate (Kurrol salt) | 20.00 | 202.000 |
| Colour premix | Blue #1 | 0.03 | 0.303 |
| Colour premix | Fumed silica | 0.33 | 3.333 |
| Liquid blend | Mineral oil | 3.00 | 30.300 |
| Liquid blend | PEG-8 dilaurate | 2.00 | 20.200 |
| Liquid blend | Fragrance | 0.50 | 5.050 |
| Calculated sum | | 100.00 | 1,010.000 |

The library identifies sodium bicarbonate via `sodium-bicarbonate-1` and maps silica to
`silicon-dioxide` by chemistry only. Cosmetic grade and fumed morphology need supplier confirmation.
If the supplier confirms white mineral oil, map it to `white-mineral-oil` (mixture, grade OPEN).
Leave the other ingredients as external purchases without assigned producers. Fragrance composition is OPEN.
No purified water enters the recipe. Purchased purified water serves cleaning only.

## Batch sequence

The patent describes mixing without added water and Lush describes mould pressing.
All equipment choices, sequence details, temperatures and times below are **ASSUMED** for screening.

1. At 20 °C in a dry room, weigh and screen the powders for 20 min. Distribute colour and silica through a portion of the bicarbonate.
2. Blend the premix into the remaining dry charge in a closed paddle mixer for 10 min at 20 °C. Separately stir the liquid charge for 5 min at 20 °C.
3. Meter liquids across the moving powder bed over 5 min and mix another 10 min at 20 °C. Check colour uniformity and flow before discharge.
4. Feed a mechanical die press for 100 min at 20 °C. Check mass and integrity at ejection. Segregate cracked or off-weight tablets before packing.
5. Over the same 100 min, insert accepted tablets into sachets at room temperature. Seal with parallel jaws at 140 °C for 1 s per pack and inspect seams. Calculated accepted rate is 250 packs per minute. Seal settings and line capacity need trials.
6. Isolate equipment and vacuum loose solids for 15 min at 20 °C. Wash removable product-contact parts and mixer surfaces for 20 min at 50 °C with aqueous detergent, rinse for 10 min at 20 °C and air dry for 60 min at 20 °C. Verify dryness before recharge to avoid premature effervescence.

## Screening balance and heat

ASSUMED zero overfill, no evaporation or reaction during manufacture, 4 kg rejected tablets,
4 kg vacuumed dust and heel, and 2 kg adhering blend washed out. Assume representative composition
and no sachet rejects. Calculated gross charge is 1,000 + 4 + 4 + 2 = 1,010 kg.
ASSUMED cleaning inputs are 99 kg purified wash water, 1 kg detergent and 100 kg purified rinse water.
Assume all wash residues leave in liquid, neglecting gas release and drying losses pending measurement.

- Calculated inputs in kg are 1,010 blend + 50 packaging + 200 cleaning supplies = **1,260**.
- Calculated outputs in kg are 1,050 packed goods + 8 solid waste + 202 wastewater = **1,260**.
- Calculated residual is **0 kg**. Actual dust capture, carbon dioxide release on washing, wastewater load and seal rejects remain OPEN.

No bulk heating is scheduled. Calculated sensible heat for the wash solution is
100 kg × 4.2 kJ/(kg·K) × (50 − 20) K = **12.6 MJ per functional unit**
(ASSUMED water-like heat capacity and inlet temperature, no losses). Heater efficiency,
equipment heat-up, jaw heating, room dehumidification and mixing, pressing and filling power are OPEN.

## Evidence and source register

- [US5342535](https://patents.google.com/patent/US5342535), indexed description excerpts on dry blending and bath salts, Example 1 heading and Example 2 formulation and following tablet mass read. Direct full-page retrieval was unavailable (OPEN). This is a patent example, with no attribution to a retail brand.
- [Lush manufacturing account](https://www.lush.com/uk/en/a/how-make-bath-bombs), indexed passage on hand pressing in moulds read. Commercial practice supports the product class only. Deployment of this recipe, mechanical press and pack combination is **unverified**.
- Repository `chemicals/chemicals.yaml`, sodium bicarbonate, silicon dioxide and white mineral oil entries read for identity and producer screening.
- [Kirk-Othmer](https://doi.org/10.1002/0471238961), *Cosmetics*, title lead only. Chapter edition, DOI and relevant sections remain OPEN. No design inputs taken.

Before a process entry, obtain a plant batch record and pack specification, ingredient grades and moisture limits,
blend segregation tests, press force and throughput, tablet strength and seal trials, measured yields and utility logs,
and a verified cleaning cycle with effluent and vent measurements.
