---
stage: design-brief/v1
issue: 1212
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: out-of-taxonomy
family_note: plastics processing
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: present
---
# Polymer blends and composites: polypropylene compound with 40% short glass fibre

**Unreviewed discovery brief for [#1212](https://github.com/ChemE-as-Code/process-library/issues/1212) under trackers [#174](https://github.com/ChemE-as-Code/process-library/issues/174) and [#306](https://github.com/ChemE-as-Code/process-library/issues/306).** Priority P3. No process ID is reserved. Calculation maturity and review: **not assessed**.

**Recommendation: model one tonne of polypropylene pellets with 40 wt% short glass fibre (PP-GF40), made on a twin-screw compounding line.** The line melts purchased resin, mixes in purchased chopped fibre and cuts the melt into pellets. It makes no polymer.

Numbers in brackets point to the [source register](#source-register). **ASSUMED** marks our own choices, *calculated* marks our arithmetic, and **OPEN** marks missing data.

**Main results, per tonne of pellets sold:**

- **Feeds:** 578 kg of polypropylene, 410 kg of glass fibre and 43 kg of coupling agent, colour and additives (*calculated*, with 3% waste ASSUMED).
- **Electricity:** 385 kWh for a whole polypropylene compounding plant in Ohio in 2007 (*calculated* from [2]). Its share of glass-filled grades is unknown.
- **Melting check:** heating the feed to 230 °C takes about 117 kWh (*calculated*), so the plant figure is physically possible.
- **Main gap:** no open source gives the waste, emissions and energy of one line running this recipe.

## Why this grade

The issue covers two product groups: blends of polymers, and polymers with fibre or filler. Both are made on the same machine. We chose from what open sources support.

| Candidate | Decision |
| --- | --- |
| **Polypropylene, 40% short glass fibre** | **Selected.** A complete recipe on a 500 kg/h line [1], an energy audit of a polypropylene compounding plant [2] and a named plant for the product family [3] |
| Polyamide 66 with glass fibre | Good variant. Adds pellet drying. A patent gives extruder energy [4], but we have no matching open recipe at plant scale |
| Compatibilised blend, such as polyphenylene ether with polyamide | Not selected. Adds a small grafting reaction. The base resin has its own [brief](807-polyphenylene-ether.md) |
| Rigid PVC dry blend | Not selected. Uses a heated mixer, not a melt extruder |
| Long-glass-fibre polypropylene | Not selected. Uses a different, fibre-impregnation step |

**How this differs from [#1188](1188-composite-materials.md):** that brief presses finished parts from a thermoset sheet that cures; this one makes thermoplastic pellets by melt mixing, without curing or moulding.

**Deployment is verified for the route, not for this exact recipe.** Borealis opened a plant in Taylorsville, North Carolina, in 2019 with an initial capacity of 66 million lb (about 30 kt) for two families: thermoplastic olefins and short-glass-fibre compounds [3, p. 1]. The release does not name the period; we read it as per year. The split between them, the glass loadings and today's operating status are **OPEN**. The recipe below comes from a SABIC patent [1].

## Product and functional unit

**1,000 kg of accepted, dry pellets at the silo, without packaging.**

| Property | Reference case | Basis |
| --- | --- | --- |
| Glass fibre | 39.8 wt%, or 19 vol% | *Calculated* from [1]; volume uses ASSUMED densities |
| Density | 1,217 kg/m³ | *Calculated*: 1 / (0.398/2,550 + 0.602/905), densities of glass and of all other feeds **ASSUMED** |
| Impact strength, notched, 23 °C | Charpy 9.7 kJ/m², Izod 9.3 kJ/m² | Measured on this recipe [1, Comparative Experiment 3] |
| Tensile strength and modulus | **OPEN** | Not reported in [1] |
| Final fibre length, melt flow, moisture | **OPEN** | Buyer's specification |

Fibre length matters because the screws break the fibre. A model that only balances mass cannot predict strength.

## Boundary

| Item | Place |
| --- | --- |
| Polypropylene homopolymer pellets | Purchased. Polymerisation and first pelletising are upstream |
| Chopped glass strand with its sizing | Purchased. Melting, drawing, sizing and chopping are upstream |
| Coupling agent (polypropylene grafted with maleic anhydride) | Purchased. The grafting reaction is upstream |
| Colour masterbatch, stabilisers and other additives | Purchased |
| Unloading, storage, metering and conveying | **Inside** |
| Twin-screw extruder with fibre side feeder and vacuum vent | **Inside** |
| Strand die, water bath, strand cutter, pellet drying, sieving, silo | **Inside** |
| Dust filters, fume extraction, cooling water loop, compressed air | **Inside**. Several flows OPEN |
| Treatment of waste and discharged water | Outside. Quantities are reported |
| Bagging, transport, injection moulding of parts | Outside |

## Route

1. Meter polypropylene, coupling agent, colour and additives into the main inlet.
2. Melt and mix them between two screws that turn in the same direction.
3. Add the chopped glass through a side feeder, after the polymer has melted. This limits fibre breakage and wear.
4. Pull a vacuum on the melt to remove fumes and trapped air.
5. Press the melt through a die, cool the strands in water and cut them into pellets.
6. Dry off surface water, sieve, test and send to the silo.

| Condition | Value | Basis |
| --- | --- | --- |
| Screw diameter; length | 65 mm; 58 diameters | [1], "conventional extruder" |
| Screw speed | 400 rpm | [1, Comparative Experiment 3] |
| Output | 500 kg/h | [1, Comparative Experiment 3] |
| Barrel temperature | 200–240 °C | Borrowed from a 40 mm line running 12–25% glass [5, examples below Table 1] |
| Vacuum vent, strand bath and strand cutter | Used | The same 40 mm line [5] |
| Glass fed | 4 mm long, 13 µm diameter | [1], Experiment Set B |
| Melt temperature | 230 °C | **ASSUMED**, inside the barrel range |

We use the patent's comparison case because it describes an ordinary extruder. The patent's own invention is a two-part extruder that reached 600 kg/h with the same recipe [1, Example 4].

**Proposed size: one line, 500 kg/h of gross feed.** At 8,568 h/year (the hours of the audited plant [2]) this gives 4,284 t/year of feed and about 4,150 t/year of accepted pellets (*calculated*). The patent does not say whether 500 kg/h can be held all year.

## Recipe and mass balance

The patent gives parts by weight that add up to 178.5 [1, Comparative Experiment 3].

| Feed | Parts | wt% | kg/t sold |
| --- | ---: | ---: | ---: |
| Polypropylene homopolymer | 100 | 56.02 | 578.0 |
| Chopped glass fibre | 71 | 39.78 | 410.4 |
| Coupling agent | 4 | 2.24 | 23.1 |
| Colour masterbatch | 2 | 1.12 | 11.6 |
| Other additives | 1.5 | 0.84 | 8.7 |
| **Total in** | **178.5** | **100.00** | **1,031.8** |

| Output | kg/t sold | Basis |
| --- | ---: | --- |
| Accepted pellets | 1,000.0 | Functional unit |
| Start-up purge, off-grade pellets, strand waste and sieve rejects | 31.0 | **ASSUMED** 3% of the feed |
| Organic vapour, before control | 0.22 | *Calculated*: 0.35 kg per tonne of resin [6] |
| Particles from the melt, before control | 0.62 | *Calculated*: 1.0 kg per tonne of resin [6] |
| Glass and additive dust from handling | **OPEN** | Not in the total |
| Moisture and sizing vapour | **OPEN** | Not in the total |
| **Total out** | **1,031.8** | |

Per kg of feed, the emissions are (0.35 + 1.0) / 1,000 × 0.602 = 0.00081 kg. The feed is then 1,000 / (1 − 0.03 − 0.00081) = 1,031.8 kg. **The residual is zero by construction, because the feed is found from the outputs. It is not an independent check.** No open plant balance was found to test it.

**The emission factors are a rough screen.** A US air agency lists them for polypropylene extrusion in a permit for a film plant [6]. It names an older state document as their origin and gives no temperature or glass content. We apply them to everything except the glass, which is ASSUMED. The purge is ASSUMED to have the recipe's composition and to be sold or discarded. A plant may feed some of it back, which would lower purchases but shorten the fibre again.

**Sensitivity**, each case recomputed in full:

| Case | Polypropylene, kg/t | Glass, kg/t | Waste, kg/t | Total feed, kg/t |
| --- | ---: | ---: | ---: | ---: |
| Waste 1% (ASSUMED) | 566.3 | 402.1 | 10.1 | 1,010.9 |
| **Reference, waste 3%** | **578.0** | **410.4** | **31.0** | **1,031.8** |
| Waste 5% (ASSUMED) | 590.2 | 419.1 | 52.7 | 1,053.5 |
| 30% glass, same ratio of other feeds, waste 3% (ASSUMED) | 672.0 | 309.6 | 31.0 | 1,031.9 |

## Energy

**Plant electricity.** US energy audits report yearly output and energy for whole sites. Here are the three most relevant ones and one outlier, all *calculated* from [2] with 1 lb = 0.45359 kg and 1 US ton = 907.18 kg.

| Audit | Product as recorded | Output, t/year | Electricity, kWh/t | Natural gas, MJ/t |
| --- | --- | ---: | ---: | ---: |
| **UD0767, Ohio, 2007** | Polypropylene compounding | 54,431 | **385** | 46 |
| UM0324, Michigan, 2007 | Compounded plastic resin | 77,111 | 352 | 99 |
| TT0285, Tennessee, 2023 | Nylon 6 and nylon 6,6 | 54,431 | 561 | 304 |
| UD0753, Indiana, 2006 | Engineered plastic | 7,031 | 1,394 | 3,535 |

Use UD0767: 20,956,870 kWh / 54,431 t = **385 kWh/t**. The figure covers the whole site, including lighting and compressed air. None of the records gives a glass content. The Ohio record names compounding as its product but carries the industry code for resin manufacture, so resin making at the site cannot be ruled out. UD0753 shows how much small sites can differ, so 385 is one plant's value and not a typical range.

**Melting check.** This is separate from the audit.

- Polypropylene from 25 to 230 °C, half crystalline (ASSUMED): 572 kJ/kg, with the heat capacity equations and heat of fusion [7] used by `polypropylene-1`.
- Glass over the same 205 K, at an ASSUMED 0.8 kJ/(kg K): 164 kJ/kg.
- Feed, with all organic feeds treated as polypropylene: 0.602 × 572 + 0.398 × 164 = 410 kJ/kg, or 114 kWh/t.
- Per tonne sold: 114 × 1.0318 = **117 kWh**.

That is 30% of the plant electricity. The rest covers drive losses, fibre dispersion, pumping, cooling, conveying, air and lighting. The split is **OPEN**.

**Extruder alone.** The best open figure is 0.21 kWh/kg for glass-filled polyamide 66 fed as pellets, against 0.071 kWh/kg when fed as melt [4, description of FIG. 4]. Polyamide melts at a higher temperature, so treat 210 kWh/t only as an order of magnitude here. The value for this recipe is **OPEN**.

## Cooling water

The heat put into the melt must leave again: up to 410 × 1.0318 = 423 MJ per tonne sold, if the pellets cool back to 25 °C (*calculated*).

The Ohio audit lists 13,475 units of discharged water per year at a cost of $118,767 [2]. The database heading says gallons, but that would cost almost $9 per gallon. We read the unit as thousand gallons, which the web page of audit TT0285 uses. That gives 51,008 m³/year, or **0.94 m³/t** (*calculated*, unit ASSUMED). The auditors' first advice was to fit flow control valves to save water, so this plant is not a best case.

This discharge cannot carry the heat alone, because 0.94 m³ would warm by about 108 K. The plant must therefore also reject heat in another way. The same audit mentions a cooling tower and refrigeration.

For a model, use a closed loop with a cooler. Fresh water, evaporation and purge are **OPEN**.

## Releases and hazards

**Not assessed.** The list below shows what a later model must cover.

- **Water:** US rules for plastics moulding and forming cover extrusion and water that touches the plastic for cooling [8, §§ 463.1–463.2 and 463.10]. Pelletising by a resin maker of its own crude polymer for shipment falls under other rules [8, § 463.1(b)]. Fibre and pellet loss to water is **OPEN**.
- **Air:** melt fumes at the vent and die, and dust from glass and additives. Capture and filter performance are **OPEN**.
- **People:** glass dust that irritates, hot melt, moving screws and cutters, and static charge or dust fires in powder handling. Exposure data are **OPEN**.
- **Waste:** glass-filled purge. Its share recycled, sold or landfilled is **OPEN**.

## Links to the library

| Library item | What it supplies | What to watch |
| --- | --- | --- |
| [`polypropylene-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/polypropylene-1) | 578 kg/t of homopolymer pellets | Concept design. Whether it can make the recipe's flow grade (melt flow index 47 [1]) is OPEN. It already includes its own extruder and pelletiser, so do not count that energy again here |
| [`polyamide-66-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/polyamide-66-1) | Nothing for this grade; resin for a polyamide variant | That variant needs pellet drying before the extruder |
| [Glass fibre brief, #987](987-glass-fibre.md) | Route and product basis for 410 kg/t of dry chopped strand | A brief, not a model. It proposes 6 mm strand; this recipe uses 4 mm |
| `lci/open/glass.yaml`, `glass-fibre-continuous` | Screening data for the fibre | Counted per kg of glass **melted**. Sizing, drying and fibre losses are missing |
| `lci/open/plastics-conversion.yaml` | Downstream moulding, extruded profiles and recycled pellets | It has no activity for compounding with glass. `plastic-extruded-profile` makes a finished article, so do not use it as a stand-in |
| [Mechanical recycling, #1145](1145-mechanical-plastics-recycling.md) | Recycled polypropylene as a possible feed | Washing and sorting stay there |

Coupling agent, masterbatch and additives have no supplier in the table above. Together they are 43 kg/t. Additives belong to #1210.

## Decision and next steps

**Keep P3.** The recipe, line size and boundary are ready for a concept model. The energy is usable as a site average. A model should be a mixing step without reaction, with a melt heat balance and a cooling loop.

To raise confidence, obtain in this order:

1. A metered run of PP-GF40: motor power, output and melt temperature.
2. Waste and rework per tonne over a normal production month.
3. Fume and dust tests on a line running glass-filled polypropylene.
4. Fresh water and purge of the strand bath.
5. A product specification with tensile data and fibre length.

**Best unread lead:** two journal papers with plant data from an Italian compounder ([2025](https://doi.org/10.1016/j.jclepro.2025.145769), [2026](https://doi.org/10.1016/j.jclepro.2026.150174)). An open index lists both as CC BY, but the publisher and the university archive refused automated access. A person can open them.

## Source register

All sources were read on 30 December 2026. Only facts are used, in our own words and units.

1. SABIC Global Technologies, [US 12,605,864 B2](https://patents.google.com/patent/US12605864B2/en), *Process for producing a polypropylene composition*, granted 21 April 2026. "Experiments", Experiment Set B. Read as web text, so columns are not cited. US patent; facts only.
2. J. Smegal (US Department of Energy) and M. Muller (Rutgers University), Industrial Training and Assessment Centers, [assessment database](https://itac.university/download), file of 30 December 2026. Records [UD0767](https://itac.university/assessment/UD0767), [UM0324](https://itac.university/assessment/UM0324), [TT0285](https://itac.university/assessment/TT0285) and [UD0753](https://itac.university/assessment/UD0753). [CC BY 4.0 by its OpenEI record](https://data.openei.org/submissions/281). Changes: converted to metric units and divided by output.
3. Borealis, [media release of 17 May 2019](https://borealisgroup.com/storage/News/2019/2019-05-17/19-05-17_Taylorsville-plant-inauguration_EN.pdf), p. 1. Copyright Borealis; facts only.
4. Ascend Performance Materials, [US 10,077,341 B2](https://patents.google.com/patent/US10077341B2/en), *Polymerization coupled compounding process*, granted 18 September 2018. Description of FIG. 4. US patent; facts only.
5. Basell Poliolefine Italia, [US 9,428,637 B2](https://patents.google.com/patent/US9428637B2/en), *Polypropylene compositions containing glass fiber fillers*. Extruder description between Tables 1 and 2. US patent; facts only.
6. Southwest Clean Air Agency (Washington State), [technical support document for permit ADP 23-3576](https://www.swcleanair.gov/docs/permits/Final/23-3576TSD.pdf), 12 April 2023, section 6.a, pp. 4–6; factors on p. 6. Public agency record without an open licence; two factors used as facts.
7. Gaur, U. and Wunderlich, B. (1981), [*Heat capacity and other thermodynamic properties of linear macromolecules. IV. Polypropylene*](https://srd.nist.gov/jpcrdreprint/1.555650.pdf), J. Phys. Chem. Ref. Data 10, 1051, equations 5 and 9. Taken from SRC-6 in the `DESIGN.md` of `polypropylene-1`; not read again here. Facts only.
8. US Code of Federal Regulations, [40 CFR part 463](https://www.ecfr.gov/current/title-40/chapter-I/subchapter-N/part-463), *Plastics Molding and Forming Point Source Category*. US federal work, public domain.

**Classification only:** the Ullmann and Kirk-Othmer chapters named in the issue. They were not opened; scope notes come from the issue comments.
