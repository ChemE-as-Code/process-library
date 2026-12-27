---
# Process narrative. Schema of this front matter: `cheme schema narrative`. Skill
# control-narrative. Each section gets a heading "## <id> <title>" below.
schema: cheme/narrative/v1
sections:
  - {id: PRE, title: Predistillation, blocks: [PRE], cases: [design], modes: [normal]}
  - {id: HY1, title: First-stage selective hydrogenation, blocks: [HY1], cases: [design], modes: [normal]}
  - {id: HY2, title: Second-stage hydrotreating, blocks: [HY2], cases: [design], modes: [normal]}
  - {id: STB, title: Stabilisation, blocks: [STB], cases: [design], modes: [normal]}
unresolved: []
---

# Process narrative

> PROPOSED. This narrative describes the intended operation at the concept stage. It is not
> approved for implementation; no control loops, trips or sequences are designed yet.

Values are in the design case of `process/flowsheet.yaml`; reasons in `DESIGN.md`.

## PRE Predistillation

**Purpose.** Take the C9+ off the raw pygas, so that the dicyclopentadiene does not reach the
reactors, where it would use hydrogen and form gums (DESIGN.md D-001, D-005).

**Normal operation.**
1. The raw pygas from the cracker enters C-101, which runs slightly above atmospheric pressure.
   Its overhead, the C5 to C8, goes to the feed drum of the first stage.
2. The bottoms, with a C8 tail, go to the rerun column C-102. C-102 runs under vacuum to keep the
   bottom temperature low and avoid polymerisation.
3. C-102's overhead joins C-101's in the feed drum. Its bottoms, the C9+ cut with the DCPD and
   naphthalene, are cooled and leave the unit.

**Utilities.** MP steam heats both reboilers and cooling water serves both condensers.

**Open points.** C-101 takes about half of the plant's steam because the feed is not preheated
(D-009, I-02).

## HY1 First-stage selective hydrogenation

**Purpose.** Saturate the dienes and styrene in the liquid phase at a moderate temperature, before
the second stage heats the stream (D-004).

**Normal operation.**
1. K-101 compresses the make-up hydrogen from hydrogen-1. A fifth of it goes to the first stage
   and the rest to the second stage (D-006).
2. The C5-C8 is pumped to the first-stage pressure and mixed with hydrogen and with recycled
   reactor product.
3. The mixture is brought to the bed inlet temperature by E-201 and passes the trickle bed R-201.
4. The product recycle limits the bed temperature rise (D-007).

## HY2 Second-stage hydrotreating

**Purpose.** Saturate the mono-olefins and convert the sulfur species to H2S in the vapour
phase (D-004).

**Normal operation.**
1. The first-stage product is mixed with make-up and recycle hydrogen. It is heated in the
   feed/effluent exchanger E-301 and brought to the reactor inlet temperature in the fired
   heater H-301.
2. It passes R-301.
3. The effluent gives its heat to E-301 and is cooled to 40 °C in E-303.
4. It is separated in V-302. The gas is recycled by K-301, with a purge to the fuel gas system;
   the liquid goes to the stabiliser (D-007).

**Open points.** The bed temperature rise is higher than in the patent this design follows
(D-008, I-03).

## STB Stabilisation

**Purpose.** Remove the C5- and the dissolved hydrogen and H2S from the hydrotreated pygas
(D-005).

**Normal operation.**
1. The depentaniser C-401 vents the uncondensed gas, which joins the purge as off-gas.
2. It condenses a C4/C5 cut that goes back to the cracker.
3. Its bottoms are the C6-C8 heart cut to aromatics extraction.
