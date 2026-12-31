# Pool water treatment for a school sports pool

[Issue #1371](https://github.com/ChemE-as-Code/process-library/issues/1371) ·
[Coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[Parent #306](https://github.com/ChemE-as-Code/process-library/issues/306) · P3

**Discovery only, unreviewed.** The service is maintaining **487.5 m³ of pool water for one operating week**.
The screening case circulates 27,300 m³ through treatment and purchases about **78.2 m³ of fresh water**.
Only the latter crosses the water supply meter. The same basin water passes through the filters many times.

## Operating evidence and scope

[The Polish field study, methods and results](https://pmc.ncbi.nlm.nih.gov/articles/PMC7589656/)
describes Pool A, a 25 m × 13 m school sports pool also open to the public. It reports about
2,450 visits per week, a 16-hour opening day, two filters, sodium hypochlorite disinfection,
twice-weekly washing with pool water and an annual water change. This documents operation of the
core route. The authors also observed elevated chloroform. Deployment of the complete configuration
below and its water quality performance remain **OPEN**.

**ASSUMED** indoor, deck-level basin with a 1 m shallow end and 1.5 m mean depth.
Surface area is 325 m² and reference volume is 325 × 1.5 = 487.5 m³, excluding pipe and tank hold-up.
Use a normal seven-day week between annual drains. The boundary includes the basin, overflow
balance tank, circulation pumps, sand filters and chemical controls. Water returns to the basin
after filtration and disinfection. Monitor free chlorine and pH, with separate feeds of sodium
hypochlorite and hydrochloric acid for pH correction. The filter medium and acid choice are
**ASSUMED** from the [PWTAG Code of Practice, §6.14](https://pwtag.org/wp-content/uploads/PWTAG-Code-of-Practice-Amend-9th-July-2025-.pdf)
and [PWTAG TN40](https://pwtag.org/choosing-an-acid-pH-correctant-september-2018/).

Count potable makeup at entry, evaporation to room air, water carried away by swimmers and
liquid waste to the drain. Exclude showers, building ventilation, heating, initial fill,
annual drain/refill and downstream wastewater treatment. Annual accounting would need the
actual drain volume and weeks in service.

## Circulation and renewal

Use the [PWTAG Code, §§3.6–3.10](https://pwtag.org/wp-content/uploads/PWTAG-Code-of-Practice-Amend-9th-July-2025-.pdf)
as a design comparison. **ASSUMED** three hours per turnover, the long end of its 2.5–3 h
range for this public pool geometry, and continuous equivalent full flow for 168 h.
Flow is 487.5 / 3 = **162.5 m³/h**, giving 168 / 3 = **56 nominal turnovers** and
162.5 × 168 = 27,300 m³/week. Peak hourly attendance, mixing, wash interruptions and
overnight speed changes are **OPEN**. Weekly visits alone cannot verify peak capacity.

For dissolved contaminants, count liquid withdrawn and replaced. Evaporation leaves
nonvolatile solutes behind. **ASSUMED** each visit counts as one bather and the PWTAG
30 L/bather benchmark applies to liquid renewal. Credit backwash once against that target.

| Weekly quantity | Calculation | m³/week |
| --- | --- | ---: |
| Liquid renewal target | 2,450 × 30 / 1,000 | 73.50 |
| Backwash to drain | 2 × 6.5 m² × 30 m/h × 6/60 h | 39.00 |
| Additional bleed before other losses | 73.50 − 39.00 | 34.50 |
| Evaporation | 325 × (112 × 0.099 + 56 × 0.060) / 1,000 | 4.70 |
| Potable makeup at steady volume | 39.00 + 34.50 + 4.70 | 78.20 |

- **ASSUMED** filtration velocity 25 m/h gives 162.5 / 25 = 6.5 m² total bed area.
  Each wash covers both beds in sequence. The wash velocity and **ASSUMED** six minutes
  per bed use [PWTAG TN32](https://pwtag.org/balance-tank-design-for-deck-level-pools-january-2016/).
- **ASSUMED** uncovered, occupied 16 × 7 = 112 h and empty 56 h. Transfer the sports pool
  rates in kg/(m² h) from an [indoor model experiment](https://journals.pcz.pl/instal/en/article/view/27)
  at 26 °C water, 28 °C air and 44% relative humidity, using approximately 1,000 kg/m³.
  Pool A ran warmer. Actual humidity, occupancy and evaporation are **OPEN**.

The table assumes negligible chemical carrier volume and no separately counted losses (**ASSUMED**).
Let L be measured additional pool water lost through rinse, splash, carryout, sampling and leaks
in m³/week, excluding overflow returned to the tank. With these losses credited, bleed becomes
max(0, 34.50 − L) and makeup is 39.00 + bleed + L + 4.70. Thus the first 34.50 m³ of L
displaces planned bleed. Baseline liquid renewal is 73.50 / 487.5 = **15.1% of basin volume
per week**. This ratio does not measure the fraction of original water removed from a mixed pool.

## Chemical and electricity estimates

The [CDC 2018 MAHC Annex, contamination burden discussion](https://stacks.cdc.gov/view/cdc/152355/cdc_152355_DS1.pdf#page=35)
reports wide variation in bather chlorine demand. As a high-demand sensitivity only,
**ASSUMED** 10 g available chlorine as Cl₂ per visit, the highest observation cited there,
gives 2,450 × 10 / 1,000 = **24.5 kg Cl₂ equivalent/week** attributable to bathers.
At the nominal 13% available chlorine of the library's `sodium-hypochlorite-1` design brief,
that corresponds to 24.5 / 0.13 ≈ 188 kg solution. A residual measurement cannot establish
feed consumption. **OPEN** are actual feed logs, delivered strength, background demand,
decay and residual discharged. For potential supplier `hydrogen-chloride-1`, multiply
weekly kilograms of 33 wt% solution by 0.33 for kg active HCl. Acid use needs measured
feed or a balance including makeup alkalinity and hypochlorite excess caustic.

For circulation alone, **ASSUMED** 10 m total head and 65% combined pump and drive efficiency
as a sensitivity. Electrical work is 1,000 × 9.81 × 10 × 27,300 / (0.65 × 3,600,000)
= **1,145 kWh/week**, using SI units and 3.6 MJ/kWh. Each metre of head changes this by
about 114 kWh/week at fixed efficiency. [PWTAG TN49](https://pwtag.org/pool-circulation-pumps-variable-speed-drives/)
explains how filter loading and speed control affect duty.

**Keep at discovery** pending matched meter and attendance records, measured pump duty,
wash and dosing electricity, wash volumes, actual bleed, media replacement, any coagulant
feed, and wastewater and air emissions including disinfection by-products.
