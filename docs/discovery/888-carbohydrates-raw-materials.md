# Carbohydrates as organic raw materials

[Issue #888](https://github.com/ChemE-as-Code/process-library/issues/888) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
**Unreviewed discovery brief · P3 · no process ID reserved** · calculation maturity *not assessed*

## Existing coverage

| Part of the carbohydrate chain | Library scope |
| --- | --- |
| Primary isolation | [#725](725-native-starch-extraction.md) separates native maize starch. [#1160](1160-sugar.md) recovers crystalline white sugar from beet. |
| Starch conversion | [#727](727-starch-dextrins.md) makes yellow dextrin. [#729](729-glucose-syrup-dextrose.md) hydrolyses starch to glucose syrup with crystalline dextrose as a finishing option. |
| Glucose upgrading | [#730](730-high-fructose-syrup.md) isomerises glucose to make HFCS. [#702](702-sorbitol.md) hydrogenates glucose and stops at sorbitol solution or powder. |
| Fermentation | `lactic-acid-1` and `l-lysine-1` use glucose for lactic acid and feed lysine. `bioethanol-1` converts dry-ground maize to fuel ethanol. |
| Acid conversion | [#1639](1639-levulinic-acid.md) converts cellulose-rich waste fibre to levulinic acid. |

The gap downstream of #702 is the conversion of a polyol to a cyclic diol for polymers.

## Scale and selection

Roquette announced an operating isosorbide unit at Lestrem, France, with 20,000 tonnes of capacity [1].
Roquette's patent [2] demonstrates sorbitol dehydration on a **1 kg syrup charge** followed by
distillation and recrystallisation. The industrial route uses acid under vacuum to remove two molecules of water from sorbitol [4].
Deployment of that specific purification sequence at Lestrem and actual annual output are **OPEN**.

**Select isosorbide by sorbitol dehydration.** The functional unit is **1 t of high-purity
isosorbide pellets at the pelletiser outlet**, using POLYSORB PA [3] as the commercial grade target.

Receive aqueous sorbitol and concentrated sulfuric acid. Heat under vacuum to remove feed and
reaction water, neutralise with aqueous caustic, then distil under vacuum. Crystallise the distillate
from 2-propanol, centrifuge, wash and dry [2]. Recover solvent internally and pelletise the dry
product (**ASSUMED**). Send condensate, still bottoms and stripped mother-liquor purge to external
treatment. Exclude feed manufacture, utility generation and distribution, waste treatment,
packaging, shipping and polymerisation.

## Material balance

Successive ring closures each release water. Sorbitan represents all monoanhydrides here.

- C₆H₁₄O₆ → C₆H₁₂O₅ + H₂O
- C₆H₁₂O₅ → C₆H₁₀O₄ + H₂O
- H₂SO₄ + 2 NaOH → Na₂SO₄ + 2 H₂O

Use the patent's 70 wt% solids syrup, 7 g concentrated acid per kg syrup and 50 wt% caustic [2].
**ASSUMED** pure sorbitol solids, neat acid equivalent and stoichiometric neutralisation.
Use integer atomic masses (**ASSUMED** approximation). For a screening case, **ASSUMED**
complete first dehydration, 90 mol% second dehydration and 95% recovery of formed isosorbide
as pure dry pellets. These splits illustrate separate reaction and isolation losses.

Per tonne, sorbitol charge *n* = 1,000/(146 × 0.90 × 0.95) kmol and acid charge
*a* = 0.007 × 182*n*/0.70 kg (*calculated*). All rows use unrounded intermediates.

| External stream | kg/t pellets | Basis |
| --- | ---: | --- |
| Sorbitol syrup in | 2,082.8 | *calculated* 182*n*/0.70, including 1,458.0 kg sorbitol |
| Sulfuric acid in | 14.6 | *calculated* *a* |
| Caustic solution in | 23.8 | *calculated* 160*a*/98 |
| Pellets out | 1,000.0 | *calculated* 146 × 0.90 × 0.95 × *n* |
| Water of dehydration out | 274.0 | *calculated* 18 × (1 + 0.90) × *n* |
| Other condensate out | 642.1 | *calculated* syrup water plus caustic carrier and neutralisation water, 0.30 × 182*n*/0.70 + (80 + 36)*a*/98 |
| Sorbitan in bottoms | 131.4 | *calculated* 164 × 0.10 × *n* |
| Sodium sulfate in bottoms | 21.1 | *calculated* 142*a*/98 |
| Isosorbide in purge | 52.6 | *calculated* 1,000 × 0.05/0.95 |
| Solvent makeup and matching loss | 0.0 each | **ASSUMED** complete recovery |

Inputs and outputs each total **2,121.2 kg/t** (*calculated*). Dry residues, complete water
collection and no further degradation are **ASSUMED**. The calculated purge carries no sales credit.

## Energy basis

**OPEN** per tonne of pellets. The patent gives vacuum conditions but no integrated utility balance.
The evaporators and condensers handle 916.1 kg water/t (*calculated* from both water rows).
Account separately for heating and distilling organics, solvent recovery, crystalliser cooling,
drying, vacuum power and pelletising before estimating purchased heat and electricity.

## Library links

| Upstream supply | Connection |
| --- | --- |
| [Sorbitol #702](702-sorbitol.md) | Match the liquid option on contained sorbitol. Use `lci/open/chemicals-organics-b3.yaml` → `sorbitol-glucose-hydrogenation` per kg dry equivalent pending a foreground model. |
| [Glucose syrup #729](729-glucose-syrup-dextrose.md) | Supplies glucose to #702. The sorbitol proxy already consumes glucose from `lci/open/chemicals-feeds-c1.yaml` → `glucose-corn-wet-milling`. Avoid a second glucose charge. |

## Open points

Keep P3 pending confirmation of the plant separation train, grade-specific throughput and utility
meters. Obtain syrup impurity assays, monoanhydride and heavy-end yields, solvent losses and wet
purge analyses. Check pellet assay, colour and moisture against customer limits before claiming
grade compliance.

## Source register

1. Roquette, [Lestrem unit announcement via Renewable Carbon News](https://renewable-carbon.eu/news/roquette-reinforces-its-position-as-world-leader-in-isosorbide/). Producer copyright, no open licence identified. Site, status and capacity facts only.
2. Roquette Frères, [US 2016/0083310 A1](https://patents.google.com/patent/US20160083310A1/en), isosorbide preparation for stability testing. Public patent disclosure, no reuse or patent licence assumed. Experimental charge and operation facts only.
3. Roquette Frères, [POLYSORB isosorbide technical data sheet, January 2018](https://marketplace.chemsec.org/Document?id=3176). Manufacturer copyright, no open licence identified. Grade identity, form and application only.
4. [Isosorbide: Recent advances in catalytic production](https://www.sciencedirect.com/science/article/pii/S2468823119305024), industrial route overview. Publisher copyright, no open licence assumed. Qualitative route identification only.
