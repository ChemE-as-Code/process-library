# Fluorinated refrigerants: R-32 from dichloromethane and hydrogen fluoride

[Issue #1343](https://github.com/ChemE-as-Code/process-library/issues/1343) ·
[Coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[Parent tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306) ·
**Proposed, unreviewed · P3** · Calculation maturity: not assessed

Discovery brief only. No process ID is reserved. Letters in square brackets point to the
[source register](#source-register). *Calculated* values are our arithmetic from the cited
inputs, **ASSUMED** values are our choices and **OPEN** means no usable source was found.
Tonnes are metric.

**Proposal: model R-32 (difluoromethane), made from dichloromethane and hydrogen fluoride (HF) in the liquid phase over
an antimony catalyst.** Per tonne of R-32:

- **Feeds:** about 1.69 t of dichloromethane and 0.78 t of HF.
- **Co-product:** about 1.41 t of hydrogen chloride (HCl), more than the refrigerant itself.
- **Climate:** losses of R-32 and of the by-product HFC-23 both matter, and which is larger is **OPEN**. HFC-23 is
  estimated at 0.1 to 1 kg per tonne, or 1.5 to 14.6 t of CO₂-eq if all of it is vented. The assumed R-32 loss is 3.9 t.
- **Main gap:** one operating plant publishes its yearly feeds and utilities, but its element balances do not close.

Names used here: R-32 is HFC-32, HCFC-31 is chlorofluoromethane (the intermediate), HFC-23 is trifluoromethane and
R-1234yf is 2,3,3,3-tetrafluoropropene.

## Product decision

**Functional unit: 1 t of R-32 (CAS 75-10-5), liquefied under pressure, in bulk storage at the plant gate.**
The grade is that of AHRI 700-2016: at most 0.5 wt% other volatile impurities and 10 ppm water by weight [A, Table 1A,
p. 7]. The balance treats the product as pure (**ASSUMED**). The current edition was not read. A limit for HCFC-31,
which is highly toxic [P3, col. 1], is **OPEN**.

| | R-32 | R-1234yf |
| --- | --- | --- |
| Feed and fluorination steps | Dichloromethane, one reactor | Tetrachloropropene, three reactions in one patented route [P5, abstract] |
| Ideal HF demand, *calculated* | 0.77 t/t | 0.70 t/t |
| Plant feed and utility data | One named plant [E, Table 3.2-3] | **OPEN**, none found |
| GWP100, IPCC AR6 [G] | 771 | 0.501 |
| PFAS by the OECD definition | No [M, p. 61] | Yes: it has a CF₃ group (*our reading* of the definition) |
| Library use | Half of the open `refrigerant-r410a-blend-r32-r125` estimate, by mass | None |
| Decision | **Selected** | Later candidate |

**What speaks against R-32:** its GWP puts it under phase-down rules (see [legal status](#hazards-and-legal-status)).
We still take it first, because its chemistry is simple and it has plant data. R-125, the other half of R-410A, is a
separate product. We did not compare it.

### Overlap with the library

| Entry | What it covers | Difference |
| --- | --- | --- |
| [Brief for #1128](1128-hydrofluorocarbon-refrigerants.md) | R-134a from trichloroethylene, gas phase. It names R-32 as the natural second case | This brief is that second case, and adds the plant data that #1128 lacked |
| [Brief for #1003](1003-fluorine-compounds.md) | Sodium fluorosilicate | Points to #1128 and this issue for refrigerants |
| [Brief for #1122](1122-fluorinated-specialty-gases.md) | Nitrogen trifluoride for electronics | High-purity R-32 for etching stays outside this brief |
| [tetrafluoroethylene-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/tetrafluoroethylene-1/DESIGN.md) | Buys HCFC-22 (its D-003) | HCFC-22 is not made here |
| [Open coverage](../open-coverage.md), batch 4 | Screening activity `difluoromethane-from-dichloromethane-hf` in `lci/open/` | Stoichiometry with assumed energy. This brief [tests it](#library-fit) and does not edit it |

## Route decision

| Route | Demonstrated scale | Verdict |
| --- | --- | --- |
| **A. Dichloromethane + HF, liquid phase, antimony chlorofluoride** | **3,000 t/a** at Guohong Fluorochemical, Hunan, built in 2016 [E, pp. 42 and 44]. The report does not name the phase; we infer it from the antimony pentachloride and chlorine it buys. Also a 450 L pilot reactor [P2, Example] | **Selected** |
| **B. Same reaction, gas phase, chromium or nickel–chromium catalyst** | 100 L reactor with full recycle, run for 1,000 h [P3, Example 2]. Commercial plant and capacity: **OPEN** | Main variant |
| C. Gas phase to HCFC-31, then liquid phase to R-32 | 3 L and 16 L reactors [P4, Example] | Not pursued |
| D. HCFC-22 + hydrogen | Named as a possible route [M, p. 39]. Scale **OPEN** | Rejected: it needs an ozone-depleting feed and hydrogen |

A, B and C share the net reaction, in two steps through HCFC-31:

```text
CH2Cl2 + HF  -> CH2ClF + HCl
CH2ClF + HF  -> CH2F2  + HCl
net:  CH2Cl2 + 2 HF -> CH2F2 + 2 HCl
```

| | A, liquid phase | B, gas phase |
| --- | --- | --- |
| Temperature, pressure | 70–90 °C, 11–12 kg/cm² gauge [P2, claims 1 and 3]; 90 °C, 6 kg/cm² gauge [P1, Example 5] | 250 °C, 12 bar absolute [P3, Example 2] |
| HF per mole of organic feed | About 2 [P1; P2] | 3 [P3, Example 2] |
| Dichloromethane converted in a single pass | 93.6% [P2, Table 1, run 3]; about 57% (*calculated* from [P1, Table 5]) | 61% [P3, Example 2] |
| Selectivity to R-32 in a single pass | 95.0 mol% (*calculated* from [P2, Table 1, run 3]) | 96% with recycle, 75 mol% without [P3, Examples 1 and 2] |
| By-products | Below 0.1% of the R-32 with recycle [P1, Example 5] | HFC-23 is 2 mol% and HCFC-22 1 mol% of the reaction products at the column top [P3, Example 2] |
| Main weakness | Corrosion, above all where HF condenses [P1, Tables 2 and 3]; antimony waste | More HFC-23 in the example read |

**Why A:** it has the only plant data and makes fewer by-products in the examples read. Single-pass conversion does not
decide it, because the liquid-phase runs lie on both sides of the gas-phase one. These are patent runs by different
owners, so the comparison is indicative. **The share of each route in world output is OPEN.**

### Evidence of scale

- **United States:** Arkema in Calvert City, Kentucky, was the only producer in 2019 [T1, Table III-1] and still is in
  2026 [T2, p. 7]. It makes R-32 from dichloromethane, HF and chlorine, burns the liquid waste and recovers food-grade
  hydrochloric acid [T1, p. I-12]. The source does not say if the plant works in the gas or liquid phase, and its
  capacity is withheld. National output was 22,486 t in 2023 [U].
- **China:** believed to hold more than 80% of world capacity [M, p. 80].
- **World:** 370–430 kt of dichloromethane went into R-32 in 2020 [M, p. 79]. That is about 220–260 kt of R-32
  (*calculated*, at 1.67–1.71 t/t).
- **The Hunan plant is not a model of current practice.** It had no HFC quota for 2024 and may not produce without one.
  Its owner plans to halve the capacity [E, p. 1].

**Proposed model capacity: 10 kt/a (ASSUMED)**, between the Hunan plant and US output. It needs 7.8 kt/a of HF, 42% of the
18.4 kt/a made by `hydrogen-fluoride-1` (its D-002).

## Boundary and operations

| Zone | Content |
| --- | --- |
| **Purchased** | Dichloromethane, anhydrous HF, chlorine, antimony pentachloride, caustic, lime, water, fuel, power |
| **Recycled inside** | HCFC-31, unconverted dichloromethane and HF |
| **Product** | R-32 |
| **Co-product** | HCl, as 31% acid in Hunan [E, Table 3.2-2] or food-grade acid in Kentucky [T1, p. I-12] |
| **Wastes** | Spent antimony catalyst, distillation residue, used molecular sieve, fluoride sludge, salty effluent |
| **Vents** | Degassing and column vents with HFC-23, R-32, dichloromethane, HCl and chlorine; to scrubbers and a thermal oxidiser |
| **Outside** | Making the feeds, marketing the HCl, blending to R-410A, cylinder filling, use and end of life |

1. **React** dichloromethane and HF in the antimony catalyst at 90 °C and 6 kg/cm² gauge. Stay about 5 °C above the
   boiling point of HF, because liquid HF attacks even nickel alloys [P1, Examples 2, 3 and 5].
2. **Return** entrained catalyst and heavy organics with a reflux column and condenser on the reactor [P1, col. 3].
3. **Feed a little chlorine** to keep the antimony in its active, pentavalent form [P2, Example]. Too much chlorine
   may cause HFC-23, through chloroform or HCFC-22 [M, p. 45].
4. **Distil** at 5 kg/cm² gauge. R-32 and HCl leave at the top at −26 °C; HCFC-31, dichloromethane and HF return to the
   reactor [P1, Example 5].
5. **Separate HCl** from R-32 by distillation or by washing with water [P1, col. 3].
6. **Wash, dry and distil** the R-32. The Hunan plant has water and caustic washers, a degassing column, a
   rectification column and molecular sieves [E, Table 3.2-4].
7. **Destroy the vent organics.** The Hunan plant only condenses and scrubs its vents [E, p. 44], which does not destroy
   HFC-23 or R-32. We therefore add a thermal oxidiser (**ASSUMED**).
8. **Precipitate fluoride** from the effluent with lime and calcium chloride [E, p. 52].

### The recycle loop

*Calculated* from the stream compositions in [P1, Table 5]. The column splits 100 mol of feed gas into 50.0 mol overhead
(from HCl: 33.5 / 0.670) and 49.9 mol of recycle. The overhead holds 16.1 mol of R-32.

| Recycle | mol per 100 mol feed gas | t per t of R-32 |
| --- | ---: | ---: |
| Dichloromethane | 12.0 | 1.21 |
| HCFC-31 | 9.9 | 0.81 |
| HF | 27.4 | 0.65 |
| R-32 | 0.6 | 0.04 |
| **Total** | **49.9** | **2.7** |

The loop is less than a third of the nearly 9 t/t found for R-134a in #1128. It still carries 0.8 t of toxic HCFC-31 per
tonne of product. In this run, 16.1 of the 28.1 mol of dichloromethane entering the reactor react, a single-pass
conversion of about 57%. The pilot run used in the balance below converts 93.6% and needs a loop of only 0.24 t/t.
**The loop size is therefore uncertain by a factor of about ten.**

## Screening balance per tonne of R-32

Molar masses: dichloromethane 84.933, HF 20.006, R-32 52.023, HCl 36.461, HFC-23 70.014, chlorine 70.906.

**Ideal case.** 1,000 / 52.023 = 19.222 kmol of R-32.

| Flow | Calculation | kg |
| --- | --- | ---: |
| Dichloromethane | 19.222 × 84.933 | 1,632.6 |
| HF | 2 × 19.222 × 20.006 | 769.1 |
| **Total in** | | **2,401.7** |
| R-32 | | 1,000.0 |
| HCl | 2 × 19.222 × 36.461 | 1,401.7 |
| **Total out** | | **2,401.7** |

**Screening case.** It has three steps: what the reactor does in a single pass, what the recycle recovers, and what
the whole plant yields.

**Step 1: single pass.** From the liquid-phase pilot run [P2, Table 1, run 3]:

| Quantity | Calculation | Result |
| --- | --- | ---: |
| Conversion of dichloromethane, X | Printed | 93.6% |
| Conversion of HF | Printed | 86.92% |
| HCFC-31 and R-32 in the product gas | Printed | 6.48 and 93.52 wt% |
| Selectivity to R-32, S | (93.52 / 52.023) / (93.52 / 52.023 + 6.48 / 68.478) | 95.0 mol% |
| Selectivity to HCFC-31 | 100 − 95.0 | 5.0 mol% |
| **Single-pass yield of R-32** | X × S = 0.936 × 0.950 | **88.9%** |

- The patent does not say if its conversions refer to one pass or to the plant with its small recycle. We read them as
  single-pass values (**ASSUMED**).
- S counts only the two products the patent lists. Unconverted dichloromethane is not in it.

**Step 2: recycle.** HCFC-31 is an intermediate, not a loss: it returns and reacts to R-32. The selectivity that remains
after recycle counts only true by-products. These stay below 0.1% of the R-32 in a run with recycle [P1, Example 5]. We
take them as 1.0 kg of HFC-23, the upper estimate of the UN technology panel (about 1 kg/t) [W, pp. 39 and 44]. It forms
by CH₂Cl₂ + Cl₂ + 3 HF → CHF₃ + 4 HCl.

**Step 3: whole plant.** Further choices:

- **Fresh dichloromethane: 1.69 t/t**, the middle of the 1.67–1.71 t/t reported for Chinese industry [M, p. 78].
- **Dichloromethane not accounted for** leaves the recycle as organic waste (**ASSUMED**).
- **Chlorine: 9.9 kg**, as at the Hunan plant [E, Table 3.2-3]. The excess goes to caustic (**ASSUMED**).
- **R-32 lost: 5 kg**, 0.5% (**ASSUMED**, as in the open estimate). **HF lost to washes: 1%** of the fresh feed
  (**ASSUMED**).

| Quantity | Calculation | kmol |
| --- | --- | ---: |
| R-32 made | 1,005 / 52.023 | 19.318 |
| HFC-23 made | 1.0 / 70.014 | 0.014 |
| Dichloromethane reacted | 19.318 + 0.014 | 19.333 |
| **Dichloromethane entering the reactor** | 19.333 / X = 19.333 / 0.936 | 20.654 |
| Dichloromethane unconverted | 20.654 − 19.333 | 1.322 |
| Fresh dichloromethane | 1,690 / 84.933 | 19.898 |
| Dichloromethane to waste | 19.898 − 19.333 | 0.566 |
| Dichloromethane recycled | 1.322 − 0.566 | 0.756 |
| **HCFC-31 recycled** | 19.318 × (1 − S) / S = 19.318 × 0.0526 | 1.017 |
| HF reacted | 2 × 19.318 + 3 × 0.014 | 38.679 |
| HF entering the reactor | 38.679 / 0.8692 | 44.500 |
| Fresh HF | 38.679 / 0.99 | 39.070 |
| HF recycled | 44.500 − 39.070 | 5.430 |
| HCl made | 2 × 19.318 + 4 × 0.014 | 38.694 |

Values come from unrounded numbers, so the last digit may differ. HCFC-31 enters and leaves the reactor in equal
amounts, so it does not change the net feeds. The loop carries 64 kg of dichloromethane, 70 kg of HCFC-31 and 109 kg of
HF. The HF entering is 2.15 mol per mol of dichloromethane, against 2.0 in the run: its printed HF conversion is about
5% lower than its own organic products require.

**Single pass against overall:**

| Measure for dichloromethane | Calculation | Value | Dichloromethane needed for 1 t sold |
| --- | --- | ---: | ---: |
| Single-pass yield, nothing recycled | X × S | 88.9% | 1,845 kg |
| Overall selectivity to R-32, everything recycled | 19.318 / 19.333 | 99.9% | 1,642 kg |
| Overall conversion | 19.333 / 19.898 | 97.2% | – |
| **Overall yield, R-32 made** | 19.318 / 19.898 | **97.1%** | **1,690 kg** |
| Overall yield, R-32 sold | 19.222 / 19.898 | 96.6% | 1,690 kg |

All needs include the 5 kg of R-32 lost. Recycle saves about 155 kg of dichloromethane per tonne. **The 97.1% rests on
the industry feed ratio, not on the pilot run.** With recycle, the single-pass values set the size of the loop, not the
net feed.

The balance around the whole plant follows. The recycles stay inside it.

| Flow, kg | Mass | C | H | F | Cl |
| --- | ---: | ---: | ---: | ---: | ---: |
| **Dichloromethane in** | 1,690.0 | 239.0 | 40.1 | – | 1,410.9 |
| **HF in** | 781.6 | – | 39.4 | 742.3 | – |
| **Chlorine in** | 9.9 | – | – | – | 9.9 |
| **Sum in** | **2,481.5** | **239.0** | **79.5** | **742.3** | **1,420.8** |
| R-32, product | 1,000.0 | 230.9 | 38.7 | 730.4 | – |
| R-32, lost | 5.0 | 1.2 | 0.2 | 3.7 | – |
| HFC-23 | 1.0 | 0.2 | 0.0 | 0.8 | – |
| HCl, 100% basis | 1,410.8 | – | 39.0 | – | 1,371.8 |
| Dichloromethane to waste | 48.0 | 6.8 | 1.1 | – | 40.1 |
| HF to washes | 7.8 | – | 0.4 | 7.4 | – |
| Chlorine to caustic | 8.9 | – | – | – | 8.9 |
| **Sum out** | **2,481.5** | **239.1** | **79.4** | **742.3** | **1,420.8** |
| **Residual, in − out** | 0.0 | −0.1 | 0.1 | 0.0 | 0.0 |

The residuals are rounding. The balance closes by construction, so closure does not confirm the assumed losses. Between
1.67 and 1.71 t/t, the organic waste runs from 28 to 68 kg and the overall yield (R-32 made) from 98.2 to 95.9%.

### Check against an operating plant

The Hunan report lists yearly amounts for 3,000 t/a of R-32 [E, Tables 3.2-2 and 3.2-3]. Per tonne (*calculated*):

| Per t of R-32 | Hunan plant, pure basis | Screening case |
| --- | ---: | ---: |
| Dichloromethane | 1,757 kg | 1,690 kg |
| HF | 945 kg | 782 kg |
| Chlorine | 9.9 kg | 9.9 kg |
| HCl recovered | 1,033 kg, in 3.33 t of 31% acid | 1,411 kg |
| Antimony pentachloride | 3.3 kg | **OPEN** |
| 30% caustic | 130 kg | **OPEN** |
| Water | 4.5 m³ | **OPEN** |

**The plant list does not close, so we use it only as an upper bound:**

- **Chlorine:** the acid holds 68% of the chlorine fed. About 470 kg per tonne of R-32 is missing.
- **Fluorine:** R-32 holds 81% of the fluorine fed. The other 167 kg/t is about 5.5 times what the listed lime, calcium
  chloride and caustic could bind in total (30 kg/t). Some may leave in the acid.
- **Carbon:** 124 kg/t of dichloromethane is not in the product. Reported distillation residue is only 20 t/a, or
  6.7 kg/t [E, Table 3.3-7].

The acid figure looks low. The 2011 permit, which also covered 1,250 t/a of R-125, expected acid with 94% of the ideal HCl
(*calculated* from [E, p. 42], with R-125 taken as made from tetrachloroethylene, **ASSUMED**).

## Losses of fluorinated gases

GWP100 values are from IPCC AR6: R-32 771, HFC-23 14,600 and HCFC-31 79.4 [G]. Results are *calculated*, per tonne of R-32.

| Case | Loss | t CO₂-eq |
| --- | --- | ---: |
| Balance above, R-32 | 5 kg, amount **ASSUMED** | 3.9 |
| HFC-23, high end of the estimate (as in the balance), all vented | 1.0 kg [W, p. 44] | 14.6 |
| HFC-23, low end of the estimate, all vented | 0.1 kg [W, p. 44] | 1.5 |
| IPCC default without abatement, all taken as R-32 (**ASSUMED**) | 40 kg [I, Table 3.28a] | 31 |
| IPCC range, same assumption | 1 to 200 kg | 0.8 to 154 |
| Calvert City, 2023, all HFCs of the site | 59,649 t CO₂-eq [S] over 22,486 t [U] | 2.7 |
| Gas-phase example, if its 2 mol% is per mole of R-32 (**ASSUMED**) [P3] | 27 kg HFC-23 | 393 |

- **Whether HFC-23 or lost R-32 matters more is OPEN.** Against the assumed 5 kg of R-32 (3.9 t CO₂-eq), vented HFC-23 is
  3.8 times as large at the high end of its range but only 0.4 times at the low end. The two are equal at 0.26 kg of HFC-23
  per tonne (*calculated*: 3.9 / 14.6). Destroying the HFC-23 lowers its share further.
- **Both sides of that comparison are weak.** The panel rates the HFC-23 data as poor [W, p. 44] and says some routes may
  make practically none [W, p. 40]. The R-32 loss is our assumption: at the IPCC default of 40 kg it would exceed even the
  high HFC-23 case.
- **Calvert City is the best plant-level figure.** Its numerator covers every HFC the site emits, at the GWPs of the US
  reporting rule. It includes any HFCs from other products and excludes container losses elsewhere. The denominator is
  national output, which we take as the site's own because Arkema is the only producer (**ASSUMED** for 2023).
- **The one US plant making R-32 abates its HFC-23.** The committee puts its HFC-23 emission at 0.1% or less in 2020, and
  its reported emissions fell by 86% from 2012 to 2020 [M, p. 44]. The source does not name the site; we take it to be
  Calvert City. An unabated plant would emit more.
- Emission of HCFC-31, destruction efficiency and a split of the site total by gas are **OPEN**.

## Energy

The Hunan report gives the only open figures found [E, Table 3.2-3]. *Calculated* per tonne of R-32:

| | Report | Open estimate in the library |
| --- | ---: | ---: |
| Electricity | 1.17 MWh | 0.3 MWh, ASSUMED |
| Steam, as listed | 4.8 t, about 3.5 MWh | 1.5 MWh, ASSUMED |
| Steam that the listed gas could raise | 0.8 t, about 0.6 MWh | – |

**The steam and gas figures contradict each other.** The report says a gas boiler on site raises 14,400 t/a of steam from
200,000 m³/a of gas. At 2.6 GJ/t of steam, 35.9 MJ/m³ and 90% boiler efficiency (all **ASSUMED**), that much gas gives only
about 2,500 t. Heat demand is therefore **OPEN**, between 0.6 and 3.5 MWh/t. The liquid-phase reactor needs outside heat
[P4, cols. 1–2]. Cooling at −10 to −15 °C is supplied by a chiller [E, p. 43].

## Hazards and legal status

| Topic | Finding |
| --- | --- |
| HF | Dangerous to life at 30 ppm. Corrodes metals and attacks glass and concrete [N1] |
| Dichloromethane | Potential occupational carcinogen. US limit 25 ppm over a shift [N2] |
| HCFC-31 | Highly toxic. Keep its inventory and residence time low [P3, col. 1] |
| R-32 | Safety group A2L (lower flammability) [L]. Flammability limits: **OPEN**, not read |
| Chlorine, antimony pentachloride, HCl | Not assessed here |
| **US, feed** | The 2024 rule restricts dichloromethane but still allows it for making R-32, with a workplace protection programme [F, pp. 39256 and 39273] |
| **US, product** | R-32 is one of the HFCs phased down under the AIM Act, by 85% in total by 2036 [T1, p. I-11] |
| **EU, product** | From 2029, new split air-to-air units up to 12 kW may not use gases with a GWP of 150 or more, except for safety reasons [L]. R-32 is above that limit |
| **EU, PFAS** | R-32 falls outside the scope of the proposed restriction as described in 2022 [M, p. 61]. The current draft is **OPEN**: the agency's site refused our request |
| **China** | Production needs a quota from 2024 [E, p. 1] |

A hazard review is needed before any design.

## Library fit

- **HF:** `hydrogen-fluoride-1` supplies the anhydrous grade.
- **Dichloromethane: no process exists.** The [chloromethanes brief](915-chloromethanes.md) proposes one where it is a
  co-product, at 96 kg per tonne of chloroform. Its 23.9 kt/a plant would give 2.3 kt/a, but 10 kt/a of R-32 needs 16.9 kt/a
  (*calculated*). Its Variant A, aimed at dichloromethane, fits better. Until then the feed is the open estimate
  `dichloromethane-chloromethane-chlorination`.
- **Chlorine and caustic:** `chlor-alkali-1`.
- **HCl:** `chlorine-from-hcl-1` and `chloromethane-1` could use it. Whether the fluoride left in it is acceptable is **OPEN**.
- **Allocation of HCl: OPEN.** The [system model](../system-model.md#2-multi-functionality) asks for the price ratio
  first. By mass, R-32 would carry 1,000 / 2,411 = 41% of the shared burden.

**What this brief finds about `difluoromethane-from-dichloromethane-hf`:**

| Point in the estimate | Finding |
| --- | --- |
| Dichloromethane 1.632 kg/kg | 1.67–1.71 in industry, 2–5% more |
| HF 0.769 kg/kg | 0.782 here, 2% more, with an **ASSUMED** loss |
| **"HFC-23 by-product emission does not arise"** | **Contradicted** by [M, pp. 44–45] and [W, p. 39]. If all of it is vented, it adds about 1.5 to 14.6 kg CO₂-eq/kg |
| R-32 loss 0.5%, ASSUMED | Its 3.9 kg CO₂-eq/kg is above the 2.7 of all HFCs at Calvert City |
| Electricity 0.3 kWh/kg, ASSUMED | Probably low: 1.17 at the Hunan plant |

The HFC-23 statement deserves its own correction issue.

## Recommendation and missing evidence

**Keep P3, and take R-32 by route A as the second refrigerant case after R-134a.**

- **For it:** simple chemistry, two feeds, a recycle loop with a printed composition, and a named plant with feeds and
  utilities.
- **Against a higher priority:** the plant data do not close, dichloromethane has no process here, and the product is being
  phased down in the USA and the EU.

Still needed before a folder is opened, most important first:

1. HFC-23 made and destroyed per tonne, by route, and the R-32 loss of a plant. They decide which gas dominates.
2. A plant balance that closes for chlorine and fluorine, and the fate of the missing dichloromethane.
3. Single-pass conversion and selectivity of a commercial reactor, which set the loop, and the steam and refrigeration
   demand of the columns.
4. Phase equilibria of HF with R-32, HCFC-31 and dichloromethane. They fix the recycle and the HF left in the product.
5. Grade, fluoride content, price and buyer of the HCl.
6. Catalyst life, and disposal of the antimony waste.
7. Reactor phase and capacity at Calvert City, and the share of each route in world output.
8. The HCFC-31 limit in the product, and the current edition of AHRI 700.
9. A process for dichloromethane, or a decision to buy it.

## Source register

All links in this table were opened on 2026-12-31. Only facts are used, in our own words.

| Key | Source and place used | Reuse terms |
| --- | --- | --- |
| [A] | [AHRI Standard 700-2016](https://web.archive.org/web/2020id_/http://www.ahrinet.org/App_Content/ahri/files/STANDARDS/AHRI/AHRI_Standard_700-2016.pdf), archived copy, Table 1A, p. 7, column R-32 | Copyright AHRI, no open licence. Facts only |
| [E] | [Environmental impact report, Hunan Guohong Fluorochemical](https://sthjj.changde.gov.cn/group1/M00/03/6D/ClADFGZ9KCeAd9v9ADkowV2PZKY244.pdf) (in Chinese), published by the Changde environment bureau, chapter 3 on the existing R-32 plant: pp. 1, 42–54, Tables 3.2-2 to 3.2-4 and 3.3-7. It lists yearly amounts, not measured runs | Public disclosure, no open licence. Facts only |
| [F] | [US EPA, methylene chloride rule, 89 FR 39254](https://www.govinfo.gov/content/pkg/FR-2024-05-08/pdf/2024-09606.pdf), 8 May 2024, pp. 39256 and 39273 | US government work |
| [G] | [IPCC AR6 WG I, Chapter 7 Supplementary Material](https://www.ipcc.ch/report/ar6/wg1/downloads/report/IPCC_AR6_WGI_Chapter07_SM.pdf), metrics table, GWP-100: p. 16 (HCFC-31), p. 17 (R-32, HFC-23) and p. 18 (R-1234yf) | Copyright IPCC. Facts only |
| [I] | [IPCC 2019 Refinement, Volume 3, Chapter 3](https://web.archive.org/web/2022id_/https://www.ipcc-nggip.iges.or.jp/public/2019rf/pdf/3_Volume3/19R_V3_Ch03_Chemical_Industry.pdf), archived copy, Table 3.28a, p. 3.28. A default for many kinds of plant | Copyright IPCC. Facts only |
| [L] | [European Commission, stationary air conditioning and heat pumps](https://climate.ec.europa.eu/eu-action/fluorinated-greenhouse-gases/climate-friendly-alternatives-f-gases/air-conditioning_en), section on single split units, which summarises Regulation (EU) 2024/573. The regulation itself was not read: its site did not serve the text | European Commission. Facts only |
| [M] | [UNEP, 2022 Assessment Report of the Medical and Chemicals Technical Options Committee](https://ozone.unep.org/system/files/documents/MCTOC-Assessment-Report-2022.pdf), printed pp. 39, 44–45, 61 and 78–80 | Copyright UNEP. Facts only |
| [N1] | [NIOSH Pocket Guide, hydrogen fluoride](https://www.cdc.gov/niosh/npg/npgd0334.html) | US government work |
| [N2] | [NIOSH Pocket Guide, methylene chloride](https://www.cdc.gov/niosh/npg/npgd0414.html) | US government work |
| [P1] | [US 5,744,659](https://patentimages.storage.googleapis.com/pdfs/US5744659.pdf), Daikin, 1998, col. 3, Examples 2, 3 and 5, Table 5 | Patent text, no reuse licence assumed. Facts only |
| [P2] | [US 5,495,057](https://patentimages.storage.googleapis.com/pdfs/US5495057.pdf), 1996, Example, Table 1 and claims (all in cols. 5–8) | As [P1] |
| [P3] | [US 6,635,790](https://patentimages.storage.googleapis.com/pdfs/US6635790.pdf), 2003, col. 1, Examples 1 and 2 | As [P1] |
| [P4] | [US 6,841,705](https://patentimages.storage.googleapis.com/pdfs/US6841705.pdf), 2005, cols. 1–2 and Example | As [P1] |
| [P5] | [US 8,084,653](https://patentimages.storage.googleapis.com/pdfs/US8084653.pdf), Honeywell, abstract | As [P1] |
| [S] | [US EPA Envirofacts, greenhouse gas emissions by facility and subpart](https://data.epa.gov/efservice/PUB_FACTS_SUBP_GHG_EMISSION/FACILITY_ID/1005721/JSON), facility 1005721 (Arkema, Calvert City), 2023, HFCs as one total | US government data |
| [T1] | [US International Trade Commission, Publication 5165](https://www.usitc.gov/publications/701_731/pub5165.pdf), R-32 from China, final, pp. I-11 to I-12, Table III-1 | US government work |
| [T2] | [US International Trade Commission, Publication 5767](https://www.usitc.gov/publications/701_731/pub5767.pdf), R-32 from China, review, July 2026, p. 7 | US government work |
| [U] | [US EPA, Expanded HFC Data, reporting year 2023](https://19january2025snapshot.epa.gov/climate-hfcs-reduction/hfc-data-hub/expanded-hfc-data), table "2023 HFC Production", HFC-32 | US government data |
| [W] | [TEAP, September 2026, Volume 3](https://ozone.unep.org/system/files/documents/TEAP-reponse-to-decision-XXXVII-2.pdf), printed pp. 39, 40 and 44 | Copyright UNEP. Facts only |

Atomic masses are those of the [`chemicals`](https://github.com/CalebBell/chemicals) package (MIT), as in #1128.

**Could not be reached, so nothing is taken from them:** the PFAS pages of the European Chemicals Agency (request
refused), two environmental reports on R-32 plants in Zibo, China (no response) and an Australian assessment of R-32
(connection failed). The Kirk-Othmer chapter [Hydrofluorocarbons](https://doi.org/10.1002/0471238961) named in the issue was
not read; the link is a pointer only.
