# 1,12-Dodecanedioic acid | design brief for #1573

Milestones 1 and 2 of `docs/process-development.md`: references and brief. Nothing here is a flowsheet, a plant balance or an
inventory. DDDA is dodecanedioic acid (some patents call it 1,10-decanedicarboxylic acid), KA the cyclododecanol/cyclododecanone
mixture, CDT 1,5,9-cyclododecatriene. ASSUMED marks a choice or estimate without a source; * marks our own arithmetic (section 7).

## 1. Overlap check (2026-12-27)

No entry of `coverage.yaml`, no process folder and no registry chemical covered DDDA, KA or CDT. Shares are for 10 kt/a DDDA;
supplier rates come from the files of each folder, at 8000 h/a.

| Library entry | Role | Need or supply here |
|---|---|---|
| [adipic-acid-1](../adipic-acid-1/DESIGN.md) | Same reaction on the C6 ring; nearest template | See the list below. Not edited by this brief |
| [nitric-acid-1](../nitric-acid-1/) | Supplier, 60 wt% acid, 1000 t/d HNO3 (333 kt/a) | Make-up 0.4 to 5.4 kt/a HNO3, **0.1 to 1.6 %** of its rate. With no NOx recovery at all: 8.6 kt/a, 2.6 % |
| [nox-n2o-abatement-1](../nox-n2o-abatement-1/DESIGN.md) | Brief for dilute nitric acid tail gas, 1103 ppmv N2O | Not a fit: our N2O stream is small and concentrated. Its own section 1 excludes adipic acid off-gas for that reason |
| [nitrous-oxide-1](../nitrous-oxide-1/DESIGN.md) | Brief for merchant N2O from ammonium nitrate | No link. Selling recovered N2O would compete with destruction and need its own purity case |
| [linear-paraffins-1](../linear-paraffins-1/) | Makes a C10-C13 paraffin mixture | Biooxidation variant only; dodecane would have to be cut from it |
| [butadiene-1](../butadiene-1/) | Makes butadiene, 100 kt/a, the raw material of CDT | 8.5 to 9.8 kt/a* would be needed upstream, outside this boundary |
| [polyamide-12-1](../polyamide-12-1/DESIGN.md) | Laurolactam consumer; laurolactam shares the KA feed | None directly; see D-002 |
| [hexamethylenediamine-1](../hexamethylenediamine-1/) | The other monomer of nylon 6,12 | No library process makes nylon 6,12 yet |
| [sebacic-acid-1](../sebacic-acid-1/DESIGN.md) | C10 diacid from castor oil | Different chemistry |

