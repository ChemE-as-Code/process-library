# Trimellitic anhydride from pseudocumene | design brief for #1562

Milestones 1 and 2 of `docs/process-development.md`: references and brief. Nothing here is a flowsheet, the balance of a
plant or an inventory. Abbreviations: TMA trimellitic anhydride (not trimethylamine), TMLA trimellitic acid, PSC
pseudocumene (1,2,4-trimethylbenzene), PMDA pyromellitic dianhydride, HAc acetic acid. ASSUMED marks a choice or
estimate without a source; * marks a number derived in section 7.

## 1. Overlap check (2026-12-27)

No entry of `coverage.yaml`, no process folder and no registry chemical covered TMA, TMLA, PMDA, PSC or durene.

| Library entry | Overlap | Consequence |
|---|---|---|
| terephthalic-acid-1 | Air oxidation of a methylbenzene in HAc with cobalt, manganese and bromide | Closest relative; compared in detail below |
| isophthalic-acid-1 | Same family; its acid is partly soluble in HAc, so its mother liquor stays loaded | Better template for the crystallisation and filter than terephthalic-acid-1. TMLA dissolves far more again |
| phthalic-anhydride-1 | Multitubular salt-cooled reactor on vanadium oxide, switch condensers | Not used here. Template for PMDA only (section 3) |
| acetic-acid-1 | Glacial HAc, 504 kt/a | Supplier of the solvent make-up: about 0.5 %* of its output |
| hydrogen-bromide-1 | Hydrobromic acid, 48 wt%, 8 kt/a as HBr | Supplier of the promoter: at most about 2 %* of its output |
| btx-1 | Sells C9+ aromatics as one lump, modelled as PSC (its DESIGN.md, D-003) | Possible origin of PSC, **not a supplier**: no entry separates it. Its lump is a modelling choice, not an analysis |
| p-xylene-1 | Treats its C9 aromatics as one component too | No PSC product |

#1562 names #1210, #1216, #599, #480, #870, #306 and #174. They were **not checked**: this work had no access to GitHub.

**What carries over from terephthalic-acid-1, and what does not**

| Point | terephthalic-acid-1 | Here | Carries over |
|---|---|---|---|
| Feed | p-Xylene, linked to p-xylene-1 | PSC, about 98.5 wt%, no library producer | No |
| Methyl groups, oxygen | 2; 3 mol O2 per mol | 3; 4.5 mol O2 per mol | Reaction pattern only |
| Oxidation | One continuous step, 473 K, 2000 kPa(a) | Staged, about 433 to 483 K, finished batchwise because the product poisons the catalyst (S5, S6) | Temperature range, solvent, boiling-solvent cooling. **Not the continuous stage** |
| Yield on the methylbenzene | 97.3 % to the acid per pass | About 88 mol% (S3) | No |
| Crystallisation | Product almost insoluble in HAc | At 311 K a third of the TMLA stays dissolved unless solvent is removed (S1, S7) | No: vacuum evaporation and mother-liquor recovery are needed |
| Catalyst | Mostly recovered: 0.01-0.03 kg/t each of Co and Mn made up | Leaves with the residue in S1 | No |
| Purification | Hydrogenation in water over Pd/C | None: thermal dehydration, then vacuum distillation of the melt | No |
| Heat source | Steam | Hot oil at 589 to 644 K for the dehydrators (S1) | No |
| Solvent recovery, off-gas | HAc/water column; absorber, catalytic oxidiser, expander, scrubber | Same duties | Yes, as a pattern; S1 itself vents after its absorber |
| Materials | Titanium where hot HAc meets bromide | Same service in the oxidation | Yes; dehydration and distillation are open (O-7) |

## 2. Source register

All read 2026-12-27. Facts and numbers are used in our own form; no text, table or drawing is reproduced, and no patent
clearance is implied. Patents were read as Google Patents text, which is machine-read; scans were not checked.

