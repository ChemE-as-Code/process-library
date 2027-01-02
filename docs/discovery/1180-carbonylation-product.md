---
stage: design-brief/v1
issue: 1180
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: oxygenates
family_note: ''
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
# Carbonylation of ethylene to methyl propionate

**P3 · Unreviewed discovery brief** for [#1180](https://github.com/ChemE-as-Code/process-library/issues/1180)
under #174 and #306. No process ID reserved. Calculation maturity and review are unassessed.

Select **methyl propionate (methyl propanoate)** as a bulk liquid feedstock for
methyl methacrylate (MMA). The functional unit is **1 t at the product tank,
99.5 wt% ester**. The assay comes from the feed to the first worked example
of [CN114405418A](https://patents.google.com/patent/CN114405418A/en).
It defines a potential buyer's requirement. Individual impurity limits, a merchant
contract and commercial deployment of the specific recovery train remain **OPEN**.

## Coverage check

A search for both ester names and CAS 554-12-1 found no producer in
`coverage.yaml` or the process manifests and no dedicated discovery brief.
The closest matches explain why a new product boundary is useful.

| Library record | Product or role |
| --- | --- |
| `acetic-acid-1`, `formic-acid-1` | Methanol carbonylation gives acetic acid directly or methyl formate for hydrolysis to formic acid. Neither consumes ethylene. |
| `n-butyraldehyde-1`, `2-ethylhexanol-1` | Propylene hydroformylation supplies butanal or feeds the longer alcohol train. |
| `pivalic-acid-1` | Koch carbonylation of isobutene already has a C5 acid design brief. |
| `methyl-methacrylate-1`, `acrylate-esters-1` | The former discusses the ester route but uses acetone cyanohydrin. The latter uses methyl propionate as a simulation surrogate. |
| [#895](895-propionic-acid.md), [#894](894-dimethyl-carbonate.md) | Propionic acid and dimethyl carbonate are distinct products. The former could supply an alternative esterification route. |
| [#834](834-detergent-oxo-alcohol.md) | C13/C15 alcohols from hydroformylation and hydrogenation. |
| [#1598](1598-iron-pentacarbonyl.md), [#1624](1624-nickel-carbonyl-refining.md) | Metal carbonyl intermediates serve iron powder production and nickel refining. |

## Routes considered

The issue's [chapter cross-reference](https://doi.org/10.1002/14356007.a05_217.pub2)
(pub2, §4.1) identifies ethylene methoxycarbonylation. All engineering evidence
below comes from open patents or explicit screening assumptions.

| Route | Decision |
| --- | --- |
| Ethylene, CO and methanol over dissolved palladium | Select. [US20120277474A1](https://patents.google.com/patent/US20120277474A1/en), description of Fig. 1 and catalyst preparation, follows the ester through purification to storage. |
| Methanol-rich operation with the same reactants | Defer. [WO1999021820A1](https://patents.google.com/patent/WO1999021820A1/en), claim 1 and discussion of the methanol/ester azeotrope, explain why the side of the azeotrope matters for distillation. Verify the flash condensate composition before assuming ester bottoms. |
| Esterify purchased propionic acid with methanol | **ASSUMED** comparison. This shifts carbon-chain formation upstream and introduces water removal. |

## Battery limits

| Section | Inside | Outside |
| --- | --- | --- |
| Feed | Meter and compress purchased purified CO and ethylene, pump purchased methanol | Gas production and separation, ethylene and methanol plants |
| Reaction | Liquid-phase reactor, catalyst dosing, gas compression and recycle | Manufacture of purchased Pd precursor, diphosphine ligand and methanesulfonic acid |
| Recovery | Flash, return catalyst-rich liquid, distil overhead, recycle methanol-rich condensate and ethylene, collect ester bottoms | MMA synthesis, shipping and utility generation |
| Waste (**ASSUMED**) | Withdraw inert purge and spent catalyst bleed, collect contaminated drains | Off-gas treatment, precious-metal recovery and wastewater treatment |

Use the natural-gas partial oxidation and cryogenic CO separation proposed in
[#893](893-carbon-monoxide.md). That supply remains a gap. `syngas-residue-pox-1`
exports mixed syngas without a CO split and `co2-electrolysis-bpm-1` represents
a different pilot route. Confirm allowable hydrogen and sulfur before linking a supplier.

## Screening balance per tonne delivered

From the reactants in US20120277474A1, the net reaction is
`CH2=CH2 + CO + CH3OH → CH3CH2C(O)OCH3`. No water forms in this reaction.
**ASSUMED** rounded atomic masses in g/mol are C 12.011, H 1.008,
O 15.999 and Pd 106.42. At complete recovery and selectivity (**ASSUMED**),
995 / 88.106 = 11.293 kmol ester (*calculated*, rounded). Multiply the unrounded
amount by each molar mass for minimum fresh consumption on a pure basis.

| Stream | Per functional unit | Basis |
| --- | --- | --- |
| CO | 316.32 kg | *calculated* at 28.010 kg/kmol |
| Ethylene | 316.82 kg | *calculated* at 28.054 kg/kmol |
| Methanol | 361.86 kg | *calculated* at 32.042 kg/kmol |
| Pd make-up | 0.0963 g as metal | *calculated* from 11.293 × 106.42 × 1000 / 12,480,000 using the example turnover in [US20120277474A1, ¶0336](https://patents.google.com/patent/US20120277474A1/en). **ASSUMED** all Pd fed is fresh. |
| Ligand and acid make-up | **OPEN** | Need steady losses and degradation rates. Initial charge is inventory. |
| Steam, cooling water and electricity | **OPEN** | Need column reflux and duties, reactor cooling load and recycle compressor work. |
| Liquid product | 995 kg ester + 5 kg unspecified impurities | *calculated* from the target assay |
| Gas purge | **OPEN** | Need feed inert content and purge composition to add lost CO and ethylene to purchases. |
| Catalyst bleed and aqueous drains | **OPEN** | Measure Pd, acid and organic losses separately. No saleable co-product credited (**ASSUMED**). |

The reactive inputs close on 995 kg of ester only. The origin of the remaining
5 kg and the waste rates must be resolved before closing the plant balance.
Prioritise a paired feed and product assay with measured recycle and purge flows.
