---
stage: design-brief/v1
issue: 1244
gate: unaccepted
reviewed: false
process_id_reserved: null
process_id: null
family: aluminium
family_note: ''
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: absent
  target: present
---
# Metal spray forming for cylinder-liner billets

[Issue #1244](https://github.com/ChemE-as-Code/process-library/issues/1244) ·
[Coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[Parent #306](https://github.com/ChemE-as-Code/process-library/issues/306)

**P3 · Unreviewed discovery brief · Calculation maturity not assessed.**

Peak commercially spray formed hypereutectic aluminium–silicon billets for
Daimler-Benz engine liners. The historical report identifies the liner alloy
as Al–25Si–4Cu–Mg by weight and reports European Al–Si production above
3,000 t/year across Peak plants [A, paragraphs before and after Fig. 4].
That total covers the alloy family. Continued production of this grade is **OPEN**.

**Functional unit (ASSUMED)** is 1 tonne of sound round billet released for
extrusion after cropping both ends, turning off the skin and inspecting the core.
Sound means accepted against the buyer's chemistry, porosity and crack limits.
Limits, inspection method and actual rejection rate are OPEN.

## Where the boundary falls

- **Feed and melting inside.** Receive solid prealloyed ingots (ASSUMED),
  remelt with qualified returns and deliver through a tundish. Target 25 wt% Si
  and 4 wt% Cu [A, alloy paragraph following Fig. 4], with Mg content and
  impurity limits OPEN and aluminium the balance. Melt temperature at the
  nozzle and furnace energy per charge are OPEN. Meter furnace electricity
  including holding and return melting separately from gas compression.
- **Deposition inside.** Twin atomisers use pipeline nitrogen [A, paragraph
  immediately before Fig. 4]. Collect droplets on a withdrawing rotating
  base to build a vertical cylinder (collector motion ASSUMED). Include
  gas conditioning, cooling, solids separation and filtered exhaust.
  Assume once-through venting. Actual recirculation and kg nitrogen per
  kg atomised metal are OPEN. The steel example in A cannot size this supply.
- **Recovery and trimming inside.** Segregate missed spray from material
  rebounding off the billet and from filter fines. Return only qualified
  overspray to the furnace. Send remaining overspray and clean machining
  scrap to external recovery without credit. Keep dust and skull separate
  for assessment. Actual destinations and sale specifications are OPEN.
- **After release outside.** Peak's route continues through seamless tube
  extrusion, rotary swaging and cutting before casting the block around
  the liners [A, manufacturing paragraph after Fig. 4]. Exclude these steps,
  forging and hot isostatic pressing. Whether the core passes inspection
  without densification remains OPEN.

Upstream ingot production is outside. [Primary aluminium](https://github.com/ChemE-as-Code/process-library/blob/main/processes/aluminium-1/process.yaml)
could supply the aluminium fraction only. A matching ingot inventory including
alloy additions and casting is OPEN. [asu-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/asu-1/process.yaml)
supplies gaseous nitrogen (manifest description). Confirm oxygen, moisture
and delivery pressure requirements before linking that supply.

## Metal balance at steady state

**ASSUMED geometry** per raw deposit is 300 mm diameter and 270 kg mass at
2,600 kg/m³ bulk density. Calculated length is
270 / (2,600 × π × 0.15²) ≈ 1.47 m. This fits the reported plant envelope
of 150–400 mm diameter and up to 2.5 m length [A, paragraph describing Fig. 3].
Assume 20 kg removed per cylinder and no whole-billet rejects.
Calculated accepted mass is 250 kg each, hence four deposits per functional unit.

All flows below are kg of metal per functional unit. Ignore oxidation and
composition drift (ASSUMED). Deposition yield is deposit divided by metal
leaving the tundish. All splits are screening assumptions.

| Stage | Basis | Calculated flow |
| --- | --- | ---: |
| Raw deposit | 4 × 270 | 1,080 |
| Atomised melt | 1,080 / 0.80 (80% yield ASSUMED) | 1,350 |
| Gross furnace charge | Atomised melt plus 10 kg tundish skull (ASSUMED) | 1,360 |
| Bounce-off and dust | 20 kg rebound and 10 kg fines (ASSUMED) | 30 |
| Missed spray | 1,350 − 1,080 − 30 | 240 |
| Internal remelt | 50% of missed spray (ASSUMED) | 120 |
| External overspray recovery | 240 − 120 | 120 |
| End and skin scrap | 4 × 20 | 80 |
| Net purchased ingot | 1,360 − 120 | 1,240 |

Calculated external closure is 1,240 − (1,000 + 80 + 120 + 30 + 10) = 0 kg
(0% residual). The internal return enters gross charge only.

For ASSUMED yields of 70% and 90%, hold skull, rebound, fines and machining
masses fixed and split missed spray equally as above. With atomised mass
M = 1,080 / yield, net input is M + 10 − (M − 1,080 − 30) / 2.
Calculated purchases are respectively 1,336.4 and 1,165 kg per tonne accepted.

## Route comparison and hazards

Direct chill casting solidifies a pool in a mould. Spray deposition gives
finer primary silicon in these alloys [A, aluminium section, paragraph before
Table I] but loses metal around the collector. Unlike
[press-and-sinter powder metallurgy](1220-powder-metallurgy.md), droplets
build the preform directly without a separate powder pressing step.
In [thermal spraying #1307](https://github.com/ChemE-as-Code/process-library/issues/1307)
the substrate remains part of the coated product. Here the deposit itself is the billet.

Airborne aluminium fines can explode [B]. Assess collector and transfer dust
before qualifying returns. **OPEN hazard review** also covers metal fume
inhalation at melting and pouring, capture effectiveness, and oxygen displacement
and asphyxiation from nitrogen leaks or vent discharge. Site exposure data,
ventilation and oxygen-monitoring requirements remain OPEN.

## Sources and reuse

Accessed 2026-12-30. Facts paraphrased only. No third-party reproduction rights assumed.

- **A** · [JOM, Spray Forming: Alloys, Products, and Markets](https://www.tms.org/pubs/journals/JOM/9904/Leatham/Leatham-9904.html).
  Read the commercial overview, aluminium products discussion around Figs. 2–4
  and steel billet comparison. Publisher copyright applies.
- **B** · [OSHA, Combustible Dust](https://www.osha.gov/combustible-dust/).
  Read the indexed overview excerpt on suspended aluminium dust. US federal
  guidance, no graphics or third-party material reused.

## Tier 1 gaps and next step

OPEN items include a current grade and purchase specification, actual charge
and melt conditions, measured dimensions and acceptance losses, segregated
return assays and destinations, nitrogen makeup, furnace and auxiliary energy,
cooling demand, emissions and hazard controls.

**Next step** — reconcile one documented Peak liner-grade campaign from
weighed charge through trimmed billet release, matching opening and closing
return stocks to the scrap tickets and gas and electricity meter readings.
