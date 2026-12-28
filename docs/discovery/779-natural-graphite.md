# Natural graphite: flake ore to flotation concentrate

Discovery brief for [#779](https://github.com/ChemE-as-Code/process-library/issues/779), tracker
[#174](https://github.com/ChemE-as-Code/process-library/issues/174). No process ID is reserved. Maturity and
review status are not assessed.

**Recommendation.** Model one flake-ore concentrator: ore at 5.1% carbon in, dry concentrate at 92.5% carbon
out, by crushing, grinding, flotation with regrinding, filtration and drying. The US Bureau of Mines published
grades, recovery, reagents, power and water for one working mill of this type [1]. The data are from
1944–45, so they fix the structure and the balance, not modern performance.

Numbers marked [n] come from the [source register](#source-register). **ASSUMED** marks our own choices,
*calculated* marks our arithmetic, **OPEN** marks what is missing.

## Boundary

| Item | Choice | Basis |
|---|---|---|
| Ore type | Crystalline **flake** graphite, disseminated in schist with quartz, hornblende, some pyrite and mica | [1], p. 2 |
| Head grade | 5.10% C | Mill result, February 1945 [1], p. 6 |
| Product | Dry concentrate, 92.5% C overall | Same |
| Size split | 63% flake above 80 mesh (0.0070 in, 178 µm) at 93.9% C; 37% fines | Screen analysis [1], p. 4; grade p. 6. Link between the two **ASSUMED**, see below |
| Start | Broken ore at the primary crusher | Mining, blasting and haulage are outside |
| End | Bagged concentrate at the mill gate | Transport to the customer is outside |
| Tailings | Inside as far as the pond, with water return | Pond construction, closure and long-term seepage are outside, but listed below |
| Functional unit | 1,000 kg of dry concentrate solids at 92.5% C | |

**"Carbon" is treated as graphitic carbon (ASSUMED).** The source reports only "percent carbon". A model needs
a graphitic-carbon assay that excludes carbonate and organic carbon.

**Different boundaries, not covered here.** None of the numbers in this brief may be reused for them:

- **Further purification** of concentrate, by acid, alkali or heat, to more than 99.9% C.
- **Micronising, spheronising and coating** for battery anodes.
- **Synthetic graphite**, made from coke and pitch in a graphitising furnace.
- **Amorphous and vein (lump) graphite.** Vein graphite is mostly sorted by hand and sized [2], Table 2.

## Industrial evidence

- World mine production was about 1.55 Mt in 2024 and an estimated 1.8 Mt in 2025. China supplied an estimated 82%
  in 2025, mostly flake. The United States mined none [3].
- In 1987 the Bureau of Mines compared 16 producing flake mills in market economies. They averaged 55,400 t/a of ore
  each [2], Table 19. Ore grades ran from 3.5 to 26.6% C [2], Table 21. The reference ore is near the lean end.
- The reference mill made about 200 short tons of concentrate a month from 4,000 short tons of ore [1], p. 5. It is a
  small plant. A capacity for the library case is **OPEN**.

## Flowsheet

Read from [1], pp. 3–5 and Figure 1, in our own words.

1. **Crush.** Jaw crusher, screen at 3/4 in, cone crusher on the oversize.
2. **Grind.** Rod mill in closed circuit with a rake classifier.
3. **Rougher flotation.** The rougher tailings leave for the pond.
4. **Regrind.** Light ball milling of the rougher concentrate, again with a classifier.
5. **Clean.** One to three further flotation stages. Middlings return to the rougher.
6. **Shaking tables.** They remove most of the pyrite and free gangue. This small, sulfide-rich reject
   also goes to the pond.
7. **Wet screen at 80 mesh**, then thicken flake and fines separately.
8. **Filter, dry, bag.** Pan dryers fired with fuel oil. Thickener overflow returns to the mill.

**Why grind in stages.** Hard gangue cuts the flakes during grinding, and large flake sells at a premium. So the quartz
is removed early and only the concentrate is ground again [4], pp. 82–83.

**How many stages.** The number depends on ore and grade. In 1987 most mills needed at least three main flotation stages to reach
80–85% C, while two were enough in Madagascar. One German mill reached 96% C in five [2], p. 28 and Table 21. A laboratory
study on a fine-flake ore used five regrinds and six cleanings [5], section 3.5.

## Mass balance

With carbon fractions *f* (ore), *c* (concentrate) and *t* (tailings), and only two solid products:

- ore per tonne of concentrate = (c − t) / (f − t) = (0.9250 − 0.0040) / (0.0510 − 0.0040) = **19.596 t**
- carbon recovery = c / (f × 19.596) = 0.925 / 0.99938 = **92.6%**

The mill reports a ratio of 19.6 and a recovery of 92.5% [1], p. 6. This agreement shows that the grades are
consistent. It is not independent proof, because mills usually calculate both from the same assays.

| Dry solids, kg per functional unit (*calculated*) | Ore in | Concentrate out | Tailings out |
|---|---:|---:|---:|
| Graphitic carbon | 999.4 | 925.0 | 74.4 |
| Gangue | 18,596.4 | 75.0 | 18,521.4 |
| **Total** | **19,595.7** | **1,000.0** | **18,595.7** |

Both rows close: 925.0 + 74.4 = 999.4 and 75.0 + 18,521.4 = 18,596.4. The tailings line includes the table reject,
whose separate mass and sulfur content are **OPEN**.

**Size split.** The fines grade follows from the carbon balance: (92.5 − 0.63 × 93.9) / 0.37 = 90.1% C. This lies
in the 75–95% range given for that product [1], p. 5.

| Product (*calculated*) | Dry mass, kg | Grade | Carbon, kg |
|---|---:|---:|---:|
| Flake, above 80 mesh | 630 | 93.9% | 591.6 |
| Fines, below 80 mesh | 370 | 90.1% | 333.4 |
| **Concentrate** | **1,000** | **92.5%** | **925.0** |

The source calls the screened sample "material from the screens" and gives no date. Applying it to the whole
February 1945 concentrate is **ASSUMED**. It could describe the flake fraction only, so the split is weaker than the
grades.

### Water and whole-plant balance

The site used 175 US gal/min, of which 100 came back from the thickeners [1], p. 6. At 10.3 short tons of ore per hour
(9.34 t/h) this gives, per functional unit (*calculated*):

- total use 83.4 t, thickener return 47.6 t, and **35.7 t** from the creek, the lake and the tailings pond.
- The pond's share varied and is not stated, so the fresh-water figure is **OPEN**.

**ASSUMED:** the ore is dry, the filter cake holds 20% moisture, and the product holds 0.5% (both wet basis). The cake then
carries 250.0 kg of water, of which 5.0 kg stays in the product and 245.0 kg evaporates.

| Stream, kg per functional unit | Dry solids | Water | Reagents | Total |
|---|---:|---:|---:|---:|
| In: ore | 19,595.7 | 0 | 0 | 19,595.7 |
| In: water, fresh and from the pond | 0 | 35,723.5 | 0 | 35,723.5 |
| In: reagents | 0 | 0 | 4.1 | 4.1 |
| **Total in** | **19,595.7** | **35,723.5** | **4.1** | **55,323.3** |
| Out: concentrate | 1,000.0 | 5.0 | 0 | 1,005.0 |
| Out: tailings slurry | 18,595.7 | 35,473.5 | 4.1 | 54,073.3 |
| Out: dryer vapour | 0 | 245.0 | 0 | 245.0 |
| **Total out** | **19,595.7** | **35,723.5** | **4.1** | **55,323.3** |

Tailings water is the difference, so the water column closes by construction. The slurry comes to 34% solids. All reagents are
**ASSUMED** to leave with it, and their carbon is not counted in the graphite balance.

### Reagents

| Role | Reagent | kg per t ore | kg per functional unit |
|---|---|---:|---:|
| Frother | Pine oil | 0.05 | 0.98 |
| Gangue depressant and dispersant | Sodium silicate | 0.15 | 2.94 |
| Depressant before the last cleaning | Proprietary, composition not given | 0.01 | 0.20 |
| Collector | Kerosene | Occasional trace | 0 taken |

Doses are from [1], p. 4 (0.1, 0.3 and 0.02 lb per ton), converted with the short ton (**ASSUMED**, usual US practice).
The role given to sodium silicate is our reading.

**The collector dose is the main uncertainty.** EPA also states that graphite floats without a collector [4], p. 83.
The laboratory study chose 650 g/t of kerosene and 80 g/t of terpenic oil on ore with about 26% C ground very fine [5], section 3.1.
Its ore ratio was 3.9 (100 / 25.71 [5], Table 8), so that is about 2.5 kg of kerosene per tonne of concentrate for a single
rougher dose. Take zero as the reference and test this value.

### Sensitivity to grade and recovery

Ore need = c / (R × f), at f = 5.10% C (*calculated*; cases 2 to 4 are **ASSUMED**):

| Case | Concentrate | Recovery | Ore, t per t |
|---|---:|---:|---:|
| 1. Reference | 92.5% | 92.6% | 19.6 |
| 2. Higher grade, same recovery | 95% | 92.5% | 20.1 |
| 3. Higher grade, lower recovery | 95% | 88% | 21.2 |
| 4. Reference grade, lower recovery | 92.5% | 88% | 20.6 |

Head grade matters far more. The laboratory ore needs only 3.9 t per tonne. The same mill's yearly ratios were
18.4 in 1943 (49,066 / 2,660) and 17.4 in 1944 (21,376 / 1,231) [1], p. 2, but the grades for those years are not given.

## Utilities

### Electricity

The source gives two figures: 26 kWh per short ton of ore, and about 110,000 kWh for 4,000 tons, which is 27.5 [1], p. 5.
That is 28.7–30.3 kWh per tonne of ore, or **562–594 kWh per functional unit** (*calculated*). It covers the whole site,
including the quarry's electric load, pumping and lighting.

The site total is sourced; the split is not. **ASSUMED:** 562 kWh divided by the motor ratings listed in [1], p. 7:

| Section | Rated hp | Share | kWh per functional unit |
|---|---:|---:|---:|
| Crushing, screening, conveying | 162 | 28% | 159 |
| Rod mill, feeder, classifiers | 107.5 | 19% | 106 |
| Flotation cells, slurry pumps, tables | 138 | 24% | 136 |
| Wet screen, thickeners, filter, dryer, bagging | 66 | 12% | 65 |
| Quarry, compressed air, water supply, workshop | 98 | 17% | 96 |
| **Site** | **571.5** | **100%** | **562** |

Without the last line the mill takes about 465 kWh. Two limits apply: the crushers ran one shift while the mill ran two,
and the list has no entry for the regrind mill. A current plant with finer regrinding needs its own figure (**OPEN**).

### Dryer heat

- **Minimum.** 245 kg × (4.18 kJ/(kg K) × 80 K + 2,260 kJ/kg) = 0.64 GJ, plus 1,000 kg × 0.8 kJ/(kg K) × 80 K = 0.06 GJ for
  the solids: **0.70 GJ** per functional unit. Properties, the 20 °C start and the 100 °C end are **ASSUMED**.
- **Reference.** At 60% dryer efficiency (**ASSUMED**): **1.17 GJ** of fuel.
- **Historical check.** Fuel oil cost $2.76 per ton of concentrate at $0.06 per gallon [1], pp. 8–9. That is 46 gal per short ton,
  or 192 L/t. At 38 MJ/L (**ASSUMED**) this is **7.3 GJ/t**, about ten times the minimum. Either the pan dryers were very
  inefficient or the cake was much wetter than 20%. The cost pages also imply about 24 t of ore per tonne of concentrate
  (2.76 / 0.115), not 19.6, so they cover another period.

Cake moisture is therefore the first value to measure. Steam is not used, and cooling is not described.

## Tailings, water and emissions

Tailings are 18.6 t per tonne of product, about 95% of the ore. They are the main environmental topic.

- **Acid drainage.** The ore contains pyrite, and the tables concentrate it. EPA reports low-pH seepage of 19,000 L per tonne of product from
  the tailings pond of the only US producer of the 1970s, also near Burnet, Texas [4], pp. 82 and 223. Lime treatment
  precipitated the iron [4], p. 406.
- **Consequence for the model.** Keep the sulfide-rich reject as its own outlet and carry sulfur as a component. The EU
  reference document covers separate handling of potentially acid-generating waste [6], section 4.2.2.2.2. Neutralising
  capacity and lime demand are **OPEN**.
- **A second water and tailings point.** The same EPA page gives, per tonne of product, 159,000 L of water intake, 107,000 L of process discharge and
  36,000 kg of tailings. All are well above the reference case. If grade and recovery were as in 1945, that tailings mass would mean ore near
  2.7% C (*calculated*: 0.925 / (0.925 × 37)). Do not mix the two data sets.
- **US discharge limits** for graphite mining and processing: 30-day averages of 10 mg/L suspended solids and 1 mg/L total iron, daily maxima of
  20 and 2 mg/L, pH 6.0 to 9.0 [7].
- **Metals.** A review of graphite tailings in concrete reports heavy metals and advises testing before reuse [8], section 3.3. No
  credit for reuse is taken.
- **Air.** Crushing dust, dryer exhaust and bagging dust need estimates (**OPEN**). Combustion CO₂ follows from the dryer fuel. The process has no reaction, so
  it has no process CO₂.

### Workplace dust limits

Hazards are **not assessed**, and no site is selected. The points below are US reference values, not design limits.

- **Which agency.** A US concentrator of this kind would probably fall under the Mine Safety and Health Administration (MSHA), not the
  Occupational Safety and Health Administration (OSHA). The Mine Act counts facilities used in milling minerals, and tailings ponds, as part of a
  mine [10]. The agreement between the two agencies names graphite among the minerals under MSHA authority. It lists crushing,
  grinding, sizing, concentrating and drying as milling [11]. It also leaves room for case-by-case decisions, so jurisdiction over a real site must
  be confirmed.
- **MSHA rules for surface mines.** 30 CFR 56.5001 limits airborne contaminants to the threshold limit values of the ACGIH 1973 list [12].
  That list was not read, so the values for natural graphite and quartz dust are **OPEN**.
- **MSHA silica rule.** 30 CFR part 60 sets 50 µg/m³ for respirable crystalline silica over a full shift, as an 8-hour average. Its text gives 8 April 2026
  as the compliance date for metal and nonmetal mines [13], but a court has stayed the compliance dates. Until the stay ends, MSHA goes on
  enforcing 56.5001 [14]. A proposed rule of 12 November 2026 reports the stay as still in place and keeps the 50 µg/m³ limit [15]. Check the status before use.
- **OSHA values, for reference only.** 15 million particles per cubic foot for natural graphite dust and 50 µg/m³ for respirable crystalline silica [9].
  They would matter only where OSHA has jurisdiction.
- **Relevance.** The ore contains quartz [1], p. 2, so silica exposure needs an assessment. Dust ignition and reagent fire hazards are **OPEN**.

## Library interfaces

No process in the library makes natural graphite today.

| Entry | Relation |
|---|---|
| [Open LCI activity `graphite-natural-flake-mined-floated`](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/inorganics-gases-fertilisers.yaml) | Existing screening estimate: **ASSUMED** 12 kg of ore and 0.6 kWh per kg, from a 10% C ore. A process would replace it. Its electricity is close to our 0.56–0.59 kWh/kg, but for 12 instead of 19.6 kg of ore. Per tonne of ore it is 50 against 29–30 kWh. The file is not changed here. |
| [`quartz-sand-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/quartz-sand-1) | Precedent for wet mineral processing, dewatering and drying with assumed splits. No shared stream. |
| [Iron-ore beneficiation, #1615](1615-iron-ore-beneficiation.md) | Shares crushing, grinding, thickening, filtration and tailings blocks. Build them once. |
| [`activated-carbon-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/activated-carbon-1), [`carbon-black-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/carbon-black-1) | Neighbouring carbon products, made by thermal conversion. Not substitutes in the model, and no shared step. |
| [`power-generation-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/power-generation-1) | Possible electricity source. The library's default is the site's grid mix, and this process states that it is not the default producer. |

**Registry.** `chemicals/chemicals.yaml` has no natural graphite. A process would need a mixture entry, for example
`natural-graphite` (proposed name, not reserved), with carbon grade and flake size stated on the stream. It must stay separate from
`carbon-electrode` and from any synthetic graphite. The flake ore and pine oil also have no entry. Kerosene, silicon dioxide, methyl isobutyl
carbinol (a modern frother) and sodium silicate solution exist.

## Open points

1. **A modern operating plant** with matched head, concentrate and tailings grades. The issue names Balama and Matawinie. Their
   operator documents were not read for this brief, and no value from them is used.
2. **Target grade.** The issue comment suggests about 95% C. The reference stays at 92.5% because it has a matched plant balance. A person should confirm this.
3. **Graphitic-carbon assay** and the carbonate content of the ore.
4. **Flake split** of the whole concentrate in current mesh classes.
5. **Modern power**, by section, with regrinding included.
6. **Cake moisture and dryer fuel.**
7. **Fresh water** against pond return.
8. **Sulfur balance**, acid potential and lime demand.
9. **Collector, frother and depressant doses** on a lean flake ore.
10. **Capacity, operating hours and site.** Not selected. The site also decides which workplace authority and limits apply.

**Next step:** a block flow diagram with four components (graphite, quartz and silicates, pyrite, water) and the split of the
rougher, cleaner and table stages. Then replace the open LCI estimate.

## Source register

| # | Source | Used for | Licence and limits |
|---|---|---|---|
| 1 | A. B. Needham (1946), [Mining and Milling Operations of the Southwestern Graphite Co., Burnet County, Tex.](https://archive.org/details/pub_usgov-bmines-information-circular_7339), US Bureau of Mines Information Circular 7339, pp. 2–9 | Flowsheet, grades, recovery, reagents, power, water, fuel cost | US Government work, public domain. Read on the page scans. One plant, 1943–45. Its table of connected power does not list the regrind mill. |
| 2 | US Bureau of Mines (1987), [Flake and High-Crystalline Graphite Availability, Market Economy Countries](https://archive.org/details/flakehighcrystal00fogg), Information Circular 9122, Tables 2, 19 and 21 (the last two on pp. 27–28) | Mill sizes, ore grades, flotation stages | US Government work, public domain. Read in the machine-made text; the tables were not checked on the scan. |
| 3 | US Geological Survey (2026), [Mineral Commodity Summaries 2026, Graphite (Natural)](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-graphite.pdf), 2 pages | Production, shares | US Government work, public domain. 2025 values are estimates. |
| 4 | US EPA (1979), [Development Document, Mineral Mining and Processing Industry](https://19january2021snapshot.epa.gov/sites/static/files/2015-09/documents/mineral-mining_dd_1979.pdf), pp. 82–83, 223–224, 406 | Grinding logic, water, tailings, seepage | US Government work, public domain. One plant. Head grade not given. |
| 5 | W. Peng et al. (2017), [Increasing the Fine Flaky Graphite Recovery in Flotation](https://doi.org/10.3390/min7110208), Minerals 7, 208, sections 3.1 and 3.5, Table 8 | Laboratory reagent doses, stages, yield | CC BY 4.0. Bench tests on one ore. |
| 6 | European Commission JRC (2018), [Reference Document for the Management of Waste from Extractive Industries](https://ec.europa.eu/environment/pdf/waste/mining/MWEI%20BREF.pdf), EUR 28963 EN, section 4.2.2.2.2, p. 324 | Handling of acid-generating waste | Reuse with acknowledgement under Commission Decision 2011/833/EU. It does not discuss graphite mining, and no number is taken. |
| 7 | [40 CFR Part 436, Subpart AL](https://www.ecfr.gov/current/title-40/part-436/subpart-AL), § 436.382 | Discharge limits | US Government work, public domain. Text of 1 June 2026. |
| 8 | [Application of Graphite Tailings in Concrete Manufacturing: A Review](https://doi.org/10.3390/ma19030641) (2026), Materials 19, 641, section 3.3 | Metals in tailings | CC BY 4.0. Qualitative use only. |
| 9 | [29 CFR 1910.1000](https://www.ecfr.gov/current/title-29/section-1910.1000), Table Z-3, and [29 CFR 1910.1053](https://www.ecfr.gov/current/title-29/section-1910.1053), paragraph (c) | OSHA reference values | US Government work, public domain. Text of 1 June 2026. Not claimed to apply to the mill. |
| 10 | [30 U.S.C. 802(h)(1)](https://www.govinfo.gov/content/pkg/USCODE-2023-title30/html/USCODE-2023-title30-chap22-sec802.htm), Federal Mine Safety and Health Act | Definition of a mine | US Government work, public domain. 2023 edition. |
| 11 | [MSHA and OSHA Interagency Agreement](https://www.msha.gov/msha-and-osha-memorandum) (1979), sections B.4 to B.8 and Appendix A | Agency jurisdiction | US Government work, public domain. |
| 12 | [30 CFR 56.5001](https://www.ecfr.gov/current/title-30/section-56.5001), paragraph (a) | MSHA exposure limits | US Government work, public domain. Text of 22 December 2026. The ACGIH list it refers to is copyrighted; no value is taken from it. |
| 13 | [30 CFR Part 60](https://www.ecfr.gov/current/title-30/part-60), §§ 60.1 and 60.10 | MSHA silica limit | US Government work, public domain. § 60.1 as of 22 December 2026, § 60.10 as of 1 June 2026. |
| 14 | MSHA (2026), [Delay of Effective Date of Conforming Amendments](https://www.federalregister.gov/documents/2026/04/06/2026-06584/lowering-miners-exposure-to-respirable-crystalline-silica-and-improving-respiratory-protection-delay), 91 FR 17143 | Status of the silica rule | US Government work, public domain. Status on 6 April 2026. |
| 15 | MSHA (2026), [Respirable Crystalline Silica and Respiratory Protection, proposed rule](https://www.federalregister.gov/documents/2026/11/12/2026-23048/respirable-crystalline-silica-and-respiratory-protection), 91 FR 73062 | Later status of the silica rule | US Government work, public domain. Read in part. A proposal, not in force. |

**Read and not used for numbers:** a CC BY life-cycle study of
[graphite processing in Québec](https://www.mdpi.com/2313-0105/12/2/68) (Batteries 12, 68, 2026). Its Tables 3 and 7 give electricity for the
concentrator in kW, not kWh, and per tonne of anode material, so the values cannot be converted to this basis.
