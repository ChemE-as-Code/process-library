# Toothpaste (dentifrice paste)

For [#1638](https://github.com/ChemE-as-Code/process-library/issues/1638), propose a **batch vacuum process with hot gel hydration for a hydrated-silica paste with sodium fluoride and potassium nitrate**. A sensitivity toothpaste containing potassium nitrate provides a separate label benchmark (1). The route is a design choice. The filing does not identify the manufacturer's process.

Unreviewed discovery brief under #306 and #174. No ID reserved, maturity unassessed. **ASSUMED** denotes a proposed modelling choice. **OPEN** denotes missing data or a pending decision.

## Basis and battery limits

**ASSUMED** functional unit of 1 kg of accepted, deaerated bulk paste delivered to the tube filler. Include weighing, preparation, mixing, vacuum service, transfer and between-batch cleaning on a dedicated train. Purchased ingredients and process water enter at the plant gate. Exclude their manufacture, tube manufacture, filling, sealing, packaging, distribution and use. A volume basis would require measured deaerated density. The label benchmark is US-specific. Plant location, utility mix, batch size, batches per year, annual capacity and final grade are **OPEN**.

The coverage register and process directories show no dentifrice route or matching producers for either **purchased hydrated abrasive silica** or **purchased NaF**. Both are supply gaps. Potassium nitrate, the largest quantified benchmark feed, is also a supply gap ([#1653](https://github.com/ChemE-as-Code/process-library/issues/1653)). Existing producers `glycerol-1`, `titanium-dioxide-1` and `benzoic-acid-1` could supply corresponding purchased ingredients subject to grade confirmation. `quartz-sand-1` supplies mineral sand. Synthetic amorphous silica [#1236](https://github.com/ChemE-as-Code/process-library/issues/1236) would need confirmation of abrasive grade. `hydrogen-fluoride-1` supplies a different chemical, and `sodium-tripolyphosphate-1` cannot supply the orthophosphate in (1). The related skin-care (#1240), cosmetics (#1317) and laundry detergent (#1062) candidates could share powder wetting, mixing and cleaning operations. None covers this filler feed. No child proposed. Mouthwash solution and dry denture cleanser are outside the boundary.

## Reference recipe

Use Comparative Formulation A in Example 1, Table 1 of (2) as the mass basis. Each percentage point corresponds to 10 g per kg of finished paste.

| Function | Ingredient | Mass % | g/kg |
| --- | --- | ---: | ---: |
| Humectant | Sorbitol | 44.50 | 445 |
| Carrier | Water | 25.157 | 251.57 |
| Abrasive | Silica | 21.00 | 210 |
| Sensitivity active | Potassium nitrate | 5.00 | 50 |
| Binder | Xanthan gum | 1.20 | 12 |
| Surfactant | Sodium lauryl sulfate | 1.20 | 12 |
| Flavour | Flavour blend | 1.00 | 10 |
| Sweetener | Sodium saccharin | 0.40 | 4 |
| Colour | Dye | 0.30 | 3 |
| Anticaries active | Sodium fluoride | 0.243 | 2.43 |
| **Total** | | **100** | **1,000** |

**ASSUMED** hydrated abrasive grade for the 210 g of silica. The table specifies silica without a grade and lists sorbitol as the sole humectant. Confirm the sorbitol feed concentration and water basis before splitting out carrier water. Do not add glycerol or other benchmark ingredients to this balance.

## DailyMed sensitivity benchmark

Use the mass strengths in the RxNorm entry in (1). Multiplying mg/mg by 1,000 gives **2.43 g NaF** for cavity prevention and **50 g KNO₃** for sensitivity per kg of finished paste. The remaining **947.57 g** covers all inactive ingredients together. These are retained masses. Gross charges depend on assay and losses.

The following ingredient notes apply only to (1). Feed forms and roles below are **ASSUMED** for scoping. Individual inactive mass shares and solution strengths are **OPEN**. The label mentions 1.09% alcohol without a clear mass basis in the ingredient list. Confirm its basis and whether it arrives with the flavour before assigning a separate charge.

- Suspend powdered hydrated silica as the abrasive in water with liquid glycerol and sorbitol solution as humectants. Count carrier water toward total formulation water.
- Use sodium carboxymethylcellulose and xanthan powders to bind water and maintain suspension. Dissolve the two solid actives separately from the abrasive.
- Provide sodium lauryl sulfate for foaming and polysorbate 80 for dispersion. Purchase the flavour as a liquid blend and sodium saccharin as sweetener.
- Include sodium benzoate and benzoic acid for preservation, trisodium phosphate for pH adjustment and titanium dioxide and Blue 1 for appearance. Confirm the function and compatibility of cetylpyridinium chloride with the surfactant system before fixing the recipe.

**Release criteria remain OPEN.** Drug Facts reports fluoride ion by volume while the structured strength field reports 1.4 mg per gram (1). Do not use either as a mass-based available-fluoride limit without reconciliation and assay. Require uniform active content, low entrained air, consistent extrusion and no separation during storage. Obtain test methods and limits for these properties, pH, abrasivity, microbial stability and shelf life.

## Route decision

Example 1 of (3) compares two routes for the same dicalcium phosphate and sodium monofluorophosphate paste. Its specific gravities of 1.34 (batch) and 1.35 (continuous) imply roughly 1.34–1.35 kg/L using water at 1 kg/L. These values and the operating conditions below are indicative only. Silica paste density and validated setpoints remain **OPEN**.

**Batch reference (ASSUMED).** Adapt the hot gel sequence in (3). Disperse binder in humectant, add water and hydrate hot. The example uses 5–10 min of initial mixing and 20 min at 150–160 °F (66–71 °C), followed by jacket cooling to below 100 °F (38 °C) before flavour addition. Include gel heating and holding duty, jacket heat removal and cooling time in the inventory. Verify binder response and flavour retention in trials.

Incorporate silica progressively and mix under vacuum, break vacuum to charge surfactant, then resume vacuum mixing before transfer to the filler. The corresponding stages in (3) last 15 and 10 min at a minimum vacuum of 27.5 in Hg (about 62 mm Hg absolute at the threshold with 760 mm Hg ambient). Staging avoids relying on final degassing alone, which can take 2–3 h without preliminary evacuation (4). That source gives a normal degassing range of 30–260 mm Hg absolute.

**Continuous variant.** In (3), two low-viscosity slurries pass through a static mixer and mature for 30 min at 120 °F (49 °C) without agitation or vacuum. A Versator then deaerates the paste in under 3 s. This short residence applies only to the deaerator. Continuous operation requires stable slurry feed ratios and capacity for maturation. With throughput and metering accuracy unknown, batch weighing allows checks of ingredient masses and gel consistency before discharge.

## Inventory and next decision

Follow [ADR 0035](../adr/0035-batch-processes-on-a-dedicated-train.md). Divide each batch total by accepted kilograms delivered. For a balanced stream use batch quantity times annual batch count divided by operating hours and document the conversion. Record consumables omitted from the flowsheet in `lca/lca.yaml` with `per_batch` only once. Include cleaning between successive batches of this paste. Exclude other-product campaign changeovers.

- **OPEN energy and time.** Integrate loaded agitator, homogeniser and transfer pump power over their respective run times. Record vacuum pressure, gas load, pump power and duration, seal water and cooling. Include charging, discharge and cleaning in cycle time. Check heat removal from shear and hot cleaning utility demand before assigning steam or fuel.
- **OPEN material balance.** Meter process water separately from cleaning-in-place water, detergent and rinses. Weigh vessel and line heels, rejects and filter dust. Check vacuum exhaust for water and flavour losses. Track fluoride and solids in wash effluent without counting washed-out heel twice. Confirm dust containment, vacuum protection and hygienic materials compatible with abrasive wear and cleaners.
- **ASSUMED physical formulation.** No designed reaction, catalyst, coproduct or recycle. Vacuum gas removal is the only intended separation. Start with component mass accounting for aqueous solutes, suspended solids and lumped blends. Obtain density, shear-dependent viscosity, hydration time, temperature and pressure profiles and volatile partition data before sizing equipment.

**Next deliverable after review** is a batch block flow diagram with charge, vent, transfer and wash streams. The label benchmarks composition only. A complete charge sheet, measured yield, cycle log and utility readings are needed for a balanced inventory. No plant performance benchmark or 3D work is proposed.

## Source register

1. [DailyMed, Crest Pro-Health Sensitivity Whitening Plus Scope](https://www.dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=463b7820-a5ce-f8b5-e063-6394a90aa018), Procter & Gamble Manufacturing Company, updated 5 February 2026, NDC 84126-622. Public US regulatory filing, unpaginated HTML. Read Drug Facts, ingredient and strength fields and RxNorm 1038800. Reuse limited here to ingredient facts and independent arithmetic.
2. [US 8,900,558 B2](https://patentimages.storage.googleapis.com/87/63/d6/b1fc051cc2fd0d/US8900558.pdf#page=4), Example 1, col. 6, lines 27–42, Table 1, Comparative Formulation A (Sensitivity). Mass shares regrouped by function and converted to g/kg.
3. [US 5,236,696](https://patentimages.storage.googleapis.com/9d/d4/48/f8eafc6eb1f6e6/US5236696.pdf#page=9), Example 1, col. 13, lines 50–68 and col. 14, lines 1–68. Process comparison and test results.
4. [US 4,066,745](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4066745#page=5), col. 7, lines 33–53. Preliminary degassing only. Exclude the subsequent deliberate addition of bubbles.
