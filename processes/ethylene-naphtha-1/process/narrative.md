---
# Process narrative. Schema of this front matter: `cheme schema narrative`. Skill
# control-narrative. Each section gets a heading "## <id> <title>" below.
schema: cheme/narrative/v1
sections:
  - id: CRK
    title: Cracking furnaces and transfer line exchangers
    equipment: [H-101, H-103, E-101]
    blocks: [CRK, CRK2]
    cases: [design]
    modes: [normal]
  - id: QCH
    title: Primary fractionation, water quench and dilution steam
    equipment: [T-201, T-202, E-210]
    blocks: [QCH]
    cases: [design]
    modes: [normal]
  - id: CGC
    title: Cracked gas compression, caustic wash and drying
    equipment: [K-301, V-301, T-310, V-302, D-320]
    blocks: [CGC]
    cases: [design]
    modes: [normal]
  - id: CHL
    title: Cold section and refrigeration
    equipment: [T-401, E-402, K-701]
    blocks: [CHL]
    cases: [design]
    modes: [normal]
  - id: FRAC
    title: C2 and C3 fractionation and gasoline collection
    equipment: [T-501, R-501, T-502, T-601, R-601, T-602, T-603]
    blocks: [C2F, C3F]
    cases: [design]
    modes: [normal]
unresolved: []
---

# Process narrative

> PROPOSED. This narrative describes the intended operation. It is not approved for
> implementation; its review status comes from the records in `reviews/`.

Do not repeat values here: refer to the operating case in `process/flowsheet.yaml`. No control
loops, sequences or trips are defined at this concept stage.

## CRK Cracking furnaces and transfer line exchangers

**Purpose.** Crack the naphtha, and the ethane recycled from the C2 splitter, with dilution
steam into the olefin-rich cracked gas, and recover its high-temperature heat as SHP steam.

**Boundaries.** From the naphtha battery limit (S101), the dilution steam (S104, S108) and the
ethane recycle (S102) to the cracked gas leaving the transfer line exchangers (S111); the fuel
header collects the tail gas (S405), the splitter vents (S504, S604) and the propane (S609); the
flue gas (S804) leaves through the stack.

**Normal operation.** Naphtha and steam are preheated and vaporised in the convection section and
cracked in the radiant coils at the coil outlet conditions of D-004; the ethane runs in its own
coil. The cracked gas is cooled in the transfer line exchangers, which raise SHP steam together
with the convection section (D-007). The fireboxes burn only the plant's own fuel gas (D-013).

**Modes.** Decoking of one furnace at a time while the others run is assumed covered by spare
capacity (not sized). Startup and shutdown are not described at concept stage.

**Assumptions and open points.** The yields are the BREF once-through slate, not a kinetic model
(D-005); the coil outlet temperature, steam ratio and the number of furnaces are not optimised.

## QCH Primary fractionation, water quench and dilution steam

**Purpose.** Take the pyrolysis fuel oil out of the cracked gas, use the quench-oil heat for the
dilution steam, condense the dilution steam and the heavy gasoline, and return the process water
as dilution steam.

**Boundaries.** From S111 to the quenched gas S201, the fuel oil S206, the heavy gasoline S205
and the blowdown S204; the compressor condensates (S302, S308, S310) and the BFW make-up (S203)
come back to the dilution steam generator.

**Normal operation.** The primary fractionator cools the gas with circulating quench oil, whose
heat boils process water in the dilution steam generator; MP steam supplies the rest (D-007).
The quench water tower cools the gas to near ambient against cooling water.

**Modes.** Not described at concept stage.

**Assumptions and open points.** Sharp splits by component lump; dissolved hydrocarbons in the
process water and the water-gasoline emulsion are not modelled (D-007).

## CGC Cracked gas compression, caustic wash and drying

**Purpose.** Compress the cracked gas to the pressure of the cold section, remove the H2S with
caustic soda and dry the gas.

**Boundaries.** From S201 to the dry gas S311; fresh caustic S304 in, spent caustic S305 out.

**Normal operation.** Five centrifugal stages with intercoolers and knock-out drums; the caustic
tower sits after the third stage, the molecular sieve dryers after the last (D-008, D-009).

**Modes.** Dryer regeneration is a cycle not modelled at concept stage.

**Assumptions and open points.** Electric drives are counted (D-015); hydrocarbon condensate in
the interstage drums is not modelled.

## CHL Cold section and refrigeration

**Purpose.** Separate hydrogen and methane from the C2+ hydrocarbons at low temperature.

**Boundaries.** From S311 to the C2+ liquid S402, the hydrogen streams S403 and S404 and the tail
gas S405.

**Normal operation.** A chilling train and front-end demethaniser with a cold box for hydrogen;
a propylene and ethylene refrigeration cascade (K-701) takes the chilling, demethaniser,
deethaniser and C2 splitter condenser duties (D-010, D-014).

**Modes.** Not described at concept stage.

**Assumptions and open points.** Refrigeration power from a Carnot fraction, not a cycle model
(D-014). The demethaniser and C2 splitter reboilers, which on a cracker take refrigerant and
feed heat, are not modelled, so the refrigeration power and cooling water are upper estimates
(D-014).

## FRAC C2 and C3 fractionation and gasoline collection

**Purpose.** Make polymer-grade ethylene and propylene, the crude C4 cut and the raw pyrolysis
gasoline, and recycle the ethane.

**Boundaries.** From S402 to the products S505, S605, S606 and S608, the ethane recycle S102 and
the vents and propane to fuel.

**Normal operation.** Deethaniser, acetylene converter and C2 splitter; depropaniser, MAPD
converter, C3 splitter and debutaniser. The C5/C6 bottoms of the debutaniser join the heavy
gasoline from the quench water tower (D-010, D-011).

**Modes.** Not described at concept stage.

**Assumptions and open points.** Sharp splits by lump; product specifications reduced to the main
impurity (D-010).
