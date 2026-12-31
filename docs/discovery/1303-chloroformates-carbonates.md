# Ethylene carbonate from ethylene oxide and carbon dioxide

**P3 · Unreviewed discovery brief** · [Candidate #1303](https://github.com/ChemE-as-Code/process-library/issues/1303) · [Coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174) · [Parent #306](https://github.com/ChemE-as-Code/process-library/issues/306)

No process ID reserved. Deployment for the selected grade remains unverified.

## Product and coverage

Target merchant ethylene carbonate (EC), CAS 96-49-1, in the 98% grade
[specified by Sigma-Aldrich, E26258, page 1, identity and GC purity](https://www.sigmaaldrich.com/specification-sheets/168/388/E26258-BULK.pdf).
This is a sale specification. Battery qualification is outside scope.

[Methyl chloroformate #913](913-chloroformic-esters.md), [dimethyl carbonate #894](894-dimethyl-carbonate.md)
and `benzyl-chloroformate-1` already have coverage. EC connects the existing
ethylene oxide supply to the purchased carbonate in #894. Diethyl carbonate
lacks that direct connection, and diphenyl carbonate would need a different
polymer route from the interfacial phosgenation in `polycarbonate-1`.

Both encyclopedia chapters remain **unread**. [Kirk-Othmer](https://doi.org/10.1002/0471238961)
lists the topic *Chloroformates and Carbonates* (chapter DOI, edition and sections
OPEN). [Ullmann, Chloroformic Esters, pub3](https://doi.org/10.1002/14356007.a06_559.pub3)
is a lead for the ester family. Neither supplies design data here.

## Route evidence

- **Selected, direct carbonation.** Ethylene oxide (EO) reacts with carbon
  dioxide without a stoichiometric salt or acid stream.
  [US 2025/0361220 A1, Example 1, final operating results](https://patents.justia.com/patent/20250361220)
  reports continuous operation for 180 days, with 8,930 kg/h EC at the third
  reactor outlet and 99.3% EO conversion to EC there. This is patent-reported
  reactor scale. The supplier's manufacturing route and isolated output are OPEN.
- **Glycol phosgenation.** Ethylene glycol + COCl₂ → EC + 2 HCl
  (coefficients calculated by atom balance).
  [EP 3882231 A1, Table 8 and preceding experiment](https://patents.google.com/patent/EP3882231A1/en)
  demonstrates laboratory batch chemistry using phosgene generated from
  chloroform under irradiation, with NMR analysis of competing products.
  Commercial EC scale is OPEN. A purchased-phosgene variant could draw on
  `ethylene-glycol-1` and `phosgene-1`, but would require acid recovery or
  neutralisation and has weaker scale evidence.

## Proposed gate to gate

**ASSUMED** scope starts at receipt of EO (potentially from `ethylene-oxide-1`),
purchased CO₂ and catalyst makeup. Include continuous carbonation, gas
separation and recycle, vacuum purification, product testing and storage.
Dispatch on-spec EC to merchant customers or the methanolysis step in #894.
Exclude upstream feed production and downstream conversion.
`ethylene-glycol-1` hydrates EO directly and competes for feed. Neither it
nor `polycarbonate-1` consumes EC as currently configured.

No saleable co-product credited. Return recovered reactants internally.
Send the CO₂-rich purge and storage vents containing possible EO to treatment.
Count residual vent emissions, catalyst-bearing heavy ends, unrecovered
off-spec material and aqueous cleaning waste at the gate. Rates and treatment
consumables remain OPEN.

## Screening balance

Basis **1,000 kg contained EC** at dispatch (chosen basis). GC purity is
not a mass fraction. Gross shipment mass is OPEN. For C₂H₄O + CO₂ → C₃H₄O₃,
use **ASSUMED** rounded atomic masses C = 12, H = 1 and O = 16 kg/kmol.
Calculated molar masses are 44 + 44 = 88 kg/kmol.

Interpret the Example 1 outlet conversion to EC above as a molar yield on
EO charged. **ASSUMED** complete EC recovery, no net CO₂ loss and all EO
outside that yield leaving as unrecovered EO for treatment. This bounds the
EO loss case without assigning an unmeasured side-product distribution.

- Calculated EO incorporated and CO₂ purchased each equal 1,000 × 44 / 88 = 500 kg.
- Calculated purchased EO = 500 / 0.993 = 503.52 kg. EO to treatment = 503.52 − 500 = 3.52 kg.
- Calculated closure on reaction streams is 503.52 + 500 = 1,000 + 3.52 = **1,003.52 kg** each way, **0 kg** difference. Catalyst, cleaning and vent treatment balances remain OPEN.

## Before opening a process folder

Confirm a producer and operating site linking this route to merchant grade.
Resolve the patent yield denominator, EO recycle and side products, catalyst
losses, purification recovery and energy demand. Obtain a full release assay,
vent and waste analyses and a reviewed EO containment and relief basis.
**Keep P3** until isolated yield and treatment loads support a plant balance.
