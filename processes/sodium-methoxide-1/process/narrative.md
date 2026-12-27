---
# Process narrative. Schema of this front matter: `cheme schema narrative`. Skill
# control-narrative. Each section gets a heading "## <id> <title>" below.
schema: cheme/narrative/v1
sections:
  - {id: RXN, title: Reaction column and methanol feed, equipment: [V-101, P-101, E-101, R-101, E-102], blocks: [RXN], cases: [design], modes: [normal]}
  - {id: SEP, title: Methanol / water rectifier, equipment: [C-201], blocks: [SEP], cases: [design], modes: [normal]}
unresolved: []
---

# Process narrative

> PROPOSED. This narrative describes the intended operation at the concept stage. It is not
> approved for implementation; no control loops, trips or sequences are designed yet.

Values are in the design case of `process/flowsheet.yaml`; reasons in `DESIGN.md`.

## RXN Reaction column and methanol feed

Fresh methanol and the recycled distillate of C-201 meet in the feed drum V-101, are pumped by
P-101 and vaporised in E-101. The vapour enters the bottom of the reaction column R-101; 50 wt%
caustic soda is fed near the top. The caustic soda reacts with methanol to sodium methoxide and
water, and the rising methanol vapour carries the water out of the top, so that the solution
leaving the bottom holds 30 wt% sodium methoxide in methanol with traces of caustic soda and
water. The column runs without reflux. The product is cooled in E-102 and goes to storage under dry
inert gas. The whole plant is kept dry and under inert gas, because water turns the methoxide
back into caustic soda.

## SEP Methanol / water rectifier

The column's overhead (methanol with about 4 wt% water, at its dew point) is fed as vapour to
C-201. The distillate is dry methanol (about 30 ppm water by weight) that returns to V-101; the
bottoms are the reaction water with 1 wt% methanol, to wastewater treatment. The condenser
rejects heat to cooling water, the reboiler takes LP steam.
