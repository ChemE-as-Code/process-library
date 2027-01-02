---
schema: cheme/narrative/v1
sections:
  - {id: WET, title: "Neutralisation, evaporation and condensate", blocks: [NEU, EVP, CND], cases: [design], modes: [normal]}
  - {id: GRA, title: "Granulation, drying, screening, cooling and coating", blocks: [GRN], cases: [design], modes: [normal]}
  - {id: GAS, title: "Off-gas scrubbing", blocks: [SCB], cases: [design], modes: [normal]}
unresolved:
  - Start-up (building the recycle bed), shutdown, turndown and washing of the drums are outside this concept.
---

# Process narrative

> PROPOSED. This narrative describes the intended operation; it is not approved for
> implementation. Values are in `process/flowsheet.yaml`.

## WET Neutralisation, evaporation and condensate

As `ammonium-nitrate-1`: ammonia gas and preheated acid react in the pressure neutraliser R-101.
Its process steam and circulation loop heat the vacuum evaporator E-201, which also takes back the
scrubber liquor and the reverse osmosis concentrate. A little ammonia is dosed into the solution
for its pH. There is no final concentrator. The condensates are neutralised and cleaned by reverse
osmosis; the permeate feeds the scrubber and the rest goes to biological treatment.

## GRA Granulation, drying, screening, cooling and coating

The solution is sprayed on a bed of dry recycled solids in the drum G-401, with magnesium sulfate
added as a solid. The granules dry in DR-401 on the warm air of the product cooler and go hot to
the screens SCR-401. Oversize is crushed in CR-401 and returns with the fines and some on-size
granules. On-size product is cooled in the fluidised bed CL-401 on air warmed by H-401, then
coated with clay in CO-401. The cyclones CY-401 return the dust to the granulator.

## GAS Off-gas scrubbing

All process air leaves through the scrubber S-301. Permeate makes up the water it evaporates and
the liquor bled. Nitric acid in R-301 binds the absorbed ammonia, and the liquor returns to E-201.
