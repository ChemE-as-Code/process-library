---
# Process narrative. Schema of this front matter: `cheme schema narrative`.
schema: cheme/narrative/v1
sections:
  - {id: BLEND, title: Batch blending, equipment: [P-101, E-101, V-101], blocks: [HEAT, BLND], cases: [design], modes: [normal]}
  - {id: FILTER, title: Filtration and cooling, equipment: [P-102, F-101, E-102], blocks: [FILT], cases: [design], modes: [normal]}
unresolved: []
---

# Process narrative

> PROPOSED. This narrative describes the intended operation at the concept stage. It is not
> approved for implementation; no control loops, trips or sequences are designed yet.

Values are in `process/flowsheet.yaml`, the step times in `process/recipe.yaml`, reasons in
`DESIGN.md`.

## BLEND Batch blending

The two base oils are metered one after the other by P-101 through the steam heater E-101 into the
blending vessel V-101. The additives are then dosed under agitation, the zinc dithiophosphate, the
antioxidants, the minor organic additives and the defoamer. After the agitation time a sample is
analysed and the batch is corrected or released.

## FILTER Filtration and cooling

P-102 empties the vessel through the filter F-101 while the oil is hot and thin; E-102 cools it
before bulk storage. Spent filter elements, samples and drains take a little oil to the waste oil
tank.
