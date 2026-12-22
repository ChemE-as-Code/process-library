---
# Process narrative. Schema of this front matter: `cheme schema narrative`. Skill
# control-narrative. Each section gets a heading "## <id> <title>" below.
schema: cheme/narrative/v1
sections:
  - id: FEED
    title: Air blower, methanol vaporisation and feed superheating
    equipment: [K-101, C-101, E-101]
    blocks: [FEED]
    cases: [design]
    modes: [normal, startup, shutdown]
  - id: RXN
    title: Silver catalyst bed and waste-heat boiler
    equipment: [R-101, E-102]
    blocks: [RXN]
    cases: [design]
    modes: [normal, startup, shutdown]
  - id: ABS
    title: Formaldehyde absorption
    equipment: [C-201, E-201, P-201]
    blocks: [ABS]
    cases: [design]
    modes: [normal]
  - id: TO
    title: Off-gas thermal oxidiser with steam boiler
    equipment: [K-301, R-301, E-301]
    blocks: [TO]
    cases: [design]
    modes: [normal, startup]
unresolved:
  - "No control loops, sequences or interlocks are written yet (concept stage); the sections name none."
---

# Process narrative

> PROPOSED. This narrative describes the intended operation. It is not approved for
> implementation; its review status comes from the records in `reviews/`.

Values are not repeated here: the operating case is in `process/flowsheet.yaml`, the decisions
in `DESIGN.md`.

## FEED Air blower, methanol vaporisation and feed superheating

**Purpose.** Make a methanol-rich mixture of methanol vapour, steam and air that lies above the
upper explosion limit, superheated so that nothing condenses on the catalyst.

**Boundaries.** From the methanol tank (S3), the demineralised water header (S4) and ambient air
(S1) to the reactor inlet (S6).

**Normal operation.** The blower K-101 delivers the process air into the bottom of the vaporiser
column C-101, where it strips and vaporises the methanol and ballast water fed at the top
(water ballast process, BREF LVOC 2017 s. 6.2.2.1). LP steam in E-101 supplies the vaporisation
heat and superheats the gas leaving the demister. The air-to-methanol ratio is the main
handle of the reactor: it sets the bed temperature (D-004). In the PFD the column and its
heaters are lumped into the junction M101 and the heater E101 (D-003).

**Modes.** Startup with the bed preheated (ignition), air added only once the methanol vapour
keeps the mixture above the upper explosion limit; shutdown in the reverse order. Not detailed
at concept stage.

**Assumptions and open points.** The vaporiser is not designed as a column; the heat that
plants take from the first absorber circuit (BREF s. 6.2.2.1) is taken from LP steam here
(D-007).

## RXN Silver catalyst bed and waste-heat boiler

**Purpose.** Convert methanol to formaldehyde by dehydrogenation and partial oxidation over
silver, and quench the product gas at once.

**Boundaries.** From the superheated feed (S6) to the quenched reaction gas (S8); the boiler
raises MP steam (Q5).

**Normal operation.** The feed passes a thin bed of silver crystals at about 680 C with a
residence time below 0.1 s. The bed is adiabatic: the heat of burning part of the hydrogen
formed carries the endothermic dehydrogenation. A waste-heat boiler directly under the bed
cools the gas to limit the decomposition of formaldehyde (D-004, D-006).

**Modes.** Catalyst change every 3-9 months (BREF Table 6.2); the spent silver goes to a
refiner (D-010).

**Assumptions and open points.** Selectivity model, not kinetics (D-004); bed diameter and
loading checked only against the patent's range (equipment list).

## ABS Formaldehyde absorption

**Purpose.** Absorb formaldehyde and the unconverted methanol in water to 50 wt% formalin.

**Boundaries.** From the quenched gas (S8) and the absorber water (S9) to the product (S11)
and the off-gas (S10).

**Normal operation.** A multistage absorber with a gas cooler and pump-around coolers on
cooling water; the water fed to the top sets the formalin strength (D-006).

**Modes.** Normal operation only at concept stage.

**Assumptions and open points.** Off-gas residues and the heat of solution are assumed; no
qualified property method covers aqueous formaldehyde (D-009).

## TO Off-gas thermal oxidiser with steam boiler

**Purpose.** Burn the hydrogen-rich off-gas and its formaldehyde, methanol and CO, and recover
the heat as HP steam (BAT 45 c).

**Boundaries.** From the absorber off-gas (S10) and combustion air (S12) to the stack (S15);
HP steam (Q7).

**Normal operation.** The off-gas burns without support fuel; the combustion air fan K-301
holds the excess oxygen of the flue gas (D-008).

**Modes.** A start-up burner on fuel gas heats the chamber before the reactor starts; not in
the PFD.

**Assumptions and open points.** Destruction efficiency and stack temperature assumed (D-008);
NOx from the flame is an estimate in the LCA (D-010).
