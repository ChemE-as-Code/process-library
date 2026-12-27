# Synthetic quartz crystals by hydrothermal growth

[Issue #1577](https://github.com/ChemE-as-Code/process-library/issues/1577) · P3 · defined brief for review · parents #306 and #174

**Recommendation: use one sodium carbonate batch as the first inventory case, and sodium hydroxide as the alternative.** The carbonate route is not claimed to be the better technology. It is the only one for which an open source was found that gives vessel size, cycle time, quartz transport and heat input for the same autoclave. The next deliverable is a single-batch inventory. No process ID is selected and nothing here is a design condition.

## Coverage and boundary

[Coverage](https://github.com/ChemE-as-Code/process-library/blob/main/coverage.yaml) has no entry for cultured quartz or for any other hydrothermally grown crystal.

| Neighbour | Relation |
| --- | --- |
| [quartz-sand-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/quartz-sand-1/DESIGN.md) (#1529) | Industrial sand only. It excludes high-purity quartz, so it **must not** be linked as nutrient. The nutrient supply is an open gap. |
| [Sapphire and ruby](1578-sapphire-ruby.md) (#1578) | Melt growth, different product and equipment. |
| Fused silica (#1363) | Open on 2026-12-27. A glassy product from quartz or synthetic silica: no overlap in product, but it may share the high-purity feed. |
| Semiconductor wafers and devices (#1235) | Open on 2026-12-27. Different materials and downstream steps: no overlap with as-grown quartz. |
| [chlor-alkali-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/chlor-alkali-1/DESIGN.md), [soda-ash-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/soda-ash-1/DESIGN.md) | Possible mineraliser suppliers. Grade fit not checked. |

- **In:** granular quartz nutrient (natural lascas or rejected cultured quartz), prepared seed plates, mineraliser, lithium additive if used, purified water, electricity.
- **Out:** cooled, inspected as-grown bars; rejected crystal; leftover nutrient; spent liquor; vented air and vapour; cleaning residues.
- **Excluded:** seed cutting (metered separately), lumbering, wafering, blanks and resonators, and purification of the nutrient. The US Geological Survey (USGS) also separates as-grown from lumbered quartz [S1, S2].
- **Geography:** not selected. China supplied 89% of US imports of unmounted piezoelectric quartz in 2021–24 [S1]. That is a trade share, not a production share. The energy data below come from a US patent of 1961.

## Route and mineraliser

Quartz changes phase at 573 °C [S3], so α-quartz must be grown below that temperature and not from a melt. The industrial method uses a temperature difference: quartz dissolves in the hot lower zone, convection carries it through a baffle, and it deposits on seeds in the cooler upper zone [S2, S4].

| Option | Evidence | Consequence |
| --- | --- | --- |
| Sodium carbonate, 0.5–0.83 M | One typical run: growth 350 °C, dissolution 365 °C, 80% fill, 10,000 psi (69 MPa) [S5] | **First case.** Lower pressure and a small temperature difference. |
| Sodium hydroxide, about 1 M | Growth 345 °C, nutrient 400 °C, 82% fill, about 22,000 psi (152 MPa) [S6]. A producer gives 300–320 °C, 380–400 °C and 130–145 MPa for an unspecified dilute alkali [S3]. | **Alternative.** Needs a stronger vessel. |
| Sodium silicate | Used by some Japanese producers. Its solubility rises faster with temperature than in NaOH, so growth is faster at equal temperature difference [S4]. | Keep as a variant. Dissolved silica enters with the charge and must be counted. |

Lithium salts are added in small amounts to improve resonator quality; one patent prefers 0.04–0.15 M nitrate or nitrite [S6]. Fused silica as nutrient needs a slow or inverted heat-up, because it dissolves too readily before it crystallises [S7, S8]. Exclude it from the first case.

Net transfer: SiO₂ (nutrient) → SiO₂ (crystal). Simplified dissolution: SiO₂ + 2 NaOH → Na₂SiO₃ + H₂O, reversed on deposition. The true silicate species, and the carbonate and CO₂ balance, need a speciation model. There is no catalyst and no conventional conversion or selectivity.

## One batch

1. **Load.** Weigh the nutrient into the lower basket. Fit the baffle and weighed seeds. Fill part of the *free* volume with solution and seal.
2. **Heat.** Bring both zones to temperature. In the carbonate example, air is bled off at about 150 °C [S5]. Pressure is set by fill and temperature.
3. **Grow.** Hold both zones. As crystals grow they obstruct convection, so the temperature difference may need adjusting to keep the rate constant [S9].
4. **Cool and unload.** Switch off, cool, depressurise and open. Cooling time was not found.
5. **Separate.** Weigh bars, rejects, leftover nutrient, wall deposits and liquor. Clean and restart.

Published run lengths: 30–60 days for a bar 1 inch thick, about 180 days at one producer [S2]; 2–6 months for large Z-plate crystals of 1–6 kg [S4]. Growth rates of 20–40 mil/day (0.5–1.0 mm/day) are quoted as typical [S7]. S6 reports about 70 mil/day for its fast run, but its wording leaves unclear whether that is per side or total.

Published scale: autoclaves 25–35 cm in bore and 3–5 m high, often with 100–150 kg of nutrient [S7]; one of 650 mm by 14 m by 1984 [S4]. No source read gives output per run at the larger scale.

### Mass basis

Weigh everything dry, as SiO₂:

- **Deposited quartz** = gross bars − seed mass remaining. Report initial seed mass too, since seeds can partly dissolve during heat-up [S7].
- **Nutrient consumed** = nutrient charged − nutrient recovered.
- **Closure:** nutrient consumed + silica in fresh liquor + seed mass lost = deposited quartz + silica in spent liquor + wall and stray deposits + losses.
- **Accepted yield** = accepted bar mass, less its seed, ÷ nutrient consumed. Count returned rejects once.

Use **1 kg of accepted deposited quartz** as the functional basis and show seed mass beside it. No measured overall yield was found. S10 reports that cracking can cost 15–50% of yield; this covers growth and later processing, so it is not a growth-only reject rate.

## Screening estimates

These use published values with stated assumptions. They are not plant data.

| Density used | Value | Reference condition | Basis |
| --- | ---: | --- | --- |
| Quartz | 2,649 kg/m³ | Temperature and pressure not stated by the source; ASSUMED to apply at loading, about 20 °C and 101.325 kPa | Producer value [S3] |
| Pure water | 998.2 kg/m³ | 20 °C, 101.325 kPa; loading at this condition is ASSUMED | Calculated with IAPWS-95 [S12] |
| Vessel steel | 7,850 kg/m³ | About 20 °C | ASSUMED, typical low-alloy steel |

**Heat input, carbonate case.** S5 describes a 79 L autoclave (8 in bore, 8 ft inside height) with 180–200 seeds, 4 kW heat input, an average of 2 lb/day of quartz transport and 40–45 days per run *including clean-out and restart*.

- 4 kW × 24 h ÷ 0.907 kg = **about 106 kWh per kg of quartz transported**, ASSUMING both are averages over the same period.
- ASSUMING transport on every day of the cycle gives 36–41 kg per run. This is an upper bound, since the cycle includes downtime. At 190 seeds it is about 0.2 kg per crystal, similar to the 0.24 kg estimated for older Y-bar crystals [S4].
- Heating the steel once needs about 80 kWh: roughly 1.5 t at the steel density above, from the stated 14 in outside diameter and an outside height near 106.5 in (the scan is unclear), ASSUMED 0.55 kJ/(kg K) and a 340 K rise, closure ignored. The run uses 3,800–4,300 kWh, so **steady heat loss dominates**.

The figure excludes rejects, water purification, seed preparation and auxiliaries. A larger vessel has less surface per unit volume, so do not scale it linearly. No modern metered value was found.

**Silica left in the liquor, hydroxide case.** S6 charges 31.78 kg of nutrient in a chamber of about 6 in × 132 in. At the quartz density above and 82% fill of the free volume, neglecting seeds and racks, this is about 40 L of 1 M solution containing 1.6 kg NaOH.

- An analysed spent growth liquor contained 4.8 wt% Na as NaOH and 6.9 wt% SiO₂ [S11], or 1.44 kg SiO₂ per kg NaOH equivalent.
- ASSUMING the same ratio here gives about 2.3 kg of silica in the liquor, **about 7% of the nutrient charged**. The two sources describe different plants, and the S11 liquor may have started as silicate, so this only shows that the term cannot be neglected.

**Pressure check.** Pure water at constant vessel volume was calculated with the IAPWS-95 equation of state [S12]. The density at temperature is ASSUMED to be fill × 998.2 kg/m³, the water density at loading, with no vessel expansion:

| Case | Reported (MPa) | Pure water, growth to dissolution temperature (MPa) |
| --- | ---: | ---: |
| S6, 82% fill, 345–400 °C | 152 | 159–239 |
| S6, 79% fill, 355–380 °C | 107 | 134–168 |
| S5, 80% fill, 350–365 °C | 69 | 140–160 |

Pure water is therefore not good enough to set pressure. Dissolved solids, vessel expansion, the quartz volume and the definition of fill may all contribute; the cause was not resolved. Do not size or rate a vessel from fill and a water equation of state.

## Quality

Choose the application first; the grade then fixes the growth rate, nutrient and additive.

- **Piezoelectric:** infrared absorption by hydroxyl (α at 3585, 3500 or 3410 cm⁻¹), inclusions, etch channels, twinning and usable Z-zone size. One producer guarantees α₃₅₈₅ ≤ 0.069 for its product [S3]. This is a vendor value, not a general limit.
- **Optical:** striae, inclusions and transmission matter more [S3].
- **Standard:** IEC 60758 covers synthetic quartz grades. Only its table of contents was seen. Its limits are not reproduced and must be taken from a licensed copy.

S6 reports 40 mil/day in its higher-quality run against about 70 in its fast run. Inclusions can form from iron in the autoclave and racks reacting with sodium and silica [S3].

## Liquor, waste and hazards

- **Spent liquor.** S11 states that it was often discarded, and proposes it as a silicon source for zeolite. No source read documents direct reuse for growth. Treat it as waste in the base case and give no credit. Reuse needs sodium, silica, lithium, iron and aluminium assays.
- **Neutralisation** would precipitate silica and create a salt load; neither was quantified.
- **Leftover nutrient and rejects.** US producers may feed rejected cultured quartz back [S1]. Track impurities over repeated returns.
- **Steel.** Vessel mass and life matter for the life-cycle inventory. One example uses a chromium steel [S5]. Service life was not found.
- **Hazards.** Stored energy in a very large hot vessel, hot caustic, and overpressure from overfilling. S7 says commercial autoclaves have failed catastrophically and that a 10% change in fill can more than double pressure at 350 °C. Nitrite or nitrate additives need their own review. Specialists must set the pressure design.

## Data gaps

| Needed | Status |
| --- | --- |
| Quartz solubility in NaOH and Na₂CO₃ at 300–400 °C against density | **Missing.** S7 gives only 2–5 wt% with mineraliser and 0.1–0.5 wt% in water. Obtain Laudise and Ballman (1961), [10.1021/j100826a028](https://doi.org/10.1021/j100826a028), and Taki and Yamada (1961), cited in S4. Neither was read. |
| Pressure–volume–temperature data for silica-bearing alkaline solution | **Missing.** See the pressure check. |
| Growth kinetics by crystal face, and convection through the baffle | Rates only; no fitted model collected. |
| Accepted yield, seed mass, leftover nutrient | **Missing.** Needs matched weigh tickets. |
| Metered electricity for heat-up, hold and auxiliaries at modern scale | **Missing.** |
| Cooling time, vessel life, liquor treatment, nutrient impurity limits | **Missing.** |

Suggested property approach: pure α-quartz and water as references, with an electrolyte model fitted to measured solubility and density. No vapour–liquid or liquid–liquid separation is involved in growth.

Reusable operations: batch electrical heating with heat loss, solids weighing, water purification and alkaline waste treatment. A two-zone transport crystalliser at high pressure is a model gap.

## Sources and read status

All were accessed on 2026-12-27. Facts are restated and calculations are our own. Free access gives no right to copy figures or text, or to practise a patent.

| | Source | Read | Reuse |
| --- | --- | --- | --- |
| S1 | USGS, [Mineral Commodity Summaries 2026, Quartz](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-quartz.pdf), 2 pp. | Cultured-crystal text and table | US government work |
| S2 | USGS, [Minerals Yearbook 2000, Silica](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/silica/780400.pdf), quartz crystal section, from p. 68.5 | Section read | US government work |
| S3 | NDK, [Synthetic Quartz Crystal](https://www.ndk.com/catalog/AN-SQC_GG_e.pdf), dated 2008 | Terms, manufacture and characteristics | Vendor copyright; facts only |
| S4 | [Production and Applications of Synthetic Quartz](https://doi.org/10.5772/intechopen.111593), IntechOpen, 2023 | Growth and scale-up passages | CC BY 3.0 |
| S5 | [US 3,013,867](https://patents.google.com/patent/US3013867A/en), Sawyer, 1961 | Description and example, scanned text | Patent; facts only |
| S6 | [US 3,356,463](https://patents.google.com/patent/US3356463A/en), Ballman et al., 1967 | Description and both examples, scanned text | Patent; facts only |
| S7 | [US 4,956,047](https://patents.google.com/patent/US4956047A/en), 1990 | Full description and claims | Patent; facts only |
| S8 | [US 5,135,603](https://patents.google.com/patent/US5135603A/en), 1992 | Excerpts | Patent; facts only |
| S9 | [US 3,805,044](https://patents.google.com/patent/US3805044A/en), Western Electric, filed 1971 | Excerpts | Patent; facts only |
| S10 | [US 3,976,535](https://patents.google.com/patent/US3976535A/en), 1976 | Excerpts | Patent; facts only |
| S11 | [WO 2025/142826](https://patents.google.com/patent/WO2025142826A1/en), 2025 | Background and liquor analysis, machine translation | Patent; facts only |
| S12 | IAPWS, [R6-95(2018)](https://iapws.org/technical-guidance/release/IAPWS-95), formulation for ordinary water | Release page only; values calculated with the open-source `iapws` Python package | Facts only |

The scanned text of S6 gives 0.1 M NaOH for its second run, below the 0.2 M minimum sodium in its own claim. Check the original page image before using that composition.

Pointer only: [Ullmann, Crystal Growth, pub2](https://doi.org/10.1002/14356007.a08_099.pub2), Sec. 7.6, pp. 569–570; Sec. 2.2, p. 537; Sec. 1.4, p. 532; Sec. 5.4, p. 553; Table 7, p. 575. The issue author reports reading these. The chapter was not opened for this brief and no value is taken from it.

## Decision and next step

Accept or change these provisional choices:

1. As-grown bars are the product; cutting is a separate process.
2. The first case is the S5 carbonate batch, at its published scale. Hydroxide follows once solubility and yield data exist.
3. The basis is 1 kg of accepted deposited quartz, seed mass shown separately.

Next deliverable: a **single-batch inventory** with matched weights for nutrient, seeds, bars, rejects and liquor, plus metered electricity. A balanced flowsheet should wait for solubility data. Annual capacity, site, power mix and product grade are open. Calculation maturity is not assessed. Maintainer review and Project updates remain pending. No move to 3D.
