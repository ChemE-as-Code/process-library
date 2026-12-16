---
# Process narrative. Schema of this front matter: `cheme schema narrative`.
schema: cheme/narrative/v1
sections:
  - id: HYD
    title: Hydriding and hydrogen flash
    blocks: [HYD]
    cases: [design]
    modes: [normal]
  - id: ETH
    title: Ethylation, ethylene flash and recycle
    blocks: [ETH]
    cases: [design]
    modes: [normal]
unresolved: []
---

# Process narrative

> PROPOSED concept. Operation is described only as far as the flowsheet defines it.

## HYD Hydriding and hydrogen flash

**Purpose.** Convert triethylaluminium, aluminium powder and hydrogen to diethylaluminium hydride.
**Boundaries.** Slurry, hydrogen and the recycle in; hydride solution out, excess hydrogen off.
**Assumptions and open points.** Conversion (83 wt% reading), hydrogen excess and pressures are assumed (DESIGN.md D-004, D-005).

A slurry of aluminium powder, recycled triethylaluminium solution and paraffin is mixed with
compressed hydrogen and hydrided at 132 C and 10 MPa hydrogen partial pressure (R-101). Excess
hydrogen is flashed at 3 MPa (V-101). The hydride solution is ethylated with ethylene at about
85 C (R-201); excess ethylene is flashed (V-201), unreacted aluminium powder is filtered off
and returned (F-201), and the solution is split into the recycle to R-101 and the product.

## ETH Ethylation, ethylene flash and recycle

**Purpose.** Convert the hydride with ethylene to triethylaluminium, return aluminium and the recycle, withdraw the product.
**Boundaries.** Hydride solution and ethylene in; product solution, recycle and flashed ethylene out.
**Assumptions and open points.** Complete ethylation (stated), the aluminium filter and the 5 mol % ethylene flash are assumed (DESIGN.md D-004, D-005); pyrophoric service, inert blanket and vent system are not designed (D-008).
