---
# Process narrative. Schema of this front matter: `cheme schema narrative`. Skill
# control-narrative. Each section gets a heading "## <id> <title>" below.
schema: cheme/narrative/v1
sections:
  - id: RXN
    title: Ammonolysis
    equipment: [E-101, R-101]
    blocks: [RXN]
    cases: [design]
    modes: [normal, startup, shutdown]
  - id: PRE
    title: Glycine precipitation, centrifuging and drying
    equipment: [CR-201, CF-201, DR-201]
    blocks: [PRE]
    cases: [design]
    modes: [normal]
  - id: MRC
    title: Methanol recovery
    equipment: [E-202, T-301]
    blocks: [MRC]
    cases: [design]
    modes: [normal]
  - id: AMC
    title: Ammonium chloride recovery and catalyst recycle
    equipment: [CR-401, CF-401, DR-401, E-401]
    blocks: [AMC]
    cases: [design]
    modes: [normal]
unresolved:
  - "No control loops, sequences or interlocks are written yet (concept stage); the reactor's dosing interlock is an open item (DESIGN.md D-010)."
---

# Process narrative

> PROPOSED. This narrative describes the intended operation. It is not approved for
> implementation; its review status comes from the records in `reviews/`.

The values are in the design case of `process/flowsheet.yaml`; the decisions in `DESIGN.md`.

## RXN Ammonolysis

**Purpose.** Convert monochloroacetic acid to glycine and ammonium chloride.
**Boundaries.** From the MCA solution (S01), the liquid ammonia (S02), the HMT make-up (S04), the
recycled catalyst liquor (S24) and the dilution water (S30) to the reactor liquor (S06).
**Normal operation.** The ammonia is vaporised in E-101 and sparged into the stirred reactor
R-101, which runs full and continuously at 343 K. The ammonia is dosed on pH (about 7), the MCA
solution on the production rate, the HMT make-up on the HMT to MCA ratio of the feed, the dilution
water on the liquor's salt concentration. The jacket and coil remove the heat of reaction to
cooling water.
**Modes.** Start-up on a heel of recycled liquor brought to temperature before the MCA is dosed;
on a loss of cooling or agitation, or a high temperature, the MCA and ammonia feeds stop.
**Assumptions and open points.** Conversion model; dosing interlocks and calorimetry open
(D-010).

## PRE Glycine precipitation, centrifuging and drying

**Purpose.** Precipitate the glycine and leave the ammonium chloride in solution.
**Boundaries.** From S06 and the methanol (S07, S08, S11) to the dried glycine (S14), the mother
liquor (S13) and the dryer vapour (S15).
**Normal operation.** Methanol is mixed into the hot liquor in CR-201 in proportion to its water,
and the crystallizer is cooled to 293 K on chilled water. The slurry is centrifuged in CF-201 and
the cake washed with recovered methanol, then dried in DR-201 under nitrogen; the vapour is
condensed in E-202.
**Assumptions and open points.** Imposed crystal yield; NH4Cl solubility in the methanol liquor
not checked (D-005, L-5).

## MRC Methanol recovery

**Purpose.** Recover the methanol for the crystallizer and the wash.
**Boundaries.** From S13 and S16 to the distillate (S18) and the bottoms (S19).
**Normal operation.** T-301 takes the methanol overhead; the distillate is split between the wash
and the crystallizer.
**Assumptions and open points.** A component split, not a column design (D-006).

## AMC Ammonium chloride recovery and catalyst recycle

**Purpose.** Recover the ammonium chloride and return the catalyst.
**Boundaries.** From S19 to the dried salt (S26), the recycled liquor (S24), the purge (S25), the
dilution water (S30) and the surplus condensate (S31).
**Normal operation.** CR-401 evaporates water under vacuum at 323 K; the salt is centrifuged in
CF-401 and dried in DR-401; the mother liquor goes back to the reactor and a fixed share is
purged; the vapour is condensed in E-401 and the condensate dilutes the reactor feed.
**Assumptions and open points.** Salt solubility from pure water; purge share and treatment
(D-006, D-007).
