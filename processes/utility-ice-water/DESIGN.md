# Design decisions

utility-ice-water: ice water at 1 degC from a water-cooled single-stage ammonia chiller, a library
utility and the first of the three refrigeration levels below `utility-chiller`'s 6 degC (library
ADR 0049; the others are `utility-brine-minus-15` and `utility-brine-minus-30`). A concept-stage
Tier 2 entry built on `utility-chiller`'s method. Every number here is a concept estimate.
Values are sourced (SRC-n) or marked ASSUMED.

## Source register

| id | source | what is taken |
|---|---|---|
| SRC-1 | US DOE FEMP, *Purchasing Energy-Efficient Water-Cooled Electric Chillers*, acquisition guidance updated October 2024, Tables 3.1 and 3.2 (https://www.energy.gov/eere/femp/purchasing-energy-efficient-water-cooled-electric-chillers, read 2026-12-03 for utility-chiller) | context only: the full-load range of water-cooled positive-displacement chillers of 150 to 299 tons at AHRI conditions (0.611 to 0.680 kW/ton); not comparable at 1 degC (D-003) |
| SRC-2 | US DOE FEMP, *Minimum Efficiency Requirements Tables for Heating and Cooling Product Categories*, document dated 30 December 2022 (https://www.energy.gov/femp/articles/minimum-efficiency-requirements-tables-heating-and-cooling-product-categories, read 2026-12-03 for utility-chiller) | water-chilling packages, water-cooled, electrically operated positive displacement, >= 150 t and < 300 t: ASHRAE 90.1 Path A "<=0.628 FL" kW/t (D-003); the table is not limited to a refrigerant |
| SRC-3 | WRI/WBCSD *GHG Protocol HFC Tool*, Version 1.0 (January 2005), Table 2 "Default Assumptions from IPCC Good Practice Guidelines" (values from the IPCC Good Practice Guidance 2000) (https://ghgprotocol.org/sites/default/files/hfc-cfc_1.pdf, read 2026-12-12) | chillers: lifetime 10-30 years, charge 10-2000 kg, assembly 0.2-1 % and annual leakage 2-15 % of the initial charge per year, recycling efficiency 80-95 % of the remainder (D-005) |
| SRC-5 | Ammonia equation of state of Gao et al. (J. Phys. Chem. Ref. Data, CoolProp bibliography key Gao-JPCRD-2020), evaluated with CoolProp 8.0.0 (Bell et al. 2014) | saturation pressures and enthalpies of the cycle (scripts/balance.py) |
| SRC-6 | IAPWS-95 (Wagner and Pruss 2002), evaluated with CoolProp 8.0.0 | liquid water heat capacity and density at 3.5 degC for the ice-water flow (D-004) |
| SRC-7 | AHRI Standard 550/590 standard rating conditions (as commonly stated: 44 degF leaving chilled water; 85 degF entering, 95 degF leaving condenser water) | the conditions SRC-2 rates at (D-003); the standard itself was not read here |

## D-001 Technology and boundary (2026-12-12)

**Chosen: a water-cooled single-stage ammonia (R-717) chiller with an oil-injected open-drive
screw compressor, a flooded plate evaporator with a surge drum and a shell-and-tube condenser.**

- The product is cold: heat taken from the consumers' ice water, delivered at 1 degC and returned
  at 6 degC, in kWh (`product:cold`, registry `chilled-water`, carrier cold at 1 degC, level ICW).
  It serves duties from 1 up to 6 degC (library ADR 0049).
- **Ammonia**, not R-134a as `utility-chiller`: the industrial refrigerant for process cooling
  near and below 0 degC, with good efficiency at low evaporating temperatures and no direct
  global-warming effect (GWP 0; its losses still count, as ammonia to air, D-005). Its toxicity
  and flammability set the hazards (D-007). `utility-chiller`'s D-001 already placed ammonia at
  the levels below 6 degC. The same refrigerant in all three levels keeps the three comparable.
- **Plate evaporator**, ASSUMED: ice water at 1 degC must not freeze on the tubes; a plate
  exchanger with a small approach (D-003) is the usual form for ice water close to 0 degC.
- **Condenser on cooling water** (`product:heat-rejected`, registry `cooling-water`,
  `utility-cooling-tower`'s 25/35 degC), as `utility-chiller`. The oil cooler's heat is taken in
  the condenser duty (the compressor's input all ends in the cooling water).
- Boundary: the chiller with its ice-water circulation pump (P-201); the consumers' exchangers
  and the cooling water's own pumps and fans are outside (the latter are in
  `utility-cooling-tower`'s dataset). Infrastructure is excluded as for every library dataset;
  its refrigerant losses are not (D-005).
- Rejected: an ice bank or falling-film chiller (thermal storage, another duty profile); an
  ice-water level from `utility-chiller` itself (R-134a at -2 degC would be a second design case
  of that plant, and core carries one carrier per product terminal for every case, ADR 0049).

## D-002 Capacity, levels and operation (2026-12-12)

- **1000 kW of cold**, ASSUMED, as `utility-chiller`: one hour of operation is the 1000 kWh basis
  of the dataset.
- Ice water 1 degC supply (the level, ADR 0049) and 6 degC return (5 K range, ASSUMED). Cooling
  water 25 degC supply, 35 degC return.
- Full load, 8000 h/a (ASSUMED). Part load is not modelled (L-6).

## D-003 Cycle and compressor efficiency (2026-12-12)

- Evaporating at -2 degC (3 K below the 1 degC leaving ice water, ASSUMED for a plate evaporator
  near freezing), condensing at 37 degC (2 K above the 35 degC leaving cooling water, ASSUMED, as
  `utility-chiller`); saturated vapour at suction, saturated liquid from the condenser,
  isenthalpic expansion (no superheat, no subcooling, no line losses, ASSUMED).
- **Efficiency.** SRC-2 gives the ASHRAE 90.1 Path A full-load minimum of a water-cooled
  positive-displacement chiller of 150 to 300 tons: 0.628 kW/ton, COP 5.600, at AHRI conditions
  (SRC-7). On the ammonia cycle at 4.67/37 degC (the same 2 K approaches as `utility-chiller`'s
  rating point) this is an overall compressor efficiency (isentropic work over electric input) of
  **0.7449**. The same efficiency at -2/37 degC gives **COP 4.414**: 231.28 kW for the 1020.79 kW
  evaporator duty (scripts/balance.py), 63 % of the Carnot COP (6.95).
- **Caveat: the pressure ratio.** The design works across 3.59 (398 to 1429 kPa), the rating cycle
  across 2.81. A screw compressor's efficiency falls when it works away from its built-in volume
  ratio, so the same efficiency leans optimistic (ASSUMED; no open efficiency map of ammonia
  screws was found, benchmarks/utilities.yaml). A machine chosen for the duty has a volume ratio
  near it.
- Discharge at 113.8 degC on the isentropic-efficiency path; in a real oil-injected screw the oil
  takes much of the heat and leaves it at the oil cooler, which is cooled by the same cooling
  water. Condenser and oil-cooler duty together = evaporator duty + compressor input = 1252.07 kW.

## D-004 Ice-water pump (2026-12-12)

174.7 t/h of ice water (the evaporator duty over 5 K at 4.208 kJ/(kg K), SRC-6) against 300 kPa
(evaporator, headers and the consumers' exchangers, ASSUMED as `utility-chiller`) at a
pump-and-motor efficiency of 0.70 (ASSUMED): 20.79 kW, counted as heat in the ice water, which
the evaporator removes (energy stream E2 into E101).

## D-005 Refrigerant charge and losses (2026-12-12)

SRC-3's chiller defaults give ranges. Chosen, each ASSUMED inside them:

| | value | SRC-3 range (chillers) | where it lands |
|---|---|---|---|
| charge | 100 kg (0.10 kg/kW) | 10-2000 kg | inside; a low-charge packaged ammonia chiller with a plate evaporator holds less than a flooded shell-and-tube one; TODO from a vendor rating |
| lifetime | 20 a | 10-30 a | middle |
| installation (assembly) loss | 0.5 % of the charge, once | 0.2-1 % | inside |
| annual leakage | 5 % of the charge per year | 2-15 % | lower half: a factory-built package |
| end-of-life recovery | 90 % of the charge | 80-95 % | inside |

Annual loss = 100 x (0.05 + 0.005/20 + 0.10/20) = 5.525 kg/a, **0.6906 g per 1000 kWh of cold**
at 8000 h/a, replaced by make-up (feed S7, `feed:NH3`) and emitted to air as ammonia
(`emission:NH3`). Ammonia has no direct global-warming potential; in the Atlas it counts in the
categories that characterise ammonia to air (acidification, eutrophication, particulate
formation), in the plant's own IPCC-only assessment it is reported uncharacterised (L-5).

## D-006 Flowsheet, what core solves, LCI (2026-12-12)

- One block RC with six steps, as `utility-chiller`: K101 compressor, E102 condenser, M101
  receiver (make-up), SP101 the lumped losses, V101 expansion valve, E101 evaporator. The circuit
  is torn at the suction gas S1 (3390.3 kg/h, scripts/balance.py); core propagates every other
  refrigerant flow (L-4).
- Energy streams: E1 compressor power, E2 pump power into E101, E3 the cold delivered (the
  functional unit), E4 condenser heat to cooling water.
- `cheme assess lca --write` derives `lca/dataset.yaml` (id `ammonia-chiller-ice-water-1c`, per
  1 h of operation = 1000 kWh of cold). Per 1000 kWh of cold: electricity 252.07 kWh (compressor
  231.28, pump 20.79), heat to cooling water 1252.07 kWh, ammonia make-up 0.69 g and ammonia to
  air 0.69 g, compressor oil 1.25 g (consumable `lube-oil`: about 20 kg of oil in the compressor
  and its separator, half replaced a year, all ASSUMED as `utility-chiller`; used oil to
  re-refining, burden-free under cut-off).
- Links in the Atlas build: electricity to the shared grid entry; heat rejected to
  `utility-cooling-tower`; the ammonia make-up to the ammonia market (registry `ammonia`); the
  oil to the shared `lube-oil`; ammonia to air by its elementary flow. **Consumers:** the shared
  entry `chilled-water-1c` (library ADR 0049) links heat to chilled water at 1 up to 6 degC
  here; its background proxy follows this dataset (tests/test_utilities.py).

## D-007 Hazards (2026-12-12)

- **Ammonia** is toxic and mildly flammable (ASHRAE 34 safety class B2L; ASSUMED from common
  knowledge, not read here), lighter than air, with a pungent smell at concentrations far below
  harmful ones. The machinery room needs ammonia detection with alarm and emergency ventilation,
  the relief valves discharge to a safe location, and the charge is kept small (D-005). Design to
  EN 378 / ASHRAE 15 type requirements at basic engineering.
- High pressure: about 14.3 bar(a) at 37 degC condensing, rising with a cooling-water failure;
  high-pressure cut-out and relief on the condenser and receiver.
- Freezing: the ammonia side is at -2 degC, the water at 1 degC; a low ice-water temperature or
  flow cut-out protects the plate evaporator against freezing.
- Not screened: oil handling (small quantity), ammonia in the oil drained at service.

## D-008 Scope (2026-12-12)

Concept stage only: no P&ID, layout, datasheets, HAZOP or control design (the scaffolded lists
are kept empty except the equipment list). The `layout-plot-plan` concept gate fails as for other
concept entries.

## Core limits hit (each a candidate core issue)

- **L-1: no refrigeration-cycle or compressor model**: the cycle's states, the compressor power
  and the condenser duty come from scripts/balance.py (balance-output contract); core balances
  the refrigerant's mass only.
- **L-2: no benchmarked property package for ammonia in the refrigeration range** used here: the
  states are CoolProp values in the script; `property_method` is a placeholder.
- **L-3: a refrigerator's product is cold, an energy stream in the direction "cold out"**, as for
  `utility-chiller`.
- **L-4: a closed loop with a ppb-level purge**: the losses are 2e-7 of the circulation, so the
  tear's flow is a design value from the script and core iterates the composition only.
- **L-5: ammonia to air is uncharacterised in core's packaged ipcc2021 method** (it has no GWP):
  `cheme assess lca` warns `cheme.lca-elementary-uncharacterised`; correct for a climate-only
  method, and the Atlas build characterises it in the other categories.
- **L-6: one full-load case**, no part-load operation. One carrier per product terminal: the
  levels are separate processes, not design cases (library ADR 0049).

## Open inputs

- Confirm the built-in volume ratio (D-003). If the screw is matched to the rating pressure
  ratio of 2.81, the undercompression formula used for utility-brine-minus-30 would lower
  compressor efficiency by about 2 % at the design pressure ratio of 3.59.
- A vendor rating of a 1 MW water-cooled ammonia screw chiller at 6/1 and 30/35 degC (COP,
  volume ratio, charge).
- The site's ice-water network head (D-004) and leakage record (D-005).

## Agent check (2026-12-25, issue #1786)

Concept remains unreviewed. Independently evaluated CoolProp saturated states and
constant-entropy discharge enthalpies, dividing ideal work by D-003 efficiency.

At -2 and 37 degC, saturation pressures are 398.07 and 1429.19 kPa.
Single stage, no intercooler. Dividing 1020.792 kW by suction vapour minus condenser
liquid enthalpy gives 3390.35 kg/h and COP 4.414. No cycle correction.

ADR 0049 explains cyanocobalamin-1 product:CHW. The 2 degC duty fits this utility,
but only the chilled-water factor identifies it. There is no registry slug in process.yaml
or erroneous local mapping. Keep the 1 degC proxy. An Atlas alternative would require
registry identification of the duty.

Charge, life, assembly, leakage and recovery fit SRC-3 Table 2 chiller
ranges (HFC defaults used by analogy, ASSUMED for ammonia). Annual replacement
100 × (0.05 + (0.005 + 0.10)/20) = 5.525 kg/a gives 0.691 g/MWh over 8000 h/a.
At 20 kg oil per screw and half replaced annually (ASSUMED, no vendor data),
one compressor gives 1.25 g/MWh. Both inventories agree.
