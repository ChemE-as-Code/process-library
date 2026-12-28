# 2-Cyanoacrylate adhesive monomers

Recommend **ethyl 2-cyanoacrylate** for [#1416](https://github.com/ChemE-as-Code/process-library/issues/1416).
The open patent below follows this ester from both starting materials to crude monomer
and examines colour during purification. Keep methyl, butyl, allyl and methoxyethyl
as variants requiring separate volatility and stability data. The candidate ID
`cyanoacrylate-1` remains uncommitted. This P3 brief awaits review under #306 and
#174. Tier, grade, location, annual capacity and calculation maturity remain open.

## Coverage and gate

A check of `coverage.yaml` and process manifests found no producer of ethyl
cyanoacetate or the target monomer. The issue descriptions separate acrylic acid
(#475), ordinary acrylate esters (#1104) and polyacrylamide (#1146) from this
cyanoacetate condensation. Adhesive formulation (#1172) starts downstream.

Start with purchased liquid ethyl cyanoacetate and solid paraformaldehyde flakes
from `paraformaldehyde-1`. Its nominal 95 wt% grade in the coverage register
requires an assay and an impurity balance before use. Aqueous formalin from
`formaldehyde-1` is an upstream link or alternative with extra water to remove.
Confirm ester assay, acidity and moisture in both feeds.

Until a supplier model exists, flag purchased ethyl cyanoacetate as a background
inventory gap. A future entry would replace that purchase proxy with production
from chloroacetate (#911) via cyanation, acid recovery and esterification with
ethanol. Investigate `sodium-cyanide-1` (#936) separately from the potassium
route cited below. Cyanide waste treatment belongs upstream.

End at purified, stabilised liquid monomer sealed in its shipping container.
Include dry transfer, moisture exclusion during storage and filling, packaging,
and verification of acidic inhibitor against anionic polymerisation and radical
inhibitor against radical polymerisation. Set release limits for assay, residual
water, solvent, colour, both inhibitors and shelf life with a buyer. Exclude
distribution, compounding and cure.

## Ideal material balance

Basis is 1,000 kg of active monomer in shipped product, excluding additives and
container mass. Let M be CH₂=C(CN)CO₂C₂H₅ (C₆H₇NO₂). These formal steps
ignore end groups and do not require isolating M before oligomerisation.

- Knoevenagel condensation — NCCH₂CO₂C₂H₅ + CH₂O → M + H₂O
- Addition — n M → [–CH₂–C(CN)(CO₂C₂H₅)–]ₙ
- Thermal cracking — [–CH₂–C(CN)(CO₂C₂H₅)–]ₙ → n M

Using rounded atomic masses C 12.011, H 1.008, N 14.007 and O 15.999,
the extent is 1,000 / 125.127 kmol. Multiply by each molar mass in kg/kmol.

| Stream | Calculation | kg |
| --- | --- | ---: |
| Ethyl cyanoacetate (C₅H₇NO₂) | 1,000 × 113.116 / 125.127 | 904.010 |
| Formaldehyde equivalents | 1,000 × 30.026 / 125.127 | 239.964 |
| Condensation water | 1,000 × 18.015 / 125.127 | 143.974 |
| Monomer | 1,000 × 125.127 / 125.127 | 1,000.000 |

Closure error = |1,143.974 − 1,143.974| / 1,143.974 × 100 = 0.000%.
Complete conversion and recovery are **ASSUMED** solely for this theoretical
balance. Actual cracking yield and premature repolymerisation losses in the
condenser, still, lines and storage remain unknown.

## Route and evidence

[US 2013/0331598 A1](https://patents.google.com/patent/US20130331598A1/en),
Preparation Example 1 and stabiliser discussion, read in open HTML, provides a
laboratory comparison. A stirred toluene batch with piperidine receives ester
at 80–90 °C over one hour. Reflux removes condensation water azeotropically
over roughly six hours. Strip solvent before cracking the oligomer under vacuum.
The example uses 150–200 °C at 0.6 kPa and deliberately prolongs cracking to
study colour. Crude mass from this test cannot establish isolated yield.

Compare batch cracking on a dedicated train under proposed
[ADR 0035](../adr/0035-batch-processes-on-a-dedicated-train.md) with continuous
withdrawal to limit hot residence time. Obtain viscosity, fouling and cleaning
data before choosing a mode or recipe. Condense crude vapour and screen inhibited
vacuum distillation for finishing. Distillation pressure, temperature, cut
recoveries and storage inhibitor doses are unset. Consider chromatography or
crystallisation only if distillation misses an impurity limit. Carbonylation
remains a literature pointer without a comparable balance.

Both Ullmann references below were reported read in the issue or its comment.
Only those scope notes were consulted here. Use the chapters for orientation,
with independent open evidence required for model inputs.

- [Acrylic Acid and Derivatives](https://doi.org/10.1002/14356007.a01_161.pub4),
  pub4, 21 pp., 2-Cyanoacrylates, pp. 16–17. Ester family, route and finishing options.
- [Chloroacetic Acids](https://doi.org/10.1002/14356007.a06_537.pub3),
  pub3, 17 pp., §2.2 p. 3 and §2.6.3 p. 7. Potassium cyanide route to
  cyanoacetic acid and separate chloroacetate chemistry. Ethyl cyanoacetate
  production still needs its own reference.

Reuse only cited facts and original calculations and wording. No reproduction
of source illustrations, tables or proprietary data.

## Next review

After scope acceptance, request a block flow diagram with a stream register.
Show solvent recovery and purge, aqueous condensate treatment, vent capture,
still bottoms and polymer waste. Check reuse of decanting, vacuum and
condensation services. Quantify steam or hot oil, fuel, cooling, dry gas and
electricity per tonne once duties are known.

Seek normal-run conversion and selectivity per pass and overall, catalyst fate
and life, side reactions, cracking kinetics and a plant recovery benchmark.
Screen NRTL against measured water–toluene phase splits and vacuum VLE for
the ester and monomer. Check materials compatibility, polymerisation heat
release and plugging before equipment selection. Project updates and acceptance
remain with maintainers. No model or 3D work is authorised by this brief.
