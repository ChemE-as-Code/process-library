---
# Process narrative. Schema of this front matter: `cheme schema narrative`. Skill
# control-narrative. Each section gets a heading "## <id> <title>" below.
schema: cheme/narrative/v1
sections:
  - id: DOS
    title: Dosing and mixing
    equipment: [T-101, P-101, P-102, P-103, P-104, X-101]
    blocks: [DOS]
    cases: [design]
    modes: [normal]
  - id: AGE
    title: Ageing
    equipment: [R-101, R-102, R-103, R-104]
    blocks: [AGE]
    cases: [design]
    modes: [normal]
  - id: FIN
    title: Filtration and storage
    equipment: [P-201, F-201, T-201]
    blocks: [FIN]
    cases: [design]
    modes: [normal]
unresolved: []
---

# Process narrative

> PROPOSED. This narrative describes the intended operation. It is not approved for
> implementation; its review status comes from the records in `reviews/`.

Values are in the operating case of `process/flowsheet.yaml`. No control loops, sequences or trips
are defined yet (concept stage).

## DOS Dosing and mixing

**Purpose.** Bring the reagents together in the fixed ratio of the recipe (D-003).

**Normal operation.** T-101 holds demineralised water with the two stabilisers. P-104 and P-101 dose this
water and the hydrogen peroxide first, then P-102 adds the acetic acid and P-103 the sulfuric acid.
X-101 mixes them in line.

**Assumptions and open points.** Ratio control and its trip are not designed (I-01).

## AGE Ageing

**Purpose.** Let the reaction approach its equilibrium at a safe temperature (D-004, D-005).

**Normal operation.** The mixture overflows through R-101 to R-104, each stirred, cooled with chilled
water and open to a vent, through which the oxygen of the slow decomposition leaves.

**Assumptions and open points.** The emergency vents are not sized (I-01); vapour in the vents is
not estimated (I-05).

## FIN Filtration and storage

**Purpose.** Remove fines, which would catalyse decomposition, and hold one day of product.

**Normal operation.** P-201 sends the solution through F-201 to the vented, bunded tank T-201, from
which it goes to filling outside the boundary. The last of the reaction finishes here (D-005).

**Assumptions and open points.** Filter cartridges and rinses are not counted (I-06).
