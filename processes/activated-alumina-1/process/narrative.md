---
# Process narrative. Schema of this front matter: `cheme schema narrative`.
schema: cheme/narrative/v1
sections:
  - id: FLASH
    title: Flash dehydration and cooling
    blocks: [FDH]
    cases: [design]
    modes: [normal]
  - id: FORM
    title: Grinding, ball forming and rehydration
    blocks: [FRM]
    cases: [design]
    modes: [normal]
  - id: ACTIV
    title: Drying and reactivation
    blocks: [ACB]
    cases: [design]
    modes: [normal]
unresolved: []
---

# Process narrative

> PROPOSED. Concept level, not approved; its review status is `unreviewed`. Values are
> in `process/flowsheet.yaml` and `process/design-basis.yaml`, not repeated here.

## FLASH Flash dehydration and cooling

**Purpose.** Dehydrate Bayer aluminium hydroxide for seconds in hot gas to a partly dehydrated,
nearly amorphous alumina, separate it from the steam and cool it.
**Boundaries.** From the hydroxide feed (S1) to the cooled powder (S5) and the steam vent (S4).
**Normal operation.** The solids and steam leave the flash calciner together and separate in a
cyclone; the powder is cooled with air.
**Assumptions and open points.** Conversion, outlet temperature and the hot-gas supply are assumed
(D-004, D-007, I-03).

## FORM Grinding, ball forming and rehydration

**Purpose.** Grind the powder fine, form balls with water in a pan agglomerator and let the
alumina rehydrate to bayerite, which hardens the balls.
**Boundaries.** Powder (S5) and water (S7) in, cured balls (S9) out.
**Assumptions and open points.** Water ratio and rehydration extent are assumed (D-004, D-005).

## ACTIV Drying and reactivation

**Purpose.** Dry the cured balls and reactivate them at about 725 K to the target loss on
ignition, then separate the steam.
**Boundaries.** Cured balls (S9) in, activated balls (S13) and the vents (S11, S14) out.
**Assumptions and open points.** Loss on ignition target, conversion and duties are assumed
(D-004, D-008); cooling of the hot product and dust removal are outside the boundary.
