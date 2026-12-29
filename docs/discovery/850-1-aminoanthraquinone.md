# 1-Aminoanthraquinone from anthraquinone by nitration and sulfide reduction

[Issue #850](https://github.com/ChemE-as-Code/process-library/issues/850) · P3 ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174)

Unreviewed discovery brief. No process ID is reserved. Calculation maturity and review: **not assessed**.

**Recommendation: do not model the dye family as one process. Create one entry for 1-aminoanthraquinone, made from anthraquinone by nitration, purification of the 1-nitro compound and reduction with sodium sulfide.** The feed is the product of `anthraquinone-1`. A Chinese environmental report gives acid, solvent, wastewater and residue figures for a designed plant on this route, but withholds its anthraquinone charge and full balance.

Numbers in parentheses such as (1) point to the [sources](#sources). **ASSUMED** marks a choice or estimate without a source, **OPEN** a missing value, and *Calculated* a value derived here.

## Reference product

1-Aminoanthraquinone (C14H9NO2, 223.23 g/mol, CAS 82-45-1) is an intermediate for disperse, reactive and vat dyes (1, p. 158). Zhejiang Ensheng uses it for Disperse Red 60 and bromamine acid, and planned to sell the rest (1, p. 3 and Section 1.2.3).

The reference grade is **dry powder, at least 98.5 wt%**. This is the grade Ensheng's bromamine acid unit takes as feed (1, Table 3.2-3), and patents reach the same figure (5, Example 4). A merchant sales specification is **OPEN**.

A dye is not chosen because each is a small-volume product with its own recipe. An anthraquinone sulfonic acid is not chosen because the 1-isomer needs mercury (see below).

## Routes and demonstrated scale

| Route | Demonstrated scale | Process evidence | Verdict |
| --- | --- | --- | --- |
| **Nitration of anthraquinone, purification, reduction with sodium sulfide** | Ensheng: 2,826 t/a designed, but not proven in operation (see the caveat) | Plant streams (1); nitration (3), purification (4, 6) and reduction (5) in patents | ***Selected*** |
| Same nitration, then ammonia under pressure | No plant size found. A 2023 paper calls it the route industry prefers (7, Section 1) | 97% of theory in a batch at 170 °C and about 100 atm, 20 mol ammonia per mol (8, col. 3, ll. 41–49); 93% in a continuous run (8, col. 4, Example 7) | *Variant*. No sulfur salts, but the ammonium nitrite formed can decompose explosively (7, Section 1) |
| Same nitration, then catalytic hydrogenation | None found | 23 parts of 97% product from 27 parts of 97% feed over palladium in anisole at 130 °C (9, Example 3), or 96.6% (*calculated*) | *Variant*. Lowest salt load. Needs a clean nitro compound and a solvent loop |
| Sulfonation to the 1-sulfonic acid with mercury, then ammonia | Former conventional route, no plant size found (5, background; 10, background) | Not collected | *Rejected*. Mercury catalyst; historical |
| 1-Nitronaphthalene to 5-nitro-1,4-naphthoquinone, then butadiene and reduction | None found | Patent only (11) | *Rejected*. No open plant data, and it bypasses anthraquinone |

**Caveat on scale.** The 2,826 t/a is a design figure. Ensheng's February 2023 report still listed the unit as under construction, with no accepted capacity and no output in 2020 (2, Table 3.1-2). Whether it runs today is **OPEN**.

Qianjiang Qingqiao Chemical has an *existing* 1,000 t/a unit. In June 2024 it announced an upgrade at unchanged capacity (12). The notice does not name the route, and the full report could not be read. So the product is made at 1,000 t/a, but **no operating plant is confirmed on the selected route**.

**Conflict between sources.** The paper says industry prefers ammonia (7), while the only plant with open data uses sulfide (1). The choice here follows the data, not a claim about market share.

## What it adds to the library

`coverage.yaml` and `chemicals.yaml` have no entry for 1-aminoanthraquinone or 1-nitroanthraquinone. The entry would be a direct user of `anthraquinone-1`, which stops at the dried quinone.

| Feed | Library source | Note |
| --- | --- | --- |
| Anthraquinone | `anthraquinone-1`, 2,500 t/a | At the capacity below and the working charge of 1.19 kg/kg, about 48% of its output (*calculated*) |
| Nitric acid | `nitric-acid-concentrated-1`, 608 kg/h of solution | Fits a concentrated acid; `nitric-acid-1` makes 60 wt% |
| Sulfuric acid | `sulfuric-acid-1` | 98.5 wt% |
| Dimethylformamide (DMF) | `dmf-1` | Make-up only |
| Sodium sulfide, dichloroethane | No process folder found | Gap in the inventory |

## Boundary

| Item | Basis | Status |
| --- | --- | --- |
| Functional unit | 1 kg of dry 1-aminoanthraquinone, 98.5 wt% (4.412 mol) at the plant gate | Choice made here |
| Scale | 1,000 t/a, the size of the Qianjiang unit (12) | **ASSUMED** |
| Batch size | 932 kg of product, 3,031 batches a year at 2,826 t/a | *Calculated* from (1, Tables 4.11-7 and 4.11-9) |
| Site | Beside an anthraquinone plant | **ASSUMED** |
| Inside | Nitration, spent acid separation, solvent recovery, washing, purification, DMF recovery, reduction, filtration, drying, vent treatment | Choice made here |
| Outside, but counted | Spent acid, sulfite liquor, wastewater and distillation residue, each as a stream to treatment or recovery | Choice made here |
| Outside | Anthraquinone and other feeds, bromamine acid, dyes | Choice made here |
| Steam, power, cooling | No open figure found | **OPEN** |

### Process steps

1. **Nitration.** Anthraquinone reacts with nitric and sulfuric acid in dichloroethane (1, Section 4.11.6). Without a solvent, a patent holds it at 50 °C for 15 h (3, col. 4, ll. 39–44). By-products are the 2-nitro and several dinitro compounds.
2. **Spent acid and solvent.** The acid layer is drawn off. The rest is neutralised and the solvent distilled back. The crude nitro cake is filtered, washed and dried (1, Sections 4.11.5–4.11.6).
3. **Purification.** DMF dissolves the by-products and is then distilled for reuse (1, Table 4.11-5). A patent alternative dissolves the dinitro compounds in hot sodium sulfite solution (4).
4. **Reduction.** Aqueous sulfide converts the nitro group at about 95 °C (5, col. 7, ll. 16–33).
5. **Filtration and drying.** The filtrate goes to thiosulfate recovery (1, Section 4.11.6.2).

The report names 1,1-dichloroethane throughout. A producer's patent for the same step uses 1,2-dichloroethane (13). Which isomer is used is **OPEN**.

## Balance per kilogram

### Stoichiometry

*Calculated* from formula masses, for 0.985 kg of contained product at 100% yield:

| Step | Reaction | Theoretical need |
| --- | --- | --- |
| Nitration | C14H8O2 + HNO3 → C14H7NO4 + H2O | 0.919 kg anthraquinone, 0.278 kg nitric acid |
| Reduction to sulfite | C14H7NO4 + Na2S + H2O → C14H9NO2 + Na2SO3 | 0.344 kg sodium sulfide; leaves 0.556 kg sulfite |
| Reduction to thiosulfate | 4 C14H7NO4 + 6 Na2S + 7 H2O → 4 C14H9NO2 + 3 Na2S2O3 + 6 NaOH | 0.517 kg sodium sulfide; leaves 0.523 kg thiosulfate and 0.265 kg caustic |

The patent states the second basis, 1.5 mol of sulfide per nitro group (5, col. 3, ll. 62–64). The plant report describes the liquor as sulfite.

### Yield

| Evidence | Basis | Yield, mol% | Anthraquinone, kg/kg |
| --- | --- | ---: | ---: |
| Isolated, whole chain with sulfite purification: 100 parts anthraquinone to 70 parts of 90% product (4, col. 2, ll. 15–30) | Charged | 58.8 | 1.56 |
| Isolated, nitration and DMF wash only: 20.8 parts to 11 parts of 95–96% 1-nitro compound (6, col. 3, ll. 26–39) | Charged | 41.5 | 2.21 before reduction losses |
| Best steps combined, see below | Charged | 77.0 | 1.19 |
| Plant limit from its nitric acid use, see below | **Converted only** | at least 74.9 | at most 1.23 converted |
| Plant feed charge | Charged | **OPEN** | **OPEN** |

All yields are *calculated* from the masses in the sources.

- **Best steps combined.** Nitration gives 80.7 mol% of the 1-isomer, from the composition in (3, Table 1, Example 1), if no organic matter is lost (**ASSUMED**). Purification keeps 96.1% (4, col. 2, Example 2) and reduction 99.3% (5, col. 7, ll. 31–33). This is a composite of three patents, not a demonstrated yield.
- **Plant limit, on converted anthraquinone only.** The plant consumes 1.336 mol of nitric acid per mol of product. Each converted anthraquinone takes at least one, so at most 1.336 mol, or 1.23 kg per kg of product, is converted. The yield on converted anthraquinone is therefore at least 1/1.336, or 74.9%. This trusts the report's figures and takes its product as 98.5 wt%.
- **What the limit does not show.** Unconverted anthraquinone takes up no nitric acid, so the limit says nothing about it. The charge can exceed 1.23 kg/kg, and the yield on charged anthraquinone can be below 74.9%. The report gives neither the conversion nor any recovery of unconverted anthraquinone, so the plant's charge stays **OPEN**.

**The working value is 77% on charged anthraquinone, or 1.19 kg charged per kg.** It is a patent composite and an **ASSUMED** design case, not an estimate of the plant's charge. In this case 1.18 kg/kg is converted, which is below the 1.23 kg/kg limit. That does not confirm the charge. The open DMF wash gives a far lower yield.

### Balance of the working case

| Per kg of product | In, kg | Out, kg |
| --- | ---: | ---: |
| **Nitration** | | |
| Anthraquinone | 1.193 | 0.012 |
| Nitric acid, consumed only | 0.415 | |
| 1-Nitroanthraquinone | | 1.171 |
| 2-Nitroanthraquinone | | 0.033 |
| Dinitroanthraquinones | | 0.272 |
| Water formed | | 0.119 |
| **Total** | **1.607** | **1.607** |

Of the 1.489 kg of crude, 1.126 kg reaches the reduction as 1-nitroanthraquinone. The other **0.363 kg of nitro compounds and anthraquinone** is rejected in purification, for burning or recovery. Some of it would stay in the product as impurity.

The mass closes because nitric acid was set from the product composition. It does not show that a plant performs this way. The plant reports less nitric acid consumed, 0.371 kg/kg, so it probably forms fewer dinitro compounds per kg of product. This says nothing about its conversion or its anthraquinone charge.

### Plant loads from the environmental report

*Calculated* by dividing the annual figures in (1, Tables 4.11-4 to 4.11-9) by 2,826 t/a. They are design figures, not measurements.

| Item | t/a | kg per kg product |
| --- | ---: | ---: |
| Nitric acid charged | 1,210 | 0.428 |
| of which consumed | 1,050 | 0.371 |
| Sulfuric acid charged | 2,162 | 0.765 |
| Dichloroethane charged / lost | 3,541 / 77.8 | 1.253 / 0.028 |
| DMF charged / lost | 5,206 / 113.8 | 1.842 / 0.040 |
| **Spent acid**, 80% sulfuric and 6.6% nitric acid | 2,433 | 0.861 |
| **Sulfite liquor**, 10.8% sodium sulfite and 2.3% sodium sulfide | 14,649 | 5.18 |
| **Wastewater** from washing the crude, to biological treatment | 7,862 | 2.78 |
| Chemical oxygen demand in that wastewater, 95,146 mg/l | 748 | 0.265 |
| Organic halogen in that wastewater, 1,726 mg/l | 13.6 | 0.0048 |
| **DMF distillation residue**, to incineration | 593 | 0.210 |

The last two concentrations were converted at 1 kg/l (**ASSUMED**).

**Salt load.** The sulfite liquor carries 0.560 kg of sodium sulfite and 0.119 kg of sodium sulfide per kg, **0.68 kg of inorganic salt** in total. The spent acid adds 0.689 kg of sulfuric acid. The report sends it to ammonium sulfate recovery, which would give about 0.93 kg of ammonium sulfate and use 0.25 kg of ammonia (*calculated*, including the ammonia for the nitric acid). Salt from neutralising the crude is not given and is **OPEN**.

**Sodium sulfide charge.** The liquor accounts for 0.47 kg/kg, or 1.35 mol per mol of product (*calculated*). The patent example used more: 2.9 mol of sodium hydrosulfide per mol (5, col. 7, Example 4).

### Figures that exceed theory or do not fit

- **Sulfite, 0.7% above theory.** The plant liquor holds 0.560 kg/kg against 0.556 kg/kg. That is within the rounding of the 10.8%, and dinitro compounds would add a little.
- **Sulfide below the patent's minimum.** The 1.35 mol/mol is less than the 1.5 mol needed for thiosulfate. It fits only if sulfite is the product, as the report says. Fresh sulfide use should be checked before design.
- **Crude mass above mononitration.** In (4, Example 1), 100 parts of anthraquinone give 123 parts of crude, while full conversion to the mononitro compound gives 121.6. Dinitro compounds explain this, since full dinitration gives 143.2.
- **"Sodium sulphite" as the reducing agent.** The same example prints sulphite for the step that forms the amine. Sulfide is more likely, as sulfite was used just before without reducing the nitro group. This reading is **ASSUMED**; the masses are not affected.
- **Round shares.** Exactly 10% of the plant's sulfuric acid is listed as reacted. This looks like a design allowance.

### Acid use without a solvent

In (3, Example 1), each kg of anthraquinone meets 4.43 kg of sulfuric and 3.03 kg of nitric acid, both as 100% acid. Only about 11% of that nitric acid reacts (*calculated*). The patent reuses the filtrate and recovers 70–96% of the acid (3, col. 3, ll. 53–63). The solvent route therefore starts with far less acid, at the cost of chlorinated solvent losses.

## Hazards

- **Nitration.** Concentrated nitric acid is in contact with organic solids and solvent. No open calorimetry was found; the runaway limit is **OPEN**.
- **Hydrogen sulfide.** Warm sulfide solution can release it, so the patent keeps the feed below 90 °C and preferably below 35 °C (5, col. 3, ll. 51–54). Acid must not reach the sulfide liquor.
- **Solvents.** The report lists dichloroethane and DMF vapours as the main air emissions, with nitrogen oxides (1, Table 4.11-6).
- **Ammonia variant.** Ammonium nitrite is the main concern (7).

## Open questions

1. The anthraquinone charge, conversion, recovery of unconverted anthraquinone and yield of a running plant. The Qianjiang report (12) is the first place to look.
2. Whether the Ensheng unit has started, and which route the Qianjiang unit uses.
3. Yield of the DMF purification at plant scale. The open example loses about half of the 1-nitro compound.
4. Fate of the dinitro compounds: residue, or feed for diaminoanthraquinones.
5. Steam and power, mainly for recovering solvent, DMF and salts.
6. Merchant specification, with limits for 2-amino and diamino compounds.
7. Whether spent acid is regenerated or turned into ammonium sulfate.
8. Patent status, which was not analysed.

## What an entry would still need

- **Tier 1:** a sourced or agreed yield; a balance with both solvent loops; a treatment choice for each waste stream; `chemicals.yaml` entries for 1-aminoanthraquinone and 1-nitroanthraquinone.
- **Tier 2:** a batch recipe on a dedicated train; solubilities in DMF; heats of nitration and reduction; energy for the distillations; suppliers for sodium sulfide and dichloroethane.

**Next step:** obtain the public Qianjiang report and settle the yield, then draw the block flow diagram. Bromamine acid would be a sensible second entry, fed by this one.

## Sources

Only facts are used, restated in our own form; no text, table or figure is reproduced. The Chinese documents were read in the original. Column and line references were checked on page scans for (3), (4), (5), (6) and (8), and can be off by a line or two; the other patents were read as Google Patents text.

| No. | Source | Read | Reuse |
| --- | --- | --- | --- |
| 1 | Zhejiang Ensheng Dyestuff Chemical, [Environmental impact report, 9,000 t/a anthraquinone dyes upgrade](https://zjjcmspublic.oss-cn-hangzhou-zwynet-d01-a.internet.cloud.zj.gov.cn/jcms_files/jcms1/web1756/site/attach/-1/1901281141474857067.pdf), January 2019 (Chinese) | Section 4.11, printed pp. 158–163; Table 3.2-3. Recipe and full balance are withheld in the public version | Published by a provincial authority, no licence stated; facts only |
| 2 | Same company, [Environmental impact report, 4,000 t/a bromamine acid](https://zjjcmspublic.oss-cn-hangzhou-zwynet-d01-a.internet.cloud.zj.gov.cn/jcms_files/jcms1/web3001/site/attach/0/92e4ec3d8e09494bb5ed7a880280401b.pdf), February 2023 (Chinese) | Table 3.1-2, printed p. 37 | As (1) |
| 3 | [US 4,289,706 A, Method for producing 1-nitroanthraquinone](https://patents.google.com/patent/US4289706A/en), 1981 | Description, Examples 1–8, Table 1 (cols. 3–8) | Public patent; facts only |
| 4 | Sandoz, [US 3,798,244 A, 1-Nitroanthraquinone substantially free from dinitroanthraquinone](https://patents.google.com/patent/US3798244A/en), 1974 | Examples 1–3 (col. 2) | Public patent; facts only |
| 5 | Sumitomo Chemical, [US 4,407,756 A, Process for producing aminoanthraquinone](https://patents.google.com/patent/US4407756A/en), 1983 | Description, Examples 1–7 (cols. 3–8) | Public patent; facts only |
| 6 | BASF, [US 3,766,222 A, Manufacture of 1-nitroanthraquinone](https://patents.google.com/patent/US3766222A/en), 1973 | Examples 1–3 (cols. 3–4) | Public patent; facts only |
| 7 | Zhou et al., [Synthesis of 1-aminoanthraquinone via high-temperature ammonolysis using continuous flow](https://doi.org/10.3390/molecules28114314), Molecules 28 (2023) 4314 | Section 1 | CC BY 4.0; facts only |
| 8 | Bayer, [US 3,933,867 A, Process for the preparation of 1-aminoanthraquinone](https://patents.google.com/patent/US3933867A/en), 1976 | Examples 1–7 (cols. 3–4) | Public patent; facts only |
| 9 | [US 3,966,774 A, Process for the production of amino-anthraquinone](https://patents.google.com/patent/US3966774A/en), 1976 | Examples 1–3 | Public patent; facts only |
| 10 | [US 4,054,586 A, 1-Aminoanthraquinone having high purity](https://patents.google.com/patent/US4054586A/en), 1977 | Background | Public patent; facts only |
| 11 | [US 4,840,749 A, Process for production of 1-aminoanthraquinone](https://patents.google.com/patent/US4840749A/en), 1989 | Abstract and background | Public patent; facts only |
| 12 | Qianjiang municipal government, [first public notice, 1,000 t/a 1-aminoanthraquinone upgrade](https://www.hbqj.gov.cn/xxgk/xxgkml/szfxxgkml/gysyjs/hjbh/jsxmhjyxpjgs/202406/t20240604_5226044.html), 4 June 2024 (Chinese) | Project description. The linked report was not read | Government notice, no licence stated; facts only |
| 13 | Jiangsu Yabang Dyestuff, [CN 102557956 A, Production process of high-purity 1-nitroanthraquinone](https://patents.google.com/patent/CN102557956A/en), 2012 | Description, Examples 1–4 | Public patent; facts only |
| 14 | Ullmann's Encyclopedia, [Anthraquinone Dyes and Intermediates](https://doi.org/10.1002/14356007.a02_355) | Scope pointer from #850 only; not accessed, no values used | Licensed; not used |
| 15 | This library: `coverage.yaml`, `chemicals.yaml` and the process folders named above | December 2026 | CC BY 4.0 |
