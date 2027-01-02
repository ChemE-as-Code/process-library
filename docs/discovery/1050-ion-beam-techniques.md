---
stage: design-brief/v1
issue: 1050
author: codex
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
  target: present
acceptance:
  brief:
    document: 1050-ion-beam-techniques.md
    issue: 1050
    author: codex
  sha256: cda05c16b4da7d80e51bbf6130ee4b71e580e65dce89f9060f4415e6bcd51eba
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: The service is counted as 1,000 passes of 300 mm silicon wafers, one implant per wafer,
          and the whole balance is stated per 1,000 passes; recipe-specific wafers per hour are OPEN.
      feeds:
        state: present
        evidence: Purchased BF3 counted at the gas cabinet with an ideal minimum of 0.00587 mol per 1,000
          passes and demand 3.53 x 10^21 / eta molecules, plus electricity for source, beamline, pumps,
          handling and exhaust treatment, cooling supply and return, treatment media, purge gas and UPW
          at the point of use; arsine and phosphine are excluded.
      product_grade_state:
        state: present
        evidence: 'The service specification is an as-implanted 300 mm wafer: 11B+ selected from a BF3
          arc source, 80 keV, 5 x 10^15 ions/cm2, 7 degree tilt, returned before activation annealing;
          dose uniformity tolerance and reject rate are OPEN.'
      route:
        state: present
        evidence: Four ion-beam services are screened (beamline doping, sputter deposition, focused-ion-beam
          preparation, ion-beam figuring) and beamline doping of silicon is selected for its measurable
          dose and identifiable gas feed.
      boundary:
        state: present
        evidence: 'Implant boundary paragraph: receive customer wafers, load under vacuum, generate and
          select ions, accelerate, scan, monitor dose, unload; masking, stripping, annealing, later device
          processing and packaging excluded, crystal growth and UPW handed to #1235 and #815, pump exhaust
          routed to abatement.'
      assumptions:
        state: present
        evidence: 'ASSUMED: applying the patent''s 8-inch recipe to 300 mm wafers, and uniform exposure
          of one full face with no edge exclusion; abatement technology, removal fractions and stream
          quantities are marked OPEN rather than assumed.'
      comparison:
        state: absent
        evidence: Header agrees. The route screen gives no comparable quantity for any alternative (commercial
          coated area, specimens per day and surfaces per hour are each OPEN), and the selected service
          is not set against any named reference figure.
      target:
        state: present
        evidence: The recommendation names a production run record matching the recipe and diameter, with
          accepted passes, cycle time, cylinder draw and isotopic composition, paired with metered electricity,
          cooling measurements and abatement and residue analyses sufficient to close the boron and fluorine
          balances. This is a record to be obtained from production rather than a document the project
          draws itself.
    consistency:
      confirmed: true
      evidence: 'Recomputed every figure: 1,000 x pi x 15^2 = 706,858 cm2; x 5 x 10^15 = 3.534 x 10^21
        ions; /6.022 x 10^23 = 0.00587 mol, matching the stated ideal minimum at one boron per BF3; 3.534
        x 10^21 x 80,000 x 1.602 x 10^-19 / 3.6 x 10^6 = 12.6 kWh of incident beam energy. The items agree:
        the feed quantity is deliberately left as a function of the OPEN utilisation eta, and the brief
        says explicitly that beam energy alone cannot establish wall consumption.'
    sources:
      confirmed: false
      evidence: 'Confirmed by reading: the Nissin page (contract implantation service, 300 mm silicon
        wafers), the BIPM mole definition (6.022 × 10²³) and the NIST electronvolt value (1.602 × 10⁻¹⁹
        J). Unreachable: GB2347786A (host rate limit), which carries the whole recipe of BF3 source, 80
        keV, 5 × 10¹⁵ ions/cm², 7° tilt and 8-inch wafers, and the Applied Materials release (robots rule),
        which carries tool adoption in logic manufacturing. The neighbouring briefs for semiconductor
        fabrication and ultrapure water exist in the library.'
    open:
    - 'Sources not reached: GB2347786A (host rate limit; carries the recipe that fixes dose, energy and
      wafer size) and the Applied Materials release (robots rule; carries commercial tool adoption). Needed:
      read the patent example first, because the whole balance rests on its dose and energy.'
    - The brief asks for a production run record with matching recipe and diameter, metered electricity,
      and abatement and residue analyses before a folder is opened. Obtain that record, or decide to start
      with stated assumptions.
    deferred:
    - Gas utilisation eta, dopant retention and electrical activation are measurement work for a later
      phase.
    - Tool electricity including allocated idle time, cooling duty and abatement consumables belong to
      a later inventory.
    - Abatement technology and removal fractions, and the boron and fluorine residue analyses, are deferred
      to plant data.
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
