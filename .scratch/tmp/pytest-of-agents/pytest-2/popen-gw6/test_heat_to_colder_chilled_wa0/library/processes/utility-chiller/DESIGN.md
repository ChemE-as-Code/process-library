# Design decisions

utility-chiller: chilled water at 6 degC from a water-cooled R-134a vapour-compression chiller, a
library utility (process-library#45), upgraded from a Tier 1 manifest-only entry (a hand-written
dataset with a Carnot-fraction COP and no refrigerant losses) to a concept-stage Tier 2 entry.
Every number here is a concept estimate. Values are sourced (SRC-n) or marked ASSUMED.

## Source register

| id | source | what is taken |
|---|---|---|
| SRC-1 | US DOE FEMP, *Purchasing Energy-Efficient Water-Cooled Electric Chillers*, acquisition guidance updated October 2024, Tables 3.1 and 3.2 (https://www.energy.gov/eere/femp/purchasing-energy-efficient-water-cooled-electric-chillers, read 2026-12-03) | the benchmark only: water-cooled positive displacement, 150 to 299 tons, full load 0.611 kW/ton (Table 3.1, full-load optimized) and 0.680 kW/ton (Table 3.2, part-load optimized); "measured in accordance with ... AHRI 550/590 test procedures" |
| SRC-2 | US DOE FEMP, *Minimum Efficiency Requirements Tables for Heating and Cooling Product Categories*, document dated 30 December 2022 (https://www.energy.gov/femp/articles/minimum-efficiency-requirements-tables-heating-and-cooling-product-categories, read 2026-12-03) | water-chilling packages, water-cooled, electrically operated positive displacement, >= 150 t and < 300 t: Path A "<=0.628 FL", Path B "<=0.68 FL" kW/t (D-003) |
| SRC-3 | WRI/WBCSD *GHG Protocol HFC Tool*, Version 1.0 (January 2005), Table 2 "Default Assumptions from IPCC Good Practice Guidelines" (values from the IPCC Good Practice Guidance 2000) (https://ghgprotocol.org/sites/default/files/hfc-cfc_1.pdf, read 2026-12-03) | chillers: lifetime 10-30 years, charge 10-2000 kg, assembly 0.2-1 % and annual leakage 2-15 % of the initial charge per year, recycling efficiency 80-95 % of the remainder (D-005) |
| SRC-4 | IPCC AR6 WG1 Chapter 7 (Forster et al. 2021), Table 7.SM.7 | HFC-134a GWP100 = 1530 (for the reader; the build characterises with its background method, D-008) |
| SRC-5 | R-134a equation of state, Tillner-Roth and Baehr (1994), J. Phys. Chem. Ref. Data 23:657, evaluated with CoolProp 8.0.0 (Bell et al. 2014) | saturation pressures and enthalpies of the cycle (scripts/balance.py) |
| SRC-6 | IAPWS-95 (Wagner and Pruss 2002) | liquid water heat capacity and density near 9 degC for the chilled-water flow (D-004) |
| SRC-7 | AHRI Standard 550/590 standard rating conditions (as commonly stated: 44 degF leaving chilled water; 85 degF entering, 95 degF leaving condenser water) | the conditions SRC-1 and SRC-2 rate at (D-003); the standard itself was not read here |

The Tier 1 dataset's sources (IAPWS-95 and humid-air properties with CoolProp, IUPAC 2021) are
kept where used; its ASSUMED Carnot fraction (0.5) and evaporating/condensing temperatures
(2/40 degC) are replaced by D-003.

## D-001 Technology and boundary (2026-12-03)

**Chosen: a water-cooled single-stage vapour-compression chiller with a semi-hermetic screw
compressor, a flooded evaporator and a shell-and-tube condenser, R-134a.**

- The product is cold: heat taken from the consumers' chilled water, delivered at 6 degC and
  returned at 12 degC, in kWh, as the Tier 1 dataset (`product:cold`, registry `chilled-water`).
- **Condenser on cooling water** (not air-cooled), as the Tier 1 dataset: the condenser heat goes
  to the site's cooling-water system (`product:heat-rejected`, registry `cooling-water`), which
  links `utility-cooling-tower`'s product, as today. A water-cooled chiller condenses about 10 K
  lower than an air-cooled one at 25-30 degC ambient and so uses less electricity, and chemical
  sites have cooling water; an air-cooled variant (electricity only, fans) would be a second level
  or a second dataset.
- Boundary: the chiller with its chilled-water circulation pump (P-201), which the Tier 1 dataset
  left out; the consumers' exchangers and the cooling water's own pumps and fans are outside (the
  latter are in `utility-cooling-tower`'s dataset). Infrastructure (the chiller and its initial
  charge as equipment) is excluded as for every library dataset; its refrigerant losses are not
  (D-005).
- Rejected: absorption chillers (LiBr-water, steam- or hot-water-driven; another product of the
  site's heat, a second dataset if a library plant needs it); centrifugal compressors (the same
  cycle, better above about 300 tons; the size class here is screw territory); evaporative
  condensers.

**Refrigerant: R-134a.** Chosen as the generic refrigerant of the installed base of water-cooled
screw and centrifugal chillers, and because its loss can be characterised: ecoinvent's elementary
flows (3.9, as shipped with bw2io) have HFC-134a to air, and IPCC AR6 gives its GWP100 (SRC-4).
Rejected for this dataset, recorded as variants:
- **R-1234ze(E)** (an HFO, a short-lived gas with a very low GWP): the low-GWP choice
  for new European chillers under the F-gas phase-down, but ecoinvent 3.9's elementary flows have
  no entry for it (searched), so its loss would be an uncharacterised gap. A second dataset (`chiller-...-r1234ze`) when the F-gas
  question matters for a study.
- **Ammonia** (R-717): the industrial choice for large and low-temperature refrigeration, GWP 0,
  but toxic and flammable (B2L): machinery room, detection and emergency ventilation; it belongs
  to a refrigeration level below 0 degC rather than to 6 degC chilled water.
- R-513A and R-410A: blends for retrofits and small scroll units; not needed for this level.

The choice is ASSUMED representative; the leakage term is small next to the electricity at any of
these refrigerants (D-008), and a low-GWP refrigerant mainly removes the leakage term.

## D-002 Capacity, levels and operation (2026-12-03)

- **1000 kW of cold** (284.3 tons of refrigeration; 1 ton = 3.516853 kW), ASSUMED: a single
  mid-size chiller, and one hour of its operation is exactly the 1000 kWh basis of the Tier 1
  dataset, so `lca/dataset.yaml` (per hour) holds the same reference amount (D-008).
- Chilled water 6 degC supply (the Tier 1 dataset's level, its operating range) and 12 degC return
  (6 K range, ASSUMED); cooling water 25 degC supply and 35 degC return (`utility-cooling-tower`).
- Full load, 8000 h/a (ASSUMED). Part load is not modelled (L-6): a chiller's seasonal efficiency
  (IPLV) is better than its full-load efficiency, so full load is conservative for the
  electricity.

## D-003 Cycle and compressor efficiency (2026-12-03)

- Evaporating at 4 degC (2 K below the 6 degC leaving chilled water, a flooded evaporator,
  ASSUMED), condensing at 37 degC (2 K above the 35 degC leaving cooling water, ASSUMED);
  saturated vapour at suction, saturated liquid leaving the condenser, isenthalpic expansion
  (ASSUMED: no superheat, no subcooling, no line losses).
- **Efficiency from an open source at its rating conditions, carried to the design temperatures.**
  SRC-2 gives the ASHRAE 90.1 Path A full-load minimum of a water-cooled positive-displacement
  chiller of 150 to 300 tons: 0.628 kW/ton, COP 5.600, at AHRI 550/590 conditions (SRC-7: 44 degF =
  6.67 degC leaving chilled water, 95 degF = 35 degC leaving condenser water). On the R-134a cycle
  at 4.67/37 degC (the same approaches) this is an overall compressor efficiency (isentropic work
  over electric input) of 0.7764. The same efficiency at 4/37 degC gives **COP 5.457**: 186.42 kW
  for the 1017.35 kW evaporator duty (scripts/balance.py). The design point is only 0.67 K colder
  than the rating point on the chilled-water side and the same on the condenser side.
- Why Path A's minimum, not SRC-1's 0.611 kW/ton: SRC-1 is the federal purchasing level (the
  "25th percentile of most efficient products"); the code minimum is a fair generic new chiller
  and keeps SRC-1 as a partly independent benchmark (benchmarks/utilities.yaml).
- The Tier 1 dataset's COP (0.5 of Carnot between 2 and 40 degC) was 3.62; the sourced COP is 51 %
  higher (Carnot between 4 and 37 degC is 8.40, the design reaches 65 % of it).
- The compressor is semi-hermetic with its motor cooled by the suction gas: all its electric
  input reaches the refrigerant and leaves at the condenser (casing losses neglected). Condenser
  duty = evaporator duty + compressor input = 1203.77 kW; discharge at 46.3 degC.

## D-004 Chilled-water pump (2026-12-03)

145.7 t/h of chilled water (the evaporator duty over 6 K at 4.19 kJ/(kg K), SRC-6) against
300 kPa (evaporator, headers and the consumers' exchangers, ASSUMED) at a pump-and-motor
efficiency of 0.70 (ASSUMED): 17.35 kW. Its whole input is counted as heat in the chilled water,
which the evaporator removes (energy stream E2 into E101): the evaporator duty is 1000 + 17.35
kW. The motor's own losses (a few per cent of 17 kW) go to air in reality; counting them in the
water overstates the compressor by under 0.1 %. The cooling water's pumps are in
`utility-cooling-tower`'s dataset, not here.

## D-005 Refrigerant charge and losses (2026-12-03)

SRC-3 (the IPCC good-practice defaults for chillers) gives ranges, not a value. Chosen, each
ASSUMED inside SRC-3's range:

| | value | SRC-3 range | where it lands |
|---|---|---|---|
| charge | 250 kg (0.25 kg/kW) | 10-2000 kg | inside; TODO from a vendor rating of a 1 MW screw chiller |
| lifetime | 20 a | 10-30 a | middle |
| installation (assembly) loss | 0.5 % of the charge, once | 0.2-1 % | inside |
| annual leakage | 5 % of the charge per year | 2-15 % | lower half: a factory-sealed package with leak detection (EU F-gas checks) |
| end-of-life recovery | 90 % of the charge | 80-95 % of the remainder | inside; the charge at end of life taken as full (topped up) |

Annual loss = 250 x (0.05 + 0.005/20 + 0.10/20) = 13.81 kg/a, **1.727 g/h at 8000 h/a, i.e.
1.727 g of R-134a per 1000 kWh of cold**, all of it replaced by make-up (feed S7) and emitted to
air as HFC-134a (S8). The installation and end-of-life losses are annualised over the life,
because the losses of the refrigerant may not be cut (docs/system-model.md section 4) even though
the chiller as equipment is. The recovered 90 % leaves with the equipment to reclamation
(infrastructure, cut-off). With SRC-4's GWP100 of 1530, the loss is about 2.6 kg CO2-eq per 1000
kWh of cold; at the ends of SRC-3's leakage range (2 and 15 %/a) it would be 1.2 and 7.4 kg
CO2-eq. This closes the Tier 1 dataset's known gap ("refrigerant losses are not counted").

## D-006 Flowsheet and what core solves (2026-12-03)

- One block RC with six steps: K101 compressor, E102 condenser, M101 receiver (make-up), SP101
  the lumped losses (a split), V101 expansion valve, E101 evaporator. The circuit is torn at the
  suction gas S1, whose flow (24 585.7 kg/h, scripts/balance.py) is a design value; core iterates
  its composition and propagates every other refrigerant flow (L-4).
- Specs: none needed; the make-up S7 and the leak split are from the script (D-005), and the
  circuit's mass balance closes (make-up = leak to 1e-8 kg/h).
- Energy streams: E1 compressor power, E2 pump power into E101, E3 the cold delivered (E101 to
  the product terminal `cold`, the functional unit), E4 condenser heat to cooling water.

## D-007 Hazards (2026-12-03)

- **R-134a** is non-flammable with low toxicity (ASHRAE 34 safety class A1; ASSUMED from common
  knowledge, not read here), but heavier than air: a large release into a closed plant room can
  displace oxygen. The machinery room needs refrigerant detection, alarm and mechanical
  ventilation, and the relief valves of the receiver and the shells discharge outdoors at a safe
  location (EN 378 / ASHRAE 15 type requirements; to be designed at basic engineering). In a fire,
  R-134a decomposes to hydrogen fluoride and carbonyl fluoride: no hot work on a charged circuit.
- High pressure: the condenser side runs at about 9.4 bar(a) at 37 degC and rises with a
  cooling-water failure; high-pressure cut-out and relief on the condenser and receiver.
- Chilled water at 6 degC: no freezing at 4 degC evaporating, but a low chilled-water flow or
  temperature cut-out protects the evaporator tubes against freezing.
- Not screened: compressor oil handling (small quantity, D-008).

## D-008 Preliminary gate-to-gate LCI and the link to the Tier 1 dataset (2026-12-03)

`cheme assess lca --write` derives `lca/dataset.yaml` from the flowsheet and `lca/lca.yaml`. To
keep every consumer link unchanged:
- **Same product key, unit and functional unit:** `product:cold`, kWh, functional unit 1000 kWh
  (`lca/lca.yaml`). The dataset's `basis` changed: the generated dataset is per "1 h of operation"
  (core's fixed basis), not per "1000 kWh of cold delivered" as the Tier 1 dataset; one hour of the
  1000 kW design delivers exactly 1000 kWh, so its reference amount is unchanged, and the build
  normalises per kWh either way. The registry slug `chilled-water` and the carrier (cold, 6 degC)
  are kept.
- **Same dataset id and uuid:** the flowsheet's title ("Chiller: chilled water 6C") makes the id
  `chiller-chilled-water-6c` (core derives the dataset id from the title), and `lca.yaml` keeps
  the uuid `e4c7c18b-...`; the Atlas activity code `utility-chiller:chiller-chilled-water-6c:product:cold`
  is unchanged. The Tier 1 file `lca/datasets/chiller-chilled-water-6c.yaml` is removed (the same
  product, superseded); its sources are in the register above.
- Exchange keys of the other flows change with the generated dataset: `output:heat-rejected` is
  now `product:heat-rejected` (an output to the cooling-water service, as before), the electricity
  stays `feed:electricity`; new are `feed:R134A`, `emission:R134A` and the compressor oil.

Per 1000 kWh of cold (Tier 1 -> Tier 2): electricity 276.2 -> 203.8 kWh (compressor 186.4, pump
17.3); heat to cooling water 1276.2 -> 1203.8 kWh; R-134a make-up 0 -> 1.727 g and HFC-134a to air
0 -> 1.727 g; compressor oil 1.25 g (consumable, `lube-oil`: about 20 kg of oil in the compressor
and its separator, half of it replaced a year at service, 10 kg/a over the 8000 MWh of cold a
year, all ASSUMED; used oil to re-refining, burden-free under cut-off).

Links in the Atlas build: electricity to the shared grid entry; heat rejected to
`utility-cooling-tower` (registry `cooling-water`); the R-134a make-up to the new shared entry
`1-1-1-2-tetrafluoroethane` (ecoinvent "market for refrigerant R134a", GLO, not checked against a
licensed background yet); HFC-134a to air by the new biosphere identity `R134A` of
`lci/mappings.yaml`. Left out: the closed chilled-water loop's inhibited make-up (tens of kg of
water a year, ASSUMED), infrastructure. In the plant's own assessment the inputs are gaps and the
HFC-134a is characterised by core's packaged method since core#428 (L-5): 2.64164 kg CO2-eq per
1000 kWh cold.

**Consumers.** When this entry was written no library plant linked this dataset: the shared
mappings had no treatment entry for chilled water. Library ADR 0048 (2026-12-12) added one,
`chilled-water`, with this product's carrier as its operating range (6 degC; a screening proxy
from this dataset's inputs as its background alternative). Of the 38 exchanges of 35 plants that
named `chilled-water` for an output of heat (`product:CHW`, `product:BRINE`, ...) and were gaps
for want of that entry, the six at 6 to
10 degC now link this dataset; the 32 colder ones (13 chilled waters at 0 to 5 degC, 19 brines)
stayed reported gaps with the range as their reason. Library ADR 0049 (2026-12-12) gave them
their levels: the shared entry `chilled-water` lists colder treatment entries, and a colder
exchange links the warmest level that serves it, ice water at 1 degC (`utility-ice-water`),
glycol brine at -15 degC (`utility-brine-minus-15`) or at -30 degC (`utility-brine-minus-30`).
This dataset still serves only the six at 6 degC or warmer.
chlor-alkali-1's `product:CHW` keeps its own override (mapped free, its chiller's power in its
auxiliary power).

## D-009 Scope (2026-12-03)

Concept stage only: no P&ID, layout, datasheets, HAZOP or control design (the scaffolded lists
are kept empty except the equipment list). The `layout-plot-plan` concept gate fails as for other
concept entries.

## Core limits hit (each a candidate core issue)

- **L-1: no refrigeration-cycle or compressor model.** The cycle's states, the compressor power
  and the condenser duty come from scripts/balance.py (balance-output contract); core balances
  the refrigerant's mass only.
- **L-2: no benchmarked property package for R-134a** (`cheme process methods`): the states are
  CoolProp values in the script; `property_method` is a placeholder, and core's energy balances of
  the steps are not evaluable (no enthalpies).
- **L-3: a refrigerator's product is cold, an energy stream in the direction "cold out".** Core's
  energy terminals take the duty in the direction of the stream and only a product terminal can
  be the functional unit, so the cold is an energy stream from the evaporator to the product
  terminal `cold` (utility kind refrigerant, carrier cold at 6 degC), though physically heat flows
  into the evaporator. The chilled water and the cooling water are not material streams.
- **L-4: a closed loop with a ppb-level purge.** The losses are 7e-8 of the circulation; a tear
  converged by Wegstein moves by about 6 x that per step (q bounded at -5), so the tear's flow is
  a design value from the script and core iterates the composition only. The losses are lumped
  at one split.
- **L-5 (resolved by core#428, pin cc94ad8): core's packaged ipcc2021 method and crosswalk had no
  HFC-134a**, so the emission was an uncharacterised gap in the plant's own assessment (the same
  gap as core#421, PFCs). Core#428 adds HFC-134a (GWP100 1530) with CF4 and C2F6.
- **L-6: one full-load case.** No part-load or seasonal (IPLV) operation.

## Open inputs

- A vendor rating of a 1 MW water-cooled screw chiller at 12/6 and 30/35 degC (COP, charge).
- The site's chilled-water network head (D-004) and the actual leakage record (D-005).
- An R-1234ze(E) variant once the background has its elementary flow (D-001).
