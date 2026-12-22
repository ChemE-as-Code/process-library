---
# Process narrative. Schema of this front matter: `cheme schema narrative`. Skill
# control-narrative. Each section gets a heading "## <id> <title>" below.
schema: cheme/narrative/v1
sections:
  - {id: RXN, title: Methanol vaporisation and dehydration, equipment: [V-101, P-101, E-101, E-102, R-101, E-103], blocks: [RXN], cases: [design], modes: [normal]}
  - {id: SEP, title: DME and methanol columns, equipment: [C-201, C-202, E-202], blocks: [SEP], cases: [design], modes: [normal]}
unresolved: []
---

# Process narrative

> PROPOSED. This narrative describes the intended operation at the concept stage. It is not
> approved for implementation; no control loops, trips or sequences are designed yet.

Values are in the design case of `process/flowsheet.yaml`; reasons in `DESIGN.md`.

## RXN Methanol vaporisation and dehydration

**Purpose.** Turn liquid methanol into a superheated vapour and dehydrate it over gamma-alumina
to dimethyl ether and water.

**Boundaries.** From the fresh methanol of methanol-1 (S1) and the recycled methanol of C-202
(S12) to the partly condensed reactor effluent fed to C-201 (S8).

**Normal operation.** The feed drum V-101 collects both methanol streams; P-101 pumps them to
the reactor pressure. E-101 vaporises the feed with MP steam; E-102 superheats it to the bed
inlet temperature against the reactor effluent. R-101 is an adiabatic fixed bed: the exothermic
dehydration heats the gas as it converts. The bed is not sized at the concept stage; its
conversion is assumed and stays below the equilibrium at the outlet temperature (D-004). The effluent leaves E-102 and is
cooled and partly condensed in E-103 with cooling water.

**Modes.** Start-up and catalyst conditioning are not designed. A cold bed would condense
methanol; the vaporiser and superheater must bring the bed above the dew point first (open
item).

**Assumptions and open points.** Conversion per pass, bed inlet temperature and pressure are
assumed (D-004, D-005). Side reactions to hydrocarbons and light gases are not modelled; a real
plant needs a vent for them (D-004, open item).

## SEP DME and methanol columns

**Purpose.** Take dimethyl ether to aerosol purity, recover the unconverted methanol and reject
the reaction water.

**Boundaries.** From the column feed S8 to the DME product S9, the recycled methanol S12 and the
process water S14.

**Normal operation.** C-201 runs at about 9 bar so that DME condenses against cooling water; DME
leaves as the distillate, methanol and water as the bottoms. The bottoms are let down through
V-201 to C-202, which runs near atmospheric pressure: methanol overhead returns to V-101, the
water leaves at the bottom with methanol traces and is cooled in E-202 before treatment (D-006).

**Modes.** Not designed at the concept stage.

**Assumptions and open points.** Stage counts, pressures and the C-202 reflux ratio (1.5) are
assumed; the C-201 reflux ratio (2.0) is from US 4,560,807 A (D-006). The purge of light ends from
the DME column's condenser (the vent of a real plant, D-004) and the methanol side stream of
US 4,560,807 A's methanol column, whose overhead takes methyl formate out of the recycle, are not
modelled (D-006, open items 4 and 9).
