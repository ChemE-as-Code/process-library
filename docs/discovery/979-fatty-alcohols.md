# Fatty alcohols: C12–C14 natural detergent alcohol

Discovery brief for [#979](https://github.com/ChemE-as-Code/process-library/issues/979)
under [#174](https://github.com/ChemE-as-Code/process-library/issues/174).
**Unreviewed.** Calculation maturity and tier are not assessed. No process ID is reserved.

Numbers in brackets point to the [sources](#sources). Values are sourced, *calculated* here,
**ASSUMED** or **OPEN**.

## Recommendation

Model **C12–C14 alcohol made from lauric fatty acids through the methyl ester**, with vapour-phase
hydrogenolysis at about 41 bar over a copper catalyst. One patent [1] gives the flowsheet, the
conditions and a stream table, and the methanol loop closes inside the plant.

Per tonne of alcohol (*calculated*):

- **Fatty acid: 1,110 kg**, against 1,072 kg in theory.
- **Hydrogen: 23 kg**, against 20.9 kg in theory.
- **Methanol: 16 kg make-up.** About 166 kg is bound and released again inside the plant.
- **Hydrogen circulation: about 5.3 t.** Moving it takes roughly 0.2 MWh of electricity.

**Keep P3.** The main gaps are a measured energy use and proof of a named plant's current output.

## Gap in the library

| Place checked | Finding |
| --- | --- |
| `processes/`, `coverage.yaml` | No entry makes a fatty alcohol. `fatty-alcohol-ethoxylates-1` consumes a C12–C14 alcohol of hydroxyl value 289 and names #979 as the missing supplier |
| [Brief #834](834-detergent-oxo-alcohol.md) | Covers a C13/C15 **oxo** alcohol. It leaves the natural route to this issue |
| `lci/open/` | `fatty-alcohols-c12-c18-hydrogenolysis` stands in for fatty alcohol, also as feed of the open ethoxylate and ether sulfate entries |
| `chemicals/chemicals.yaml` | Has `lauric-acid`, `hydrogen` and `methanol`. Lacks 1-dodecanol, 1-tetradecanol, myristic acid and the methyl esters |

**What the stand-in assumes.** It is a Tier-0 estimate for an average C14.5 chain. Refined soybean oil
replaces the lauric oils. Methanol make-up (5 kg/t), steam heat (1.5 MWh/t) and electricity
(0.45 MWh/t) are all ASSUMED there. Its electricity is meant for a 250 to 300 bar plant, not the
41 bar plant chosen here.

## Product

| Item | Value | Basis |
| --- | --- | --- |
| Functional unit | 1 t of C12–C14 alcohol contained in the distilled liquid, at the inlet to product storage | Choice |
| Grade | KALCOL 2470, sold as "Alcohol C12-14", CAS 68855-56-1, liquid | [2] |
| Chain length | C12 70–76%, C14 24–30%, C10 and C16 below 2% each | [2] |
| Quality | Hydroxyl value 285–293, acid value below 0.03, saponification value below 0.3, water below 0.1% | [2] |
| Total alcohol | At least 98 wt% | **ASSUMED**, borrowed from another supplier's C12–C14 grade [3]. [2] gives none |
| Chain split in the balance | 73 wt% C12, 27 wt% C14 | **ASSUMED**, midpoints of [2] |

The split gives a mean molar mass of 193.16 and a hydroxyl value of 56,105 / 193.16 = **290**
(*calculated*). That lies inside the range of [2] and close to the 289 that
`fatty-alcohol-ethoxylates-1` needs. The grade in [3] has more C14 (41–47%) and a hydroxyl value of
274–287, so the two are not interchangeable.

## Routes and demonstrated scale

Capacities are nameplate or announced figures, not measured output.

| Route | Evidence of scale | Decision |
| --- | --- | --- |
| **Methyl ester hydrogenolysis, natural oil** | Ecogreen had 122 kt/a of natural alcohol at Batam and Medan, and planned about 70 kt/a more at Batam with Davy technology [4]. The route of the existing units, and completion of the new one, are **OPEN**. The licensor claims the most natural alcohol plants worldwide, without a number [5] | **Select** |
| Fatty acid hydrogenation through the wax ester | Saudi Kayan, Jubail: 83 kt/a announced in 2010 with Lurgi technology, on palm kernel and coconut oil, start-up planned for the end of 2013 [6]. Actual start-up **OPEN** | Variant. Needs no methanol, but recycles product alcohol |
| Ziegler (ethylene, aluminium alkyls) | Sasol, Lake Charles: a unit adding 173 kt/a of alcohol and 32 kt/a of alumina, 2020 [7] | Separate entry; different feeds and a co-product |
| Oxo (linear olefins, synthesis gas) | 2005 estimates: Shell 490 kt/a, BASF 310 kt/a [8] | Covered by [#834](834-detergent-oxo-alcohol.md) |

Estimated world capacity for all routes was 3.35 Mt/a in 2012 [8].

**Conditions of the two natural routes:**

| Variant | Conditions | Locator |
| --- | --- | --- |
| Ester, vapour phase, low pressure | 41 bar, 205 °C in, 214 °C out, Cu/Zn oxide | [1] col. 17 l. 49–64, col. 18 l. 1–2 |
| Ester, conventional gas phase | Above 200 °C, about 250–300 bar, copper mixed oxide such as copper chromite | [9] col. 1 l. 30–39 |
| Ester, trickle bed, laboratory | C12–C18 coconut ester, 250 bar, 200 °C, H₂:ester 100, product with 0.2 wt% ester and 0.05 wt% hydrocarbons | [9] col. 7, Table 2, comparison example 2 |
| Wax ester, trickle bed | 85 bar(a), 195 °C, 50 mol H₂ per mol wax ester, copper catalyst (BASF E 860) | [10] col. 4 l. 40–49 |

**Why the 41 bar case.** It is the only one found with a complete stream table. The price is a very
high gas flow: 48,942 / 100.8 = **486 mol H₂ per mol of ester** (*calculated* from [1], Table 1).

## Boundary

**Upstream, outside:** oil milling and refining, fat splitting with its glycerol (#978), distillation
of the acids to the C12–C14 cut, hydrogen (`hydrogen-1`) and methanol (`methanol-1`).

**Downstream, outside:** ethoxylation (`fatty-alcohol-ethoxylates-1`), sulfation (#1252), packing and
transport. Olefins belong only to the petrochemical routes.

All locators below refer to [1].

| Step | Operation | Locator |
| --- | --- | --- |
| Feed gate | Liquid fatty acid at 60 °C. The patent's cut is about 65/25/10 mol% C12/C14/C16 | col. 13 l. 62–67; Table 1, line 1 |
| Esterification | Fixed resin bed at 110 °C and 5 bar, then a tray column with resin on each tray, fed with dry methanol vapour, near 1.3 bar | col. 14 l. 1–7 and 15–60 |
| Methanol drying | Column at 1.3 bar; water leaves at the bottom, dimethyl ether is vented | col. 14 l. 61–68, col. 15 l. 8–13 |
| Hydrogenolysis | Ester evaporated into hot hydrogen at about 205 °C and 41 bar; fixed bed of reduced catalyst, typically 35 wt% CuO and 65 wt% ZnO before reduction | col. 17 l. 40–64 |
| Gas loop | Cooling, separation, purge, recirculation, make-up hydrogen | col. 18 l. 5–21 |
| Methanol recovery | Column takes methanol off the crude alcohol and returns it to esterification | col. 18 l. 28–44 |
| Ester removal | Leftover methyl ester is turned into heavy wax ester over an alkyl titanate at 160–200 °C | col. 18 l. 51–62, col. 19 l. 1–9 |
| Distillation | Vacuum column, vent at 0.005 bar, reboiler at about 240 °C; alkanes overhead, alcohol as side draw | col. 19 l. 10–39 |
| Bottoms recovery | Wax ester reacts back with excess methanol at about 180 °C and 42 bar; ester and alcohol return to hydrogenolysis | col. 19 l. 40 to col. 20 l. 39 |
| Outlets | Alcohol, alkanes, heavy purge, wastewater, vents | Table 1, lines 171, 163, 202, 39 |

**The feed cut must be narrower than the patent's.** Its 10 mol% of C16 would break the 2% limit of the
grade. This brief therefore sets a C12–C14 acid at the gate (**ASSUMED**). Such a cut is feasible: [10]
distils 666 kg of C12–C14 acid from 900 kg of coconut acids (col. 4 l. 26–32). The other choice is to
fractionate the alcohols after hydrogenolysis, which would add co-products to this boundary.

A final polishing step for aldehydes is part of the licensed process today [5]. Its conditions are **OPEN**.

## Screening balance

### Theory

| Reaction | Equation |
| --- | --- |
| Esterification | RCOOH + CH₃OH → RCOOCH₃ + H₂O |
| Hydrogenolysis | RCOOCH₃ + 2 H₂ → RCH₂OH + CH₃OH |
| **Sum** | **RCOOH + 2 H₂ → RCH₂OH + H₂O** |

One tonne of alcohol is 730/186.339 + 270/214.393 = 5.177 kmol (*calculated*).

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Fatty acid, 5.177 × 207.147 | 1,072.4 | Alcohol | 1,000.0 |
| Hydrogen, 10.354 × 2.016 | 20.9 | Water, 5.177 × 18.015 | 93.3 |
| **Total** | **1,093.3** | **Total** | **1,093.3** |

**Residual: 0.0 kg/t.** Methanol cancels: 5.177 × 32.042 = 165.9 kg is taken up in esterification and
the same amount is released in hydrogenolysis. The ester between the two steps is 1,145.0 kg.

### With the losses of the patent

Table 1 of [1] starts from 100 mol of acid and gives 96.6 mol of alcohol in the product (line 171), a
**molar yield of 96.6%**. The table below scales that case by 5.177 / 96.6 and applies it to the
C12–C14 split above. All masses are *calculated*.

| In | mol | kg | Out | mol | kg |
| --- | ---: | ---: | --- | ---: | ---: |
| Fatty acid | 100 | 1,110.1 | **Alcohol** | 96.6 | **1,000.0** |
| Hydrogen, fresh | 214.0 | 23.1 | Alkanes left in the product | 1.0 | 9.5 |
| Methanol, fresh | 9.2 | 15.8 | Alkanes, separate outlet | 1.0 | 9.5 |
| | | | Other organics | 1.4 | 14.5 |
| | | | Water | 104.0 | 100.4 |
| | | | Methanol in the wastewater | 0.5 | 0.9 |
| | | | Dimethyl ether | 2.0 | 4.9 |
| | | | Methanol, fate not stated | 4.7 | 8.1 |
| | | | Hydrogen dissolved, then vented | 12.0 | 1.3 |
| **Total** | | **1,149.0** | **Total** | | **1,149.1** |

**Residual: −0.1 kg/t** from rounding, and zero before rounding.

What was added to the patent's numbers:

- **Other organics** are the remaining 1.4 mol of C-chains: 0.5 unknown, 0.2 alcohol overhead,
  0.1 alcohol, 0.2 wax ester (two chains each) and 0.2 heavies in the purge. They are counted as alcohol
  (**ASSUMED**).
- **Alkanes** form by RCOOH + 3 H₂ → alkane + 2 H₂O (**ASSUMED** overall reaction).
- **Dimethyl ether** is taken as the whole 2.0 mol that the patent lists as unknowns including this
  ether (**ASSUMED**). It uses 4 mol of methanol.
- **Fresh hydrogen** is 96.6 × 2 + 1.4 × 2 + 2.0 × 3 + 12.0 = 214.0 mol. The patent lists 212.6 mol
  (line 124), 0.7% less.

**An independent check on water.** The reactions give 100 from esterification, 2 from alkanes and 2 from
ether, or 104 mol. The patent lists the same 104.0 mol in the wastewater (line 39).

**Purity.** The product liquid holds about 98.5 wt% alcohol, so it meets the 98 wt% target but not a
99% one. The alkane left in the product is the main impurity.

### Streams kept apart

| Stream | kg/t | Status |
| --- | ---: | --- |
| Methanol, fresh (line 41) | 15.8 | *Calculated* from [1] |
| Methanol returned to the first esterification bed (line 2) | 348 | Internal, *calculated* from [1] |
| Hydrogen into the reactor (line 109) | 5,288 | Internal, *calculated* from [1]. Fresh hydrogen is 0.4% of it |
| Loop purge (line 122) | **OPEN** | Not in Table 1; depends on inerts in the fresh hydrogen |
| Wash water | None in [1] | |
| Resin, hydrogenation catalyst, titanate | **OPEN** | No consumption given |

## Order-of-magnitude checks

### Hydrogen

- **Theory:** 2 × 2.016 / 193.16 = 0.0209 kg/kg, or **20.9 kg/t**.
- **Patent case:** 212.6 × 2.016 × 5.177 / 96.6 = **23.0 kg/t**, 10% above theory.
- **Library stand-in:** 18.2 kg/t. Its chain is longer: 20.9 × 193.16 / 221.41 = 18.2. The two agree.

### Energy

**Gas circulation.** The recycle gas (line 119) is 49,737 mol per 96.6 mol of alcohol, or 2,666 kmol/t,
at 39.7 bar and 60 °C. The discharge pressure is **ASSUMED** equal to the fresh hydrogen at 43.0 bar
(line 124).

2,666 × 8.314 × 333.15 × ln(43.0/39.7) / 3,600 = **164 kWh/t** as the ideal minimum, and about
**220 kWh/t** at 75% efficiency (**ASSUMED**). The stand-in's 450 kWh/t for the whole plant is of the
same order.

**Heat.** This is an illustrative estimate of two gross evaporation duties, using heats of vaporisation
at 25 °C from [11]. It is not a steam demand:

| Duty | Arithmetic | MJ/t |
| --- | --- | ---: |
| Dry methanol vapour to esterification (line 21) | 200 × 5.177/96.6 × 37.6 | 403 |
| Alcohol evaporated once in the vacuum column | 3.918 × 91.9 + 1.259 × 105.4 | 493 |
| **Sum, gross and illustrative** | | **896** |

The 896 MJ/t is not a lower bound on external heating, for two reasons:

- The heats of vaporisation are for 25 °C, not for the temperatures at which the plant evaporates these
  streams. They generally fall as temperature rises.
- The sources do not specify heat recovery. Heat from condensing vapours, hot product streams or the
  reaction could supply part of these duties.

The estimate also leaves out reflux, both methanol columns, feed heating and all losses, which would add
to the demand. It therefore neither confirms nor rejects the stand-in's 1.5 MWh/t (5,400 MJ/t). Actual
steam demand is **OPEN**.

**Reaction heat** is about 0.4 GJ/t released overall, from −76.4 kJ/mol for C12 and −77.6 kJ/mol for
C14 (*calculated* from liquid heats of formation in [11]). Most of it leaves at low temperature.

**A warning on the patent's temperatures.** The heat of the vapour-phase step is only about 22 kJ/mol
for C12 [11]. Spread over the large gas flow, it would warm the gas by 1 to 2 °C (*calculated*). The
patent shows 9 °C (205 to 214 °C). Do not size the reactor or heat exchange from those two figures.

## Sources not used

- **ecoinvent.** The issue links an ecoinvent dataset. It is a licensed database, so it was not opened
  and no value here comes from it. Table 1 of [8] is adapted from ecoinvent and is not used either.
- **Ullmann.** Only the cross-reference in the issue was read. No number comes from the article.

## Open points

1. **Plant evidence:** the route and current output of a named methyl ester plant, including whether the
   Batam expansion was built.
2. **Energy:** measured steam and electricity for a 41 bar plant, and its heat recovery.
3. **Specification:** total alcohol, alkane and aldehyde limits for the chosen grade.
4. **Yield:** Table 1 of [1] is an approximate design case, not plant data. It needs a second source.
5. **Catalyst:** life, consumption and disposal, and hydrogen purge.
6. **Feed:** an open composition and price for the C12–C14 acid. #978 has to supply it.
7. **Hazards: not assessed.** Hydrogen at 41 bar, methanol and dimethyl ether vapour come first.

## Sources

Read on 2026-12-29. Facts are restated in our own words. Patent columns and lines were read from page
images; lines are counted by eye and may be off by one or two.

1. [US 5,157,168](https://patents.google.com/patent/US5157168A/en), *Process for the production of fatty alcohols*. Plant of Fig. 1, Table 1 in col. 19–22.
2. Kao, [KALCOL 2470](https://chemical.kao.com/en/products/B0002262_en), product page.
3. Chemceed, [C12-C14 fatty alcohol sales specifications](https://chemceed.com/wp-content/uploads/2015/11/C12-C14-Fatty-Alcohol-Sales-Specs-00.pdf).
4. IFC, [Ecogreen II, project 23922](https://disclosures.ifc.org/project-detail/SPI/23922/ecogreen-ii), project description.
5. Johnson Matthey, [Natural detergent alcohols process](https://web.archive.org/web/20230927221557/https://matthey.com/products-and-markets/chemicals/process-licensing/natural-detergent-alcohols-process), archived 27 September 2023. It also states 40 bar, vapour phase and a chrome-free copper catalyst.
6. SABIC, [press release of 29 August 2010](https://www.zawya.com/en/press-release/sabic-signs-natural-alcohol-technology-licensing-agreement-f88biu0g).
7. Chemical Engineering, [Sasol achieves beneficial operations at Lake Charles alcohols unit](https://www.chemengonline.com/sasol-achieves-beneficial-operations-at-lake-charles-alcohols-unit), 23 June 2020.
8. J. Shah et al., J. Surfact. Deterg. 19 (2016) 1333–1351, [doi:10.1007/s11743-016-1867-y](https://doi.org/10.1007/s11743-016-1867-y), CC BY 4.0. Capacity estimates from the text only; they come from works it cites.
9. [US 5,043,485](https://patents.google.com/patent/US5043485A/en), *Process for the hydrogenation of fatty acid methyl ester mixtures*.
10. [US 8,426,654 B2](https://patents.google.com/patent/US8426654B2/en), *Method for the production of fatty alcohols*.
11. [`chemicals` 1.5.2](https://pypi.org/project/chemicals/1.5.2/), Python package, MIT. Heats of formation at 25 °C. For the alcohols, the heat of vaporisation is the gas value minus the liquid value; for methanol it is the correlation of Perry's table 2-150 at 25 °C.
