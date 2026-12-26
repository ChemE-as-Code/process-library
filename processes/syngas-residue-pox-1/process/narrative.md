---
# Process narrative. Schema of this front matter: `cheme schema narrative`. Skill
# control-narrative. Each section gets a heading "## <id> <title>" below.
schema: cheme/narrative/v1
sections:
  - id: GAS
    title: Gasifier and its feeds
    equipment: [P-101, E-101, K-101, R-101]
    blocks: [GAS]
    cases: [design]
    modes: [normal, startup, shutdown]
  - id: SGC
    title: Synthesis gas cooler and economiser
    equipment: [E-102, E-103]
    blocks: [SGC]
    cases: [design]
    modes: [normal]
  - id: SCR
    title: Soot scrubbing, COS hydrolysis and gas cooling
    equipment: [C-201, E-201, R-201, E-202, V-202, P-201, E-203, F-201]
    blocks: [SCR]
    cases: [design]
    modes: [normal]
  - id: AGR
    title: Acid gas removal
    equipment: [C-301]
    blocks: [AGR]
    cases: [design]
    modes: [normal]
unresolved:
  - "No control loops, sequences or interlocks are defined yet (concept stage): the narrative names the controlled quantities and control/instrument-list.yaml the proposed instruments only (DESIGN.md D-015)."
  - "Start-up, heat-up of the refractory and the flaring of off-spec gas are not designed (DESIGN.md O-5)."
---

# Process narrative

> PROPOSED. This narrative describes the intended operation. It is not approved for
> implementation; its review status comes from the records in `reviews/`.

Do not repeat values here: refer to the operating case in `process/flowsheet.yaml`, the
setpoints in `control/loops.yaml` and the trips in `control/cause-effect.yaml`.

## GAS Gasifier and its feeds

**Purpose.** Turn the residue into hydrogen and carbon monoxide.
**Boundaries.** From the residue (S1), oxygen (S3) and feed water (S5) to the raw gas (S9).
**Normal operation.** P-101 pumps the hot residue through the preheater E-101 to the burner of R-101,
where it is atomised with the moderator steam and meets the oxygen from K-101. No catalyst is used. The
ratio of oxygen to residue sets the temperature; the steam moderates it and suppresses soot. The outlet
temperature is hard to measure directly, so the CH4 content of the gas is a useful indicator.
**Modes.** Start-up on a heat-up burner; at a trip the oxygen closes first. Not designed.
**Assumptions and open points.** The reactor is an equilibrium model with set soot and CH4 (DESIGN.md
D-005); streams S7 and S8 are calculation steps, not physical states.

## SGC Synthesis gas cooler and economiser

**Purpose.** Recover the high-temperature heat as HP steam.
**Boundaries.** From S9 to S11 and the steam users (Q1 to Q6).
**Normal operation.** The gas passes E-102, which raises saturated steam, and E-103, which heats its feed
water. The plant takes the moderator steam and its own heating steam; the rest is exported.
**Assumptions and open points.** Fouling by soot and vanadium is not assessed (O-3).

## SCR Soot scrubbing, COS hydrolysis and gas cooling

**Purpose.** Remove soot and ash, turn COS into H2S and cool the gas.
**Boundaries.** From S11 to the cold gas (S17), the filter cake (S20) and the filtered soot water (S21).
**Normal operation.** C-201 washes the gas with condensate returned by P-201 and saturates it. E-201 lifts
it above its dew point before the hydrolysis bed R-201; E-202 cools it and V-202 separates the
condensate. The soot water is cooled in E-203 and filtered in F-201. The scrubber level sets the soot water
drawn off.
**Assumptions and open points.** All solids are caught; dissolved gases are neglected (D-008, O-4).

## AGR Acid gas removal

**Purpose.** Remove the H2S.
**Boundaries.** From S17 to the synthesis gas (S22) and the acid gas (S23).
**Normal operation.** A selective amine absorbs the H2S and part of the CO2; the regenerator, heated by HP
steam let down, releases them to the Claus unit outside the boundary.
**Assumptions and open points.** A specified split, not a column model (D-009, O-6).
