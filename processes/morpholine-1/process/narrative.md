---
# Process narrative. Schema of this front matter: `cheme schema narrative`. Skill
# control-narrative. Each section gets a heading "## <id> <title>" below.
schema: cheme/narrative/v1
sections:
  - id: RXN
    title: Loop gas, glycol evaporation and amination reactor
    equipment: [V-102, P-101, E-102, E-101, R-101, E-103, V-101, K-101]
    blocks: [RXN]
    cases: [design]
  - id: NHR
    title: Purge-gas scrubbing and ammonia recovery
    equipment: [A-101, C-101]
    blocks: [NHR]
    cases: [design]
  - id: PUR
    title: Water removal and morpholine distillation
    equipment: [C-102, C-103]
    blocks: [PUR]
    cases: [design]
unresolved: []
---

# Process narrative

> PROPOSED. This narrative describes the intended operation at the concept stage. It is not
> approved for implementation; it has had no review (`reviews/`). No control loops, sequences
> or trips are designed yet.

Values are not repeated here: the operating case is in `process/flowsheet.yaml`, the decisions
behind it in `DESIGN.md`.

## RXN Loop gas, glycol evaporation and amination reactor

The loop gas (ammonia, hydrogen and the methane that builds up) carries the glycol through the
reactor. K-101 returns it; fresh ammonia and fresh hydrogen are set so that the reactor inlet
holds the source's excess of both over the glycol. E-102 heats the gas against the effluent and
E-101 superheats it with HP steam. The fresh glycol and the recycled glycol and intermediates
meet in V-102, P-101 pumps them, and they are sprayed into the superheated gas and evaporate. In
R-101, a fixed bed of copper-nickel on alumina, the glycol is aminated and closes to the ring;
the heat of reaction is small and the bed is adiabatic. The hydrogen is not consumed by the main
reaction but keeps the catalyst active. The effluent is cooled in E-102, where the heavy
intermediates begin to condense, and in E-103 with cooling water. V-101 separates the loop gas
from the crude liquid. A small purge from the gas removes the methane; the rest joins the
ammonia vapour from C-101 and returns to K-101.

## NHR Purge-gas scrubbing and ammonia recovery

A-101, cooled, washes the ammonia and the organics out of the purge with demineralised water; the
washed hydrogen and methane go to the flare and the liquor to C-101. C-101 distils the dissolved
ammonia off the crude at a pressure just above K-101's suction, so that its vapour returns to the
loop without a compressor of its own; a partial condenser holds back the water. The hydrogen and
methane dissolved in the crude return the same way. The bottoms go to C-102 under their own
pressure and partly flash there.

## PUR Water removal and morpholine distillation

C-102, at atmospheric pressure, takes the water overhead with most of the 2-methoxyethanol, which
is more volatile than water only while it is dilute in it; the distillate goes to treatment. Its
dry bottoms go to C-103, a vacuum column that takes the morpholine overhead. The bottoms, the
unconverted glycol with aminodiglycol and the morpholinyl intermediates, return to V-102, apart
from a small purge to incineration that removes what the reactor does not convert.
