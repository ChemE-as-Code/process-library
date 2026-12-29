# Cyclododecanol/cyclododecanone mixture from cyclododecatriene

**Unreviewed discovery brief · P3** for [#938](https://github.com/ChemE-as-Code/process-library/issues/938)
and [coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174).
No process ID is reserved. Maturity and review status: **not assessed**.

**Recommendation.** Model the molten **cyclododecanol/cyclododecanone mixture** (KA) as a defined intermediate,
made from purchased 1,5,9-cyclododecatriene (CDT) in two stages: hydrogenation to cyclododecane, then air
oxidation in the presence of boric acid, with hydrolysis and distillation.

- **One entry can feed two chains.** The mixture is the feed `dodecanedioic-acid-1` lacks, and the
  precursor of the laurolactam that `polyamide-12-1` buys.
- **A BASF patent calls this the common industrial route** [5, col. 1 ll. 28–38]. No plant capacity for it
  was found.
- **The feed need is about 948 kg CDT and 35 kg hydrogen per tonne** of mixture (*calculated* from one
  continuous laboratory run [1, Example 7, run 9]), before distillation losses.
- **The recycle dominates the plant.** At 10.9 % conversion per pass, 8.0 t of cyclododecane return per
  tonne of product. Losing 1 % of that recycle would raise the CDT need by 8 %.
- **Boron circulates; it is not consumed.** About 271 kg of boric acid go round per tonne. The purge is the
  main unknown on the waste side.

Numbers in square brackets point to the [source register](#source-register). *Calculated* marks our
arithmetic, **ASSUMED** our own choices and **OPEN** missing data. Column and line numbers are the printed ones.

## Product, functional unit and plant gate

| Item | Proposed basis | Status |
| --- | --- | --- |
| Product | KA: 86.4 wt% cyclododecanol (CAS 1724-39-6), 13.6 wt% cyclododecanone (CAS 830-13-7) | *Calculated* from run 9 of [1]. INVISTA gives 80–90 % alcohol and 10–20 % ketone for the known process [6, ¶0003] |
| Functional unit | 1 t of alcohol plus ketone, counted as pure | **ASSUMED** |
| Residual cyclododecane | At most 1 wt% | **ASSUMED**, to match the limit assumed in [12] |
| Acids, esters, boron, colour | No limit found | **OPEN** |
| Plant gate | Molten mixture at 90–95 °C under nitrogen | Temperature from the feed basis of [12]; nitrogen **ASSUMED** |
| Feed | Liquid CDT, 99.8 % by gas chromatography, 96.0 % *cis,trans,trans* isomer | The hydrogenation feed of [3, Example 1, col. 5 ll. 41–45]. A commercial specification is **OPEN** |

**Why the mixture and not pure cyclododecanol?** The mixture is what the oxidation makes, and both large uses
can start from it. We found no public tonnage or industrial specification for the pure alcohol, only
laboratory-chemical listings. Hydrogenating the ketone to give pure alcohol stays a variant: it would take
1.5 kg of hydrogen per tonne of mixture (*calculated*, one mole per mole of ketone). The ketone is
demonstrably a merchant product: BASF sold it to outside customers for laurolactam, musk fragrances and
UV stabilisers [8].

**Why start at CDT and not at cyclododecane?** No library entry makes either. Starting at CDT leaves only one
upstream gap, [#939](https://github.com/ChemE-as-Code/process-library/issues/939), and it follows D-002 of [12],
which wants both hydrocarbon stages in one entry. The hydrogenation is simple and well documented [3]. CDT
production stays with #939. **A person should confirm this boundary.**

## Library overlap

Checked on 2026-12-29 in this checkout. The live state of the issues was not checked.

| Entry | Finding |
| --- | --- |
| `coverage.yaml` | No entry for KA, cyclododecane, CDT or laurolactam. The `dodecanedioic-acid` entry names a variant that runs from CDT, but its process covers only the last stage |
| `chemicals/chemicals.yaml` | Has `cyclododecanol`, `cyclododecanone` and `laurolactam`. Lacks cyclododecane, CDT and boric acid |
| [dodecanedioic-acid-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/dodecanedioic-acid-1/DESIGN.md) | **Direct customer.** Names KA from #938 as a library gap and takes 868 kg/t |
| [polyamide-12-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/polyamide-12-1/DESIGN.md) | Takes purified laurolactam "at the #938 battery limit". **This brief does not reach that limit** (see below) |
| [cyclohexanone-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/cyclohexanone-1), [caprolactam-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/caprolactam-1) | The C6 analogues of the ketone and lactam stages. No shared stream |
| [hydrogen-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hydrogen-1) | Possible hydrogen supplier. Purity and pressure fit not assessed |
| [Boric acid brief](772-boric-acid.md) | Possible source of the boron make-up |
| [adipic-acid-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/adipic-acid-1) | Possible nitrous oxide source for the alternative route |

**Does the product meet the dodecanedioic acid feed?** In composition, nearly. That brief assumes 80/20 wt%
alcohol/ketone; this basis gives 86.4/13.6.

- The feed mass is unchanged at about 869 kg/t acid (*calculated*), because the two molar masses are close.
- The extra alcohol raises the oxidant demand of the nitric acid stage by about 1.6 % (*calculated*).
- More ketone is possible. Run 8 of [1] gives 83/17 wt% (*calculated*), and cobalt moves the split further,
  with 70 mol% selectivity to alcohol and 20 mol% to ketone [1, Example 5].
- Whether the cyclododecane limit can be met by distillation, and which acids and esters are tolerable, is **OPEN**.

**What remains before laurolactam?** Three stages: dehydrogenation of the alcohol, oximation of the ketone, and
Beckmann rearrangement with lactam purification. None is inside this boundary, so `polyamide-12-1` still has no
supplier. At 100 % yield a tonne of laurolactam needs 933 kg of the mixture (*calculated*). The dehydrogenation
would release 9.4 kg of hydrogen per tonne of mixture, 27 % of what the first stage consumes (*calculated*).
**A person should decide** whether laurolactam gets its own issue; #938 now names both products.

## Routes and demonstrated scale

| Route | Demonstrated scale found | Data found | Decision |
| --- | --- | --- | --- |
| **CDT to cyclododecane; air oxidation with boric acid; hydrolysis** | Industrial: "common industrial process" according to a competitor's patent [5, col. 1 ll. 28–38]; also described as the known route in [6, ¶0003]. **Capacity of any plant: OPEN** | Nine continuous laboratory runs with conversion and selectivity, five of them with by-products [1]; boron loop [4]; hydrogenation [3] | **Reference case** |
| CDT with nitrous oxide to cyclododecadienone, then hydrogenation to the ketone | Commercial: BASF, Ludwigshafen, started in 2009. About 30 kt/a **for cyclododecanone and cyclopentanone together** [9]. BASF announced its closure for the first half of 2025 [8]; completion not verified | Continuous laboratory run: 2000 g/h CDT, 280 °C, 100 bar, 95 % selectivity [7, Example 7, col. 18]; about 10 % conversion per pass (*calculated*) | Variant. Gives ketone, not the mixture |
| CDT to cyclododecene, then nitrous oxide | **OPEN** | Same patent family [5] | Not selected |
| CDT epoxidation with oxygen, then hydrogenation to the alcohol | Laboratory: 40.5 g batches. Selectivity 91–96 % at 81–92 % conversion [6, Examples 1–4] | No plant data | Variant. No cyclododecane or boron loop, but pure oxygen over a hydrocarbon at 100–115 °C |
| CDT epoxidation with a peroxide | The #938 cross-reference reports a recent commercial start with *tert*-butyl hydroperoxide. **No open source read here confirms it: OPEN** | None | Watch: it could displace the reference case |
| Photonitrosation of cyclododecane | The #938 cross-reference reports one producer. Open source: **OPEN** | None | Bypasses this product |

**Why the boric acid route?** It is the only one that makes the alcohol-rich mixture directly, is described as
industrial, and has an open product slate with a measured material balance. Its weaknesses are known: low conversion,
large recycles and boron waste that is hard to dispose of [5, col. 1 ll. 41–62]. **It is an established
route, not the best available one.** The nitrous oxide route avoids the boron loop and its waste, but **not** the low
conversion or the large recycle. It also depends on a neighbour's off-gas: BASF announced the end of adipic acid
and cyclododecanone at Ludwigshafen together [8].

In BASF's continuous run, 209 g/h of dienone from 2000 g/h of CDT at 95 % selectivity is 10 % conversion per pass
(*calculated*), close to the 10.9 % of the reference case. The unreacted CDT is distilled off and recycled [7,
Example 7]: about 8.4 t per tonne of ketone (*calculated*, quantitative hydrogenation **ASSUMED**), against 8.0 t
of cyclododecane in the reference case. Of the nitrous oxide fed, 76 % ends up in product (*calculated*). The floor
per tonne of ketone is 890 kg CDT, 241 kg nitrous oxide and 22 kg hydrogen (*calculated* from the stoichiometry).

## Boundary and process outline

**Inside:** CDT hydrogenation with hydrogen recycle, boric acid dehydration, oxidation, off-gas condensation,
hydrolysis, washing, cyclododecane recovery, product distillation and boric acid purification.

**Outside:** CDT production, hydrogen, boric acid and caustic supply, dehydrogenation of the alcohol, oximation,
lactam, nitric acid oxidation, off-site incineration and wastewater treatment, and utilities supply.

```text
CDT ------> hydrogenation --> cyclododecane --> boric acid --> air oxidation --> hydrolysis
hydrogen -->     |                   ^          dehydration         ^   |          ^  |  |
                 +-- H2 recycle      |            ^   |            air  |      water  |  |
                                     |            |   v                 v             |  |
                                     |            | water            off-gas          |  |
                                     |            |                                   |  |
                                     |            +--- solvent extraction <-- aqueous boric acid
                                     |                    |                              |
                                     |                 organics, boron purge             v
                                     +-------- cyclododecane <-- distillation <-- alkali wash
                                                                   |     |           |
                                                                   |     |       salts, water
                                                                KA melt  heavy ends
```

| Step | Conditions reported | Source |
| --- | --- | --- |
| Hydrogenation, gas phase | 220 °C, 15 atm absolute, 8 % nickel on sintered kieselguhr. Quantitative, 99.8 % pure; no loss of activity in three months | [3, Example 1, col. 5 ll. 39–70] |
| Hydrogen excess | 1500 NL/h on 110 g/h CDT: about 99 mol/mol, 33 times the stoichiometric need (*calculated*). Another example recycles the excess | [3, Example 1; Example 3, col. 6 ll. 19–28] |
| Oxidation | 160 °C, 1.5 h, 3.0 wt% boric acid on cyclododecane, stirred tank with continuous withdrawal | [1, Example 7, run 9, col. 5] |
| Oxidation window | 155–170 °C, 7–21 mol% oxygen, 5–15 % conversion if continuous. Little reaction below 155 °C | [1, col. 1 ll. 14–28 and 60–64; col. 2] |
| Recycle purity | Below 0.3 wt% ketone in the total feed. At 0.3 wt%, selectivity was 89.2 % against 91.5 ± 2 % | [1, col. 3 ll. 10–17; Example 8, col. 5] |
| Hydrolysis | Water at 10–20 wt% of the oxidation liquor, in counterflow. Batch example: 10 min at 90 °C | [4, col. 4 ll. 40–54; col. 8 ll. 18–20] |
| Boric acid purification | Extraction with methyl isobutyl ketone removes 93 % of the dissolved organic carbon; water wash of the solvent; steam stripping | [4, Example 1, cols. 8–9; col. 7 ll. 1–21] |
| Boric acid return | Dehydrated within the cyclododecane to 97 mol% metaboric acid | [4, col. 8 ll. 1–13] |

[1] prefers to distil off the cyclododecane **before** hydrolysis [1, col. 3 ll. 10–14]; [4] hydrolyses first, as
drawn here. The order changes the steam use and the heat load on the borate esters. It is **OPEN**.

## Screening mass balance per tonne

### Reactions

- C12H18 + 3 H2 → C12H24
- 2 C12H24 + O2 → 2 C12H24O
- C12H24 + O2 → C12H22O + H2O
- 2 C12H24 + 5 O2 → 2 C12H22O4 + 2 H2O (acids, counted as dodecanedioic acid)
- 6 C12H24 + 7 O2 → 2 C36H66O4 + 6 H2O (esters, counted as the C36 diester)

Boron is a protecting loop: H3BO3 → HBO2 + H2O; HBO2 + ROH → ROBO + H2O; ROBO + 2 H2O → ROH + H3BO3.
The three add up to nothing.

### Conversion, selectivity and yield are three numbers

| Quantity | Run 9 of [1] |
| --- | ---: |
| Cyclododecane conversion per pass | 10.9 % |
| Selectivity to cyclododecanol | 80.2 mol% |
| Selectivity to cyclododecanone | 12.8 mol% |
| Selectivity to acids | 1.8 mol% |
| Selectivity to esters | 3.2 mol% |
| **Not accounted for** (100 minus the above, *calculated*) | **2.0 mol%** |
| Yield per pass, alcohol plus ketone (*calculated*, 10.9 % × 93.0 %) | 10.1 % |
| Overall yield on CDT with loss-free recycle (*calculated*) | 93.0 % |

Run 9 is chosen because its listed products add up to 98.0 %, in line with its reported material balance of
98.1 %. We read the selectivities as moles of cyclododecane converted to each product; the patent does not say
so for the esters (**ASSUMED**).

### Derivation

1. One mole of cyclododecane converted gives 0.802 × 184.323 + 0.128 × 182.307 = 171.16 g of mixture.
2. One tonne therefore needs 1000 / 171.16 = **5.842 kmol** converted: 983.4 kg of cyclododecane.
3. Hydrogenation is taken as quantitative [3]: 5.842 kmol CDT = 948.1 kg, and 3 × 5.842 kmol hydrogen = 35.3 kg.
4. Oxygen per mole converted: 0.802 × 0.5 + 0.128 × 1 + 0.018 × 2.5 + 0.032 × 3.5 / 3 = 0.6113 mol, so 114.3 kg.
5. Water per mole converted: 0.128 + 0.018 + 0.032 = 0.178 mol, so 18.7 kg.

### Balance across both stages

| Stream | kg per t of mixture |
| --- | ---: |
| **In:** cyclododecatriene | 948.1 |
| Hydrogen, chemical consumption | 35.3 |
| Oxygen, consumed by the identified products | 114.3 |
| **Total in** | **1,097.7** |
| **Out:** cyclododecanol | 863.7 |
| Cyclododecanone | 136.3 |
| Acids, as dodecanedioic acid | 24.2 |
| Esters, as the C36 diester | 35.1 |
| Water of reaction | 18.7 |
| **Total identified** | **1,078.0** |
| **Residual: C12 not accounted for**, stated as cyclododecane | **19.7** |

All values *calculated*. The residual is 1.8 % of the mass and 2.0 % of the carbon (1.4 of 70.1 kmol). It could be
light acids, carbon oxides, heavy ends or analytical error; its own oxygen is not counted. **It is not a waste
stream and must not be modelled as one.** Hydrogen shows the same 2.0 % gap; oxygen closes because it was
calculated from the products.

The other continuous runs with a full product slate give the spread (*calculated* in the same way):

| Run of [1] | Conversion | Alcohol + ketone | Not accounted for | CDT, kg/t | Cyclododecane recycle, t/t |
| --- | ---: | ---: | ---: | ---: | ---: |
| 5 | 8.5 % | 90.5 % | 4.4 % | 974 | 10.9 |
| 6 | 10.1 % | 92.5 % | 2.5 % | 953 | 8.8 |
| 8 | 12.1 % | 90.0 % | 4.9 % | 980 | 7.4 |
| **9** | **10.9 %** | **93.0 %** | **2.0 %** | **948** | **8.0** |

Run 7 used boron oxide instead of boric acid and is left out. Higher conversion shrinks the recycle but costs feed: at 26 %, the
selectivity is 75 % [1, run 4], which needs 1,176 kg CDT and recycles 3.5 t/t (*calculated*). A later
Degussa patent quotes 75–80 % yield at 25–30 % conversion [2, col. 1 ll. 42–47].

### Recycle and losses

- Cyclododecane to the reactor: 983.4 / 0.109 = 9.02 t/t, of which 8.04 t/t is recycle.
- Losses in distillation, off-gas and residues are **OPEN** and are not in the balance above. Their effect is
  large, because every loss acts on the recycle:

| Loss of recycled cyclododecane (**ASSUMED** cases) | CDT, kg/t | Hydrogen, kg/t | Overall yield on CDT |
| ---: | ---: | ---: | ---: |
| 0 % | 948 | 35.3 | 93.0 % |
| 0.1 % | 956 | 35.6 | 92.2 % |
| 0.5 % | 987 | 36.8 | 89.3 % |
| 1 % | 1,026 | 38.2 | 86.0 % |

### Air

The oxygen above corresponds to 494 kg of dry air per tonne (*calculated*) if all of it reacted. The oxygen
fraction of dry air, 20.95 mol%, and its molar mass, 28.96 g/mol, are **ASSUMED** standard values. The 494 kg is a
floor. The real air rate, and so the off-gas and its cyclododecane load, is **OPEN**: [1] gives gas flows but not
the reactor hold-up.

### Boron loop

| Quantity, per t of mixture | Value | Basis |
| --- | ---: | --- |
| Boric acid circulating, as H3BO3 | 271 kg | *Calculated*: 3.0 wt% of 9.02 t |
| Boron per mole of alcohol | 0.93 mol | *Calculated*. Roughly equimolar is preferred in [2, col. 2 ll. 16–19] |
| Aqueous boric acid to purification | 1.5 t, with 1.2 t of water | *Calculated* at the 18 wt% solution of [4, Reference Example 1] |
| Hydrolysis water at 10–20 wt% of the liquor | 0.9–1.9 t | *Calculated* from [4, col. 4]. Consistent with the row above |
| Dissolved organic carbon to remove | 7 kg | *Calculated* at the 4,600 ppm of [4, col. 8 ll. 20–24]. The patent's range, 2,000–8,000 ppm [4, col. 4 ll. 62–65], gives 3–12 kg |
| Boric acid make-up | **OPEN** | [4] claims essentially no loss [4, col. 11 ll. 14–15]. Each 1 % lost costs 2.7 kg, or 0.47 kg of boron (*calculated*) |

Purification is not optional. Reusing the uncleaned acid once cut the conversion from 17.9 to 15.4 % and the
selectivity from 86.1 to 78.2 % [4, Reference Example 1 and Comparative Example 1, col. 8]. The older
alternative, two-stage crystallisation, discards part of the mother liquor [4, col. 2 ll. 1–20].

### Caustic

Neutralising the acids and saponifying the esters fully would need 13.4 kg of sodium hydroxide per tonne and
release 23 kg of cyclododecanol (*calculated*, two moles per mole of each). This credit is **not** taken in the
balance. Real use and saponification yield are **OPEN**.

## Hazards, emissions and wastes

| Item | Why it matters | State of knowledge |
| --- | --- | --- |
| **Hydrocarbon and air at 155–170 °C** | A large inventory of hot cyclododecane is sparged with air. Unreacted oxygen in the vapour space, a loss of cooling or a stopped stirrer can lead to an explosion | Judgement. No flammability limits or heat of reaction read: **OPEN** |
| **Peroxides** | One patent starts from cyclododecane enriched with alkyl peroxides, about 75 ppm active oxygen [2, col. 2 l. 65 ff.]. They may concentrate in distillation residues | Limit **OPEN** |
| **Exothermic hydrogenation** | The heat release drives polymerisation and isomerisation in conventional catalysts [3, col. 1 ll. 37–47] | Heat duty **OPEN** |
| **CDT storage** | A fire at Evonik's CDT plant in Marl on 31 March 2012 killed two employees [10] | It was the CDT plant (#939), but the same material is stored here |
| **Boric acid** | Harmonised EU classification toxic for reproduction, category 1B, H360FD; on the REACH candidate list since 18 June 2010, decision ED/30/2010 [11, section 2.1, p. 1] | As stated by ECHA in 2015. Current status and concentration limits not checked: **OPEN** |
| **Boron waste** | Described as difficult to dispose of [5, col. 1 ll. 47–50] | Amount and form **OPEN** |
| **Freezing** | Cyclododecane melts at 64 °C [3, col. 5 ll. 47–49]. Lines, vents and condensers plug | Trace heating throughout |
| **Oxidation off-gas** | Nitrogen, residual oxygen, cyclododecane vapour, probably light organics and carbon oxides | Composition **OPEN**. Treatment is needed |
| **Wastewater** | 18.7 kg/t water of reaction, plus wash water with sodium salts of organic acids and traces of boron | Load **OPEN** |
| **Organic residue** | Up to 59 kg/t of acids and esters (*calculated*), plus part of the residual | Fuel, or partial recovery as described above |
| **Spent nickel catalyst** | Hazardous metal waste | Life beyond three months **OPEN** |

No nitrous oxide forms in the reference route. That burden sits downstream, in the nitric acid oxidation.

## Open questions

**Before a Tier 1 entry**

1. Confirm the product (mixture), the start at CDT and the split from laurolactam. **Decisions for a person.**
2. CDT supply: #939 has no process yet, so the largest feed would be a gap.
3. **Energy. No steam, power or cooling figure was found.** Distilling 8 t of cyclododecane and evaporating
   about 1.2 t of water per tonne of product will dominate. Neither duty is estimated here.
4. Cyclododecane losses, which move the CDT need by several percent.
5. Boron purge and make-up, and where the boron leaves.
6. A plant-scale source for conversion, selectivity and capacity. The balance rests on one laboratory run from the 1960s.
7. What the 2 % residual is, including any carbon dioxide.
8. Whether the peroxide epoxidation route already runs at scale. If so, reconsider the reference choice.

**Before a Tier 2 entry**

1. Oxidation kinetics, oxygen uptake, air rate and heat of reaction. None was read.
2. Vapour–liquid data for cyclododecane, cyclododecanone and cyclododecanol under vacuum. They decide whether
   the recycle can stay below 0.3 wt% ketone.
3. Hydrolysis equilibrium, and the solubility of boric acid and of the organics in both phases.
4. Thermal stability of the borate esters and peroxides, which decides the order of distillation and hydrolysis.
5. Product limits for cyclododecane, acids, esters and boron from a dodecanedioic acid or lactam producer.
6. Hydrogen purge and recycle compression at the large excess of [3].

## Source register

All read on 2026-12-29. Facts and numbers are restated in our own form. No text, table or figure is reproduced;
the diagram is our own. No patent clearance is implied.

| No. | Source | Read |
| --- | --- | --- |
| 1 | Inchalik, Kirschenbaum and Hill (Esso), [US 3,419,615](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/3419615), 1968 | In full, page images. **Basis of the balance** |
| 2 | Grund and Guenzel (Degussa), [US 6,613,946 B2](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/6613946), 2003 | In full, page images |
| 3 | Reich (Chemische Werke Hüls), [US 3,539,649](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/3539649), 1970 | In full, page images |
| 4 | Nakamura and others (Ube Industries), [US 5,221,773](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/5221773), 1993 | In full, page images |
| 5 | Teles and others (BASF), [US 7,838,705 B2](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/7838705), 2010 | Cols. 1–6. The examples were not read |
| 6 | Rajendran (INVISTA), [US 2009/0240068 A1](https://patentimages.storage.googleapis.com/pdfs/US20090240068.pdf), 2009 | ¶0003, ¶0014–0015, ¶0022–0024, ¶0031 and Examples 1–4 and 12, machine-read text |
| 7 | Genger and others (BASF), [US 7,449,606 B2](https://patentimages.storage.googleapis.com/pdfs/US7449606.pdf), 2008 | Examples 1–7 and claims, machine-read text |
| 8 | BASF, [news release P269/24e](https://www.basf.com/dam/jcr:fed08c74-f3e9-4cf6-94a0-9d2fd4578a8a/basf/www/global/documents/en/news-and-media/news-releases/2024/08/P269e_Structural_Adjustments.pdf), 29 August 2024 | In full. An announcement, not proof that the closure was carried out |
| 9 | chemeurope.com, [BASF starts up a new production facility for intermediates](https://www.chemeurope.com/en/news/110230), 2009 | In full. Reprints company information |
| 10 | Evonik, [Fire at the CDT plant](https://publications.evonik.com/en/media/press-releases/corporate/fire-at-the-cdt-plant-on-the-grounds-of-the-marl-chemicals-park-106518.html), 2012 | In full |
| 11 | European Chemicals Agency (ECHA), [Background document for boric acid](https://echa.europa.eu/documents/10162/df9cfcf1-9c94-4d05-87cf-46dc1c5f3dfd), 6th recommendation for Annex XIV, 1 July 2015 | In full (5 pages), in the [archived copy of 19 June 2022](https://web.archive.org/web/20220619002332/https://echa.europa.eu/documents/10162/df9cfcf1-9c94-4d05-87cf-46dc1c5f3dfd), because ECHA's site refused automated access. Not an open licence: only the regulatory facts are restated |
| 12 | This library: [`dodecanedioic-acid-1/DESIGN.md`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/dodecanedioic-acid-1/DESIGN.md) | Sections 1–10. CC BY 4.0 |

Molar masses (g/mol, IUPAC 2021 abridged weights): cyclododecatriene 162.276, cyclododecane 168.324, cyclododecanol
184.323, cyclododecanone 182.307, dodecanedioic acid 230.304, C36 diester 562.920, boric acid 61.831, oxygen 31.998,
water 18.015, hydrogen 2.016, laurolactam 197.322.

**Not read, or not used**

- The [Ullmann chapter](https://doi.org/10.1002/14356007.a08_201.pub3) named in #938. It is licensed: **no value here comes from it.**
  Two route-status notes come from the cross-reference comment on the issue and are marked as such.
- Evonik's announcements of laurolactam expansions at Marl state no capacity and no oxidation route, so they do not
  support a scale here.
- Capacities from market reports and paywalled news were seen in search results and left out.
