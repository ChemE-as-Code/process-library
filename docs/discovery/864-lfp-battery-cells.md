# Batteries: prismatic lithium iron phosphate cells

**Unreviewed discovery brief for [#864](https://github.com/ChemE-as-Code/process-library/issues/864) (Batteries, P3) under tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** Candidate ID: **not committed**. Calculation maturity and review are **not assessed**.

**Reference case proposed: a prismatic hard-case lithium-ion cell with a lithium iron phosphate (LFP) cathode and a graphite anode, 36.4 Ah and 117 Wh, made from bought-in materials.** The gate product is a formed, aged and tested cell. Modules and packs are outside.

Numbers in brackets point to the [source register](#source-register). **ASSUMED** marks our own choices, *calculated* marks our own arithmetic, and **OPEN** marks missing data.

What the evidence supports:

- **Material balance: usable for screening.** One open study gives the cell design, electrode recipes and a scrap rate for every step of a 10 GWh/a plant [1]. The cell mass rebuilt from its inputs is within 1% of the mass it reports.
- **Energy: two models, no meter readings.** Published totals for LFP are 37.5 kWh per kWh of cell [2] and about 18 kWh per kWh (*calculated* from an energy cost in [1]). Most of the gap comes from electrode loading (see [Energy](#energy)).
- **Solvent: water in the reference case.** Source [1] makes the LFP cathode with water. The N-methyl-2-pyrrolidone (NMP) route is a named variant. How LFP plants split between the two is **OPEN**.

## Product choice

| Product | Evidence of scale | Decision |
| --- | --- | --- |
| **LFP lithium-ion, prismatic** | More than 55% of the electric-vehicle battery capacity deployed in 2025, and over 90% of stationary storage installations [3, pp. 95–96]. LFP batteries in vehicles are almost all prismatic [3, p. 147] | **Reference case.** Largest chemistry in both markets, in one dominant format, with an open cell design [1] |
| Nickel-based lithium-ion (NMC, NCA) | Most of the remaining electric-vehicle share in 2025 [3, Fig. 5.5, p. 96] | Variant. Same plant, but the cathode uses NMP and is coated and slit in dry air [1, SI Tables A9–A11] |
| Sodium-ion | Cell capacity just over 1% of lithium-ion capacity [3, p. 101] | Variant. Entering scale-up; can share much of the line |
| Lead-acid | 40 US plants, each able to make batteries holding at least 5.9 Mg of lead a day [4, p. 10139]. An estimated 67% of US apparent lead consumption in 2025 [5] | Separate process. Mature and large, but it shares no main step with a lithium-ion line: grids, lead oxide paste, curing and acid filling |
| Alkaline primary cells | Japan made 859 million alkaline manganese batteries in 2025 and 861 million in 2024 [6, Table 9-9, p. 289]. In the United States, 8 plants made an estimated 17,800 t a year in 1976–1979 [9, pp. 215–216], on average 2,225 t per plant (*calculated*). The size of a present-day plant is **OPEN** | Separate process. Mature and made in very large numbers, but built from zinc powder and a manganese dioxide–carbon cathode, not coated foils. The powder is covered by the [battery-grade manganese dioxide brief](1628-battery-grade-manganese-dioxide.md) |

**Plant scale.** World nameplate capacity for all lithium-ion cells passed 4 TWh/a at the end of 2025, over 80% of it in China [3, p. 143]. Electric vehicles took 1.2 TWh of batteries in 2025 [3, p. 92], so an LFP share above 55% means roughly 0.66 TWh or more of LFP cells in that market alone (*calculated*), about 66 times the 10 GWh/a design case below. This is demonstrated deployment, not plant capacity. The capacity of LFP lines alone, and a named LFP plant with an openly reusable record of its output, are **OPEN**.

## Boundary and functional unit

| Included | Outside |
| --- | --- |
| Slurry mixing, coating, drying, calendering, slitting and notching, vacuum drying | Making LFP, graphite, carbon black, binders, foils, separator, electrolyte, can and lid |
| Winding, tab welding, insertion and lid welding, electrolyte filling, wetting | Module and pack assembly, battery electronics |
| Formation, degassing, closing, ageing, end-of-line test | Use and end-of-life recycling |
| Dry-room air, vacuum, process heat; solvent recovery in the NMP variant | Treatment of scrap, which leaves as separate streams |

**Functional unit: 1 kWh of nominal cell capacity after formation.** The cell holds 116.61 Wh and weighs 813.33 g [1, Table 2]. Conversion (*calculated*):

- 1,000 / 116.61 = 8.576 cells per kWh.
- 8.576 × 0.81333 = **6.975 kg of cell per kWh**, or 143.4 Wh per kg.

**Design capacity: 10 GWh/a over 360 days a year in three shifts**, the case in [1, Table 3]. That is 85.8 million good cells and 69,700 t of cells a year (*calculated*).

## Process outline

| Step | Main conditions in the reference design [1] | Scrap [1], % |
| --- | --- | ---: |
| 1. Mix two slurries | Batch, 300 min plus 100 min handling. Cathode 60% solids, anode 55% solids, both in water | 1.5 |
| 2. Coat and dry | Both sides of the foil, 80 m/min, convective dryer | 3.5 |
| 3. Calender | 100 m/min | 0.55 |
| 4. Slit and notch | 60 m/min | 8 |
| 5. Vacuum dry | Coils, unloaded into the dry room | 0.1 |
| 6. Wind | Flat jelly roll, in the dry room | 5, plus 20 m of each 2,000 m coil |
| 7. Weld tabs | 18 cells/min per machine | 2 |
| 8. Insert, weld lid | 36 cells/min per machine | 2 |
| 9. Fill and wet | 1 mol/L LiPF6 in carbonate solvents; 6 h wetting | 1 |
| 10. Form and degas | 8 h per cell | 3 |
| 11. Close and age | 10 days | 0.1 |
| 12. End-of-line test | 6 s per cell | 5 |

Locators: slurry solids Table 1; speeds and times "Production and process design"; scrap SI Tables A8–A13, A15, A17, A19, A21, A23, A25, A27 and A29. The rates come from literature, experts and the authors' own assumptions, not from one plant's records.

**Formation time does not agree between sources.** The other line model uses three cycles at an average of 0.25 C, 20–24 h, then 24 h at 60 °C and 504 h at room temperature [2, SI Table 1]. The time sets the number of formation racks, so it needs a producer's protocol.

## Screening balance

### Cell mass from the design data

All results are *calculated* from [1, Table 1 and SI Tables A2–A6].

1. Coated area, one side: 36.44 Ah / 3.44 mAh/cm² = 1.059 m² per cell.
2. Cathode coating at 24.67 mg/cm²: 261.3 g. Anode coating at 12.20 mg/cm²: 129.2 g, with the anode area **ASSUMED** equal to the cathode area.
3. Foils cover half that area, because both sides are coated: 12 µm aluminium 17.2 g, 8 µm copper 38.0 g.
4. Separator, 15 µm at 0.47 g/cm³ over 1.059 m² (**ASSUMED**, no overlap): 7.5 g. Can and lid: 249.0 g.
5. Electrolyte: pore volume 62.2 cm³ × 1.4 filling factor × 1.213 g/cm³ = 105.6 g.
6. Sum: **807.8 g against 813.3 g reported**, a gap of 5.5 g (0.7%). Uncoated foil edges, the anode overhang and extra separator turns are left out and act in this direction. The gap stays open.

**The can looks heavy.** At 249 g it is 31% of the cell, and [1, SI Table A6] derives it from the density of a nickel steel. An aluminium can would be lighter. The latest LFP cells reach up to 205 Wh/kg [3, p. 101], against 143 Wh/kg here. Get a can mass from a producer or a teardown before using the per-kg results.

### Yield

Each step needs input = output / (1 − scrap), the rule in [1, SI]. For the winding coil loss, 20 / 2,000 m adds 1%. Multiplying the steps gives (*calculated*):

- 1.399 kg of coating mixed per kg in good cells, a **material yield of 71.5%**.
- 1.143 wound rolls started at tab welding per good cell, a cell yield of 87.5%.

Slitting (8%), winding (6%) and the end-of-line test (5%) cause most of the loss. Cells taken for life testing are left out (nine per shift [1], about 0.01% of output).

### Inputs and outputs per kWh of good cells

| Stream | In good cells, kg | Purchased, kg | Scrap, kg |
| --- | ---: | ---: | ---: |
| Cathode solids (94% LFP) | 2.241 | 3.135 | 0.894 |
| Anode solids (94% graphite) | 1.108 | 1.551 | 0.442 |
| Aluminium foil | 0.147 | 0.203 | 0.056 |
| Copper foil | 0.326 | 0.449 | 0.123 |
| Separator | 0.064 | 0.078 | 0.014 |
| Can and lid | 2.136 | 2.391 | 0.255 |
| Electrolyte | 0.906 | 0.994 | 0.088 |
| **Total** | **6.928** | **8.800** | **1.872** |

All values are *calculated*; rounded rows miss the totals by up to 0.001 kg. Per kg of cell, divide by 6.975: scrap is 0.27 kg/kg. LFP demand is 2.95 kg and graphite demand 1.46 kg per kWh. Both coatings also hold 1% carbon black, 2% carboxymethylcellulose and 3% styrene-butadiene rubber [1, SI Table A3].

**Does the balance close?** Purchased mass equals cells plus scrap **by construction**, because scrap follows from the yields. That is not a check on a plant. The independent check is the cell mass: 6.928 kg rebuilt against 6.975 kg reported, a residual of **0.047 kg/kWh (0.7%)**. Formation gas and evaporated electrolyte are **OPEN** and not in the balance.

### Solvent

| Quantity (*calculated*) | Cathode | Anode |
| --- | ---: | ---: |
| Dry coating per m² of coated side, g | 246.7 | 122.0 |
| Water evaporated per m² of coated side, g | 164.5 | 99.8 |
| Water evaporated per kWh of good cells, kg | 2.06 | 1.25 |

The total is **3.31 kg of water per kWh**, or 33,000 t/a at 10 GWh/a. Source [1] assumes that none is reused. A further 0.05 kg/kWh leaves with the mixing scrap.

**NMP variant.** At the same 60% solids (**ASSUMED**; the solids of an NMP slurry of LFP are **OPEN**), the cathode dryer would evaporate 164.5 g of NMP per m² of coated side. The solvent balance per kWh of good cells is (*calculated*):

| NMP stream | kg/kWh | Basis |
| --- | ---: | --- |
| Charged to the cathode mixer | 2.090 | 3.135 kg of solids × 40 / 60 |
| Lost with mixing scrap | 0.031 | 1.5% of the charge, as wet slurry |
| Evaporated in the dryer | 2.059 | The rest; coating scrap is **ASSUMED** to leave after the dryer |
| Recovered from the dryer and reused | 2.048 | Reusable share of 99.5% [1, SI Table A6] |
| Lost at the dryer and in recovery | 0.010 | The other 0.5%, or 0.8 g per m² of coated side |
| **Fresh NMP make-up** | **0.042** | 0.0314 + 0.0103 |

Make-up is about 420 t/a at 10 GWh/a, and **three quarters of it replaces solvent in the mixing scrap**, not dryer losses. We apply the 99.5% to the dryer exhaust only (**ASSUMED**). We take no credit for recovering NMP from the scrap slurry, because no source here describes that step; if it were added, make-up would fall towards 0.010 kg/kWh. The 99.5% is a model input, not a measured recovery. Whether the dryer and recovery loss goes to air, water or still bottoms is **OPEN**.

## Energy

### Two totals and why they differ

| Case | kWh per kWh of cell | kWh per kg of cell | Basis |
| --- | ---: | ---: | --- |
| Line model, LFP [2, p. 1285] | 37.5 | 5.4 | 2.2 mAh/cm²; electricity and natural gas added together |
| The same line at the loading of [1] | 23.6 | 3.4 | *calculated* below |
| Cost model, LFP [1] | 18.3 | 2.6 | *calculated*: energy cost of 1.742 USD/kWh [1, Supplementary Data 1, sheet Fig. 4] / 0.095 USD/kWh of electricity [1, SI Table A33] |

The per-kg column uses 6.975 kg/kWh throughout. The real cell mass behind [2] is not given.

**Loading explains most of the gap** (*calculated*):

1. Source [2] spends 5.2 kWh per m² of cell on every lithium-ion chemistry [2, p. 1286].
2. Its LFP stack holds 69 Wh/m² [2, SI Table 2], but 5.2 / 0.069 = 75, twice the published 37.5. The figures agree only if 1 m² carries coating on both sides: 5.2 / 0.138 = 37.7. That reading is ours.
3. The electrodes in [1] hold 3.44 mAh/cm² × 3.2 V × 2 sides = 220 Wh/m². Then 5.2 / 0.220 = **23.6 kWh/kWh**.
4. This scales formation with area too. It should follow cell capacity instead. Holding formation at its 8.6 kWh/kWh gives 26.8.

**Screening range: 18–27 kWh per kWh of cell** for the reference design. Thin electrodes take it to 37.5.

### By step

The first column divides machine power by throughput [2, SI Table 1]. We use 840 m²/h for assembly and later steps. The paper's Eq. 5 prints this rate per minute, but only the hourly rate reproduces its 5.2 kWh/m². The last two columns are *calculated* like the totals above.

| Step | kWh per m² | kWh/kWh at 2.2 mAh/cm² | kWh/kWh at 3.44 mAh/cm² |
| --- | ---: | ---: | ---: |
| Coating and drying, both electrodes | 1.43 | 10.4 | 6.5 |
| Dry room, dew point −40 °C | 1.28 | 9.3 | 5.8 |
| Formation | 1.19 | 8.6 | 5.4, or 8.6 if set by capacity |
| Vacuum drying | 0.22 | 1.6 | 1.0 |
| Washing, material handling, testing | 0.60 | 4.3 | 2.7 |
| Winding, welding, filling, closing | 0.22 | 1.6 | 1.0 |
| Calendering, slitting, ageing | 0.16 | 1.1 | 0.7 |
| **Sum of these steps** | **5.09** | **36.9** | **23.1** |

Mixing is rated per litre, so it is left out. It should make up most of the remaining 0.11 kWh/m². Natural gas supplies 19.3 of the 36.9 kWh/kWh (dryers, dry-room regeneration, warm ageing).

**These are rated powers, not metered use.** The checks below show where that matters (*calculated* unless cited):

- **Drying.** Evaporating 3.31 kg of water needs at least 2.1 kWh/kWh, at an **ASSUMED** 2,256.5 kJ/kg (water at 101.325 kPa [7]), with no feed or air heating. The dryers in [1] draw 1,500 kW each [SI Table A9] at 80 m/min and 0.91 m foil width [SI Table A6]. That is 4.3 kWh/kWh for both electrodes, scrap included. Both models lie above the floor.
- **NMP drying.** Source [1, SI Table A9] raises dryer power from 1,500 to 1,750 kW for an NMP cathode with solvent recovery, 17% more. An Argonne model quoted in [8, § 2.1.4] needs far more: 42.1 Wh per Wh of battery pack for drying and recovery, 14.2 of it for recovery. That exceeds the whole-plant figures here. **The recovery energy is unresolved.**
- **Dry room.** Source [1] uses 6.8 kWh per m² of floor a day [SI Table A34]. With 13,000 m² [Supplementary Data 1, sheet Fig. 5] over 360 days, that is 3.2 kWh/kWh. Data for a 2 GWh/a prismatic NMC plant are far higher, at 17.5–26.9 [8, Table 4]. Scale and room area per cell dominate.
- **Formation.** Three cycles charge the cell with about 3 kWh/kWh, so 8.6 looks like rack rating rather than energy used. Reported plant values are 1.1 at 2 GWh/a and 3 at 30 GWh/a [8, Table 4], both for NMC. Source [1, SI Table A23] assumes that 80% of the formation power is recovered on discharge.

## Hazards

**Not assessed.** Topics to cover: flammable electrolyte solvent, hydrogen fluoride from LiPF6 in contact with moisture, thermal runaway in formation and ageing racks, gas released on degassing, fine powders at the mixers, and, in the NMP variant, worker exposure and dryer explosion limits.

## Overlap check

| Repository item | Relation |
| --- | --- |
| [#1112 cathode active materials](https://github.com/ChemE-as-Code/process-library/issues/1112) | Covers NMC and NCA. **LFP synthesis is in neither issue** and is the largest upstream gap, at 2.95 kg/kWh |
| [Lithium recovery](794-lithium-recovery.md) | Upstream lithium for LFP and LiPF6. No direct feed |
| [Natural graphite](779-natural-graphite.md) | Supplies concentrate only. Spheronising and coating for anodes are missing |
| [Battery-grade manganese dioxide](1628-battery-grade-manganese-dioxide.md), [manganese sulfate](1629-manganese-sulfate.md) | Feeds for alkaline and NMC cells. Not used in an LFP cell |
| `n-methyl-2-pyrrolidone-1` | Solvent make-up for the NMP variant, 0.042 kg/kWh |
| `carbon-black-1`, [carboxymethylcellulose](719-carboxymethylcellulose.md) | Possible conductive additive and binder. Battery grades are not established |
| [#1108 lithium-ion battery recycling](https://github.com/ChemE-as-Code/process-library/issues/1108) | Takes the scrap. Agree on the handover form: wet slurry, coated foil, dry cells, filled cells |
| [#1063 lead](https://github.com/ChemE-as-Code/process-library/issues/1063), [#1608 secondary lead](https://github.com/ChemE-as-Code/process-library/issues/1608) | Belong to the lead-acid variant, including the grid shop described in #864 |
| [Pressure-sensitive tapes](1685-pressure-sensitive-tapes.md) | Also a coated web, but a hot melt without a solvent dryer |

## Open points

1. **Metered energy** by step for an LFP line, with electricity and heat separate and the yearly output stated.
2. **Solvent route** used for LFP cathodes in current plants, with slurry solids for NMP.
3. **NMP recovery**: measured rate, energy per kg and fate of the loss, and whether plants recover solvent from mixing scrap.
4. **Formation protocol**: cycles, time, temperature, energy recovered, gas made.
5. **Scrap** by step from a plant in steady operation, and separately for start-up.
6. **Can and lid**: material and mass for a current LFP cell.
7. **Dry room**: floor area, air changes and moisture load per cell.
8. **Named plants**: an openly reusable record of capacity and output for one LFP prismatic plant, and for one present-day alkaline plant.

**Next bounded deliverable:** a one-page dryer and dry-room duty sheet for the 10 GWh/a case. It should set air flow, inlet and exhaust humidity, heat recovery and moisture load, and give electricity and heat per kWh for the water and NMP cathodes. A process folder should wait until that sheet agrees with at least one metered plant total, and until LFP supply has an owner.

## Source register

All sources were accessed on 2026-12-29. Facts are restated in our own form. No text, table or figure is reproduced.

| # | Source | Used for | Licence and reuse |
| --- | --- | --- | --- |
| 1 | M. Lechner, A. Kollenda, K. Bendzuck et al., *Cost modeling for the GWh-scale production of modern lithium-ion battery cells*, Communications Engineering 3 (2024), [doi:10.1038/s44172-024-00306-0](https://doi.org/10.1038/s44172-024-00306-0), with Supplementary Information (SI) and Supplementary Data 1 | Cell design, recipes, scrap rates, step conditions, dryer and dry-room power, energy cost | CC BY 4.0 |
| 2 | F. Degen, M. Winter, D. Bendig and J. Tübke, *Energy consumption of current and future production of lithium-ion and post lithium-ion battery cells*, Nature Energy 8, 1284–1295 (2023), [doi:10.1038/s41560-023-01355-z](https://doi.org/10.1038/s41560-023-01355-z), with SI | Total energy, line table, areal energy, formation and ageing times | CC BY 4.0. A model of a 0.8–1.2 GWh/a line |
| 3 | IEA, [*Global EV Outlook 2026*](https://www.iea.org/reports/global-ev-outlook-2026), revised version, May 2026, printed page numbers | Market shares, capacity, cell formats, specific energy | CC BY 4.0 |
| 4 | US EPA, [proposed rule for lead acid battery manufacturing plants](https://www.federalregister.gov/documents/2022/02/23/2022-03396), 87 FR 10134, 23 February 2022 | Number and minimum size of US lead-acid plants | US government work, public domain |
| 5 | US Geological Survey, [*Mineral Commodity Summaries 2026*, Lead](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-lead.pdf) | Lead-acid share of lead use | US government work, public domain |
| 6 | Statistics Bureau of Japan, [*Japan Statistical Yearbook 2027*](https://www.stat.go.jp/english/data/nenkan/76nenkan/index.html), chapter 9, [Table 9-9](https://www.stat.go.jp/english/data/nenkan/76nenkan/pdf/09e.pdf), from data of the Ministry of Economy, Trade and Industry | Output of alkaline batteries in Japan | [Public Data License 1.0](https://www.stat.go.jp/english/info/riyou.html): reuse, including commercial, with the source named. The page states that numerical data are free to use. Figures rounded by us |
| 7 | `chemicals` 1.5.2 (C. Bell and contributors), module [`chemicals.iapws`](https://chemicals.readthedocs.io/chemicals.iapws.html), IAPWS-95 | Latent heat of water | MIT |
| 8 | A. Jinasena, O. S. Burheim and A. H. Strømman, *A Flexible Model for Benchmarking the Energy Usage of Automotive Lithium-Ion Battery Cell Manufacturing*, Batteries 7(1), 14 (2021), [doi:10.3390/batteries7010014](https://doi.org/10.3390/batteries7010014) | Collected plant energy by step; quoted NMP dryer model | CC BY 4.0. Second-hand: the studies it collects were not read |
| 9 | US EPA, [*Development Document for Effluent Limitations Guidelines and Standards for the Battery Manufacturing Point Source Category*, Volume I](https://www.epa.gov/sites/default/files/2016-06/documents/battery-mfg_dd-vol-1_1984.pdf), EPA 440/1-84/067, September 1984, printed page numbers | Number and output of US alkaline battery plants | US government report issued by the agency. Facts only. Historical: the data are from 1976–1979 |

**Set aside, no values used.** The Ullmann and Kirk-Othmer records listed in #864, and the Ullmann lead alloys chapter in its comments, are discovery pointers only; nothing here comes from them. [Chordia et al. (2025)](https://doi.org/10.1111/jiec.70125) links cell design to energy for NMC cells under CC BY-NC-ND. [NIST TN 2370](https://doi.org/10.6028/NIST.TN.2370) reviews life cycle studies of large batteries; its compiled LFP material lists are in a separate file that was not read. The market page linked in #864 was not read.
