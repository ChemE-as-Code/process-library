---
# Process narrative. Schema of this front matter: `cheme schema narrative`. Skill
# control-narrative. Each section gets a heading "## <id> <title>" below.
schema: cheme/narrative/v1
sections:
  - {id: CALC, title: Ore calcination, equipment: [R-101, F-101], blocks: [CALC], cases: [design], modes: [normal]}
  - {id: LEACH, title: Dissolution and insolubles removal, equipment: [R-201, T-201, T-202, A-201, E-202], blocks: [LEACH], cases: [design], modes: [normal]}
  - {id: CRYST, title: Crystallisation and dewatering, equipment: [X-301, S-301, V-301], blocks: [CRYST], cases: [design], modes: [normal]}
  - {id: DRYING, title: Dehydration to dense soda ash, equipment: [DR-401], blocks: [DRYING], cases: [design], modes: [normal]}
unresolved: []
---

# Process narrative

> PROPOSED. This narrative describes the intended operation. It is not approved for
> implementation; its review status comes from the records in `reviews/`.

Values are in the design case of `process/flowsheet.yaml`; decisions (D-nnn) in `DESIGN.md`. Only
normal operation is described: control loops, start-up and trips come at basic engineering.

## CALC Ore calcination

**Purpose.** Turns the trona of the crushed ore into crude soda ash and drives off its CO2 and
water (D-004).
**Boundaries.** From the crushed ore at the plant gate (S1) to the calcined ore (S4) and the
stack (S7).
**Normal operation.** The ore meets the combustion gas of natural gas in a rotary kiln. Cyclones
and a precipitator take the dust, itself mostly soda ash, out of the gas and return it.
**Assumptions and open points.** Complete decomposition; NOx, CO and unburnt organics of the ore
are not estimated.

## LEACH Dissolution and insolubles removal

**Purpose.** Dissolves the soda ash and leaves the shale behind (D-005).
**Boundaries.** From S4, the evaporator condensate (S15) and make-up water (S14) to the treated
liquor (S12) and the tailings (S13).
**Normal operation.** Weak liquor dissolves the calcined ore to a nearly saturated liquor. A
clarifier settles the insolubles, whose liquor is washed out in a thickener with the plant's
condensate and the make-up water; the wash becomes the weak liquor. Activated carbon and a filter
take organics and fines out of the clear liquor. A small trim cooler on the condensate holds the
dissolver temperature.

## CRYST Crystallisation and dewatering

**Purpose.** Evaporates water so that sodium carbonate monohydrate crystallises, below its
transition to the anhydrous salt, and separates the crystals (D-006, D-007).
**Boundaries.** From S12 to the cake (S18), the condensate (S15) and the purge (S21).
**Normal operation.** Three effects in series on the vapour side and parallel on the liquor side.
Centrifuges dewater the crystals; the mother liquor returns, less a purge that keeps organic
carbon, chloride and sulfate in check.

## DRYING Dehydration to dense soda ash

**Purpose.** Drives off the crystal water; the crystals keep their shape, which gives the dense
grade (D-008).
**Boundaries.** From S18 to the product (S22) and the dryer vent (S23).
**Normal operation.** A rotary dryer heated by steam tubes, so that no combustion gas touches the
product; dust is collected from the vent.
