---
# Process narrative. Schema of this front matter: `cheme schema narrative`. Skill
# control-narrative. Each section gets a heading "## <id> <title>" below.
schema: cheme/narrative/v1
sections:
  - id: INC
    title: Incineration and heat recovery
    equipment: [K-101, F-101, H-101]
    blocks: [INC]
    cases: [design]
    modes: [normal, startup, shutdown]
  - id: HRC
    title: Quench and HCl recovery
    equipment: [Q-101, C-101]
    blocks: [HRC]
    cases: [design]
    modes: [normal, startup, shutdown]
  - id: SCR
    title: Caustic scrubbing and stack
    equipment: [C-201, K-201]
    blocks: [SCR]
    cases: [design]
    modes: [normal, startup, shutdown]
unresolved:
  - "No control loops, sequences or interlocks are defined at the concept stage."
  - "Whether 30 wt% acid can be reached at the absorber top temperature is not checked (DESIGN.md D-006)."
---

# Process narrative

> PROPOSED. This narrative describes the intended operation. It is not approved for
> implementation; its review status comes from the records in `reviews/`.

Values are in the design case of `process/flowsheet.yaml`; decisions in `DESIGN.md`.

## INC Incineration and heat recovery

**Purpose.** Destroy the chlorinated light and heavy ends of the EDC/VCM plant and recover their
heat as MP steam.
**Boundaries.** From the residue tie-ins (S1 liquid heavy ends, S2 light-ends vent gas), the natural
gas (S3) and the air intake (S4) to the boiler outlet (S8).
**Normal operation.** The forced-draught fan K-101 feeds air to F-101, set so that the gas leaves
the furnace at the design exit temperature (D-004); the liquid is atomised, the vent gas fed
through its own nozzles, the natural-gas pilot keeps a flame. The organics burn out to CO2, water
and HCl; part of the HCl turns to Cl2 by the Deacon equilibrium at the exit (D-005). The
waste-heat boiler H-101 cools the gas and raises saturated MP steam for the site header (D-006).
**Modes.** Start-up on natural gas until the furnace is above the IED's minimum temperature, then
the residues; on a trip the residues go to the EDC/VCM plant's buffer storage (not designed here).
**Assumptions and open points.** Residence time and burner design are not modelled.

## HRC Quench and HCl recovery

**Purpose.** Cool the gas quickly through the PCDD/F de novo window and recover the HCl as 30 wt%
hydrochloric acid.
**Boundaries.** From S8 to the acid (S11) and the gas to the scrubber (S13); quench water S9,
absorber water S12.
**Normal operation.** Q-101 sprays water into the gas to its saturation; C-101, a cooled
falling-film absorber with a tails tower fed with water, absorbs the HCl, its heat going to cooling
water (D-006).
**Modes.** Acid to storage; off-specification acid back to the absorber (not designed).
**Assumptions and open points.** Absorber performance and acid strength are assumed (D-006).

## SCR Caustic scrubbing and stack

**Purpose.** Remove the HCl and Cl2 the absorber leaves, to the stack values of D-007.
**Boundaries.** From S13 with the caustic S16 and water S17 to the stack (S19) and the bleed (S15).
**Normal operation.** C-201 circulates dilute caustic; the bleed keeps its salt content (D-008);
the induced-draught fan K-201 holds the draught of the whole gas path (D-009).
**Modes.** Caustic dosing follows the pH of the circulation (loop not defined yet).
**Assumptions and open points.** The bleed's hypochlorite is reduced at the site's wastewater
treatment (not designed here).
