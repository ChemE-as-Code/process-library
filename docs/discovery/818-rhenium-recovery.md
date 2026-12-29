# Rhenium recovery: ammonium perrhenate and rhenium metal

**Unreviewed discovery brief for [#818](https://github.com/ChemE-as-Code/process-library/issues/818) under tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** Priority P2. No process ID is reserved. Maturity and review status are **not assessed**.

Numbers in parentheses point to the [source register](#source-register). **ASSUMED** marks a value chosen here, **OPEN** a value without a usable source, and *calculated* our own arithmetic. "kg Re" always means contained rhenium, never the mass of a salt.

**Recommended first model:** scrubber liquor from a molybdenite roaster, ion exchange, and crystallisation of ammonium perrhenate (APR). Hydrogen reduction to metal powder is a separate second dataset.

Five findings matter most:

1. **The host is about 2,400 times larger than the product.** One kg Re in APR needs about 2.4 t of molybdenite concentrate at 500 ppm Re (*calculated*).
2. **Gas capture is the weak point in the evidence.** No open source read here gives a measured scrubber capture. The screen assumes 95%.
3. **Neutralising the liquor could dominate the reagents.** The best documented ion-exchange test ran at pH 12. With acid liquor this may need about 130 kg NaOH per kg Re (*calculated* from two sources, an upper case).
4. **Allocation decides the footprint.** Rhenium carries about 0.03% of the shared roasting burden by mass, but 4–5% by value (*calculated*).
5. **Electricity is an estimate, not a measurement.** The screen uses 11 kWh per kg Re for APR and 13 kWh per kg Re for the reduction, both **ASSUMED**. The first depends mainly on how dilute the scrubber liquor is.

## Two products, two functional units

| | Ammonium perrhenate (APR) | Rhenium metal powder |
| --- | --- | --- |
| Formula | NH₄ReO₄ | Re |
| Rhenium content | 69.42 wt% (1, note 3) | 99.9 wt% for traded pellets (1, note 5). Powder grade is OPEN |
| Role | The main traded form (2, p. P12); feed for metal, catalysts and other salts | Superalloys and refractory alloys |
| Functional unit | **1 kg contained Re in APR** = 1.4405 kg pure dry APR (*calculated*) | **1 kg contained Re in powder** = 1.001 kg at 99.9 wt% (*calculated*) |
| Dataset gate | Dry, packed APR | Powder leaving the reduction furnace. Pressing and sintering to pellets are outside |

"Recovered perrhenate" is therefore the end of the first dataset. "Refined rhenium" starts from that APR. A result per kg APR must be divided by 0.6942 before it is compared with one per kg Re.

## Host operation and boundary

| Host | How rhenium arrives | Decision |
| --- | --- | --- |
| Molybdenite roaster | Re₂O₇ leaves with the sulfur dioxide and dissolves in the scrubber acid (2, p. P12) | **Reference.** Source of about 80% of mined rhenium (2, abstract) |
| Copper smelter | Same chemistry in the smelter gas cleaning; practised in Poland on resins (2) | Variant. Copper concentrate holds only about 10–50 ppm Re (3, §1) |
| Spent catalyst and superalloy scrap | Hydrometallurgical recycling (1) | Separate secondary route. The [spent hydroprocessing catalyst brief](1495-spent-hydroprocessing-catalyst-reclamation.md) covers the related Mo, V, Ni and Co catalysts, not platinum–rhenium reforming catalyst |

| Boundary | Content |
| --- | --- |
| Feed | Rhenium-bearing scrubber bleed at the roaster's gas-cleaning battery limit |
| Inside, APR dataset | Oxidation and pH adjustment, filtration, ion exchange, elution, evaporation, crystallisation, recrystallisation, drying, treatment of the bleed |
| Inside, metal dataset | APR charging, hydrogen reduction, ammonia and dust removal from the off-gas, powder handling |
| Host, outside | Mining, flotation, roasting, dust collection, gas scrubbing, sulfuric acid plant |
| Returned to host | Barren liquor with its dissolved molybdenum |

Scrubbing belongs to the host because the gas must be cleaned before the acid plant with or without rhenium recovery. Any extra scrubbing stage added for rhenium belongs to rhenium; whether a plant has one is OPEN. The balance below still starts at the concentrate, because the host losses set how much concentrate stands behind each kg Re.

## Named plants

- **Molymet, Chile.** Largest rhenium recovery plant in the world in 2019, at about 40 t/a Re. It makes APR, metal powder, briquettes and perrhenic acid from roasting at its Nos and Molynor plants. Nos has three roasters treating 43,000 t/a of concentrate in total (4, p. 62.3).
- **Langeloth, Pennsylvania (Centerra Gold).** Up to four multiple-hearth furnaces with capacity for over 40 million lb/a of contained Mo. It sells sulfuric acid and is able to make APR and rhenium pellets (5, p. 58). Rhenium capacity was 5 t/a in 2019 (4, p. 62.1).
- **Sierrita, Arizona (Freeport-McMoRan).** The only roaster at a US mine equipped for rhenium in 2012 (2, p. P3).
- **Kennecott smelter, Utah.** Ion-exchange unit on copper smelter liquor, about 1 t/a Re, stopped in early 2019 (4, p. 62.1).

Use Langeloth as the plant to document first: its roaster type and by-products are public. None of these sources states its scrubber or rhenium purification steps.

World mine production was about 81 t Re in 2025, with 30 t from Chile (1, p. 2).

## Purification route

| Route | Evidence | Decision |
| --- | --- | --- |
| Strong-base resin, thiocyanate elution, evaporative crystallisation | Laboratory tests on liquor from a commercial roaster, with closed-cycle results (6, Example IV). Developed by Kennecott (7, p. 1028) | **Reference for the balance**, because it is the only source here with loading, elution and crystallisation data on plant liquor. They come from [different operating points](#resin-operating-point) |
| Quaternary amine extraction, thiocyanate strip | Four stages extract 98.6% from a plant liquor (6, Example III) | Variant |
| Resin with ammonia elution | 97.3% desorbed by 6 vol% ammonia on resin D990 (8) | **Preferred improvement.** It avoids thiocyanate. The liquor and cycle data need checking |
| Tertiary amine extraction, ammonia strip | Up to 99.6% of Re in one stage after removing Mo (8) | Variant. It works in acid, so it may avoid the neutralisation |

The thiocyanate data are more than 50 years old. Current plants may use another eluant, so treat the reference as a calculation basis, not as current practice.

## Reactions

| Step | Balanced equation |
| --- | --- |
| Roast, rhenium | 4 ReS₂ + 15 O₂ → 2 Re₂O₇ + 8 SO₂ |
| Roast, molybdenum | 2 MoS₂ + 7 O₂ → 2 MoO₃ + 4 SO₂ |
| Scrubbing | Re₂O₇ + H₂O → 2 HReO₄ |
| Loading (R = resin site) | R–SCN + ReO₄⁻ → R–ReO₄ + SCN⁻ |
| Elution | R–ReO₄ + NH₄SCN → R–SCN + NH₄ReO₄ |
| Reduction (9, Eq. 1) | 2 NH₄ReO₄ + 7 H₂ → 2 Re + 2 NH₃ + 8 H₂O |

## Rhenium balance

### Stage recoveries

| Stage | Value used | Basis |
| --- | --- | --- |
| Concentrate grade | 500 ppm Re | **ASSUMED**, the middle of the typical 200–800 ppm (3, §1) |
| Volatilisation in the roaster | 90% | Industrial description, 1971 (7, p. 1028). A laboratory roast at 600 °C gave 89.3%, and 98.0% after an acid leach of the concentrate (10). Calcium and potassium hold rhenium in the calcine (3, §2.1.1) |
| Scrubber capture | 95% | **ASSUMED**. Measured value OPEN |
| Ion exchange, loading | 99.8% | Laboratory column on plant liquor, up to breakthrough at 55.5 g Re per L resin (6, Example IV). Holds only if loading stops there; see [operating point](#resin-operating-point) |
| Ion exchange, elution | 100% | "Virtually" complete in the closed cycles (6). Rhenium left on the resin stays in the loop |
| Crystallisation, with recycle | 98% | Kennecott process description (7, p. 1028). One pass gives only 85.0–87.4% (6, Table 6), so the mother liquor must be recycled |
| Recrystallisation | No net loss | **ASSUMED**; the mother liquor returns to the evaporator, as the patent proposes (6) |
| Reduction to metal | 99% | **ASSUMED**. Plant yield OPEN. A laboratory run left 69.63% of the APR mass, against 69.42% in theory, so no loss was visible at milligram scale (11) |

### Result

Per 1 kg Re in APR, *calculated*:

| Node | In, kg Re | Out, kg Re |
| --- | ---: | --- |
| Roaster | 1.1959 concentrate | 1.0763 off-gas + 0.1196 molybdenum oxide calcine |
| Scrubber | 1.0763 off-gas | 1.0225 liquor + 0.0538 not captured |
| Resin column | 1.0225 liquor | 1.0204 eluate + 0.0020 barren liquor |
| Crystallisation | 1.0204 eluate | 1.0000 APR + 0.0204 bleed |
| **Overall** | **1.1959** | **1.0000 APR + 0.1959 losses** |

- **To APR:** 0.90 × 0.95 × 0.998 × 0.98 = **83.6%** of the rhenium in the concentrate.
- **To metal:** 83.6% × 0.99 = **82.8%**. One kg Re in powder needs 1.0101 kg Re in APR, which is 1.455 kg APR.
- **Within the APR dataset alone** (liquor to APR): 0.998 × 0.98 = 97.8%.

**Cross-check.** USGS estimates US output with an 80% recovery from molybdenite concentrate (1, note 1). With the other stages unchanged, that corresponds to 90.9% scrubber capture. The two agree within the uncertainty, but the USGS value is an estimating factor and not a plant measurement.

**Sensitivity** of the recovery to APR (*calculated*):

| Volatilisation | Capture 85% | Capture 95% | Capture 99% |
| ---: | ---: | ---: | ---: |
| 80% | 66.5% | 74.3% | 77.5% |
| 90% | 74.8% | **83.6%** | 87.1% |
| 98% | 81.5% | 91.1% | 94.9% |

The host stages lose 0.173 of the 0.196 kg. Better resin or crystallisation can recover little of the rest.

## Host-size check

Per 1 kg Re in APR, *calculated*:

| Concentrate grade | Molybdenite concentrate |
| ---: | ---: |
| 200 ppm | 5.98 t |
| 500 ppm | **2.39 t** |
| 800 ppm | 1.49 t |

At 500 ppm, 50 wt% Mo as in the [molybdenum concentrate brief](784-molybdenum-concentrate.md), and complete conversion (**ASSUMED**), the host makes alongside each kg Re:

- 1,196 kg Mo, or 1,794 kg MoO₃;
- 1,597 kg SO₂ from molybdenite, or 2,445 kg H₂SO₄ if all of it is converted.

For metal powder, divide by 0.99. For copper concentrate at 10–50 ppm Re, at least 20–100 t is needed per kg Re even at 100% recovery.

**Against the named plants:**

- Nos at full load would give 43,000 t × 500 ppm × 0.836 = 18 t/a Re. The 40 t/a company capacity also serves other feeds and Molynor, so the two are compatible.
- Langeloth at 40 million lb/a Mo is about 36,300 t/a concentrate at 50 wt% Mo, or 15 t/a Re at 500 ppm. Its 5 t/a rhenium unit would match an average of only 165 ppm at full load. Its feed is low in rhenium, partly treated, or limited by the rhenium unit; which one is OPEN.

## Resin operating point

The patent (6, Example IV) does not report one connected cycle. It gives three operating points, and no single one has a full set of data:

| Point | Resin loading, g Re/L | Rhenium in the column effluent | What was measured there |
| --- | ---: | --- | --- |
| A. Breakthrough | 55.5 | 0.2% of the feed so far | Loading recovery of 99.8%. **No elution** |
| B. Overloaded | 89.7 | 43.8% of the feed concentration at the end | Elution profile (Table 5) |
| C. Closed cycles | 49.9–62.2 | 0.12–0.19 g/L at cut-off, from a feed of 0.29–0.36 g/L | Near-complete elution, and 85.0–87.4% crystallised per pass (Table 6). No eluate volumes |

A and B cannot be combined as they stand. A single column loaded to point B would recover only about 90% (*calculated*, **ASSUMED** linear rise of the effluent from A to B), not 99.8%.

**Reference: load to point A, and extrapolate the elution from point B at constant bed volumes.**

- At B, 335 mL of eluant passed 23 mL of resin: 14.6 bed volumes. The rich fractions 1–4 took 9.87 bed volumes and held 98.4% of the rhenium.
- The reference uses the same bed volumes at A (**ASSUMED**). The rich eluate is then weaker: 55.5 × 0.984 / 9.87 = **5.5 g/L Re**, not the 9.3 g/L measured at B.
- **Why bed volumes:** the eluant carries about 30 mol thiocyanate per mol Re at B, so supply of thiocyanate does not limit the elution. The volume that strips a fuller bed should also strip a less loaded one. The estimate is therefore on the high side for eluant and steam.
- **Support from C:** its loadings lie on both sides of 55.5 g/L, and elution was virtually complete. Its crystallisation yield is therefore used at A. Its effluent cut-offs are far above breakthrough, so the 99.8% does not apply to C.
- Eluted rhenium at B adds up to 104% of the stated loading. The volumes here are scaled to the loading, not to the eluted sum.

**Low case: two columns in series.** The first column is loaded to B and the second catches its slip. This could join the higher loading with 99.8% recovery and use the Table 5 profile without extrapolation. The patent did not test it, so the recovery is **ASSUMED**.

| Per 1 kg Re in APR, *calculated* | Reference, A | Low case, B in series |
| --- | ---: | ---: |
| Resin eluted per cycle | 18.4 L | 11.4 L, plus the second column |
| Eluant | 268 L | 166 L |
| Ammonium thiocyanate circulating, 1 mol/L | 20.4 kg | 12.6 kg |
| Rich eluate | 181 L at 5.5 g/L | 112 L at 8.9 g/L |
| Evaporator heat | 114 kWh | 70 kWh |

All rows start from 1.0204 kg Re eluted. Mother liquor returns as eluant, as in the patent, so its rhenium raises the eluate strength and not the volume to evaporate. The strengths above exclude this returned rhenium. An elution test at 55.5 g/L would replace the extrapolation.

## Reagents and utilities

Per 1 kg Re in APR, *calculated* unless noted.

| Item | Amount | Basis |
| --- | ---: | --- |
| Scrubber liquor treated | 3.2 m³ | At 0.32 g/L Re in plant liquor (6). The 2001 BREF gives 0.2–1.5 g/L after recirculation (14, §8.1.9.1), or 0.7–5.1 m³. A review gives only 5–70 mg/L (8), or 15–204 m³ |
| Molybdenum in that liquor | 24 kg | At 7.5 g/L Mo (6). About 2% of the Mo fed; it must go back to the host |
| Caustic soda, 100% | up to 130 kg | Neutralises 50 g/L H₂SO₄ (3, §2.1.1) in 3.2 m³. **Upper case:** acid and rhenium strengths come from different sources |
| Sodium sulfate formed | up to 231 kg | From the same case |
| Chlorine, or another oxidant | OPEN | The tests oxidised the liquor fully with chlorine (6). Dissolved SO₂ and Mo(V) set the demand |
| Resin in use | 18.4 L per cycle | Point A, 55.5 g/L loading. Life and replacement are OPEN |
| Ammonium thiocyanate, make-up | at least 0.42 kg | One mole leaves with the barren liquor per mole of Re loaded. Bleed and rinse losses are OPEN |
| Ammonium thiocyanate, circulating | 20.4 kg | 1 mol/L in 268 L eluant, extrapolated to point A. Low case 12.6 kg |
| Ammonia bound in APR | 0.091 kg | Comes from the thiocyanate here, or from ammonia in the ammonia-eluted variants |
| Water evaporated | about 181 L | The whole rich eluate, extrapolated to point A. Low case 112 L. Neglects the water left in the mother liquor (high side) and the recrystallisation water, which is OPEN |
| Evaporator heat, as steam | about 114 kWh | Single effect at 2,257 kJ/kg, no heat recovery. Low case 70 kWh. Sensible heat excluded |
| Electricity | **11 kWh**, range 5–21 | **ASSUMED**, built up [below](#electricity). Excludes the evaporator heat |

**Do not book the caustic without a check.** Either measure free acid and rhenium in one liquor, or choose an acid-side extraction. Until then report the balance with and without it.

**Reduction, per 1 kg Re in powder.** The first three rows are per kg Re reduced.

| Item | Amount | Basis |
| --- | ---: | --- |
| Hydrogen, stoichiometric | 0.0379 kg (0.42 Nm³) | *Calculated* from the reaction |
| Hydrogen, laboratory flow | 2.2 m³, about 5 times the minimum | *Calculated* from 60 g APR, 0.5 L/min and 3 h at up to 700 °C (9). Plant excess and recycle are OPEN |
| Ammonia and water in the off-gas | 0.091 kg and 0.387 kg | *Calculated* |
| APR | 1.455 kg | At 99% yield, **ASSUMED** |
| Electricity | **13 kWh**, range 4–26 | **ASSUMED**, by analogy with tungsten, [below](#electricity) |

The stoichiometric mass closes: 1.4405 + 0.0379 = 1.0000 + 0.0915 + 0.3870 kg, within rounding.

**Temperature:** full conversion is reported at 700 °C for 3 h (9), and below 375 °C in thermogravimetry (11). A patent used 950 °C and measured about 99.995% purity (12, Examples 1 and 2). The 2001 BREF describes two stages, at about 300–350 °C to the dioxide and 800 °C to the metal (14, §8.1.9.2). The first model can take one stage at 700 °C.

### Electricity

No metered value for either rhenium step was found. The BREF has a rhenium section but no energy figure for it (14, §8.2.1). Both values below are therefore screening estimates, per kg contained Re, for use until plant data exist.

**APR recovery: 11 kWh per kg Re in APR.** Every specific input is **ASSUMED**; the volumes and heat come from the reference case above.

| Load | Assumption | kWh per kg Re |
| --- | --- | ---: |
| Pumping liquor and eluant | 5 bar in total over 3.5 m³, 50% efficiency | 1.0 |
| Agitation for oxidation and pH adjustment | 0.5 kW/m³ for 2 h | 3.2 |
| Filtration | 1 kWh per m³ liquor | 3.2 |
| Cooling water and condenser for the evaporator | 2% of the 114 kWh heat | 2.3 |
| Crystalliser, centrifuge and dryer | Lump sum | 1.0 |
| **Total** | | **10.6, used as 11** |

- **Range 5–21 kWh:** half and double the total (**ASSUMED**), for the uncertain specific inputs.
- **Liquor strength matters more.** Pumping, agitation and filtration grow with the volume. With the other inputs unchanged, the total is about 5 kWh at 1.5 g/L Re, 15 kWh at 0.2 g/L, 37 kWh at 70 mg/L and 470 kWh at 5 mg/L (*calculated*).
- **Do not count the evaporator twice.** Its 114 kWh is steam. If it is heated electrically instead, the total becomes about 125 kWh per kg Re, before heater losses.
- Chlorine supply, ventilation, off-gas scrubbing and treatment of the bleed are not included.

**Reduction to metal: 13 kWh per kg Re in powder.**

- **Analogy:** the BREF gives 3,500–12,000 kWh/t for tungsten carbide production (14, Table 8.1), which a published life cycle study reads as the energy from ammonium paratungstate to carbide powder (15, §3.4). That is 3.7–12.8 kWh per kg contained W (*calculated*).
- **Why it fits:** both routes reduce an ammonium salt or its oxide with hydrogen in a furnace, and the hydrogen need is close: 0.033 kg/kg for W from WO₃ and 0.038 kg/kg for Re (*calculated*).
- **Where it does not fit:** the tungsten figure is energy, not stated to be electricity only, and it includes carburisation. Rhenium furnaces are far smaller and lose more heat per kg.
- **Choice:** the top of the tungsten range, taken as all electric (**ASSUMED**). The range runs from the low tungsten value to double the choice (**ASSUMED**).
- **Check:** heating the laboratory hydrogen flow to 700 °C takes only about 0.5 kWh per kg Re (*calculated*). Furnace losses and batch size would set the real demand, so it must be measured.
- Making the hydrogen is not included; hydrogen enters as its own input.

**Chain:** 1.0101 × 10.6 + 13 = about **24 kWh electricity per kg Re in powder**, from scrubber liquor and without the host.

## Product quality

Recrystallised APR from the closed cycles still held 0.02–0.075 wt% Mo (6, Table 6). That is far from the 99.99% APR used as feed in the reduction tests (9, 11). More recrystallisation, or better removal of molybdenum, is needed before the metal grade can be claimed. A buyer specification with impurity limits is OPEN.

## Co-products and allocation

When a dataset is built, allocation to this trace by-product must follow [system model §2](../system-model.md#2-multi-functionality).

1. **Subdivide first.** Ion exchange, crystallisation and reduction serve rhenium only and go fully to rhenium.
2. **Shared steps.** Mining, flotation and roasting serve molybdenum oxide, sulfuric acid and rhenium. No physical relationship is clear, so step 3 of the system model applies.
3. **The choice of rule.** Rhenium is below 1% of the output mass, so it does not enter the price test. That test compares molybdenum oxide with sulfuric acid. At $51/kg Mo (13; read here as per kg contained Mo in oxide), the oxide is worth about $34/kg; any acid price below $6.8/kg exceeds the ratio of 5 and gives **economic allocation**. A sourced acid price is needed to record this.

**Size of the effect** for the shared roasting step (*calculated*, 500 ppm case):

| Basis | Rhenium share |
| --- | ---: |
| Mass of APR against MoO₃ and H₂SO₄ | 0.034% |
| Value, Re at $2,300/kg, against Mo only | 3.6% |
| Value, Re at $3,313/kg, against Mo only | 5.2% |

The two values reflect an ambiguity: USGS lists APR at $2,300/kg for 2025 on a gross-weight basis (1). Read per kg of salt, this is $3,313/kg Re, which is more than the $2,600/kg given for metal pellets. Read per kg Re, it is below the metal, as expected. Check the basis with the price publisher before use.

A minor co-product without a price gets zero burden under the rule, so a missing rhenium price would silently make the feed burden-free. Prices also moved by 78% within one year (1), so use a multi-year average.

## Library interfaces

| Item | Relation |
| --- | --- |
| [#784](784-molybdenum-concentrate.md) | Supplies the concentrate. That brief does not state its rhenium grade |
| [#1095](https://github.com/ChemE-as-Code/process-library/issues/1095) | Owns molybdenite roasting. **It needs an outlet for rhenium-bearing scrubber bleed and an inlet for the barren liquor** |
| [Primary copper brief](777-primary-copper-smelting.md) | Host for the smelter variant |
| `sulfuric-acid-1` | Outlet for cleaned SO₂, on the host side; check its feed specification |
| `chlor-alkali-1` | Caustic soda and chlorine |
| `hydrogen-1`, `hydrogen-pem-electrolysis-1` | Hydrogen for reduction. The demand is small, so delivered cylinder gas is more likely |
| `ferromolybdenum-1` | Uses molybdenum oxide; no direct link to rhenium |
| `rhenium` in `lci/open/metals-alloys.yaml` | Screening factor of 450 kg CO₂-eq/kg for climate change. Compare with it later; do not use it as an input |

## Hazards and emissions

These points are our engineering judgement unless a source is given.

- Thiocyanate meeting chlorine or strong acid can release toxic cyanogen compounds. Keep the oxidation step and the eluant loop apart, and rinse the resin between them.
- Scrubber liquor also carries arsenic and selenium (6, col. 1). Their split and outlet are OPEN.
- Hydrogen furnaces need inert purging. The off-gas holds ammonia as well as hydrogen.
- Re₂O₇ is volatile, so air entering a hot furnace costs product.
- For rhenium production the 2001 BREF lists dust below 10 mg/Nm³ after bag filters, and below 5 mg/Nm³ where fine powder is handled (14, Table 8.9). That edition is superseded, so current emission limits are OPEN.

## Open points

1. Measured scrubber capture and rhenium slip to the acid plant.
2. One full liquor assay: Re, Mo, free acid, SO₂, As, Se and Fe.
3. The purification route a named plant uses today, with its eluant.
4. Oxidant, and resin or extractant make-up. Metered electricity for APR recovery, to replace the ASSUMED 11 kWh/kg Re.
5. Hydrogen excess and yield at plant scale. Metered furnace electricity, to replace the ASSUMED 13 kWh/kg Re.
6. Commercial APR and powder specifications.
7. The price basis for APR, and prices for sulfuric acid.
8. An elution profile at a loading of 55.5 g/L, or a test of two columns in series.

## Next deliverable

**One block flow diagram with a stream table per kg Re in APR**, from scrubber bleed to packed APR, closing Re, Mo, Na, S and water. Compare the pH 12 resin case with an acid-side extraction and ammonia strip. Settle point 2 first, and agree the bleed and return streams with #1095. The reduction step follows as its own dataset. Process ID, acceptance and further stages remain with the maintainers.

## Source register

Read on 2026-12-28; sources 14 and 15, and the tables of source 6, on 2026-12-29. Facts are restated with their source; no text, table or figure is copied.

| No. | Source | Read status and terms |
| --- | --- | --- |
| 1 | [USGS, Mineral Commodity Summaries 2026, Rhenium](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-rhenium.pdf) | Both pages read. US government public domain |
| 2 | [USGS, Professional Paper 1802-P, Rhenium (2017)](https://pubs.usgs.gov/pp/1802/p/pp1802p.pdf) | Passages on uses, recovery and production read. Public domain |
| 3 | [Shen et al., Minerals Engineering 161, 106719 (2021), accepted manuscript](https://research.abo.fi/ws/files/27587087/Accepted_vesion_Minerals_Engineering_Manuscript_Tesfaye.pdf) | §§1 and 2.1.1 read. CC BY-NC-ND, so facts only |
| 4 | [USGS, Minerals Yearbook 2019, Rhenium](https://pubs.usgs.gov/myb/vol1/2019/myb1-2019-rhenium.pdf) | Production and country sections read. Public domain |
| 5 | [Centerra Gold, Annual Information Form 2024](https://s205.q4cdn.com/276554285/files/doc_financials/2024/ar/Centerra-2024-AIF.pdf) | Langeloth section read. Company filing, facts only |
| 6 | [US 3,558,268, Kennecott (1971)](https://patents.google.com/patent/US3558268A/en) | Description and all examples read. Laboratory scale with plant liquor. Public patent, facts only |
| 7 | [US Bureau of Mines, Minerals Yearbook 1971, vol. I, Rhenium](https://asset.library.wisc.edu/1711.dl/RFPBSJPN63JHT86/E/file-e9f4c.pdf) | Pages 1023, 1025 and 1028 read. Public domain |
| 8 | [Jing et al., Separations 12(4), 89 (2025)](https://doi.org/10.3390/separations12040089) | Read in part, by extracts. A review: its values come from laboratory studies that were not read. Open access, facts only |
| 9 | [Metals 10(5), 640 (2020), hydrogen reduction of APR](https://www.mdpi.com/2075-4701/10/5/640) | Read by extracts. Laboratory work. CC BY 4.0 |
| 10 | [Li et al., Metals 6(11), 282 (2016)](https://www.mdpi.com/2075-4701/6/11/282) | Read by extracts. Laboratory work on a lead-rich concentrate with 321 g/t Re. CC BY 4.0 |
| 11 | [Zeng et al., Materials 16(17), 5936 (2023)](https://pmc.ncbi.nlm.nih.gov/articles/PMC10488601/) | Read by extracts. Thermogravimetry on 31.5 mg. CC BY 4.0 |
| 12 | [US 6,039,920 (2000)](https://patents.google.com/patent/US6039920A/en) | Examples read. Public patent, facts only |
| 13 | [USGS, Mineral Commodity Summaries 2026, Molybdenum](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-molybdenum.pdf) | Price table read. Public domain |
| 14 | [European Commission, BREF for the Non Ferrous Metals Industries, December 2001, archived copy](https://web.archive.org/web/2012id_/http://eippcb.jrc.ec.europa.eu/reference/BREF/nfm_bref_1201.pdf) | §§8.1.9 and 8.2.1 and the rhenium rows of Table 8.9 read. Superseded edition, facts only |
| 15 | [Furberg et al., Journal of Cleaner Production 209, 1126–1138 (2019), cemented carbide LCA](https://research.chalmers.se/publication/507067/file/507067_Fulltext.pdf) | Energy statements in §§3.3–3.5 read. Facts only |
| – | [Ullmann's, Rhenium and Rhenium Compounds](https://doi.org/10.1002/14356007.a23_199) | Discovery pointer from the issue. Not read here, no value used |

Patent status and freedom to operate were not checked.
