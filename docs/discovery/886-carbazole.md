# Carbazole from coal-tar anthracene oil

**Unreviewed discovery brief for [#886](https://github.com/ChemE-as-Code/process-library/issues/886) under [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** No process ID is reserved. Calculation maturity and review are **not assessed**.

## Answer

- **Product:** dry carbazole crystals, 96 wt%, recovered from coal tar together with anthracene.
- **Reference route:** wash phenanthrene out of crude anthracene with a solvent, split anthracene from carbazole by vacuum distillation, then crystallise the carbazole cut.
- **Main result:** 1 t of contained carbazole needs **5.95 t of crude anthracene** and brings **about 1.30 t of contained anthracene** with it, at an **ASSUMED** anthracene purity of 96.0 wt% (the patent reports >96%). The carbazole yield is 76.4% (1, embodiment 1; balance below).
- **Deployment:** recovery from tar runs today. A plant in Anze, Shanxi, is reported at 1,200 t/a carbazole and 2,800 t/a anthracene, at full load since August 2023 (2). It uses distillation with *melt* crystallisation, and no yields were found for it.
- **Recommendation:** model carbazole and anthracene as one plant, not as two entries. The two share the feed, the wash and the column.

**Why the reference is not the Shanxi route.** The melt route has the better evidence of operation, but its sources give no recoveries, so it cannot carry a balance. The solvent route has a flow-by-flow example, and a later patent describes the same sequence at a Czech tar works (3, background). The column that separates the two products is common to both routes. Switch to melt crystallisation once a crystal yield per stage is available.

## Boundary and product

| Decision | Reference case |
| --- | --- |
| Product | Carbazole, C12H9N, CAS 86-74-8 (4), dry crystals. Embodiment 1 reports **96%**, used here as 96.0 wt%; the general text of the patent claims >96%. |
| Other grades | 90–99% on customer request at the Shanxi plant (2); 96.87 wt% in a German distillation patent (5); above 98 wt% in (3). Buyer specification is **OPEN**. |
| Battery-limit feed | Anthracene oil after primary tar distillation ([#1253](https://github.com/ChemE-as-Code/process-library/issues/1253)) |
| Balance feed | Crude anthracene with 26% anthracene, 22% carbazole and 35% phenanthrene (1, embodiment 1). The step from oil to crude anthracene has no paired data, see below. |
| Out | Carbazole, anthracene, phenanthrene-rich residue, column bottoms, drained oil |
| Outside | Coking, tar distillation, anthraquinone, N-alkylation, N-vinylation, dyes |
| Basis | 1 t of carbazole **contained** in the product, steady state |
| Capacity and site | **OPEN**. The patent example is 1,200 kg/h of feed, or 1,680 t/a of product at an **ASSUMED** 8,000 h/a. This is the same order as the Shanxi plant. |

```text
 anthracene oil (from tar distillation, #1253)
        |
 [cool, crystallise, centrifuge] ----> drained oil
        |
 crude anthracene
        |
 [solvent wash, crystallise, centrifuge] <---- light solvent
        |                    |                      ^
        | anthracene +       +--> liquor --> [solvent recovery 1] --> phenanthrene-rich residue
        | carbazole cake
        v
 [dissolve in heavy solvent]
        |
 [vacuum distillation] ----> bottoms, light vapour
     |              |
 overhead       side draw, 92% carbazole
     |              |
 [crystallise]  [crystallise]
     |   |          |   |
     |   +--liquor--|---+--> [solvent recovery 2] --> heavy solvent back,
     v              v                                 solids back to the wash
 ANTHRACENE     CARBAZOLE
```

## Routes and demonstrated scale

| Route | Evidence of scale | Use here |
| --- | --- | --- |
| **Solvent wash, vacuum distillation, crystallisation** | Example at 1,200 kg/h of feed (1); a university patent, so a running plant is not shown. A later patent describes the sequence at a Czech tar works, without capacity (3, background). | **Reference** |
| **Distillation, melt crystallisation, no solvent** | 1,200 t/a carbazole reported by regional press from the operator (2). Process description in (6). | Variant with the best deployment evidence |
| **Distillation first, then crystallisation from a polar solvent** | Example at 2,370 L/h of molten crude anthracene (5). Reported in industrial use in Germany (3, background). | Variant |
| **Solvents only** | Reported as the usual route in China around 2011. One unit processed 2,000 t/a of crude anthracene, with both products at about 90% (3, background). | Variant, lower grade |
| **DMF wash, distillation, second wash** | Examples at 900–1,100 kg/h of feed (3). No plant verified. | Cross-check for the yield |
| **Potassium hydroxide fusion** | Called the most generally accepted method in a patent filed in 1943 (7). No plant capacity or current use found. | Historical variant |
| **Synthesis from diphenylamine or 2-aminobiphenyl** | Laboratory reactors only (8, 9) | Variant without scale |

A second Chinese producer plans 2,000 t/a of carbazole with 5,000 t/a of anthraquinone from 200,000 t/a of anthracene oil (10). It was a project in the 2024 filing, not a running plant.

## Reported operation of the reference route

All values are from (1), embodiment 1, unless noted. Percentages are by mass.

1. **Wash.** Mix the feed with 1.5 parts of crude benzol at 60 °C, heat to 70 °C, cool to ambient and centrifuge. This gives 650 kg/h of anthracene and carbazole cake.
2. **Dissolve.** Melt the cake at about 180 °C with 0.5 parts of a solvent oil boiling near 200 °C. The solvent travels with the anthracene and keeps it from blocking the condenser.
3. **Distil.** Top pressure 20 mmHg, top 120–130 °C, bottom 240–278 °C, reflux ratio 2.5. The overhead carries the anthracene, and a side draw of 250 kg/h contains 92% carbazole.
4. **Crystallise carbazole.** Add 0.2 parts of solvent, cool to ambient and centrifuge. This gives 210 kg/h of 96% product.
5. **Crystallise anthracene.** The overhead gives 272 kg/h of refined anthracene at **>96%**. The example gives no exact assay.
6. **Recover solvents.** Two batch stills return both solvents. Solids from the second still go back to the wash.

## Balance per tonne of contained carbazole

Every flow is the patent flow divided by 210 × 0.96 = 201.6 kg/h.

**ASSUMED:**

- The feed rate excludes recycled solids.
- The anthracene product holds **96.0 wt%** anthracene. The patent reports only >96%, so 96.0 wt% is the lower limit of the reported range, not a measured assay. The anthracene contained in the product (1.295 t) is therefore a lower bound and its impurity mass (0.054 t) an upper bound. The product total of 1.349 t does not depend on this assumption.

**OPEN**, because the example does not report them: which constituents make up the impurity in each product (4% in carbazole, below 4% in anthracene), how the feed components divide among the outlets beyond the two product assays, and solvent losses and make-up. No value, zero included, is assigned to any of them.

| Item, t | Crude anthracene | Carbazole product | Anthracene product |
| --- | ---: | ---: | ---: |
| Carbazole | 1.310 | 1.000 | OPEN |
| Anthracene | 1.548 | OPEN | 1.295 (ASSUMED 96.0 wt%; reported >96%, so >1.295) |
| Phenanthrene and others | 3.095 | OPEN | OPEN |
| Impurities as one sum, product total less its main component | – | 0.042 | 0.054 (ASSUMED 96.0 wt%; reported >96%, so <0.054) |
| **Total** | **5.952** | **1.042** | **1.349** |

**Aggregate residual, a calculated difference:** 5.952 − 1.042 − 1.349 = **3.562 t**, or 60% of the feed (from unrounded flows). It is not a measured stream, so it does not show that the balance closes. It covers the phenanthrene fraction, bottoms, vapour and losses of feed material, less any solvent left in the products. Solvent leaving with the residues would come on top. Its composition and its split are **OPEN**.

By the same subtraction, 0.310 t of carbazole and 0.252 t of anthracene do not reach their own product. The anthracene figure rests on the ASSUMED 96.0 wt% and is an upper bound: with >96% it lies between 0.198 t (pure product) and 0.252 t. Part of each may sit in the other product as impurity, so these are not residue flows.

**Where the yield is lost:**

| Stage | Carbazole in, t | Out, t | Yield |
| --- | ---: | ---: | ---: |
| Feed to side draw (wash and column) | 1.310 | 1.141 | 87.1% |
| Side draw to product (crystallisation) | 1.141 | 1.000 | 87.7% |
| **Overall** | **1.310** | **1.000** | **76.4%** |

**Solvent circulation:** 8.9 t of crude benzol and about 2.4 t of solvent oil. Circulation is not consumption: the make-up is **OPEN**.

### What the patent data do and do not show

- **The yields are consistent.** The flows and the 96% assay reproduce the stated 76.4% for carbazole. For anthracene, the ASSUMED 96.0 wt% reproduces the stated 83.7%. This supports the assumption but does not replace an assay.
- **The column does not close.** Its feed is 970 kg/h, but the overhead and side draw add up to 670 kg/h. The other 300 kg/h (1.49 t per tonne) must be bottoms and light vapour, which the patent mentions without flows.
- **The recycle is unclear.** Carbazole in the crystallisation liquor goes back to the wash. At steady state it can leave only with the phenanthrene residue, the anthracene product, the bottoms or the vapour, so the destination of the 0.310 t is **OPEN**.
- **The general claim is higher.** The same patent claims a carbazole yield above 85% elsewhere in its text. The balance uses the example.

### Cross-check with a second flow sheet

The DMF route gives three examples (3). They report carbazole at >98% and anthracene at >96%. The table uses **ASSUMED** purities of 98.0 and 96.0 wt%, the lower limits, so the carbazole yields are lower bounds and the crude anthracene demands upper bounds.

| Example | Carbazole in feed | Yield | Crude anthracene, t per t | Contained anthracene as such, t per t | Dry flows, in / out, kg/h |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1 | 15% | 81.7% | 8.16 | 3.04 | 900 / 901 |
| 2 | 16% | 82.7% | 7.56 | 2.65 | 1,000 / 1,000 |
| 3 | 20% | 85.8% | 5.83 | 1.85 | 1,100 / 1,111 |

The yields sit 5 to 9 points above the reference. **The feed assay matters more than the route:** demand for crude anthracene ranges from 5.8 to 8.2 t, mainly because the carbazole content ranges from 15% to 22%.

### From anthracene oil to crude anthracene

- One analysed oil holds 7% anthracene, 25.1% phenanthrene and 3.3% carbazole (6, example). At that assay the balance needs **at least 39.7 t of oil**, with no carbazole lost to the drained oil. The real recovery is **OPEN**.
- This oil and the crude anthracene in (1) are not a pair. Matching the carbazole would leave anthracene recovery at only 56% of the carbazole recovery. Do not combine them into one yield.
- Anthracene oil is about 9% of the tar (11). The lower bound then means about 440 t of tar. At the 36.7 kg of tar per tonne of coke in `coke-oven-1`, that is about 12,000 t of coke. Tar supply limits this product.

## Variants with numbers

**Distillation first (5).** The first column takes 260 L/h of fluorene cut from 2,370 L/h of feed. The second receives the remaining 2,110 L/h plus 390 L/h of returned carbazole residues, and yields 320 L/h of phenanthrene, 1,070 L/h of anthracene and 730 L/h of carbazole cut. This leaves 380 L/h as net bottoms (our difference). It runs at 300 mbar with at least 60 trays and a reflux ratio of 20. The fractions have no assays, so no carbazole yield follows.

**Melt crystallisation (6).** Three stages on cooled plates, each sweating off about 10% of the crystals, lead to a mixture with 63% anthracene, 33% carbazole and 2% phenanthrene. Distillation then splits it. The patent claims less than half the energy of solvent crystallisation, without a measured figure.

**Potassium hydroxide fusion (7).**

- Reactions: C12H9N + KOH → C12H8NK + H2O, then water releases the carbazole again.
- The full-yield minimum is 0.336 t of KOH per tonne of carbazole. Example 1 charges 0.43 t of 95% KOH per tonne of carbazole fed. This is about 22% above the minimum by our arithmetic, against the 15% excess the patent states; it gives the carbazole content only as "about 21%".
- The patent says earlier fusion practice rarely converted more than 80% of the carbazole. Its own improvement strips the water with a little solvent at 230–235 °C.
- It reports no yield or purity for the released carbazole. Reuse of the dilute potash is **OPEN**.

**Synthesis.** C12H11N → C12H9N + H2 needs at least 1.012 t of diphenylamine and releases 12 kg of hydrogen.

- Over iridium and platinum at 450 °C, conversion is 38% and selectivity 87% (8). That is 1.16 t of diphenylamine if all unreacted feed is recycled.
- 2-Aminobiphenyl over chromia on alumina gives a 63% yield (9), or 1.61 t per tonne without recycle.
- These routes would free carbazole from the anthracene co-product. No source read here shows a plant.

## Co-products and allocation

This question stays open for any later entry. The [system model](../system-model.md) §2 sets the order.

1. **Subdivide** first. Carbazole crystallisation and its share of the solvent recovery belong to carbazole alone. The wash and the column are joint.
2. **Physical relationship.** Exergy applies if the products leave the separation in different thermodynamic states. This needs measured outlet states.
3. **Otherwise price ratio.** Mass allocation applies up to a ratio of 5, economic allocation above it. No comparable prices were sourced.

The status of phenanthrene decides much of the result. With allocation on total product mass, which needs no anthracene assay, carbazole carries 44% of the joint burden if phenanthrene is a residue. If 90% of the phenanthrene is sold at 95% grade, as the patent claims is possible, the share falls to 24%. The bottoms go to fuel-oil blending in the patent. Whether the drained oil returns to the tar works or is sold for carbon black is **OPEN**.

## Links to the library

- **[Anthracene (#743)](743-anthracene.md)** stops at a 79% anthracene concentrate and leaves carbazole in a mixed residue. This brief adds the anthracene and carbazole split, a carbazole grade and yield, and evidence of a running plant. Its 5 wt% carbazole in oil is an assumption; the oil analysed in (6) has 3.3%.
- **[Acridine (#744)](744-acridine.md)** strips acridine from the same oil before crystallisation and returns the carbazole with it. Neither balance here tracks acridine.
- **[`coke-oven-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/coke-oven-1/DESIGN.md)** supplies crude tar, modelled as naphthalene. It gives no carbazole figure, and nothing in the library distils the tar.
- **[`anthraquinone-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/anthraquinone-1/DESIGN.md)** starts from benzene and phthalic anhydride. Its uncovered anthracene variant would use the co-product of this plant.
- `chemicals/chemicals.yaml` has `coal-tar` but no `carbazole`, `anthracene` or `phenanthrene`.

## Open points

- **OPEN:** paired assays of oil, crude anthracene and drained oil from one plant.
- **OPEN:** flows and assays of column bottoms, vapour and phenanthrene residue.
- **OPEN:** exact assay of the anthracene product (reported only as >96%).
- **OPEN:** impurity distribution in both products, including residual solvent.
- **OPEN:** solvent losses and make-up, heat, vacuum, cooling and electricity.
- **OPEN:** stage yields and energy use of melt crystallisation at plant scale.
- **OPEN:** solid-liquid equilibrium of anthracene, carbazole and phenanthrene. The three form mixed crystals (12), so a simple eutectic model would mislead.
- **OPEN:** current world volume. Market reports were too inconsistent to use.
- **Not assessed:** toxicity and exposure (coal-tar aromatics, benzene in crude benzol, DMF), fire, and dust hazards.

**Next deliverable:** one plant stream sheet or environmental permit for a combined anthracene and carbazole unit, with feed assay, both product flows, residues and solvent make-up. The Shanxi plant is the first candidate.

## Source register

Patents were read as machine text or machine translation on Google Patents, not as page scans. Unless noted, no open licence was established, and facts are restated in our own words.

1. [CN101229988A](https://patents.google.com/patent/CN101229988A/en), Nanjing University, filed 2008. Description and embodiment 1. Basis of the balance. Product purities checked against the Chinese text: anthracene >96%, carbazole 96%.
2. [Linfen News, Yongxin Group](http://www.lfxww.com/2025/cjmyjj/2773549.html), 2025, in Chinese. Capacity, start-up dates, process type and grades, as told by the operator. No independent confirmation was found.
3. [CN102304013B](https://patents.google.com/patent/CN102304013B/en), Liaoning Institute of Science and Technology, filed 2011. Background on industrial practice (a secondary account) and examples 1–3.
4. [PubChem CID 6854](https://pubchem.ncbi.nlm.nih.gov/compound/6854). Identity only.
5. [DE19613497C1](https://patents.google.com/patent/DE19613497C1/en), distillation example. Product assay read in the family member [RU2185362C2](https://patents.google.com/patent/RU2185362C2/en), assigned to VFT AG.
6. [US20040068155A1](https://patents.google.com/patent/US20040068155A1/en), melt crystallisation, description and example.
7. [US2419969A](https://patents.google.com/patent/US2419969A/en), Koppers, filed 1943. Fusion practice and example 1.
8. [US5856516A](https://patents.google.com/patent/US5856516A/en), Bayer, example 4.
9. [US3085095A](https://patents.google.com/patent/US3085095A/en), example II.
10. [Yongdong Chemical, 2024 share-issue feasibility report](http://static.cninfo.com.cn/finalpage/2024-12-25/1222128776.PDF), in Chinese, project section. Public company filing.
11. [US3407209A](https://patents.google.com/patent/US3407209A/en), description. Share of anthracene oil in tar.
12. [US2885406A](https://patents.google.com/patent/US2885406A/en), Gesellschaft für Teerverwertung, filed 1956. Description, solidification behaviour.
13. [IUPAC/CIAAW abridged atomic weights](https://ciaaw.org/abridged-atomic-weights.htm). Molar masses for the stoichiometry: carbazole 167.211, diphenylamine 169.227 and KOH 56.105 g/mol.
14. [Ullmann's Carbazole](https://doi.org/10.1002/14356007.a05_059.pub2), licensed discovery pointer only. Not consulted, and no value taken from it.
