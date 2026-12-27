# Design decisions

utility-brine-minus-30: ethylene glycol brine at -30 degC from a water-cooled two-stage ammonia
plant, a library utility and the coldest of the three refrigeration levels below
`utility-chiller`'s 6 degC (library ADR 0049; the others are `utility-ice-water` and
`utility-brine-minus-15`). A concept-stage Tier 2 entry built on `utility-chiller`'s method and
the same structure as `utility-brine-minus-15`. Every number here is a concept estimate. Values
are sourced (SRC-n) or marked ASSUMED.

## Source register

| id | source | what is taken |
|---|---|---|
| SRC-2 | US DOE FEMP, *Minimum Efficiency Requirements Tables for Heating and Cooling Product Categories*, document dated 30 December 2022 (https://www.energy.gov/femp/articles/minimum-efficiency-requirements-tables-heating-and-cooling-product-categories, read 2026-12-03 for utility-chiller) | water-chilling packages, water-cooled, electrically operated positive displacement, >= 150 t and < 300 t: ASHRAE 90.1 Path A "<=0.628 FL" kW/t (D-003); the table is not limited to a refrigerant |
| SRC-3 | WRI/WBCSD *GHG Protocol HFC Tool*, Version 1.0 (January 2005), Table 2 "Default Assumptions from IPCC Good Practice Guidelines" (values from the IPCC Good Practice Guidance 2000) (https://ghgprotocol.org/sites/default/files/hfc-cfc_1.pdf, read 2026-12-12) | industrial refrigeration including food processing and cold storage: lifetime 10-20 years, charge 10-10 000 kg, assembly 0.5-3 % and annual leakage 7-25 % of the initial charge per year, recycling efficiency 80-90 % of the remainder (D-005) |
| SRC-5 | Ammonia equation of state of Gao et al. (J. Phys. Chem. Ref. Data, CoolProp bibliography key Gao-JPCRD-2020), evaluated with CoolProp 8.0.0 (Bell et al. 2014) | saturation pressures and enthalpies of both stages and the intercooler (scripts/balance.py) |
| SRC-6 | CoolProp 8.0.0's incompressible-fluid model `INCOMP::MEG` (aqueous ethylene glycol by mass fraction) | the brine's heat capacity and density at -27.5 degC and its freezing point (D-004) |
| SRC-7 | AHRI Standard 550/590 standard rating conditions (as commonly stated: 44 degF leaving chilled water; 95 degF leaving condenser water) | the conditions SRC-2 rates at (D-003); the standard itself was not read here |

## D-001 Technology and boundary (2026-12-12)

**Chosen: as `utility-brine-minus-15` D-001: a water-cooled two-stage ammonia (R-717) plant with
two oil-injected open screw compressors (low stage or booster K-101, high stage K-102), an open
flash intercooler (D-102), a flooded shell-and-tube evaporator with a surge drum (E-101), a
shell-and-tube condenser on cooling water (E-102) with a high-pressure receiver (D-101), and a
secondary brine loop of ethylene glycol in water.**

- The product is cold: heat taken from the consumers' brine, delivered at -30 degC and returned
  at -25 degC, in kWh (`product:cold`, registry `chilled-water`, carrier cold at -30 degC, level
  BR-30). It serves duties from -30 up to -15 degC (library ADR 0049).
- **Two stages**: one stage would work across a pressure ratio of 15.4 (93 to 1429 kPa); two
  stages with an open flash intercooler split it into two of 3.92. Rejected as for
  `utility-brine-minus-15`: a single-stage economised screw, a CO2/NH3 cascade (at -30 degC a
  common alternative that keeps ammonia out of the low-temperature side; another refrigerant and
  circuit, a variant if a study needs it).
- **Brine of 55 wt% ethylene glycol** (D-004), a secondary loop for the reasons of
  `utility-brine-minus-15` D-001.
- Condenser on cooling water (`product:heat-rejected`, `utility-cooling-tower`'s 25/35 degC) with
  the oil coolers' heat. Boundary: the plant with its brine pump (P-201); infrastructure excluded,
  refrigerant losses counted.

## D-002 Capacity, levels and operation (2026-12-12)

- **1000 kW of cold**, ASSUMED, as the other levels.
- Brine -30 degC supply (the level, ADR 0049) and -25 degC return (5 K range, ASSUMED). Why
  -30 degC: the coldest duty the library's plants state (methylchlorosilanes-1's brine at -30
  degC); the four at -20 to -30 degC link here.
- Cooling water 25/35 degC. Full load, 8000 h/a (ASSUMED).

## D-003 Cycle and compressor efficiency (2026-12-12)

- Evaporating at -35 degC (5 K below the -30 degC leaving brine, ASSUMED), condensing at 37 degC
  (ASSUMED as `utility-chiller`); intermediate saturation at the geometric mean of the pressures,
  364.7 kPa, -4.3 degC (ASSUMED). The cycle and its assumptions are those of
  `utility-brine-minus-15` D-003 (open flash intercooler, saturated states, isenthalpic valves).
  Low-stage flow 2994.38 kg/h, high-stage 4125.81 kg/h.
- **Pressure correction (2026-12-25, ASSUMED).** SRC-2 gives 0.628 kW/ton at AHRI conditions,
  equivalent to overall efficiency 0.7449 on the rating cycle. Assume a fixed screw port matched
  to that ratio b = 2.806. For an ideal gas with effective exponent k = 1.30 (ASSUMED),
  a = (k-1)/k, matched isentropic work in suction pV units is W(r) = (r^a-1)/a.
  Opening early at volume fraction b^(-1/k) adds discharge work against the pressure
  difference, giving W(b) + (r-b)b^(-1/k). Scale rating efficiency by matched over
  fixed-port work at r = 3.919, holding other losses proportional. This gives **0.7169**
  on both stages. Only the penalty uses ideal gas properties. Real port settings and oil
  cooling need a vendor map. ASSUMED sensitivity 0.69 to 0.74 (roughly double to near-zero
  penalty) gives COP 1.873 to 2.024 on repeating the intercooler balance.
- Low stage 211.553 kW, high stage 314.374 kW, total 525.927 kW for 1027.739 kW evaporator
  duty, **COP 1.954**, 59 % of Carnot (3.31).
- Discharge 85.6 degC (low) and 124.1 degC (high stage) on the isentropic-efficiency path; oil
  injection takes much of it to the oil coolers. Condenser and oil-cooler duty 1553.67 kW.

## D-004 Brine and its pump (2026-12-12)

- 55 wt% ethylene glycol (ASSUMED): SRC-6 gives its freezing point as -43.2 degC, below the
  -35 degC evaporating temperature; heat capacity 2.909 kJ/(kg K), density 1091.7 kg/m3 at
  -27.5 degC. Its viscosity at -30 degC is several times that of the -15 degC brine; the pump
  head is kept at 300 kPa (ASSUMED as the other levels), which may understate it.
- 254.4 t/h (233.0 m3/h) over the 5 K range, pump-and-motor efficiency 0.70 (ASSUMED): 27.74 kW,
  counted as heat in the brine (E2 into E101).

## D-005 Refrigerant charge and losses (2026-12-12)

As `utility-brine-minus-15` D-005 (SRC-3's industrial-refrigeration ranges): 200 kg charge
(0.20 kg/kW), 20 a, 1 % installation loss, 7 %/a leakage, 85 % recovered at end of life, each
ASSUMED inside SRC-3's range. Annual loss 15.6 kg/a, **1.95 g per 1000 kWh of cold**, replaced by
make-up (`feed:NH3`) and emitted to air as ammonia (`emission:NH3`). The low side runs below
atmospheric pressure (D-007), so air leaks in rather than ammonia out there; the leakage rate is
not changed for it (ASSUMED).

## D-006 Flowsheet, what core solves, LCI (2026-12-12)

- The flowsheet of `utility-brine-minus-15` D-006 with this level's values: vapour fraction of the
  intercooler's content 0.5795 by mass, tear S3 7120.2 kg/h, leak split 4.73e-7.
- Energy streams: E1 low-stage power, E5 high-stage power, E2 pump power into E101, E3 the cold
  delivered (the functional unit), E4 condenser heat to cooling water.
- `cheme assess lca --write` derives `lca/dataset.yaml` (id
  `ammonia-brine-chiller-brine-at-minus-30c`, per 1 h = 1000 kWh of cold). Per 1000 kWh of
  cold: electricity 553.67 kWh, heat to cooling water 1553.67 kWh, ammonia make-up and ammonia
  to air 1.95 g, compressor oil 2.5 g (`lube-oil`, as `utility-brine-minus-15`). Not counted: the
  glycol make-up (TODO), infrastructure.
- Links in the Atlas build as `utility-brine-minus-15`. **Consumers:** the shared entry
  `brine-minus-30c` (library ADR 0049) links heat to brine or refrigerant at -30 up to -15 degC
  here; its proxy follows this dataset. A duty colder than -30 degC stays a gap.

## D-007 Hazards (2026-12-12)

- **Ammonia** as `utility-brine-minus-15` D-007 (B2L, toxic; detection, ventilation, relief,
  charge kept in the machinery room).
- **Below atmospheric pressure**: 0.93 bar(a) evaporating. Air and moisture enter at leaks on the
  low side, raise the condensing pressure and dilute the ammonia; the plant needs an automatic
  non-condensable purger on the high side and water removal from the charge (ASSUMED, common
  practice, not read here).
- Pressures elsewhere: 3.6 bar(a) intermediate, 14.3 bar(a) condensing; high-pressure cut-out
  and relief on the condenser, receiver and intercooler.
- Brine at -30 degC: cold burns at the consumers' piping; low-temperature carbon steel or
  stainless at the evaporator and headers (basic engineering).

## D-008 Scope (2026-12-12)

Concept stage only: no P&ID, layout, datasheets, HAZOP or control design. The `layout-plot-plan`
concept gate fails as for other concept entries.

## Core limits hit (each a candidate core issue)

The limits of `utility-brine-minus-15` (L-1 no refrigeration-cycle model, L-2 no property
package for ammonia or the brine here, L-3 the product as an energy stream "cold out", L-4 the
ppb-level purge with a design-value tear, L-5 ammonia to air uncharacterised in ipcc2021, L-6 one
full-load case and one carrier per product terminal).

## Open inputs

- A vendor rating of a two-stage ammonia plant of about 1 MW at -30/-25 and 30/35 degC (power
  per stage at this ratio, volume ratios, charge); the brine network's head at -30 degC; the
  glycol make-up and the leakage record.

## Agent check (2026-12-25, issue #1786)

Concept remains unreviewed. Independently evaluated CoolProp saturated states and
constant-entropy discharge enthalpies, dividing ideal work by D-003 efficiency.

For the open flash balance, divide evaporator duty by suction vapour minus intermediate
liquid enthalpy for low flow. Divide evaporator duty plus booster power by intermediate
vapour minus condenser liquid enthalpy for high flow (eliminating the internal liquid stream).

At -35 and 37 degC the pressures are 93.04 and 1429.19 kPa with
364.66 kPa intermediate. With D-003 corrected, flows are 2994.38 and 4125.81 kg/h,
COP 1.954. Rejection closes at 1000 + 553.666 = 1553.666 kW.

Charge, life, assembly, leakage and recovery fit SRC-3 Table 2 industrial refrigeration
ranges (HFC defaults used by analogy, ASSUMED for ammonia). Annual replacement
200 × (0.07 + (0.01 + 0.15)/20) = 15.6 kg/a gives 1.95 g/MWh over 8000 h/a.
At 20 kg oil per screw and half replaced annually (ASSUMED, no vendor data),
two compressors give 2.5 g/MWh. Both inventories agree.

### Strict LCI build (#1786)

Electricity per kWh delivered rises from 531.954 Wh to 553.666 Wh including the pump.
Adding 1 % of rejected heat for cooling water gives 0.56920 kWh in the proxy.

- Proxy with Atlas alternative — benzyl-chloroformate-1, ethylene-dichloride-1,
  mdi-1, methanesulfonyl-chloride-1, methylchlorosilanes-1 and tdi-1.
- Proxy only — benzyl-chloride-1, phosgene-1, thionyl-chloride-1 and titanium-dioxide-1.

All ten consumer inventories passed the LCA freshness check. The change enters at linking.
