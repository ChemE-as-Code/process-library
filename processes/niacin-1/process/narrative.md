---
# Process narrative. Schema of this front matter: `cheme schema narrative`. Skill
# control-narrative.
schema: cheme/narrative/v1
sections:
  - id: FEED
    title: Feed preparation
    equipment: [M-101]
    blocks: [FEED]
    cases: [design]
    modes: [normal]
  - id: RXN
    title: Ammoxidation
    equipment: [R-101]
    blocks: [RXN]
    cases: [design]
    modes: [normal]
  - id: REC
    title: Nitrile recovery and gas recycle
    equipment: [C-201, E-201, V-201, K-201, T-201]
    blocks: [REC]
    cases: [design]
    modes: [normal]
  - id: OXI
    title: Purge-gas abatement
    equipment: [H-301]
    blocks: [OXI]
    cases: [design]
    modes: [normal]
  - id: AMD
    title: Biocatalytic hydration to nicotinamide
    equipment: [T-401, R-401, R-402, R-403, F-401, E-401, D-401]
    blocks: [AMD]
    cases: [design]
    modes: [normal]
  - id: ACD
    title: Alkaline hydrolysis and acidification to nicotinic acid
    equipment: [M-501, R-501, C-501, E-501, M-601, R-601, X-601, S-601, D-601]
    blocks: [ACD]
    cases: [design]
    modes: [normal]
unresolved:
  - "No control loops, sequences or interlocks are defined yet: this entry stops at a balanced concept flowsheet (DESIGN.md Open)."
---

# Process narrative

> PROPOSED. This narrative describes the intended operation at the concept stage. It is not
> approved for implementation, and no control or safeguarding design stands behind it.

Values are not repeated here: the operating case is `process/flowsheet.yaml` and the decisions
behind it are in `DESIGN.md`.

## FEED Feed preparation

**Purpose.** Bring the three reactants and the two recycles to the reactor as one preheated
vapour.

**Boundaries.** From the 3-picoline, ammonia and air battery limits and the two internal returns
(the recycle gas of the recovery loop, the aqueous ammonia of the acid train) to the reactor inlet.

**Normal operation.** Liquid 3-picoline, the ammonia make-up and the stripped aqueous ammonia are
vaporised and mixed with the fresh air and the recycle gas, and the mixture is superheated to the
bed temperature. The nitrogen of the recycle gas dilutes the 3-picoline to well under two per cent
by volume, which is what keeps the strongly exothermic oxidation controllable in a tube.

**Assumptions and open points.** The split between vaporisers, the preheat train and the
circulating salt melt are not laid out; M-101 is one modelling node. Whether the feed mixture
passes through its flammable range anywhere in the preheat chain is not analysed (DESIGN.md D-004).

## RXN Ammoxidation

**Purpose.** Convert the 3-picoline with ammonia and the oxygen of the air to 3-cyanopyridine.

**Boundaries.** Reactor inlet to reactor effluent.

**Normal operation.** Fixed beds in salt-melt-cooled tubes hold a vanadium-titanium-zirconium
oxide catalyst promoted with molybdenum oxide. Almost all of the 3-picoline is converted in one
pass; nine tenths of it becomes the nitrile and the rest burns to carbon dioxide or breaks the ring
to hydrogen cyanide. The reaction heat leaves with the salt melt.

**Assumptions and open points.** The conversions are one source's product slate, not kinetics;
the bed, the tube count, the salt circuit and the reaction heat are not designed, and no duty is
calculated (DESIGN.md D-004, D-009).

## REC Nitrile recovery and gas recycle

**Purpose.** Wash the nitrile out of the hot reactor gas as a concentrated aqueous solution,
return the unconverted ammonia and oxygen to the reactor and purge the inerts.

**Boundaries.** Reactor effluent and process water in; the nitrile solution to the two hydrolysis
trains, the recycle gas to the feed and the purge gas to the oxidiser out.

