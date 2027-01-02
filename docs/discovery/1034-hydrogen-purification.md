---
stage: design-brief/v1
issue: 1034
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: unchecked
  target: present
---
# Hydrogen purification by rapid-cycle PSA

[Issue #1034](https://github.com/ChemE-as-Code/process-library/issues/1034) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · P3

**Proposed brief, unreviewed.** No process ID is reserved. Calculation maturity is unassessed.

## Product

Offer a refinery service returning hydrogen to a catalyst-sensitive user while
retaining pressure in the fuel stream. ASSUMED acceptance limits on a molar
basis are at least 99.97% hydrogen, CO below 2 ppm, methane and ethane each
at most 120 ppm and combined heavier hydrocarbons at most 50 ppm. These
are screening targets informed by P, Example 4, including its CO criterion.
Water, sulfur and other trace specifications remain OPEN. No transport fuel
certification or customer acceptance is implied.

## Routes and demonstrated scale

- **Pressure swing adsorption (PSA).** Linde (L) reports more than 1,000
  conventional PSA plants delivered and single-train feed capacities above
  400,000 Nm³/h (vendor claims).
- **Polymer membranes.** In 2013, Air Products (A, p. 1) reported use
  in 90 refineries across several duties. Selective permeation needs a pressure difference. Permeate
  recompression and CO slip at the proposed delivery conditions are OPEN.
- **Cryogenic separation.** Condense heavier components and recover gaseous
  hydrogen. Demonstrated throughput for this service is OPEN. Refrigeration,
  freeze-out protection and final CO polishing would need separate evidence.
- **Electrochemical purification and compression.** H, opening discussion of
  extraction, reports separation from dilute hydrogen mixtures with methane
  or nitrogen. Demonstrated throughput and tolerance to this CO and heavier
  hydrocarbon load are OPEN.

Choose rapid-cycle PSA for screening because P, Example 4 reports both
low product CO and pressurised tail gas for this refinery feed. The patent
states that conventional PSA cannot keep CO below 2 ppm while exhausting
all tail gas at 40 psig (276 kPa gauge) in this case. Linde’s conventional
PSA installations therefore do not demonstrate the selected rapid-cycle
service. Commercial deployment for this duty remains OPEN.

## Process and boundary

P identifies the Example 1 results (Tables 1a/1b) as computer simulations.
It does not specify whether the Example 4 results (Table 4) were measured
or simulated. This remains OPEN. Use Table 4 as a screening case.

Take 0.971 MMSCFD of feed (about 1,146 m³/h at the same standard conditions)
at 300 psig (2,068 kPa gauge) and 101 °F (38.3 °C). The standard volume
reference conditions are OPEN. Cycle the beds through adsorption, pressure
release, purge and repressurisation. Return hydrogen at 290 psig (2,000 kPa
gauge) and collect the combined reject at 40 psig (276 kPa gauge).
Internal purge is included in
net recovery. Outlet temperatures are OPEN.

ASSUMED delivery of reject to a compatible refinery fuel header, subject to
backpressure and heating value checks. Count all reject as a material outlet
without combustion emissions or fuel credit here. Feed preparation, downstream
firing and compression are outside. Stop at gaseous hydrogen before any
additional polishing, precooling or liquefaction for #1035.

## Balance per tonne of purified hydrogen

ASSUMED functional unit is 1,000 kg of contained hydrogen delivered over
complete cycles at steady operation. P, Table 4 gives rounded feed percentages
for hydrogen, C1, C2, C3 and C4+ summing to 99.9% (*calculated*).
ASSUMED CO entries are molar ppm following the Example 4 discussion.
Hold CO at 50 ppm and normalise the other feed fractions as
`x = (0.892, 0.033, 0.028, 0.020, 0.026) × 0.99995 / 0.999`.
Use Table 4’s 88% hydrogen recovery and 1.1 ppm CO in the product.
Whether these values were measured or simulated remains OPEN.
Retain product methane and ethane at 100 ppm each.
ASSUMED zero heavier slip at displayed precision gives hydrogen
by difference of 99.97989% (*calculated*). Rounded zeros cannot prove compliance.

The Table 4 heading gives 99.99% purity
while the hydrogen row gives 99.98%. The preceding Example 4 paragraph
instead pairs 83.6% recovery with 99% purity. The flow check
`0.760 × 0.9997989 / (0.971 × x_H2) = 87.65%` (*calculated*, same standard
basis) supports the rounded table recovery. Recompute reject by difference
rather than fitting inconsistent rounded outlets.

ASSUMED alkane proxies through butane for the carbon groups. ASSUMED rounded
molar masses M in kg/kmol are shown below. *Calculated* product amount
`P = 1000 / (2.016 × 0.9997989) = 496.132 kmol` and feed amount
`F = 1000 / (2.016 × 0.88 × x_H2) = 631.319 kmol`.
For each species with product fraction y the *calculated* masses are
`F x M`, `P y M` and their difference, in kg.

| Component | M | Feed | Product | Tail gas |
| --- | ---: | ---: | ---: | ---: |
| Hydrogen | 2.016 | 1136.364 | 1000.000 | 136.364 |
| Methane | 16.04 | 334.488 | 0.796 | 333.692 |
| Ethane | 30.07 | 532.051 | 1.492 | 530.559 |
| Propane | 44.10 | 557.353 | 0 | 557.353 |
| C4+ | 58.12 | 954.907 | 0 | 954.907 |
| CO | 28.01 | 0.884 | 0.015 | 0.869 |
| Total | | 3516.047 | 1002.303 | 2513.744 |

*Calculated* residual is 3516.047 − 1002.303 − 2513.744 = 0.000 kg.
Closure follows from the split definition. Actual heavy-end mass depends
on the unresolved C4+ assay.

## Utilities, wastes and hazards

Electricity for actuators, controls and auxiliaries is OPEN. ASSUMED no
package compressor. P, Table 4 identifies a 4 ft³ unit but adsorbent loading,
composition, service life and replacement waste per tonne are OPEN.
Check spent media for retained hydrocarbons before handling.

D, paragraph on ignition, supports ventilation, hydrogen detection and
dedicated flame detection. Include CO exposure, flammable reject releases,
pressure-cycle fatigue, valve misalignment and header backflow in hazard
review. Assess isolation, safe depressurisation, relief routing and automatic
diversion on impurity breakthrough.

## Links to the library

Recommend a **shared component split block** with feed-specific recovery,
impurity slip, pressure and reject destination. Lacking a predictive cycle
model, a separate entry would duplicate existing splits. The reusable addition
is an explicit impurity budget and a check against the receiving header.

- `hydrogen-1` uses unsourced 0.88 (R, process.yaml lines 16–17 and 59).
  Whether Table 4’s matching 88% recovery was measured or simulated remains
  OPEN. The match cannot validate the assumption. The shifted reformate after
  cooling and separation has 74.0 mol% hydrogen at a separator basis of
  313 K and 2950 kPa absolute (DESIGN.md D-007, lines 118–123).
  Carbon dioxide and water loading, hydrogen fraction and pressure cycle
  differ from the refinery case. Keep the existing assumption unresolved.
- `ammonia-cracking-1` separates cracker gas and fires reject, with a
  nitrogen split specific to that feed (R, lines 10 and 45–57).
- `hda-1` recovers purge hydrogen and combines reject with stabiliser gas
  (R, lines 45–51 and 76).
- `hydrogen-methanol-reforming-1` routes reject to its thermal oil heater
  (R, lines 3–4). Keep each combustion balance with its host.

## Source register

External sources below are used for facts only. No reproduction licence
assumed for any of them.

- P — [US9175233B2](https://patents.google.com/patent/US9175233B2/en),
  Example 1 (Tables 1a/1b) and Example 4 (Table 4). Public patent disclosure, no patent rights inferred.
- L — [Linde HIPURE](https://www.linde-engineering.com/products-and-services/process-plants/adsorption-and-membrane-plants/hydrogen-recovery-and-purification),
  delivery paragraph before the recovery explanation. Vendor copyright.
- A — [Air Products PRISM milestone](https://investors.airproducts.com/node/22681/pdf),
  p. 1, refinery applications and hollow fibres. Vendor copyright.
- H — [HyET purification](https://hyethydrogen.com/purification/),
  opening paragraphs on EHC. Vendor copyright.
- D — [US DOE, Safe Use of Hydrogen](https://www.energy.gov/cmei/fuels/safe-use-hydrogen),
  ignition and flame visibility paragraph. Federal guidance, facts only.
- R — Repository design records under `processes/<id>/`, line references
  above refer to process.yaml unless specified. Design data under CC BY 4.0.

## Open points and next deliverable

Obtain a reconciled operating run with trace analyses, pressure history,
power and media replacement records. Verify fuel acceptance and heavy-end
dew point. Next deliverable is a shared split specification with component
closure and impurity tests for refinery gas and an independently sourced
shifted reformate case.

## Priority recommendation

Retain P3 pending operating evidence and a confirmed customer specification.
Reconsider a standalone entry if measured cycle or utility performance adds
information beyond the host models.
