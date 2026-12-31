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

The Tier-0 dataset `ethylene-carbonate-ethylene-oxide-co2` in
`lci/open/chemicals-organics-b3.yaml` already covers this product and route
using stoichiometric inputs and **ASSUMED** selectivity of 1.0. This brief
adds a merchant grade target, a comparison with reported reactor flows
and a proposed purification and waste treatment boundary.

Both encyclopedia chapters remain **unread**. [Kirk-Othmer](https://doi.org/10.1002/0471238961)
lists the topic *Chloroformates and Carbonates* (chapter DOI, edition and sections
OPEN). [Ullmann, Chloroformic Esters, pub3](https://doi.org/10.1002/14356007.a06_559.pub3)
is a lead for the ester family. Neither supplies design data here.

## Route evidence

- **Selected, direct carbonation.** Ethylene oxide (EO) reacts with carbon
  dioxide without a stoichiometric salt or acid stream.
  [US 2025/0361220 A1, Example 1, ¶¶ 0112 and 0119](https://patents.justia.com/patent/20250361220)
  reports continuous operation for 180 days. Paragraph 0112 gives feeds of
  4,780 kg/h EO and 4,920 kg/h CO₂. Paragraph 0119 reports 8,930 kg/h EC at the third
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

The integrated `ethylene-glycol-1` plant makes EO from ethylene and hydrates
it directly. Its design rejects purchased EO, so it does not compete for
purchased EO. Neither it nor `polycarbonate-1` currently consumes EC.

The `omega` variant in `coverage.yaml` is a deployment lead for EC as an
intermediate in monoethylene glycol (MEG) production.
`processes/ethylene-glycol-1/DESIGN.md` (D-001, citing BREF §7.2.1.2.2)
identifies Shell OMEGA and similar routes in use outside the EU.
Deployment for isolated merchant-grade EC remains OPEN.

No saleable co-product credited. Return recovered reactants internally.
Send the CO₂-rich purge and storage vents containing possible EO to treatment.
Count residual vent emissions, catalyst-bearing heavy ends, unrecovered
off-spec material and aqueous cleaning waste at the gate. Rates and treatment
consumables remain OPEN.

## Screening balance

Basis **1,000 kg contained EC at the third reactor outlet** in Example 1.
GC purity is not a mass fraction. Purification recovery and gross shipment
mass remain OPEN. For C₂H₄O + CO₂ → C₃H₄O₃, use molar masses of 44.053,
44.009 and 88.062 kg/kmol respectively from the Tier-0 dataset above.

The apparent molar yield on EO fed is (8,930 / 88.062) / (4,780 / 44.053)
= **93.5%**, about 5.8 percentage points below the reported 99.3% conversion
to EC. The reported flows do not support using 99.3% as yield on EO fed.

| Reactant | Reported feed scaled by 1,000 / 8,930 (kg) | Incorporated in EC by stoichiometry (kg) | Unaccounted (kg equivalents) |
| --- | ---: | ---: | ---: |
| EO | 535.27 | 500.25 | 35.02 |
| CO₂ | 550.95 | 499.75 | 51.20 |

At displayed precision, 535.27 + 550.95 = 1,000 + 35.02 + 51.20 =
**1,086.22 kg**. Closure is by difference only. The residuals are unaccounted
feed equivalents, not measured losses or treatment loads. Allocation to
unreacted material, recycle, purge and side products remains OPEN.
Catalyst, cleaning and vent treatment balances also remain OPEN.

## Before opening a process folder

Confirm a producer and operating site linking this route to merchant grade.
Reconcile the patent conversion with the flow-based yield by checking the
conversion denominator, fresh versus recycled feeds and outlet analyses.
Quantify both reactant recycles, purge flows, side products, catalyst losses,
purification recovery and energy demand. Obtain a full release assay,
vent and waste analyses and a reviewed EO containment and relief basis.
**Keep P3** until isolated yield and treatment loads support a plant balance.
