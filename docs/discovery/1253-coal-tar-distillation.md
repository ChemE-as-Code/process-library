---
stage: design-brief/v1
issue: 1253
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: out-of-taxonomy
family_note: coal tar processing
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: present
---
# Coal tar distillation and pitch

**Unreviewed discovery brief** · [#1253](https://github.com/ChemE-as-Code/process-library/issues/1253) · [Coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174) · [Parent #306](https://github.com/ChemE-as-Code/process-library/issues/306) · P3.
Calculation maturity not assessed. No process ID reserved.

## Reference case and gate

Select continuous primary vacuum distillation of high-temperature coke-oven tar.
Koppers reports transferring production from Stickney to its Nyborg, Denmark,
tar distillery [K]. This establishes commercial operation. The precise column
configuration, feed assay and grade at Nyborg remain OPEN. The design below
uses the generic coke-oven route [C, pp. 19, 64].

**Functional unit** — process one tonne (1,000 kg) of dry crude tar contained
in the wet delivery, retaining all products together. Coke making and gas
treatment are upstream. `coke-oven-1` carries tar as pure naphthalene, a
bookkeeping proxy unsuitable as an assay [N, library links].

Receive and decant the tar, complete dewatering in a column, heat and fractionate
in the main and side columns, condense the oils and withdraw hot pitch. Send
separated water to wastewater treatment. Include vacuum generation, heat
recovery and vent collection. Stop before oil work-up, blending or pitch finishing.

Target normal pitch with a **110 °C softening point** for binder manufacture
[C, pp. 64–65]. Distilling further changes both bottom yield and grade.
[Prebaked anodes](1106-prebaked-carbon-anodes.md) may require closer to
115 °C [C, p. 65]. Confirm the test method, quinoline insolubles and coking
value before matching either that outlet or [graphite electrodes](1124-graphite-electrodes.md).
Electrode manufacture and pitch upgrading are outside.

## Joint material balance

Screening scenario, **ASSUMED** dry basis for the ranges in [C, p. 19].
Use range midpoints except for the linked naphthalene case and the low end
of the heavy cut. All conversions are *calculated* as kg per functional unit.
Feed moisture W is OPEN in kg per tonne dry. Assume complete water separation
and no added stripping water or solids purge.

| Outlet | kg | Basis |
| --- | ---: | --- |
| Light oil | 7.5 | Midpoint of 0.5–1% |
| Carbolic oil | 25 | Midpoint of 2–3% |
| Naphthalene oil | 109 | 10.9% [N], within 10–12% |
| Methylnaphthalene oil | 25 | Midpoint of 2–3% |
| Wash oil / creosote feed | 75 | Midpoint of 7–8% |
| Fluorene oil | 25 | Midpoint of 2–3% |
| Anthracene oil | 200 | 20% from 20–30% |
| Residue pitch | 533.5 | Calculated by difference |
| Separated water | W | Same W as delivered |
| Gas or loss | 0 | ASSUMED for closure only, measurement OPEN |

Oil total = 7.5 + 25 + 109 + 25 + 75 + 25 + 200 = **466.5 kg**.
Pitch = 1,000 − 466.5 = **533.5 kg**, or 53.35%, within the 50–60%
range for this softening point [C, p. 64]. Wet closure error =
(1,000 + W − 466.5 − 533.5 − W − 0) / (1,000 + W) = **0%** by construction.
At the heavy-cut midpoint, another 50 kg of oil would reduce pitch to
483.5 kg, below that range. The ranges cannot be selected independently.

### Downstream interfaces

- [Naphthalene](1098-naphthalene.md) implies 1,365.2 / 12,514 ≈ 10.9%
  oil per tar [N, Back to tar and coke]. Its 82.5% assay [N, feed table]
  exceeds the general 60–65% in [I, p. 29, footnote 41]. Verify enrichment
  before connecting the streams. Refining stays outside.
- [Anthracene](743-anthracene.md) and [carbazole](886-carbazole.md) use
  about 9% of tar for a 300–350 °C cut [A]. The 330–380 °C cut here
  [C, p. 19] overlaps only partly. Neither yield determines the other.
  Require a boiling curve and component recoveries before routing oil to
  those plants or [acridine](744-acridine.md). Count no isolated solids here.
- Tar acid and [tar base recovery](1227-quinoline-isoquinoline.md) follow
  oil separation. Wash oil can enter creosote blending alongside spent
  recovery oils [I, p. 29]. Blending and carbon black production stay outside.

## Utilities and allocation

[L, Table 7] gives 0.025 kg natural gas per 2 kg tar. **ASSUMED** equivalent
dry feed and gas LHV of 50 MJ/kg as in [N, upstream tar distillation].
Calculated fuel input = 0.025 / 2 × 1,000 × 50 = **625 MJ/t**, or
0.625 GJ/t (rounded to 0.6 GJ/t in [N]). Apply once to the whole train.
Furnace efficiency, delivered heat, steam balance and electricity for
pumps, cooling and vacuum are OPEN.

Apply [system model §2](../system-model.md) in order.

1. Subdivide separately metered duties. The common heater and fractionation
   remain joint. Exclude waste water and losses from product shares.
2. Check physical exergy first for hot pitch and condensed cuts leaving
   separation in different states. Outlet states and mixture properties
   are OPEN. Use exergy for any steam export. The slate includes chemical
   intermediates, so fuel LHV cannot represent all products.
3. Only if no clear physical relationship applies, compare same-market
   prices per kg (OPEN). Light oil is 0.75% calculated, below the 1%
   comparison threshold. Above a highest-to-lowest ratio of 5 use economic
   shares, otherwise mass. Under economic allocation an unpriced minor cut
   gets zero weight. No shares assigned here.
4. No recovered CO₂ product crosses this gate.
5. Check for an overriding published sector rule and document any deviation.
   Applicability OPEN.

## Emissions and hazards

Track PAH-bearing fume, particles and VOCs from unloading, tank breathing,
heating and cooling. Include vent capture and treatment, overfill protection
and local exhaust [I, pp. 6–7]. Request separate benzo[a]pyrene measurements
in vapour, particles and wastewater. Fugitive and stack factors, capture
efficiency and water contamination are OPEN. The closure assumption cannot
serve as an emissions estimate.

Assess inhalation and skin exposure to tar, phenols and bases, including
chronic cancer risk from pitch contact [I, p. 12]. Fire and explosion
scenarios [I, p. 12], hot pitch burns and water flashing in hot equipment
need a site hazard review (OPEN).

## Source record

Accessed 2026-12-30. External works are treated as copyrighted with no
redistribution licence assumed. Only facts and original calculations are used.

- [K] [Koppers quarterly filing](https://investors.koppers.com/static-files/001de4b7-8634-4179-bc9b-c5b66f4d3710#page=7), Stickney Shutdown paragraph, indexed excerpt on production transfer.
- [C] [IEA Clean Coal Centre, CCC/98](https://www.sustainable-carbon.org/wp-content/uploads/dlm_uploads/reports/coalproperties/premium-carbon-products-and-organic-chemicals-from-coal-ccc-98.pdf), p. 19 multi-column cuts and §6.1 pp. 64–65 on vacuum operation, residue and binder use.
- [L] [Oak Ridge National Laboratory, Pub151996](https://info.ornl.gov/sites/publications/Files/Pub151996.pdf), Table 7, input masses only.
- [I] [IFC EHS guidelines](https://www.ifc.org/content/dam/ifc/doc/2000/2007-large-vol-inorganic-compounds-coaltar-ehs-guidelines-en.pdf), pp. 6–7, 12 and 29 on emissions, exposure and oil processing.
- [N] and [A] are the linked library naphthalene and anthracene briefs
  (CC BY 4.0), respectively the feed, tar and utility calculations and
  the feed row citing patent source 2. Other linked briefs were read for interfaces.

## Tier 1 gaps and next step

OPEN for Tier 1 are a matched wet feed assay, simultaneous cut masses and
compositions, pitch specification, measured losses, utility meters, emissions
and allocation evidence.

**Next step** — reconcile one public operating campaign with a reported
pitch softening point against the joint table, replacing the residual pitch
calculation with measured bottoms and reporting the resulting imbalance.
