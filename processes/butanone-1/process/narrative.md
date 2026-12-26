---
# Process narrative. Schema of this front matter: `cheme schema narrative`.
schema: cheme/narrative/v1
sections:
  - id: HYD
    title: Hydration of the n-butenes
    blocks: [HYD]
    equipment: [P-101, P-102, E-101, R-101]
    cases: [design]
    modes: [normal]
  - id: REC
    title: 2-Butanol recovery and C4 recycle
    blocks: [REC]
    equipment: [E-102, E-103, V-101, C-101, E-104, K-101]
    cases: [design]
    modes: [normal]
  - id: DHG
    title: Dehydrogenation and heater
    blocks: [DHG]
    equipment: [P-201, E-201, E-202, E-203, R-201, H-201]
    cases: [design]
    modes: [normal]
  - id: GAS
    title: Effluent cooling and hydrogen washing
    blocks: [GAS]
    equipment: [E-204, E-205, V-201, E-207, E-208, T-201]
    cases: [design]
    modes: [normal]
  - id: PUR
    title: Dewatering, butanone and 2-butanol columns
    blocks: [PUR]
    equipment: [E-206, C-201, V-202, C-204, E-210, V-203, P-202, C-202, E-209, C-203]
    cases: [design]
    modes: [normal]
unresolved: []
---

# Process narrative

> PROPOSED. Concept level, not approved; its review status is `unreviewed`. Values are in
> `process/flowsheet.yaml` and `process/design-basis.yaml`, not repeated here; decisions in
> `DESIGN.md`.

## HYD Hydration of the n-butenes

**Purpose.** Turn the n-butenes of a raffinate-2 into 2-butanol with water on an acidic resin.
**Boundaries.** Raffinate-2 (S4), make-up water (S5), recycled water (S10) and compressed C4 gas
(S14) in; reactor effluent (S9) out.
**Normal operation.** The C4 phase is above its critical region and the water liquid; both pass the
bed upwards and the alcohol leaves with the C4 gas. The hot gas from the compressor brings slightly
more heat than the reactor needs, so E-101 cools the mixed feed to the inlet temperature of an
adiabatic bed. At start-up the feed has to be heated instead, by a heater not on the PFD.
**Assumptions and open points.** The conversion is a laboratory mass balance, not a kinetic model;
resin life, bed volume and the corrosion by acid leached from the resin are not treated (D-004).

## REC 2-Butanol recovery and C4 recycle

**Purpose.** Separate a crude 2-butanol dry enough for the dehydrogenation and return the C4.
**Boundaries.** Effluent (S9) in; crude 2-butanol (S20), recycled water (S10), C4 gas (S14) and
raffinate-3 (S18) out.
**Normal operation.** The effluent is let down, liquefied by the evaporating feed of the C4 column
and trimmed with cooling water; most of the water separates and returns to the reactor. The C4
column sends the C4 overhead as gas; the larger part is recompressed, the purge holds the butanes'
level and returns to the supplier.
**Assumptions and open points.** The compressor takes nearly all of the plant's electricity (D-005).

## DHG Dehydrogenation and heater

**Purpose.** Turn 2-butanol vapour into butanone and hydrogen over a copper catalyst, supplying the
endothermic heat of reaction from a natural-gas heater.
**Boundaries.** Crude alcohol (S21), rich alcohol (S25) and 2-butanol recycle (S50) in; cooled
effluent (S31) and flue gas (S62) out.
**Normal operation.** The mixed alcohol is vaporised with LP steam, superheated by the effluent and
then in the heater's convection section, and passes the catalyst tubes. The burners hold the outlet
temperature; the combustion air is trimmed to the flue-gas oxygen.
**Assumptions and open points.** Conversion and selectivity are specifications below the calculated
equilibrium, not a kinetic model; copper loses activity by sintering, so the outlet temperature has
an upper limit that the catalyst supplier would set (D-006).

## GAS Effluent cooling and hydrogen washing

**Purpose.** Condense the ketone and recover what the hydrogen carries.
**Boundaries.** Effluent (S31) and part of the crude alcohol (S22) in; hydrogen co-product (S38),
crude ketone (S35) and rich alcohol (S25) out.
**Normal operation.** Cooling water, then chilled water cool the effluent to the flash temperature.
The gas is washed with chilled crude 2-butanol, which goes on to the dehydrogenation with the
butanone it took up, so that no wash water has to be distilled out again.
**Assumptions and open points.** The absorber warms by about 15 K without an intercooler; its split
is a Kremser estimate at the warm end (D-008). The hydrogen user is not defined.

## PUR Dewatering, butanone and 2-butanol columns

**Purpose.** Dry the ketone, distil the butanone and return the unconverted 2-butanol.
**Boundaries.** Crude ketone (S35) in; butanone (S44), 2-butanol recycle (S50), heavy ends (S51),
stripped water (S40) and the decanter's vent (S37) out.
**Normal operation.** C-201 works at 400 kPa(a), where the butanone/water azeotrope holds enough
water to split into two liquids after cooling. The ketone-rich layer is the reflux, the water-rich
layer is let down to the atmospheric stripper C-204, whose overhead is condensed in E-210 and
pumped by P-202 from the drum V-203 back to the decanter, which is at higher pressure. The dry bottoms are distilled in C-202 at low pressure; C-203 at
500 kPa(a) separates the 2-butanol from the ether, with which it forms an azeotrope at low pressure.
**Assumptions and open points.** The columns are component splits; reflux and stages rest on
pseudo-binary calculations (D-009, D-013).
