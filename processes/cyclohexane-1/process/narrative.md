---
# Process narrative. Schema of this front matter: `cheme schema narrative`. Skill
# control-narrative. Each section gets a heading "## <id> <title>" below.
schema: cheme/narrative/v1
sections:
  - id: FEED
    title: Feed preparation
    equipment: [P-101]
    blocks: [FEED]
    cases: [design]
    modes: [normal]
  - id: REACT
    title: Hydrogenation reactor
    equipment: [E-101, R-101]
    blocks: [REACT]
    cases: [design]
    modes: [normal]
  - id: LOOP
    title: Hydrogen loop
    equipment: [E-102, V-101, K-101]
    blocks: [LOOP]
    cases: [design]
    modes: [normal]
  - id: STAB
    title: Stabilisation and product cooling
    equipment: [E-202, V-201, E-203, V-202, E-201]
    blocks: [STAB]
    cases: [design]
    modes: [normal]
unresolved:
  - "Startup, catalyst reduction, shutdown and turndown are not described (concept stage)."
  - "No control loops or interlocks are defined yet."
---

# Process narrative

> PROPOSED. This narrative describes the intended operation. It is not approved for
> implementation; its review status comes from the records in `reviews/`.

Values are in the design case of `process/flowsheet.yaml`; decisions in `DESIGN.md`.

## FEED Feed preparation

**Purpose.** Bring benzene to the loop pressure and join it with make-up and recycle hydrogen.
**Boundaries.** Benzene (BZF) and make-up hydrogen (H2F) at the battery limit to the mixed reactor
feed.
**Normal operation.** P-101 pumps the benzene to the loop pressure; the make-up hydrogen arrives at
that pressure (D-003) and mixes with the recycle gas from K-101 and the benzene in M-101.
**Assumptions and open points.** Sulfur-free benzene; no guard bed (I-06).

## REACT Hydrogenation reactor

**Purpose.** Hydrogenate the benzene to cyclohexane and take the heat out as steam.
**Boundaries.** Mixed feed to reactor effluent; export steam (STX) to the site header.
**Normal operation.** E-101 vaporises and heats the feed against the effluent; R-101 converts
practically all the benzene in its nickel-filled tubes while boiling water on the shell raises
600 kPa(a) steam (D-004, D-005, D-008).
**Assumptions and open points.** Conversion and selectivity ASSUMED; single steam level.

## LOOP Hydrogen loop

**Purpose.** Condense the product, recycle the excess hydrogen and purge the inerts.
**Boundaries.** Reactor effluent to the HP separator liquid, the recycle gas and the purge.
**Normal operation.** E-102 condenses the effluent on cooling water; V-101 separates gas and
liquid; SP-101 sends most of the gas to K-101 and the rest to fuel gas as the purge (D-006).
**Assumptions and open points.** Purge fraction ASSUMED; no purge hydrogen recovery (I-04).

## STAB Stabilisation and product cooling

**Purpose.** Strip the dissolved hydrogen and nitrogen from the crude product.
**Boundaries.** HP separator liquid to the product (CYHP) and the off-gas (OFFGAS).
**Normal operation.** VLV-101 lets the liquid down; E-202 heats it on LP steam; V-201 flashes it;
E-203 condenses the flash vapour and V-202 returns the condensate, its gas going to fuel gas;
E-201 cools the product (D-007).
**Assumptions and open points.** One equilibrium stage stands for the stabiliser column (I-01).
