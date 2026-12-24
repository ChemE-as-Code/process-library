---
# Process narrative. Schema of this front matter: `cheme schema narrative`. Skill
# control-narrative. Each section gets a heading "## <id> <title>" below.
schema: cheme/narrative/v1
sections:
  - {id: PREP, title: Feed preparation, blocks: [PREP], cases: [design], modes: [normal]}
  - {id: GEN, title: Generation and salt separation, blocks: [GEN], cases: [design], modes: [normal]}
  - {id: ABS, title: Gas cooling and absorption, blocks: [ABS], cases: [design], modes: [normal]}
unresolved: []
---

# Process narrative

> PROPOSED. This narrative describes the intended operation at the concept stage. It is not
> approved for implementation; no control loops, trips or sequences are designed yet.

Values are in the design case of `process/flowsheet.yaml`; reasons in `DESIGN.md`.

## PREP Feed preparation

**Purpose.** Bring the solid chlorate and the methanol into solution, each in its own system.

**Normal operation.** Chlorate crystal dissolves in warm water in T-101; steam makes up the heat
the salt takes from the water. Methanol is diluted in line. The two solutions meet only in the
generator's circulating liquor.

## GEN Generation and salt separation

**Purpose.** Make chlorine dioxide, evaporate the water that comes with the feeds and crystallise
the salt, all in one vessel (D-001).

**Normal operation.**
1. P-201 circulates the acid slurry through the reboiler E-201 and back to R-201, where it boils
   under vacuum.
2. Chlorate, methanol and acid enter this loop. The chlorine dioxide leaves at once with the water
   vapour, which dilutes it; an air bleed adds to the dilution (D-006).
3. Sodium sesquisulfate crystallises. A side stream of slurry goes to the filter F-201, where the
   cake is washed. Filtrate and wash return to the generator.

## ABS Gas cooling and absorption

**Purpose.** Turn the gas into a cold, dilute solution before it can decompose.

**Normal operation.**
1. E-301 condenses most of the steam and cools the gas to 30 °C, not lower: the water vapour left
   still dilutes the chlorine dioxide, and colder gas is richer in it (D-011).
2. Condensate and gas enter C-301, where chilled water absorbs the chlorine dioxide with the
   chlorine, the formic acid and the unreacted methanol.
3. K-301 holds the vacuum. Most of the water vapour of the tail gas condenses in it on compression
   and goes to the mill's effluent treatment (D-012). C-302 washes the
   discharged gas with fresh chilled water, which then runs to C-301.
4. P-301 sends the solution to the mill's storage.
