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
2. Model a stirred, cooled semi-batch reactor with gas and liquid addition to the alcohol charge, followed by completion of neutralisation (1, col. 3, lines 49–72). The net balance per mole of active product is

    TiCl₄ + 4 C₃H₈O + 4 NH₃ → Ti(OC₃H₇)₄ + 4 NH₄Cl.

    Thus four moles of dry salt per mole of product provide an ideal check independent of cake wetness. Track incomplete substitution separately from entrained salt when closing chlorine. No stoichiometric hydrogen or water stream occurs. Hydrogen handling and reaction-water removal belong to the variants.
3. Centrifuge the slurry, wash the cake, return turbid liquor for clarification and polish the clear stream before rectification (1, col. 3, lines 1–6, 35–48 and col. 4, lines 1–22). **ASSUMED** recover alcohol and solvent for reuse with a purge, then fill sealed containers. Include cake containment, vent capture and waste collection through handoff. Track ammonia, HCl, organic vapours, spent wash and still bottoms. External treatment and salt upgrading are outside, with no salt credit proposed.
4. Exclude upstream reagent and alcohol manufacture (#834), organoaluminium compounds (#842), distribution and use.

## Overlap and reuse

The check of `coverage.yaml` and `processes/` (3) found no dedicated titanium isopropoxide producer or confirmed direct consumer. Exclude sodium methoxide from this case. `sodium-methoxide-1` (#1737) already offers the solution inventory for `biodiesel-1`, `dmf-1`, `formic-acid-1` and `thiamine-1`. Their inventory links remain separate work. `potassium-tert-butoxide-1` (#418 and #587) takes alcohol from `tert-butanol-1` and supplies `di-tert-butyl-dicarbonate-1`. Titanium isopropoxide closes none of those feed links.

Check `isopropanol-1` and `ammonia-1` for compatible feed quality and delivery state. Reuse the potassium case's batch accounting and vent condensation approach and the sodium case's alcohol recycle accounting. Recalculate duties and splits for this slurry and solvent system.

## Open points and next decision

The patent compares relative production rates under different solvent choices (1, col. 4, lines 28–43). It supplies a qualitative throughput check only. No absolute plant benchmark is adopted.

- **OPEN** reaction window, nonaqueous endpoint measurement, cycle time, kinetics, heat release, side reactions, per-pass and overall conversion and selectivity, isolated yield and actual feed rates. Catalyst life is inapplicable under the assumption above.
- **OPEN** cake retention, fines breakthrough, wash recovery, column cuts and recycle purge. Screen NRTL for the organic liquid after obtaining measured VLE and checking for liquid phase splitting. Salt solubility, slurry behaviour and reactive species need separate data.
- **OPEN** steam, cooling or refrigeration, power, fuel and inert gas per tonne. Review moisture ingress, corrosive releases, ammonia exposure, flammability (2), relief, containment and materials compatibility before equipment selection.

After human review of product, solvent and waste boundary, propose a **block flow diagram** showing the chlorine balance and recycle destinations. Project acceptance and field updates remain with the maintainers. No child issue, balanced PFD or 3D work is proposed here.

## Source register

1. [US 3,752,834 A, 14 August 1973, original grant](https://patentimages.storage.googleapis.com/48/e6/77/c4ae2885987de4/US3752834.pdf), printed cols. 3–4, especially Example I. Public scan read for the passages cited above. Process facts and independently balanced chemistry only. No licence assumed for the drawing or text.
2. [TCI America, T0133, Tetraisopropyl Orthotitanate](https://www.tcichemicals.com/US/en/p/T0133), online catalogue, packaging and hazard information, undated and unpaginated. Public listing excerpts checked. Identity, package availability and hazard facts only. No vendor specifications reproduced.
3. Repository snapshot reviewed for coverage and interfaces, especially `coverage.yaml`, process manifests and `processes/sodium-methoxide-1/DESIGN.md`, D-014. Library design facts under CC BY 4.0. Issue references identify scope and history.
4. [Alcohols, Aliphatic, Ullmann's Encyclopedia of Industrial Chemistry](https://doi.org/10.1002/14356007.a01_279.pub2), pub2, §4, pp. 21–23. Issue author reports reading the production discussion. No independent access here. Bibliographic pointer only, no design inputs or reproduced material.
