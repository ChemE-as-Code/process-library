---
# Process narrative. Schema of this front matter: `cheme schema narrative`.
schema: cheme/narrative/v1
sections:
  - id: FLASH
    title: Receiving and flash
    blocks: [FLS]
    cases: [design]
    modes: [normal]
  - id: STORE
    title: Cold storage and loading
    blocks: [STO, LOAD]
    cases: [design]
    modes: [normal]
  - id: REFRIG
    title: Boil-off recompression and condensation
    blocks: [REF]
    cases: [design]
    modes: [normal]
  - id: WASH
    title: Inert vent wash
    blocks: [WSH]
    cases: [design]
    modes: [normal]
unresolved: []
---

# Process narrative

> PROPOSED. Concept level, not approved; its review status is `unreviewed`. Values are
> in `process/flowsheet.yaml` and `process/design-basis.yaml`, not repeated here.

## FLASH Receiving and flash

**Purpose.** Bring ambient-temperature liquid ammonia from the synthesis loop down to the
pressure of the cold tank so that it can be stored at about -32 C (241.5 K at 110 kPa(a)).
**Boundaries.** From the loop battery limit (stream S1) to the flash vapour (S2) and the cold
liquid (S3). The condensate of the refrigeration unit (S8) re-enters the flash vessel.
**Normal operation.** A part of the liquid flashes and cools the rest; the vapour goes to the
compressor suction header, the cold liquid to the tank.
**Assumptions and open points.** Feed pressure and temperature are assumed (DESIGN.md D-003).

## STORE Cold storage and loading

**Purpose.** Hold about 20 days of throughput in an atmospheric, insulated tank and load
refrigerated ammonia to a ship.
**Boundaries.** Tank liquid in (S3), boil-off out (S4), liquid to the loading pump (S5) and to
the ship line (S13).
**Normal operation.** Steady inventory in the design case; heat ingress makes boil-off that the
compressor recovers.
**Assumptions and open points.** Boil-off rate and ship vapour return are assumed or left out
(D-004, D-001, I-03).

## REFRIG Boil-off recompression and condensation

**Purpose.** Recompress the flash vapour and boil-off in two stages and condense them in an
air-cooled condenser; the condensate returns to the flash vessel, the non-condensable gases are
bled off.
**Boundaries.** Vapour in (S2, S4), condensate out (S8), vent gas out (S9), power and cooling air.
**Normal operation.** At least one standby compressor (article, mostly diesel-driven) is not drawn.
**Assumptions and open points.** Efficiencies, condensing level and the vent ammonia content
(D-005, D-006, I-04).

## WASH Inert vent wash

**Purpose.** Absorb the ammonia of the bled gas in water before the inerts are vented.
**Boundaries.** Vent gas and wash water in (S9, S10), aqueous ammonia (S11) and washed vent (S12) out.
**Assumptions and open points.** Absorption efficiency and strength are assumed (D-009).
