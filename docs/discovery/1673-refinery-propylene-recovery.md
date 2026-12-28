# Refinery propylene recovery

[Issue #1673](https://github.com/ChemE-as-Code/process-library/issues/1673) · P3 · Discovery brief under #306 and #174, not reviewed by a person. No process ID is reserved. Calculation maturity and review are not assessed.

**Recommendation.** Recover polymer-grade propylene (99.6 mol%) from the C3/C4 cut of a fluid catalytic cracking (FCC) unit in three columns: depropaniser, deethaniser and one low-pressure propylene/propane splitter with an open heat pump. Do not include selective hydrogenation in the first case. One patent gives feed, flows and recoveries that close for the three columns [1], and a second gives the heat-pump power for an FCC-type splitter [2].

## Boundary and basis

In: the liquid C3/C4 cut of the refinery gas plant, and hydrogen only if hydrogenation is added. Out: propylene, propane, C4 cut and light gas. Sulfur and arsenic polishing and drying are inside. The FCC unit, its gas plant, the steam-cracker C3 train and on-purpose routes (#624, #466, #1373) are outside.

| Item | Value | Status |
| --- | --- | --- |
| Feed rate | 25.0 t/h of C3/C4 cut, 200 kt/a | Calculated from the column flows in [1] |
| Capacity | 9.05 t/h of propylene product, 72 kt/a | Calculated from [1] |
| Operating time | 8000 h/a | ASSUMED, as in `fcc-1` |
| Feed composition | Feed 1 of [1], Table 1, in the balance below | Sourced, from a Chinese gas fractionation unit |
| Feed state | Pressurised liquid, already washed free of H₂S and mercaptans | ASSUMED. Temperature and pressure open |
| Propylene state | Liquid, 99.6 mol% | Purity from [1]. Delivery pressure and temperature open |
| Propane product | Liquid, 97.0 mol% | [1] |
| Geography | Refinery in the European Union | ASSUMED |

The capacity is plausible for Europe. A study of the Sines refinery in Portugal projects almost 82 kt/a of propylene from its FCC unit in one 2025 scenario [3, p. 5]. Sines had no splitter at the time of the study. The feed composition is not European, so it must be replaced when an EU assay is found.

The patent prints its simulation scale as 2.0 × 10⁴ t/a. Its own column flows give 508.5 kmol/h, or 25.0 t/h, which is 20 × 10⁴ t/a in 8000 h. This brief uses the flows and treats the printed scale as a misprint.

## Grades

| Grade | Propylene content found | Example use (our summary) |
| --- | --- | --- |
| Refinery | At least 50 wt% [4], about 70 % [3, p. 4], about 75 % at Sines [3, p. 4] | Alkylation feed, or feed to a splitter |
| Chemical | At least 93 % [3, p. 4], 95 wt% [4], 95 vol% as a target [5] | Cumene and other derivatives |
| **Polymer (reference)** | At least 99.5 % [3, p. 4] or 99.5 wt% [4], 99.7 wt% guaranteed [5] | Polypropylene |

The basis of the percentages in [3] is not stated. Purity alone does not define polymer grade. One producer's specification also caps propadiene at 10 ppm, methylacetylene at 40 ppm and carbonyl sulfide (COS) at 1 ppm [5]. Some polymerisation catalysts react to as little as 5 ppb of COS [6, p. 7]. The later entry must therefore state the catalyst its product is meant for.

Polymer grade is the reference because `propylene-pdh-1` makes the same 99.6 mol% product, so the two routes can be compared directly.

## Route

1. **Depropaniser.** C3 and lighter go overhead, the C4 cut leaves at the bottom.
2. **Deethaniser.** C2 and lighter leave as a vent that also carries propylene.
3. **Propylene/propane splitter.** Propylene overhead, propane at the bottom.
4. **Polishing.** Drying, then removal of COS, arsine and phosphine from the propylene [2]. COS can be hydrolysed to H₂S and then captured, or adsorbed [6, pp. 6, 8]. One refinery put its adsorbers on the splitter feed instead [7]. Their position is open.

The deethaniser vent causes 82 % of the propylene loss for the reference feed [1, Table 5]. The same patent proposes to leave the deethaniser out when the feed holds less than 0.004 mol of C2 and lighter per mol of propylene, and prefers below 0.0024 [1]. The reference feed has 0.0187, so it needs the column.

### Splitter arrangements

| Arrangement | Evidence | Energy per t of propylene | Judgement |
| --- | --- | --- | --- |
| Single high-pressure column, heated reboiler, water-cooled condenser | 185 actual trays, 1.91 MPa top, reflux ratio 17.0, bottom at 59 °C [1, Tables 2 and 4] | 5.23 GJ of reboiler heat | Simplest. Good where the refinery has spare hot water, since a published refinery case heats this column with it [8, Table 5] |
| **Single low-pressure column, open heat pump** | 170 theoretical stages, overhead at 1.22 MPa, 86 wt% propylene feed, 99.5 wt% product [2, Tables 1 and 2] | 133 kWh of compressor power | **Reference** |
| The same with two compression stages and an intermediate reboiler | Same case [2, Table 2] | 103 kWh | Later improvement |
| Two columns at different pressures | Heat-coupled pair, 92.3 % saving claimed from simulation [9]. Parallel pair in a propane dehydrogenation plant, heat-pump power down from 33 to 25.5 MW with outside steam on the high-pressure column [10] | Open | Not selected. The first is an abstract without its basis, the second makes two grades and does not treat refinery feed |

Arithmetic:

- Heated column: 11.32 Gcal/h × 4.184 = 47.4 GJ/h. Divided by 9.05 t/h this is 5.23 GJ/t.
- Heat pump: 29,100 hp × 0.7457 = 21,700 kW. Divided by 3923 t/day ÷ 24 = 163.5 t/h this is 133 kWh/t. Two-stage: 22,500 hp gives 103 kWh/t.
- The heat-pumped column still boils up 675 MMBtu/h, or 4.36 GJ/t. The overhead vapour supplies this heat.

The heat pump is preferred for three reasons. It replaces 5.23 GJ of heat with 0.48 GJ of electricity. It runs at lower pressure, where propylene and propane separate more easily. It also needs no spare refinery heat, which an EU case cannot assume. If a site does have free hot water above the column's bottom temperature, the heated column may be better.

The power figure comes from a splitter about 18 times larger than the reference, with a feed slightly richer in propylene (86 against 83 wt%). The patent does not say whether the power is at the shaft or the motor. We read it as shaft power (ASSUMED), so motor losses come on top. `propylene-pdh-1` calculates 209 kWh/t for its own, different feed and reflux.

The depropaniser and deethaniser need another 3.74 and 0.76 Gcal/h [1, Table 4], or 1.73 and 0.35 GJ/t. Their heat source is open.

### When methylacetylene and propadiene need hydrogenation

The FCC-based recovery patent [11] reserves this step for propylene drawn off below about 97 vol%, where these two compounds may contaminate the overhead. We infer that a sharper splitter sends them mostly to the propane. The rule for this brief is:

- **Polymer grade from a sharp splitter:** no hydrogenation, hydrogen use zero (ASSUMED for the reference).
- **Chemical grade, or a feed that breaks the diene limits after splitting:** add a hydrogen-metered fixed bed over palladium. The main reaction is C₃H₄ + H₂ → C₃H₆, which needs 0.050 kg of hydrogen per kg of C₃H₄. Over-hydrogenation to propane and oligomers are the side reactions.

No measured methylacetylene or propadiene content of an FCC C3 cut was found. One trade article says raw C3/C4 streams from steam crackers and FCC units usually contain low weight percentages of these acetylenic compounds, without separating the two sources [13]. That would weaken the zero-hydrogen assumption, so it must be checked against a real cut. Steam-cracker C3 cuts hold 3–8 wt% [12] and are not a guide to it.

## Component balance

Basis: 1 t of propylene product, in kg. C4+ lumps butanes, butenes and 0.37 mol% C5+.

| Component | Feed | Propylene product | Propane | C4 cut | Light gas | Sum out |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| C2 and lighter (as ethane) | 13.9 | 0 | 0 | 0 | 13.9 | 13.9 |
| Propylene | 1037.2 | 995.8 | 0.8 | 6.4 | 34.1 | 1037.1 |
| Propane | 211.0 | 4.2 | 198.9 | 4.8 | 3.1 | 211.0 |
| C4+ | 1499.9 | 0 | 6.8 | 1493.2 | 0 | 1500.0 |
| Hydrogen | 0 | 0 | 0 | 0 | 0 | 0 |
| **Total** | **2762.0** | **1000.0** | **206.5** | **1504.4** | **51.1** | **2762.0** |

The totals agree, and the propylene row differs by 0.1 kg (0.01 %) from rounding. Propylene recovery is 995.8 ÷ 1037.2 = 96.0 %.

How it was calculated, per 100 mol of feed:

1. Feed 1 holds 43.88 mol propylene, 8.52 propane, 0.82 C2 and lighter, and 46.78 C4+ [1, Table 1].
2. Propylene recovery of 96.01 % [1, Table 4] gives 42.13 mol. At 99.6 mol% purity the product also carries 0.17 mol of impurity, taken as propane.
3. The lost propylene, 1.75 mol, is split 82.46 % to light gas, 15.55 % to the C4 cut and 1.99 % to propane [1, Table 5].
4. Propane recovery of 94.26 % [1, Table 4] gives 8.03 mol in the propane product. The rest that is not in the propylene goes 0.13 mol to light gas and 0.19 mol to the C4 cut, in the ratio of [1, Table 6]. Its first column is labelled splitter bottoms. We read it as depropaniser bottoms.
5. The depropaniser overhead (269.3 of 508.5 kmol/h) carries 0.4 mol% C4 [1], or 0.21 mol, taken at the average C4 mix. It ends in the propane.
6. All C2 is sent to the light gas (ASSUMED). The patent allows up to 0.01 mol% in the deethaniser bottoms.

As a check, the four outlet flows recalculated this way are 215.1, 42.1, 239.2 and 12.1 kmol/h. The patent's column results are 215.1, 42.1, 239.2 and 12.2 kmol/h. Sulfur, arsenic, water and sorbents are not in the balance.

The light gas is 60 mol% propylene. Returning it to the FCC gas plant could raise recovery, but it would load that plant's compressor. The balance exports it.

## Overlap with the library

- **[`fcc-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/fcc-1)** (#646) stops at the C3/C4 cut, 145.9 kg per t of feed with 22.9 wt% propylene. Its C3 part alone is 33.45 ÷ (33.45 + 14.35) = 70 wt% propylene, which is about refinery grade. At its 2.0 Mt/a of feed and the recovery above, it would supply about 64 kt/a of polymer-grade product (2000 × 33.45 × 0.9601 ÷ 0.9958 ÷ 1000). Its cut contains no C2, sulfur or dienes, so it cannot test the deethaniser or the polishing.
- **[`ethylene-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/ethylene-1)** (#176) and `ethylene-naphtha-1` have a hydrogenation reactor for these dienes and a C3 splitter, inside a steam cracker. The unit operations can be reused. The hydrogenation selectivities in `ethylene-1` are placeholders.
- **[`propylene-pdh-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/propylene-pdh-1)** (#624) has a deethaniser and a heat-pumped splitter with a stage-by-stage script. This is the best template. It also lacks a library producer for its propane feed, which the propane product here could partly supply.
- **[`coverage.yaml`](https://github.com/ChemE-as-Code/process-library/blob/main/coverage.yaml)** already lists FCC propylene as variant `fcc` of the entry `propylene-pdh`. A later process would cover that variant and needs no new entry.

### The market gap

[`markets/propylene.yaml`](https://github.com/ChemE-as-Code/process-library/blob/main/markets/propylene.yaml) carries refinery propylene as a gap: 17.6 % of China's capacity in 2024 and about 60 % of US production in 2020. In Europe, refineries and propane dehydrogenation share an unsplit 33 %. This brief does not edit the market. To close the gap, a later entry would need to:

1. Export propylene in kg at a stated grade that the market accepts.
2. Take its feed from the C3/C4 cut of `fcc-1` and carry that burden, with allocation between propylene, propane, C4 cut and light gas.
3. Settle whether one polymer-grade plant can stand for the US share, which includes refinery-grade propylene used inside refineries.
4. Find a source that splits the European share.

## Hazards

These points are our engineering judgement, for a later hazard study.

- Large inventories of liquefied propylene, propane and C4. A leak can form a flammable vapour cloud and, on fast depressurisation, chill steel towards brittle failure.
- The heat-pump compressor moves many times the product flow. Seal failure, surge and loss of the trim condenser are the main cases. Loss of cooling is a credible relief scenario. The governing relief case remains to be determined for each column.
- H₂S, COS and arsine are toxic. Hydrolysis turns COS into H₂S. Spent arsenic-bearing sorbent needs safe unloading and hazardous-waste handling.
- Methylacetylene and propadiene can decompose when concentrated. Watch their level in the splitter bottoms. If a hydrogenation bed is added, excess hydrogen can cause a temperature runaway.

## Weakest numbers

1. **Heat-pump power, 133 kWh/t.** From one patent example at a much larger scale and a different feed. It has not been recalculated for this feed.
2. **Zero hydrogenation.** It rests on an inference from [11], no measured diene content was found, and [13] points the other way.
3. **Feed composition.** One Chinese feed. Four feeds in the same table give 35–44 mol% propylene and recoveries from 90 to 96 %.
4. **Recovery, 96 %.** Simulated for very strict product limits, not measured. The patent calls about 95 % the best in Chinese units.
5. **Misprints in [1].** The scale and one table heading are read against the text, as stated above.

## Open questions

- An EU refinery C3/C4 analysis with C2, dienes, COS, arsine and water, plus its temperature and pressure.
- Contaminants after washing. One operator reports 5–100 ppm COS in the liquefied gas before treatment [6, p. 6].
- Coker and visbreaker gas. They were not quantified. Coker propylene can carry the same catalyst poisons [7], so a mixed feed is a later variant.
- Destination and value of the light gas, and heat source of the first two columns.
- Electricity for pumps, cooling water, sorbent life and regeneration, and fugitive emissions.

## Simulation basis to collect

| Topic | Start from | Still needed |
| --- | --- | --- |
| Components | C₂H₄, C₂H₆, C₃H₆, C₃H₈, C₄H₈ isomers, C₄H₁₀ isomers, C₅H₁₂, C₃H₄ isomers, COS, H₂S, AsH₃, H₂O, H₂ | Trace levels in the feed |
| Property method | Peng–Robinson with the propylene/propane interaction parameter 0.0078 used in `propylene-pdh-1`. The patent used Soave–Redlich–Kwong [1] | Check against measured vapour–liquid data near pure propylene, where the volatility sets the stage count |
| Columns | Pressures, trays, reflux and duties in [1, Tables 2 and 4] | Tray efficiency, feed stages, pressure drop |
| Heat pump | Column and compressor conditions in [2] | Compressor and motor efficiency, temperature approach |
| Hydrogenation, if used | Stoichiometry above | Open kinetics, selectivity, catalyst life |
| Polishing | Contaminant limits in [5] and [6] | Sorbent capacity, bed life, regeneration, disposal |
| Benchmark | Splitter case in [2, Tables 1 and 2]: 4584 t/day feed, 86.0 wt% propylene, 3923 t/day at 99.5 wt%, 170 stages, feed on stage 120, 675 MMBtu/h, 29,100 hp | An independent plant or simulation case for this feed |

## Next deliverable

**One block flow diagram with a stream table**, for the three columns, heat pump and polishing, fed by the C3/C4 cut of `fcc-1` at 2.0 Mt/a of FCC feed. It should reproduce the benchmark splitter in [2] before its power is used for this feed. A person must accept this brief first. A flowsheet, an inventory and 3D work are not included.

## Sources

All were opened on 28 December 2026. Facts are restated in our own words and tables. No text, table or figure is copied, and no right to practise a patent is implied.

1. [CN 103012033 A](https://patents.google.com/patent/CN103012033A/zh), separating propylene and propane from refinery liquefied gas. Description and Tables 1–7 and 9 read in Chinese, including the scanned pages with Tables 2, 4, 5 and 6. Free to read. Facts only.
2. [US 7,981,256 B2](https://patents.google.com/patent/US7981256B2/en), splitter with multi-stage heat-pump compressor. Description and Tables 1 and 2 read. Free to read. Facts only.
3. M. Menezes, [extended abstract of a master's thesis on the Sines FCC unit](https://fenix.tecnico.ulisboa.pt/downloadFile/563345090419459/Extended_Abstract_Margarida_Menezes_MEGI81322.pdf), Instituto Superior Técnico, Lisbon. Pages 2–6 read in part. Free to read, no open licence seen. Facts only.
4. Bharat Petroleum, propylene data sheets for [refinery and polymer grade](https://bharatpetroleum.in/images/files/Propylene.pdf) and [refinery and chemical grade](https://bharatpetroleum.in/images/files/Propylene%20C3.pdf). Both single pages read. Free to read, no open licence seen. Facts only.
5. Indian Oil, [propylene specifications](https://iocl.com/Contents/Upload/PropyleneSpecifications.pdf). Single page read. Free to read, no open licence seen. Facts only.
6. American Fuel & Petrochemical Manufacturers, [Question 75 on carbonyl sulfide in propylene](https://www.afpm.org/print/pdf/node/42449). Operator and supplier answers, read in part. Free to read, no open licence seen. Facts only.
7. J.-C. Detrait and J. F. Grootjans, [Adsorbent key to polypropylene catalyst activity](https://www.ogj.com/home/article/17211143/adsorbent-key-to-polypropylene-catalyst-activity), Oil & Gas Journal, 10 October 1994. Web text read in part, tables and figures not seen. The authors developed the sorbent. Copyright of the publisher. Facts only.
8. D. Zhao et al., [Simulation and optimization of gas fractionation process in refinery](https://journal.lnpu.edu.cn/syhg/CN/10.12422/j.issn.1006-396X.2025.04.003), Journal of Petrochemical Universities 38(4), 18–24, 2025. Abstract and Tables 1–5 read on the article page, full text not read. No open licence seen. Facts only.
9. [Differential-pressure thermally coupled distillation](https://hgjz.cip.com.cn/CN/Y2008/V27/I7/1125), Chemical Industry and Engineering Progress 27(7), 1125, 2008. Abstract only. Used for the claim, not for design.
10. [US 10,450,241 B2](https://patents.google.com/patent/US10450241B2/en), propane dehydrogenation with parallel splitters. Description and power comparison read. Free to read. Facts only.
11. [US 8,563,793 B2](https://patents.google.com/patent/US8563793B2/en), propylene recovery combined with dehydrogenation. Passages on the recovery unit, treating and hydrogenation read. Free to read. Facts only.
12. [US 10,710,055 B2](https://patents.google.com/patent/US10710055B2/en), selective hydrogenation catalyst for C3 cuts. Feed composition and example conditions read. Free to read. Facts only.
13. [Flexible downscaling of MAPD removal from C3/C4 olefin streams](https://www.digitalrefining.com/article/1003089/flexible-downscaling-of-mapd-removal-from-c3-c4-olefin-streams), Digital Refining. Introduction read, laboratory results skimmed. Copyright of the publisher. Facts only.

Route pointer only: [Propene, Ullmann's Encyclopedia of Industrial Chemistry](https://doi.org/10.1002/14356007.a22_211.pub3), pub3, Sections 3.1, 3.2 and 4, read status as reported in #1673. It was not opened for this brief and supplies no value. The EU refining reference document (REF BREF, 2015) was searched and gives no propylene splitter data.
