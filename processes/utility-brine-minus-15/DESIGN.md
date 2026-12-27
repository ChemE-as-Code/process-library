# Design decisions

utility-brine-minus-15: ethylene glycol brine at -15 degC from a water-cooled two-stage ammonia
plant, a library utility and the second of the three refrigeration levels below
`utility-chiller`'s 6 degC (library ADR 0049; the others are `utility-ice-water` and
`utility-brine-minus-30`). A concept-stage Tier 2 entry built on `utility-chiller`'s method.
Every number here is a concept estimate. Values are sourced (SRC-n) or marked ASSUMED.

## Source register

| id | source | what is taken |
|---|---|---|
| SRC-2 | US DOE FEMP, *Minimum Efficiency Requirements Tables for Heating and Cooling Product Categories*, document dated 30 December 2022 (https://www.energy.gov/femp/articles/minimum-efficiency-requirements-tables-heating-and-cooling-product-categories, read 2026-12-03 for utility-chiller) | water-chilling packages, water-cooled, electrically operated positive displacement, >= 150 t and < 300 t: ASHRAE 90.1 Path A "<=0.628 FL" kW/t (D-003); the table is not limited to a refrigerant |
| SRC-3 | WRI/WBCSD *GHG Protocol HFC Tool*, Version 1.0 (January 2005), Table 2 "Default Assumptions from IPCC Good Practice Guidelines" (values from the IPCC Good Practice Guidance 2000) (https://ghgprotocol.org/sites/default/files/hfc-cfc_1.pdf, read 2026-12-12) | industrial refrigeration including food processing and cold storage: lifetime 10-20 years, charge 10-10 000 kg, assembly 0.5-3 % and annual leakage 7-25 % of the initial charge per year, recycling efficiency 80-90 % of the remainder (D-005) |
| SRC-5 | Ammonia equation of state of Gao et al. (J. Phys. Chem. Ref. Data, CoolProp bibliography key Gao-JPCRD-2020), evaluated with CoolProp 8.0.0 (Bell et al. 2014) | saturation pressures and enthalpies of both stages and the intercooler (scripts/balance.py) |
| SRC-6 | CoolProp 8.0.0's incompressible-fluid model `INCOMP::MEG` (aqueous ethylene glycol by mass fraction) | the brine's heat capacity and density at -12.5 degC and its freezing point (D-004) |
| SRC-7 | AHRI Standard 550/590 standard rating conditions (as commonly stated: 44 degF leaving chilled water; 95 degF leaving condenser water) | the conditions SRC-2 rates at (D-003); the standard itself was not read here |

## D-001 Technology and boundary (2026-12-12)

**Chosen: a water-cooled two-stage ammonia (R-717) plant with two oil-injected open screw
compressors (low stage K-101, high stage K-102), an open flash intercooler (D-102), a flooded
shell-and-tube evaporator with a surge drum (E-101), a shell-and-tube condenser on cooling water
(E-102) with a high-pressure receiver (D-101), and a secondary brine loop of ethylene glycol in
water.**

- The product is cold: heat taken from the consumers' brine, delivered at -15 degC and returned
  at -10 degC, in kWh (`product:cold`, registry `chilled-water`, carrier cold at -15 degC, level
  BR-15). It serves duties from -15 up to 1 degC (library ADR 0049).
- **Ammonia, two stages.** Ammonia is the industrial refrigerant at these levels (GWP 0; toxic and
  mildly flammable, D-007). With one stage the plant would work across a pressure ratio of 7.5
  (190 to 1429 kPa); two stages with an open flash intercooler split it into two ratios of 2.74,
  each close to the rating cycle's 2.81 on which the efficiency is based (D-003), and the
  intercooler's flash gas is compressed only by the high stage. Rejected: a single-stage screw
  with an economiser (one machine, but the efficiency basis would be carried far from its pressure
  ratio); CO2/NH3 cascade (another refrigerant and a third circuit).
- **A secondary brine loop** (40 wt% ethylene glycol), not direct expansion at the consumers:
  the consumers are many batch vessels and condensers across a site, and a brine keeps the
  ammonia inside the machinery room (D-007). Glycol rather than calcium chloride: less corrosive
  to carbon steel at the consumers. The brine is in the loop's inventory; its make-up is not
  counted (D-006).
- **Condenser on cooling water** (`product:heat-rejected`, registry `cooling-water`,
  `utility-cooling-tower`'s 25/35 degC); the two compressors' oil coolers are taken in the
  condenser duty.
- Boundary: the plant with its brine pump (P-201); the consumers' exchangers and the cooling
  water's pumps and fans are outside. Infrastructure is excluded; refrigerant losses are not.

## D-002 Capacity, levels and operation (2026-12-12)

- **1000 kW of cold**, ASSUMED, as `utility-chiller`: one hour is the 1000 kWh dataset basis.
- Brine -15 degC supply (the level, ADR 0049) and -10 degC return (5 K range, ASSUMED). Why
  -15 degC: the library's brine consumers state -10 to -30 degC; -15 degC serves the eight at
  -15 degC and the seven at -10 degC and the one chilled water at 0 degC (benzyl-alcohol-1), and
  a -30 degC level would charge those at its electricity, about 40 % more (ADR 0049).
- Cooling water 25 degC supply, 35 degC return. Full load, 8000 h/a (ASSUMED).

## D-003 Cycle and compressor efficiency (2026-12-12)

- Evaporating at -20 degC (5 K below the -15 degC leaving brine, ASSUMED: a flooded
  shell-and-tube evaporator with a viscous brine), condensing at 37 degC (2 K above the leaving
  cooling water, ASSUMED as `utility-chiller`). Intermediate saturation at the geometric mean of
  the pressures: 521.1 kPa, 5.3 degC (ASSUMED, the usual first choice; it makes the two ratios
  equal, 2.74).
- Open flash intercooler (D-102): the low stage's discharge is bubbled through the intercooler's
  liquid and leaves saturated; the condensate from the condenser is flashed into it; the
  intercooler's liquid is expanded to the evaporator. Saturated states, isenthalpic valves, no
  line losses, no heat gain (ASSUMED). The intercooler's energy balance sets the high-stage flow
  (3881.95 kg/h) from the low-stage flow (3040.70 kg/h).
- **Efficiency.** The ASHRAE 90.1 Path A full-load minimum of a water-cooled positive-displacement
  chiller of 150 to 300 tons (SRC-2: 0.628 kW/ton, COP 5.600 at AHRI conditions, SRC-7) gives on
  the ammonia cycle at 4.67/37 degC an overall compressor efficiency (isentropic work over
  electric input) of **0.7449** (the same calculation as `utility-ice-water`'s D-003). Each stage
  works across a ratio of 2.74, close to the rating cycle's 2.81, and is given that efficiency
  (ASSUMED). Low stage 152.66 kW, high stage 205.10 kW, together 357.76 kW for the 1024.41 kW
  evaporator duty: **COP 2.863**, 64 % of the Carnot COP between -20 and 37 degC (4.44).
- Discharge 65.7 degC (low stage) and 95.3 degC (high stage) on the isentropic-efficiency path;
  in oil-injected screws the oil coolers take much of that heat, into the same cooling water.
  Condenser and oil-cooler duty = evaporator duty + compressors = 1382.17 kW.

## D-004 Brine and its pump (2026-12-12)

- 40 wt% ethylene glycol (ASSUMED): SRC-6 gives its freezing point as -23.8 degC, below the
  -20 degC evaporating temperature, so the brine does not freeze on the tubes; heat capacity
  3.379 kJ/(kg K), density 1064.6 kg/m3 at -12.5 degC.
- 218.3 t/h (205.1 m3/h) over the 5 K range against 300 kPa (evaporator, headers and the
  consumers' exchangers, ASSUMED as `utility-chiller`) at a pump-and-motor efficiency of 0.70
  (ASSUMED): 24.41 kW, counted as heat in the brine, which the evaporator removes (E2 into E101).

## D-005 Refrigerant charge and losses (2026-12-12)

SRC-3's industrial-refrigeration defaults give ranges. Chosen, each ASSUMED inside them:

| | value | SRC-3 range (industrial refrigeration) | where it lands |
|---|---|---|---|
| charge | 200 kg (0.20 kg/kW) | 10-10 000 kg | inside; a flooded evaporator, surge drum, intercooler and receiver hold more than a packaged chiller; TODO from a vendor rating |
| lifetime | 20 a | 10-20 a | top |
| installation (assembly) loss | 1 % of the charge, once | 0.5-3 % | lower part: field-erected but pressure-tested |
| annual leakage | 7 % of the charge per year | 7-25 % | bottom: a plant room with ammonia detection, where a leak is found by smell and sensor |
| end-of-life recovery | 85 % of the charge | 80-90 % | middle |

Annual loss = 200 x (0.07 + 0.01/20 + 0.15/20) = 15.6 kg/a, **1.95 g per 1000 kWh of cold** at
8000 h/a, replaced by make-up (`feed:NH3`) and emitted to air as ammonia (`emission:NH3`): no
direct global-warming effect; counted in the Atlas in the categories that characterise ammonia to
air, reported uncharacterised in the plant's own IPCC-only assessment (L-5).

## D-006 Flowsheet, what core solves, LCI (2026-12-12)

- One block RC with ten steps: E101 evaporator, K101 low-stage compressor, M102 the
  intercooler's mixing (low-stage gas and flashed condensate), SP102 its vapour/liquid split
  (vapour fraction 0.5608 by mass, from scripts/balance.py), K102 high-stage compressor, E102
  condenser, M101 receiver (make-up), SP101 the lumped losses, V102 the condensate's valve to the
  intercooler, V101 the intercooler liquid's valve to the evaporator. The circuit is torn at the
  intercooler (S3, 6922.7 kg/h); core propagates every other flow (L-4).
- Energy streams: E1 low-stage power, E5 high-stage power, E2 pump power into E101, E3 the cold
  delivered (the functional unit), E4 condenser heat to cooling water.
- `cheme assess lca --write` derives `lca/dataset.yaml` (id
  `ammonia-brine-chiller-brine-at-minus-15c`, per 1 h = 1000 kWh of cold). Per 1000 kWh of
  cold: electricity 382.17 kWh, heat to cooling water 1382.17 kWh, ammonia make-up and ammonia
  to air 1.95 g, compressor oil 2.5 g (consumable `lube-oil`, two compressors at
  `utility-chiller`'s ASSUMED 10 kg/a each; used oil to re-refining, burden-free under cut-off).
  Not counted: the brine loop's glycol make-up (small, unknown; TODO), infrastructure.
- Links in the Atlas build: electricity to the grid entry; heat rejected to
  `utility-cooling-tower`; ammonia to its market; oil to `lube-oil`; ammonia to air by its
  elementary flow. **Consumers:** the shared entry `brine-minus-15c` (library ADR 0049) links heat
  to chilled water or brine at -15 up to 1 degC here; its proxy follows this dataset.

## D-007 Hazards (2026-12-12)

- **Ammonia** (ASHRAE 34 class B2L, toxic, mildly flammable; ASSUMED from common knowledge, not
  read here): the charge stays in the machinery room (the brine loop goes to the consumers),
  with ammonia detection, alarm, emergency ventilation and relief to a safe location; design to
  EN 378 / ASHRAE 15 type requirements at basic engineering.
- Pressures: 1.9 bar(a) evaporating (above atmospheric), 5.2 bar(a) intermediate, 14.3 bar(a)
  condensing; high-pressure cut-out and relief on the condenser, receiver and intercooler.
- Brine: ethylene glycol is harmful if swallowed; the loop needs an inhibitor and a closed
  expansion tank; a low brine temperature or flow cut-out protects the evaporator.
- Not screened: oil handling and oil return from the low stage.

## D-008 Scope (2026-12-12)

Concept stage only: no P&ID, layout, datasheets, HAZOP or control design. The `layout-plot-plan`
concept gate fails as for other concept entries.

## Core limits hit (each a candidate core issue)

- **L-1: no refrigeration-cycle or compressor model**; the states, the compressors' power, the
  intercooler's split and the condenser duty come from scripts/balance.py.
- **L-2: no benchmarked property package for ammonia or the glycol brine** here; CoolProp values
  in the script, `property_method` a placeholder.
- **L-3: the product is cold, an energy stream in the direction "cold out"**, as
  `utility-chiller`.
- **L-4: a closed loop with a ppb-level purge** (5e-7 of the circulation): the tear's flow is a
  design value, core iterates the composition.
- **L-5: ammonia to air is uncharacterised in core's packaged ipcc2021 method** (no GWP):
  `cheme.lca-elementary-uncharacterised`.
- **L-6: one full-load case; one carrier per product terminal**: the levels are separate
  processes, not design cases (library ADR 0049).

## Open inputs

- A vendor rating of a two-stage ammonia brine plant of about 1 MW at -15/-10 and 30/35 degC
  (power per stage, volume ratios, charge).
- The brine network's head and inventory (D-004), the glycol make-up, the leakage record.

## Agent check (2026-12-25, issue #1786)

Concept remains unreviewed. Independently evaluated CoolProp saturated states and
constant-entropy discharge enthalpies, dividing ideal work by D-003 efficiency.

For the open flash balance, divide evaporator duty by suction vapour minus intermediate
liquid enthalpy for low flow. Divide evaporator duty plus booster power by intermediate
vapour minus condenser liquid enthalpy for high flow (eliminating the internal liquid stream).

At -20 and 37 degC the pressures are 190.03 and 1429.19 kPa with
521.14 kPa intermediate. Flows are 3040.70 and 3881.95 kg/h, COP 2.863.
No correction at the near-rating stage ratio of 2.74.

Charge, life, assembly, leakage and recovery fit SRC-3 Table 2 industrial refrigeration
ranges (HFC defaults used by analogy, ASSUMED for ammonia). Annual replacement
200 × (0.07 + (0.01 + 0.15)/20) = 15.6 kg/a gives 1.95 g/MWh over 8000 h/a.
At 20 kg oil per screw and half replaced annually (ASSUMED, no vendor data),
two compressors give 2.5 g/MWh. Both inventories agree.
