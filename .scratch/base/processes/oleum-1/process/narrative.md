---
# Process narrative. Schema of this front matter: `cheme schema narrative`. Skill
# control-narrative. Each section gets a heading "## <id> <title>" below.
schema: cheme/narrative/v1
sections:
  - {id: ABS, title: Oleum absorption, equipment: [C-101, V-101, P-101, E-101, E-104], blocks: [ABS], cases: [design], modes: [normal]}
  - {id: DIS, title: SO3 distillation, equipment: [E-102, E-103, E-105], blocks: [DIS], cases: [design], modes: [normal]}
unresolved: []
---

# Process narrative

> PROPOSED. This narrative describes the intended operation at the concept stage. It is not
> approved for implementation; no control loops, trips or sequences are designed yet.

Values are in the design case of `process/flowsheet.yaml`; reasons in `DESIGN.md`.

## ABS Oleum absorption

The SO3-rich gas from the first catalysis stage of sulfuric-acid-1, cooled by that plant's
economiser, passes the oleum tower C-101 before it reaches sulfuric-acid-1's intermediate
absorber. In the packed tower the gas meets oleum of the product strength, cooled, flowing down;
part of the gas's SO3 dissolves in it and the gas leaves the top cooler and leaner in SO3, back to
the intermediate absorber, which takes up the rest of the SO3 as it did before. The oleum drains
to the pump tank V-101. There 98.5 wt% acid from sulfuric-acid-1 is added: its water takes up free
SO3, and the acid flow holds the loop at its strength. The lean oleum returned from the SO3
distillation also enters the tank. The pump P-101 sends the oleum through the cooler E-101, which
removes the gas's heat, the absorption heat and the heat of the acid's water. After the cooler
most of the oleum returns to the top of the tower. A side draw feeds the SO3 distillation, and
another, the product, is cooled further in E-104 and goes to heated storage. The oleum must not
get cold anywhere: 30 wt% oleum freezes at about 19 C, and the freezing point of the 32 wt%
product was not read (DESIGN.md, open items).

## DIS SO3 distillation

The oleum for the distillation is heated in the interchanger E-102 by the hot lean oleum coming
back, then boiled in the evaporator E-103 on MP steam. SO3 leaves as vapour and the oleum leaves
leaner, at its boiling point, through E-102 to the pump tank. The SO3 vapour is condensed and
slightly subcooled in E-105. Its coolant is a closed tempered loop, cooled by cooling water and
kept above the freezing point of SO3 (about 17 C), so that no solid SO3 forms on the tubes. The
liquid SO3 goes to storage held at 35 to 41 C. No inhibitor is added in this boundary.
