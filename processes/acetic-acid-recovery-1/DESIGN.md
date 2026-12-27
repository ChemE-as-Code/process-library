# Dilute acetic acid recovery | design brief for #1459

A brief only: no flowsheet, plant balance or inventory. MTBE is methyl tert-butyl ether, EA ethyl
acetate. Concentrations are **mass** basis unless marked mol%. **ASSUMED** marks a choice or estimate
without a source. D-numbers with a process name are decisions in that folder's `DESIGN.md`.

## 1. Overlap check (2026-12-27)

No process folder and no `coverage.yaml` entry covers this operation on its own. Several folders contain
it as a step or send dilute acid to treatment. Rates come from their committed flowsheets.

| Folder | Stream | Rate, kg/h | Acetic acid | Handled today | Could this block replace it? |
|---|---|---|---|---|---|
| [acetic-anhydride-1](../acetic-anhydride-1/DESIGN.md) | S12, cracker condensate | 1962 | 39.5 % (776 kg/h) | One lumped step, C-401 (D-009) | **Yes, first candidate.** Triethyl phosphate and ammonia (0.07 and 0.14 mol%) need a check |
| [ethylene-odh-1](../ethylene-odh-1/DESIGN.md) | S41, extraction feed | 84 685 | 18.9 % (16.0 t/h) | Own extractor, solvent column and stripper with EA (D-006) | Yes in principle; it is the same scheme with another solvent |
| [paracetamol-1](../paracetamol-1/DESIGN.md) | S18, mother liquor and washes | 1092 | 15.9 % (174 kg/h) | Wastewater treatment (D-008) | Only after a change: 7.5 % dissolved paracetamol would go to the acid or foul the column. S8 extracts both, then separates them |
| [acetic-acid-oxidation-1](../acetic-acid-oxidation-1/DESIGN.md) | Aqueous overhead of C-303 | 817 | 7.9 % (64 kg/h) | Wastewater | No: it holds 22 % formic acid, almost three times the acetic acid |
| [acetylsalicylic-acid-1](../acetylsalicylic-acid-1/DESIGN.md) | S20, still feed | 137 | 94 mol%, no water | Vacuum batch still | No. #1459 names an aqueous liquor, but the library's process is anhydrous |
| [acetic-acid-1](../acetic-acid-1/DESIGN.md) | Internal recycles | - | - | Recycled to the reactor | No: water is held low inside the loop |
| [terephthalic-acid-1](../terephthalic-acid-1/DESIGN.md), [isophthalic-acid-1](../isophthalic-acid-1/DESIGN.md) | Oxidation solvent, e.g. dryer vapour of 76.6 and 76.2 mol% acid | - | Mostly acid | Azeotropic column with n-propyl acetate | No: too concentrated for extraction (section 3) |

