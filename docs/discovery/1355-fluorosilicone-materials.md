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

- **Selected batch anionic ring opening.** Keep batch as the engineering
  reference because Example 3 [2, col. 12] documents the charge, drying,
  vinyl feed and finishing endpoint. It combines fluorinated trimer
  (methyl(3,3,3-trifluoropropyl)siloxane cyclic trimer), methylvinyl cyclic
  tetramer and a fluorinated silanol stopper (0.49 parts by weight). After drying, sodium
  fluorosilanolate catalyses polymerisation at 140 °C. Silyl phosphate
  neutralises the catalyst before devolatilisation at 150–160 °C to
  0.8 ± 0.5% volatiles. The upper end exceeds the benchmark limit.
  Example 1 [2, cols. 11–12] uses octadecanol (stearyl alcohol) as stopper,
  methylvinyl cyclic trimer and sodium hydroxide. Both examples use sodium
  catalysts and silyl phosphate. Neither uses potassium catalysts or free
  phosphoric acid.
- **Cationic ring opening** of the same fluorinated trimer is identified in
  [3, background]. It would require separate evidence for acid removal, chain
  control and vinyl incorporation. Demonstrated scale and grade yield **OPEN**.
- **Reactive extrusion** is the likely commercial route. The supplier
  promotes it as superior to tank reactors and says it can produce any of
  its fluorosilicone polymer types this way [1]. FSR-0101 is probably
  not made by the selected batch route, although the supplier does not
  identify the grade’s production line.

The patent gives 50–2,000 ppm for an alcohol stopper and at least 10 ppm
(preferably 20–50 ppm) for basic catalyst [2, col. 9]. It describes
polymerisation at 120–180 °C for 5 min to 4 h and stripping at 150 °C
for at least 1 h [2, col. 10]. The grade-specific recipe remains **OPEN**.

After neutralisation, vacuum-strip the gum, condense residual trimer and
redistributed cyclic siloxanes, then cool and test the gum. Segregate condensate
until its composition and suitability for reuse are known. Track sodium and
phosphate residues retained in gum or removed with residues, water, vacuum exhaust,
cleaning waste and rejected gum. Their partition and disposal routes are **OPEN**.
Heating, mixing, vacuum power and condenser and cooling duties are **OPEN**.

## Screening balance

The patent reports at most 5% volatiles/cyclics in the equilibration
mixture [2, col. 7] and 2.0–3.6% volatiles before stripping [2, Table 1].
Table 1 measures weight loss at 135 °C under vacuum for 45 min in
Example 1. Use its highest result (3.6%, composition A) as a conservative
reference for finishing.
**ASSUMED** for screening, apply these fractions to the Example 3 blend
and remove all volatiles as cyclics. This dry-gum approximation overstates
removal if residual volatiles remain. Neglect auxiliary and end-group mass,
rejects and vent losses, and give no recycle credit.

Example 3 [2, col. 12] removes 25 of 500 parts fluorinated trimer under
nitrogen at 120–140 °C to bring moisture below 10 ppm before polymerisation.
Assuming the charge retains all 1.43 parts of vinyl
tetramer, 476.43 parts cyclics enter polymerisation. For dry gum
fraction y of that feed, reactor feed F = 1,000/y, drying condensate
D = F × 25/476.43 and finishing condensate C = F − 1,000.
Fresh charge is F + D. All masses below are *calculated* kg per tonne of gum.

| y (**ASSUMED**) | Fresh charge | Drying trimer D | Reactor feed F | Finishing cyclics C |
| --- | ---: | ---: | ---: | ---: |
| 0.950 | 1,107.87 | 55.24 | 1,052.63 | 52.63 |
| 0.964 reference | 1,091.78 | 54.43 | 1,037.34 | 37.34 |
| 0.980 | 1,073.95 | 53.54 | 1,020.41 | 20.41 |

At reference conditions, 1,091.78 kg in gives 1,000 kg gum and 91.78 kg
combined condensate (*calculated* before rounding). If half of each stream
can return at unchanged yield (**ASSUMED**), steady-state fresh charge
falls to 1,045.89 kg and purge to 45.89 kg (*calculated*). Check moisture
in the drying stream and vinyl enrichment in finishing cyclics before reuse.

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
   reactive extrusion versus tank reactors and FSR-0101 grade row.
2. [US4317899A, USPTO page scans](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4317899),
   col. 7 (equilibration), cols. 9–10 (doses and conditions), Example 1
   and Table 1 (cols. 11–12), Example 3 (col. 12). Example 2 (col. 12)
   measures weight loss under wet nitrogen at 350°.
3. [US6291623B1](https://patents.google.com/patent/US6291623B1),
   background discussion of conventional trifluoropropyl silicones.
