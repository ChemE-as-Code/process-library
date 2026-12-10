---
# Process narrative. Schema of this front matter: `cheme schema narrative`. Skill
# control-narrative. Each section gets a heading "## <id> <title>" below.
schema: cheme/narrative/v1
sections:
  - id: RXN
    title: Condensation
    equipment: [P-101, E-101, R-101]
    blocks: [RXN]
    cases: [design]
    modes: [normal]
  - id: ACR
    title: Acetone recovery
    equipment: [C-101]
    blocks: [ACR]
    cases: [design]
    modes: [normal]
  - id: HYD
    title: Hydrolysis and phase separation
    equipment: [P-201, R-201, E-201, V-201]
    blocks: [HYD]
    cases: [design]
    modes: [normal]
  - id: PUR
    title: Isophorone purification
    equipment: [C-301, C-302, E-301]
    blocks: [PUR]
    cases: [design]
    modes: [normal]
  - id: WWT
    title: Wastewater column and flash
    equipment: [C-401, F-401, E-401, E-402]
    blocks: [WWT]
    cases: [design]
    modes: [normal]
unresolved: []
---

# Process narrative

> PROPOSED. This narrative describes the intended operation. It is not approved for
> implementation; its review status comes from the records in `reviews/`.

Do not repeat values here: refer to the operating case in `process/flowsheet.yaml`, the
setpoints in `control/loops.yaml` and the trips in `control/cause-effect.yaml`. No control loops
or trips are defined yet (concept stage).

## RXN Condensation

**Purpose.** Condense acetone to isophorone over dissolved potassium hydroxide.
**Boundaries.** Fresh acetone (S1), the KOH (S2) and three recycles (C-101's distillate
S8, C-301's distillate S17, the flash condensate S24) to the reactor effluent S7.
**Normal operation.** The mixed feed is pumped above the effluent's bubble pressure, heated with
MP steam and reacts adiabatically in R-101; the KOH is dosed to hold the catalyst
strength in the feed, and the recycle water sets the feed's water content (C-101's split).
**Assumptions and open points.** Per-pass conversion and yields of an old patent example
(DESIGN.md D-004); residence time and reactor type not sized; the thermal screening of D-010.

## ACR Acetone recovery

**Purpose.** Return the unconverted acetone, the mesityl oxide and most of the water to the
reactor; send the isophorone, higher condensates, the rest of the water and the KOH on.
**Boundaries.** S7 in; S8 to the reactor, S9 to the hydrolysis.
**Normal operation.** The effluent flashes into C-101 at low pressure; MP steam reboils it.
**Assumptions and open points.** Component split and reflux ASSUMED (D-005).

## HYD Hydrolysis and phase separation

**Purpose.** Split part of the higher condensates back to acetone in hot aqueous KOH; separate the
organic crude from the aqueous phase.
**Boundaries.** S9 and the wastewater column's vapour S11 in; the organic phase S15 and the
aqueous phase S16 out.
**Normal operation.** C-401's vapour heats and dilutes the hydrolysis feed; R-201 boils at its
pressure; E-201 condenses and cools the hydrolysate for V-201.
**Assumptions and open points.** Conversion set to the patent's residue (D-006); the reactive
distillation of the patents is modelled as a vessel and a cooler.

## PUR Isophorone purification

**Purpose.** Top the light ends off the organic phase and distil isophorone under vacuum.
**Boundaries.** S15 in; S17 to the reactor, the product S20, the residue S21.
**Normal operation.** C-301 at about atmospheric pressure, C-302 at 10 kPa(a), both on HP steam.
**Assumptions and open points.** Neutralisation of the organic phase before distillation is not
modelled (D-007); splits and refluxes ASSUMED.

## WWT Wastewater column and flash

**Purpose.** Recover the isophorone and most of the water of the aqueous phase as vapour for the
hydrolysis, and a further part of the water for the reactor.
**Boundaries.** S16 in; the vapour S11, the condensate S24, the wastewater S26 out.
**Normal operation.** C-401 at 3.7 MPa(a) on HP steam; its bottoms flash to 300 kPa(a); a
defoamer is dosed to its feed in the patent (not modelled).
**Assumptions and open points.** The patent's 75/25 % water shares taken as given (D-006).
