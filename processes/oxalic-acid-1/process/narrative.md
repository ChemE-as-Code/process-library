---
# Process narrative. Schema of this front matter: `cheme schema narrative`. Skill
# control-narrative. Each section gets a heading "## <id> <title>" below.
schema: cheme/narrative/v1
sections:
  - {id: OXI, title: Oxidation and nitrogen oxide recovery, equipment: [R-101, C-201], blocks: [OXI], cases: [design], modes: [normal]}
  - {id: CRY, title: "Crystallisation, wash and mother liquor concentration", equipment: [K-301, E-301], blocks: [CRY], cases: [design], modes: [normal]}
  - {id: DRY, title: Drying, equipment: [D-401], blocks: [DRY], cases: [design], modes: [normal]}
unresolved: []
---

# Process narrative

> PROPOSED. This narrative describes the intended operation at the concept stage. It is not
> approved for implementation; no control loops, trips or sequences are designed yet.

Values are in the design case of `process/flowsheet.yaml`; reasons in `DESIGN.md`.

## OXI Oxidation and nitrogen oxide recovery

The circulating mother liquor (sulfuric acid, nitric acid and water with a little oxalic acid),
the wash filtrate and the make-ups of 60 wt% nitric acid and 98.5 wt% sulfuric acid are mixed and
fed to the agitated oxidation reactor R-101; ethylene glycol is dosed into the acid, never the
other way round, and oxygen is dispersed into the liquor. The glycol is oxidised to oxalic acid
by nitric acid; the NO formed is turned back into nitric acid by the oxygen in the same liquor.
Cooling coils hold the reactor at its temperature. The off-gas (oxygen, NO, N2O, CO2, argon)
passes to the absorber C-201, where the concentrated mother liquor from E-301 takes up the
remaining NO as nitric acid with the off-gas's oxygen; the absorber liquor joins the reactor feed
and the tail gas goes to the stack. The tail gas carries the N2O, which this base case does not
abate (DESIGN.md D-005).

## CRY Crystallisation, wash and mother liquor concentration

The reactor liquor is cooled in the crystalliser K-301, where oxalic acid dihydrate crystallises.
A centrifuge separates the crystals from the mother liquor and washes the cake with demineralised
water; the wash filtrate returns to the reactor. One per cent of the mother liquor is purged to
neutralisation to hold impurities down; the rest is concentrated in the vacuum concentrator E-301,
which takes out the water that enters with the nitric acid and the wash and the reaction water the
hydrate does not take up. The condensate, weak nitric acid, goes to effluent treatment; the
concentrated liquor goes to the absorber C-201. The water removal and its nitric acid loss are this
design's assumption, not a patent's (DESIGN.md D-007, I-01).

## DRY Drying

The washed cake is dried with warm air in D-401 below the dihydrate's melting point, so that the
crystal water stays and only the adhering water and acid leave with the vent. The dried dihydrate
goes to storage.
