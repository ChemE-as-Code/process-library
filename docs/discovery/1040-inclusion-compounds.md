# Inclusion compounds — beta-cyclodextrin from starch

[Issue #1040](https://github.com/ChemE-as-Code/process-library/issues/1040) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · library priority P3

**Proposed brief, unreviewed.** No process ID is reserved. Calculation maturity is not assessed.

**Recommendation.** Use the laboratory precipitation route to estimate starch demand for the inclusion host itself.
Keep discovery priority pending. The example gives about **3.99 t dry starch per tonne of crystals**
(*calculated* below), but neither industrial deployment nor compliance with the food specification is verified.
The key release question is how much complexing solvent remains after drying.

## Product

| Item | Reference case | Basis |
| --- | --- | --- |
| Outlet | Bulk crystalline beta-cyclodextrin, food additive E 459 | Target grade [1, p. 167] |
| Selected release limits | At least 98% beta and at most 2% other cyclodextrins on an anhydrous basis, water at most 14%, trichloroethylene and toluene each at most 1 mg/kg | [1, p. 167], full specification applies |
| Functional unit | 1,000 kg dry product at dryer discharge, treated as pure beta for accounting | **ASSUMED**, no assay or moisture correction available for [2] |

## Routes and demonstrated scale

- Trichloroethylene precipitation followed by aqueous crystallisation gave 107 g mixed cyclodextrins and then 75.2 g dried beta crystals from 300 g soluble starch [2, p. 16, lines 18–32]. Select this bench batch because it weighs both isolation stages.
- Toluene is also identified as a precipitant [2, p. 15, lines 8–15]. Demonstrated batch size and isolated yield for that alternative are **OPEN**. No scale or recovery is transferred between solvents.

## Boundary

Start with purchased soluble starch. Specify partially hydrolysed feed to match [1, p. 167] (**ASSUMED** feed equivalence).
Upstream starch preparation and enzyme production are excluded. See the [starch and glucose chain](729-glucose-syrup-dextrose.md)
for upstream context. Liquefaction here means heated dissolution of the prepared feed. The example gives no separate jet cooking step.

Adjust to pH 6.5 and convert with *Bacillus circulans* B-65 cyclodextrin glycosyltransferase (CGTase)
at 40 °C for 30 h. Heat to 100 °C for 10 min, decolourise with activated carbon and filter.
Precipitate the mixed rings with trichloroethylene, filter and dry at 70 °C. Redissolve in water at
100 °C, cool through 20–25 °C and hold overnight at 4 °C. Filter, cold wash and dry at 70 °C
[2, pp. 15–16, examples 1–2]. End at bulk crystals and segregated side streams. Exclude packaging,
guest loading and off-site waste treatment.

## Material balance

All scaled figures are *calculated* per functional unit from [2, p. 16, lines 11–32].
Treat reported solids as dry, neglect hydrolysis end-group mass and use water density 1 kg/L (**ASSUMED**).
The scale factor F = 1,000/75.2 kg per reported gram, also L per reported mL.

| Input or internal flow | Quantity and calculation |
| --- | --- |
| Dry starch | 300 F = 3,989.36 kg |
| CGTase | 6 cyclodextrinogenic U/g × 3,989.36 × 1,000 ≈ 23.94 million U. At the example 1 concentrate strength of 12 U/mL, 300 × 6/12 = 150 mL per batch or 150 F = 1,994.68 L. **ASSUMED** separate addition at 1 kg/L |
| Water | Dissolution 6,000 F = 79,787.23 kg and redissolution 500 F = 6,648.94 kg. Additional wash W kg **OPEN** |
| Complexant | 1,200 F = 15,957.45 L gross. At **ASSUMED** 1.46 kg/L, 1,752 F = 23,297.87 kg. Recovery fraction r **OPEN**, recovered mass = 23,297.87 r kg, makeup = 23,297.87 (1 − r) kg. Credit zero recovery for screening (**ASSUMED**) |
| Acid/base and filtration | pH reagent A kg and carbon C kg **OPEN**. Separate filter aid 0 kg **ASSUMED** |
| Mixed dry intermediate | 107 F = 1,422.87 kg |

**Conversion and isolation.** The conversion trials at 6 U/g report 43.3% and 44.9% total cyclodextrins
after 24 and 48 h respectively [2, p. 14, table 8]. Conversion in the isolation batch is **OPEN**.
Its recovered mixed yield is *calculated* as 107/300 = 35.67% of starch. Crystallisation and washing
recover 75.2/107 = 70.28% of mixed solids, giving 75.2/300 = 25.07% overall (*calculated*).
Beta-specific crystallisation recovery is **OPEN** because the precipitate lacks a batch assay.

**Closure and effluents.** Assign all unrecovered starch equivalents before crystallisation to a syrup-bearing
filtrate and all subsequent losses to combined mother liquor and wash (**ASSUMED**). Dry outputs are
*calculated* as (300 − 107) F = 2,566.49 kg in filtrate, (107 − 75.2) F = 422.87 kg in liquor and
1,000 kg crystals. Mother liquor recycle is 0% and purge 100% (**ASSUMED**). Glucose/maltodextrin
content and saleability of the solvent-contacted syrup are **OPEN**.

For a total mass check, group all non-product water, enzyme preparation, reagents and solvent across
liquids, spent carbon and dryer exhaust. Assume no retention in dry product. At zero recovery their combined
mass B = (6,000 + 500 + 150 + 1,752) F + W + A + C kg. The *calculated* residual is
(300 F + B) − (1,000 + 193 F + 31.8 F + B) = **0 kg** before rounding.
This is bookkeeping closure. Wet waste flows, captured solvent and vent losses require measurements.

## Energy

**ASSUMED** for both dryers together, each filtered cake carries 0.5 kg water per kg dry solids.
Water evaporated is *calculated* as 0.5 × (1,422.87 + 1,000) = 1,211.44 kg.
Assume 2.33 MJ/kg evaporation, 75% dryer heat utilisation and saturated steam at 3 bar absolute
delivering 2.16 MJ/kg with saturated condensate returned at pressure. With no distribution losses,
*calculated* boiler heat transferred to steam is 1,211.44 × 2.33/0.75 = **3,764 MJ**,
or 3,764/2.16 ≈ 1,743 kg steam. At **ASSUMED** 85% boiler efficiency fuel heat is
3,764/0.85 ≈ 4,428 MJ. Solvent evaporation and recovery, liquor heating, refrigeration and power
are **OPEN**, so this estimate covers only water drying.

## Open points

Obtain a plant batch record with feed hydrolysis, enzyme activity assay, cake moisture and liquor analyses.
Verify food-use acceptability of the processing aids and test the finished lot against [1], especially
residual solvent. Establish a solvent capture balance and disposal route before crediting recycle or syrup sales.

## Source register

1. [Commission Regulation (EU) No 231/2012, consolidation of 9 May 2026](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:02012R0231-20260509#page=167), Annex, E 459, p. 167. Product definition and specifications.
2. [WO 2001/068809 A1, B. circulans B-65 and cyclodextrin production](https://patentimages.storage.googleapis.com/16/e8/89/b6218967301748/WO2001068809A1.pdf), printed pp. 14–16. Conversion trials, precipitation alternatives, enzyme concentrate and isolation batch.