| Id | Source | Read | Used for |
|---|---|---|---|
| S1 | [US 4 788 296](https://patents.google.com/patent/US4788296A/en), Robbins et al. (Amoco), 1988 | Description and Examples I to III, no figures | The whole recovery train: conditions, recovery, residue |
| S2 | [US 4 587 350](https://patents.google.com/patent/US4587350A/en), Kilner et al. (Amoco), 1986 | In full | Catalyst, solvent ratio, slurry solids, by-products. Its crystalliser figures are a simulation |
| S3 | [US 4 755 622](https://patents.google.com/patent/US4755622A/en), Amoco, 1988 | Examples 1 to 16, Tables 2 to 9 | Yields of PSC (and durene) oxidation; carbon oxides |
| S4 | [US 6 410 753](https://patents.google.com/patent/US6410753B2/en), Tanaka et al. (Mitsubishi Gas Chemical), 2002 | In full | Second source for yield and burning; dehydration; purity; bromine in the product |
| S5 | [US 4 992 579](https://patents.google.com/patent/US4992579A/en), Amoco, 1991 | Description | Why the oxidation is finished batchwise |
| S6 | [EP 1 398 307 B1](https://patents.google.com/patent/EP1398307B1/en), Mitsubishi Gas Chemical, 2008 | Description | Water as solvent; catalyst deactivation; HAc burning |
| S7 | [US 3 161 658](https://patents.google.com/patent/US3161658A/en), Meyer (Standard Oil), 1964 | Description, in part | TMLA left in the mother liquor; two-ring by-products |
| S8 | [US 2 971 011](https://patents.google.com/patent/US2971011A/en), 1961 | Description, in part | Dehydration temperature limits |
| S9 | [US 6 696 604](https://patents.google.com/patent/US6696604B2/en), Cerefice et al. (BP), 2004 | Description | Four-step outline of a typical plant; distillation residue |
| S10 | [US 3 086 992](https://patents.google.com/patent/US3086992A/en), Backlund (Union Oil), 1963 | In full | Nitric acid oxidation |
| S11 | [US 9 550 133](https://patents.google.com/patent/US9550133B2/en), 2017 | Background | PSC purity and its separation |
| S12 | [US 4 677 240](https://patents.google.com/patent/US4677240A/en), Amoco, 1987 | Background | PSC content of C9 aromatics; harmful impurities |
| S13 | [US 4 925 957](https://patents.google.com/patent/US4925957A/en), Kawasaki Steel, 1990 | Description, Example 1 | PMDA in the gas phase |
| S14 | [US 6 153 767](https://patents.google.com/patent/US6153767A/en), 2000 | Description, Table 4 | PMDA yields |
| S15 | [US 5 387 699](https://patents.google.com/patent/US5387699A/en), 1995 | Background | Comparison of PMDA routes, purity, materials |
| S16 | [US 5 847 203](https://patents.google.com/patent/US5847203A/en), 1998 | Description, in part | Corrosion in the related terephthalic acid service |
| S17 | Chemical Online, 24 January 2001, [BP plans Malaysian TMA plant](https://www.chemicalonline.com/doc/bp-plans-malaysian-trimellitic-anhydride-plan-0001) | In full | Plant size |
| S18 | ILO/WHO International Chemical Safety Cards [0345](https://inchem.org/documents/icsc/icsc/eics0345.htm) (TMA, 2005) and [1433](https://inchem.org/documents/icsc/icsc/eics1433.htm) (PSC, 2002) | In full | Hazards, melting and boiling points |
| S19 | NIST Chemistry WebBook, SRD 69, doi:10.18434/T4D303: [PSC](https://webbook.nist.gov/cgi/cbook.cgi?ID=C95636&Mask=7), [TMLA](https://webbook.nist.gov/cgi/cbook.cgi?ID=C528449&Mask=7), [TMA](https://webbook.nist.gov/cgi/cbook.cgi?ID=C552307&Mask=7) | Thermochemistry and phase-change data | Heat of oxidation, data gaps |
| S20 | Irish Health and Safety Authority, [ten substances added to the REACH Candidate List](https://www.hsa.ie/eng/your_industry/chemicals/legislation_enforcement/reach/reach_latest_news/10_new_substances_added_to_the_candidate_list_.html) | Entry for TMA | Regulatory status |
| - | Ullmann's, Carboxylic Acids, Aromatic, doi:10.1002/14356007.a05_249 | **Not read here** (licensed); the issue's locators only | Nothing: no value is taken from it |
| - | LVOC BREF (2017), doi:10.2760/77304 | **Not read here**: the file could not be fetched. Whether it covers TMA is not known; terephthalic-acid-1 cites its section 2.1.2.3.8 | Nothing |
| - | ECHA documents on TMA; Decision (EU) 2018/594; NIOSH and OSHA pages | **Not read**: the sites refused access or returned an empty page | Nothing |

Market-report web pages seen in search results contradict each other on TMA capacity and state no method; none is used.

## 3. Route comparison

**D-001 Reference product: trimellitic anhydride.** Reasons: it reuses the oxidation family, solvent recovery and
off-gas treatment of two existing entries; the patents S1 to S9 describe the whole train, with two independent companies on the
yield; and it is made at a sourced scale (S17). PMDA needs another reactor (gas phase), another feed (durene) and a
purification for which no open figures were read. PMDA stays outside the boundary as a compared variant and would be its own
folder, started from phthalic-anhydride-1.

### Trimellitic anhydride

| | A. Air, HAc, Co/Mn/Br, then dehydration | B. Nitric acid, then dehydration | C. Air in water, stepwise |
|---|---|---|---|
| Reaction to TMLA | C9H12 + 4.5 O2 → C9H6O6 + 3 H2O | C9H12 + 6 HNO3 → C9H6O6 + 6 NO + 6 H2O | As A, through dimethylbenzoic acid and dimethylbenzaldehyde |
| Conditions | 320-410 °F (433-483 K), 140-370 psig (1067-2652 kPa(a)) (S1); last stage 463-513 K, 1.5-3 MPa (S4) | 5-20 wt% acid at 453-473 K, then 50-100 wt% acid at 473-493 K; 5-6 mol HNO3 per mol (S10) | First step 393-423 K, 0.4-0.8 MPa gauge (S6) |
| Yield of TMLA on PSC | 87.4-89.7 mol% at 433-483 K, 91.5-93.0 mol% in a series at 393-448 K (S3); 84.5-86.6 mol% without a co-feed (S4); 77-92 % (S1) | 84.2 and 80.3 mol%; about 85 % in one stage with 15 % acid; below 30 % with 70 % acid (S10) | Not evaluated here |
| Losses | 6.0-7.9 mol% of the PSC burnt at 433-483 K, HAc burnt too (S3) | 9.9 % nitration products in the crude acid; NOx to be recovered | No solvent to burn |
| Water load | Reaction water, plus 2-10 % in the solvent | 7.8 kg water per kg TMLA, 21.5 in one stage (S10) | Water is the solvent |
| Weak point | Bromide corrosion, soluble product, batch finish | 1.80 kg HNO3 per kg TMLA* even at full yield, NOx, nitro compounds in a heated melt | Several separations between the steps |

All three end with the same step: C9H6O6 → C9H4O5 + H2O.

**D-002 Route A.** The only one for which a complete recovery train was found; S12 and S7 call air
oxidation of PSC the commercial method. B needs large amounts of nitric acid and water and a NOx plant for no better yield.
Feeding 5 % or more dimethylbenzaldehyde with the PSC raises the yield by about 2 to 4 points (S4), but the aldehyde has no library producer and
costs more than PSC (S4); a variant. Revisit C if a yield and an energy figure for its whole sequence are found.

**D-003 Staged oxidation with a batch finish, continuous recovery.** TMLA has two neighbouring acid groups that bind the
catalyst metals and deactivate it. S5 states that the earlier practice was batch only, and S6 that batch operation cannot be
avoided in HAc (our reading of a garbled sentence). S1, by contrast, also allows continuous operation in four to six reactors in series, without an example. Selected:
several parallel stirred reactors, PSC dosed first at moderate temperature, then a hotter batch finish with most of the
bromide (S3, S5); a surge vessel; everything after the crystallisers continuous (S1). A later flowsheet would hold year
averages, on a dedicated train (ADR 0035). What the 2001 generation of plants does is unknown: S17 mentions a new
proprietary process without describing it.

### Pyromellitic dianhydride, for context only

| | Gas phase | Liquid phase |
|---|---|---|
| Reaction | C10H14 + 6 O2 → C10H2O6 + 6 H2O, directly to the dianhydride | C10H14 + 6 O2 → C10H6O8 + 4 H2O, then loss of 2 H2O |
| Conditions | Promoted vanadium oxide on a support; 0.1-0.25 mol% durene in air, heating medium 633-733 K (S13) | As route A; batch, up to 489 K (S3) |
| Yield | 113 wt% in Example 1 of S13, i.e. 70 mol%*; 64-69 mol% (S14) | 60-62 mol% of the acid (S3, Examples 14-16) |
| Heat | 560 kcal/mol (2343 kJ/mol), at least 1.8 times that of o-xylene to phthalic anhydride (S13) | - |
| Purification | Desublimation; 99 % purity is reported (S15) | Dehydration above 473 K (S15) |

S13 (1990) and S15 (1995) both report that liquid-phase oxidation was then the main commercial method for PMDA, on a small
scale in S13. #1562 names the gas-phase route. Which one dominates today was not established.

## 4. Selected boundary and design basis (proposed)

| Item | Value | Status |
|---|---|---|
| Capacity | 65 kt/a TMA | S17: size of the Joliet plant and of the Kuantan plant as planned in 2001 |
| Operation | 8000 h/a, 8.125 t/h | ASSUMED |
| Geography | Generic coastal chemical site, Europe | ASSUMED |
| PSC | 98.5 wt%, liquid, 300 kPa(a), 298 K; the rest other C9 aromatics | Purity S11; S1 uses 97-99 wt%. State ASSUMED. Paraffins must stay well below 2 wt% (S12) |
| Air | Compressed to reactor pressure; 1-5 vol% O2 in the off-gas during normal operation | S4. The batch finish of S3 ends at 14 % O2, see section 8 |
| Solvent | HAc with 6 wt% water, 2.0 kg per kg PSC | S1, Example I |
| Catalyst | Co, Mn and a little Zr as acetates, 0.28 wt% metals; hydrobromic acid, 0.30 wt% Br, both on PSC | S2: 0.22-0.32 wt% preferred; at most 0.30 wt% Br. **S1's Example I relates its 0.28 and 0.31 wt% to the solvent**, twice as much |
| Oxidation | 433 K rising to 483 K, 1100 to 2800 kPa(a), about 70 min | S3 (150 to 400 psig, 66-76 min: its batch runs; no time is given for the semi-continuous ones) |
| Yield in oxidation | 88.4 mol% TMLA, 6.6 burnt, 5.0 to other aromatics | S3, Example 11 (Table 7): semi-continuous, bromide staged, about 433-483 K, the case that matches D-003. That it holds at plant scale and with the catalyst and solvent ratios above, which Table 7 does not state, is ASSUMED |
| Recovery, TMLA to product | 90 % | S1, Example I; 88.5 and 91.5 % in its other examples |
| Overall yield | 79.6 mol%* | Product of the two, **from different plants**: ASSUMED to combine |
| Product | Flakes, at least 97 wt% TMA | ASSUMED; S1 reaches 97.5 wt%, S4 98.7 wt%. No producer's specification was read |
| Colour | Triethylene glycol colour at most 170 | S1's typical limit |
| Free acid, bromine, metals | **Unknown**: to be agreed with a user. S4 finds 50-200 ppm bromine | Open |

**Inside the boundary:** air compression, oxidation, off-gas absorption and oxidation, crystallisation, filtration,
two-stage dehydration, vacuum distillation, flaking, mother-liquor stripping, HAc/water separation. **Outside:** separation of PSC
from C9 aromatics, making the reagents and utilities, wastewater treatment, residue incineration, storage beyond the day
tank, transport, use in plasticizers and resins.

## 5. Process outline

1. **Oxidation.** PSC, HAc and catalyst with compressed air; the boiling solvent carries off the heat and is condensed and
   returned. Off-gas is washed with HAc and then water (S1).
2. **Crystallisation.** Flash to about 450 K, then evaporation down to about 322 K at 67 mmHg (8.9 kPa(a)). The slurry holds
   40-60 wt% solids (S1); more than about 70 wt% cannot be pumped (S2).
3. **Filtration** on a rotary vacuum filter. The cake still holds about 30 wt% solvent (S1).
4. **Dehydration** in two stirred melt vessels: 503 K near atmospheric pressure, then 515 K at 150 mmHg (20 kPa(a)), 1 to 2 h each (S1).
5. **Vacuum distillation** at about 533 K and 10 mmHg (1.3 kPa(a)); the overhead is condensed as a melt and flaked (S1).
6. **Mother liquor.** HAc and water are stripped off; the TMLA in the residue turns to anhydride. A quarter of the
   combined residue returns to the first dehydrator, the rest with the catalyst metals is waste (S1).
7. **Solvent recovery.** A column returns HAc of 93-98 wt%; water leaves overhead (S1).

**Choice of the oxidation yield.** S3 at about 433-483 K, mol% of the PSC (TMLA / burnt): batch 88.0 / 6.9 without and 89.7 / 6.0
with staged bromide; semi-continuous 87.4 / 7.9 without and 88.4 / 6.6 with it. The last is the basis because D-003 doses the PSC first and
adds most of the bromide in the finish; the unstaged base case (88.0 / 6.9) is not used. The staged semi-continuous run at 393-448 K gives
93.0 / 3.7, but below the selected temperatures; it appears only in the range of section 6.2.

**Dehydration window.** S8 warns of colour above 523 K and S1 of loss of carbon dioxide, to iso- and terephthalic acid, from about
483 K. S1's own dehydrators run hotter than that. S8 dehydrates from 443 K with an inert gas sweep; a variant.

## 6. Hand check

Molar masses from the IUPAC 2021 atomic weights (g/mol): PSC 120.195, O2 31.998, TMLA 210.141, TMA 192.126, H2O 18.015,
CO2 44.009, HAc 60.052.

### 6.1 Theoretical minimum

R1: C9H12 + 4.5 O2 → C9H6O6 + 3 H2O; R2: C9H6O6 → C9H4O5 + H2O. Overall: **C9H12 + 4.5 O2 → C9H4O5 + 4 H2O**.
Atoms on each side: C 9, H 12, O 9.

| | mol/mol TMA | Arithmetic | kg/t TMA |
|---|---|---|---|
| In: PSC | 1 | 120.195 / 192.126 | 625.6 |
| In: O2 | 4.5 | 4.5 × 31.998 / 192.126 | 749.5 |
| **Sum in** | | | **1375.1** |
| Out: TMA | 1 | | 1000.0 |
| Out: water of oxidation | 3 | 3 × 18.015 / 192.126 | 281.3 |
| Out: water of dehydration | 1 | 18.015 / 192.126 | 93.8 |
| **Sum out** | | | **1375.1** |

The main reactions release **no CO2**. The intermediate is 1093.8 kg TMLA per t TMA.

### 6.2 With the yields of section 4 (estimate, not a plant consumption)

Basis 1 mol TMA. PSC fed 1 / (0.884 × 0.90) = 1.2569 mol: 1.1111 to TMLA, 0.0830 burnt, 0.0628 to other aromatics.

- **Burnt PSC:** C9H12 + 12 O2 → 9 CO2 + 6 H2O. Carbon oxides are all counted as CO2; the CO share is unknown, and an off-gas
  oxidiser would convert CO anyway.
- **Burnt HAc:** C2H4O2 + 2 O2 → 2 CO2 + 2 H2O. S3 attributes 75 % of the carbon oxides to the hydrocarbon, but says so only
  for durene; ASSUMED to hold for PSC. Solvent carbon = 9 × 0.0830 / 3 = 0.2489 mol, or 0.1244 mol HAc.
- **Other aromatics:** counted with the oxygen and water of R1 (ASSUMED); their own carbon loss is neglected.
- **Unrecovered TMLA:** 1.1111 − 1 = 0.1111 mol. It leaves in the residue as anhydride (section 5, step 6), so it gives off its water
  of R2 like the product does. Complete conversion is ASSUMED: S1 gives no free-acid content of the residue. Acid that stays
  undehydrated would lower the water by up to 10 kg/t and raise the residue by the same mass.

| | mol/mol TMA | kg/t TMA | At 65 kt/a |
|---|---|---|---|
| PSC, pure | 1.2569 | 786 | 51.1 kt/a |
| PSC, 98.5 wt% | | 798 | 51.9 kt/a |
| O2 consumed: R1 5.0000, PSC burnt 0.9955, HAc burnt 0.2489, other 0.2828 | 6.5271 | 1087 | 70.7 kt/a |
| Air holding that oxygen (21 mol% O2, rest as N2), no excess | 31.08 | 4667 | 303 kt/a |
| Water: oxidation 4.2685, dehydration of the product 1.0000, of the unrecovered TMLA 0.1111 | 5.3796 | 504 | 32.8 kt/a |
| CO2 from PSC 0.7466, from HAc 0.2489 | 0.9955 | 228 (171 + 57) | 14.8 kt/a |
| HAc burnt | 0.1244 | 39 | 2.5 kt/a |
| TMLA not recovered, as anhydride | 0.1111 | 111 | 7.2 kt/a |

Checks per mol TMA, other aromatics counted as C9H6O6 as their oxygen and water are:

- Carbon, PSC only: 11.312 = TMA 9.000 + not recovered 1.000 + burnt 0.747 + other aromatics 0.566 (within rounding).
- Hydrogen: PSC 15.083 + HAc 0.498 = 15.581; TMA 4.000 + not recovered 0.444 + other aromatics 0.377 + water 10.759 = 15.581 (within rounding).
- Mass, kg/t: PSC 786 + O2 1087 + HAc 39 = 1912; TMA 1000 + not recovered 111 + other aromatics 69 + water 504 + CO2 228 = 1912.

**Range.** The lowest sourced yields (84.5 mol%, S4; 88.5 %, S1) give 837 kg PSC per t TMA, the highest (93.0 mol%, S3; 91.5 %, S1)
735 kg. S1's Example I alone gives 91.9 mol%* and 756 kg.

**HAc make-up.** 39 kg/t is burning only. It equals the 39 kg/t that terephthalic-acid-1 uses for all losses. The rounded
effluent composition in S1's Example I leaves about 75 kg/t* unaccounted for, including vapour in the off-gas. Losses in off-gas, water and
residue are unknown, so the make-up is **39 kg/t or more**.

**Heat of oxidation.** From S19 and the formation enthalpies of liquid water (−285.83) and CO2 (−393.51 kJ/mol), at 298 K:
R1 to solid TMLA −1179.2 − 3 × 285.83 + 61.9 = **−1975 kJ/mol PSC**. With the burnt PSC (−5195 kJ/mol), 13.7 MJ per kg TMA or
about 31 MW at 8.125 t/h, without the burnt HAc and the other aromatics. No formation enthalpy of TMA was found, so R2 has no value.

## 7. Derived numbers

- **Supplier shares.** HAc 2.5 of 504 kt/a = 0.5 %. Bromine 0.30 % × 786 = 2.4 kg/t, about 153 t/a or 2 % of 8 kt/a, if
  none is recycled.
- **Catalyst.** 0.28 % × 786 = 2.2 kg metals per t TMA charged. If the residue is burnt, up to that amount has to be bought, against
  0.01-0.03 kg/t each of cobalt and manganese in the source of terephthalic-acid-1. S1 recycles a quarter of the residue; how active its metals still are is not stated.
- **S1, Example I.** 157.5 lb TMLA per 100 lb feed of 98 wt% PSC: 1.575 / (210.141 / 120.195) / 0.98 = 91.9 mol%. Effluent
  157.5 / 0.38 = 414.5 lb; HAc in 188, out 0.43 × 414.5 = 178, difference 9.8 lb on 129.6 lb TMA = 75 kg/t. Percentages are rounded to
  1 %, so this is ± 2 lb or more.
- **PMDA.** 1.13 × 134.222 / 218.120 = 69.5 mol%.
- **Nitric acid.** 6 × 63.012 / 210.141 = 1.80 kg HNO3 and 6 × 30.006 / 210.141 = 0.86 kg NO per kg TMLA.
- **PSC potential of btx-1.** 27.9 wt% C9+ in 800 kt/a = 223 kt/a. With 40 % PSC in C9 aromatics (S12) and 80 % recovery (S11) at most 71 kt/a,
  against 51 kt/a needed. An upper bound: the lump also holds C10+.
- **Units.** (psig + 14.696) × 6.8948 kPa; (°F − 32) / 1.8 + 273.15 K; 1 mmHg = 0.13332 kPa.

## 8. Fate of streams, utilities and hazards

| Stream | Fate | State of knowledge |
|---|---|---|
| Oxidation off-gas | N2, O2, CO, CO2, HAc vapour; methyl bromide expected as in terephthalic-acid-1. Absorber, catalytic oxidiser, expander, scrubber | S1 vents after the absorber; the oxidiser is taken from terephthalic-acid-1. No TMA off-gas analysis was read |
| Reaction water | About 0.5 t/t*, with traces of HAc, to wastewater treatment | No open HAc content |
| Residue | Unrecovered anhydride, other aromatics, two-ring acids (S7), catalyst metals, bromine. S9 incinerates the distillation purge with other wastes | About 0.17 t/t (111 kg, plus 0.0628 mol at an ASSUMED 170 g/mol = 56 kg). Metal recovery open |
| Vacuum system and flaker vents | Scrubbing and dust filters | ASSUMED; needed because of the sensitiser |

**Utilities.** Needed: power for air, steam for the strippers and the HAc/water column, **hot oil at 589 to 644 K** (S1) from a
fired heater, vacuum, cooling water. **No open consumption figure was found, so none is given.** The oxidation heat can raise low-pressure
steam, less regularly than in a continuous plant.

**Materials.** S15 says that this catalyst and solvent need very expensive alloys (Hastelloy C) in the PMDA case. S16, for terephthalic acid,
reports titanium as usual, duplex steel UNS S32750 as adequate in the liquid (0.01 mm/a at 464 K) and better alloys for the vapour space. Basis:
titanium or titanium-clad for the reactors, condensers and first flash (ASSUMED). Zirconium and titanium autoclaves are used in S4. No corrosion data for the
bromide-bearing anhydride melt above 500 K were read.

| Hazard | Evidence | Consequence |
|---|---|---|
| **Respiratory sensitiser** (TMA) | S18: asthma, symptoms delayed 4 to 12 h; TLV 0.0005 mg/m3 (2005 card). S20: on the REACH Candidate List for this property (Article 57(f)) | Closed flaking and packing, dust extraction. Check the current limits and duties |
| **Dust explosion** (TMA) | S18 | Inerting or venting of flaker, conveyors and silos |
| **Flammable vapour with oxygen** | S3 stops its batches at 14 % O2 in the vent | isophthalic-acid-1 cites a limiting oxygen concentration of about 10 vol% for HAc at 473 K. **A plant must not follow the laboratory end point**: nitrogen dilution or an earlier air cut-off |
| **Reaction heat** | −1975 kJ/mol, dosed and batch phases | Loss of condenser or stirring needs a relief case |
| **Water and bases** | TMA reacts slowly with water, violently with bases and oxidants (S18) | Dry storage; no caustic on hot melt |
| **PSC** | Flash point 317 K, EU limit 20 ppm, toxic to aquatic life (S18) | Closed handling, area classification |
| **Melt and residue** | TMA melts near 435 K (S18); the residue turns viscous and plugs (S9) | Heat tracing, purge control |

## 9. Property and model gaps

- **Conflict:** NIST lists TMA's melting point as 385 K, S18 as 434-437 K. The first contradicts every handling temperature in S1; not used.
- Solubility of TMLA in HAc/water: S1 gives 1.0 and 6.5 lb per 100 lb glacial HAc at 80 and 220 °F, and 3.2 and 16.5 lb in 82-85 % HAc. Enough for a split,
  not for a model.
- Missing: vapour pressure of TMA and of the phthalic acids at 1-20 kPa(a), equilibrium and rate of R2, formation enthalpy of TMA, oxidation kinetics.
- Method (ASSUMED, unqualified): NRTL with vapour-phase association for HAc/water; stated splits for crystallisation, dehydration and
  distillation; conversion reactions for the oxidation.
- **Benchmarks:** no open plant balance, energy figure or LCI dataset of TMA was found. S1's Example I can check the recovery train only where it is not the design basis.

## 10. Open points

- **O-1** A PSC supplier: a new entry (C9 aromatics to PSC, 250-400 stages in all by S11) or an unlinked feed.
- **O-2** Oxidation and recovery yields from the same plant or patent family; the 79.6 mol% combines two.
- **O-3** Batch, semi-continuous or continuous oxidation in today's plants; number of reactors and cycle time.
- **O-4** HAc losses other than burning, and the PSC/HAc split of the carbon oxides measured for PSC.
- **O-5** Recovery and activity of cobalt, manganese and bromine from the residue.
- **O-6** Steam, power and fuel per t: only from a simulation until a plant figure is found.
- **O-7** Materials for dehydrators, distillation and stripper bottoms.
- **O-8** Product limits (free acid, bromine, metals, colour) from a producer or user.
- **O-9** LVOC BREF and the EU documents on TMA, to be read where they can be opened.
- **O-10** Related issues, checked by someone with GitHub access; whether PMDA gets its own candidate.

## 11. Next bounded deliverable

Recommended: a **BFD with a balanced component material balance** of route A, year averages, no energy figures. Sections 4 to 7 are
enough to start it. A balanced PFD or an inventory should wait for O-1, O-2, O-4 and the missing vapour pressures. No 3D work follows from this brief.

| Acceptance item of #1562 | Status |
|---|---|
| Check entries and issues, select the boundary | Entries checked, boundary proposed (sections 1, 4). Related issues **not checked** |
| Review references | Done for the sources of section 2; the licensed chapter and the BREF were not read |
| Compare routes, find reusable operations | Sections 1 and 3 |
| Capacity, feed, product, geography, boundary | Section 4, with unknowns listed |
| Select the next deliverable, benchmarks, gaps | Sections 9 to 11 |
| Review and accept the brief, update Project fields | **Open: needs a person** |
