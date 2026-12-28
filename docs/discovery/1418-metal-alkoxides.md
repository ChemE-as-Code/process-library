# Metal alkoxides

**Proposed reference for [#1418](https://github.com/ChemE-as-Code/process-library/issues/1418)** is packaged titanium(IV) isopropoxide from titanium tetrachloride, isopropanol and ammonia. This brief is unreviewed. No process ID or tier is assigned. Maturity is unassessed and the boundary awaits agreement.

## Routes

The distinguishing operation is removing ammonium chloride from a product liquor. Fine solids can reach the finishing column and compromise the chloride specification (1, col. 3, lines 1–25). This gives a reason to model both salt recovery and product quality beyond the existing alkali cases.

| Route | Scope decision |
| --- | --- |
| Titanium tetrachloride with isopropanol and ammonia | Reference. Example I links reaction, centrifugation and clarification to a specific isopropyl case (1, col. 3, lines 49–75 and col. 4, lines 1–43). |
| Alkali hydroxide with alcohol | Water removal and alcohol rectification already represented for sodium methoxide (3). Other methoxides and ethoxides in solution remain variants requiring their own equilibrium data. |
| Metal with alcohol | Potassium tert-butoxide already covers hydrogen evolution and solid finishing (3). Other alkali tert-butoxides, methoxides and ethoxides, magnesium alkoxides and aluminium isopropoxide remain candidates. **ASSUMED** common requirement is hydrogen disengagement, with initiation and metal conversion **OPEN** for each. |
| Alcohol exchange | Variant starting from purchased alkoxide. **ASSUMED** recovery of displaced alcohol adds a second alcohol separation and leaves primary alkoxide production upstream. |

The variant list follows the issue's discovery scope (4). Industrial performance of the unmodelled variants is **OPEN**.

## Proposed boundary and balance

**ASSUMED** accounting basis is 1 t net packaged liquid, nominally neat, excluding container mass. A packaged reagent exists (2). Industrial grade, assay, residual chloride, water, alcohol and solvent limits, filling temperature, package size, annual capacity, operating calendar and geography are **OPEN**.

1. Receive liquid TiCl₄, gaseous NH₃ and liquid isopropanol (C₃H₈O), plus solvent makeup. **ASSUMED** dry feeds and no intentional catalyst. Feed assays, moisture tolerances and solvent choice are **OPEN**. The historical benzene and trichloroethylene comparison (1, col. 4, lines 28–43) needs a fresh solvent and exposure review before design.
2. Follow Example I in a stirred, jacket-cooled enamelled or stainless steel reactor. Charge solvent and the theoretical alcohol requirement plus 5 % excess (1, col. 3, lines 51–58). Adjust liquid TiCl₄ and gaseous NH₃ flows to maintain at most 20 °C and pH 4–6 during TiCl₄ addition. After all TiCl₄ is in, continue bubbling NH₃ to pH 9 (1, col. 3, lines 59–68). The net balance per mole of active product is

    TiCl₄ + 4 C₃H₈O + 4 NH₃ → Ti(OC₃H₇)₄ + 4 NH₄Cl.

    Thus four moles of dry salt per mole of product provide an ideal check independent of cake wetness. Track incomplete substitution separately from entrained salt when closing chlorine. No stoichiometric hydrogen or water stream occurs. Hydrogen handling and reaction-water removal belong to the variants.
3. Centrifuge the slurry, recycle turbid liquor and wash and discharge the cake each cycle. Remove about 90 % by mass of the precipitated solids this way before the final centrifuging. Pass clear liquor through the safety bag filter before rectification (1, col. 3, lines 1–5, 35–46, 73–75 and col. 4, lines 1–21). **ASSUMED** recovery of displaced alcohol adds a second alcohol separation and leaves primary alkoxide production upstream. |

The variant list follows the issue's discovery scope (4). Industrial performance of the unmodelled variants is **OPEN**.

## Proposed boundary and balance

**ASSUMED** accounting basis is 1 t net packaged liquid, nominally neat, excluding container mass. A packaged reagent exists (2). Industrial grade, assay, residual chloride, water, alcohol and solvent limits, filling temperature, package size, annual capacity, operating calendar and geography are **OPEN**.

1. Receive liquid TiCl₄, gaseous NH₃ and liquid isopropanol (C₃H₈O), plus solvent makeup. **ASSUMED** dry feeds and no intentional catalyst. Feed assays, moisture tolerances and solvent choice are **OPEN**. The historical benzene and trichloroethylene comparison (1, col. 4, lines 28–43) needs a fresh solvent and exposure review before design.
2. Follow Example I in a stirred, jacket-cooled enamelled or stainless steel reactor. Charge solvent and the theoretical alcohol requirement plus 5 % excess (1, col. 3, lines 51–58). Adjust liquid TiCl₄ and gaseous NH₃ flows to maintain at most 20 °C and pH 4–6 during TiCl₄ addition. After all TiCl₄ is in, continue bubbling NH₃ to pH 9 (1, col. 3, lines 59–68). The net balance per mole of active product is

    TiCl₄ + 4 C₃H₈O + 4 NH₃ → Ti(OC₃H₇)₄ + 4 NH₄Cl.

    Thus four moles of dry salt per mole of product provide an ideal check independent of cake wetness. Track incomplete substitution separately from entrained salt when closing chlorine. No stoichiometric hydrogen or water stream occurs. Hydrogen handling and reaction-water removal belong to the variants.
3. Centrifuge the slurry, wash the cake, return turbid liquor for clarification and polish the clear stream before rectification (1, col. 3, lines 1–6, 35–48 and col. 4, lines 1–22). **ASSUMED** recover alcohol and solvent for reuse with a purge, then fill sealed containers. Include cake containment, vent capture and waste collection through handoff. Track ammonia, HCl, organic vapours, spent wash and still bottoms. External treatment and salt upgrading are outside, with no salt credit proposed.
4. Exclude upstream reagent and alcohol manufacture (#834), organoaluminium compounds (#842), distribution and use.

## Evidence for ammonium chloride removal

Example II compares pH during esterification. At pH 9–10 the mixture stayed fluid but NH₄Cl filtration was practically impossible. At pH 4–6 the mixture needed stronger agitation but filtered easily (1, col. 4, lines 44–66).

Example III reports an average of 2–3 g/L NH₄Cl in centrifuge liquor without recycle. The bag filter filled in 7–8 days of continuous operation or sooner, sometimes allowing salt through and forcing reprocessing. With recycle and about 90 % solids removal before final centrifuging, liquor NH₄Cl fell below 0.01 g/L. Cleaning every three to four months prevented breakthrough before the bag filled (1, col. 4, lines 67–75 and col. 5, lines 1–13). These concentrations apply upstream of the bag filter and do not establish packaged product purity.

## Overlap and reuse

The check of `coverage.yaml` and `processes/` (3) found no dedicated titanium isopropoxide producer or confirmed direct consumer.

- `1-butene-1` uses a combined titanium alkoxide/triethylaluminium catalyst solution (`consumable:ti-system`). The specific alkoxide is unresolved. Confirmation of isopropoxide would let this entry cover the titanium component only. Triethylaluminium and solution preparation would remain outside the boundary.
- `polyurethane-recycling-1` uses tetrabutyl titanate. Closing that feed requires a separate butyl titanate case.
- `titanium-dioxide-1` provides the upstream reference for TiCl₄ manufacture and distillation by the chloride route. It consumes the intermediate in oxidation, so a separate feed inventory would need a boundary at distilled TiCl₄.

Exclude sodium methoxide from this case. `sodium-methoxide-1` (#1737) already offers the solution inventory for `biodiesel-1`, `dmf-1`, `formic-acid-1` and `thiamine-1`. Their inventory links remain separate work. `potassium-tert-butoxide-1` (#418 and #587) takes alcohol from `tert-butanol-1` and supplies `di-tert-butyl-dicarbonate-1`. Titanium isopropoxide closes none of those feed links.

Check `isopropanol-1` and `ammonia-1` for compatible feed quality and delivery state. Reuse the potassium case's batch accounting and vent condensation approach and the sodium case's alcohol recycle accounting. Recalculate duties and splits for this slurry and solvent system.

## Open points and next decision

Example I reports a daily production index increase from 100 to 133 when trichloroethylene replaced 10 % of the benzene by volume (1, col. 4, lines 28–43). Use this relative throughput comparison alongside the separation benchmarks above. No absolute plant benchmark is adopted.

- **OPEN** method of measuring pH in the nonaqueous mixture, cycle time, kinetics, heat release, side reactions, per-pass and overall conversion and selectivity, isolated yield and actual feed rates. Catalyst life is inapplicable under the assumption above.
- **OPEN** cake liquid retention, residual fines downstream of the bag filter under design conditions, wash recovery, column cuts and recycle purge. Screen NRTL for the organic liquid after obtaining measured VLE and checking for liquid phase splitting. Salt solubility, slurry behaviour and reactive species need separate data.
- **OPEN** steam, cooling or refrigeration, power, fuel and inert gas per tonne. Review moisture ingress, corrosive releases, ammonia exposure, flammability (2), relief, containment and materials compatibility before equipment selection.

After human review of product, solvent and waste boundary, propose a **block flow diagram** showing the chlorine balance and recycle destinations. Project acceptance and field updates remain with the maintainers. No child issue, balanced PFD or 3D work is proposed here.

## Source register

1. [US 3,752,834 A, 14 August 1973, original grant](https://patentimages.storage.googleapis.com/48/e6/77/c4ae2885987de4/US3752834.pdf), printed cols. 3–5, Examples I–III. Public scan read for the passages cited above. Process facts and independently balanced chemistry only. No licence assumed for the drawing or text.
2. [TCI America, T0133, Tetraisopropyl Orthotitanate](https://www.tcichemicals.com/US/en/p/T0133), online catalogue, packaging and hazard information, undated and unpaginated. Public listing excerpts checked. Identity, package availability and hazard facts only. No vendor specifications reproduced.
3. Repository snapshot reviewed for coverage and interfaces, especially `coverage.yaml`, process manifests and `processes/sodium-methoxide-1/DESIGN.md`, D-014. Library design facts under CC BY 4.0. Issue references identify scope and history.
4. [Alcohols, Aliphatic, Ullmann's Encyclopedia of Industrial Chemistry](https://doi.org/10.1002/14356007.a01_279.pub2), pub2, §4, pp. 21–23. Issue author reports reading the production discussion. No independent access here. Bibliographic pointer only, no design inputs or reproduced material.