[mtbe-1](../mtbe-1/DESIGN.md) makes the solvent. Cellulose acetate (#731) has no folder; S4 reports 31 % acid in
such a plant's effluent, so it would be the closest match. Acetic acid **production** stays in `acetic-acid-1`
and `acetic-acid-oxidation-1` (#1414). #823, #306 and #174 were not compared.

No other folder changes here. A later change to acetic-anhydride-1 would replace C-401 and its assumed
3.0 MJ of steam per kg of water with this block's units, and compare the result with D-009 (section 5).

## 2. Sources

All were opened on 2026-12-27 unless marked not read. Facts are used in our own words; no text, table or
figure is reproduced. Reading a patent gives no right to practise it.

| Id | Source and locator | Read | Used for |
|---|---|---|---|
| S1 | [Li, Chien and Chen (2014)](https://skoge.folk.ntnu.no/prost/proceedings/adconip-2014/pdf/SUBS21TO40/0032/0032_FI.pdf), ADCONIP 2014, pp. 126-130 | yes | Simulated duties at 29 % acid |
| S2 | [Laitinen et al. (2026)](https://doi.org/10.1021/acs.iecr.5c03913), Ind. Eng. Chem. Res. 65, 2250-2257, TU Delft repository copy; copyrighted, facts only | yes; supporting information not read | Solvents at 1 to 10 % acid, economic limit |
| S3 | [Miao et al. (2007)](https://doi.org/10.1021/je060409p), J. Chem. Eng. Data 52, 789-793, in [NIST ThermoML](https://trc.nist.gov/ThermoML/10.1021/je060409p.html) | data file yes, paper **no** | 52 tie-line points, 293 to 318 K |
| S4 | [EP 0 134 650 B1](https://patents.google.com/patent/EP0134650B1/en), description, Example 1 | yes | Concentration ranges, high-boiling solvents, cellulose acetate effluent |
| S5 | [US 8 506 766 B2](https://patents.google.com/patent/US8506766B2/en), background, Table 3 | in part | Relative steam demand, ester hydrolysis |
| S6 | [US 2 395 010 A](https://patents.google.com/patent/US2395010A/en), description | in part, poor OCR | Amyl acetate as solvent and entrainer |
| S7 | [US 4 100 189 A](https://patents.google.com/patent/US4100189A/en), description, example | yes; the steam formula is missing from the text | Ammonia route below 3 % |
| S8 | [US 4 565 890 A](https://patents.google.com/patent/US4565890A/en), description | in part | Paracetamol liquor, stage range |
| S9 | [US 5 599 976 A](https://patents.google.com/patent/US5599976A/en), description | in part | Esterification with methanol |
| S10 | [Mixed-bed ion exchange study](https://pmc.ncbi.nlm.nih.gov/articles/PMC11697261/), CC BY 3.0 | in part | Adsorption on resin |
| S11 | [US EPA, MTBE in drinking water](https://archive.epa.gov/mtbe/web/html/water.html), archived | yes | Taste and odour range |
| S12 | `chemicals` 1.5.2 and `thermo` 0.6.1 (Python packages, ADR 0037) | computed | Heats of vaporisation, heat capacities, vapour pressure of water |
| - | Zhang and Wang (2009), [ThermoML](https://trc.nist.gov/ThermoML/10.1021/je800724g.html) | data file | **Not an independent check**: its salt-free points repeat those of S3 at 298 K |
| - | Ullmann, [Liquid-Liquid Extraction](https://doi.org/10.1002/14356007.b03_06), section 5.2, p. 43 | **not read** here; locator from #1459 | No number |

## 3. Options

Acetic acid and water form no azeotrope, but their volatilities close up towards pure water, so a plain
column needs many stages and a high reflux to keep acid out of the water (S1, S5).

S1 simulated the schemes on one basis: 107.8 t/h of feed at 29 % acid, 99 % acid product, 500 ppm acid in
the water. Our conversion divides the heating duty by the 31.2 t/h of acid (31 539 kg/h x 0.99).

| Option | Heating, MW (S1) | MJ/kg acid | Assessment |
|---|---|---|---|
| Direct distillation | 279.6 | 32.2 | Simple, no solvent. Sensible for acid above 50 % (S4) |
| Double-effect distillation, fully heat integrated | 128.1 | 14.8 | No solvent; two large columns, one under vacuum |
| Azeotropic distillation, isobutyl acetate | 86.3 | 10.0 | All feed water is evaporated. Best for concentrated or vapour feeds (S5) |
| Extraction and azeotropic distillation, EA | 70.0 | 8.1 | Most water leaves as liquid. EA dissolves more water and hydrolyses to ethanol |
| **Extraction and azeotropic distillation, MTBE** | 41.5 | 4.8 | Lowest duty in S1, but it rests on an azeotrope that section 5 finds too wet |

**Independent support.** S5 gives relative steam demands of 125 for plain distillation, 70 for azeotropic
distillation and 55 for extraction before it, all at 1000 ppm acid in the water (calculated for terephthalic acid
plant streams averaging 70 % acid). S2 also ranks MTBE
first at 10 % feed: 1.64 MW in the solvent column plus 0.78 MW in the stripper, against 2.30 plus 0.80 MW
with EA. For about 0.99 t/h of acid that is 8.8 and 11.2 MJ/kg.

**Other routes:**

| Route | Range | Why not here |
|---|---|---|
| High-boiling solvent, e.g. C7 to C9 ketones; acid distilled from the solvent | 10 to 50 % (S4) | Avoids boiling the solvent, but needs a further column. S4 finds the duty sensitive to the solvent blend |
| Reactive extraction with trioctylphosphine oxide | Below 10 % (S4, citing US 4 143 066, not read) | Heavy, costly extractant; suits pulp and fermentation liquors |
| Extract neutralised with ammonia, ammonium acetate split by heat | 0.5 to 3 % (S7) | Avoids evaporating the solvent; ammonia loop |
| Adsorption on ion-exchange resin, eluted with sulfuric acid | About 100 mg/L (S10) | Laboratory scale; the regenerant is consumed |
| Reaction with methanol to methyl acetate | Up to about 20 %, inside carbonylation plants (S9) | Useful only where methyl acetate is wanted |

**Deciding concentration.**

- **Above 50 %:** distillation, plain or azeotropic (S4, S5).
- **About 5 to 50 %:** extraction (S4). S5 recommends 10 to 50 %.
- **Below about 5 %:** S2 finds recovery uneconomic, on its own prices and the assumption that
  separation is half of the production cost. Biological treatment or the special routes above apply.

**Energy argument.** Extraction rejects most water as liquid. Heat then goes into boiling the solvent and
the small amount of water that dissolves with the acid. The heat per kg of acid rises as the feed gets
more dilute, because the solvent rate follows the water and not the acid.

## 4. Selected boundary and basis

**D-001 Boundary.** In: aqueous acid at the battery limit, solids-free, and solvent make-up. Out: glacial
acid, stripped water, a vent. Inside: feed cooler, extractor, solvent column, decanter, raffinate
stripper, heat exchange, solvent tank. Outside: removal of dissolved solids, salts or strong acids, biological
treatment, steam and cooling water supply.

**D-002 Scheme.** Extractor, then solvent column with MTBE and water overhead and glacial acid at the
bottom. The overhead condenses in a decanter. Its organic layer goes back to the extractor, and as
reflux to the column. Its water layer joins the raffinate in the stripper, whose overhead returns to the decanter
(the arrangement in S1 and S2).

**D-003 Solvent: MTBE, provisional.** Reasons: open tie lines (S3), low solubility of water in it, no ester
hydrolysis, a library producer, and the lowest duty within S1 and within S2. Section 5 does not confirm the
energy reason: it depends on the water content of the azeotrope (open point 2). Drawbacks: it boils at 55 °C
and is highly flammable; it is mobile in groundwater and tasted in water from about 20 to 40 µg/L (S11). **EA
is the fallback** where a site rules MTBE out, or if measured data remove the energy advantage. Diisopropyl
ether was rejected for its low distribution coefficient, 0.4 against 1.0 kg/kg (S2).

**D-004 Basis.** One case that consumers scale by their own rate:

| Item | Value | Status |
|---|---|---|
| Feed | 10 000 kg/h, 30 % acid, 70 % water, 25 °C, liquid | ASSUMED; near S1 (29 %) and S4 (31 %) |
| Feed range | 10 to 40 % | Lower end S5; upper end ASSUMED, to include acetic-anhydride-1 |
| Hours, location | 8000 h/a, generic European chemical site | ASSUMED |
| Extraction | 25 °C, near atmospheric pressure | ASSUMED; S3 has tie lines at 298.15 K |
| Solvent to feed | 2.5 kg/kg | Section 5; S1 uses 2.49 |
| Acid recovery | 99.5 % | The extraction recovery S2 sets |
| Product | 99.8 % acid, rest mainly water | ASSUMED; as acetic-anhydride-1 D-009 |
| Raffinate before stripping | 0.24 % acid to water, about 4.5 % MTBE | Section 5 |
| Stripped water | About 0.2 % acid; at most 1 mg/kg MTBE | Acid from the balance; MTBE limit ASSUMED |
| Solvent make-up | 1 kg/t acid, 3 kg/h | ASSUMED; ethylene-odh-1 uses 0.7 kg/t of EA. Vent losses decide it: 1 mg/kg in the water is only 0.007 kg/h |

| Balance, kg/h | Acid | Water | MTBE | Total |
|---|---|---|---|---|
| Feed | 3000 | 7000 | 0 | 10 000 |
| Solvent make-up | 0 | 0 | 3 | 3 |
| Glacial acid | 2985 | 6 | trace | 2991 |
| Stripped water | 15 | 6994 | below 0.01 | 7009 |
| Losses, mainly vent | 0 | 0 | 3 | 3 |

**D-005 Property basis.** Liquid-liquid: the tie lines of S3, interpolated. A model should use NRTL for
the extractor and decanter, and an activity model with Hayden-O'Connell vapour for the columns, because
acetic acid dimerises in the vapour (S1, S2). S1 prints NRTL parameters for MTBE and EA; they are not
copied here. Pure-component values: S12.

## 5. Hand check

### Equilibrium stages

Mass ratios remove most of the solubility effect: X is kg acid per kg water in the aqueous phase, Y kg acid
and w kg water per kg MTBE in the organic phase. Three tie lines of S3 at 298.15 K, converted by us:

| Point | X | Y | w |
|---|---|---|---|
| A | 0.0525 | 0.0499 | 0.0279 |
| B | 0.1277 | 0.1324 | 0.0463 |
| C | 0.1929 | 0.2395 | 0.0963 |

Below A, Y = 0.95 X. Between points, linear. Solvent: 25 000 kg/h of decanted organic with 1.1 % water
(275 kg/h) and 0.02 % acid (5 kg/h), both ASSUMED, so 24 720 kg/h of MTBE.

1. Acid in the raffinate: 3000 x 0.005 = 15 kg/h. Acid in the extract: 3000 + 5 - 15 = 2990 kg/h.
2. The raffinate takes 0.0452 / 0.9548 = 0.0473 kg MTBE per kg water, about 293 kg/h, and leaves 24 430 in the extract.
3. Extract: Y = 2990 / 24 430 = 0.1224, so w = 0.0279 + (0.1224 - 0.0499) / 0.0825 x 0.0184 = 0.0441, or
   1077 kg/h of water. Net water extracted: 1077 - 275 = 802. Water in the raffinate: 6198, taken as 6200.
4. Stages from the raffinate end. Acid to the next stage = acid in the organic phase + 15 - 5.

| Stage from raffinate | Acid in aqueous, kg/h | X | Y | Acid in organic, kg/h |
|---|---|---|---|---|
| 1 | 15 | 0.0024 | 0.0023 | 56 |
| 2 | 66 | 0.0107 | 0.0101 | 248 |
| 3 | 258 | 0.0416 | 0.0395 | 966 |
| 4 | 976 | 0.1574 | 0.1811 | 4425, above the 2990 needed |

**Result: 3 + (2990 - 966) / (4425 - 966) = 3.6, so 4 theoretical stages.** Holding the water rate constant
is the approximation. S1 uses 8 extraction trays, S2 15 stages at 10 % feed, and S8 names 5 to 10 stages for its liquor.
Proposed: 6 theoretical stages (ASSUMED margin); the device efficiency is open.

**Dilute-end screening of the solvent rate.** The extraction factor is E = 0.95 x MTBE / water in the raffinate.
E = 1 at 6200 / 0.95 = 6530 kg/h of MTBE, or 0.65 kg/kg of feed. Below this rate, many stages could not
strip the dilute end to a low acid content. This is a screening estimate, **not the minimum solvent** for 99.5 % recovery
from 30 % acid: at 6530 kg/h the extract would need Y of about 0.46, far beyond point C, where the
line Y = 0.95 X and the constant water rate no longer hold. The true minimum needs a stage calculation with a
fitted model up to the plait point (open point 3). The design rate has E = 3.8, and the table below, whose
extracts all lie within points A to C, has E from about 2.3 to 4.6. In that range the water in the extract guides the choice:

| Solvent, kg/h | Y | w | Water in extract | Water with solvent | Net water extracted, kg/h |
|---|---|---|---|---|---|
| 15 000 | 0.206 | 0.0805 | 1170 | 165 | 1005 |
| 20 000 | 0.154 | 0.0561 | 1094 | 220 | 874 |
| **25 000** | 0.122 | 0.0441 | 1077 | 275 | **802** |
| 30 000 | 0.102 | 0.0395 | 1159 | 330 | 829 |

This net water must leave overhead with MTBE, so the lowest value in the table, near 2.5 kg/kg, is also favourable
for the heat.

### Water content of the MTBE azeotrope

The heat depends on how much water one kg of MTBE vapour carries, and the sources disagree: S1 gives
4.0 % and S2 2.2 %, both at 52.6 °C. A bound settles part of it. The water vapour cannot exceed its
saturation pressure, 14.04 kPa at 52.6 °C (S12), taking the vapour as ideal:

- MTBE: at most 14.04 / 101.325 = 0.139 mol/mol, or **3.2 %**. S1's 4.0 % lies above this.
- S2's 2.2 % lies below the bound, so **the bound does not exclude it**. It corresponds to 0.099 mol/mol, or 10.0 kPa of
  water, 0.72 of saturation. Vapour in equilibrium with a separate water layer should be close to saturation, so
  2.2 % looks too dry for the heteroazeotrope. This is our argument, not a measurement.
- EA, as a test of the method: 31.74 / 101.325 = 0.313 mol/mol at 70.4 °C, or 8.5 %. S1 gives 8.47 % and S2 8.2 %.

This brief takes **3.1 %** (0.0320 kg/kg MTBE; ASSUMED activities of 0.99 for water and 0.95 for MTBE) as the
central case and carries both cited values through the balance.

### Duties

Organic reflux R carries 0.0111 kg water per kg MTBE. With a kg water per kg MTBE in the overhead, the water
balance is 1077 + 0.0111 R = a (24 430 + R):

| Water in overhead | a | R, kg/h MTBE | MTBE overhead, kg/h |
|---|---|---|---|
| 4.0 % (S1) | 0.0417 | 1930 | 26 300 |
| **3.1 %** | 0.0320 | 14 100 | 38 500 |
| 2.2 % (S2) | 0.0225 | 46 300 | 70 700 |

Each kg of MTBE removes only a - 0.0111 kg of water net, so the overhead rate rises steeply as a falls.

| Solvent column, MJ/h | 4.0 % water, as S1 | **3.1 % water** | 2.2 % water, as S2 |
|---|---|---|---|
| MTBE vaporised, 0.3227 MJ/kg | 8500 | 12 440 | 22 820 |
| Water vaporised, 1098, 1233 and 1591 kg/h, 2.376 MJ/kg | 2610 | 2930 | 3780 |
| Extract MTBE and water from 25 to 52 °C | 1570 | 1570 | 1570 |
| Reflux from 40 to 52 °C | 50 | 390 | 1280 |
| Acid from 25 to 118 °C, 2.26 kJ/(kg K) | 630 | 630 | 630 |
| **Total** | **13 360 = 3.7 MW** | **17 960 = 5.0 MW** | **30 080 = 8.4 MW** |

The 4.0 % column gives 4.5 MJ/kg acid. S1's simulated column needs 36.18 MW, or 4.2 MJ/kg, so the hand
method reproduces S1 within 7 % when it uses S1's azeotrope. It does not reproduce S2: at 2.2 % it gives
10.1 MJ/kg for the solvent column at 30 % acid, while S2 reports 6.0 at 10 % acid, where more would be expected. The
cause is open (the reflux, the decanter water content and the solvent rate are candidates); S2's supporting
information was not read.

The stripper is scaled from S1: 5.32 MW for 76.3 t/h of water is 0.25 MJ/kg, so 0.5 MW here.

| Result | 4.0 % water, S1 | **3.1 %, central estimate** | 2.2 % water, S2 |
|---|---|---|---|
| Steam heat | 4.2 MW | **5.5 MW** | 8.8 MW |
| Per kg acid recovered | 5.1 MJ | **6.6 MJ** | 10.7 MJ |
| Per kg water in the feed | 2.2 MJ | **2.8 MJ** | 4.5 MJ |
| Cooling | 4.0 MW | **5.3 MW** | 8.7 MW |

The range to quote is **5.1 to 10.7 MJ/kg acid**, with 6.6 as the central estimate. Its low end uses an azeotrope
above the saturation bound, so it is optimistic.

Cooling is the steam heat less 0.15 MW for products leaving at 40 °C. Heat losses, column heat
recovery and power are not counted; the reflux covers only the water balance, not extra stages.

**Comparison with the library.** Both are assumed duties, not measurements.

- acetic-anhydride-1, C-401: 979 kW for 768 kg/h of acid is 4.6 MJ/kg, at 39.5 % acid. This is below the whole
  range, so D-009 may be too low.
- ethylene-odh-1, with EA: 28.7 + 4.4 MW for 15.9 t/h of acid is 7.5 MJ/kg, at 18.9 % acid.

**Energy advantage of MTBE: conditional.** S1 finds 8.1 MJ/kg with EA at 29 % acid. Against that figure:

- At 4.0 and 3.1 % water, MTBE needs less heat: 5.1 and 6.6 MJ/kg.
- At 2.2 % water it needs **more**: 10.7 MJ/kg, about 30 % above EA.
- The two are equal at about 2.6 % water in the overhead.

S1 and S2 each rank MTBE first, S2 with its own 2.2 %, but at 10 % acid. Our balance cannot confirm that ranking
at 30 %. The comparison also sets a hand estimate against a simulation; EA was not put through the same hand
balance, for want of EA tie lines here. The advantage is therefore likely if the azeotrope is near 3.1 %, but
not established.

**What the check does not show.** It proves neither the acid content of the overhead nor the column stages,
and it does not cover impurities.

## 6. Open points

1. **Acceptance.** A person must accept the boundary, solvent and basis.
2. **Azeotrope.** Measured vapour-liquid-liquid data for water and MTBE are needed. Between 4.0 and 2.2 % water the duty
   doubles, and below about 2.6 % MTBE loses its energy advantage over EA (section 5). Settle this before
   confirming D-003, and put EA through the same balance.
3. **Property set.** Choose NRTL parameters that fit S3 and the corrected azeotrope. Check the licence before
   committing any. S3 is the only independent MTBE tie-line set found.
4. **Impurities.** Triethyl phosphate and ammonia (acetic-anhydride-1), paracetamol, formic acid and
   sulfuric acid each need a fate. Strong acid may split MTBE back into methanol and isobutene, the reverse of
   its synthesis; not quantified.
5. **MTBE limits.** The limit in the stripped water and the vent treatment depend on the site permit.
6. **Extractor.** Device, efficiency, flooding, entrainment and settling have no source yet.
   `cheme process extract` can cover the extractor once point 3 is settled.
7. **Solvent loss.** The make-up of 1 kg/t is ASSUMED; no plant figure was found.
8. **Heat recovery.** Double-effect operation or vapour recompression of the overhead is not assessed.
9. **Materials and hazards.** Hot acetic acid corrosion, MTBE flammability and peroxides need a review.
10. **Feed range.** At 10 % acid the solvent-to-feed ratio and duty need their own calculation; S2 finds
    8.8 MJ/kg.
11. **Registry.** Dilute acetic acid has no entry of its own in `chemicals/chemicals.yaml`; a dataset needs a
    decision on how to count recovered acid without treating it as new supply.
12. **Consumers.** Start with acetic-anhydride-1; cellulose acetate (#731) follows if that process is built.

**Next deliverable:** a balanced PFD of the design case with solved extractor, columns and decanter, after
points 1 to 3. S1 is the benchmark for duties at 29 % and S2 at 10 %.
