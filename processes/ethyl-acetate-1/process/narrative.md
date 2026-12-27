---
# Process narrative. Schema of this front matter: `cheme schema narrative`. Skill
# control-narrative. Each section gets a heading "## <id> <title>" below.
schema: cheme/narrative/v1
sections:
  - {id: RXN, title: Feed preparation and reaction zone, equipment: [M-101, P-101, E-101, R-101], blocks: [RXN], cases: [design], modes: [normal]}
  - {id: RDC, title: Reactive distillation column and decanter, equipment: [X-101], blocks: [RDC], cases: [design], modes: [normal]}
  - {id: PUR, title: Ethyl acetate finishing, equipment: [C-102, E-103], blocks: [PUR], cases: [design], modes: [normal]}
  - {id: WAT, title: Aqueous phase stripping, equipment: [P-103, C-103], blocks: [WAT], cases: [design], modes: [normal]}
unresolved: []
---

# Process narrative

> PROPOSED. This narrative describes the intended operation at the concept stage. It is not
> approved for implementation; no control loops, trips or sequences are designed yet.

Values are in the design case of `process/flowsheet.yaml`; reasons in `DESIGN.md`.

## RXN Feed preparation and reaction zone

Fresh acetic acid and ethanol are collected with the overhead of the finishing column in the feed
drum M-101, pumped by P-101, heated to 90 C in E-101 and fed to R-101, which stands for the
reaction zone of the reactive distillation column (DESIGN.md D-004). The acid is the limiting
reactant and is used up there.

## RDC Reactive distillation column and decanter

X-101 stands for the rest of the Type II column of Lai et al. (2007): the dehydration section,
the condenser and the decanter at 40 C. The water leaves as the overhead heteroazeotrope
with ethyl acetate and ethanol; in the decanter the organic phase goes back as reflux and,
as the net draw, to the finishing column, and the aqueous phase goes to the stripper. It is a
specified split, not a rigorous column (D-005, D-007).

## PUR Ethyl acetate finishing

C-102 separates the ethyl acetate (bottoms, cooled in E-103 to storage) from the ethanol and the
small amounts of ethyl acetate and water that leave overhead; the overhead returns to the feed
drum (D-008).

## WAT Aqueous phase stripping

P-103 pumps the aqueous phase to C-103, which strips the ethanol and ethyl acetate overhead (back
to X-101) and leaves the process water at the bottom for wastewater treatment (D-008).
