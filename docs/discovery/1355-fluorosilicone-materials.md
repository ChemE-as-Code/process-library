# Fluorosilicone materials — unfilled gum

[Issue #1355](https://github.com/ChemE-as-Code/process-library/issues/1355) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306) · priority P3

**Unreviewed discovery brief.** No process ID is reserved. Calculation maturity and review are not assessed.

**Keep P3.** A merchant gum gives a measurable target, but deployment of the selected
route for that grade is unverified. The largest uncertainty in fresh monomer demand
is how much of the stripped material can return to polymerisation.

## Product gate

**ASSUMED functional unit** — 1 t (1,000 kg) of accepted, cooled, unfilled
fluorosilicone gum at the plant gate before packaging. Use Pureflon FSR-0101 as
the commercial benchmark [1, grade row]. The supplier reports molecular weight
50–70 in units of ten thousand (*calculated* range 500,000–700,000), vinyl
0.2–0.5 mol% and volatile matter below 1% [1]. The averaging convention,
vinyl denominator, volatile test and binding release tolerances are **OPEN**.

Target a poly(methyltrifluoropropylsiloxane) backbone with sparse methylvinylsiloxane
units (**ASSUMED**). The supplier groups this grade with homopolymers [1].
Confirm vinyl placement and comonomer identity before claiming equivalence.
The customer adds reinforcing silica, processing aids and curing agent and
then moulds and cures the compound. Exclude all these operations and masses.

## Route and boundary

- **Selected batch anionic ring opening.** Start with purchased dry
  cyclic trimer of methyl(3,3,3-trifluoropropyl)siloxane (fluorinated trimer) and
  methylvinylcyclotetrasiloxane. Use potassium hydroxide to generate initiating
  silanolate and an alcohol to limit chain length [2, polymerisation description].
  Select stearyl alcohol as chain stopper, no separate promoter and phosphoric
  acid for neutralisation (**ASSUMED**, compatibility and doses **OPEN**).
  Example 2 [2] reports neutralisation and devolatilisation. Batch size and
  demonstrated throughput **OPEN**. This route explicitly provides a vinyl feed.
- **Cationic ring opening** of the same fluorinated trimer is identified in
  [3, background]. It would require separate evidence for acid removal, chain
  control and vinyl incorporation. Demonstrated scale and grade yield **OPEN**.
- **Reactive extrusion** could replace the batch mixer. The supplier discusses
  this approach [1, description], but chemistry, residence time, production rate
  and assignment to this grade are **OPEN**.

After neutralisation, vacuum-strip the gum, condense residual trimer and
redistributed cyclic siloxanes, then cool and test the gum. Segregate condensate
until its composition and suitability for reuse are known. Track potassium
phosphates retained in gum or removed with residues, water, vacuum exhaust,
cleaning waste and rejected gum. Their partition and disposal routes are **OPEN**.
Heating, mixing, vacuum power and condenser and cooling duties are **OPEN**.

## Screening balance

Use a cyclic-feed-only balance. **ASSUMED** dry product with negligible
auxiliary and end-group mass, no off-spec gum, complete condensation and no
recycle credit. Both cyclic feeds contribute repeat units without a stoichiometric
by-product. Count unreacted rings and rings reformed by equilibration together
as a loss from saleable gum, even if initial ring opening is complete.

For net gum fraction y, gross feed F = 1,000/y and segregated cyclics
C = F − 1,000 (*calculated*, kg per functional unit).

| Net fraction (**ASSUMED**) | Fresh cyclic blend (*calculated*, kg) | Condensate to waste (*calculated*, kg) |
| --- | ---: | ---: |
| 0.80 | 1,250.0 | 250.0 |
| 0.90 reference | 1,111.1 | 111.1 |
| 0.95 | 1,052.6 | 52.6 |

Reference closure (*calculated*) is 1,111.1 kg in = 1,000 kg gum + 111.1 kg
cyclics out. If half the condensate is reusable (**ASSUMED**) at unchanged
yield, steady-state fresh feed falls to 1,055.6 kg and purge to 55.6 kg
(*calculated*). Measure vinyl enrichment in the purge before splitting fresh
feed between monomers.

## Upstream gaps and overlap

Outside the gate, platinum-catalysed addition of methyldichlorosilane to
3,3,3-trifluoropropene gives trifluoropropylmethyldichlorosilane [3, background].
Screen hydrolysis with HCl recovery, condensation, cracking and trimer
fractionation [2, cyclic preparation]. The library's `methylchlorosilanes-1`
includes MeHSiCl₂ in the direct-process mixture. Verify recovery and purity
from light ends before treating it as available. Trifluoropropene supply,
fluorinated chlorosilane synthesis, hydrolysis yields, acid handling, purified
trimer and vinyl cyclic supply remain **OPEN** library links.

[Dimethylsiloxane intermediates](1706-dimethylsiloxane-intermediates.md)
covers nonfluorinated cyclics. [Silicone polymers](1237-silicone-polymers.md)
targets PDMS fluid. Both offer separation or finishing analogies only.
[Fluoropolymers](1004-fluoropolymers.md) targets PTFE from tetrafluoroethylene,
a different feed and backbone.

**Before opening a folder**, obtain a lot specification and analysis, evidence
linking a production line and capacity to the grade, a complete charge sheet,
mixing and temperature history, measured cyclic speciation and recycle limits,
and a batch balance including utilities, emissions and waste treatment.

## Source register

1. [Hangzhou Fine Fluorotech, Pureflon FVMQ](https://www.fluorotech.com.cn/p52.html),
   description and FSR-0101 entry.
2. [US4317899A](https://patents.google.com/patent/US4317899A/en),
   [alternate record](https://patents.justia.com/patent/4317899), description
   and Example 2. Indexed excerpts only. Direct Justia access returned a
   challenge. Full example and recipe verification **OPEN**.
3. [US6291623B1](https://patents.google.com/patent/US6291623B1),
   background discussion of conventional trifluoropropyl silicones.
