# Stabilised char from sub-bituminous coal by low-temperature pyrolysis

**Unreviewed discovery brief for [#1187](https://github.com/ChemE-as-Code/process-library/issues/1187)** under trackers [#306](https://github.com/ChemE-as-Code/process-library/issues/306) and [#174](https://github.com/ChemE-as-Code/process-library/issues/174). Priority P3. No process ID is selected or reserved. Calculation maturity and review: **not assessed**.

Numbers in brackets point to the [source register](#source-register). **ASSUMED** marks a value chosen here, **OPEN** a value without a usable source, and *calculated* our own arithmetic. "t" is a metric tonne and "short ton" is 907.18 kg.

**Reference case:** solid fuel char and a heavy pyrolysis liquid from Powder River Basin sub-bituminous coal, dried and then pyrolysed at about 1,000 °F (538 °C) on rotary grates. The gas is burnt inside the plant. The case follows the ENCOAL demonstration plant near Gillette, Wyoming, which ran from 1992 to at least mid-1997.

Main findings:

1. **The library lacks this product.** `coke-oven-1` makes metallurgical coke at about 1,050 °C. Nothing in the library makes low-temperature char.
2. **The route is demonstrated, not commercial.** One plant turned 246,900 short tons of coal into 114,900 short tons of char [1, Table 1, p. 14]. We found no evidence that the planned commercial plant was built.
3. **Per tonne of char, the plant fed 2.13 t of coal and made 0.19 t of liquid** (*calculated*, 1995 to May 1997).
4. **The plant record does not close on solids.** About 27 kg of ash and 160 kg of fixed carbon per tonne of char are missing from the products. Coal fines are the likely cause, but no source gives their amount.
5. **Fuel gas, electricity and water have no metered figures.** These are the main gaps before a flowsheet.

## Product and functional unit

The functional unit is **1 t of stabilised char as produced, at 8.9% moisture**, equal to 911 kg dry. The source calls it process-derived fuel (PDF). The plant tonnages do not state a moisture basis, so using 8.9% for them is **ASSUMED**.

| Property | Char, 1995 average [2, Table 3.3, p. 11] | Feed coal, 1995 to May 1997 average [2, Table 3.2, p. 10] |
| --- | --- | --- |
| Moisture, wt% | 8.9 | 28.0 |
| Ash, wt% | 8.9 | 5.5 |
| Volatile matter, wt% | 24.5 | 32.0 |
| Fixed carbon, wt% | 57.34 | 34.5 |
| Sulfur, wt% | 0.36 | 0.4 |
| Carbon, wt% | **OPEN** | 49.5 |
| Heating value, MJ/kg (*calculated* from Btu/lb) | 25.8 (11,100) | 19.4 (8,350) |

The heating values are read as higher heating values, as received, which is **ASSUMED**. We use the Btu/lb figures. The kcal/kg figure printed beside the char value is 1.8 times the Btu/lb number, where the conversion needs a division by 1.8.

**Saleable grade.** The char was sold as power-station fuel: 82,900 short tons through May 1997 [1, Table 1, p. 14]. Later uses named by the source are blast-furnace injection and direct reduction of iron [1, p. 36]. Those are market proposals, not sales records.

**Co-product.** The pyrolysis liquid, called coal-derived liquid (CDL), was sold as heavy fuel oil and for blending, in 203 tank cars [1, p. 16]. It has 2.3 °API gravity, 0.6% sulfur, 10.8% oxygen, 0.7% nitrogen, 0.6% water and 2–4% solids [2, Table 3.4, p. 11]. A model needs an allocation rule. By heating value, char takes 78% and liquid 22% (*calculated*).

## Which route

| Route | Evidence of scale | Library position | Decision |
| --- | --- | --- | --- |
| High-temperature carbonisation in slot ovens | Industrial, see `coke-oven-1` | Covered at Tier 2 by `coke-oven-1` | Not repeated here |
| **Low-temperature pyrolysis on rotary grates, gas-heated (ENCOAL)** | 1,000 short tons per day of coal by design [1, p. 7]; about 434 while on line in 1995 to May 1997 (*calculated*) | Not covered | **Selected**: the only case found with open plant tonnages and matching analyses |
| Chinese semi-coke from low-rank coal at 500–700 °C | About 28 Mt in 2012, of which 19.8 Mt in Shaanxi [5] | Not covered | Strongest commercial evidence for the product class. No open plant balance was found |
| Older retorts, such as the Disco process | 1,000 short tons per day of feed in Pennsylvania [6, section on low temperature carbonization] | Not covered | Historical variant |
| Fluidised-bed, entrained-flow and hydropyrolysis processes aimed at liquids; plasma pyrolysis to acetylene | Developing, pilot or discontinued, per the issue's reading of [7] | Acetylene is covered by `acetylene-1` | Out of scope |

The Chinese figure is for semi-coke in general. It does not show that the selected grate process runs commercially, and its yields may differ.

## Route evidence

- **Operation.** The plant logged 14,538 hours on line from 1992 to May 1997, and its average run length rose from 2 to 81 days [1, Table 1, p. 14].
- **Capacity limit.** The added deactivation bed was sized for half the plant throughput [1, p. 22]. A second bed was planned but the reports do not show it installed.
- **Stability.** Early char tended to self-ignite. In-plant deactivation was not sufficient on its own, so char was also spread outdoors in 12-inch layers to finish reacting with air [1, p. 23]. An in-plant finishing step was only tested at pilot scale [3, p. 31].
- **Commercial plant.** A feasibility study covered three modules of 5,000 t/d of coal each [2, p. 27]. A construction contract was reported as signed [1, p. 34]. Whether it was built is **OPEN**, and so is the date the demonstration plant finally stopped.

## Process boundary

| Step | What happens | Boundary |
| --- | --- | --- |
| Mining and delivery of raw coal | Coal comes from the adjacent mine's silos | Outside, purchased feed |
| Crushing and screening | Sized to 2 × 1/8 inch. Oversize and undersize coal goes back to the mine [2, p. 29] | Inside. Rejected coal is a returned stream, amount **OPEN** |
| Drying | Rotary grate, hot gas, almost all free moisture removed without pyrolysis [1, p. 9] | Inside |
| Pyrolysis | Second rotary grate, hot recycled gas, solids at about 1,000 °F [1, p. 9] | Inside |
| Quench and deactivation | Water quench, then a vibrating fluidised bed with controlled oxygen [1, p. 9] | Inside |
| Cooling and rehydration | Indirect rotary cooler; water added to near equilibrium moisture [1, p. 10] | Inside |
| Liquid recovery | Cyclone, quench tower and electrostatic precipitators, kept above the water dew point [1, p. 11] | Inside |
| Gas use | About half is recycled to the pyrolyser; the rest is burnt in the two combustors [1, p. 11] | Inside. No fuel gas is exported |
| Flue gas cleaning | Two scrubbers with sodium carbonate solution; spent solution goes to an evaporation pond [1, p. 11] | Inside |
| Fines and process water | Fines go to a land farm and pit disposal [1, pp. 29–30] | Inside, waste, amount **OPEN** |
| Upgrading the liquid to cresylic acid, pitch and other cuts | Studied for the commercial plant [2, p. 32] | Outside, later process |
| Rail transport and use of the products | | Outside |

**Purchased:** raw coal, natural gas, electricity, sodium carbonate, nitrogen, water and a dust suppressant.
**Leaves as product:** char and liquid.
**Leaves as waste or emission:** flue gas with evaporated coal moisture, fines, and spent scrubber solution.
**No aqueous liquor is sold or condensed on purpose.** This is a clear difference from a coke plant: the water of pyrolysis stays in the gas and leaves through the stack.

## Mass balance per tonne of char

**Basis.** We add the plant record for 1995, 1996 and January to May 1997, because the coal analysis covers the same period: 161,800 short tons of coal, 76,100 short tons of char and 78,900 barrels of liquid [1, Table 1, p. 14]. The char analysis covers 1995 only. The liquid's density is *calculated* from its API gravity as 1,057 kg/m³, or 168.0 kg per barrel.

| Stream | In, kg | Out, kg | Status |
| --- | ---: | ---: | --- |
| Raw coal, 28.0% moisture | 2,126 | | *calculated* from [1] |
| Rehydration water, if the char is dry before it | 89 | | *calculated*, upper value |
| Char, 8.9% moisture | | 1,000 | functional unit |
| Pyrolysis liquid | | 192 | *calculated* from [1, 2] |
| Coal moisture evaporated | | 595 | *calculated* at 28.0% |
| Aqueous liquor | | 0 | water is not condensed with the liquid [1, p. 11] |
| Gas, water of pyrolysis and fines | | **not measured** | **OPEN** |
| **Sum** | **2,215** | **1,787** | |
| **Open residual, in − out** | | **428** | not fitted |

The residual holds the non-condensable gas, the water of pyrolysis, all fines and any screened coal that was counted as feed. On a dry basis it is 429 kg, because about 1 kg of the liquid is water. Oxygen taken up during deactivation would make it larger. The table leaves out combustion air, natural gas, scrubber chemicals and quench water, none of which has a metered amount.

### Carbon

| Carbon | kg per t of char | Status |
| --- | ---: | --- |
| In raw coal, 49.5 wt% | 1,052 | *calculated* from [2, Table 3.2] |
| In char, 68 wt% | 680 | **ASSUMED** carbon content |
| In liquid, 79 wt% | 152 | **ASSUMED** carbon content |
| **Open residual, in − out** | **221** (21% of the carbon) | gas and fines |

No source gives the carbon content of either product. For the char, 66 wt% would match the coal's ratio of heating value to carbon (25.8 / 19.4 × 49.5). We take 68%, and 66–72% moves the residual between 243 and 181 kg. For the liquid, about 87% is left for carbon and hydrogen after oxygen, nitrogen, sulfur, water and ash; 8% hydrogen is **ASSUMED**.

If all the residual carbon were burnt, it would give 809 kg of CO₂ per tonne of char, before natural gas. This is an illustration, because part of the carbon leaves as fines.

### Do the products account for the coal?

Ash and fixed carbon should mostly stay with the solids. Dividing the amounts found in the products by the content of the coal gives the coal that the products can explain. All rows are *calculated*. The liquid's ash is taken as 0.3%, the middle of the reported 0.2–0.4% [2, Table 3.4, p. 11].

| Check | Coal explained, kg per t of char | Share of the 2,126 kg fed |
| --- | ---: | ---: |
| Ash: (89.0 + 0.6) / 0.055 | 1,629 | 77% |
| Fixed carbon: 573.4 / 0.345 | 1,662 | 78% |
| Heating value: 32.9 GJ in both products / 19.4 MJ/kg | 1,694 | 80% |

The first two checks use different analyses and agree within 2%. The third suggests that the products need at least about 1.7 t of coal, and more once the pyrolysis gas is given its own heating value. About **0.4–0.5 t of coal per tonne of char therefore lacks an explanation**.

Fines are the obvious candidate. The pyrolyser cyclone caught only 75% of the dust and the fines were slurried away [1, pp. 21–22]. The reports also do not say whether "raw coal feed" was weighed before or after screening. If it was weighed before, returned undersize coal would be part of the gap. An uncertain char analysis could contribute too: a later paper reports 7.56% ash for the char then being made [8, Table 5, p. 94], which would lower the ash check to 1,385 kg.

**Consequence for a model:** do not convert the whole 2,126 kg into char, liquid and gas. Carry a separate fines or reject stream and get its amount first.

### Sensitivity to the period

| Period | Coal, kg | Liquid, kg | Dry residual, kg | Ash missing, kg |
| --- | ---: | ---: | ---: | ---: |
| 1995 | 2,301 | 205 | 542 | 37 |
| 1996 | 2,042 | 181 | 380 | 23 |
| January to May 1997 | 1,972 | 192 | 318 | 19 |
| **1995 to May 1997 (reference)** | **2,126** | **192** | **429** | **27** |
| Yields stated as demonstrated: 0.5 short ton and 0.51 barrel per short ton [2, p. 29] | 2,000 | 189 | 341 | 20 |

All rows use the same coal and product analyses, which is **ASSUMED**. The char yield improved each year. The source also says that pyrolysis removes about 60% of the volatile matter [1, p. 9]. Our reference balance gives 64%, so the two are close.

## Energy and utilities

| Item | Value | Status |
| --- | --- | --- |
| Source of process heat | 70% pyrolysis gas, 30% natural gas in the ENCOAL design [2, p. 32] | Cited design split, not metered |
| Heat to dry the coal | 1.53 GJ per t of char | *calculated*: 595 kg × 2,571 kJ/kg, water at 25 °C to vapour at 100 °C [9] |
| Heat to bring dry coal to 538 °C | 1.02 GJ per t of char | *calculated*: 1,531 kg × 1.3 kJ/(kg K) × 513 K; the heat capacity is **ASSUMED** |
| Sum, without losses | 2.55 GJ per t of char | Heat of pyrolysis, stack loss and wall loss left out |
| Natural gas at 30% of that sum | 0.77 GJ per t of char | Illustration only. Real use is **OPEN** and should be higher because of stack losses |
| Electricity | 60 kWh per t of char | *calculated*: 17.6 MVA peak demand [2, p. 49] for 15,000 t/d of coal, unit power factor **ASSUMED**. Commercial design including liquid upgrading, not the demonstration plant |
| Nitrogen, steam, cooling water, make-up water | **OPEN** | |

The coal holds 41.3 GJ per tonne of char, the char 25.8 GJ and the liquid 7.1 GJ (*calculated*). The difference of 8.4 GJ is more than the 2.55 GJ above. It also covers fines, losses and any uncounted coal, so it is not a measure of gas production.

## Emissions, waste and hazards

**Sulfur.** The coal brings 8.50 kg per tonne of char. The char keeps 3.60 kg and the liquid 1.15 kg, which leaves 3.75 kg (*calculated*). If all of it became SO₂, that would be 7.5 kg. The scrubbers remove at least 97% of the sulfur compounds in the purge gas [4, p. 25]. On that basis, stack SO₂ would be about 0.22 kg, sodium carbonate use 12.0 kg and dry sodium sulfate waste 16.1 kg (*calculated*, one mole of carbonate per mole of sulfur, no excess). These are illustrations: some sulfur leaves with fines.

**Stack tests.** Tests in November 1995 found NOₓ, SOₓ, CO, organic compounds and particulates within the permit limits [1, p. 28]. The reports read here do not give the measured rates, which stay **OPEN**.

**Hazards: not assessed.** The sources do show these points, which a design must address:

- fresh char that heats itself and can ignite;
- coal and char dust;
- hot gas containing carbon monoxide and hydrocarbons, with oxygen excursions in the dryer loop during early operation [4, p. 25];
- an oily liquid that contains phenolic compounds.

The classification and exposure limits of the liquid are **OPEN**.

## Library crosswalk

| Entry | Relation |
| --- | --- |
| `coke-oven-1` | Same family, other product. It cokes a bituminous blend at about 1,050 °C, sells surplus gas and recovers tar, benzole and sulfur. This case uses non-coking coal at about 538 °C, sells no gas and recovers one liquid. **Its yields must not be reused here** |
| `hard-coal-preparation-1` | Possible model for screening and fines handling. It washes hard coal, while this feed is unwashed sub-bituminous coal |
| [`charcoal` (#903)](903-charcoal.md) | The wood analogue: a retort that burns its own gas. The products are not interchangeable without checking ash and volatile matter |
| [`benzene-crude-benzole` (#866)](866-benzene-crude-benzole.md) | No link. No light-oil fraction is recovered here |
| [`naphthalene` (#1098)](1098-naphthalene.md) | No feed link shown. That brief starts from high-temperature coal tar. The naphthalene content of this liquid is **OPEN** |
| Tar distillation (#1253) | Possible user of the liquid, but its high oxygen content differs from coke-oven tar |
| [Cresols and xylenols (#933)](933-cresols-xylenols.md) | The study proposed a crude cresylic acid cut from the liquid [2, p. 32] |
| [Coal liquefaction (#926)](926-coal-liquefaction.md) | Other route to coal liquids, with hydrogen |
| [Smelting reduction (#1055)](1055-smelting-reduction-iron.md) | Possible user of the char, not demonstrated |

The open inventory has a Tier-0 estimate for lignite mining (`lignite-supply` in `lci/open/fuels-supply.yaml`), which is not the coal used here. The chemical registry has `coking-coal` and `hard-coal`, but no entry for sub-bituminous coal, low-temperature char or its liquid. A process folder would need them. `coal-tar` should not stand in for the liquid.

## What to settle before a flowsheet

1. Amount and analysis of the fines and of the screened coal returned to the mine.
2. Whether "raw coal feed" was weighed before or after screening.
3. Ultimate analysis of the char and carbon and hydrogen content of the liquid.
4. Metered natural gas, electricity, nitrogen and water at the plant.
5. Flow and composition of the pyrolysis gas.
6. An open plant balance for Chinese semi-coke. If one is found, reconsider the reference case, because that industry is far larger.

Decision for a reviewer: keep this case as a future variant, or wait for the semi-coke data. **We suggest waiting**, because items 1 and 4 can change every per-tonne result.

## Source register

| No. | Source | Used for | Reuse terms |
| --- | --- | --- | --- |
| 1 | US DOE, National Energy Technology Laboratory (2002), *The ENCOAL Mild Coal Gasification Project: A DOE Assessment*, DOE/NETL-2002/1171, [OSTI 792805](https://www.osti.gov/servlets/purl/792805). Printed pages | Plant record, process steps, status | Issued by a US federal agency, treated as public domain |
| 2 | ENCOAL Corporation (1997), *Commercial Plant Feasibility Study*, DOE/MC/27339-5796, [OSTI 582499](https://www.osti.gov/servlets/purl/582499). Printed pages; PDF page = printed page + 7. Scan, Tables 3.2 to 3.4 checked by eye | Coal and product analyses, stated yields, design energy | Contractor report under a DOE cooperative agreement, released without distribution limits. No open licence is stated: individual facts only |
| 3 | ENCOAL Corporation (1997), *ENCOAL Project Final Report*, DOE/MC/27339-5798, [OSTI 588548](https://www.osti.gov/servlets/purl/588548). Printed pages | Pilot finishing test. Its Table 1 (p. 15) repeats the plant record of [1] | As 2 |
| 4 | ENCOAL Corporation (1997), *Final Design Modifications Report*, DOE/MC/27339-5797, [OSTI 578495](https://www.osti.gov/servlets/purl/578495). Printed pages | Scrubber removal, combustor control | As 2 |
| 5 | Li et al. (2016), "Semi-coke briquettes: towards reducing emissions of primary PM2.5, particulate carbon, and carbon monoxide from household coal combustion in China", *Scientific Reports* 6, 19306, [doi:10.1038/srep19306](https://doi.org/10.1038/srep19306), Results | Chinese semi-coke output and temperature range | CC BY 4.0 |
| 6 | Rozelle, Leisenring and Mosser (2018), *Coal Upgrading Technologies and the Extraction of Useful Materials from Coal Mine Products*, prepared for US DOE, [OSTI 1457712](https://www.osti.gov/servlets/purl/1457712) | Disco process scale | Contractor report, no open licence stated: individual fact only |
| 7 | *Coal Pyrolysis*, Ullmann's Encyclopedia of Industrial Chemistry, [doi:10.1002/14356007.a07_245.pub2](https://doi.org/10.1002/14356007.a07_245.pub2) | Classification of routes only, through the comment on the issue. Not read for this brief, no value used | Licensed. Nothing copied |
| 8 | Frederick and Knottnerus (1997), "Role of the Liquids From Coal Process in the World Energy Picture", in CONF-970121-Vol. 2, [OSTI 682310](https://www.osti.gov/servlets/purl/682310). Printed pages | One alternative char ash value | Conference paper, no open licence stated: individual fact only |
| 9 | `chemicals` 1.5.2, [module `iapws`](https://github.com/CalebBell/chemicals), IAPWS-95. The underlying release (Wagner and Pruß 2002) was not read | Water enthalpies: 104.9 kJ/kg at 25 °C and 2,675.5 kJ/kg as saturated vapour at 101.325 kPa. Atomic masses for sulfur and carbon | MIT |

**Set aside, no values used:** ENCOAL Corporation (1994), *Public Design and Construction Report*, DOE/MC/27339-4065, [OSTI 102279](https://www.osti.gov/servlets/purl/102279). It holds a design gas composition and burner sizes, but it carries a limited-rights legend for proprietary data. A person should check whether that legend still applies before anyone uses it.
