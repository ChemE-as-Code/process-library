---
stage: design-brief/v1
issue: 1197
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: air-separation
family_note: ''
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: present
---
# Liquid argon from cryogenic air separation

[Issue #1197](https://github.com/ChemE-as-Code/process-library/issues/1197) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306) ·
**Unreviewed discovery brief · P3** · no process ID reserved · calculation maturity *not assessed*

**Liquid argon would be a coproduct of an extended `asu-1` alongside oxygen and nitrogen.**
The air-separation record in `coverage.yaml` says “no argon column”. The present case
loses argon in waste nitrogen (`markets/argon.yaml`). Recovering it requires a side draw,
a return stream and additional distillation. Deployment of the selected configuration
at the proposed grade and recovery remains unverified.

## Which gas comes from which stream?

- **Argon** comes from oxygen-rich vapour near the argon concentration maximum
  in the low-pressure air column (B). Ammonia purge gas is outside this case.
- **Krypton and xenon** are separate potential air-separation coproducts. Both
  concentrate in bottom liquid oxygen and require a heavy-gas recovery train (D).
- **Neon** is another potential coproduct. Its feed is the nitrogen-rich
  noncondensable gas left after overhead condensation (D).
- **Helium** accompanies neon in that gas (D), but the selected
  [helium route](1126-helium-recovery.md) takes nitrogen-rich off-gas from
  natural gas liquefaction. Helium is the purification plant's product and a
  coproduct of the wider LNG operation. It is outside this boundary.

## Source register

| Key | Publisher and locator | Reuse |
| --- | --- | --- |
| A | US government, [standard atmosphere report via NASA](https://ntrs.nasa.gov/api/citations/19630003300/downloads/19630003300.pdf), table I.2.7 and preceding discussion of mean molecular weight | Public federal report. Only composition and molecular weight facts used. |
| B | USPTO, [US20250052493A1](https://patents.google.com/patent/US20250052493A1/en), description of the argon maximum and raw and pure columns | Public patent application. Process facts only, no licence assumed. |
| C | USPTO, [US5592833A](https://patents.google.com/patent/US5592833A/en), description of crude feed 24 and product 26 | Public patent. Impurity targets only, no licence assumed. |
| D | China National Intellectual Property Administration, [CN108413706B](https://patents.google.com/patent/CN108413706B/en), feed streams in the working example | Public patent via Google Patents translation. Stream identities only, no licence assumed. |
| E | ChemE-as-Code, `chemicals/chemicals.yaml` (argon), `coverage.yaml`, `markets/argon.yaml` and the linked helium brief | Library data and designs, CC BY 4.0. Grade state and scope only. |

## Product and boundary

**ASSUMED** functional unit is **1,000 kg of merchant liquid argon** at the
plant storage inlet. Use registry grade `argon/lar`, saturated liquid at
1.01325 bar absolute (E). Its purity is still unspecified in the registry.

**ASSUMED** acceptance limits are Ar ≥ 99.999 mol%, O₂ ≤ 1 ppm mol and
N₂ ≤ 1 ppm mol. The individual limits use the preferred impurity levels in C
as design targets. The total purity requirement is an independent choice.
Confirm the full sales specification before updating the registry.

| Boundary | Scope per functional unit |
| --- | --- |
| In | Dry atmospheric air (A) and electricity for the integrated air separation unit (ASU). |
| Inside | Compress, purify and cool air, then separate O₂ and N₂. Send low-pressure column side vapour to a crude argon column, return oxygen-rich liquid to the host and distil the remaining Ar/N₂ fraction in a pure argon column. Reject N₂ overhead and collect liquid Ar from the bottom. Include refrigeration and reflux (B). |
| Out | Liquid argon, oxygen and nitrogen products, waste gas and removed air impurities. |
| Outside | Power generation, bulk storage, loading, distribution, vaporisation and other noble-gas recovery trains. |

## Material balance per tonne

Use dry air with 0.934 vol% Ar and mean molar mass 28.9644 kg/kmol,
with Ar at 39.948 kg/kmol (A). **ASSUMED** ideal gas mixing equates volume
and mole fractions. **ASSUMED** steady operation, negligible product impurities
for mass accounting and 90% overall recovery of feed Ar into liquid product.
This recovery includes losses in both distillation steps.

Calculated from A and those assumptions, the Ar mass fraction is
`0.00934 × 39.948 / 28.9644`. Feed Ar is `1,000 / 0.90 = 1,111.11 kg`.
Dividing by the unrounded mass fraction gives 86,254.17 kg dry air.

| Dry material (calculated, kg) | Total | Ar | All other components |
| --- | ---: | ---: | ---: |
| Air in | 86,254.17 | 1,111.11 | 85,143.06 |
| Liquid product out | 1,000.00 | 1,000.00 | 0.00 |
| Other products and rejects out | 85,254.17 | 111.11 | 85,143.06 |

The combined outlet closes at `1,000.00 + 85,254.17 = 86,254.17 kg`.
The residual Ar is feed Ar minus product Ar. The oxygen-rich return cancels
inside the boundary. The air throughput serves all products together.

## Open points

- **OPEN** — Verify deployment, customer impurity limits and measured overall
  recovery. Obtain the side draw assay, column recoveries, reflux duties and
  the split between saleable O₂, N₂ and waste. Check host product specifications
  after adding the return stream.
- **OPEN** — Electricity in kWh per tonne of liquid argon. Compare matched
  ASU cases with and without argon recovery to isolate incremental demand.
- **OPEN** — Determine how to allocate shared compression and refrigeration
  between Ar, O₂ and N₂ under the [system model](../system-model.md) after
  identifying duties specific to each product.
