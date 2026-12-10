---
# Process narrative. Schema of this front matter: `cheme schema narrative`. Skill
# control-narrative. Each section gets a heading "## <id> <title>" below.
schema: cheme/narrative/v1
sections:
  - id: DIG
    title: Digestion
    blocks: [DIG]
    cases: [design]
    modes: [normal, startup, shutdown]
  - id: CND
    title: Vapour condensing
    blocks: [CND]
    cases: [design]
    modes: [normal]
  - id: SOL
    title: Solid aluminium sulfate
    blocks: [SOL]
    cases: [design]
    modes: [normal]
  - id: LQA
    title: Liquid alum
    blocks: [LQA]
    cases: [design]
    modes: [normal]
unresolved:
  - "No control loops, interlocks or sequences are defined yet (concept stage): the acid dosing control against the digester temperature and level, and the vent's protection, are open (DESIGN.md D-009, open items)."
---

# Process narrative

> PROPOSED. This narrative describes the intended operation. It is not approved for
> implementation; its review status comes from the records in `reviews/`.

Do not repeat values here: refer to the operating case in `process/flowsheet.yaml`, the
setpoints in `control/loops.yaml` and the trips in `control/cause-effect.yaml`.

## DIG Digestion

**Purpose.** Dissolve aluminium hydroxide in sulfuric acid to an aluminium sulfate melt.
**Boundaries.** From the hydrate (S01), the process water (S02) and the acid (S04) to the melt
(S07) and the vapour (S06).
**Normal operation.** The moist hydrate is repulped with process water in M-101, with a little
live steam. The slurry and the acid are dosed together into the first of two stirred, acid-proof
lined digesters in series, which run at the boil at atmospheric pressure. The heat of reaction
boils off water through the vapour line to the condenser; what boils off sets the melt's
alumina content. The hydrate is dosed slightly short of the acid so that no free acid remains.
The melt overflows to the splitter that feeds the cooling belt and the liquid alum tank.
**Modes.** Start-up: the digesters are filled with slurry and warmed with live steam before acid
dosing begins; shutdown: acid dosing stops first, the hydrate finishes reacting and the melt is
run down to the liquid alum tank.
**Assumptions and open points.** One conversion step in the model; the acid dosing rate against
the digester temperature and the vent's capacity are not designed (DESIGN.md D-009).

## CND Vapour condensing

**Purpose.** Condense the digester vapour for reuse.
**Boundaries.** From the vapour (S06) to the condensate (S08).
**Normal operation.** A cooling-water condenser condenses the vapour; the condensate goes to the
liquid alum dilution. Acid mist in the vapour is not modelled (DESIGN.md L-3).

## SOL Solid aluminium sulfate

**Purpose.** Solidify, crush and screen the melt to the solid product.
**Boundaries.** From the melt (S09) to the product (S11).
**Normal operation.** The melt is spread as a thin layer on a steel belt cooled from below with
cooling water, solidifies and is broken off at the belt's end, crushed and screened to grain
fractions and conveyed to the silos; the crusher's dust is filtered and returned.

## LQA Liquid alum

**Purpose.** Make liquid alum from the melt.
**Boundaries.** From the melt (S12), the condensate (S08) and process water (S13) to the liquid
alum (S15).
**Normal operation.** The melt is diluted in a stirred tank with the condensate and process water
to the liquid alum's alumina content (density control), cooled in a cooler on cooling water and
pumped to storage.
