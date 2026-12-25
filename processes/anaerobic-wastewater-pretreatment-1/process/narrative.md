---
# Process narrative. Schema of this front matter: `cheme schema narrative`. Skill
# control-narrative. Each section gets a heading "## <id> <title>" below.
schema: cheme/narrative/v1
sections:
  - id: FEED
    title: Equalisation, dosing and heating
    equipment: [P-101, T-101, P-103, P-104, P-102, E-101]
    blocks: [P101, T101, U101, P102, E101]
    cases: [design]
    modes: [normal]
  - id: UASB
    title: UASB reactors
    equipment: [R-101]
    blocks: [R101, V101]
    cases: [design]
    modes: [normal]
  - id: GAS
    title: Biogas line and flare
    equipment: [A-301, K-301, F-301]
    blocks: [X101, A301, X301, K301, X302, F301]
    cases: [design]
    modes: [normal]
  - id: HEAT
    title: Biogas boiler and hot water
    equipment: [B-401, P-401]
    blocks: [B401, U401, U402]
    cases: [design]
    modes: [normal]
unresolved:
  - Start-up and seeding, turndown, standstill of the producing plant and the loss of the boiler are not designed.
  - No control loops or interlocks yet.
---

# Process narrative

> PROPOSED. This narrative describes the intended operation. It is not approved for
> implementation; its review status comes from the records in `reviews/`.

Values are in the design case of `process/flowsheet.yaml` and in `DESIGN.md`.

## FEED Equalisation, dosing and heating

**Purpose.** Even out the flow and strength, start the acidification, and give the reactors a feed
at their temperature and pH.
**Boundaries.** From the screened wastewater (S1) to the heated reactor feed.
**Normal operation.** The influent pumps lift the wastewater into the covered, mixed tank T-101, where
part of the sugars ferments to acetic acid. Caustic soda (S2) is dosed on the pH and urea (S3) in
proportion to the COD load. The feed pumps push the wastewater through the hot-water heater E-101.
**Assumptions and open points.** The caustic dose depends on the influent's alkalinity (D-005). The
tank's ventilation air goes to an odour control outside the balance.

## UASB UASB reactors

**Purpose.** Convert the organics to biogas and keep the granular sludge in the reactor.
**Boundaries.** From the reactor feed to the raw biogas, the effluent (S10) and the excess sludge (S11).
**Normal operation.** The feed rises through the sludge bed of two parallel reactors. Separators at
the top part gas, water and sludge. The effluent leaves by gravity to aerobic polishing, with the
dissolved methane and some washed-out biomass. Excess sludge is drawn off.
**Assumptions and open points.** Conversions are fitted to one plant's COD removal; no kinetics (D-004).

## GAS Biogas line and flare

**Purpose.** Remove the hydrogen sulfide and burn the gas the boiler does not take.
**Boundaries.** From the raw biogas to the boiler (S20) and the flare's flue gas (S24).
**Normal operation.** An assumed share of the raw biogas is lost by leakage (S12). The rest passes the
iron hydroxide bed and the blower. The boiler takes what the heat demand needs, the flare the rest.
**Assumptions and open points.** The flare has to take all biogas when the boiler stops. The spent bed
can self-heat in air (D-008).

## HEAT Biogas boiler and hot water

**Purpose.** Heat the reactor feed and cover the heat losses.
**Boundaries.** From the clean biogas and the air to the flue gas (S23) and the hot water to E-101.
**Normal operation.** The boiler follows the temperature of the reactor feed.
**Assumptions and open points.** At a lower methane yield or a colder influent the biogas does not
suffice (D-009); a second fuel is not designed.
