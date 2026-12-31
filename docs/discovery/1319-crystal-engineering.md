# Crystal engineering — celecoxib–tramadol hydrochloride co-crystal

**P3** · [#1319](https://github.com/ChemE-as-Code/process-library/issues/1319) · trackers #174 and #306 · no process ID reserved · maturity and review **not assessed**.

[Kirk-Othmer](https://doi.org/10.1002/0471238961), *Crystal Engineering*, supplies the topic only. Chapter edition, article DOI and relevant sections remain **OPEN**. No design inputs come from the encyclopedia.

## What the tablet maker buys

**ASSUMED sale gate** — dried, sieved bulk 1:1 molar co-crystal of celecoxib and racemic tramadol hydrochloride. Both partners are active pharmaceutical ingredients (APIs). The engineering target is a shared crystal lattice. A physical blend could pass both chemical assays and still fail that requirement.

**Cited** — the [SEGLENTIS label, §§11–12](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=cf2c8436-a9f3-473c-e053-2a95a90a1123) identifies the co-crystal and gives 56 mg celecoxib and 44 mg tramadol hydrochloride per tablet. This establishes a downstream product. Independent merchant sales of the bulk powder and the manufacturer's route are **OPEN**.

**ASSUMED release screen** — verify the molar ratio by separate assays and compare the powder X-ray diffraction pattern against [US11478488B2, Example 1 and Fig. 1](https://patents.google.com/patent/US11478488B2/en#description). Check for separate parent phases after drying and sieving. The patent's calorimetric onset near 164 °C supports identification. **OPEN** — approved reference pattern and tolerances, phase purity, assay and impurity limits, water, residual solvents and particle size cut. Neither tablet strengths nor the thermal observation sets a bulk acceptance range.

| Rejected candidate | Reason |
| --- | --- |
| Commodity potassium chloride crystals (`potassium-chloride-1`) | Salt recovery alone does not demonstrate selection of a two-component lattice. |
| Single-component glycine crystals (`glycine-1`) | Polymorph selection could illustrate form control but omits coformer partitioning. |
| Finished SEGLENTIS tablets | Formulation and compression would obscure the yield of the crystal step. |

## Route evidence for this pair

**No route was verified at commercial scale.** Demonstrations below are cited from the linked patent. **OPEN** means scale or performance could not be established from the reviewed sources.

| Route | Demonstration and decision |
| --- | --- |
| Antisolvent with seeded cooling | Example 1b, 1 L flask, 54.6 g isolated. Select for the reported wash and dry yield. Commercial scale **OPEN**. |
| Cooling alone | Example 1b already contains cyclohexane before cooling. Standalone scale **OPEN**. |
| Slurry conversion | The starting suspension in 1b dissolves completely. Persistent slurry conversion and scale **OPEN**. |
| Spray drying | Scale and phase identity after rapid solvent removal **OPEN**. |
| Solvent-assisted milling | Example 1a, 109 mg recovered from a 5 mL mill with a drop of methyl isobutyl ketone. Seed source for 1b. Bulk throughput **OPEN**. |

## Gate and screening balance

**Cited, Example 1b** — dissolve the purchased APIs in ethanol at reflux, add cyclohexane over 20 minutes at reflux, then cool with agitation, seeding at 55 °C. Cool through ambient to a two-hour stage at 0 °C. Filter, wash at 0–5 °C and vacuum dry at ambient temperature for two days.

**ASSUMED** — buy both solvents and qualified seed at the gate. Sieve and release on site. Exclude API synthesis, seed manufacture, packaging and tableting. No saleable co-product identified.

**Calculated** per kg dry isolate using 0.0546 kg per laboratory batch. Equating this to a kilogram released assumes negligible seed mass, dry pure feeds and isolate, and no sieve rejection (**ASSUMED**). This normalization makes no scale-up claim.

| Stream | Cited batch basis and calculation | Per kg isolate |
| --- | --- | ---: |
| Celecoxib | 33.74 g / 54.6 g | 0.618 kg |
| Racemic tramadol hydrochloride | 26.54 g / 54.6 g | 0.486 kg |
| Solids outside isolate | (33.74 + 26.54 − 54.6) / 54.6 | 0.104 kg |
| Gross ethanol | (122 + 60 × 0.6 / 1.6) mL / 54.6 g | 2.647 L |
| Gross cyclohexane | (203 + 60 × 1 / 1.6) mL / 54.6 g | 4.405 L |

The wash split interprets the cited 0.6:1 ratio by volume (**ASSUMED**). Both feeds supply 88.5 mmol (**cited**). With no stoichiometric by-product, **calculated** isolated yield is 54.6 / 60.28 = 90.6%, consistent with the reported 91%. Conversion is **OPEN**. Target crystals lost during filtration and dissolved or unconverted APIs can all contribute to the deficit. Mother liquor, wash filtrate, equipment residues and sieve rejects need separate weights and assays.

**OPEN** — for each solvent, reconcile gross charge against reusable condensate, spent mother liquor and wash, dryer and vessel emissions, and residual solvent in outgoing solids. Count unrecovered liquids and rejected solids as waste pending disposition (**ASSUMED**). Recovery fractions and loss splits are unknown. With no recycle credit (**ASSUMED**), purchased solvent totals 385 / 54.6 = **7.05 L/kg** (*calculated*). This is gross demand, not measured emissions.

## Decision

Keep **P3** and defer a process folder. Obtain route-specific production evidence, a buyer's release specification and repeat pilot balances including seed loading, cooling profile, liquor composition, filtration rate, drying endpoint, sieve recovery and solvent recycle purity. Confirm that recycled solvent and finishing preserve the selected phase before assigning throughput or utility demand.
