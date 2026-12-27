---
# Process narrative. Schema of this front matter: `cheme schema narrative`. Skill
# control-narrative. Each section gets a heading "## <id> <title>" below.
schema: cheme/narrative/v1
sections:
  - id: REA
    title: Reaction, distillation and condensation
    equipment: [P-101, P-102, R-101, C-101, E-101, K-101, E-102, V-101]
    blocks: [REA]
    cases: [design]
    modes: [normal]
  - id: SOL
    title: Solidification, milling and packing
    equipment: [F-201, E-201, M-201, B-201, K-201, E-202, X-201]
    blocks: [SOL]
    cases: [design]
    modes: [normal]
  - id: SCR
    title: Vent scrubbing
    equipment: [C-301, P-301, K-301]
    blocks: [SCR]
    cases: [design]
    modes: [normal]
unresolved: []
---

# Process narrative

> PROPOSED. This narrative describes the intended operation. It is not approved for
> implementation; its review status comes from the records in `reviews/`.

Do not repeat values here: refer to the operating case in `process/flowsheet.yaml`. No control
loops, sequences or trips are defined yet (concept stage).

## REA Reaction, distillation and condensation

**Purpose.** Make phosphorus pentasulfide from the molten elements and distil it with the heat of
its own formation (D-001, D-004).

**Boundaries.** From molten phosphorus (S1), molten sulfur (S3) and the nitrogen sweep (S5) to the
molten product to the chill roll (S12), the condenser vent (S9) and the residue (S6).

**Normal operation.** P-101 and P-102 feed the elements in the ratio of the product into R-101, a
loop of boiling product that circulates by itself. The elements react as they mix with the melt.
The vapour rises through the packed column C-101, washed by returned condensate, which keeps the
residue in the reactor. E-101 condenses it against pressurised nitrogen that K-101 circulates and
E-102 cools; the nitrogen stays above the melting point of the product. V-101 returns the part of
the condensate that takes up the surplus reaction heat (S11).

**Assumptions and open points.** Reactor heating covers the wall losses (D-006). The residue is
taken out at shutdowns and shown as a year average (D-005). The ratio control of the feeds, on
which the phosphorus content of the product depends, is not designed (I-05). The condenser heat could raise
steam (I-03).

## SOL Solidification, milling and packing

**Purpose.** Turn the melt into a powder of set reactivity, without contact with air or moisture
(D-005).

**Boundaries.** From the melt (S12) and the nitrogen make-up (S15) to the packed product (S17), the
off-spec product (S18) and the purge of the inert gas loop (S19).

**Normal operation.** The melt freezes on the water-cooled roll F-201 and is scraped off as flakes,
which E-201 cools. M-201 mills them in circulating nitrogen (S25), which also carries the heat of milling away; B-201 separates the powder, K-201
returns the nitrogen through E-202. X-201 fills tote bins under nitrogen.

**Assumptions and open points.** The cooling rate sets the reactivity of the product; one cooling
curve is modelled (I-04). Oxygen monitoring of the loop and explosion protection are not designed
(I-05).

## SCR Vent scrubbing

**Purpose.** Destroy the product vapour in the vents and hold back hydrogen sulfide (D-007).

**Boundaries.** From the condenser vent (S9) and the purge (S19), with caustic soda (S20) and water
(S21), to the scrubbed vent (S22) and the effluent (S23).

**Normal operation.** P-301 circulates alkaline liquor over C-301; phosphorus pentasulfide
hydrolyses to phosphate and dissolved sulfide. K-301 draws the gas to the stack.

**Assumptions and open points.** The slip of hydrogen sulfide and the caustic excess are ASSUMED. The
liquor must stay alkaline. Its vapour must not reach the condenser (I-05).
