---
# Process narrative. Schema of this front matter: `cheme schema narrative`. Skill
# control-narrative. Each section gets a heading "## <id> <title>" below.
schema: cheme/narrative/v1
sections:
  - {id: RXN, title: Ethoxylation and desorption, equipment: [V-101, P-101, P-102, R-101, P-103, E-101, V-102, E-102, E-103, V-103], blocks: [RXN], cases: [design], modes: [normal]}
  - {id: REC, title: Methylamine and MMEA recovery, equipment: [C-101, P-104, C-102, K-101, P-105, E-105], blocks: [REC], cases: [design], modes: [normal]}
  - {id: PUR, title: MDEA distillation, equipment: [C-103, E-104], blocks: [PUR], cases: [design], modes: [normal]}
unresolved: []
---

# Process narrative

> PROPOSED. This narrative describes the intended operation at the concept stage. It is not
> approved for implementation; no control loops, trips or sequences are designed yet.

Values are in the design case of `process/flowsheet.yaml`; reasons in `DESIGN.md`.

## RXN Ethoxylation and desorption

Fresh methylamine, the two methylamine recycles and the recycled N-methylethanolamine (MMEA) meet
in the feed drum V-101 and are pumped by P-101 to the stirred reactor R-101. The recycles arrive
cooled, and nitrogen holds the drum above the bubble pressure of its content, so that P-101 draws
liquid. P-102 injects the
ethylene oxide into the reactor's cooling loop (P-103, E-101), where it meets a large flow of
warm amine. Ethylene oxide reacts with methylamine to MMEA, with MMEA to MDEA and, slowly, with
MDEA to a heavy ethoxylate. Most of it is converted here; cooling water takes the heat.

The liquid flows to the desorber V-102 at the same pressure. The remaining ethylene oxide reacts
and warms the liquid; steam in E-102 heats it further, and most of the excess methylamine boils
off. The vapour condenses in E-103, is subcooled there and returns from V-103 to V-101; a small vent
carries the inerts to the scrubber.

## REC Methylamine and MMEA recovery

C-101 distils the rest of the methylamine off at a few bar, on chilled water; P-104 returns it to V-101. Its hot
bottoms flash into the vacuum column C-102, which takes MMEA overhead; P-105 returns all of it
through the cooler E-105 to V-101 and so to the reactor, where it becomes MDEA. The vacuum pumps K-101 can run on MMEA as ring liquid, so that
what they absorb returns too.

## PUR MDEA distillation

C-103 distils the MDEA overhead under vacuum. The product is cooled in E-104 and goes to storage
under nitrogen. The ethoxylated MDEA leaves at the bottom with a little MDEA, which keeps the
bottoms temperature down, and is incinerated.
