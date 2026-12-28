# Thin-film photovoltaic modules (cadmium telluride)

Sourcing brief for [#1660](https://github.com/ChemE-as-Code/process-library/issues/1660), under [#306](https://github.com/ChemE-as-Code/process-library/issues/306) and [#174](https://github.com/ChemE-as-Code/process-library/issues/174). P3 candidate, a defined brief for review. No process ID is reserved. Calculation maturity and review are **not assessed**.

Letters in square brackets refer to the [source register](#source-register). **ASSUMED** marks a value chosen here, **OPEN** a value for which no usable open source was found, and *calculated* our own arithmetic.

## Decision

**Reference line: cadmium telluride (CdTe) on glass.** The absorber is laid down by vapor transport deposition on purchased, conductive-oxide-coated glass, activated with cadmium chloride, connected in series by laser scribing, and laminated to a back glass. Amorphous silicon (a-Si) and copper indium gallium selenide (CIGS) stay as variants.

Why CdTe:

- **It is the family still made at gigawatt scale.** It held about 3% of the world market in 2022 [B, p. 8]; a 2026 review says about 5% of module production [C, section 3.2]. One producer expected over 20 GW per year of capacity by 2025 [B, p. 10].
- **CIGS has contracted.** The same review leaves CIGS out because comparable industrial data are missing since its main producer left in 2022 [C, introduction]. One review still gives CIGS about 1.1% of the market, but names that producer as a leader, so the figure looks out of date [D, PDF p. 10].
- **a-Si is limited by efficiency**, about 9% in practice because of light-induced degradation [D, introduction]. Its current market share is **OPEN**.
- **CdTe has the best public plant data**: a producer inventory [A] and a report on a production line [E].

**The three families are separate processes.** They share the glass, scribing, lamination and test steps, but not the absorber, its feeds or its hazards.

Three findings matter most:

1. **Glass and frame set the mass; the semiconductor sets the supply risk.** Glass is 84% of the mass and CdTe 0.15% (*calculated*).
2. **Tellurium limits scale.** At the inventory's intensity, all tellurium now used in solar cells would supply only about 10 GW per year (*calculated*). That is about half the capacity expected for 2025, so either the lines run well below capacity or the intensity is out of date.
3. **Electricity is known for the whole factory only.** No source read splits it by step.

## Boundary and basis

| Item | Reference value | Status |
| --- | --- | --- |
| Functional unit | **1 m² of module**, also stated **per Wp** | – |
| Module efficiency | **18.0%**, so 180 Wp/m² at 1,000 W/m² | A, p. 17 and Table 2. B, p. 9 uses 18.5% for a comparison |
| Module | 2.005 m × 1.230 m, framed, glass on both sides | A, p. 17. 2.47 m² and 444 Wp (*calculated*) |
| Capacity | 3.5 GWp/y | ASSUMED; the size of one recent line [C, section 3.2]. 19.4 million m²/y (*calculated*) |
| Operating hours | 8,000 h/y | ASSUMED; about 16 modules per minute (*calculated*) |
| Site | United States | ASSUMED; the US column of A, Table 26a is used |

- **In:** coated front glass, back glass, CdTe and other semiconductor powders, cadmium chloride, insulating resist, contact metals, encapsulant, edge seal, junction box, frame, carrier gas, water, cleaning chemicals, power and natural gas.
- **Inside:** glass preparation, all depositions after the conductive oxide, activation, scribing, lamination, **junction box, frame**, test, packing, exhaust filtration and wastewater treatment.
- **Out:** one packed, tested module; rejects, cadmium-bearing waste, wastewater, filtered exhaust.
- **Excluded:** glass making **and its conductive-oxide coating**, refining of cadmium and tellurium, CdTe synthesis, mounting, inverter, use, and end-of-life recycling.

The coating is outside because glass makers supply the glass already coated [B, p. 11]. Rejects recycled on site are inside; their rate is **OPEN**.

**Shared module boundary with [#1152](https://github.com/ChemE-as-Code/process-library/issues/1152).** Proposal: both entries end at the packed module, with laminate, junction box and frame inside. Results without the frame should be reported too, because older CdTe modules had none [A, p. 17].

## Process steps

The sequence follows E, pp. 2–3, a plant of about 2000, updated where a later source exists. The place of the three laser cuts (P1, P2, P3) follows M, pp. 2–3.

| Step | Main inputs | Conditions | Vacuum? |
| --- | --- | --- | --- |
| 1. Edge finishing, washing, drying | Coated glass, water | Glass 3.2 mm, oxide about 0.5 µm [E, Fig. 1.2] | No |
| 2. Heating and **absorber deposition** | CdTe and window-layer powder, inert carrier gas | Glass at 500–600 °C [A, p. 17]; heated vaporiser at about 850–1,150 °C [F, col. 4, ll. 9–11]; growth about 1 µm/s [E, p. 4] | **Yes**, reduced pressure: about 1–50 Torr (0.13–6.7 kPa) [F, col. 6, ll. 47–49], through load locks [E, p. 4] |
| 3. **Chloride activation** | Cadmium chloride in water | 100–300 g/L; 350–450 °C for about 60 min, of which about 15 min at temperature [G, col. 2, ll. 35–45] | No, atmospheric anneal |
| 4. **Laser cuts P1 and P2** | Power, extraction air, insulating resist for P1 | P1 cuts the front contact and the semiconductor, and is filled with insulator; P2 then cuts the semiconductor only and exposes the front contact [M, pp. 2–3]. Resist amount **OPEN** | No |
| 5. Contact preparation | Interfacial layer, dopant | Zinc telluride is the current contact layer [C, Table 1] | Depends on the method; **OPEN** |
| 6. **Back-contact metal** | Metal targets, argon (ASSUMED) | Sputtering, then an atmospheric anneal [E, p. 3]. The metal also fills P2 | **Yes** for sputtering; working pressure **OPEN** |
| 7. **Laser cut P3** | Power, extraction air | Isolates the back contacts of neighbouring cells [M, pp. 2–3; E, p. 14]. 116 cells in series in the plant of E, p. 3 | No |
| 8. Edge film removal | Abrasive or laser | Outer 1 cm or so [E, p. 34] | No |
| 9. Lamination | Encapsulant, edge seal, back glass | Temperature and time **OPEN** | Yes (ASSUMED); pressure **OPEN** |
| 10. Junction box, frame, test, packing | Box, aluminium, cartons or pallets | Solar simulator and wet insulation test [E, p. 3] | No |

**Why the cuts are split around the metal.** P2 must be open when the back-contact metal is deposited, so that the metal reaches the front contact of the next cell and joins the two in series. P3 must come after the metal, because it separates the back contacts [M, pp. 2–3]. E, p. 3 mentions scribing only once, after the contact anneal, but its p. 14 gives the three cuts the same functions. The producer's later report also has the first two cuts made on glass that carries only the oxide and semiconductor layers, and the third cut remove metal [N, p. 47]. One sentence there puts the metal after the third cut as well; we read that as a slip, since the next sentence contradicts it.

Two details depend on the line. P1 can also be cut before the semiconductor is deposited, and then needs no separate fill [M, p. 2]. P2 is placed before contact preparation here (ASSUMED); an interfacial layer that conducts poorly to the front contact would need P2 after it [E, p. 26].

**Changes since E.** E's plant had a cadmium sulfide window and made modules of 7% average efficiency. Current devices use a graded cadmium selenide telluride layer and an absorber of about 3 µm [C, Table 1]. A's later module series lists no cadmium sulfide. It lists no selenium compound either, so that input is **OPEN**.

**Vacuum and electricity.** Steps 2 and 6 run under vacuum and are the first to check for pump load, but at different levels. The coater in F works at about 1–50 Torr, which is rough vacuum, not high vacuum, and is pumped continuously to remove the carrier gas [F, col. 6, ll. 47–53]. The pressure of a present-day coater is **OPEN**. For sputtering, only the base pressure of a research system was found, 3 × 10⁻⁶ Torr (0.4 mPa) before the process gas is let in [E, p. 21]; the working pressure of a production line is **OPEN**. Heat into the glass explains little: raising 8 kg/m² of front glass to 550 °C and later to 400 °C takes about 1.8 kWh/m², or 5% of the factory's electricity (*calculated*; specific heat 0.9 kJ/kg·K and density 2,500 kg/m³ ASSUMED, no losses). The rest must go to pumps, furnace losses, lamination, clean air, cooling and building services. The split is **OPEN**.

## Screening intensity

From A, Table 26a, p. 45, US column for the later module series, rounded. The per-Wp column and the yearly column are *calculated* at 180 Wp/m² and 3.5 GWp/y.

| Input | Per m² | Per Wp | At 3.5 GWp/y |
| --- | ---: | ---: | ---: |
| **Electricity** | **34.8 kWh** | **0.193 kWh** | 677 GWh |
| Natural gas for heat | 20.8 MJ | 0.116 MJ | 404 TJ |
| Low-iron front glass | 7.18 kg | 39.9 g | 140 kt |
| Back glass | 5.42 kg | 30.1 g | 105 kt |
| Aluminium | 1.69 kg | 9.4 g | 33 kt |
| Encapsulant (ethylene-vinyl acetate) | 0.391 kg | 2.2 g | 7.6 kt |
| Cadmium telluride | 22.9 g | 0.127 g | 445 t |
| Copper | 3.3 g | 0.018 g | 64 t |
| Water | 193 kg | 1.07 kg | 3.75 million m³ |
| Cadmium chloride, contact metals, selenium compound, carrier gas | **OPEN** | **OPEN** | **OPEN** |

- **Age.** The source describes the US data as 2015 and 2017–2018, partly estimated. Its electricity is the same for both module series, so it may not have been measured again.
- **CdTe check.** A 3.0 µm film weighs 17.6 g/m² (density 5.85 g/cm³, ASSUMED), or 77% of the 22.9 g bought. The production coater of E reached 59–82% net use [E, Table 2.1]. The two agree.
- **Embodied energy.** A review of another study gives 794 MJ/m² from cradle to gate: about 33% module assembly, 32% aluminium frame, 30% glass and 0.4% absorber [C, section 3.2]. That is 4.4 MJ/Wp at 18% (*calculated*). The frame matters as much as the factory.

**Effect of efficiency** (*calculated*, same inputs per m²):

| Efficiency | Electricity, kWh/Wp | Tellurium, mg/Wp |
| ---: | ---: | ---: |
| 15.5% [A, 2015 module] | 0.225 | 79 |
| **18.0%** | **0.193** | **68** |
| 19.0% (ASSUMED) | 0.183 | 64 |

## Critical materials and emissions

**Tellurium.** CdTe is 53.2 wt% tellurium, so the reference module needs 12.2 g/m², or 68 t/GW (*calculated*). The assumed plant would use 237 t/y. World refinery output was about 1,000 t in 2025, 70% of tellurium use was in solar cells, and China made 80% of the output [H]. Seventy per cent of 1,000 t covers 10.3 GW per year at 68 t/GW (*calculated*). Production below capacity, thinner films, better use of the powder, stocks or recycled tellurium could explain the higher capacity; which one is **OPEN**.

**Cadmium.** The module holds or loses 10.7 g/m² as CdTe feed, 209 t/y for the plant (*calculated*). World output is far larger than that of tellurium; cadmium is mainly a hazard question here.

| Point | Evidence | Later dataset |
| --- | --- | --- |
| Cadmium to air | 9.6 µg/m² [A, Table 26a]; 0.19 kg/y (*calculated*) | **Biosphere flow, air** |
| Cadmium to water | 36 µg/m² [A, Table 26a]; 0.70 kg/y (*calculated*) | **Biosphere flow, water** |
| Copper, lead, nitrate, nitric acid | Listed in A, Table 26a | Biosphere flows |
| Tellurium and selenium emissions | **OPEN**; not listed in A | Biosphere flows if found |
| Overspray, filter dust, rejects, sludge | **OPEN** amounts. US waste is hazardous when the leaching test extract (TCLP) holds cadmium or selenium at or above 1.0 mg/L [I, 40 CFR 261.24] | Waste treatment, not biosphere |
| Combustion of natural gas | From the 20.8 MJ/m² | Biosphere flows, fossil CO₂ and NOx |
| Fluorinated gases | None listed in A for CdTe | See the a-Si variant |

The two cadmium releases add up to about 4 parts per million of the cadmium fed (*calculated*). They are the producer's own data, with a high uncertainty factor in the source. An early survey of the same company's plant also found cadmium emissions far below the permit threshold [E, p. 34].

**End of life.** Glass, semiconductor and copper recovery of over 90% is reported for CdTe recycling [A, p. 49]. Recycling is a separate service and should be its own dataset.

## Variants

| | CdTe, reference | a-Si | CIGS |
| --- | --- | --- | --- |
| Absorber step | Vapor transport deposition | Plasma-enhanced chemical vapour deposition at 200–300 °C [D, a-Si section] | Co-evaporation, or sputtered metals then selenisation [J, sections 2.1 and 2.3] |
| Substrate | Coated front glass | Coated front glass | Glass with about 0.5 µm of sputtered molybdenum [J, section 2.1.2] |
| Other layers | Zinc telluride and metal contact | Doped layers from dopant gases, back contact | Buffer, often cadmium sulfide from a chemical bath; sputtered zinc oxide window [J, section 2] |
| Scarce inputs | Tellurium | None identified | Indium, gallium, selenium |
| Main hazard | Cadmium dust and fume | Silane, dopant gases | Hydrogen selenide if used; cadmium in the buffer |
| Module efficiency | 18% [A] | About 9% [D] | 16% [A, Table 2] |
| Electricity and materials per m² | Above | **OPEN** | **OPEN** |

- **CIGS inventory.** The 2020 inventory report contains one, for 2010 and taken from an older study. We did not check whether that study draws on a licensed database, so its amounts are not repeated here.
- **Indium and gallium supply.** World output in 2025 was about 1,100 t of indium and 900 t of primary low-purity gallium. China made 70% and 99% [H].
- **F-gas cleaning in a-Si lines.** US reporting rules cover photovoltaic cell manufacture and the fluorinated gases used to etch films or clean chambers [I]. Those releases would become biosphere flows. Amounts per m² are **OPEN**.

## Overlap and supply in this library

`coverage.yaml` has **no** entry for photovoltaic modules, flat glass, cadmium, tellurium, indium, gallium, selenium or silane. No process folder makes glass or modules.

| Item | Relation |
| --- | --- |
| `quartz-sand-1` | **Indirect.** Sand for glass, two steps upstream. It describes a metallurgical grade, so low-iron glass quality is unchecked |
| `silicon-metal-1` | **No feed to CdTe.** Upstream of silane for a-Si, and of the wafers in #1152 |
| `power-generation-1` | **Power, by choice only.** Library studies use the site's grid mix by default; that is right here too |
| `aluminium-1` | **Metal for the frame.** Extrusion and anodising are not included |
| `asu-1`, [on-site nitrogen brief](1646-on-site-nitrogen-generation.md) | Nitrogen for purging |
| `copper-sx-ew-1` | **Not a tellurium source.** Tellurium comes from the anode residues of copper electrorefining [H], a different route |
| Open LCI estimates | `glass-solar-low-iron`, `glass-flat-float`, `glass-flat-tempered`, `ethylene-vinyl-acetate`, `cadmium`, `tellurium`, `indium`, `gallium`, `selenium`. Screening level; the metals carry climate change only |
| **Gaps** | Conductive-oxide coating, semiconductor-grade CdTe, cadmium chloride, junction box, encapsulant film |
| [#773](https://github.com/ChemE-as-Code/process-library/issues/773), [#797](https://github.com/ChemE-as-Code/process-library/issues/797), [#1016](https://github.com/ChemE-as-Code/process-library/issues/1016) | Cadmium, tellurium and gallium supply. #797 matters most for this line |
| [#1367](https://github.com/ChemE-as-Code/process-library/issues/1367), [#1235](https://github.com/ChemE-as-Code/process-library/issues/1235) | Generic thin-film deposition and chip making. Coating steps may be reused; products do not overlap |
| [Monosilane brief](1696-monosilane-disilane.md) | Feed for the a-Si variant only |

No child issue is proposed now. CIGS and a-Si would each need one if they are taken up.

## Simulation basis

- **Reactions.** Deposition is physical: CdTe(s) → Cd(g) + ½ Te₂(g), and the reverse on the glass. No net conversion. Chloride activation changes the grains, not the main composition. For a-Si: SiH₄ → Si + 2 H₂, with some hydrogen kept in the film.
- **Coater.** Model it as a split of the powder into film, overspray and exhaust dust, with the net use as the parameter (77% here).
- **Separation.** None in the product line. Dust filters and metal precipitation from wastewater are the only separations.
- **Property model.** Solids by mass balance; ideal gas for the carrier gas. A vapour-pressure relation for CdTe is needed only for a coater model.
- **Utilities.** Factory totals above. Cooling water, compressed air and gas flows are **OPEN**.

This is a discrete-parts line. A mass and energy balance per m² fits it better than a flowsheet of unit operations.

## Hazards

- **Cadmium.** The US workplace limit is 5 µg/m³ over 8 h, with an action level of 2.5 µg/m³ [I]. Powder loading, coater cleaning, scribing and edge removal need enclosure and filtered extraction.
- **Tellurium.** The US limit is 0.1 mg/m³ as tellurium [I].
- **Hot vacuum equipment.** An air leak or a water leak into the hot coater can release cadmium fume. Glass breakage inside is a likely upset.
- **Cadmium chloride solution** is toxic and soluble, so spills must not reach drains.
- **Variants.** Silane is shipped as a flammable gas, hydrogen selenide as a toxic gas that is also flammable [I]. Limits are 0.05 ppm for hydrogen selenide, 0.3 ppm for phosphine and 0.1 ppm for diborane [I].

The equipment statements are our engineering judgement for a later hazard study.

## Open questions

1. What do current lines use per m²? A newer industry inventory exists [K], but its terms exclude our use. Can its publisher or the producer give permission?
2. How is the electricity split between vacuum pumps, furnaces, lamination and building services?
3. How much cadmium chloride, contact metal and selenium compound is used?
4. What are the reject rate, the overspray recovery and the amount of cadmium-bearing waste?
5. Which 3.5 GWp/y site and grid should the first model use?
6. Do #1152 and this entry agree on the shared module gate?

## Weakest numbers

1. **Electricity, 34.8 kWh/m².** Several years old, partly estimated, and one producer.
2. **Tellurium intensity, 68 t/GW.** Hard to reconcile with present capacity.
3. **Cadmium releases.** Producer data with a high stated uncertainty.
4. **Step conditions.** Patent ranges and a plant of about 2000, not one present-day line.

## Next deliverable

**One block flow diagram with a per-m² inventory for the CdTe line**, using the intensity table as its stream table and showing the coater split, cadmium waste and wastewater as separate streams. First settle questions 1, 3 and 6. The data still missing are the electricity split, the cadmium chloride and contact-metal use, the reject rate and the waste amounts. For a benchmark, compare the total with the embodied energy in C. Acceptance of this brief and Project updates remain with the maintainers. No automatic progression to 3D.

## Source register

Read on 2026-12-28. "Facts only" means that single values are restated with their source and nothing is copied.

| Key | Source | Read status, use and terms |
| --- | --- | --- |
| A | [IEA PVPS Task 12, Life Cycle Inventories and Life Cycle Assessments of Photovoltaic Systems, 2020](https://iea-pvps.org/wp-content/uploads/2020/12/IEA-PVPS-LCI-report-2020.pdf), T12-19 | Sections 2.1, 3.3 and 3.6, Tables 2 and 26a read. Main numerical source. **No licence statement found in the report.** Facts only |
| B | [US Department of Energy, Cadmium Telluride Photovoltaics Perspective Paper, January 2025](https://www.energy.gov/sites/default/files/2025-01/DOE%20SETO%20CdTe%20Photovoltaics%20Perspective%20Paper.pdf) | Pages 5–13 read. Market, glass supply. US government report |
| C | [Valadez-Villalobos et al., 2026](https://doi.org/10.1039/d6sc03126a), How absorber chemistry shapes sustainability, stability and end-of-life options in silicon, CdTe and perovskite photovoltaics | Passages on CdTe read. Its energy figures come from other studies, which were not read. CC BY 3.0 |
| D | [Intal and Ebong, 2025](https://arxiv.org/abs/2508.05589), Thin-Film Solar Photovoltaics: Trends and Future Directions | Preprint; passages on a-Si and CIGS read. CC BY 4.0 |
| E | [Rose and Powell, 2002](https://www.nrel.gov/docs/fy02osti/32041.pdf), Technology Support for High-Throughput Processing of Thin-Film CdTe PV Modules, NREL/SR-520-32041 | Sections 1, 2.1, 2.2.4, 3.6.1, 4.1.8 and 5 read, from an archived copy. Process sequence, function of the laser cuts, sputtering base pressure. Report under a US government contract; facts only |
| F | [US 5,945,163](https://patents.google.com/patent/US5945163A/en), Apparatus and method for depositing a material on a substrate | Columns 3–6 read on the page scan. Vaporiser temperature, coater pressure |
| G | [US 9,276,154 B2](https://patents.google.com/patent/US9276154B2/en), Photovoltaic device with protective layer over a window layer | Column 2 read on the page scan. Chloride activation |
| H | US Geological Survey, Mineral Commodity Summaries 2026: [tellurium](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-tellurium.pdf), [indium](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-indium.pdf), [gallium](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-gallium.pdf) | Read in full. US government work |
| I | US Code of Federal Regulations: [29 CFR 1910.1027](https://www.ecfr.gov/current/title-29/section-1910.1027), [29 CFR 1910.1000](https://www.ecfr.gov/current/title-29/section-1910.1000), [40 CFR 261.24](https://www.ecfr.gov/current/title-40/section-261.24), [40 CFR 98.90](https://www.ecfr.gov/current/title-40/section-98.90), [49 CFR 172.101](https://www.ecfr.gov/current/title-49/section-172.101) | Relevant entries read. US government work |
| J | [Photovoltaic Cell Based on CIGS, 2022](https://doi.org/10.3390/ma15051908), Materials 15, 1908 | Passages on the layer stack read. CC BY 4.0 |
| K | [IEA PVPS Task 12, Life Cycle Inventories of Photovoltaic Systems, 2026](https://iea-pvps.org/key-topics/t12-lci-pv-systems-2026/), T12-33 | **Not used; no value taken.** Its licence notice is CC BY-NC-SA 4.0 and prohibits text and data mining |
| L | [Ullmann's, Photovoltaic Cells](https://doi.org/10.1002/14356007.a20_161), sections 4.2–4.5 and 4.7 | **Not accessed** for this brief; known only through the scope note in #1660. No value taken |
| M | [Kartopu et al., 2023](https://doi.org/10.1016/j.solmat.2022.112112), A facile photolithography process enabling pinhole-free thin film photovoltaic modules on soda-lime glass, Solar Energy Materials and Solar Cells 251, 112112 | Pages 1–3 read. Order of the laser cuts and the metal in a CdTe mini-module; laboratory scale. CC BY 4.0 |
| N | [Bohland et al., 2004](https://www.nrel.gov/docs/fy04osti/35177.pdf), Specific PVMaT R&D in CdTe Product Manufacturing, NREL/SR-520-35177 | Pages 46–47 read, from an archived copy. What each laser cut removes. Report under a US government contract; facts only |

Library facts come from `coverage.yaml`, the `process.yaml` files and the open LCI files named above. No text, table, figure or licensed-database value is reproduced. Patent status and freedom to operate were not checked.
