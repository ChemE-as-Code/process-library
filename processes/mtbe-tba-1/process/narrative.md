---
# Process narrative. Schema of this front matter: `cheme schema narrative`. Skill
# control-narrative. Each section gets a heading "## <id> <title>" below.
schema: cheme/narrative/v1
sections:
  - id: ETH
    title: Etherification
    equipment: [R-101, E-101, R-102]
    blocks: [ETH]
    cases: [design]
    modes: [normal]
  - id: SEP
    title: MTBE recovery
    equipment: [E-102, C-101, E-103]
    blocks: [SEP]
    cases: [design]
    modes: [normal]
unresolved:
  - "No control loops, sequences or interlocks are drafted yet (concept stage, no P&ID): startup, shutdown, turndown and loss of reactor cooling are not described."
---

# Process narrative

> PROPOSED. This narrative describes the intended operation. It is not approved for
> implementation; its review status comes from the records in `reviews/`.

Do not repeat values here: refer to the operating case in `process/flowsheet.yaml`. No loops,
sequences or trips exist yet at the concept stage.

## ETH Etherification

**Purpose.** React isobutene with methanol to MTBE over strongly acidic ion-exchange resin.

**Boundaries.** From the isobutene feed (S1), the methanol feed (S2) and the recycle (S10) to the
effluent of the second bed (S6).

**Normal operation.** The three liquids are pumped to the reactor pressure and mixed; the methanol
feed follows the isobutene so that the mixture keeps its methanol excess. R-101 converts most of
the isobutene in cooled tubes. E-101 cools the effluent, and R-102 converts part of the rest at a
lower temperature, where the equilibrium is better. The pressure keeps everything liquid. A little
isobutene dimerises, and the water traces of the feeds turn into tert-butanol.

**Modes.** Only normal operation is described. The resin is replaced at intervals.

**Assumptions and open points.** The conversions are assumed below the calculated equilibrium
(DESIGN.md D-004). The reaction is exothermic and the feed holds no inert C4, so cooling of R-101
is essential; loss of cooling is not studied yet (I-06).

## SEP MTBE recovery

**Purpose.** Separate MTBE from unreacted isobutene and methanol and return these to the reactor.

**Boundaries.** From the reactor effluent (S6) to the product (S13), the purge (S9) and the recycle
(S10).

**Normal operation.** E-102 heats the column feed with the hot product. C-101 takes the isobutene
and all the methanol overhead, together with the MTBE that the methanol azeotrope needs at this
pressure. The condensate returns to the reactor; a small purge keeps light impurities from
building up. MTBE leaves the bottom with the heavy by-products and is cooled in E-102 and E-103.

**Modes.** Only normal operation is described.

**Assumptions and open points.** The split is assumed and checked by a stage calculation on a
predictive activity model (DESIGN.md D-005, I-02). The purge is not sized on an impurity analysis
(I-03).
