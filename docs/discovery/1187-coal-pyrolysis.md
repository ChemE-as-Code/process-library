---
stage: design-brief/v1
issue: 1187
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: out-of-taxonomy
family_note: solid fuel processing
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: absent
---
# Stabilised char from sub-bituminous coal by low-temperature pyrolysis

**Unreviewed discovery brief for [#1187](https://github.com/ChemE-as-Code/process-library/issues/1187)** under trackers [#306](https://github.com/ChemE-as-Code/process-library/issues/306) and [#174](https://github.com/ChemE-as-Code/process-library/issues/174). Priority P3. No process ID is selected or reserved. Calculation maturity and review: **not assessed**.

Numbers in brackets point to the [source register](#source-register). **ASSUMED** marks a value chosen here, **OPEN** a value without a usable source, and *calculated* our own arithmetic. "t" is a metric tonne and "short ton" is 907.18 kg.

**Reference case:** solid fuel char and a heavy pyrolysis liquid from Powder River Basin sub-bituminous coal, dried and then pyrolysed at about 1,000 °F (538 °C) on rotary grates. The gas is burnt inside the plant. The case follows the ENCOAL demonstration plant near Gillette, Wyoming, which ran from July 1992 to July 1997 [2, p. 2-131].

Main findings:

1. **The library lacks this product.** `coke-oven-1` makes metallurgical coke at about 1,050 °C. Nothing in the library makes low-temperature char.
2. **The route is demonstrated, not commercial.** One plant turned 246,900 short tons of coal into 114,900 short tons of char [1, Table 1, p. 14]. The planned commercial plant was on hold for lack of funding in mid-2000 [2, p. 2-133].
3. **Per tonne of char, the plant fed 2.13 t of coal and made 0.19 t of liquid** (*calculated*, 1995 to May 1997).
4. **The solids balance cannot be checked yet.** That needs measured ash in the coal, char, liquid and fines of the same period, and no source we may use gives it. Fines did leave the plant, but their amount is not reported.
5. **Fuel gas, electricity and water have no metered figures.** These are the main gaps before a flowsheet.

## Product and functional unit

The functional unit is **1 t of stabilised char as produced, at 10% moisture**, equal to 900 kg dry. The source calls it process-derived fuel (PDF). It is rehydrated to near its equilibrium moisture [1, p. 10], but neither that moisture nor the basis of the plant tonnages is stated in the sources used. The 10% is therefore **ASSUMED**.

| Property | Char | Feed coal | Pyrolysis liquid |
| --- | --- | --- | --- |
| Heating value as published | 11,100 Btu/lb [2, p. 2-131] | 8,300 Btu/lb [2, p. 2-131] | **140,000 Btu/US gal** [2, p. 2-131] |
| Heating value, *calculated* | 25.8 MJ/kg | 19.3 MJ/kg | 39.0 MJ/L; 37.2 MJ/kg at the **ASSUMED** density |
| Sulfur, wt% | 0.36 [2, p. 2-131] | 0.45 [2, p. 2-131] | 0.6 [2, p. 2-131] |
| Moisture, wt% | 10, **ASSUMED** | 27.66, regional mean [3, Table PQ-1] | 1–2 [2, p. 2-132] |
| Ash, wt% | **OPEN** | 6.44, regional mean [3, Table PQ-1] | **OPEN** |
| Solids, wt% | | | 2–4 [2, p. 2-132] |
| Carbon, wt% | **OPEN** | 48.5, *calculated* from [2, 4] | **OPEN** |
| Density, kg/m³ | | | 1,050, **ASSUMED** (1,000–1,100) |

The heating values are read as higher heating values, as received, which is **ASSUMED**. The regional means are for unmined Wyodak-Anderson coal in the Powder River Basin, not for the plant's own feed. The moisture lies inside the 25–30% that DOE gives for coals of this basin [1, p. 11]. The coal's carbon comes from the US emission factor for sub-bituminous coal, 97.17 kg CO₂ per million Btu [4], and the heating value above.

**Saleable grade.** The char was sold as power-station fuel: 82,900 short tons through May 1997 [1, Table 1, p. 14]. Later uses named by the source are blast-furnace injection and direct reduction of iron [1, p. 36]. Those are market proposals, not sales records.

**Co-product.** The pyrolysis liquid, called coal-derived liquid (CDL), was shipped in 203 tank cars [1, p. 16]. DOE later reported that no lasting fuel market developed for it, because it blends poorly with many petroleum fuels [2, p. 2-133].

**Allocation.** A model needs an allocation rule. By heating value, char takes 78% and liquid 22% (*calculated*): 25.8 GJ of char against 7.1 GJ of liquid. The liquid's share is 48.0 US gal per tonne of char [1, Table 1, p. 14] times 140,000 Btu/US gal [2, p. 2-131]. It does not depend on the assumed density.

## Which route

| Route | Evidence of scale | Library position | Decision |
| --- | --- | --- | --- |
| High-temperature carbonisation in slot ovens | Industrial, see `coke-oven-1` | Covered at Tier 2 by `coke-oven-1` | Not repeated here |
| **Low-temperature pyrolysis on rotary grates, gas-heated (ENCOAL)** | 1,000 short tons per day of coal by design [1, p. 7]; about 434 while on line in 1995 to May 1997 (*calculated*) | Not covered | **Selected**: the only case found with open plant tonnages and heating values of the feed and both products |
| Chinese semi-coke from low-rank coal at 500–700 °C | About 28 Mt in 2012, of which 19.8 Mt in Shaanxi [5] | Not covered | Strongest commercial evidence for the product class. No open plant balance was found |
| Fluidised-bed, entrained-flow and hydropyrolysis processes aimed at liquids; plasma pyrolysis to acetylene | Developing, pilot or discontinued, per the issue's reading of [6] | Acetylene is covered by `acetylene-1` | Out of scope |

The Chinese figure is for semi-coke in general. It does not show that the selected grate process runs commercially, and its yields may differ.

## Route evidence

- **Operation.** The plant logged 14,538 hours on line from 1992 to May 1997, and its average run length rose from 2 to 81 days [1, Table 1, p. 14].
- **Capacity limit.** The added deactivation bed was sized for half the plant throughput [1, p. 22]. A second bed was planned but never installed [2, p. 2-132].
- **Stability.** Early char tended to self-ignite. In-plant deactivation was not sufficient on its own, so char was also spread outdoors in 12-inch layers to finish reacting with air [1, p. 23]. An in-plant finishing step was only tested at pilot scale [2, p. 2-132].
- **Commercial plant.** A plant of three modules, 15,000 t/d in total, was planned, and a construction contract was reported as signed [1, p. 34]. In mid-2000 DOE listed the project as on hold for lack of funding [2, p. 2-133]. We found no later sign that it was built.

## Process boundary

| Step | What happens | Boundary |
| --- | --- | --- |
| Mining and delivery of raw coal | Coal comes from the adjacent mine's silos | Outside, purchased feed |
| Crushing and screening | Sized to 2 × 1/8 inch. The sources used do not say where the rejected coal goes [1, p. 9] | Inside. Amount and destination of rejected coal **OPEN** |
| Drying | Rotary grate, hot gas, almost all free moisture removed without pyrolysis [1, p. 9] | Inside |
| Pyrolysis | Second rotary grate, hot recycled gas, solids at about 1,000 °F [1, p. 9] | Inside |
| Quench and deactivation | Water quench, then a vibrating fluidised bed with controlled oxygen [1, p. 9] | Inside |
| Cooling and rehydration | Indirect rotary cooler; water added to near equilibrium moisture [1, p. 10] | Inside |
| Outdoor oxidative finishing | Char is spread on the ground in 12-inch layers and reacts with air until it is stable [1, p. 23]. DOE notes that this changes its size, moisture and ash content somewhat [2, p. 2-132] | Inside: the functional unit is stabilised char, and the plant steps alone did not achieve that. Oxygen uptake, oxidation gases, moisture change and char lost as dust are **OPEN** |
| Liquid recovery | Cyclone, quench tower and electrostatic precipitators, kept above the water dew point [1, p. 11] | Inside |
| Gas use | About half is recycled to the pyrolyser; the rest is burnt in the two combustors [1, p. 11] | Inside. No fuel gas is exported |
| Flue gas cleaning | Two scrubbers with sodium carbonate solution; spent solution goes to an evaporation pond [1, p. 11] | Inside |
| Fines and process water | Fines go to a land farm and pit disposal [1, pp. 29–30] | Inside, waste, amount **OPEN** |
| Upgrading the liquid to cresylic acid, pitch and other cuts | Studied for the commercial plant [2, p. 2-133] | Outside, later process |
| Rail transport and use of the products | | Outside |

**Taken from the air:** oxygen for combustion, for the deactivation bed and for outdoor finishing.
**Purchased:** raw coal, natural gas, electricity, sodium carbonate, nitrogen, water and a dust suppressant.
**Leaves as product:** char and liquid.
**Leaves as waste or emission:** flue gas with evaporated coal moisture, fines, spent scrubber solution, and any gas and dust from outdoor finishing.
**No aqueous liquor is sold or condensed on purpose.** This is a clear difference from a coke plant: the water of pyrolysis stays in the gas and leaves through the stack. Only steam from the quench table is condensed [1, p. 22].

## Mass balance per tonne of char

**Basis.** We add the plant record for 1995, 1996 and January to May 1997, the period after the deactivation bed had settled in: 161,800 short tons of coal, 76,100 short tons of char and 78,900 barrels of liquid [1, Table 1, p. 14]. That is 1.143 barrels, or 48.0 US gal, of liquid per tonne of char.

| Stream | In, kg | Out, kg | Status |
| --- | ---: | ---: | --- |
| Raw coal, 27.66% moisture | 2,126 | | *calculated* from [1] |
| Rehydration water, if the char is dry before it | 100 | | *calculated*, upper value |
| Oxygen taken up in the deactivation bed and in outdoor finishing | **OPEN** | | not measured, not in the sum |
| Char, 10% moisture | | 1,000 | functional unit |
| Pyrolysis liquid | | 191 | *calculated* from [1] with the **ASSUMED** density; 182–200 for 1,000–1,100 kg/m³ |
| Coal moisture evaporated | | 588 | *calculated* with the moisture from [3] |
| Aqueous liquor | | 0 | water is not condensed with the liquid [1, p. 11] |
| Gas, water of pyrolysis and fines | | **not measured** | **OPEN** |
| **Sum** | **2,226** | **1,779** | |
| **Open residual, in − out** | | **447** | not fitted |

The residual holds the non-condensable gas, the water of pyrolysis, all fines and any screened coal that was counted as feed. It is found by difference, so it is **not evidence that solids are missing**. On a dry basis it is 450 kg, with 1.5% water in the liquid. Char moisture of 5–15% moves that to 400–500 kg, and coal moisture of 25–30% moves it to 507–400 kg. Oxygen taken up in the deactivation bed and in outdoor finishing is a further input, so counting it would make the residual larger. Its amount is **OPEN**. The sources also do not say whether the char tonnage was recorded before or after outdoor finishing, so taking it as finished char is **ASSUMED**. The table leaves out combustion air, natural gas, scrubber chemicals and quench water, none of which has a metered amount.

### Carbon

| Carbon | kg per t of char | Status |
| --- | ---: | --- |
| In raw coal, 48.5 wt% | 1,032 | *calculated* from [2, 4] |
| In char, 68 wt% | 680 | **ASSUMED** carbon content |
| In liquid, 80 wt% | 153 | **ASSUMED** carbon content |
| **Open residual, in − out** | **199** (19% of the carbon) | gas and fines |

No source used here gives the carbon content of either product. For the char, 65 wt% would match the coal's ratio of carbon to heating value. We take 68%, and 65–72% moves the residual between 229 and 159 kg. For the liquid, 75–85% moves it between 209 and 190 kg.

If all the residual carbon were burnt, it would give 730 kg of CO₂ per tonne of char, before natural gas. This is an illustration, because part of the carbon leaves as fines.

### What can and cannot be checked

**Fixed carbon is not a balance check.** Fixed carbon is what a standard heating test leaves after moisture, volatile matter and ash are subtracted. It is a result of that test, not a conserved substance: pyrolysis and the heating conditions change how much carbon ends up as fixed carbon or as volatile matter. A difference in fixed carbon between coal and char therefore says nothing about lost solids, and it cannot confirm an ash balance. This brief draws no conclusion from it.

**Ash is conserved, but the data are missing.** At the regional mean of 6.44% [3], the coal would bring about 137 kg of ash per tonne of char. DOE says that the ash of one ton of coal ends up in half a ton of char, so that the ash content about doubles [2, p. 2-132]. That is a general statement, not a measurement, so using it as a check would be circular. A real ash balance needs analyses of the plant's own coal, char, liquid and fines.

**Energy gives a limit only.** The coal holds 41.0 GJ per tonne of char and the two products 32.9 GJ (*calculated*). The other 8.1 GJ covers the pyrolysis gas, fines and losses together. It does not show how much of each there was.

**Fines are real but not quantified.** The pyrolyser cyclone caught only 75% of the dust, and the fines were slurried away [1, pp. 21–22]. Solids collected in the process water could not be returned to the product [1, p. 28]. The sources also do not say whether "raw coal feed" was weighed before or after screening.

**Consequence for a model:** do not convert the whole 2,126 kg into char, liquid and gas. Carry a separate fines or reject stream and get its amount first.

### Sensitivity to the period

| Period | Coal, kg | Liquid, kg | Dry residual, kg |
| --- | ---: | ---: | ---: |
| 1995 | 2,301 | 204 | 563 |
| 1996 | 2,042 | 180 | 400 |
| January to May 1997 | 1,972 | 191 | 339 |
| **1995 to May 1997 (reference)** | **2,126** | **191** | **450** |
| 1995 to June 1997, with the later 1997 figures in [2, p. 2-132] | 2,132 | 192 | 454 |
| Steady rate stated by DOE: 250 short tons of char and 250 barrels from 500 short tons of coal [2, p. 2-131] | 2,000 | 184 | 366 |

All rows are *calculated* with the same moisture contents and liquid density, which is **ASSUMED**. The char yield improved each year from 1995 to May 1997.

## Energy and utilities

| Item | Value | Status |
| --- | --- | --- |
| Source of process heat | Make-up fuel, normally natural gas, supplies 30% in the commercial design [2, p. 2-133]; the other 70% is read as pyrolysis gas | Design split, not metered |
| Heat to dry the coal | 1.51 GJ per t of char | *calculated*: 588 kg × 2,571 kJ/kg, water at 25 °C to vapour at 100 °C [7] |
| Heat to bring dry coal to 538 °C | 1.03 GJ per t of char | *calculated*: 1,538 kg × 1.3 kJ/(kg K) × 513 K; the heat capacity is **ASSUMED** |
| Sum, without losses | 2.54 GJ per t of char | Heat of pyrolysis, stack loss and wall loss left out |
| Natural gas at 30% of that sum | 0.76 GJ per t of char | Illustration only. Real use is **OPEN** and should be higher because of stack losses |
| Electricity | **OPEN** | No figure in the sources used |
| Nitrogen, steam, cooling water, make-up water | **OPEN** | |

**Energy balance.** Per tonne of char, the coal holds 41.0 GJ, the char 25.8 GJ and the liquid 7.1 GJ (*calculated*). The liquid's figure rests on DOE's published 140,000 Btu/US gal [2, p. 2-131] and the volume from the plant record. The difference of 8.1 GJ is more than the 2.54 GJ above. It also covers fines, losses and any uncounted coal, so it is not a measure of gas production. DOE's range of 8,000–8,700 Btu/lb for coals of this basin [1, p. 11] would put the coal at 39.6–43.0 GJ and the difference at 6.7–10.1 GJ.

## Emissions, waste and hazards

**Sulfur.** The coal brings 9.57 kg per tonne of char. The char keeps 3.60 kg and the liquid 1.14 kg, which leaves 4.82 kg (*calculated* from [2, p. 2-131]). If all of it became SO₂, that would be 9.6 kg before the scrubbers. The scrubbers remove most of the sulfur oxides [1, p. 11], but the sources used give no efficiency, so stack SO₂ is **OPEN**. If all 4.82 kg were captured, the scrubbers would use 15.9 kg of sodium carbonate and make 21.4 kg of dry sodium sulfate (*calculated*, one mole of carbonate per mole of sulfur, no excess). These are upper values: some sulfur leaves with fines.

**Stack tests.** Tests in November 1995 found NOₓ, SOₓ, CO, organic compounds and particulates within the permit limits [1, p. 28]. The reports read here do not give the measured rates, which stay **OPEN**.

**Hazards: not assessed.** The sources do show these points, which a design must address:

- fresh char that heats itself and can ignite;
- coal and char dust;
- hot gas containing carbon monoxide and hydrocarbons, with oxygen excursions when the combustors were poorly controlled [1, p. 24];
- an oily liquid that contains phenolic compounds, since a cresylic acid cut was planned from it [2, p. 2-133].

The classification and exposure limits of the liquid are **OPEN**.

## Library crosswalk

| Entry | Relation |
| --- | --- |
| `coke-oven-1` | Same family, other product. It cokes a bituminous blend at about 1,050 °C, sells surplus gas and recovers tar, benzole and sulfur. This case uses non-coking coal at about 538 °C, sells no gas and recovers one liquid. **Its yields must not be reused here** |
| `hard-coal-preparation-1` | Possible model for screening and fines handling. It washes hard coal, while this feed is unwashed sub-bituminous coal |
| [`charcoal` (#903)](903-charcoal.md) | The wood analogue: a retort that burns its own gas. The products are not interchangeable without checking ash and volatile matter |
| [`benzene-crude-benzole` (#866)](866-benzene-crude-benzole.md) | No link. No light-oil fraction is recovered here |
| [`naphthalene` (#1098)](1098-naphthalene.md) | No feed link shown. That brief starts from high-temperature coal tar. The naphthalene content of this liquid is **OPEN** |
| Tar distillation (#1253) | Possible user of the liquid, but it is made at a much lower temperature than coke-oven tar and should not be assumed equal to it |
| [Cresols and xylenols (#933)](933-cresols-xylenols.md) | The study proposed a crude cresylic acid cut from the liquid [2, p. 2-133] |
| [Coal liquefaction (#926)](926-coal-liquefaction.md) | Other route to coal liquids, with hydrogen |
| [Smelting reduction (#1055)](1055-smelting-reduction-iron.md) | Possible user of the char, not demonstrated |

The open inventory has a Tier-0 estimate for lignite mining (`lignite-supply` in `lci/open/fuels-supply.yaml`), which is not the coal used here. The chemical registry has `coking-coal` and `hard-coal`, but no entry for sub-bituminous coal, low-temperature char or its liquid. A process folder would need them. `coal-tar` should not stand in for the liquid.

## What to settle before a flowsheet

1. Amount and analysis of the fines and of the coal rejected by the screen.
2. Whether "raw coal feed" was weighed before or after screening.
3. Moisture, ash and ultimate analysis of the plant's own coal and char, and density, ash, carbon and hydrogen content of the liquid, from a source with clear reuse terms.
4. Metered natural gas, electricity, nitrogen and water at the plant.
5. Flow and composition of the pyrolysis gas.
6. Oxygen uptake, oxidation gases and mass change of the char in the deactivation bed and in outdoor finishing, and whether the char tonnage was recorded before or after finishing.
7. An open plant balance for Chinese semi-coke. If one is found, reconsider the reference case, because that industry is far larger.

Decision for a reviewer: keep this case as a future variant, or wait for the semi-coke data. **We suggest waiting**, because items 1 and 4 can change every per-tonne result.

## Source register

| No. | Source | Used for | Reuse terms |
| --- | --- | --- | --- |
| 1 | US DOE, National Energy Technology Laboratory (2002), *The ENCOAL Mild Coal Gasification Project: A DOE Assessment*, DOE/NETL-2002/1171, [OSTI 792805](https://www.osti.gov/servlets/purl/792805). Printed pages | Plant record, process steps, status | US federal agency publication, treated as public domain (17 U.S.C. 105) |
| 2 | US DOE, Assistant Secretary for Fossil Energy (2000), *Clean Coal Technology Demonstration Program: Project Fact Sheets 2000*, DOE/FE-0419, [OSTI 769382](https://www.osti.gov/servlets/purl/769382), printed pp. 2-130 to 2-133 (PDF pp. 161–164). Pages 2-131 and 2-132 checked by eye. The same heating values are repeated in DOE/FE-0459-2 (2003), p. 129, [OSTI 827245](https://www.osti.gov/servlets/purl/827245) | Heating values of coal, char and liquid; sulfur; water and solids in the liquid; steady rates; project status | US federal agency publication, treated as public domain (17 U.S.C. 105) |
| 3 | Stricker and Ellis (1999), "Coal quality and geochemistry, Powder River Basin, Wyoming and Montana", chapter PQ in US Geological Survey Professional Paper 1625-A, [PDF](https://pubs.usgs.gov/pp/p1625a/Chapters/PQ.pdf), p. PQ-1 and Table PQ-1 | Mean moisture and ash of the regional coal | US federal agency publication, treated as public domain (17 U.S.C. 105). Two published means only |
| 4 | US EPA, [40 CFR part 98, subpart C, Table C-1](https://www.law.cornell.edu/cfr/text/40/appendix-Table_C-1_to_subpart_C_of_part_98), read 2026-12-30 | CO₂ factor for sub-bituminous coal | US federal regulation, public domain |
| 5 | Li et al. (2016), "Semi-coke briquettes: towards reducing emissions of primary PM2.5, particulate carbon, and carbon monoxide from household coal combustion in China", *Scientific Reports* 6, 19306, [doi:10.1038/srep19306](https://doi.org/10.1038/srep19306), Results | Chinese semi-coke output and temperature range | CC BY 4.0 |
| 6 | *Coal Pyrolysis*, Ullmann's Encyclopedia of Industrial Chemistry, [doi:10.1002/14356007.a07_245.pub2](https://doi.org/10.1002/14356007.a07_245.pub2) | Classification of routes only, through the comment on the issue. Not read for this brief, no value used | Licensed. Nothing copied |
| 7 | `chemicals` 1.5.2, [module `iapws`](https://github.com/CalebBell/chemicals), IAPWS-95. The underlying release (Wagner and Pruß 2002) was not read | Water enthalpies: 104.9 kJ/kg at 25 °C and 2,675.5 kJ/kg as saturated vapour at 101.325 kPa. Atomic masses for sulfur and carbon | MIT |

**Contractor sources set aside, no values used.** An earlier version of this brief took numbers from five documents that state no open licence. Free access on OSTI and unlimited distribution are not a licence, so their numbers were replaced or marked **ASSUMED** or **OPEN**:

- ENCOAL Corporation (1997), DOE/MC/27339-5796, -5797 and -5798: [OSTI 582499](https://www.osti.gov/biblio/582499), [578495](https://www.osti.gov/biblio/578495) and [588548](https://www.osti.gov/biblio/588548). The first holds analyses of the plant's coal, char and liquid. Written permission to use them would allow the ash balance above.
- Rozelle, Leisenring and Mosser (2018), [OSTI 1457712](https://www.osti.gov/biblio/1457712).
- Frederick and Knottnerus (1997), [OSTI 682310](https://www.osti.gov/biblio/682310).

**Also set aside, no values used:** ENCOAL Corporation (1994), *Public Design and Construction Report*, DOE/MC/27339-4065, [OSTI 102279](https://www.osti.gov/servlets/purl/102279). It holds a design gas composition and burner sizes, but it carries a limited-rights legend for proprietary data. A person should check whether that legend still applies before anyone uses it.
