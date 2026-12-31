# Toluenediamine from mixed dinitrotoluene

[Issue #1368](https://github.com/ChemE-as-Code/process-library/issues/1368) ·
[Coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[Parent #306](https://github.com/ChemE-as-Code/process-library/issues/306)

**P3 · unreviewed · maturity not assessed · no process ID reserved.**
Discovery priority pending qualification. Commercial deployment of the full selected configuration is unverified.

## Product and decision

The functional unit is **1,000 kg of isolated molten meta-toluenediamine (TDA) at the plant gate**.
Use the 80:20 ratio of 2,4-TDA to 2,6-TDA (A, Example 1). The mass basis is ASSUMED.
On an ASSUMED dry, impurity-free basis that gives 800 kg and 200 kg respectively.
The ratio applies only within the meta fraction. The vicinal or ortho cut contains
2,3-TDA and 3,4-TDA (B). It has a potential outlet in polyol manufacture (C).
Buyer limits on cross-contamination, water, toluidines and residual nitro compounds are OPEN.

**Proposal for maintainer decision — no new entry for now.**
The integrated [tdi-1 design](https://github.com/ChemE-as-Code/process-library/blob/main/processes/tdi-1/DESIGN.md)
(D-005 and D-006) already produces molten TDA internally for phosgenation.
It lumps the meta isomers, tracks a separate vicinal lump and sends the lights to incineration.
A second model would duplicate that train without demonstrating a merchant specification.
Revisit a split when measured cut recoveries and an independent consumer justify it.

## Boundary and route evidence

Purchase washed mixed dinitrotoluene (DNT) and hydrogen. Exclude toluene nitration,
acid recovery and downstream TDI manufacture. Include hydrogenation, gas and catalyst
separation, recycle and product purification. Send aqueous condensate to treatment,
purge and heavy residue to controlled disposal. Utilities, catalyst makeup and purge
rates are OPEN.

| Hydrogenation variant | Scale and evidence |
| --- | --- |
| Selected nickel slurry loop with circulating aqueous TDA and catalyst clarification | A (Example 1, paragraph [0047]) reports that the reactor ran at 7.5 t/h molten DNT feed for 3 months without notable interruption, then another 3 months under the same conditions. Catalyst performance showed no notable decline over the 6 months. Plant identity OPEN. |
| Stirred-tank slurry reactor | A (Example 2) demonstrates operation at 5 t/h DNT feed for 3 months. |
| Solvent-free nickel/palladium monolith with hydrogen recycle | D simulates a 1 m³ bed. Demonstrated scale OPEN. |

### Dedicated purification

The proposed sequence follows D-005 with separate recovery of the vicinal fraction (B).

1. Dehydrate the clarified liquid. Collect reaction water with volatile ammonia and some toluidine.
2. Strip lights and vicinal TDA from the meta-rich stream under vacuum. Separate volatile impurities from the ortho cut before considering sale. Keep it as residue until qualified.
3. Vacuum-distil the meta blend overhead and withdraw high-boiling tar from the bottom.
4. Only for a pure 2,4 grade, add a dedicated 2,4/2,6 separation and account for the 2,6-rich reject. Method, equilibrium data, purity and recovery are OPEN.

## Calculated screening balance

All DNT isomers follow the same ideal reduction.

**C₇H₆N₂O₄ + 6 H₂ → C₇H₁₀N₂ + 4 H₂O**

Use ASSUMED rounded atomic masses C 12, H 1, N 14 and O 16 in kg/kmol.
Thus 182 kg DNT plus 12 kg hydrogen gives 122 kg TDA and 72 kg water.
ASSUME complete reduction, no gas losses and a crude TDA pool of
1,000 + 50 + 10 = 1,060 kg. Assign 50 kg to recovered vicinals and
10 kg to TDA retained in tar. This implies a calculated isolated yield of
1,000 / 1,060 = 94.34% of theoretical total diamine. Tar is modelled solely
as lost TDA equivalent. Actual heavy-product chemistry and light by-product yields are OPEN.

The ASSUMED 50 kg vicinal cut represents 50 / 1,060 ≈ 4.7% of crude TDA.
This is consistent in scale with the approximately 5% other DNT isomers in
the feed (A, Example 1). Actual vicinal recovery remains OPEN.

| Flow | Calculation | kg in | kg out |
| --- | --- | ---: | ---: |
| Mixed DNT | 1,060 × 182 / 122 | 1,581.31 | |
| Net hydrogen | 1,060 × 12 / 122 | 104.26 | |
| Isolated meta blend | Functional unit | | 1,000.00 |
| Vicinal TDA | ASSUMED | | 50.00 |
| Tar | ASSUMED | | 10.00 |
| Reaction water | 1,060 × 72 / 122 | | 625.57 |
| **Total** | | **1,685.57** | **1,685.57** |

Reaction water is 625.57 / 1,000 ≈ **0.626 kg/kg isolated TDA**, below the
[tdi-1 README](https://github.com/ChemE-as-Code/process-library/blob/main/processes/tdi-1/README.md)
(hydrogenation water comparison, 0.65 kg/kg). D-006 includes side reactions
and different residue losses. The ideal calculation excludes water added with catalyst.

## Design hazards

The [tdi-1 reaction file](https://github.com/ChemE-as-Code/process-library/blob/main/processes/tdi-1/process/reactions.yaml)
(Heats comment, citing LVOC BREF §10.2.2.1.2) reports approximately −1,100 kJ/mol DNT.
Use this secondary estimate only for screening. Provide continuous heat removal.
A controls residual DNT through catalyst addition. If activity or hydrogen transfer falls
while feed continues, nitroaromatics can accumulate and release heat rapidly when
reduction resumes. Review feed isolation on loss of cooling or hydrogen uptake.
Safe inventory and relief basis are OPEN. The 2,4 component can penetrate skin
and poses a cancer hazard (E). Use closed sampling and contained melt transfer.

## Library interfaces

The hydrogen entry in `lci/mappings.yaml` points to the Atlas hydrogen market
(`markets/hydrogen.yaml`). Check delivery pressure and purity from `hydrogen-1`
or `hydrogen-pem-electrolysis-1`. No dedicated DNT supplier, DNT or TDA mapping,
or standalone DNT or TDA inventory in `lci/open/` was found. Purchased DNT remains
an OPEN upstream burden. The process manifests identify `tdi-1` as the internal
consumer. [polyurethane-recycling-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/polyurethane-recycling-1/DESIGN.md)
could supply recovered TDA from TDI-based foam via lower-phase hydrolysis.
Compatibility with the selected grade remains OPEN. No external TDA offtake or ortho co-product credit is assumed.

## Source register

Read the linked repository passages and the following public excerpts.

- A — [EP2571844B1](https://patents.google.com/patent/EP2571844B1/en), Example 1 (loop reactor, feed composition, catalyst dosing, clarifier overflow and run duration [0047]) and Example 2 (stirred tank).
- B — [EP1706370A1](https://patents.google.com/patent/EP1706370A1/en), description of distillative recovery and preferred vicinal compositions.
- C — [US4397966A](https://patents.google.com/patent/US4397966A/en), description of vicinal initiator mixtures for alkoxylation.
- D — [EP0978505B1](https://patents.google.com/patent/EP0978505B1/en), example 1, bed construction and simulation basis.
- E — [ICSC 0582](https://www.inchem.org/documents/icsc/icsc/eics0582.htm), classification and routes of exposure.

The BREF was consulted indirectly through the library. Neither encyclopedia chapter
was read or used for design values.
