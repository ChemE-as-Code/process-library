---
# Process narrative. Schema of this front matter: `cheme schema narrative`. Skill
# control-narrative. Each section gets a heading "## <id> <title>" below.
schema: cheme/narrative/v1
sections:
  - {id: PREP, title: Quicklime milling, equipment: [Z-101, T-101], blocks: [PREP], cases: [design], modes: [normal]}
  - {id: HYD, title: Hydration, equipment: [M-101, R-101, R-102], blocks: [HYD], cases: [design], modes: [normal]}
  - {id: DED, title: Vent dedusting, equipment: [F-101], blocks: [DED], cases: [design], modes: [normal]}
  - {id: CLS, title: Classification, equipment: [S-201, T-201, T-202], blocks: [CLS], cases: [design], modes: [normal]}
unresolved: []
---

# Process narrative

> PROPOSED. This narrative describes the intended operation at the concept stage. It is not
> approved for implementation; no control loops, trips or sequences are designed yet.

Values are in the design case of `process/flowsheet.yaml`; reasons in `DESIGN.md`.

## PREP Quicklime milling

Lump and pebble quicklime from lime-1 is milled in Z-101 to a fine hydrator feed and held in the
dry, closed bin T-101, from which a weigh feeder doses the premixer. The feed rate is what sets
the plant's output (D-003). Water must never reach the bin or the mill (D-012).

## HYD Hydration

In the premixer M-101 the quicklime meets a metered spray of process water. The hydration starts
there and runs to completion in the paddle hydrator R-101 and the seasoning chamber R-102, at
about 100 C. The water is about twice what the reaction binds: the excess boils off and carries
away the heat of hydration, so the water rate is trimmed to hold the hydrator temperature and a
dry, free-flowing product (D-006, D-007). Air is drawn in by the filter fan so that steam and
dust do not escape back to the feed (D-008).

## DED Vent dedusting

Steam and air leave through the fabric filter F-101 on top of the hydrator. The dust it
collects falls back into the hydrator; the cleaned vent goes to atmosphere. The filter is kept
warm so the steam does not condense on the bags (D-008).

## CLS Classification

The hydrate passes the air classifier S-201. The fine product goes to the silo T-201; the
coarse, carbonate-rich grit with unhydrated cores goes to the bin T-202 and to landfill (D-009).
