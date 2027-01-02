---
stage: design-brief/v1
issue: 1235
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: out-of-taxonomy
family_note: semiconductors
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: absent
  target: absent
---
# Semiconductor fabrication from substrate to device

[Issue #1235](https://github.com/ChemE-as-Code/process-library/issues/1235) ·
[Coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[Parent #306](https://github.com/ChemE-as-Code/process-library/issues/306) · **Unreviewed · P3**.
No process ID reserved. Calculation maturity not assessed.

## Product decision

Use **one accepted, clean, polished silicon wafer** at substrate inspection as the functional unit.
Select the boron-doped p-type format of **300 mm diameter and 775 µm nominal thickness** [B].
A supplier lists this format and a producer describes a route ending at polished wafer inspection [A, B].
Counting accepted wafers ties silicon demand to a saleable part without assuming a chip layout or die yield.
Deployment of this exact combination of product and operating assumptions remains **OPEN**.

The examples below define candidate boundaries. Only the crystalline silicon substrate enters the balance.

| Family | Substrate or support | Example finished device | Scope |
| --- | --- | --- | --- |
| Crystalline silicon | Polished single-crystal silicon | Packaged CMOS logic chip | Substrate only |
| Compound | Semi-insulating gallium arsenide wafer | Radio-frequency transistor | Separate substrate and device routes |
| Organic | Glass carrying a conductive coating | Organic light-emitting display | Exclude support and deposited stack |
| Amorphous | Glass supporting an amorphous silicon film | Thin-film transistor display panel | Exclude support and deposited stack |

## Purchased inputs, operations and outlets

Follow SUMCO's crystal growth and wafer forming sequence [A]. The specific consumables and waste routing
below are **ASSUMED** for screening.

- Melt purchased electronic-grade polysilicon with boron in a quartz crucible under argon. Pull a seeded
  Czochralski crystal, crop the ends and grind to diameter. Collect crystal off-cuts, residual melt
  after cooling and grinding fines separately from spent crucibles and furnace exhaust.
- Wire-saw the cylinder. Collect the silicon kerf with spent cutting fluid. Round the edges and lap
  with alumina. Wet-etch damaged silicon with a purchased nitric and hydrofluoric acid mixture.
  Segregate acidic, fluoride-bearing wastewater and route acid fumes to treatment.
- Polish with colloidal silica, collect spent slurry, clean with electronic-grade peroxide solution,
  rinse with ultrapure water (UPW) and inspect. Track rinse water and rejected wafers separately.

The neighbouring device fab receives the polished wafer. Optional epitaxy, repeated film deposition,
lithography, pattern etching, doping, interconnect formation and electrical probing lead to a processed
wafer. Dicing, packaging and final testing deliver the finished chip. Neither downstream stage is balanced.

This case uses liquid etchants and excludes plasma etching and fluorinated chamber cleaning.
There is no fluorinated process gas input in the scenario. Fluoride in liquid waste and HF in exhaust
require separate accounting. Do not assign a device fab's site emissions to the substrate.

## Silicon balance per accepted wafer

Approximate the wafer as a full disc, ignoring the notch, bevel and trace dopant mass.
At a solid density of 2.33 g/cm³ [C], each micrometre across the face represents
π × (15 cm)² × 0.0001 cm × 2.33 g/cm³ = **0.164698 g** of silicon (calculated from [B, C]).
Only feed-derived silicon is counted, excluding silica in purchased slurry.

**ASSUMED** usable cylinder yield is 80% of charge with no internal scrap return.
Allow 200 µm kerf per slice, 100 µm equivalent removal for edge finishing, lapping and wet etching
combined, and 25 µm total polishing removal (**ASSUMED** independently of wafer thickness tolerance).
Assume all slices pass inspection. The calculated saw pitch is 1,100 µm.

| Stream | Calculation basis | Calculated g Si per wafer |
| --- | --- | ---: |
| Purchased silicon | Pitch mass divided by usable cylinder yield | 226.46 |
| Crop, heel and diameter grinding losses | Charge less pitch mass | 45.29 |
| Saw kerf | Kerf width | 32.94 |
| Edge, lap and etch waste | Combined removal | 16.47 |
| Silicon removed into polishing slurry | Polishing allowance | 4.12 |
| Accepted wafer | Nominal thickness [B] | 127.64 |

Calculated outputs sum to **226.46 g**. Closure is by construction within rounding.
The combined finishing loss cannot yet be split between solids and dissolved silicon.

## Utilities and library handovers

Electricity (kWh per accepted wafer) and UPW (litres per accepted wafer) are both **OPEN**.
No matching year and technology inventory was established for pulling through inspection.
Keep electricity for purchased UPW production upstream. Obtain delivered water volume separately
from internal recirculation. Exclude solar wafer inventories and device fab consumption.

| Library brief | Handover |
| --- | --- |
| [Polysilicon](1148-polysilicon.md) | Require its electronic-grade variant at furnace charge. Solar-grade product qualification does not suffice. |
| [Ultrapure water](815-ultrapure-water-semiconductor.md) | Receive polished water at the rinse supply connection. |
| [Electronic chemicals](963-electronic-chemicals.md) | Receive purified hydrogen peroxide at wet cleaning. |
| [Fluorinated specialty gases](1122-fluorinated-specialty-gases.md) | NF₃ delivery for downstream chamber cleaning belongs to the device fab. |
| [Gallium compounds](1016-gallium-compounds.md) | Its GaAs wafer would enter a separate compound device line at substrate receipt. |
| [Crystalline silicon PV modules](1152-crystalline-silicon-pv-modules.md) | The solar route branches at polysilicon procurement and owns its own pulling and slicing. |

## Source register

Public pages consulted 2026-12-30. No open reuse licence assumed for any page.
Only process facts, specifications and a physical property are used.

- [A] SUMCO, [Production processes](https://www.sumcosi.com/english/products/process/),
  monocrystalline ingot production, wafer forming and additional processing sections.
- [B] Silicon Valley Microelectronics, [300 mm silicon wafer](https://svmi.com/product/300mm-silicon-wafer/),
  specification row SV027, diameter, dopant, thickness and surface finish.
- [C] WebElements, [Silicon physical properties](https://webelements.com/silicon/physics.html),
  Density properties, solid silicon, converted from kg/m³.

Title-only leads from the issue, no chapter content or values used.
Ullmann — *Semiconductors*, *Silicon*, *Crystal Growth*, *Ceramics, Electronic*.
Kirk-Othmer — *Semiconductors, Silicon Based*, *Semiconductors, Compound*,
*Semiconductors, Organic*, *Semiconductors, Amorphous*.

## Data needed before starting a process folder

- Confirm a producing line, annual accepted output, feed purity, resistivity, surface and defect acceptance limits.
- Obtain batch charge, usable cylinder mass, scrap returns, saw pitch, measured removal by operation and inspection yield.
- Match dated puller, finishing and ancillary electricity meters and UPW deliveries to accepted wafer counts.
- Quantify argon, dopant, crucibles, cutting fluid, abrasives and wet chemicals. Verify the etch and cleaning
  routes, exhaust capture, fluoride treatment, slurry recovery and waste destinations.
