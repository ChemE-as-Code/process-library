---
stage: design-brief/v1
issue: 1050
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
  comparison: absent
  target: present
---
# Ion beam techniques for silicon wafer implantation

[Issue #1050](https://github.com/ChemE-as-Code/process-library/issues/1050) ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · **P3**.
No process ID reserved. Calculation maturity and review **not assessed**.

## Route screen

| Service | Evidence of commercial scale | Decision |
| --- | --- | --- |
| Beamline doping of silicon | [Nissin](https://www.nissin-ion.co.jp/en/prd/ios/) offers contract implantation up to 300 mm silicon. [Applied Materials](https://ir.appliedmaterials.com/news-releases/news-release-details/applied-materials-introduces-critical-ion-implant-technology) reports single-wafer tool adoption for logic manufacturing. Recipe-specific wafers per hour **OPEN**. | Select for its measurable dose and identifiable gas feed. |
| Ion-beam sputter deposition | Commercial coated area per hour **OPEN** | The customer buys a film. Target consumption and film thickness would define the balance. |
| Focused-ion-beam sample preparation | Commercial specimens per day **OPEN** | The outlet is a prepared specimen for analysis. Milling removes material. |
| Ion-beam figuring | Commercial optical surfaces per hour **OPEN** | The service corrects surface shape and depends on a part-specific removal map. |

## Service specification

Count **1,000 passes of 300 mm silicon wafers**, one implant per wafer.
[GB2347786A, implantation example](https://patents.google.com/patent/GB2347786A/en)
describes an arc source fed with boron trifluoride (BF₃), magnetic selection of
¹¹B⁺ and implantation at **80 keV** to **5 × 10¹⁵ ions/cm²** with a 7° tilt.
The patent used 8-inch wafers. Applying its recipe to 300 mm wafers and uniformly exposing one full
face without edge exclusion are **ASSUMED**. Deployment of this combination,
dose uniformity tolerance and reject rate remain **OPEN**.

## Implant boundary

Receive customer wafers ready for exposure. Load under vacuum, generate and
select ions, accelerate and scan the beam, monitor dose and unload. Return
1,000 as-implanted wafers before activation annealing. Exclude masking, stripping,
annealing, later device processing and packaging. Leave crystal growth, polishing
and substrate inspection to [semiconductor fabrication #1235](1235-semiconductor-fabrication.md)
and water purification to [semiconductor UPW #815](815-ultrapure-water-semiconductor.md).
Count any UPW drawn here at the point of use.

Count purchased BF₃ at the gas cabinet. Arsine and phosphine would serve
different dopant recipes and are excluded. Include electricity for the source,
beamline, pumps, handling and local exhaust treatment, plus cooling supply and
return. Route pump exhaust to abatement. Track treatment media, purge gas,
cooling duty and any treatment water as inputs, and treated vent gas, spent
media or liquid blowdown and collected source and chamber residues as outlets.
Abatement technology, removal fractions and these stream quantities are **OPEN**.

## Screening balance per 1,000 passes

- Exposed area = 1,000 × π × (15 cm)² = 706,858 cm².
- Incident ¹¹B⁺ = 706,858 cm² × 5 × 10¹⁵ ions/cm² = 3.53 × 10²¹ ions.
  Retention and electrical activation are **OPEN**.
- Each BF₃ molecule supplies at most one boron atom. With η defined as incident
  ¹¹B⁺ ions per purchased BF₃ molecule, demand is 3.53 × 10²¹ / η molecules.
  The ideal minimum is 0.00587 mol using the [SI mole definition](https://www.bipm.org/en/si-base-units/mole).
  Gas utilisation η is **OPEN** and includes isotope selection, tuning and beam losses.
- Incident kinetic energy = 3.53 × 10²¹ × 80,000 eV ×
  1.602 × 10⁻¹⁹ J/eV ÷ 3.6 × 10⁶ J/kWh ≈ 12.6 kWh
  ([NIST conversion](https://physics.nist.gov/cgi-bin/cuu/Value?evj)).
  Tool electricity is **OPEN**. Beam energy alone cannot establish wall consumption.

## Recommendation

Keep **P3**. Before opening a folder, obtain a production run record matching
the recipe and diameter, with accepted passes, cycle time, cylinder draw and
isotopic composition. Pair it with metered electricity including allocated idle
time, cooling measurements and abatement consumables, discharge and residue
analyses sufficient to close the boron and fluorine balances.
