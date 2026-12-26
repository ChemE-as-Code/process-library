---
# Process narrative. Schema of this front matter: `cheme schema narrative`. Skill
# control-narrative. Each section gets a heading "## <id> <title>" below.
schema: cheme/narrative/v1
sections:
  - {id: DISS, title: Dissolution and filtration, blocks: [DISS], cases: [design], modes: [normal]}
  - {id: CARB, title: Carbonation and crystal separation, blocks: [CARB], cases: [design], modes: [normal]}
  - {id: DRY, title: Drying and sizing, blocks: [DRY], cases: [design], modes: [normal]}
unresolved: []
---

# Process narrative

> PROPOSED. This narrative describes the intended operation at the concept stage. It is not
> approved for implementation; no control loops, trips or sequences are designed yet.

Values are in the design case of `process/flowsheet.yaml`; reasons in `DESIGN.md`.

## DISS Dissolution and filtration

**Purpose.** Make a clear carbonate solution, so that only bicarbonate crystallises later.

**Normal operation.** Mother liquor returns from the centrifuge at 75 °C. T-101 heats it to 85 °C,
which leaves room for the soda ash to dissolve. The make-up water replaces what the reaction, the
purge, the vent and the dryer take. P-101 presses the solution through the filter F-101.

## CARB Carbonation and crystal separation

**Purpose.** Turn the carbonate into bicarbonate and grow crystals that can be washed.

**Normal operation.**
1. K-101 blows the carbon dioxide into the stirred R-201 at 157 kPa(a).
2. Bicarbonate is less soluble than carbonate and crystallises. P-201 circulates slurry through
   E-201, which removes the heat and holds 75 °C.
3. A small vent keeps inert gas from building up.
4. S-201 separates the crystals and washes them with a little water. The liquor returns to T-101; a
   purge of 1.1 % of it takes the chloride of the soda ash out.

## DRY Drying and sizing

**Purpose.** Remove the water without decomposing the bicarbonate.

**Normal operation.** K-301 blows air through the steam heater H-301 into the dryer D-301, in the
same direction as the crystals: the hottest air meets the wettest cake, and the crystals leave at
60 °C at most. F-301 returns the dust. SC-301 screens the product and mills the oversize.