**Library gap: KA** (cyclododecanol and cyclododecanone, #938) and behind it CDT (#939). No process makes them.

**What carries over from adipic-acid-1:**

- the reaction type: nitric acid at 50 to 60 wt%, dissolved copper and vanadium, KA-type feed, C(n-1) and C(n-2) diacids as by-products;
- the train: oxidation, air bleaching, NOx absorption back to acid, crystallisation, mother-liquor recycle with a purge and acid recovery from it;
- the method: electron balance for N2O, and catalytic decomposition of a concentrated N2O tail gas.

**What does not:**

- **Solubility.** Adipic acid stays dissolved in the reactor. DDDA is almost insoluble: about 0.2 % at 60 °C, 0.5 % at 70 °C and 0.8 % at 80 °C in the reaction liquor (S1). It crystallises while it forms.
- **The liquor ratio.** adipic-acid-1 circulates 60 t of liquor per t of product and heats up nearly adiabatically. S1 uses 7.5 t/t*, so the reactor must be cooled. Its 40 mol acid per mol ketone is 15 here*.
- **Recrystallisation from water** (its D-010). DDDA barely dissolves in water; finishing differs (D-005).
- **The by-products.** Glutaric and succinic acid become undecanedioic and decanedioic acid, which are also poorly soluble and collect in the crystals.
- **Every number**: yield, purge, splits, duties and the 40.5 kg/t of abated N2O.

The related issues #174, #306, #600, #938, #939, #950, #1509, #1553 and #1554 are named by #1573. Their current state was **not checked**: this work had no access to GitHub.

## 2. Source register

All read 2026-12-27. Facts and numbers are restated in our own form; no text, table or drawing is reproduced and no patent
clearance is implied. Patents were read as Google Patents text, which is machine-read. No figure was checked on a scan.

| Id | Source | Read | Used for |
|---|---|---|---|
| S1 | [DE 2101942 A1](https://patents.google.com/patent/DE2101942A1/en), Toagosei, 1971 | In part: description, Examples 1, 10, 11-25 (German text and translation) | Yield, by-products, acid consumption, solubility, conditions: **the basis** |
| S2 | [US 3 637 832](https://patents.google.com/patent/US3637832A/en), White and Davis, Du Pont, 1972 | Description, examples, claims | All-liquid oxidation, nitro impurities, washing |
| S3 | [US 3 758 564](https://patents.google.com/patent/US3758564A/en), Davis, Du Pont, 1973 | Description, examples, claims | Recycled mother liquor, bleacher, urea, ammonium nitrate hazard |
| S4 | [US 3 903 152](https://patents.google.com/patent/US3903152A/en), Toagosei, 1975 | In part: description, reference example, Examples 1-5 | Second yield point, crude quality, sulfite treatment |
| S5 | [US 7 084 300 B2](https://patents.google.com/patent/US7084300B2/en), Degussa, 2006 | Description, examples | Purge composition and work-up |
| S6 | [US 4 067 779](https://patents.google.com/patent/US4067779A/en) | In part: description | Distillation as a finish |
| S7 | [US 3 087 963](https://patents.google.com/patent/US3087963A/en), Esso, 1963 | Description, examples | Acetic acid as solubiliser |
| S8 | [US 3 539 649](https://patents.google.com/patent/US3539649A/en) | In part: Examples 1-5 | CDT hydrogenation over nickel |
| S9 | [US 3 419 615](https://patents.google.com/patent/US3419615A/en), Esso, 1968 | Description, examples, claims | Cyclododecane air oxidation |
| S10 | [US 6 613 946 B2](https://patents.google.com/patent/US6613946B2/en), Degussa, 2003 | Description, examples | The same, yield at higher conversion |
| S11 | [US 2009/0240068 A1](https://patents.google.com/patent/US20090240068A1/en), INVISTA | In part: background, description | Outline and conditions of the whole known route |
| S12 | [US 6 426 432 B1](https://patents.google.com/patent/US6426432B1/en) | Description, Examples 1-3 | One-vessel ozonolysis |
| S13 | [US 3 979 450](https://patents.google.com/patent/US3979450A/en) | In part: description, part of Example 1 | Ozonolysis with hydrogen peroxide |
| S14 | [Biotechnology for Biofuels (2018)](https://doi.org/10.1186/s13068-018-1310-x), *Wickerhamiella sorbophila*, open access | In part: abstract, Table 1, fermentation results | Biooxidation titre and yield |
| S15 | [US EPA award page, Verdezyne, 2016](https://19january2025snapshot.epa.gov/greenchemistry/presidential-green-chemistry-challenge-2016-small-business-award/index.html) | In full | World demand, route in use, lauric acid fermentation |
| S16 | [INVISTA permit supplement, 2013](https://archive.epa.gov/region6/6pd/air/pd-r/ghg/web/pdf/invista-sup-app-material3-14-2013.pdf), EPA archive | Pages 5 and 26 of the file | What a plant does with its C12 off-gas |
| S17 | [NIST WebBook](https://webbook.nist.gov/cgi/cbook.cgi?ID=693-23-2&Units=SI&Mask=4) | Phase change data | Melting point |
| - | Ullmann's, Dicarboxylic Acids, Aliphatic, [pub3](https://doi.org/10.1002/14356007.a08_523.pub3) | **Not read here** (licensed). Locators from #1573: Sec. 2.3.2 pp. 5-6, Sec. 2.4.9 p. 11, Table 1 p. 3 | Nothing: **no value is taken from it** or from any other licensed source |
| - | BREFs | None opened | Nothing |

Searched and not found openly: an N2O factor for DDDA; a plant balance, energy use or LCI dataset; a verified capacity of a running
plant. Market-report capacities seen in search results were not used.

## 3. Route comparison

| | A. CDT, three stages | B. Cyclododecene ozonolysis | C. Biooxidation of lauric acid, its ester or dodecane |
|---|---|---|---|
| Steps | Hydrogenation to cyclododecane; air oxidation to KA; nitric acid oxidation | Partial hydrogenation of CDT; ozonolysis in a carboxylic acid; oxidative cleavage | Aerobic fed-batch fermentation with a yeast whose beta-oxidation is blocked; acidification, crystallisation |
| Conditions | 1: Raney nickel, 170-180 °C, 26-28 bar (S11), or gas phase over Ni on kieselguhr, 220-240 °C (S8). 2: 155-170 °C, 2-6.5 wt% boric acid, 5-15 % conversion if continuous (S9). 3: section 4 | 25-30 °C in acetic acid, then H2O2 at 50-80 °C and 100-110 °C (S13); or 40-60 °C in one vessel with O2 and O3 (S12) | About 126 h per batch (S14) |
| Yield | 1: quantitative, 99.8 % pure (S8). 2: at least 90 % selectivity at low conversion (S9); 75-80 % at 25-30 % conversion (S10). 3: 92 % (S1), 84 % (S4) | 98-99 % claimed (S13). 72-79 wt% in the one-vessel examples (S12), only 52-57 mol%* | 0.86 mol/mol from methyl laurate, 92.5 g/L, 5 L fermenter (S14) |
| Minimum oxidant per t* | 0.60 t HNO3 as N2O, less what is recovered | 208 kg ozone | 1.5 mol O2 per mol from lauric acid: 208 kg |
| Feed per t* | 0.85 to 0.98 t CDT | 0.72 t cyclododecene at 100 % | 1.08 t methyl laurate at 0.86 mol/mol |
| Main burden | N2O, NOx, boric acid loop, large cyclododecane recycle | Ozone power, organic peroxides and ozonides, solvent recovery | Dilute broth, aeration power, salt from pH control, biomass |
| Industrial evidence | The largest volume in 2016 (S15) | None read: laboratory examples only | In commercial use according to #1573. S15 announced a first plant for 2017; **no source read confirms a running plant or its size** |

### D-001 Route: A, nitric acid oxidation

- S15 names it as the largest-volume route, and it is the only one with a yield, by-products and an oxidant consumption from one worked example (S1).
- Its last stage reuses most of adipic-acid-1.
- Price of A: nitrous oxide. This is the reason to keep C as a serious competitor, not a footnote.
- B is rejected: the open data are gram-scale, the good yield (S13) needs hydrogen peroxide on top of ozone, and the ozone need is large.
- C stays a named variant in `coverage.yaml` and should become its own entry. It shares nothing with A but the final crystallisation, its feed is
  renewable, and no open source read gives its broth work-up. Lauric acid also has no producer in the library.

Revisit if an open plant balance of C is found or if N2O abatement cannot be secured.

### D-002 Boundary starts at molten KA, not at CDT

| | Start at KA (selected) | Start at CDT |
|---|---|---|
| Overlap | None: the KA stage stays with #938, CDT with #939 | Would build the KA stage a second time; laurolactam (#938, #1509) needs the same one |
| Template | The boundary of adipic-acid-1, which buys its ketone from cyclohexanone-1 | None |
| Data | One example gives a nearly complete balance (S1) | The boric acid loop and the cyclododecane recycle are open only as laboratory runs |
| Drawback | No supplier in the library yet: the feed is a gap | Longer, but a feed that at least traces to butadiene-1 |

The two hydrocarbon stages belong in one KA process that serves DDDA and laurolactam. Until it exists, a footprint of this entry would miss most of
its fossil feed. **A person should confirm this choice**, because #1573 lists both options.

### D-003 Two-stage slurry oxidation as in S1, Example 10

| | Slurry, two temperatures (S1, selected) | All liquid (S2) | With acetic acid (S7) |
|---|---|---|---|
| Temperature | 60 °C during feeding, 70 °C hold, then 95 °C | About 98 °C, then 102-103 °C | 65-70 °C |
| Yield | 92 % stated | Not stated | 82 %* from the alcohol (Example 5) |
| Nitrogen in crude | 75 ppm | Measured as nitro compounds | Not stated |
| Extra component | None | None | Acetic acid to separate from nitric acid |

S1 is chosen because its yield, by-products and acid consumption belong to the same run. S2 is the fallback if crystals foul the cooled reactor: it was
Du Pont's preferred operation and avoids solids. S1's yields **must not** be combined with S2's conditions.
The final hold near 95 °C is part of the basis: it destroys nitro compounds that would colour the product (S1, S2).

### D-004 Nitrous oxide: a range, planned at its upper end

No source read measures N2O for DDDA. S1 reports NO and NO2 only. The absence of N2O from its text is not evidence that none formed.
S16 lists C12 off-gas beside adipic acid off-gas under the heading of its N2O calculation and as a boiler fuel, but gives no amount; that this C12 unit is a DDDA plant is **our reading**.

- **Upper limit from S1:** the acid consumed (2.88 mol per mol KA) and the oxygen the products need allow at most **0.87 mol N2O per mol KA, 181 kg/t*** (case H).
- **Lower limit:** the same two figures also close with **no N2O at all**, all nitrogen leaving as NO and NO2 (case L).
- **Expected, ASSUMED:** near the upper end. The library's adipic acid entry forms 229 kg/t by the same chemistry, and IPCC's default for it is 300 kg/t (as recorded in adipic-acid-1).

The planning value is therefore **181 kg/t before abatement, ASSUMED**: 226 kg/h, or 49 kg CO2-eq per kg DDDA at the GWP100 of 273 that adipic-acid-1 uses.
Abatement is **mandatory in the design**. At adipic-acid-1's yearly removal of 82.3 % 32 kg/t would remain. N2 formation is neglected; it would lower the N2O.

### D-005 Finishing with water

Proposed: wash the crystals on the filter, extract the molten acid with water at 120 °C under pressure, crystallise and dry (S2, Example 10). Alternatives: sulfite treatment with 98 % recovery (S4), which adds a salt
effluent; vacuum distillation at 215-225 °C and 0.5-2 torr (S6), sensitive to residual nitric acid; recrystallisation from 80 % acetic acid (S1), which adds a solvent.
That water finishing alone meets polymer grade is **ASSUMED**; S4 found plain hot water weak at removing nitrogen from a dirtier crude.

## 4. Design basis (proposed)

| Item | Value | Status |
|---|---|---|
| Capacity | 10 kt/a DDDA, 8000 h/a, 1.25 t/h | ASSUMED. World demand about 45 kt/a* in 2016 (S15) |
| Operation | Continuous, stirred reactors in series with a hold stage | ASSUMED; S1 is a semi-batch laboratory run, S2 a continuous one |
| Geography | Generic site | ASSUMED |
| Feed KA | 80 wt% cyclododecanol, 20 wt% cyclododecanone, molten, 90-95 °C, 300 kPa(a) | Composition S1 and S2; temperature S2; pressure ASSUMED. Limit for cyclododecane **unknown**, ASSUMED at most 1 wt% |
| Nitric acid | 60 wt%, liquid, ambient | S1; nitric-acid-1 |
| Acid charge | 15 mol HNO3 per mol KA*, 8.6 kg liquor per kg KA* | S1 |
| Catalyst | 0.18 wt% Cu and 0.06 wt% V2O5 in the acid | S1. Losses **unknown** |
| Oxidation | 60 °C, 100 min feeding; 70 °C, 50 min; 95 °C, 60 min; near atmospheric | S1; pressure ASSUMED from S2 (1-2 atm preferred) |
| Crystallisation | Cool to 60 °C, filter | S1 |
| Mother liquor | Bleached with air, reconcentrated from about 53 to 63 wt% acid, recycled with a purge | S1, S3. Purge rate **unknown** |
| NOx recovery | 95 % of NO and NO2 back to acid | ASSUMED, as in adipic-acid-1 |
| Product | Dry DDDA crystals, at least 99 wt%, ambient; melting point 128-129 °C | Purity and melting range S1 (127.8-128.8 °C); S17 gives 402.5 K. Nitrogen at most 75 ppm (S1 crude) is a target, ASSUMED. Limits for colour, ash, iron and water **unknown** |
| Design yield | 92 % of KA to finished DDDA | S1, Example 10, first crop. **ASSUMED** to hold with recycled liquor and after finishing |

**Battery limits**, gate to gate. In: molten KA, 60 wt% nitric acid, catalyst salts, air, process water, utilities. Out: dry DDDA at the packing hopper; mixed
C9-C12 diacid residue; absorber tail gas, handed to N2O abatement; excess water; condensate. Inside: oxidation, bleaching, NOx absorption, crystallisation, filtration, acid
reconcentration, purge work-up, finishing, drying. **The N2O abatement unit is outside**, as #1573 proposes, but its load is part of this entry's result. Outside too: butadiene, CDT, cyclododecane and KA
production, nitric acid, residue sale or burning, wastewater treatment, nylon.

## 5. Reactions and figures per tonne

Main reactions, with each possible nitrogen product:

| | Cyclododecanone, C12H22O | Cyclododecanol, C12H24O |
|---|---|---|
| N2O | 4 C12H22O + 6 HNO3 → 4 C12H22O4 + 3 N2O + 3 H2O | C12H24O + 2 HNO3 → C12H22O4 + N2O + 2 H2O |
| NO | C12H22O + 2 HNO3 → C12H22O4 + 2 NO + H2O | 3 C12H24O + 8 HNO3 → 3 C12H22O4 + 8 NO + 7 H2O |
| NO2 | C12H22O + 6 HNO3 → C12H22O4 + 6 NO2 + 3 H2O | C12H24O + 8 HNO3 → C12H22O4 + 8 NO2 + 5 H2O |

- Side: C12H22O + 4 HNO3 → C11H20O4 + CO2 + 4 NO + 3 H2O; C12H22O + 6 HNO3 → C10H18O4 + 2 CO2 + 6 NO + 5 H2O. The alcohol needs one more O in each. They are written with NO for brevity; the cases below split their nitrogen like the rest
- NOx recovery: 4 NO + 3 O2 + 2 H2O → 4 HNO3; 4 NO2 + O2 + 2 H2O → 4 HNO3
- N2O abatement: 2 N2O → 2 N2 + O2

Upstream and variants: C12H18 + 3 H2 → C12H24; 2 C12H24 + O2 → 2 C12H24O; C12H24 + O2 → C12H22O + H2O.
B: C12H22 + O3 + ½ O2 → C12H22O4. C: 2 C12H24O2 + 3 O2 → 2 C12H22O4 + 2 H2O (lauric acid); C12H26 + 3 O2 → C12H22O4 + 2 H2O (dodecane).

All of them balance on C, H, N and O.

**Selected basis, per t DDDA.** 1 mol KA (0.798 mol alcohol, 0.202 mol ketone, mean 183.92 g/mol) gives 0.920 mol finished DDDA. A further 0.021 mol DDDA stays in the liquor, with
0.032 mol C11 and 0.027 mol booked as C10. The last figure is S1's 0.6 % C10 and 0.2 % C9 plus the 1.9 % it leaves unaccounted; booking it all as C10 is ASSUMED.

| Reactor, kg/t | Case H (most N2O) | Case L (no N2O) |
|---|---|---|
| **In:** KA | 868.0 | 868.0 |
| HNO3 consumed (100 %), 2.88 mol per mol KA (S1) | 856.5 | 856.5 |
| **Sum in** | **1724.5** | **1724.5** |
| **Out:** DDDA, finished 1000.0 and in the liquor 22.8 | 1022.8 | 1022.8 |
| C11 diacid | 32.7 | 32.7 |
| C10 diacid | 25.8 | 25.8 |
| CO2 | 17.9 | 17.9 |
| H2O formed | 197.6 | 197.6 |
| N2O | **181.2** | 0 |
| NO | 0 | 370.5 |
| NO2 | 246.6 | 57.3 |
| **Sum out** | **1724.5** | **1724.5** |

| Nitric acid (100 %), kg/t | Case H | Case L |
|---|---|---|
| Consumed in the reactor | 856.5 | 856.5 |
| Recovered from NO and NO2 at 95 % (ASSUMED) | 320.9 | 813.7 |
| **Net consumption** | **535.6** | **42.8** |
| Oxygen from air for the recovery | 41 | 291 |

Losses with the purge, the wash water and the crystals come on top. The cases are limits of a balance, not two designs; the true value lies between them.
The more nitrogen leaves as N2O, the more acid must be bought: **nitric acid use and N2O are one unknown, not two**. Measuring either fixes the other.

**Theoretical minimum** at 100 % selectivity on this feed: 798.6 kg KA per t.

**Upstream**, not in the boundary: 851 to 982 kg CDT and 32 to 37 kg hydrogen per t DDDA, for 90 % and 78 % KA selectivity.

**Against the sources**

| | This basis | S1 Example 1 | S4 reference example | adipic-acid-1 |
|---|---|---|---|---|
| Feed | 80 % alcohol | 93.5 % alcohol | 85 % alcohol | Cyclohexanone |
| Yield | 92 % | 91 % | 84 % stated, 83 %* | 94 % per pass |
| mol HNO3 charged per mol | 15 | 15.5 | 14.8* | 40 |
| N2O before abatement, kg/t | 0 to 181 | Not mentioned | Not mentioned | 229 |

## 6. Process outline, links, utilities and wastes

1. **Oxidation.** KA is fed slowly into recirculated nitric acid with copper and vanadium. The heat is removed by cooling. DDDA crystallises as it forms.
2. **Hold.** The slurry is heated to 95 °C to finish the oxidation and destroy nitro compounds.
3. **Bleaching and absorption.** Air strips the dissolved gases; NO is oxidised and absorbed in water to acid, which returns.
4. **Crystallisation and filtration.** Cooling to 60 °C; crystals washed with water.
5. **Mother liquor.** Water is evaporated and the acid returned. A purge removes the short diacids. S5 dilutes it, filters off the long diacids, and returns a filtrate that holds 80-90 % of the acid and the vanadium.
6. **Finishing.** Water extraction of the melt, crystallisation, drying.
7. **Tail gas** to N2O abatement outside the boundary.

| Stream | Link or treatment | State of knowledge |
|---|---|---|
| KA | **None in the library** (#938) | 8.7 kt/a |
| Nitric acid | nitric-acid-1 | 0.4 to 5.4 kt/a HNO3 net, plus losses |
| Tail gas | Decomposition reactor as in adipic-acid-1, or burning in a boiler as S16 describes | 0 to 1.8 kt/a N2O; dilution and oxygen content **unknown** |
| Diacid residue | Sale as mixed acids or burning | About 81 kg/t* including 23 kg DDDA; S5 brings nitrate below 1 % and metals below 100 ppm |
| Water | Evaporator condensate to treatment | At least 198 kg/t formed, plus the 60 wt% acid's water and washing. Nitrate load **unknown** |
| Copper and vanadium | Return with the liquor | Losses **unknown** |

Reusable operations: bleacher, NOx absorber, purge evaporator and N2O decomposition of adipic-acid-1. The slurry reactor, the acid concentration duty and the finishing are new.

Utilities needed: cooling water for the reactor, steam for the 95 °C hold, acid reconcentration, melt extraction and drying, power, vacuum. **No open figure for any
consumption was found**, so none is given. Materials: S4 used stainless steel in the laboratory; nothing else was read.

## 7. Derived numbers

Molar masses (g/mol, IUPAC 2021 abridged weights): DDDA 230.304, cyclododecanol 184.323, cyclododecanone 182.307, CDT 162.276, cyclododecane 168.324, cyclododecene 166.308, HNO3 63.012,
N2O 44.013, NO 30.006, NO2 46.005, C11 diacid 216.277, C10 diacid 202.250, methyl laurate 214.349.

- **Scaling**: 1 mol KA gives 0.92 × 230.304 = 211.88 g DDDA. KA: 183.916 / 0.21188 = 868.0 kg/t. HNO3: 2.88 × 63.012 / 0.21188 = 856.5 kg/t.
- **Oxygen demand** per mol KA. DDDA takes 3 O from the ketone and 4 from the alcohol; C11 takes 6 and 7, C10 9 and 10. With 0.798 mol alcohol: 0.941 × 3.798 + 0.032 × 6.798 + 0.027 × 9.798 = 4.056 mol O.
- **Oxygen supply** per mol HNO3: 2 as N2O, 1.5 as NO, 0.5 as NO2. If one product took everything, 2.03, 2.70 or 8.11 mol HNO3 would be used (603, 804 or 2413 kg/t). S1's 2.88 is thus a mixture.
- **Case H** (N2O and NO2 only): 2a + 0.5 (2.88 − a) = 4.056, a = 1.744 mol HNO3 to N2O, 0.872 mol N2O. **Case L** (NO and NO2 only): 1.5b + 0.5 (2.88 − b) = 4.056, b = 2.616 mol NO. Any NO in place of NO2 lowers the N2O, so H is the maximum.
- **Limit without S1's acid figure**: 4.056 / 4 = 1.01 mol N2O, 211 kg/t.
- **S1 Example 10**: 791 g acid of 60 % and 91.8 g KA (0.499 mol): 7.53 mol HNO3, 15.1 mol/mol; 791 / 91.8 = 8.62 kg/kg, 7.5 t/t DDDA. 106.0 g at 99 % is 0.456 mol, 91.3 %, against 92 % stated.
  Consumed 1.44 mol for 0.50 mol KA: 2.88. Check: acid left 474.6 − 90.7 = 383.9 g in water of 314.5 + 20.9 g formed gives 53.4 wt%, against 52.8 % reported, so the consumption figure is plausible.
  **Its figure for acid recovered from the off-gas is unreadable** in the text (it prints as 0.48 %) and is **not used**. By-product yields: 2.1 % DDDA, 3.2 % C11, 0.6 % C10, 0.2 % C9.
- **S4 reference example**: 2.00 kg feed is 10.87 mol; crude 2.08 kg (the text prints g) is 9.03 mol, 83 %. Acid 16.9 kg of 60 %: 160.9 mol, 14.8 mol/mol.
- **S7 Example 5**: 430 g from 419 g cyclododecanol: 1.867 / 2.273 = 82 %. It does not state the acid strength.
- **S12**: 78.8 and 72.3 wt% on cyclododecene are × 166.308 / 230.304 = 57 and 52 mol%, before correcting for 88-93 % purity. The wt% yield could reach 138 %.
- **S14**: 214.349 / (0.86 × 230.304) = 1.08 kg/kg.
- **Upstream**: CDT 162.276 / (0.90 × 0.21188) = 851 kg/t, or 982 at 0.78, the middle of S10's 75-80 %. Butadiene has the same mass as the CDT it forms.
- **Demand**: 100 million lb/a × 0.4536 = 45 kt/a.
- **Supplier share** of nitric-acid-1, 1000 t/d × 8000 / 24 = 333 kt/a: 5.36, 0.43 and 8.56 kt/a are 1.6, 0.1 and 2.6 %.
- **N2O**: 181.2 kg/t × 1.25 t/h = 226 kg/h. 0.1812 × 273 = 49 kg CO2-eq/kg. 181.2 × (1 − 0.823) = 32 kg/t.

## 8. Hazards to carry forward

| Hazard | Evidence | Consequence for the design |
|---|---|---|
| **Runaway oxidation** | Organic feed in hot nitric acid; adipic-acid-1 records a runaway threshold of 150 °C for the C6 case. No heat of reaction was read here | Dosed feed, large acid excess, loss-of-cooling case, calorimetry |
| **Delayed start of the reaction** | Urea in recycled liquor delayed the start by about 30 s (S3) | Never accumulate KA: interlock the feed on temperature and gas evolution |
| **Ammonium nitrate** in the acid loop | Forms if urea is used to protect the crystals (S3) | Avoid urea or destroy it with nitrite; monitor ammonium |
| **Nitro compounds** | Dinitrolauric acid forms and survives a cold finish (S2) | Keep the hot hold; check residues before heating or distilling |
| **NOx** | Formed throughout | Closed equipment, scrubber, detection |
| **N2O** | D-004 | Oxidiser: keep organics and oil out of its ducts; abatement availability sets the footprint |
| **Solids** | KA and DDDA both freeze above ambient; fine crystals of 0.01-0.05 mm form in uncontrolled runs (S1) | Traced lines, seeded or slow crystallisation |
| **DDDA dust** | No dust explosion data read | Treat as combustible until tested (judgement) |

## 9. Property and model gaps

Components: cyclododecanol, cyclododecanone, cyclododecane, DDDA, C11, C10 and C9 diacids, HNO3, water, NO, NO2, N2O, CO2, O2, N2, copper and vanadium salts.
Missing from the open sources read:

- the split of nitrogen between N2O, NO, NO2 and N2;
- heats of formation of KA and DDDA, and so the reactor duty;
- solubility of DDDA and the short diacids against acid strength and temperature beyond S1's three points;
- oxidation kinetics, and crystal growth in the reactor;
- the purge rate that holds the short diacids at a tolerable level;
- vapour-liquid data for nitric acid and water with dissolved diacids.

Method proposal (ASSUMED, unqualified): specified conversions and splits for the reactors, filters and absorber, solubility tables for crystallisation, an electrolyte model for the acid evaporator.

**Benchmarks**: S4's 84 % yield is a second point from the same company, not an independent validation. No plant figure is available.

## 10. Open points

1. Accept or change capacity, route, geography and the start at KA (D-002).
2. A KA supplier in the library (#938) and its cyclododecane limit.
3. **Measured N2O for DDDA**, or measured net nitric acid consumption; it moves the unabated footprint between 0 and 49 kg CO2-eq/kg.
4. S1's off-gas recovery figure, on the original document.
5. Whether 92 % holds with recycled mother liquor, and the purge rate.
6. Reactor duty and cooling of a crystallising slurry; if it fouls, change to S2's all-liquid operation.
7. The abatement technology and who owns it.
8. Polymer-grade limits (colour, nitrogen, metals, short diacids) from a buyer, and proof that water finishing meets them.
9. Steam, power and water use.
10. An open source for commercial biooxidation: capacity, yield, broth work-up. Then a separate entry for route C.
11. The state of the related issues listed in section 1.

**Next bounded deliverable (recommended):** a BFD with a balanced component material balance from KA to DDDA, run for both nitrogen cases, without energy figures. Points 1, 3 and 5 come first.

## 11. Status against #1573

| Acceptance item | Status |
|---|---|
| Check entries and issues, select the boundary | Entries checked, boundary proposed (D-002). Related issues **not checked** |
| Review references | Done for section 2; the licensed article was not read |
| Compare routes, find reusable operations | Sections 3 and 6 |
| Capacity, feeds, product, geography, boundary | Section 4, unknowns listed |
| Select the next deliverable, benchmarks, gaps | Sections 9 and 10 |
| Simulation basis | Partly: feeds, reactions, conditions and wastes. Energy, kinetics, purge and catalyst losses are open |
| Review and accept the brief, update Project fields | **Open: needs a person** |
