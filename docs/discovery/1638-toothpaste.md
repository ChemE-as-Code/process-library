# Toothpaste (dentifrice paste)

For [#1638](https://github.com/ChemE-as-Code/process-library/issues/1638), propose a **cold batch vacuum process for a hydrated-silica paste with sodium fluoride and potassium nitrate**. The second active lets us anchor the case to a single public sensitivity toothpaste filing (1). The route is a design choice. The filing does not identify the manufacturer's process.

Unreviewed discovery brief under #306 and #174. No ID reserved, maturity unassessed. **ASSUMED** denotes a proposed modelling choice. **OPEN** denotes missing data or a pending decision.

## Basis and battery limits

**ASSUMED** functional unit of 1 kg of accepted, deaerated bulk paste delivered to the tube filler. Include weighing, preparation, mixing, vacuum service, transfer and between-batch cleaning on a dedicated train. Purchased ingredients and process water enter at the plant gate. Exclude their manufacture, tube manufacture, filling, sealing, packaging, distribution and use. A volume basis would require measured deaerated density. The label benchmark is US-specific. Plant location, utility mix, batch size, batches per year, annual capacity and final grade are **OPEN**.

The coverage register and process directories show no dentifrice route or matching producers for either **purchased hydrated abrasive silica** or **purchased NaF**. Both are supply gaps. `quartz-sand-1` supplies mineral sand. Synthetic amorphous silica [#1236](https://github.com/ChemE-as-Code/process-library/issues/1236) would need confirmation of abrasive grade. `hydrogen-fluoride-1` supplies a different chemical, and `sodium-tripolyphosphate-1` cannot supply the orthophosphate in (1). The related skin-care (#1240), cosmetics (#1317) and laundry detergent (#1062) candidates could share powder wetting, mixing and cleaning operations. None covers this filler feed. No child proposed. Mouthwash solution and dry denture cleanser are outside the boundary.

## Partial reference recipe

Use the mass strengths in the RxNorm entry in (1). Multiplying mg/mg by 1,000 gives **2.43 g NaF** for cavity prevention and **50 g KNO₃** for sensitivity per kg of finished paste. The remaining **947.57 g** covers all inactive ingredients together. These are retained masses. Gross charges depend on assay and losses.

Ingredient identities come from (1). Feed forms and roles below are **ASSUMED** for scoping. Individual inactive mass shares and solution strengths are **OPEN**. The label mentions 1.09% alcohol without a clear mass basis in the ingredient list. Confirm its basis and whether it arrives with the flavour before assigning a separate charge.

- Suspend powdered hydrated silica as the abrasive in water with liquid glycerol and sorbitol solution as humectants. Count carrier water toward total formulation water.
- Use sodium carboxymethylcellulose and xanthan powders to bind water and maintain suspension. Dissolve the two solid actives separately from the abrasive.
- Provide sodium lauryl sulfate for foaming and polysorbate 80 for dispersion. Purchase the flavour as a liquid blend and sodium saccharin as sweetener.
- Include sodium benzoate and benzoic acid for preservation, trisodium phosphate for pH adjustment and titanium dioxide and Blue 1 for appearance. Confirm the function and compatibility of cetylpyridinium chloride with the surfactant system before fixing the recipe.

**Release criteria remain OPEN.** Drug Facts reports fluoride ion by volume while the structured strength field reports 1.4 mg per gram (1). Do not use either as a mass-based available-fluoride limit without reconciliation and assay. Require uniform active content, low entrained air, consistent extrusion and no separation during storage. Obtain test methods and limits for these properties, pH, abrasivity, microbial stability and shelf life.

## Route decision

**Batch reference** (2, 3). Charge liquids to a stirred vacuum vessel. Prewet gums in glycerol, hydrate them and incorporate the dissolved ingredients. Add silica progressively under homogenisation. Introduce foaming agents under gentle agitation, finish with flavour, remove entrained gas under vacuum and pump to the filler inlet. This proposed sequence allows checks of powder weights and gel consistency before discharge. Validate addition order and flavour retention in trials.

**Continuous variant** (2). Prepare and deaerate gel separately, meter it with liquids and a dry premix, then mill in line and degas before transfer. This requires stable powder flow relative to the liquid feeds. A feeder excursion changes composition through the line until corrected. With throughput and feeder accuracy unknown, batch weighing gives a simpler first basis for checking active distribution.

## Inventory and next decision

Follow [ADR 0035](../adr/0035-batch-processes-on-a-dedicated-train.md). Divide each batch total by accepted kilograms delivered. For a balanced stream use batch quantity times annual batch count divided by operating hours and document the conversion. Record consumables omitted from the flowsheet in `lca/lca.yaml` with `per_batch` only once. Include cleaning between successive batches of this paste. Exclude other-product campaign changeovers.

- **OPEN energy and time.** Integrate loaded agitator, homogeniser and transfer pump power over their respective run times. Record vacuum pressure, gas load, pump power and duration, seal water and cooling. Include charging, discharge and cleaning in cycle time. Check heat removal from shear and hot cleaning utility demand before assigning steam or fuel.
- **OPEN material balance.** Meter process water separately from cleaning-in-place water, detergent and rinses. Weigh vessel and line heels, rejects and filter dust. Check vacuum exhaust for water and flavour losses. Track fluoride and solids in wash effluent without counting washed-out heel twice. Confirm dust containment, vacuum protection and hygienic materials compatible with abrasive wear and cleaners.
- **ASSUMED physical formulation.** No designed reaction, catalyst, coproduct or recycle. Vacuum gas removal is the only intended separation. Start with component mass accounting for aqueous solutes, suspended solids and lumped blends. Obtain density, shear-dependent viscosity, hydration time, temperature and pressure profiles and volatile partition data before sizing equipment.

**Next deliverable after review** is a batch block flow diagram with charge, vent, transfer and wash streams. The label benchmarks composition only. A complete charge sheet, measured yield, cycle log and utility readings are needed for a balanced inventory. No plant performance benchmark or 3D work is proposed.

## Source register

1. [DailyMed, Crest Pro-Health Sensitivity Whitening Plus Scope](https://www.dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=463b7820-a5ce-f8b5-e063-6394a90aa018), Procter & Gamble Manufacturing Company, updated 5 February 2026, NDC 84126-622. Public US regulatory filing, unpaginated HTML. Read Drug Facts, ingredient and strength fields and RxNorm 1038800. Reuse limited here to ingredient facts and independent arithmetic.
2. [Oral Hygiene Products, Ullmann’s Encyclopedia of Industrial Chemistry](https://doi.org/10.1002/14356007.a18_209.pub2), pub2, §§3.1 and 3.1.1, pp. 3–7, §§4–5, pp. 7–8. Read status reported by the issue author. Only the issue's discovery notes were available for this brief. Restricted chapter used as a route pointer only.
3. [Silverson, Toothpaste Manufacturing Process](https://www.silverson.com/us/resource-library/application-reports/manufacture-of-toothpaste), unpaginated vendor application report, edition and date unverified. Read indexed excerpts on gum dispersion and suspension only. Direct access stopped at verification. Qualitative support for glycerol prewetting only, no vendor design values used.