**Normal operation.** The gas enters the column between a stripping section below and an
absorbing section above. Steam strips the ammonia, carbon dioxide, hydrogen cyanide and residual
methylpyridine out of the descending liquid, so the solution that leaves the bottom is an
essentially ammonia-free aqueous nitrile; ammonia has to go because it promotes the hydrolysis of
the nitrile. The bottoms are cooled below forty degrees and held briefly for the same reason. The
top gas is condensed, its condensate returns to the absorber, and the gas is returned to the
reactor but for the purge that carries the nitrogen of the fresh air and the accumulated carbon
dioxide and hydrogen cyanide away.

**Assumptions and open points.** The column is a component separator with sourced and assumed
splits; its stages, its stripping steam and its condenser duty are not designed, and the small
part of the nitrile that hydrolyses inside it is not modelled (DESIGN.md D-005, L-2, L-3).

## OXI Purge-gas abatement

**Purpose.** Destroy the hydrogen cyanide, ammonia and organics of the purge gas before the stack.

**Boundaries.** Purge gas, support fuel and combustion air in, flue gas out.

**Normal operation.** The purge is preheated against the flue gas and burnt with natural gas
support fuel and enough air for a few per cent of oxygen in the flue gas.

**Assumptions and open points.** The destruction efficiency, the support fuel and the share of
the fuel nitrogen that leaves as nitrogen monoxide are all assumed; no abatement of that nitrogen
monoxide is designed, and the estimate suggests one is needed (DESIGN.md D-008).

## AMD Biocatalytic hydration to nicotinamide

**Purpose.** Hydrate one half of the nitrile to nicotinamide and isolate it as a dry powder.

**Boundaries.** Nitrile solution and dilution water in; nicotinamide crystals and the aqueous
condensate and retentate out.

**Normal operation.** The solution is diluted to fifteen per cent, its pH is held slightly
alkaline, and it passes a cascade of three reactors of immobilised nitrile hydratase cells near
ambient temperature. The enzyme stops at the amide, so no acid is formed and no salt has to be
separated. The solution is treated with activated carbon and an adsorber resin, filtered,
ultrafiltered to take the cells and the protein out, concentrated in a falling-film evaporator and
spray dried.

**Assumptions and open points.** The isolated yield over the work-up is assumed; the carbon and
resin consumption, the hydration heat, the evaporator steam and the spent biocatalyst are open
(DESIGN.md D-006, D-011).

## ACD Alkaline hydrolysis and acidification to nicotinic acid

**Purpose.** Hydrolyse the other half of the nitrile to sodium nicotinate, recover the ammonia it
sets free, and crystallise nicotinic acid from the acidified liquor.

**Boundaries.** Nitrile solution, caustic soda and sulfuric acid as delivered, and the water that
dilutes them, in; nicotinic acid crystals, the aqueous ammonia returned to the reactor feed and the
sodium sulfate mother liquor out.

**Normal operation.** The 50 wt% caustic soda and the 98.5 wt% sulfuric acid arrive at the strength
their suppliers sell and are each diluted with demineralised water in a mixer with its cooler
(M-501, M-601) to the strength the hydrolysis and the acidification need. The solution meets an
almost exactly equimolar caustic stream and is held
hot under pressure in a flow tube for minutes. The hydrolysate is let down and stripped, so the
ammonia leaves as an aqueous liquor and the acidification starts ammonia-free. Sulfuric acid is
added slowly to the hot nicotinate solution, holding the pH near four, which sets the crystal
size; the suspension is cooled, centrifuged, washed, dried and classified.

**Assumptions and open points.** The strength of the recovered ammonia liquor and its return to
the reactor are this design's choice, not the source's; the wash-liquor recycle of the source is
not modelled, so the acid lost with the mother liquor is an upper bound. The sodium sulfate leaves
with the wastewater and is not recovered (DESIGN.md D-007, D-011).
