# Anthracene from coal tar

**Unreviewed discovery brief for [#743](https://github.com/ChemE-as-Code/process-library/issues/743) under [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** No process ID is reserved. Calculation maturity and review are **not assessed**.

## Proposed boundary and grade

| Decision | Reference case |
| --- | --- |
| Feed | Anthracene oil from coal tar, boiling at 572–662 °F (300–350 °C). This cut accounts for about 9% of crude coal tar and contains about 10 wt% anthracene or more. The online text garbles the upper limit. Crude cakes contain about 5–35 wt% anthracene (2, description, tar distillation and cooling). The full assay is OPEN. |
| Battery limits | Start at delivery of the oil cut after primary tar distillation (#1253). End at dry crystals, separated oil and solvent recovery bottoms. Exclude coking, primary distillation, further aromatic isolation and oxidation. |
| Reference product | Dry intermediate concentrate containing **79.1 wt% anthracene** (2, dioxane example). This falls just below the 80–90% minimum purity the patent cites for further use, which normally requires several crystallisations (2, description). The balance stops here because the example reports both assay and recovery for this stage. Buyer acceptance is OPEN. |
| Variants | Stop at crude cake or add purification for commercial material at 90–95 wt% (1, §1.1.4). Neither variant inherits the reference recovery. |
| Basis | Steady state per tonne of contained anthracene in dry concentrate. |
| Capacity, site, utilities | OPEN for all three. |

## Route selection

IARC (1, §1.2.1) identifies coal-tar oil as the usual industrial source. Its distillation route concentrates anthracene to about 50% under vacuum, followed by salting out and polar-solvent recrystallisation to above 95%, with sublimation or azeotropic distillation for finishing. Keep this option for a higher grade. The review gives no corresponding component recoveries.

Select cooling crystallisation followed by solvent purification because the patent (2) links a specific crude cake to both crystal assay and anthracene recovery. Its description identifies cooling and solvent recrystallisation as established practice. The dioxane result is a patent experiment. No operating plant using this exact sequence was verified.

1. Cool the oil and centrifuge the resulting slurry (2, description, paragraph on cooling the oil cut). Collect the drained oil separately. Cooling endpoint and cake entrainment are OPEN.
2. Dissolve crude cake in 1,4-dioxane at 178 °F using 36.3 g cake per 100 mL solvent. Cool to 60 °F (2, dioxane example).
3. Press the crystals and remove residual solvent by vacuum flashing at 220 °F (same example). Collect dry concentrate. The example reports a 25.2% crystal yield on a washed and dried basis but describes only pressing and flashing. Wash conditions and losses are OPEN.
4. **ASSUMED** recovery scheme pending safety review. Condense flash vapour, distil solvent from mother liquor and return recovered solvent to dissolution. Withdraw heavy bottoms. The patent discusses solvent recovery and peroxide risk (2, description, solvent stability discussion) but supplies no closed-loop loss measurement.

## Illustrative component balance

All quantities below are tonnes per basis above. The 572–662 °F cut represents about 9% of crude coal tar (2, description, tar distillation and cooling). The **ASSUMED** 10 wt% anthracene in the oil sits at the low end of the patent's range. The inferred 27.9 wt% in cake falls within its reported crude cake range of about 5–35 wt%. Also **ASSUMED** are 30 wt% phenanthrene, 5 wt% carbazole and 55 wt% other constituents in the oil, with 80% of incoming anthracene captured in cake. These round scenario inputs test closure because the sources lack a paired oil assay and cake yield.

Use cake fractions 0.279, 0.238, 0.109 and 0.374 by difference (2, spectroanalysis immediately before the dioxane example). The online transcription garbles the anthracene entry. **ASSUMED** reading of 27.9 wt% follows independently from the example's dry mass yield, crystal purity and anthracene recovery: 0.252 × 0.791 / 0.715 ≈ 0.279. Crystal fractions are 0.791, 0.037, 0.025 and 0.147 by difference (2, same example).

- Oil = 1 / (0.10 × 0.80 × 0.715) = 17.48252 t.
- Intermediate cake = 1 / (0.279 × 0.715) = 5.01291 t. Product = 1 / 0.791 = 1.26422 t.
- Multiply each total by its component fractions. Drained oil equals feed less cake. Bottoms equal cake less product on a solvent-free basis.

| Component | Feed | Cake (internal) | Product | Drained oil | Bottoms |
| --- | ---: | ---: | ---: | ---: | ---: |
| Anthracene | 1.74825 | 1.39860 | 1.00000 | 0.34965 | 0.39860 |
| Phenanthrene | 5.24476 | 1.19307 | 0.04678 | 4.05168 | 1.14630 |
| Carbazole | 0.87413 | 0.54641 | 0.03161 | 0.32772 | 0.51480 |
| Other oil constituents | 9.61538 | 1.87483 | 0.18584 | 7.74056 | 1.68899 |
| Total | 17.48252 | 5.01291 | 1.26422 | 12.46961 | 3.74869 |

External outputs sum to 17.48252 t before display rounding. **ASSUMED** zero solvent loss and makeup solely for this dry screen. Actual makeup must equal losses to solids, bottoms, vents and any purge at steady state.

## Co-products and allocation

Treat drained oil as a residue pending confirmation of return to the tar works. Treat phenanthrene and carbazole remaining in the mixed bottoms as residue pending evidence of sale or further separation (#886 for carbazole). Only recovered solvent recycles internally. Assign all burdens to concentrate under the [system model](../system-model.md) §2 single-output rule. No avoided-product credits apply.

If saleable cuts are confirmed, subdivide dedicated finishing operations first. For joint separation assess exergy allocation if outlets differ in thermodynamic state. This requires measured flows, compositions and outlet states. Without a clear physical relationship, obtain comparable prices per kg for the actual grades and allocate economically if the highest exceeds five times the lowest, by mass otherwise.

## Library interfaces

- In `coke-oven-1`, `process.yaml` records crude tar as co-product `product:TARP` carried as naphthalene. `DESIGN.md` excludes tar distillation. This proxy supplies no anthracene assay.
- `chemicals/chemicals.yaml` has `coal-tar`, `naphthalene` and `anthraquinone`. Add the missing `anthracene` slug in a future implementation. Acridine (#744) is a separate sibling candidate outside scope.
- `anthraquinone-1` uses benzene and phthalic anhydride. The `anthracene-oxidation` variant in `coverage.yaml` remains uncovered. For #850, C14H10 + 1.5 O2 → C14H8O2 + H2O gives a **full-yield minimum** of (14 × 12.011 + 10 × 1.0080) / (14 × 12.011 + 8 × 1.0080 + 2 × 15.999) = 178.234 / 208.216 = **0.856 kg contained anthracene per kg anthraquinone** (3, C, H and O rows). Feed qualification remains OPEN.

## Open points and next deliverable

**Not assessed** are hazards from carcinogenic coal-tar aromatics, solvent flammability, peroxide formation and combustible dust. Solvent selection, losses, heat and cooling duties, vacuum demand and electricity remain OPEN. The next deliverable is a plant-supported stream sheet linking an oil assay to measured cake recovery, solvent makeup, accepted product specification and documented destinations for both residual streams.

## Source register

1. [IARC Monographs 133, Anthracene](https://publications.iarc.who.int/631), §§1.1.4 and 1.2.1, grades and industrial recovery. Public IARC report, factual use only. The [NCBI mirror](https://www.ncbi.nlm.nih.gov/books/NBK610851/?report=printable) was inaccessible and was not consulted.
2. [US2767232A](https://patents.google.com/patent/US2767232A/en), description, feed analysis and dioxane example. Public patent disclosure read via Google Patents, factual use only.
3. [CIAAW abridged atomic weights](https://ciaaw.org/abridged-atomic-weights.htm), 2024 table, H, C and O. Public scientific reference, factual use only.
4. [Ullmann’s Anthracene](https://doi.org/10.1002/14356007.a02_343.pub2), licensed discovery pointer only, not consulted.
