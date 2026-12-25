---
# Process narrative. Schema of this front matter: `cheme schema narrative`. Skill
# control-narrative. Each section gets a heading "## <id> <title>" below.
schema: cheme/narrative/v1
sections:
  - id: CHL
    title: Chlorination
    equipment: [C-101, E-102, V-102, R-101, E-101, V-101]
    blocks: [CHL]
    cases: [design]
    modes: [normal]
  - id: CAT
    title: Catalyst recovery and hydrolysis
    equipment: [C-102, R-102]
    blocks: [CAT]
    cases: [design]
    modes: [normal]
  - id: HDC
    title: Hydrodechlorination
    equipment: [E-201, R-201, E-202, V-201, A-201, K-201]
    blocks: [HDC]
    cases: [design]
    modes: [normal]
  - id: HCA
    title: Hydrochloric acid
    equipment: [A-301]
    blocks: [HCA]
    cases: [design]
    modes: [normal]
  - id: DIS
    title: Distillation and dilution
    equipment: [C-301, C-302, M-301, E-301]
    blocks: [DIS, DIL]
    cases: [design]
    modes: [normal]
unresolved:
  - "No control loops, sequences or interlocks are drafted yet (concept stage, no P&ID): startup, shutdown and turndown are not described."
---

# Process narrative

> PROPOSED. This narrative describes the intended operation. It is not approved for
> implementation; its review status comes from the records in `reviews/`.

Do not repeat values here: refer to the operating case in `process/flowsheet.yaml`. No loops,
sequences or trips exist yet at the concept stage.

## CHL Chlorination

**Purpose.** Convert acetic acid with chlorine to monochloroacetic acid and return the volatile
catalyst from the off-gas.

**Boundaries.** From the fresh acetic acid (S1), acetic anhydride (S2) and chlorine (S4), with the
recycles S11 and S32, to the crude (S7) and the HCl gas (S10).

**Normal operation.** The fresh acetic acid with a little acetic anhydride washes the off-gas in
C-101. The anhydride takes up HCl and becomes acetyl chloride, the catalyst, and the cold acid
absorbs the acid chlorides the gas carries. The liquor joins the recycled catalyst and acetic
acid in V-102, where the recycled water reacts with acid chloride, and feeds R-101. Chlorine
bubbles through the boiling liquid and is almost all converted; the vapour takes the heat of
reaction to E-101, whose condensate returns.

**Modes.** Only normal operation is described.

**Assumptions and open points.** The product distribution is that of one patent example; no
kinetics are used (DESIGN.md D-004, I-01).

## CAT Catalyst recovery and hydrolysis

**Purpose.** Keep the acid chlorides in the chlorination and out of the palladium catalyst.

**Boundaries.** From the crude (S7) to the recovered catalyst (S11) and the hydrolysed acid (S15).

**Normal operation.** C-102 takes the acid chlorides overhead with part of the acetic acid under a
light vacuum. In R-102 a small excess of water turns what is left into acetic acid and HCl.

**Modes.** Only normal operation is described.

**Assumptions and open points.** The column split is ASSUMED (D-006).

## HDC Hydrodechlorination

**Purpose.** Convert the dichloroacetic acid, which cannot be distilled off, back to
monochloroacetic acid.

**Boundaries.** From the hydrolysed acid (S15), the fresh hydrogen (S17) and the scrubbing water
(S25) to the hydrogenated acid (S24), the weak hydrochloric acid (S26) and the purge (S28).

**Normal operation.** The acid is heated by the reactor effluent in E-201 and trickles with
hydrogen over the palladium catalyst in R-201, which runs adiabatically. E-202 cools and
partly condenses the effluent; the gas, hydrogen with part of the HCl and a little acid vapour, is
separated in V-201, freed of HCl in A-201 with the water of the hydrochloric acid and recycled by
K-201; a small purge keeps inerts from building up.

**Modes.** Only normal operation is described. The catalyst is replaced at intervals (D-007).

**Assumptions and open points.** Over-hydrogenation, heavies and catalyst life are ASSUMED (D-007,
I-02).

## HCA Hydrochloric acid

**Purpose.** Make a saleable acid of the HCl.

**Boundaries.** From the HCl gas (S10) and the weak acid (S26) to the hydrochloric acid (S30) and
the tail gas (S31).

**Normal operation.** A-301 absorbs the HCl in a cooled falling film; the tail gas, the oxygen of the
chlorine with the unconverted chlorine, goes to the site's caustic vent scrubber.

**Modes.** Only normal operation is described.

**Assumptions and open points.** The acetic acid the gas carries ends in the acid (D-008).

## DIS Distillation and dilution

**Purpose.** Separate the monochloroacetic acid from acetic acid and heavies and make the 75 wt%
solution.

**Boundaries.** From the hydrogenated acid (S24) to the product solution (S38), the light ends
(S32) and the heavy ends (S35).

**Normal operation.** C-301 takes acetic acid, water and HCl overhead, which return to V-102.
C-302 distils the monochloroacetic acid from the heavies under a deeper vacuum, its condenser on
tempered water so that the acid does not freeze. The molten acid is diluted in M-301 and trimmed
in E-301. The heavies go to incineration.

**Modes.** Only normal operation is described.

**Assumptions and open points.** Splits and refluxes are ASSUMED (D-009, I-03).
