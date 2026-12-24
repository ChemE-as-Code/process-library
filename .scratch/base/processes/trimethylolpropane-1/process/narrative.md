---
# Process narrative. Schema of this front matter: `cheme schema narrative`. Skill
# control-narrative. Each section gets a heading "## <id> <title>" below.
schema: cheme/narrative/v1
sections:
  - {id: RXN, title: Reaction and neutralisation, equipment: [E-101, R-101, V-101], blocks: [RXN], cases: [design], modes: [normal]}
  - {id: FRC, title: Formaldehyde recovery and evaporation, equipment: [C-101, C-102, E-102], blocks: [FRC], cases: [design], modes: [normal]}
  - {id: EXT, title: Extraction and solvent recovery, equipment: [E-201, C-201, C-202, C-203], blocks: [EXT], cases: [design], modes: [normal]}
  - {id: REF, title: TMP refining, equipment: [C-301, C-302, E-301], blocks: [REF], cases: [design], modes: [normal]}
  - {id: FOR, title: Sodium formate, equipment: [CR-401], blocks: [FOR], cases: [design], modes: [normal]}
unresolved: []
---

# Process narrative

> PROPOSED. This narrative describes the intended operation. It is not approved for
> implementation; its review status comes from the records in `reviews/`.

Do not repeat values here: refer to the operating case in `process/flowsheet.yaml` and the
decisions in `DESIGN.md`. No control loops or trips are defined yet (concept stage).

## RXN Reaction and neutralisation

**Purpose.** n-Butyraldehyde reacts with excess formaldehyde and caustic soda in water to TMP
and sodium formate (D-004); the free caustic is neutralised with formic acid (D-005).
**Boundaries.** From the feeds (n-butyraldehyde, formalin, caustic soda, make-up water), the
recovered formalin S5 and the condensate S6 to the neutralised liquor S13.
**Normal operation.** The butyraldehyde is premixed with the formaldehyde and the caustic added
with complete mixing; the mixed feed is cooled in E-101 and the reactor runs adiabatically for
about an hour. The formaldehyde and caustic ratios and the liquor's strength are the design
specifications of the flowsheet.
**Modes.** Start-up and shutdown sequences are not defined at this stage.
**Assumptions and open points.** Complete conversion, the by-product split and the heat of
reaction (D-004); no calorimetry (D-010).

## FRC Formaldehyde recovery and evaporation

**Purpose.** Strip the excess formaldehyde for recycle, purge the methanol, concentrate the
liquor (D-005).
**Normal operation.** C-101 at 300 kPa(a) on MP steam; its overhead heats E-102, C-203 and the
crystalliser (D-008); C-102 takes the methanol cut; E-102's condensate returns as dilution water.

## EXT Extraction and solvent recovery

**Purpose.** Extract the TMP from the formate liquor with ethyl acetate and recover the solvent
(D-006).
**Normal operation.** C-201 counter-current at about 50 C; C-202 strips the extract on LP steam,
C-203 the raffinate; the solvent circulates with a small make-up.

## REF TMP refining

**Purpose.** Dewater the crude TMP and distil it under deep vacuum (D-007).
**Normal operation.** C-301 at 20 kPa(a), C-302 at 0.4 kPa(a) on HP steam; the product is kept
molten; the heavy residue leaves for disposal or a di-TMP recovery.

## FOR Sodium formate

**Purpose.** Crystallise, centrifuge and dry the sodium formate from the raffinate (D-009).
**Normal operation.** An evaporative crystalliser heated by C-101's overhead; the mother liquor
is purged to the effluent.
