# Olefin metathesis for propylene from ethylene and 2-butene

[Issue #1373](https://github.com/ChemE-as-Code/process-library/issues/1373) ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · **P3**.
No process ID reserved. Calculation maturity and review **not assessed**.

## Route screen

| Route to propylene | Evidence of scale | Decision |
| --- | --- | --- |
| Cross-metathesis of ethylene and supplied normal butenes | [BASF Financial Report 2004, p. 41, Port Arthur investment paragraph](https://www.basf.com/dam/jcr%3A4f47b436-637a-3eca-87dd-57b6c34df32f/BASF_Financial_Report_2004.pdf#page=41) records commercial metathesis unit startup. [Lummus, Haldia announcement, opening and OCT description](https://www.lummustechnology.com/news/haldia-selects-multiple-lummus-technologies-for-indias-first-on-purpose-propylene-plant-and-largest-cumene-and-phenol-plant) identifies the propylene route and a further licence selection. | Select olefins conversion technology (OCT) with a prepared C4 feed. Site-specific feed assays and throughput are **OPEN**. |
| Butene self-metathesis without fresh ethylene | Commercial propylene capacity **OPEN** | Exclude. Pure 2-butene exchanges identical fragments. A mixed 1-/2-butene feed can give propylene paired with pentene and needs a C5 outlet. |
| Ethylene dimerisation followed by OCT | Integrated propylene capacity **OPEN** | Defer. Making the butene on site adds a reactor and changes the fresh ethylene requirement. |

The [KFUPM thesis, OCT discussion around Fig. 2.1, PDF p. 38](https://eprints.kfupm.edu.sa/id/eprint/138946/1/Thesis_Tazul_Metathesis_of_Butene_to_produce_propylene_over_mesoporous_tungsten_oxide_catalyst.pdf#page=38)
reports 37 licensed OCT units. This historical count includes licences regardless of startup status.

The issue’s Kirk-Othmer *Metathesis* and [Ullmann’s *Propene*, pub3, §3.3.2](https://doi.org/10.1002/14356007.a22_211.pub3)
are leads only. The TOYO Korea OCT page returned a verification challenge, so its unit references remain **OPEN**.

## Product and process boundary

Count propylene contained in the recovered C3 stream. Start with delivered ethylene
and treated raffinate represented by 2-butene. Leave cracking, diene removal,
isobutene removal and any upstream isomerisation outside. Obtain limits for
residual butadiene, isobutene and water before accepting a raffinate assay (**OPEN**).
Check C4 availability after [butadiene-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/butadiene-1)
and competing withdrawal of [1-butene-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/1-butene-1).

Include mixing, metathesis, ethylene recovery and C3/C4 fractionation.
Return recovered ethylene and unreacted 2-butene separately to the mixer.
Remove heavies before C4 recycle. Stop at the C3 draw, feed purges and
heavy outlet. Further propane/propylene splitting, product polishing and
off-site purge treatment are outside. The KFUPM thesis describes polymer-grade
OCT propylene, but the grade at this C3 draw remains **OPEN**.

## Screening balance

Use **1 t of recovered propylene** at steady state as the comparison basis.
[KFUPM thesis, OCT discussion, PDF p. 38](https://eprints.kfupm.edu.sa/id/eprint/138946/1/Thesis_Tazul_Metathesis_of_Butene_to_produce_propylene_over_mesoporous_tungsten_oxide_catalyst.pdf#page=38)
reports that OCT converts more than 60% of the butene per pass with
propylene selectivity above 90%. It also notes that 2-butene isomerises
in the reactor. Use the reported lower bounds of **60% conversion** and
**90% selectivity** for the screening balance.

For C₂H₄ + C₄H₈ → 2 C₃H₆, counting CH₂ groups gives one third of product
mass from ethylene and two thirds from 2-butene. The following modelling
choices are **ASSUMED**.

- Treat 90% of converted 2-butene as entering the main reaction. Represent
  the remaining 10% as a mass-conserving heavy olefin lump (2 C₄H₈ → C₈H₁₆)
  without sales credit. By-product species and their split are **OPEN**.
- Charge twice the ethylene consumed to illustrate excess ethylene and a 50%
  ethylene conversion. Recover all propylene as an upper bound. Recycle 90%
  of each unreacted feed and purge the balance to illustrate impurity control.

Once-through propylene yield relative to the theoretical yield on inlet
2-butene is 0.60 × 0.90 = **54%**. Thus reactor 2-butene feed is
(2/3)/0.54 t and ethylene feed is 2 × (1/3) t. Fresh makeup equals
reactor feed less recycle. All entries below are derived in tonnes per basis.

| Feed | Reactor inlet | Reacted | Recycle | Purge | Fresh |
| --- | ---: | ---: | ---: | ---: | ---: |
| Ethylene | 0.66667 | 0.33333 | 0.30000 | 0.03333 | 0.36667 |
| 2-Butene | 1.23457 | 0.74074 | 0.44444 | 0.04938 | 0.79012 |

Heavy coproduct = 0.10 × 0.74074 = **0.07407 t**. On the external boundary,
fresh feed totals **1.15679 t**. Outputs are 1 t propylene + 0.07407 t
heavies + 0.08272 t combined purge = **1.15679 t** (rounded after summing).
The **0.74444 t** internal recycle cancels from both sides.

## Qualification and priority

Keep **P3**. Commercial deployment supports the route choice. Qualification
still needs a matched feed assay, by-product identities and split,
column recoveries, purge destinations and utility duties at a stated product purity.

This brief addresses the existing [coverage.yaml](https://github.com/ChemE-as-Code/process-library/blob/main/coverage.yaml)
variant `metathesis` under `propylene-pdh` through primary C3 recovery.
Compare [propylene-pdh-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/propylene-pdh-1),
[mto-olefins-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/mto-olefins-1)
and [refinery propylene recovery](1673-refinery-propylene-recovery.md)
only after aligning product purity and downstream fractionation duties.
