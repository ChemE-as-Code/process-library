# Water desalination by seawater reverse osmosis

[Issue #1370](https://github.com/ChemE-as-Code/process-library/issues/1370) ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · **P3**.
No process ID reserved. Calculation maturity and review **not assessed**.

## Route screen

Capacities below describe installations. Actual annual production is **OPEN**.

| Route | Installed scale and decision |
| --- | --- |
| Membrane, seawater reverse osmosis (SWRO) | Select SWRO. The [Carlsbad project sheets, opening overview and process locations](https://www.carlsbaddesal.com/files/uploads/1/0/0/4/100463770/desalination_process_fact_sheets_012916_webv4.pdf#page=1) document a 50 million US gallon/day plant and follow both product and reject from the intake through energy recovery and discharge. |
| Membrane, brackish water RO | [El Paso Water, Kay Bailey Hutchison fact sheet, Quick Facts and Plant Function](https://www.epwater.org/ep-water/uploads/kay-bailey-hutchison-fact-sheet.pdf#page=1) gives 27.5 million US gallons/day of finished water. Defer pending well salinity, blending fraction and deep-well injection duty. |
| Thermal, multi-stage flash (MSF) | [ACWA Power assets, Shuaibah IWPP row, operational water capacity](https://iar2024.acwapower.com/en/appendix/acwa-power-assets) reports 880,000 m³/day. Defer pending steam conditions and heat allocation between power and water. |
| Thermal, multiple-effect distillation (MED) | [FAPCO company profile, Fujairah F2 group configuration](https://fapco.ae/company-profile/) identifies MED units rated at 8.5 million imperial gallons/day each. Defer pending extraction steam and auxiliary power metered separately from the site's RO plant. |

[Kirk-Othmer, Water Desalination](https://doi.org/10.1002/0471238961)
(chapter edition, DOI and sections **OPEN**) and
[Ullmann, Crystallization and Precipitation, §10.6](https://doi.org/10.1002/14356007.b02_03)
are leads only. Keep freeze desalination as a non-commercial comparison
pending an operating benchmark for ice washing, compressor work and brine handling.

## Product and process boundary

Count **1 m³ of conditioned product water at the plant gate**. Set a maximum
of **ASSUMED** 500 mg/L total dissolved solids (TDS) to define a low-salinity
bulk product while allowing residual minerals. This screen makes no potable
quality claim. It stops before distribution and downstream polishing for
[demineralised-water-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/demineralised-water-1/DESIGN.md).
[Drinking water treatment](1117-drinking-water-treatment.md) addresses lake water clarification and disinfection.

Follow the [Carlsbad sheets, Drawing Water from the Pacific Ocean and Returning Salty Water to the Sea](https://www.carlsbaddesal.com/files/uploads/1/0/0/4/100463770/desalination_process_fact_sheets_012916_webv4.pdf).
Include Pacific intake via Agua Hedionda Lagoon, pretreatment including
chemical inputs, high-pressure RO with concentrate pressure recovery,
product conditioning, seawater dilution and ocean outfall. Chemical identities,
doses, filter wash losses and destinations for sludge and cleaning liquor
are **OPEN**. Exclude upstream chemical manufacture and plant construction.

## Screening balance

Use the Carlsbad intake section's approximate half conversion as volumetric
recovery. Neglect wash losses and conditioning additions for this first split.
Use **ASSUMED** 1,000 kg/m³ for every stream to convert volumes consistently
without a density model. This understates concentrate mass.

- Feed volume = 1 / 0.50 = 2 m³. Undiluted brine mass = (2 − 1) × 1,000 = 1,000 kg.
- Adopt 35,000 mg/L TDS as a generic seawater proxy from [Cost Studies, §1, theoretical minimum discussion](https://www.mdpi.com/2073-4441/16/6/910). Lagoon measurements are **OPEN**. Feed salt = 2 × 35 = 70 kg. At the product limit, exported salt = 1 × 0.5 = 0.5 kg.
- Brine carries 70 − 0.5 = 69.5 kg TDS, or 69.5 / 1,000 = 6.95% by mass (69.5 g/L). That is the minimum reject salinity under these assumptions.
- With D m³ of additional seawater at feed salinity, the ocean receives (69.5 + 35D) kg TDS in (1 + D) m³. Dilution flow, pumping duty and permitted discharge salinity are **OPEN**.
- [Cost Studies, §1, discussion of Figure 2](https://www.mdpi.com/2073-4441/16/6/910) gives 3.5–6.0 kWh/m³ with energy recovery, efficient pumps and pre/post-treatment. Use the **ASSUMED** midpoint for lack of site metering, (3.5 + 6.0) / 2 = 4.75 kWh/m³. Recovery is already credited. Coverage of intake and outfall loads is **OPEN**.

## Qualification and priority

[Open coverage, §8, Batch 1, water row](../open-coverage.md#8-batches-written)
uses 4.0 kWh/m³ for `water-desalinated-ro`. This wider-range midpoint
is 0.75 kWh/m³ higher, within the cited range. The separate
`water-desalinated-thermal` screen uses 360 MJ of heat plus 2.75 kWh of
electricity per m³. Its electricity alone cannot represent thermal demand.

Keep **P3**. Commercial SWRO is documented. Qualifying this specific balance
requires matched feed and product assays, net recovery, chemical and waste
records, discharge monitoring and electricity over the same operating period.
