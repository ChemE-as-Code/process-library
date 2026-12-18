---
# Process narrative. Schema of this front matter: `cheme schema narrative`.
schema: cheme/narrative/v1
sections:
  - id: RXN
    title: Feed vaporisation, dehydrogenation and fired heater
    blocks: [RXN]
    equipment: [E-101, E-102, E-103, R-101, H-101, P-101]
    cases: [design]
    modes: [normal]
  - id: REC
    title: Effluent cooling, flash and hydrogen scrubbing
    blocks: [REC]
    equipment: [E-104, E-105, V-101, T-101, E-204, P-202]
    cases: [design]
    modes: [normal]
  - id: PUR
    title: Acetone column, azeotrope column and water loop
    blocks: [PUR]
    equipment: [C-201, C-202, E-201, E-202, E-203, P-201]
    cases: [design]
    modes: [normal]
unresolved: []
---

# Process narrative

> PROPOSED. Concept level, not approved; its review status is `unreviewed`. Values are in
> `process/flowsheet.yaml` and `process/design-basis.yaml`, not repeated here; decisions in
> `DESIGN.md`.

## RXN Feed vaporisation, dehydrogenation and fired heater

**Purpose.** Turn isopropanol vapour into acetone and hydrogen on a solid catalyst, supplying the
endothermic heat of reaction from a natural-gas fired heater.
**Boundaries.** Fresh isopropanol (S1) and the azeotrope recycle (S20) in; reactor effluent after
the feed / effluent exchanger (S7), flue gas (S32) out.
**Normal operation.** The mixed feed is pumped, vaporised with LP steam, superheated first by the
hot effluent and then in the heater's convection section, and passes through catalyst-filled
tubes in the heater's radiant section. The burners hold the reactor outlet temperature; the
combustion air is trimmed to the flue-gas oxygen. The convection coil is the coldest heat sink,
so the flue gas leaves at about 603 K (no steam raising or air preheat, D-007).
**Assumptions and open points.** Conversion and selectivity are conversion specifications, not a
kinetic model; the catalyst, its volume, life and regeneration are not chosen (D-004, D-005,
D-007, open items in DESIGN.md).

## REC Effluent cooling, flash and hydrogen scrubbing

**Purpose.** Condense the acetone, the unconverted isopropanol and the water from the effluent and
recover the acetone the hydrogen carries.
**Boundaries.** Effluent (S7) and chilled lean water (S26) in; hydrogen co-product (S12), flash
liquid (S11) and rich water (S13) out.
**Normal operation.** Cooling water and then chilled water cool the effluent to the flash
temperature; the gas from the flash drum is scrubbed counter-currently with chilled water, the
absorber's heat taken out by an intercooler. The hydrogen leaves at the plant's low pressure,
uncompressed.
**Assumptions and open points.** Flash and absorber splits come from an equilibrium flash and a
Kremser estimate in scripts/balance.py (D-006); the hydrogen user and its pressure are not
defined.

## PUR Acetone column, azeotrope column and water loop

**Purpose.** Distil the acetone to product purity, recover the unconverted isopropanol as its
water azeotrope for the reactor, and return the water to the absorber.
**Boundaries.** Flash liquid (S11) and rich water (S13) in; acetone product (S16), azeotrope
recycle (S20), purge water (S19) and lean water (S25) out; demineralised make-up (S24) in.
**Normal operation.** The crude acetone is preheated by the water from C-202's bottoms and
distilled in C-201; its bottoms go to C-202, whose distillate (near the isopropanol/water
azeotrope) returns to the reactor feed. The water, cooled, loses a purge and is topped up with
demineralised water before the chiller.
**Assumptions and open points.** Both columns are component splits with ASSUMED recoveries; their
duties come from the pinch-based minimum reflux in scripts/balance.py; stage counts, heavy ends
(mesityl oxide, diacetone alcohol) and their purge are not modelled (D-008).
