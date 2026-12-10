---
# Process narrative. Schema of this front matter: `cheme schema narrative`. Skill
# control-narrative. Each section gets a heading "## <id> <title>" below.
schema: cheme/narrative/v1
sections:
  - id: RXN
    title: Propylene preheat, chlorination and effluent cooling
    equipment: [E-101, E-103, R-101, E-104]
    blocks: [RXN]
    cases: [design]
    modes: [normal, startup, shutdown]
  - id: REC
    title: Prefractionation, HCl absorption and propylene recycle
    equipment: [C-101, A-101, D-101, K-101]
    blocks: [REC]
    cases: [design]
    modes: [normal, startup, shutdown]
  - id: DIS
    title: Distillation
    equipment: [C-201, C-202]
    blocks: [DIS]
    cases: [design]
    modes: [normal]
unresolved:
  - "No loops, sequences or trips are defined yet (control/*.yaml): the chlorine ratio control and its trips (DESIGN.md D-011) are named here only."
---

# Process narrative

> PROPOSED. This narrative describes the intended operation. It is not approved for
> implementation; its review status comes from the records in `reviews/`.

Values are not repeated here: the operating case is in `process/flowsheet.yaml`, the decisions
in `DESIGN.md`.

## RXN Propylene preheat, chlorination and effluent cooling

**Purpose.** Chlorinate propylene to allyl chloride in the gas phase.
**Boundaries.** From the fresh propylene, the chlorine and the recycle propylene to the cooled
effluent going to the prefractionator.
**Normal operation.** The fresh and recycle propylene are mixed and preheated against the reactor
effluent in the feed-effluent exchanger; the chlorine is warmed on LP steam. Both meet in the
adiabatic chlorinator, where the propylene jets drive the loop and mix the chlorine at once. The
chlorine flow is held in ratio to the propylene; the outlet temperature follows the ratio and
the preheat. The effluent gives its heat to the propylene and is cooled on cooling water.
**Modes.** Startup: the loop is brought to temperature on preheated propylene before the
chlorine is admitted at a reduced ratio. Shutdown: chlorine first, then propylene. Periodic
shutdowns remove the carbon from the reactor and the exchanger (DESIGN.md D-011).
**Assumptions and open points.** The ratio control, its trips (low propylene flow, low ratio,
high outlet temperature) and the decoking procedure are to be defined (D-011).

## REC Prefractionation, HCl absorption and propylene recycle

**Purpose.** Separate the propylene and HCl from the chlorides, make hydrochloric acid and return
dry propylene to the reactor.
**Boundaries.** From the cooled effluent to the crude chlorides, the acid, the condensate, the
purge and the recycle propylene.
**Normal operation.** The prefractionator's refrigerated condenser condenses propylene as reflux
and takes propylene and HCl overhead; its reboiler strips them from the chlorides. Demineralised
water, set by the acid's strength, absorbs the HCl. The wet propylene is chilled and dried, a
purge holds the propane down, and the compressor returns the rest at the jets' pressure.
**Modes.** Startup on propylene circulation before chlorine; the driers switch between
adsorption and regeneration.
**Assumptions and open points.** The driers' regeneration and the acid's degassing are not
designed yet (D-006).

## DIS Distillation

**Purpose.** Separate the light chlorides and the crude dichlorides from the allyl chloride.
**Boundaries.** From the crude chlorides to the light chlorides (to the thermal oxidiser), the
product and the crude dichlorides.
**Normal operation.** The lights column takes 2- and 1-chloropropene and the dissolved propylene
and HCl overhead as vapour; the allyl chloride column distils the product overhead from the
dichlorides.
**Assumptions and open points.** The product's tolerance for 1-chloropropene, which sets the
lights column's reflux, is not known (D-007).
