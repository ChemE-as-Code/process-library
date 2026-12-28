# Tungsten concentrate (scheelite ore to 65% WO₃)

**Unreviewed discovery brief for [#800](https://github.com/ChemE-as-Code/process-library/issues/800) under tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** No process ID is reserved. Calculation maturity and review are **not assessed**.

**Recommendation: model scheelite flotation with a heated cleaning stage, on the 2016 design basis of the Sangdong mine in Korea** (1). That report is the only open source we found that gives a flowsheet, grade, recovery, water diagram and plant electricity for one site. Its reagent doses are missing, and its water and energy figures do not fully agree with each other. Both points are worked through below.

USGS estimates world mine production of 85,000 t of contained tungsten in 2025, of which China produced 67,000 t (2). Sangdong made its first concentrate in September 2026 (3), and its plant was still ramping up in the fourth quarter (4). All Sangdong figures here are design values, not plant data.

## Boundary and functional unit

| Decision | Reference case |
| --- | --- |
| Functional unit | 1,000 kg of scheelite concentrate, dry basis, bagged at 3% moisture at the plant gate |
| Grade | 65% WO₃ (1, p. 183). *Calculated*, this is 515 kg W, or 80.7% CaWO₄ if all tungsten is scheelite. Impurity limits are **OPEN**. |
| Feed | Skarn ore at 0.69% WO₃, dry basis, with 10% moisture (1, p. 183) |
| Inside | Crushing, grinding, sulfide flotation, scheelite flotation, heated cleaning, filtration, drying, bagging, tailings thickening and filtration, process water treatment |
| Water boundary | Mine water, river water and ore moisture enter. Treated effluent and water held in tailings leave. Recycle between thickener, treatment and flotation is internal. |
| Upstream, outside | Underground mining and ore haulage. Placing tailings as mine backfill also belongs to the mine. |
| Downstream, outside | Conversion to ammonium paratungstate (APT), tungsten powder, tungsten carbide or ferrotungsten |

**Mining scope for the upstream model.** The design combines about 60% cut-and-fill with 40% inclined panel stoping, both underground (1, p. 241). An open pit would need its own data.

**The waste rock ratio is OPEN.** The report plans 750,000 t of waste rock over an eight-year period, and separately mentions about 500,000 t before production (1, p. 214). It does not say when the eight years start or whether the 750,000 t includes the earlier amount. The ore schedule runs for 13 years (1, p. 176), so the waste must not be divided by the whole reserve. For orientation only: **if** the period is production years 1–8, the matching ore is 4.945 Mt (sum of the schedule). *Calculated*, the ratio is then 0.15 t of waste rock per tonne of ore, or 0.25 if the 500,000 t is additional. Do not use either value in a dataset before the period is confirmed.

## Route selection

| Route | Industrial evidence | Decision |
| --- | --- | --- |
| Scheelite flotation with heated cleaning (Petrov process) | Sangdong design (1). A review reports it in use at most Chinese and Russian mines (5). | **Reference.** It reaches a saleable grade from fine-grained ore. |
| Scheelite flotation without heating | Mittersill, Austria, makes about 32% WO₃ because its own conversion plant accepts it (5) | Variant for integrated producers. The lower grade must be carried into the downstream model. |
| Gravity separation plus flotation of scheelite | Cantung, Canada, planned 58.3% recovery to a 60–70% WO₃ gravity product and 21.2% to a 45–50% flotation product (6, p. 21) | Variant for coarser ore. It makes two grades. |
| Gravity separation of scheelite alone | Los Santos, Spain: 0.32% WO₃ feed and 60% recovery (6, p. 21) | Variant. No fatty acid flotation, but lower recovery. |
| Gravity separation of wolframite | Panasqueira, Portugal: dense-media separation, then cyclones and tables (6, p. 20) | Separate mineral feed and flowsheet. Yields and utilities are **OPEN**. |

## Process outline

1. Crush to below 19 mm with a jaw crusher and a cone crusher in closed circuit with a screen. Grind in a rod mill and a ball mill to 80% below 75 µm (1, p. 185).
2. Float molybdenite and other sulfides first. Thicken the remaining pulp to 55% solids to shed the sulfide reagents (1, p. 186).
3. Condition, dilute to 35% solids and float scheelite with two cleaning stages. This gives a primary concentrate of 7–8% WO₃ (1, pp. 186–187).
4. Remove magnetic minerals (1, p. 184).
5. Thicken to 60% solids, condition at 90 °C for 90 minutes, then dilute to 18% solids and refloat with three cleaning stages (1, p. 187).
6. Filter, dry to 3% moisture and bag. Store the heated-circuit tailings as middlings for later retreatment (1, p. 187).

Scheelite stays chemically unchanged. The heated step works on collector films at mineral surfaces, so the model needs no ore conversion reaction.

## Screening balance

### Ore demand

Ore per tonne of concentrate = grade of concentrate / (grade of ore × recovery)
= 0.65 / (0.0069 × 0.81) = **116.3 t dry ore**.

Three checks support the figure:

- **Mass yield:** 1 / 116.3 = 0.86%, as the report states (1, p. 183).
- **Annual output:** 640,000 t/y of ore (1, p. 243) gives 5,503 t/y of concentrate, against 5,519 t/y in the design criteria.
- **Pilot recovery:** 81.13% at 65.26% WO₃ for Main Zone ore and 78.81% at 66.07% for Footwall ore (1, pp. 90–91). The mass yields of about 9% printed beside them cannot refer to ore. *Calculated*, 9.13% implies a feed of 7.3% WO₃, which matches the primary concentrate.

Ore grade matters more than recovery:

| Case | WO₃ in ore | Recovery | Ore, t per t concentrate |
| --- | ---: | ---: | ---: |
| Reference, process design | 0.69% | 81% | 116.3 |
| Average of the 2016 reserve (1, p. 18), same recovery **ASSUMED** | 0.45% | 81% | 178.3 |
| Low recovery, **ASSUMED** | 0.69% | 75% | 125.6 |
| High recovery, **ASSUMED** | 0.69% | 85% | 110.8 |

The report designs the plant for 0.69% but its reserve averages 0.45%. A life-cycle dataset should use the grade of the mine plan. At 0.45%, every input below that scales with ore rises by 53% per tonne of concentrate.

### Solids and tungsten

The primary concentrate is taken at 7.5% WO₃, the middle of the design range. Recovery in the heated circuit is **ASSUMED** at 95%, with middlings leaving and not returning. Overall recovery stays at 81%.

| Stream | Dry solids (kg) | WO₃ (kg) | WO₃ grade |
| --- | ---: | ---: | ---: |
| **In:** ore | **116,300** | **802.5** | 0.69% |
| Concentrate | 1,000 | 650.0 | 65% |
| Middlings, 650 / (0.95 × 0.075) − 1,000 | 8,123 | 34.2 | 0.42% |
| Final tailings, by difference | 107,177 | 118.3 | 0.11% |
| **Out** | **116,300** | **802.5** | |

Final tailings include the sulfide concentrate and the magnetic fraction, whose masses are **OPEN**. Collector tests lost 0.5–0.8% of the WO₃ to the sulfide products (1, p. 91), or 4–6 kg here. Solids in reagents are left out of this table.

The design sends 66% of tailings to active stopes and 16% to old workings (1, p. 187). *Calculated*, that is 70.7 t and 17.1 t. The remaining 19.3 t is filtered and stored on the surface with waste rock. Middlings are extra, at 7% of the ore mass, and need a fate if they are never retreated.

### Water

The report's water diagram (1, p. 205) fits a dry ore rate of 80 t/h: 1,920 t/d is 80 t/h, and 80 / (80 + 130) gives its 38% solids. One hour then yields 80 / 116.3 = 0.688 t of concentrate.

| Flow | Design (m³/h) | Per t concentrate (m³) |
| --- | ---: | ---: |
| **In:** mine water | 28 | 40.7 |
| **In:** river water, maximum | 30 | 43.6 |
| **In:** ore moisture | 9 | 13.1 |
| **Total in** | **67** | **97.4** |
| **Out:** treated effluent, maximum | 36 | 52.3 |
| **Out:** water in tailings | 31 | 45.1 |
| **Total out** | **67** | **97.4** |
| Internal: thickener overflow to treatment | 94 | 136.7 |

The 0.03 m³ in the bags, dryer vapour and evaporation are ignored. Fresh water is 84.3 m³ per tonne of concentrate, or 0.73 m³ per tonne of ore. The 500,000 m³/y in the report's text (1, p. 204) gives 0.78 m³ per tonne of ore, which agrees within 8%.

**The recycle share does not agree.** The text states about 75% of 2 million m³/y. The diagram gives 94 / (94 + 58) = 62%. This brief uses the diagram because it closes. For comparison, a patent on scheelite flotation prefers fresh water but allows up to about 70% recycled water, with about 50% as the better value (7, col. 2, ll. 45–48). The 62% lies inside that range and the 75% above it. The patent does not say what treatment recycled water needs.

At Sangdong, the report plans softening and reverse osmosis for its own water, because the mine water is hard and salt builds up on recycling (1, pp. 188, 205). That is a design choice for this site. The treatment needed at a given recycle share depends on the ore, the make-up water and the reagent doses, and is **OPEN**.

## Reagents

The report names sodium carbonate, sodium silicate, lime and two proprietary collectors but gives **no doses**. The base values come from laboratory flotation of 0.41% WO₃ Sangdong ore (8, §§2.2 and 3.3). Applying them to a continuous plant is **ASSUMED**.

| Reagent | Base dose (kg/t ore) | Per t concentrate (kg) | Range in patent (7), kg/t ore |
| --- | ---: | ---: | --- |
| Sodium carbonate, pH control and depressant | 4 | 465 | 2.5–7.5 (col. 2, ll. 57–60) |
| Sodium silicate, depressant | 4 | 465 | 1.5–5 (col. 3, ll. 41–45) |
| Oleic acid, scheelite collector | 0.3 | 34.9 | 0.025–0.125 (col. 3, ll. 56–60) |
| Xanthate, sulfide collector | 0.15 | 17.4 | not given |
| Frothers, sulfide and scheelite stages (0.05 + 0.075) | 0.125 | 14.5 | not compared |

Patent doses are converted from pounds per short ton. The laboratory circuit had no heated stage. The review puts sodium silicate at 2–4% during heated conditioning (5), so that stage needs its own dose, which is **OPEN**. So are lime, flocculant and the chemicals for water treatment.

The laboratory paper also reports 71.2% WO₃ at 83.37% recovery in locked cycles. Its 0.72% mass yield does not fit its 0.41% feed grade, since 0.41 × 0.8337 / 71.2 gives 0.48%. Only the doses are used here.

**Salt is the hidden problem.** *Calculated*, the base doses bring in 377 kg of sodium per tonne of concentrate (silicate taken as Na₂SiO₃, **ASSUMED**). Spread over the 97.4 m³ of water that leaves, that is about 3,900 mg/L. The report expects discharge only about 100 mg/L above raw water (1, p. 189), which would carry less than 10 kg. Real doses must be far lower, or most of the sodium must leave in solids or in a brine that the water diagram does not show. The report does include reverse osmosis (1, p. 205), but no brine outlet.

## Energy

| Item | Per t ore | Per t concentrate | Basis |
| --- | ---: | ---: | --- |
| Plant electricity, base | 41.1 kWh | 4,780 kWh | 26,313 MWh/y (1, p. 198) over 640,000 t/y |
| Plant electricity, low case | 27.8 kWh | 3,230 kWh | Power cost of $2.22/t ore (1, p. 243) at $0.08/kWh (1, p. 240) |
| Heat for the 90 °C conditioning | | 2.5 GJ | *Calculated* below, before losses |
| Heat for drying | | 0.2 GJ | *Calculated* from **ASSUMED** 10% cake moisture and 2.6 GJ/t water |

**Electricity cross-check.** Bond's law with the measured work index of 18.7 kWh/t (1, p. 90), an 80% passing feed size of 13 mm (**ASSUMED**) and a 75 µm product gives 10 × 18.7 × (1/√75 − 1/√13,000) = 20.0 kWh/t for grinding alone. A literature range of 13–15 kWh/t for all of beneficiation (9, p. 13) is therefore too low for this ore. The base figure equals an average load of 3,290 kW over 8,000 h/y, or 82% of the 4,006 kW installed (1, p. 189). It may be high, because the report cut installed power from 5,109 kW without updating power costs.

**Heat.** The 9.12 t of primary concentrate at 60% solids carries 6.08 t of water. Warming both from 15 to 90 °C takes 6.08 × 4.19 × 75 + 9.12 × 0.8 × 75 = 2,460 MJ. The start temperature and the solids heat capacity of 0.8 kJ/(kg·K) are **ASSUMED**. Internal recycles return to the heated tanks and raise this figure. The design has a steam boiler (1, p. 189), but its fuel and rating are **OPEN**.

**Outside the boundary**, the same table gives *calculated* loads of 2,040 kWh for the mine and 1,020 kWh for backfill per tonne of concentrate. Mine diesel and explosives are **OPEN**.

## Co-products and allocation

The reference design has **one saleable product**, so it needs no allocation ([system model §2](../system-model.md#2-multi-functionality)). The sulfide concentrate, with its molybdenum and bismuth, goes to final tailings (1, p. 186).

- **If molybdenum or bismuth is recovered**, subdivide its cleaning first, then apply the price rule to the shared ore burden. Test recoveries were only 17–20% for Mo and 29–32% for Bi (1, p. 91).
- **If middlings are sold or retreated**, count their WO₃ once, either as added recovery or as a second product.
- **Two concentrate grades**, as at Cantung, should be compared on contained WO₃. Rotterdam prices are quoted that way: $380 per 10 kg WO₃ on average in 2025 (2), or about $24,700 per tonne of 65% concentrate.
- **Backfill** carries no credit for replaced material. Its binder and pumping belong to the mine.

## Library interfaces

- **Chemical conversion is a downstream extension.** APT and tungsten compounds belong to [#1263](https://github.com/ChemE-as-Code/process-library/issues/1263) and carburisation to [#887](https://github.com/ChemE-as-Code/process-library/issues/887). This brief hands over 515 kg of contained tungsten per tonne and balances none of those steps.
- **[Cemented carbides brief, #1609](1609-cemented-carbides.md)** starts from purchased tungsten carbide. It cannot take this concentrate directly.
- **[Molybdenum concentrate brief, #784](784-molybdenum-concentrate.md)** is a similar flotation case. The molybdenum here is a minor impurity stream, not a supplier to it.
- **Open background entry `tungsten`** (`lci/open/feeds-w8c.yaml`) covers a mix of primary and secondary metal from cradle to gate, for climate change only. It is not a proxy for concentrate. A finished concentrate model could later replace its mining share.
- **Reagents:** `soda-ash-1` or `soda-ash-trona-1` can supply sodium carbonate, and `hydrated-lime-1` lime. `lci/mappings.yaml` has a `sodium-silicate` entry. Match dry or solution basis before linking.
- `chemicals/chemicals.yaml` already has `sodium-carbonate`, `sodium-silicate-solution`, `calcium-hydroxide`, `oleic-acid` and `water`. Scheelite ore, scheelite concentrate, xanthate and frother need entries when a process folder is started.

## Hazards and emissions

- **Silica dust.** Laboratory ore contained 57.2% total SiO₂ (8, Table 1). The quartz share is **OPEN**. In the US the mill falls under MSHA, not OSHA. The 2024 rule sets 50 µg/m³ of respirable crystalline silica over a full shift (10), but a court stay has suspended compliance. Until it ends, metal and nonmetal mines follow the older limits in 30 CFR 56.5001 and 57.5001 (11).
- **Water.** Effluent carries sodium salts and residual organic reagents. The design relies on aeration to remove 85–90% of biochemical oxygen demand and notes that this leaves salinity unchanged (1, p. 188). Measured fluoride, molybdenum, arsenic and tungsten are **OPEN**.
- **Acid drainage.** About 10% of waste rock is potentially acid forming (1, p. 214). Tailings hold the rejected sulfides and need their own test.
- **Reagents.** Xanthate can release toxic, flammable carbon disulfide when it decomposes. The patent's option of cyanide as a sulfide depressant (7, col. 4, ll. 54–63) is not adopted.
- **Air.** Boiler exhaust follows from the open fuel choice. Crushing has bag filters (1, p. 185), with no emission figure.

## Open points

1. Measured ore grade, recovery, concentrate assay and output from the 2026 ramp-up.
2. Plant reagent doses, especially sodium carbonate and silicate, and the sodium balance they imply.
3. Destination of reverse osmosis brine.
4. Metered electricity by section, to settle 28 against 41 kWh/t ore.
5. Boiler fuel and steam demand, including heated-circuit recycles.
6. Mass and assay of middlings, sulfide concentrate and magnetic fraction.
7. Buyer limits for molybdenum, phosphorus, sulfur, arsenic and other impurities.
8. Waste rock tonnage and ore tonnage for the same years.
9. Water quality limits for scheelite flotation, and the treatment needed at each recycle share.
10. Differences between the built plant and the 2016 design.
11. A plant source for wolframite, before that variant gets any numbers.

**Next bounded deliverable:** a one-page sodium and water balance built from plant or pilot reagent doses. Start a process folder only when that balance closes and a person has chosen between the 0.69% design grade and the mine plan grade.

## Source register

All sources were accessed on 2026-12-28. Facts are restated in our own form. No text, tables or figures are reused. Page numbers are the printed ones.

| # | Source | Read | Reuse |
| --- | --- | --- | --- |
| 1 | [Wheeler, Technical Report on the Sangdong Project, for Almonty Industries (July 2016)](https://almonty.com/wp-content/uploads/2024/05/Sangdong_43-101_Tech_Rep_July16_final-1.pdf) | pp. 18, 88–91, 173–190, 198, 204–206, 214, 240–243 | Company copyright, facts only |
| 2 | [USGS, Mineral Commodity Summaries 2026](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026.pdf#page=204), Tungsten, pp. 200–201 | Both pages | US government public domain |
| 3 | [Almonty Industries, third quarter 2026 results release](https://www.sec.gov/Archives/edgar/data/0001670061/000149315226051508/ex99-1.htm), operational highlights | Highlights | Company copyright, facts only |
| 4 | [Almonty Industries, Management's Discussion and Analysis to 30 September 2026](https://www.sec.gov/Archives/edgar/data/0001670061/000149315226051508/ex99-3.htm), Sangdong section | In part | Company copyright, facts only |
| 5 | [Foucaud et al., Frontiers in Chemistry 8, 230 (2020)](https://doi.org/10.3389/fchem.2020.00230), section on the Petrov process | That section | CC BY. Some of its figures belong to third parties and are not used. |
| 6 | [MSP-REFRAM, D2.2 State of the art on the recovery of refractory metals from primary resources](https://prometia.eu/wp-content/uploads/2020/12/MSP-REFRAM-D2.2-State-of-the-art-on-the-recovery-of-refractory-metals-from-primary-resources.pdf), pp. 19–22 | Those pages. The mine reports it cites were not read. | Reuse terms not checked, facts only |
| 7 | [US 4,366,050, Scheelite flotation](https://patents.google.com/patent/US4366050A/en), cols. 2–4 | Those columns | Public patent disclosure, facts only |
| 8 | [Kim et al., Minerals 10, 971 (2020)](https://doi.org/10.3390/min10110971), §§2.2, 3.3, 3.4, Tables 1 and 2 | Those sections | CC BY 4.0 |
| 9 | [Leal-Ayala et al., author manuscript on global tungsten flows](https://nora.nerc.ac.uk/id/eprint/512341/1/-Mapping%20the%20Global%20Flow%20of%20Tungsten%20%20vRCR%20FINAL28May.pdf), p. 13 | That passage | Reuse terms not checked, facts only |
| 10 | [30 CFR 60.10](https://www.law.cornell.edu/cfr/text/30/60.10) | Full section | US government public domain |
| 11 | [MSHA, Federal Register 91, 17143 (6 April 2026)](https://www.govinfo.gov/content/pkg/FR-2026-04-06/html/2026-06584.htm) | Full | US government public domain |

**Leads not used.** The [EPA tungsten profile](https://archive.epa.gov/epawaste/nonhaz/industrial/special/web/pdf/id4-tun.pdf) was read but covers conversion plants, with no concentrator balance. An inventory by [Furberg et al. (2019)](https://doi.org/10.1016/j.jclepro.2018.10.272) (CC BY-NC-ND) models concentrate from older handbooks, so none of its amounts are taken. The Almeida et al. (2021) study in Sustainability 13, 3915, which covers Panasqueira, could not be downloaded and remains to be checked for wolframite. [Ullmann's, Tungsten](https://doi.org/10.1002/14356007.a27_229.pub2) is a discovery pointer only and was not read for this brief.
