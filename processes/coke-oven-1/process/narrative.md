---
# Process narrative. Schema of this front matter: `cheme schema narrative`. Skill
# control-narrative. Each section gets a heading "## <id> <title>" below.
schema: cheme/narrative/v1
sections:
  - {id: BAT, title: Battery and underfiring, blocks: [BAT, UFR], cases: [design], modes: [normal]}
  - {id: QCH, title: Pushing and quenching, blocks: [QCH], cases: [design], modes: [normal]}
  - {id: GCT, title: Gas cooling and tar separation, blocks: [GCT], cases: [design], modes: [normal]}
  - {id: GCL, title: Gas cleaning, blocks: [GCL], cases: [design], modes: [normal]}
unresolved: []
---

# Process narrative

> PROPOSED. This narrative describes the intended operation at the concept stage. It is not
> approved for implementation; no control loops, trips or sequences are designed yet.

Values are in the design case of `process/flowsheet.yaml`; reasons in `DESIGN.md`.

## BAT Battery and underfiring

**Purpose.** Heat the coal without air until its volatile matter has left and coke remains
(DESIGN.md D-004), with heat from burning the plant's own clean gas (D-007).

**Normal operation.**
1. A larry car charges the moist blend into an empty hot oven. The ovens are charged and pushed in
   turn, so that the battery as a whole gives a steady gas flow.
2. Heating flues in the walls between the ovens burn clean gas with air preheated in regenerators.
   The flow in the flues reverses at intervals.
3. The raw gas leaves through ascension pipes into the collecting main, which is kept slightly
   above atmospheric pressure so that no air enters the ovens.
4. The waste gas goes to the battery stack.

**Open points.** The oven cycle is averaged over the year. Surplus and raw gas flaring are not
quantified (D-012).

## QCH Pushing and quenching

**Purpose.** Bring the hot coke out and cool it before it burns (D-005).

**Normal operation.**
1. A ram pushes the coke from the oven into the quench car. A hood collects the fume and a fabric
   filter cleans it.
2. The car goes under the quench tower, where water is sprayed on the coke. The steam leaves
   through baffles.
3. The coke drains on the wharf and is screened. The breeze is part of the product.

**Open points.** The water held by the drained coke is not carried (L-4).

## GCT Gas cooling and tar separation

**Purpose.** Cool the raw gas and take out its water and tar (D-006).

**Normal operation.**
1. Flushing liquor is sprayed into the ascension pipes and cools the gas by evaporation.
2. Primary coolers bring the gas to near ambient temperature. Water and tar condense.
3. The decanter separates the tar from the liquor, and an electrostatic precipitator removes the
   tar mist.
4. The exhauster draws the gas from the battery and pushes it through the gas cleaning.

## GCL Gas cleaning

**Purpose.** Take out hydrogen sulfide, ammonia and benzole so that the gas can be burnt under the
ovens and sent out (D-006).

**Normal operation.**
1. Scrubbers with ammonia liquor absorb the H2S and the ammonia. A still strips the liquor with
   steam and sends the acid gas to the Claus plant.
2. The Claus plant burns the ammonia to nitrogen and makes liquid sulfur. Its tail gas returns to
   the coke oven gas, so that it has no stack of its own.
3. Wash oil absorbs the benzole, and a steam still recovers it.
4. The clean gas is split between the underfiring and export.
5. The surplus condensate goes to the biological waste water treatment outside the boundary.

**Utilities.** LP steam heats the stills and cooling water serves the coolers.
