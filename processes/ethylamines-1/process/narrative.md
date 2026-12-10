---
# Process narrative. Schema of this front matter: `cheme schema narrative`. Skill
# control-narrative. Each section gets a heading "## <id> <title>" below.
schema: cheme/narrative/v1
sections:
  - id: RXN
    title: Feed vaporisation, recycle-gas loop and amination reactor
    equipment: [V-102, P-101, E-101, E-102, R-101, E-103, V-101, K-101]
    blocks: [RXN]
    cases: [design]
  - id: NHR
    title: Purge-gas scrubbing and ammonia recovery
    equipment: [A-101, C-101]
    blocks: [NHR]
    cases: [design]
  - id: AMS
    title: Amine separation
    equipment: [C-102, C-103, C-104]
    blocks: [AMS]
    cases: [design]
  - id: ETR
    title: Ethanol recovery and reaction water
    equipment: [C-105]
    blocks: [ETR]
    cases: [design]
unresolved: []
---

# Process narrative

> PROPOSED. This narrative describes the intended operation at the concept stage. It is not
> approved for implementation; it has had no review (`reviews/`). No control loops, sequences
> or trips are designed yet.

Values are not repeated here: the operating case is in `process/flowsheet.yaml`, the decisions
behind it in `DESIGN.md`.

## RXN Feed vaporisation, recycle-gas loop and amination reactor

Fresh ethanol and liquid ammonia, the ammonia recycled from C-101 and the aqueous ethanol
recycled from C-105 meet in the feed drum V-102 and are pumped by P-101 to the feed vaporiser
E-101. E-101 vaporises and superheats the feed with the heat that the heat-transfer fluid takes
from the reactor shell and with MP steam for the rest. The vapour joins the recycle gas from
K-101 and the fresh hydrogen; the fresh ammonia and the fresh hydrogen are set so that the
reactor inlet holds four mol of ammonia and one mol of hydrogen per mol of ethanol. E-102 heats
the mixture to the reactor inlet temperature against the effluent. In R-101, a multitubular
fixed bed of cobalt on neutral alumina, the ethanol is aminated to the three ethylamines and
water; the shell-side fluid removes the reaction heat and holds the bed below the catalyst's
side-reaction limit. The effluent is cooled in E-102 and condensed in E-103 with cooling water;
V-101 separates the gas (hydrogen, the methane formed and about half of the ammonia), which
K-101 returns to the reactor after a small purge to A-101. The liquid goes to C-101.

## NHR Purge-gas scrubbing and ammonia recovery

A-101 washes the ammonia and amines out of the purge gas with demineralised water; the washed
hydrogen and methane go to the site's flare and the liquor to C-101. C-101 distils the
ammonia overhead at a pressure where cooling water condenses it, and the liquid ammonia
returns to V-102. Its bottoms, the amines, ethanol and water, go to C-102.

## AMS Amine separation

C-102 takes monoethylamine and nearly all the diethylamine overhead; C-103 splits them at 3 bar
into monoethylamine overhead and diethylamine at the bottom. The C-102 bottoms (triethylamine,
ethanol, water and a little diethylamine) separate in C-104's decanter into a triethylamine-rich
and a water-rich layer; the triethylamine layer is distilled to dry triethylamine, its water
azeotropes returning to the decanter. The water-rich layer goes to C-105.

## ETR Ethanol recovery and reaction water

C-105 distils the unconverted ethanol overhead with some water and the amine traces and returns
it to V-102; the reaction water leaves at the bottom, is cooled and goes to biological
treatment.
