---
# Process narrative. Schema of this front matter: `cheme schema narrative`. Skill
# control-narrative. Each section gets a heading "## <id> <title>" below.
schema: cheme/narrative/v1
sections:
  - {id: RXN, title: Feeds and three-stage reaction, equipment: [V-101, P-101, P-102, R-101, E-101, R-102, R-103], blocks: [RXN], cases: [design], modes: [normal]}
  - {id: SEP, title: "MMA recovery, dewatering and NMP distillation", equipment: [V-201, C-201, C-202, C-203, E-301], blocks: [SEP], cases: [design], modes: [normal]}
unresolved: []
---

# Process narrative

> PROPOSED. This narrative describes the intended operation at the concept stage. It is not
> approved for implementation; no control loops, trips or sequences are designed yet.

Values are in the design case of `process/flowsheet.yaml`; reasons in `DESIGN.md`.

## RXN Feeds and three-stage reaction

Fresh liquid MMA from methylamines-1 and the MMA recycled from C-201 meet in the feed drum V-101
at about 6 bar. P-102 pumps the MMA and P-101 the GBL to the reaction pressure, about 50 bar, so
that the mixture stays liquid throughout. No catalyst and no water are added. In the first
adiabatic stage R-101 the GBL and the excess MMA form the hydroxyamide within minutes, and the
mixture warms to about 190 C. The interstage exchanger E-101 heats it to the second stage's
inlet temperature with the hot effluent of that stage. In R-102 and R-103, each with a residence
time of hours, the hydroxyamide closes the ring to NMP and water; almost all of the GBL is
converted. The hot effluent leaves R-103 for the let-down valve.

## SEP MMA recovery, dewatering and NMP distillation

The effluent is let down to about 6 bar through V-201 and flashes partly. C-201 strips the excess
MMA overhead; its condensate returns to V-101. The column needs no reboiler: the hot flashed feed
brings more heat than its products carry away, and the condenser takes the rest. The bottoms (NMP,
water, a little hydroxyamide and traces of MMA) go to C-202, which takes the reaction water
overhead under vacuum to wastewater treatment. C-203, at deeper vacuum, distils NMP overhead; the
heavy by-products leave in its bottoms with some NMP to incineration. The product is cooled in
E-301 and goes to storage. The reboilers take MP steam (C-202) and LP steam (C-203); the
condensers and the product cooler reject heat to cooling water.
