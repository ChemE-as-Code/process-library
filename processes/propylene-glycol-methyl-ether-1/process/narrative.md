---
# Process narrative. Schema of this front matter: `cheme schema narrative`. Skill
# control-narrative. Each section gets a heading "## <id> <title>" below.
schema: cheme/narrative/v1
sections:
  - id: RXN
    title: Feed mixing and reaction
    equipment: [P-101, R-101]
    blocks: [RXN]
    cases: [design]
    modes: [normal]
  - id: MRC
    title: Methanol recovery, recycle and purge
    equipment: [C-201]
    blocks: [MRC]
    cases: [design]
    modes: [normal]
  - id: PUR
    title: PGME, isomer-cut and DPGME columns
    equipment: [C-301, E-301, C-302, E-302, C-303, E-303, E-304]
    blocks: [PUR]
    cases: [design]
    modes: [normal]
unresolved:
  - "No loops, sequences or trips are defined yet (control/*.yaml). The ratio controls of methanol and catalyst to propylene oxide and a high-temperature trip on R-101 (DESIGN.md D-003, I-02) are named here only."
---

# Process narrative

> PROPOSED. Concept level, not approved; its review status is `unreviewed`. Values are in
> `process/flowsheet.yaml`; the reasons in `DESIGN.md`.

## RXN Feed mixing and reaction

**Purpose.** Convert all the propylene oxide into PGME and its heavier ethers.
**Boundaries.** Propylene oxide (S1), fresh methanol (S2), catalyst solution (S3) and the
methanol recycle (S4) in; the reactor effluent (S7) to C-201.
**Normal operation.** The four liquids are mixed and pumped to reactor pressure (P-101). The
methanol and catalyst flows follow the oxide flow at fixed molar ratios (design
specifications in the flowsheet, D-003). The cold feed passes the reactor shell, takes up the
reaction heat and then flows through the tubes, so no utility serves R-101.
**Assumptions and open points.** Complete conversion; the outlet temperature is above the
reference design's limit (I-02); the split is the Rotterdam node's (D-004, I-01).

## MRC Methanol recovery, recycle and purge

**Purpose.** Recover the excess methanol for the reactor.
**Boundaries.** The reactor effluent (S7) in; the recycle (S4), the purge (S10, to
incineration) and the methanol-free bottoms (S9, to C-301) out.
**Normal operation.** C-201 runs near atmospheric pressure on LP steam with a cooling-water
condenser; its distillate returns to the reactor less a small liquid purge (D-005).
**Assumptions and open points.** The light impurities the purge removes are not modelled.

## PUR PGME, isomer-cut and DPGME columns

**Purpose.** Make PGME and DPGME of sales grade and separate the 2-isomer and the heavy ethers.
**Boundaries.** C-201 bottoms in; PGME and DPGME to storage, the isomer cut and the residue
with the catalyst to incineration.
**Normal operation.** Three vacuum columns on MP steam with cooling-water condensers, each
with its vacuum system; the products are cooled to storage temperature (E-301 to E-304,
D-006, D-007).
**Assumptions and open points.** Component splits at the node's shares; stage counts not
checked (I-03); no heat integration (I-05).
