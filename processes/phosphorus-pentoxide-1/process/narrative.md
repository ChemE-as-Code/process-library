---
# Process narrative. Schema of this front matter: `cheme schema narrative`.
schema: cheme/narrative/v1
sections:
  - {id: AIR, title: Air compression and drying, equipment: [C-101, E-101, V-101, A-101], blocks: [AIR], cases: [design], modes: [normal]}
  - {id: COM, title: Combustion and precooling, equipment: [R-101, E-102], blocks: [COM], cases: [design], modes: [normal]}
  - {id: CON, title: Condensation and powder cooling, equipment: [V-102, E-103], blocks: [CON], cases: [design], modes: [normal]}
  - {id: SCR, title: Tail-gas scrubbing, equipment: [T-201, F-201, P-201], blocks: [SCR], cases: [design], modes: [normal]}
unresolved: []
---

# Process narrative

> PROPOSED. This narrative describes the intended operation at the concept stage. It is not
> approved for implementation; no control loops, trips or sequences are designed yet.

Values are in the design case of `process/flowsheet.yaml`; reasons in `DESIGN.md`.

## AIR Air compression and drying

C-101 compresses ambient air in two stages with cooling between and after them. V-101 takes out the
condensed water, and the adsorption dryer A-101 dries the air. Part of the dried air, let down to
atmospheric pressure, regenerates the dryer and leaves with the water. Moist air would corrode the
chamber and spoil the powder, so the dew point is the quantity to watch.

## COM Combustion and precooling

Liquid white phosphorus, kept molten by warm water jackets, is atomised by the dry air in the burner
of R-101 and burns completely to pentoxide vapour. The air rate holds a small oxygen surplus in the
burnt gas. The chamber walls are water-cooled; a glassy layer of condensed oxide protects them. E-102
cools the gas further without condensing the bulk of the oxide.

## CON Condensation and powder cooling

In V-102 the gas is cooled suddenly at walls near 100 C, and loose hexagonal oxide deposits there. It
is knocked off, drops to the bottom, leaves through a lock and is cooled in the closed screw E-103
before it is packed without contact with moist air.

## SCR Tail-gas scrubbing

The tail gas still carries oxide fume. In T-201 it meets phosphoric acid circulated by P-201, and the
oxide becomes phosphoric acid. The make-up water is added over the fibre mist eliminator F-201, which
holds back the acid mist. The acid is drawn off at constant strength; the gas goes to the atmosphere.
