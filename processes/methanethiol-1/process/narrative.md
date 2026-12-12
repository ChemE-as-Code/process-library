---
# Process narrative. Schema of this front matter: `cheme schema narrative`. Skill
# control-narrative. Each section gets a heading "## <id> <title>" below.
schema: cheme/narrative/v1
sections:
  - {id: HSY, title: H2S synthesis, equipment: [R-101, K-101], blocks: [HSY], cases: [design], modes: [normal]}
  - {id: RXN, title: Thiolation, equipment: [V-201, P-201, E-201, R-201], blocks: [RXN], cases: [design], modes: [normal]}
  - {id: REC, title: "Condensation, recycle and purge", equipment: [E-202, E-203, V-202, K-201, P-202, C-301], blocks: [REC], cases: [design], modes: [normal]}
  - {id: DIS, title: Distillation, equipment: [C-302, E-301, C-303, C-304], blocks: [DIS], cases: [design], modes: [normal]}
unresolved: []
---

# Process narrative

> PROPOSED. This narrative describes the intended operation at the concept stage. It is not
> approved for implementation; no control loops, trips or sequences are designed yet.

Values are in the design case of `process/flowsheet.yaml`; reasons in `DESIGN.md`.

## HSY H2S synthesis

Molten sulfur is fed to R-101, where hydrogen bubbles through the melt over a CoMo catalyst and
forms hydrogen sulfide. The excess sulfur the gas carries is condensed back into the melt; the
reaction heat goes to cooling water. K-101 compresses the H2S into the reaction loop. The sulfur
feed sets the H2S available to the loop and with it the H2S/methanol ratio at the reactor
(DESIGN.md D-004, D-009).

## RXN Thiolation

Fresh and recovered methanol are collected in V-201 and pumped by P-201 into the mixed fresh and
recycle gas, where they evaporate. E-201 heats the feed against the reactor effluent. R-201, a
cooled multitubular reactor with caesium tungstate on alumina, converts the methanol with the
excess H2S to methyl mercaptan and water, with dimethyl sulfide and dimethyl ether as
by-products; a salt circuit takes the reaction heat to cooling water (D-005, D-006).

## REC Condensation, recycle and purge

The effluent leaves E-201, is cooled in E-202 (cooling water) and E-203 (chilled water) and
separated in V-202. The H2S-rich gas and the overhead of the H2S stripper C-301 form the recycle;
a fixed share is purged as acid gas to the site's sulfur recovery, and K-201 returns the rest to
the reactor feed. P-202 pumps the condensate into C-301, which strips the dissolved H2S at a
pressure high enough for its partial condenser to run on chilled water (D-007, D-008).

## DIS Distillation

C-302 takes the methyl mercaptan overhead; E-301 cools it to the delivery temperature. C-303
separates the reaction water, sent to wastewater treatment, from the methanol and DMS, and C-304
takes the DMS overhead as a by-product and returns the methanol to V-201 (D-008).
