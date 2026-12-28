# Vanadium: titaniferous magnetite to vanadium pentoxide flake

[Issue #799](https://github.com/ChemE-as-Code/process-library/issues/799) ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · P2.
No process ID is reserved. Calculation maturity and review: **not assessed**.

**Recommendation: model soda roasting of vanadium-bearing magnetite concentrate to fused V₂O₅ flake.** The reference plant is Maracás Menchen in Brazil, run by Largo. The product is the oxide. Ferrovanadium is a second process with its own basis, given separately below.

**ASSUMED** marks our own choices, *Calculated* marks results of the script on this page, and **OPEN** marks what we could not source. Numbers in brackets point to the source register.

## Routes and products

"One tonne of vanadium" can mean oxide, alloy or contained metal. Every dataset must name the product **and** its vanadium content.

| Feed | Route | Product | Where it belongs |
| --- | --- | --- | --- |
| **Magnetite concentrate, 3.28% V₂O₅** | Soda roast, water leach, ammonium metavanadate, fusion | **V₂O₅ flake** | **This brief, first model** |
| Vanadium slag from steelmaking, usually 8–21% V₂O₅ [5, p. 1] | Sodium roast and water leach, or calcium roast and dilute acid leach | V₂O₅ | Second model; needs a steelworks that makes the slag |
| Spent catalysts, ash, petroleum residues | Roast or acid digestion, then precipitation | V₂O₅, ferrovanadium | [Brief #1495](1495-spent-hydroprocessing-catalyst-reclamation.md) and #960 |
| V₂O₅ or V₂O₃ | Reduction with aluminium and iron | Ferrovanadium, about 80% V | Separate entry; first balance below |

**Why ore first.** Two operating plants publish recoveries by stage for this route [1, 2], and one also publishes monthly reagent and energy use [2]. For slag we found laboratory data only [5].

**What that choice leaves out.** Slag is the larger route. China mined an estimated 82,000 t of vanadium in 2025 out of 110,000 t worldwide, mostly as a co-product of steelmaking [3]. An ore-fed dataset must not stand for the world mix.

**Industrial relevance.** Maracás made 9,264 t of V₂O₅ in 2024 [4, printed p. 24]. Its capacity is 13,200 t/a [1, p. 347]. The second plant is Vametco in South Africa, which makes a vanadium nitride product called Nitrovan [2].

## Basis and boundary

- **Functional unit:** 1 t of V₂O₅ contained in flake. This is 1.015 t of flake at the guaranteed 98.5% grade [4, glossary; read as V₂O₅ content], or 0.560 t of vanadium (*Calculated*).
- **ASSUMED:** the plant's reported tonnes of V₂O₅ are contained oxide. If they are tonnes of flake, all values per tonne rise by 1.5%.
- **Inside:** roasting, cooling, grinding, leaching, residue washing, silica removal, precipitation, salt recovery, drying, ammonia removal, fusion and flaking.
- **Outside:** mining, crushing, magnetic separation and ilmenite flotation. They form an upstream entry, so that ilmenite is allocated where it separates.

**Sequence at Maracás** [1, pp. 351–353]. Roast concentrate with soda ash in a rotary kiln at about 1,100 °C. Grind the calcine and leach it in hot water to about 110 g/L V₂O₅. Remove silica with aluminium sulfate and sulfuric acid while the pH falls from 11 to 8. Precipitate ammonium metavanadate with ammonium sulfate below 40 °C. Drive off ammonia at 600 °C, then melt the oxide at 900 °C and cast it into flake. Evaporation returns ammonium sulfate to precipitation and part of the sodium sulfate to the kiln.

## Screening balance: V₂O₅

### Vanadium by stage

Maracás 2020 production data [1, Table 17-1, p. 348]: concentrate 3.28% V₂O₅, roast and leach recovery 89.7%, chemical plant recovery 96.3%. All other values are *Calculated*, in kg V₂O₅ per tonne of V₂O₅ in flake.

| Stage | In | Out to next stage | Lost | Where it goes |
| --- | ---: | ---: | ---: | --- |
| Roast, leach and wash | 1,157.7 | 1,038.4 | 119.2 | Leach residue |
| Silica removal to flake | 1,038.4 | 1,000.0 | 38.4 | Silica cake, salt purge, dust; split **OPEN** |

The recovery is 0.897 × 0.963 = **86.4%** from concentrate to flake. The demand is 1,157.7 / 0.0328 = **35.3 t of concentrate per tonne of V₂O₅**.

**Check against output.** The same table gives 1,296,084 t of ore and a 32% yield of magnetic concentrate. That is 414,747 t of concentrate, which should give 11,751 t of V₂O₅. The plant reported 11,825 t. The **residual is −74 t, or 0.6%**.

**One figure does not fit.** The table also states 81.5% overall recovery from ore. Reported output over ore tonnage and grade (1.07% V₂O₅) gives 85.3%. The two roast and chemical recoveries are not affected. The cause is **OPEN**; use neither figure for the mine entry yet.

### Materials

| In | kg/t V₂O₅ | Basis |
| --- | ---: | --- |
| Magnetite concentrate, dry | 35,295 | Balance above |
| Soda ash | 2,294 | 65 kg/t concentrate [1, p. 351] |
| Ammonium sulfate | 726 | Stoichiometric, 1 mol per mol V₂O₅. Net make-up **OPEN** |
| Sulfuric acid | 398 | [1, p. 352]; "per t" ASSUMED to mean per tonne of V₂O₅ |
| Aluminium sulfate | 111 | As sulfuric acid; counted as anhydrous (ASSUMED) |
| Oxygen from air | 1,058 | Magnetite to hematite, all iron as Fe₃O₄ (ASSUMED) |
| **Total** | **39,883** | |

| Out | kg/t V₂O₅ | Basis |
| --- | ---: | --- |
| V₂O₅ flake, 98.5% | 1,015 | Functional unit |
| Leach residue, dry | 36,942 | Iron balance, below |
| CO₂ from soda ash | 953 | All carbonate decomposes (ASSUMED) |
| Ammonia released | 187 | 2 mol per mol V₂O₅, before scrubbing or burning |
| Water from metavanadate | 99 | 1 mol per mol V₂O₅ |
| SO₂ from the kiln | 274 | 120 g/s [1, Table 20-8, p. 418] over 7,500 h/a; hours ASSUMED to apply, see [operating hours](#operating-hours) |
| V₂O₅ lost in the chemical plant | 38 | Stage table |
| **Total** | **39,508** | |
| **Residual, in − out** | **374** | **0.9% of the input** |

The residual has to hold the silica cake and the sodium sulfate and chloride purge. It is **not** a measurement of them: a 1% error in the residue mass is about as large. Combustion of fuel, moisture and process water are left out of both tables. Totals and residual use unrounded values.

- **Residue.** The plant's cake holds 60% Fe and 10% moisture [1, p. 351]. The concentrate assay is ASSUMED at 62.8% Fe, from a sample of the neighbouring Gulçari A Norte deposit with 3.25% V₂O₅ [1, Table 13-25, p. 220]. Iron then gives 35,295 × 0.628 / 0.60 = 36,942 kg dry, or 41.0 t wet. It carries 0.32% V₂O₅ (*Calculated*).
- **Soda ash.** Forming NaVO₃ needs only 605 kg. The rest reacts with silica and other gangue, or leaves as salt.
- **SO₂.** The rate comes from a 2015 emission model, the hours and tonnage from 2020. We ASSUMED the kiln emits at that rate in every operating hour. The value shows the order of magnitude only.
- **Sulfur does not close.** The three sulfur-bearing reagents bring in 338 kg of sulfur. The kiln SO₂ takes out 137 kg. The other 200 kg equals 888 kg of sodium sulfate, more than twice the whole mass residual. Fuel sulfur would widen the gap. Either ammonium sulfate make-up is lower than stoichiometric, or salt leaves in the residue. This is the first thing to resolve.

### Leach water

This is a screening basis for the leach and wash circuit, not a measured water balance. All volumes are *Calculated*, in m³ per tonne of V₂O₅. One m³ of liquor is counted as one m³ of water (ASSUMED), which overstates its water content because of the dissolved salts.

| Quantity | m³/t V₂O₅ | Basis |
| --- | ---: | --- |
| **1. Pregnant liquor** leaving the circuit | **9.4** | 1,038.4 kg V₂O₅ at about 110 g/L [1, p. 351] |
| 2. Water leaving in the washed residue | 4.1 | 10% moisture [1, p. 351] in 41.0 t of wet cake |
| **3. Total water the circuit needs** | **13.5** | 1 + 2; hot-leach evaporation neglected (ASSUMED) |
| 4. Wash water, part of 3 | 4.1 | One displacement of the cake moisture (ASSUMED); real wash ratio **OPEN** |
| 5. Recycled condensate, upper bound | 7.4 | 1, less 1.8 in the salt purge and 0.2 in the metavanadate cake |
| **6. Fresh water to the circuit** | **6.2–13.5** | 3 − 5 with full condensate return, or 3 with none |

- **Liquor volume is not fresh water use.** The liquor passes on to the chemical plant, where evaporation recovers water from the spent liquor [1, p. 352]. How much returns to leaching is **OPEN**.
- **Washing is not an extra demand.** We ASSUMED that wash filtrate returns to the leach, as Vametco reports [2, printed p. 121]. Its water then leaves as liquor or cake moisture and is already in line 3. More washing would dilute the liquor or replace leach water.
- **Full recycle still needs fresh water.** The 6.2 m³ replaces what leaves in residue, purge and metavanadate cake. Returned drainage from the residue stack would lower it; that flow is **OPEN**.
- **Purge and cake inputs.** The purge is 2.9 m³/h [1, p. 414] over 7,500 h/a and 2020 output; we ASSUMED both apply to it. The metavanadate cake is read as 15% moisture [1, p. 353].
- **Check on the liquor.** The plant pumps 17 m³/h to precipitation [1, p. 352]. Over 7,500 h/a this is 10.8 m³/t, 14% above line 1. The flow may be a design value.
- **Sensitivity.** Vametco targets 30 g/L [2, printed p. 121] without saying whether this means V or V₂O₅. At that strength line 1 would be 19 or 35 m³/t. Liquor strength sets both the water and the evaporation load.

### Check against Vametco

Vametco lists monthly quantities beside costs per kg of vanadium [2, Tables 8-6 and 8-7, printed pp. 122–123]. Dividing the soda-ash cost by its cost per kg gives 244.4 t of vanadium per month. The coal and ammonium sulfate rows give the same figure within 0.1%. Its annual balance [2, Table 8-12, printed p. 128] then implies 29,344 t of kiln feed per month at 1.13% V, or 2.02% V₂O₅.

| Quantity (*Calculated*) | Maracás | Vametco | Reading |
| --- | ---: | ---: | --- |
| Soda ash, kg/t concentrate | 65 | 71 | Agrees; scale it with concentrate, not with product |
| Kiln fuel, kg/t concentrate | 34 oil | 64 coal | Different fuels |
| Recovery, concentrate to metavanadate | 86.4% to flake | 75.6% | Vametco's feed is leaner. The Maracás plan also drops to 76.0% in roast and leach at 2.18% V₂O₅ [1, p. 348] |
| Ammonium sulfate, kg/t V₂O₅ | 726 stoichiometric | 777 bought | Supports a make-up near stoichiometric where ammonia is not recovered in full |
| Sulfuric acid, kg/t V₂O₅ | 398 | 259 | Same order; supports the ASSUMED basis |

Vametco's product is a nitride, so its values are per tonne of V₂O₅ equivalent in final product. The quantities are budget figures and not a metered year.

## Energy

### Operating hours

**All annual rates here use 7,500 h/a.** This is the plant operating time in the 2020 column of the Maracás design criteria [1, Table 17-1, p. 348]. It is not a metered run time for the kiln, the motors or the stacks. Applying it to each of them is **ASSUMED**.

Hourly rates scale in direct proportion to it. The 87% availability in the same table would give 7,621 h/a and raise the results by 1.6%. Continuous running, 8,760 h/a, would raise them by 17%. This affects motor power, SO₂, ammonia and salt purge. It does not affect the vanadium balance, reagents or kiln fuel, which come from ratios per tonne.

### Use by step

| Use | Rate in the source | Per t V₂O₅ (*Calculated*) | Measurement point |
| --- | --- | ---: | --- |
| Kiln fuel, heavy oil and diesel | 34 kg/t concentrate [1, p. 351] | 1,200 kg, about 48.5 GJ | Fuel at the kiln |
| Power, roasting to flake | 8,264 metric hp installed [1, Table 18-1, p. 359] | **3,855 kWh**, high estimate | Listed equipment at full load for 7,500 h/a (both ASSUMED); not metered |
| Power, whole site | 21,308 metric hp installed [1, p. 359] | 9,940 kWh, high estimate | As above, with crushing and milling |
| Steam, dryer, ammonia removal and fusion | – | **OPEN** | Two oil-fired boilers of 5,200 kg/h are installed [1, p. 358] |

The heating value of 40.4 MJ/kg and 87% carbon in the oil are ASSUMED. Oil then gives 3.83 t of CO₂ and soda ash 0.95 t. **Direct CO₂ is about 4.8 t/t V₂O₅**, without boilers, dryers, electricity or mining.

**Electricity is a full-load estimate, not a consumption figure.** Real loads are below nameplate, which lowers it. Longer running raises it, to 4,503 kWh for roasting to flake at 8,760 h/a. The list does not say whether it includes the heating of the electric ammonia-removal kiln, so the value is not a strict ceiling.

**Two warnings.** Vametco buys 17,400 kWh per tonne of V₂O₅ equivalent, but this includes the mine, the mills and the nitriding furnaces. The Australian Vanadium study plans 5.33 TJ/d of gas for 11,200 t/a of V₂O₅ [6, pp. 1 and 33], or 174 GJ/t. That includes its power plant and a concentrate of only about 1.4% V₂O₅. Neither figure is a benchmark for the kiln.

**Site water.** This is a different quantity from the [leach water](#leach-water) above. The Maracás ore plant received 46,575 m³ of treated water per month in 2021 [1, p. 356]. Over 2020 output this is 47 m³/t V₂O₅, with ore milling included. The share that goes to leaching and washing is **OPEN**, so it neither confirms nor replaces the 6.2–13.5 m³/t.

## Ferrovanadium: a separate basis

**Functional unit: 1 t of vanadium contained in FeV80**, equal to 1.25 t of alloy. Do not add these values to the table per tonne of V₂O₅.

| Per t contained V | V₂O₅ + Al, stoichiometric | V₂O₃ + Al, stoichiometric | V₂O₃ + Al, South African plant [7] |
| --- | ---: | ---: | ---: |
| Vanadium oxide, kg | 1,785 | 1,471 | 1,513 |
| Aluminium, kg | 883 | 530 | 550 |
| Iron scrap, kg | 250 | 250 | 213 |
| Lime, kg | – | – | 325 |
| Slag, kg | 1,668 as Al₂O₃ | 1,001 as Al₂O₃ | 1,538 |
| Arc furnace power, kWh | – | – | 1,375 |

- **Reactions:** 3 V₂O₅ + 10 Al → 6 V + 5 Al₂O₃, and V₂O₃ + 2 Al → 2 V + Al₂O₃.
- **Plant column.** The source gives approximate values per tonne of alloy [7, printed pp. 10–11]; we divided by 0.80. Vanadium recovery is 97.3% and aluminium is 4% above stoichiometric (*Calculated*).
- **Open residual.** Per tonne of alloy, 2,080 kg goes in and 2,230 kg comes out: **−150 kg**. The author puts about 140 kg down to wear of the magnesia lining.
- **The oxide decides the aluminium.** V₂O₃ needs 40% less than V₂O₅ but external heat. V₂O₅ reduction is self-sustaining [8, printed p. 515].
- **Silicon route.** 2 V₂O₅ + 5 Si → 4 V + 5 SiO₂ needs 689 kg Si per tonne of vanadium. Recovery rarely exceeds 75–80% [7, printed p. 4].
- **The EU survey of 2001 differs.** It gives 800–1,000 kg of aluminium and 2,200–2,800 kWh per tonne of alloy [8, Table 9.7, printed p. 532]. The plant above used 440 kg and 1,100 kWh. The survey mixes both oxides, so do not average the two.

**Link between the two bases.** At 97.3% recovery, 1 t of vanadium in alloy takes 1,835 kg of V₂O₅ equivalent, or 64.8 t of concentrate (*Calculated*). The recovery is that of the V₂O₃ plant; applying it to V₂O₅ is ASSUMED.

## Allocation

Place each split at the step where the products separate.

| Step | Products | Proposal | Alternatives |
| --- | --- | --- | --- |
| Magnetic separation, upstream | Vanadium magnetite, ilmenite-bearing tailings | Economic, for mining and milling only | Mass; all burden to vanadium while tailings are discarded |
| Leaching | Vanadium liquor, iron-rich residue | Residue is waste. Maracás stacks it in lined storage and does not sell it [1, p. 414] | Economic once it is sold; the Australian study plans that [6, p. 24] |
| Steel converter, slag route | Steel, vanadium slag | Economic, inside the steelworks entry | Physical split on oxygen use; iron and vanadium content |
| Ferrovanadium furnace | Alloy, alumina slag | All to alloy | Economic if the slag is sold |

**Why economic.** The [system model](../system-model.md#2-multi-functionality) asks for it when prices per kg differ by more than five. V₂O₅ averaged $5.02/lb in 2025 [3], or $11,067/t. Imported ilmenite averaged $300/t [9]. The ratio is 37.

**What it changes.** In 2024 Maracás made 4.84 t of ilmenite concentrate per tonne of V₂O₅ [4, printed p. 24]. At these prices vanadium carries **88%** of the shared upstream burden. If the leach residue were sold for its iron at $99/t of 62% Fe ore, the average of early 2025 [10], vanadium would carry 76% of the steps up to leaching. Both shares are *Calculated* from gross prices. Prices net of later processing would lower the vanadium share.

## Library interfaces

| Flow | Entry | Note |
| --- | --- | --- |
| Soda ash | `soda-ash-1` or `soda-ash-trona-1`, `sodium-carbonate` | Direct fit |
| Ammonium sulfate | `ammonium-sulfate-1`, `ammonium-sulfate` | Direct fit. `ammonia-1` serves a variant that adds ammonia and acid |
| Sulfuric acid, aluminium sulfate | `sulfuric-acid-1`, `aluminium-sulfate-1` | Check water content of the alum |
| Aluminium, lime | `aluminium-1`, `lime-1` | Ferrovanadium entry only |
| Kiln fuel | `heavy-fuel-oil` | Registry entry only |
| Vanadium slag | `iron-steel-1`, `steelmaking-slag` | **Not a fit:** that works uses ordinary ore and sells its slag as aggregate. A vanadium steelworks is a new variant |
| Ilmenite concentrate | `titanium-dioxide-1`, `titanium-feedstock` | **Not a direct fit:** that entry takes an 88% TiO₂ slag and rutile blend. Ilmenite needs upgrading first |

**What a sourced entry would replace.** The open background `vanadium-pentoxide` is the published footprint of vanadium metal, 33.1 kg CO₂-eq/kg, times the vanadium content. That is 18.5 kg CO₂-eq/kg V₂O₅ (*Calculated*) with no other impacts and no inventory. The open `ferrovanadium` adds scrap and an ASSUMED 0.5 kWh/kg to the same number and counts no aluminium. A sourced pair would add reagents, fuel, residue and emissions to both.

The registry has no vanadium compounds yet. Proposed slugs are `vanadium-pentoxide`, `ammonium-metavanadate`, `ferrovanadium` (grade `fev80`), `vanadium-magnetite-concentrate` and `vanadium-slag`. This brief adds none.

**Related issues:** #1265 (vanadium refining and compounds), #982 (ferroalloys), #840 (aluminothermic processes).

## Hazards and emissions

**Not assessed.** The sources show the following.

- **V₂O₅ dust and fume.** The EU classes it as presumed carcinogenic (category 1B), suspected mutagenic and toxic to reproduction (category 2), and fatal if inhaled [11]. US ceiling limits, as V₂O₅, are 0.5 mg/m³ for respirable dust and 0.1 mg/m³ for fume [12]. Drying, fusion, flaking and packing are the exposed steps.
- **Leach residue.** The Maracás report calls it Class I (dangerous) because soluble vanadium and sodium salts remain [1, p. 414].
- **Kiln gas.** The model lists 120 g/s SO₂ and 23.1 g/s NOₓ [1, p. 418]. Vametco uses a lime scrubber [2, printed p. 120].
- **Ammonia.** The same table gives 19.7 g/s from ammonia removal. That is 45 kg/t V₂O₅, or 24% of the ammonia released (*Calculated*, with the 2020 tonnage and 7,500 h/a of steady emission, both ASSUMED to apply to the 2015 rates).
- **US waste codes.** Discarded V₂O₅ and ammonium vanadate are listed as P120 and P119 [13].
- **Chromium.** Oxidising soda roasts can form soluble Cr(VI). The chromium content of this concentrate and liquor is **OPEN**.
- **Ferrovanadium.** The aluminium reduction of V₂O₅ is strongly exothermic [7, printed p. 5]. Aluminium powder and hot metal near water need their own hazard study.

## Open points

| Missing | Why it matters |
| --- | --- |
| Ammonium sulfate make-up and sodium sulfate recycle | Sulfur does not close without them |
| Purge and silica cake mass with V, Na, Cl and Cr | The outlets now hidden in the 0.9% residual |
| Assay of the concentrate now fed at Maracás | Residue mass rests on another deposit's sample |
| Metered power, steam, dryer and fusion energy | Only a full-load estimate at ASSUMED hours exists |
| Stack tests in the same year as production | SO₂ and NH₃ mix 2015 rates with 2020 output and ASSUMED hours |
| Metered liquor, wash, condensate and fresh water flows | Fresh water spans a factor of two |
| Why reported ore recovery is 81.5% and not 85.3% | Needed for the mine entry |
| Industrial slag-route plant data | The slag route dominates supply |
| Plant data for V₂O₅-fed ferrovanadium | Only the V₂O₃ route has a plant balance |

**Slag route, first estimate.** One laboratory study treated slag with 14.3% V₂O₅ and recovered over 80% [5, pp. 1–2]. That needs up to 8.7 t of slag per tonne of V₂O₅ (*Calculated*), a quarter of the concentrate demand.

**Next deliverable:** a block flow diagram with a stream table that closes sulfur and sodium. A person should first confirm ore-fed flake as the first product.

<details>
<summary>Script for the calculated values</summary>

```python
V, O, Na, C, S, N, H, Al, Si, Fe = 50.942, 15.999, 22.990, 12.011, 32.06, 14.007, 1.008, 26.982, 28.085, 55.845
V2O5, V2O3 = 2*V + 5*O, 2*V + 3*O
soda, amsul, nh3 = 2*Na + C + 3*O, 2*(N + 4*H) + S + 4*O, N + 3*H
alum, acid, so2 = 2*Al + 3*(S + 4*O), 2*H + S + 4*O, S + 2*O
HRS = 7500                                    # h/a, Table 17-1; ASSUMED for each hourly rate
CV, LB = 0.7355, 2204.62                      # kW per metric horsepower, lb per tonne
# A. Vanadium by stage, kg V2O5 per 1,000 kg V2O5 in flake (Maracas, 2020)
leach, chem, grade, t2020 = 0.897, 0.963, 0.0328, 11825
liquor = 1000/chem; feed = liquor/leach; conc = feed/grade
print("A", dict(liquor=liquor, feed=feed, residue=feed - liquor, chem_loss=liquor - 1000, conc=conc, rec=leach*chem))
made = 1296084*0.32*grade*leach*chem
print("  check t/a", 1296084*0.32, made, made/t2020 - 1, "conc/t", 1296084*0.32/t2020, "ore basis", t2020/(1296084*0.0107))
# B. Reagents and streams, kg
sod, ams, ac, al = 0.065*conc, 1000*amsul/V2O5, 398.0, 111.0
fe = 0.628*conc; cake = fe/0.60
o2 = fe*O/(6*Fe)                              # 2 Fe3O4 + 1/2 O2 -> 3 Fe2O3
so2e, nh3e = (x*3.6*HRS/t2020 for x in (120, 19.7))   # g/s to kg/t
rows_in = dict(conc=conc, soda=sod, amsul=ams, acid=ac, alum=al, o2=o2)
rows_out = dict(flake=1000/0.985, cake=cake, co2=sod*(C + 2*O)/soda, nh3=2000*nh3/V2O5, h2o=1000*(2*H + O)/V2O5, v=liquor - 1000, so2=so2e)
i, o = sum(rows_in.values()), sum(rows_out.values())
print("B", rows_in, i); print("  ", rows_out, o, "residual", i - o, (i - o)/i)
print("  soda for NaVO3", 1000*soda/V2O5/chem, "cake wet", cake/0.9, "V2O5 in cake %", 100*(feed - liquor)/cake, "NH3 emitted", nh3e, nh3e/rows_out["nh3"])
sin = ams*S/amsul + ac*S/acid + al*3*S/alum; sout = so2e*S/so2
print("  S in", sin, "S as SO2", sout, "rest as Na2SO4", (sin - sout)*(2*Na + S + 4*O)/S)
# W. Leach water, m3 per t V2O5; liquor counted as water
liq, moist, purge, cakew = liquor/110, cake/0.9*0.1/1000, 2.9*HRS/t2020, 2000*(N + 4*H + V + 3*O)/V2O5*0.15/0.85/1000
need, cond = liq + moist, liq - purge - cakew
print("W liquor", liq, "cake", moist, "need", need, "purge", purge, "AMV cake", cakew, "condensate max", cond, "fresh", need - cond, need)
print("  17 m3/h", 17*HRS/t2020, 17*HRS/t2020/liq, "30 g/L as V, V2O5", liquor/30*2*V/V2O5, liquor/30)
# C. Energy
oil = 0.034*conc; co2f = 0.87*oil*(C + 2*O)/C
kwh = lambda cv: cv*CV*HRS/t2020
print("C oil", oil, "GJ", oil*40.4/1000, "CO2", co2f, "CO2 total", co2f + rows_out["co2"], "kWh", kwh(2344 + 2382 + 3538), kwh(21308), "at 8760 h", kwh(8264)*8760/HRS, "hours", 0.87*8760, 0.87*8760/HRS, 8760/HRS)
print("  AVL GJ/t", 5.33e3*365/11200, "water m3/t", 46575*12/t2020)
# D. Vametco, monthly quantities over the vanadium output behind the cost columns
vm = 8488981/34.74/1000; f = 2*V/V2O5; kiln = vm/(3443/4672)/0.0113
print("D t V/month", vm, "check", 2368053/9.69/1000, 1015044/4.15/1000, "kiln feed", kiln, "V2O5 grade", 1.13/f)
for n, q in dict(soda=2071, amsul=339, acid=113.116, alum_liquid=211, kiln_coal=1878, boiler_coal=1134, MWh=7577.587).items():
    print("  ", n, "per t V2O5 eq.", 1000*q/vm*f, "per t kiln feed", 1000*q/kiln)
print("  recovery kiln-AMV", 0.835*0.938*0.965)
# E. Ferrovanadium, kg per 1,000 kg contained V
print("E V2O5", 1000/f, "Al", 1e6*10*Al/(6*V)/1000, "Al2O3", 1000*5*(2*Al + 3*O)/(6*V), "V2O3 route Al", 1000*Al/V, "V2O3", 1000*V2O3/(2*V), "Si", 1000*5*Si/(4*V), "SiO2", 1000*5*(Si + 2*O)/(4*V))
rec = 800/(1210*2*V/V2O3)
print("  plant", {k: x/0.8 for k, x in dict(V2O3=1210, Al=440, Fe=170, CaO=260, slag=1230, alloy=1000, kWh=1100).items()}, "V rec", rec, "Al/stoich", 440/(800*Al/V), "in-out", 1210+440+170+260-1230-1000)
print("  oxide at plant yield", 1000/f/rec, "Al for it", 1e3*10*Al/(6*V)/rec, "concentrate t/t V", conc/f/rec/1000)
# F. Allocation
pv, il = 5.02*LB, 44863/9264
print("F $/t", pv, "ilmenite t/t", il, "price ratio", pv/300, "V share", pv/(pv + 300*il), "with cake", cake/1000*0.60/0.62*99.07, pv/(pv + cake/1000*0.60/0.62*99.07))
print("G slag t/t", 1/(0.143*0.80), "background", 33.1*f, "China", 82/110)
```

</details>

## Source register

Read on 2026-12-28, in the parts named. Facts are restated in our own words; no table, figure or text is copied.

| No. | Source | Used | Reuse |
| --- | --- | --- | --- |
| 1 | GE21 for Largo (2021), [NI 43-101 Technical Report, Maracás Menchen](https://s29.q4cdn.com/562286712/files/doc_downloads/technical_report/marac%C3%A1s_menchen_mine/TR_GE21_Largo_43101_16122021_Final-Version-Conformed-for-Filing.pdf) | Pages 220, 347–359, 414, 418 | Copyright GE21, no open licence; facts only |
| 2 | MSA Group (2020), [Competent Person's Report, Vametco](https://www.bushveldminerals.com/wp-content/uploads/2022/07/Independent-CPR_Vametco-Mine-RSA_-January_2020_Final.pdf) | Printed pages 118–128 | No open licence found; facts only |
| 3 | USGS, [Mineral Commodity Summaries 2026, Vanadium](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-vanadium.pdf) | Mine production, price, trends | US public domain |
| 4 | Largo, [Annual Information Form 2024](https://s29.q4cdn.com/562286712/files/doc_financials/2024/ar/Largo-Inc-Annual-Information-Form-YE-Dec-31-2024-_FINAL.pdf) | Output on printed page 24; flake grades in the glossary | Company report, no open licence found; facts only |
| 5 | [Metals 9 (2019) 21](https://doi.org/10.3390/met9010021), calcium roasting of converter slag | Pages 1–2 | CC BY 4.0 |
| 6 | Australian Vanadium (2022), [Bankable Feasibility Study](https://www.australianvanadium.com.au/wp-content/uploads/2022/04/AVL-Bankable-Feasibility-Study-final.pdf) | PDF pages 1, 21, 24, 33. A design study, not an operating plant | Company report, no open licence found; facts only |
| 7 | Vermaak (2000), [Vanadium recovery in the electro-aluminothermic production of ferrovanadium](https://repository.up.ac.za/server/api/core/bitstreams/3b879461-4623-4baf-ba67-c5ebb6661f65/content), MEng thesis, University of Pretoria | Printed pages 4, 5, 10–11: Tables 2 and 3, Figure 5 | No open licence found; facts only |
| 8 | European Commission (2001), [Non-ferrous metals BREF](https://mpo.gov.cz/assets/cz/prumysl/prumysl-a-zivotni-prostredi/ippc-integrovana-prevence-a-omezovani-znecisteni/referencni-dokumenty-bref/2017/1/nfm_bref_1201.pdf) | Section 9.1.5, printed page 515; Table 9.7, printed page 532. Superseded in 2017 | Official document; facts only |
| 9 | USGS, [Titanium mineral concentrates 2026](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-titanium-minerals.pdf) | Ilmenite import value, 2025 | US public domain |
| 10 | USGS, [Iron ore 2026](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-iron-ore.pdf) | Spot price, 62% Fe fines, first nine months of 2025 | US public domain |
| 11 | [Delegated Regulation (EU) 2022/692](https://eur-lex.europa.eu/eli/reg_del/2022/692/oj), Annex, index 023-001-00-8 | Harmonised classification | Official text; facts only |
| 12 | [29 CFR 1910.1000](https://www.govinfo.gov/content/pkg/CFR-2023-title29-vol6/xml/CFR-2023-title29-vol6-sec1910-1000.xml), Table Z-1, 2023 edition | Ceiling limits | US public domain |
| 13 | [40 CFR 261.33](https://www.ecfr.gov/current/title-40/section-261.33), text of 2025-06-01 | Waste codes | US public domain |

**Library values.** The 33.1 kg CO₂-eq/kg is the entry `vanadium` in `lci/open/consumables-w7.yaml`, from Nuss and Eckelman (2014), CC BY 4.0. We did not re-read the paper. Atomic masses in the script are rounded standard values.

**Not read.** [Ullmann, Vanadium and Vanadium Compounds](https://doi.org/10.1002/14356007.a27_367.pub2) is a licensed pointer only; no value comes from it. The 2017 non-ferrous metals BREF and Largo's 2024 technical report were not read. Energy Fuels and AMG, listed in #799, were not checked.
