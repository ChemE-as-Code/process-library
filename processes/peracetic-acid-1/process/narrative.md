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

**Purpose.** Let the reaction approach its equilibrium at 20 C (D-004, D-005).

**Normal operation.** The mixture overflows through R-101 to R-104, each stirred, cooled with chilled
water and open to a vent, through which the oxygen of the slow decomposition leaves. R-104 leaves at 97 % of the equilibrium.

**Assumptions and open points.** No limit temperature is set: the thermal
stability of this formulation is not known (I-03). The emergency vents are not sized (I-01); vapour in the vents is
not estimated (I-05).

## FIN Filtration and storage

**Purpose.** Remove fines, which would catalyse decomposition, and hold one day of product while the
reaction goes on.

**Normal operation.** P-201 sends the solution through F-201 to T-201, a stirred, chilled, vented
and bunded tank at 20 C. It leaves there at 99.1 % of the equilibrium, 14.4 wt% peracetic acid, for filling
outside the boundary; the rest of the reaction follows in the container (D-005).

**Assumptions and open points.** Filter cartridges and rinses are not counted (I-06). A low level in
T-201 shortens the hold: below about 54 % of the working volume the product misses the ASSUMED design
target of 14.3 wt% (D-002, D-005).
