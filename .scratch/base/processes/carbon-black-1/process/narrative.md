---
# Process narrative. Schema of this front matter: `cheme schema narrative`. Skill
# control-narrative. Each section gets a heading "## <id> <title>" below.
schema: cheme/narrative/v1
sections:
  - id: RXN
    title: Furnace reactor, preheat and quench
    equipment: [K-101, E-101, E-102, R-101, V-103]
    blocks: [RXN]
    cases: [design]
    modes: [normal, startup, shutdown]
  - id: SEP
    title: Black collection and tail-gas split
    equipment: [F-201]
    blocks: [SEP]
    cases: [design]
    modes: [normal]
  - id: FIN
    title: Wet pelletising and drying
    equipment: [M-301, D-301]
    blocks: [FIN]
    cases: [design]
    modes: [normal]
  - id: TGB
    title: Tail-gas boiler and stack
    equipment: [B-401, X-401]
    blocks: [TGB]
    cases: [design]
    modes: [normal, startup]
unresolved:
  - "No control loops, sequences or interlocks are defined yet (concept stage): the narrative names the controlled quantities only."
  - "Start-up of the reactor on natural gas alone and the venting or flaring of off-spec tail gas during start-up are not designed (BREF 4.3.2.2)."
---

# Process narrative

> PROPOSED. This narrative describes the intended operation. It is not approved for
> implementation; its review status comes from the records in `reviews/`.

Do not repeat values here: refer to the operating case in `process/flowsheet.yaml`, the
setpoints in `control/loops.yaml` and the trips in `control/cause-effect.yaml`.

## RXN Furnace reactor, preheat and quench

**Purpose.** Turn the feedstock oil into carbon black by incomplete combustion and cracking.
**Boundaries.** From the oil (S1), natural gas (S3), process air (S4) and additive (S6) feeds to
the quenched smoke to the filter (S14).
**Normal operation.** The blower K-101 delivers the process air, which the air preheater E-101
heats on the quenched smoke. Natural gas burns with it in the combustion zone of R-101; the oil,
heated in E-102 and dosed with the potassium acetate solution, is atomised into the hot gas,
where it cracks to black, hydrogen and carbon monoxide. Water sprayed into the reactor stops the
reactions (primary quench); a second spray in V-103 cools the smoke to the filter temperature.
The ratio of air to oil sets the yield and the grade; the potassium dose the structure. The
quench water is set by the quench temperatures.
**Modes.** Start-up on natural gas and air with the oil introduced once the refractory is hot;
shutdown oil first. Not designed in detail.
**Assumptions and open points.** The reactor model is an element balance, not kinetics (DESIGN.md
D-005); one line is drawn (D-001, O-1).

## SEP Black collection and tail-gas split

**Purpose.** Separate the black from the tail gas.
**Boundaries.** From S14 to the fluffy black (S15) and the tail gas to the dryer furnace (S18)
and the boiler (S19).
**Normal operation.** The bag filter F-201 collects the black; the bags are cleaned by reverse
gas pulses. The filtered tail gas splits: the dryer furnace takes what its heat demand needs, the
boiler the rest.
**Assumptions and open points.** All black is collected (D-008); the dust that passes the filters
is an emission estimate (D-013).

## FIN Wet pelletising and drying

**Purpose.** Densify the fluffy black into pellets and dry them.
**Boundaries.** From S15 and the pelletising water (S16) to the product (S20), the dryer vapour
(S24) and the dryer furnace flue (S23).
**Normal operation.** The pin-mixer pelletiser M-301 mixes the black with about its own weight of
water. The rotary drum D-301 is heated from outside by the furnace burning tail gas with air; the
vapour is purged to the stack, the dried pellets go to storage.
**Assumptions and open points.** Product moisture and dryer losses are ASSUMED (D-009).

## TGB Tail-gas boiler and stack

**Purpose.** Burn the remaining tail gas and raise MP steam for export.
**Boundaries.** From S19 and the boiler air (S25) to the steam export (Q4) and, with S23 and S24,
the stack (S27).
**Normal operation.** The boiler B-401 fires the tail gas with air at a set oxygen in the flue gas
and raises saturated MP steam for the site header. The dryer furnace flue, the dryer vapour and
the boiler flue gas leave by the stack X-401.
**Modes.** On boiler trip the tail gas would have to be flared (not designed).
**Assumptions and open points.** No flue-gas desulfurisation; SO2 above the BAT level with this
oil (D-006, O-3).
