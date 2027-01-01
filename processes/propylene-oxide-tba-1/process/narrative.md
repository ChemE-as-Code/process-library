---
# Process narrative. Schema of this front matter: `cheme schema narrative`. Skill
# control-narrative. Each section gets a heading "## <id> <title>" below.
schema: cheme/narrative/v1
sections:
  - {id: OXI, title: Oxidation, blocks: [OXI], cases: [design], modes: [normal]}
  - {id: ICR, title: Isobutane recovery, blocks: [ICR], cases: [design], modes: [normal]}
  - {id: EPX, title: Epoxidation and propylene recycle, blocks: [EPX], cases: [design], modes: [normal]}
  - {id: POR, title: Propylene oxide purification, blocks: [POR], cases: [design], modes: [normal]}
  - {id: TBR, title: tert-Butanol recovery, blocks: [TBR], cases: [design], modes: [normal]}
unresolved: []
---

# Process narrative

> PROPOSED. This narrative describes the intended operation at the concept stage. It is not
> approved for implementation; no control loops, trips or sequences are designed yet.

Values are in the design case of `process/flowsheet.yaml`; reasons in `DESIGN.md`.

## OXI Oxidation

**Purpose.** Make tert-butyl hydroperoxide and tert-butanol from isobutane and oxygen (D-003).

**Normal operation.**
1. P-101 pumps fresh and recycled isobutane into R-101. Oxygen is sparged into the liquid.
2. P-102 circulates the liquid through E-102, which raises low-pressure steam with the heat of
   reaction. The steam reboils C-302, C-301 and part of C-401 (D-009).
3. V-101 cools the vent on chilled water and returns its isobutane. The inerts of the oxygen leave
   with a little oxygen and isobutane.

**Open points.** The hydroperoxide hold-up and the oxygen in the vent are hazards (D-013).

## ICR Isobutane recovery

**Purpose.** Return the unconverted isobutane and leave a hydroperoxide solution (D-004).

**Normal operation.**
1. C-101 takes 90 % of the isobutane overhead at a pressure where it condenses on cooling water.
2. C-102 takes the rest at low pressure, which keeps the hydroperoxide cooler. K-101 compresses it.
3. E-101 condenses both; the isobutane returns to P-101.

**Open points.** The bottoms of both columns hold hot, concentrated hydroperoxide (D-013).

## EPX Epoxidation and propylene recycle

**Purpose.** Turn propylene and hydroperoxide into propylene oxide and tert-butanol (D-005).

**Normal operation.**
1. The hydroperoxide solution, the soluble molybdenum catalyst and an excess of propylene are
   pumped to R-201, which is cooled on cooling water.
2. C-201 takes the propylene overhead. K-201 compresses it and E-201 condenses it.
3. The oxygen formed gathers in E-201's drum. E-202 cools the drum vapour on chilled water and
   returns its condensate; the oxygen leaves as a small vent with some propylene (D-006).

## POR Propylene oxide purification

**Purpose.** Separate the propylene oxide from the tert-butanol and purify it (D-007).

**Normal operation.**
1. C-301 takes crude propylene oxide overhead.
2. C-302, which stands for a distillation and an extractive distillation with octane, gives the
   product and a cut of the light oxygenates.
3. The product is cooled on cooling water and then, in E-302, on chilled water.

## TBR tert-Butanol recovery

**Purpose.** Free the tert-butanol from light oxygenates and catalyst (D-008).

**Normal operation.**
1. C-401 takes acetone and methanol overhead. They go to on-site fuel with the cut of C-302.
2. E-402 evaporates the tert-butanol and leaves the catalyst in a residue, which is incinerated.
3. The tert-butanol is condensed and kept above its melting point.

**Open points.** The product still holds the unconverted hydroperoxide (D-008).
