---
stage: design-brief/v1
issue: 1188
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: out-of-taxonomy
family_note: composites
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
# Composite materials: compression-moulded glass-fibre polyester part (SMC)

**Unreviewed discovery brief for [#1188](https://github.com/ChemE-as-Code/process-library/issues/1188) under trackers [#174](https://github.com/ChemE-as-Code/process-library/issues/174) and [#306](https://github.com/ChemE-as-Code/process-library/issues/306).** Priority P3. No process ID is reserved. Calculation maturity and review: **not assessed**.

**Recommendation: model one tonne of trimmed, accepted parts pressed from sheet moulding compound (SMC).** SMC is a sheet of chopped glass fibre in a filled, thickened polyester paste. The plant makes the sheet, lets it mature, presses it hot and trims the part.

Numbers in brackets point to the [source register](#source-register). **ASSUMED** marks our own choices, *calculated* marks our arithmetic, and **OPEN** marks missing data.

**Main results, per tonne of accepted part:**

- **Feeds:** 306 kg of glass fibre, 348 kg of resin, 348 kg of calcium carbonate and 53 kg of thickener and additives (*calculated*, with an ASSUMED reject rate).
- **Styrene to the vent:** 2.3 kg (*calculated*). A US industry survey reports 2.2 kg [1, Table 16].
- **Electricity:** 1,594 kWh, the average of US plants in 2010 [1, Table 16].
- **Main gap:** the same survey reports 70 kg/t more material leaving than entering. No open plant balance closes.
- **Main upstream burden:** the resin, then the glass fibre. The library has no process that supplies either.

## Why this product

"Composite materials" is a class. The library already has briefs for two members: a [pultruded carbon/epoxy plank](892-carbon-fiber-composites.md) and [stir-cast aluminium with silicon carbide](1083-metal-matrix-composites.md). Glass fibre in a thermoset resin is the gap.

European tonnages for 2024 are from one market report [2, Table 1]. They count all thermoset composites of that process.

| Route | Europe, 2024 | Decision |
| --- | ---: | --- |
| **Sheet moulding compound, pressed** | 187 kt | **Selected.** Largest thermoset closed-mould route in the report, with an open recipe, conditions, energy and styrene factor |
| Bulk moulding compound, pressed or injected | 72 kt | Variant with the same feeds. Different mixer and shorter fibre |
| Hand lay-up and spray-up | 94 + 71 kt | Not selected: manual, and open moulds emit more styrene |
| Resin transfer moulding | 113 kt | Not selected: needs a fibre preform. No matching data set read |
| Filament winding | 56 kt | Not selected: pipes and tanks only. No matching data set read |
| Pultrusion | 48 kt | Already covered by the carbon-fibre brief |

**Deployment is verified for the route.** MEA makes its own sheet and presses it at Saint-Dié-des-Vosges, France [3, pp. 2–3]. Its output is **OPEN**. The recipe below comes from another project and has not been shown at that plant.

## Product and functional unit

**1,000 kg of trimmed, accepted parts at the plant gate, without packaging.**

| Property | Reference case | Basis |
| --- | --- | --- |
| Shape | Outer panel of a car tailgate, 2.75 mm nominal thickness | [4, p. 37] |
| Compound per part | 8.07 kg | [4, Table 9] |
| Glass fibre | **29 wt%, or 20 vol%** | Mass from [4, Table 9]; volume *calculated* below |
| Density | 1,810 kg/m³ | Declared for MEA's parts [3, p. 3] |
| Tensile strength | **OPEN** | No value found for this panel or its compound; see below |
| Elastic modulus | At least 7,500 N/mm² | Declared for MEA's parts [3, p. 3]; **ASSUMED** for this panel |
| Surface, dimensions, residual styrene | **OPEN** | Agreed with the buyer |

MEA's modulus and density belong to drainage and building parts, not to a car panel.

**Tensile strength is not an acceptance criterion yet.** Two published values are close, but neither fits:

- MEA declares a "tensile **bond** strength" of at least 115 N/mm² [3, p. 3]. Bond strength is a different property from the tensile strength of the material. The declaration names no test method, so we do not use the value.
- The tailgate project measured a mean of 96 MPa and a minimum of 80 MPa on four flat specimens [4, pp. 16–17]. They were a different grade with 35% glass, not the 29% panel compound. The value shows the order of magnitude only.

The limit must come from the buyer's specification or from tensile tests on specimens cut from the panel.

**From mass to volume.** ASSUMED densities in g/cm³ are glass 2.60, cured resin 1.20, calcium carbonate 2.71, magnesium oxide 3.58 and other additives 1.00. For 100 g without voids:

- Volume: 29/2.60 + 33/1.20 + 33/2.71 + 1/3.58 + 4/1.00 = 55.1 cm³
- Density: 100 / 55.1 = **1.81 g/cm³**
- Glass: 11.15 / 55.1 = **20.2 vol%**

The density agrees with MEA's value. The project's own grade is listed at 1.9 g/cm³ [4, p. 35], which would give 21.2 vol%.

## Boundary

| Item | Place |
| --- | --- |
| Glass roving, polyester resin in styrene, calcium carbonate | Purchased |
| Magnesium oxide thickener, peroxide initiator, release agent, low-profile additive | Purchased |
| Carrier film, packaging | Purchased; not in the balance |
| Paste mixing, sheet compounding, maturation, cutting, pressing, trimming, inspection | **Inside** |
| Vent collection | **Inside**. Treatment is **OPEN** |
| Making the fibre, resin and fillers | Outside |
| Bonding, painting, metal inserts, use and end of life | Outside |
| Trim, rejects and flash | Waste. Cured thermoset cannot be remelted |

There is no co-product. MEA names cement kilns as an outlet for clean SMC waste [3, p. 4].

```text
 resin, filler, additives --> [mix paste] --> styrene vent
                                   |
 glass roving --> [chop] --> [SMC line, carrier film] --> styrene vent
                                   |
                              [maturation]
                                   |
                        [cut and stack charge] --> used film
                                   |
                             [hot press] --> styrene vent, flash
                                   |
                           [trim, inspect] --> trim, rejects
                                   |
                            accepted parts
```

## Process conditions

| Step | Value | Source |
| --- | --- | --- |
| Compounding line | 20,000 lb/h (9.1 t/h) | [4, Table 9] |
| Maturation | About 4 days | [3, p. 3] |
| Pressing | 80 bar, 140–160 °C | [3, p. 3] |
| Time in the mould | 2–3 min; 120 s for the reference panel | [3, p. 3]; [4, Table 9] |
| Trimming | Water jet for the panel; deburring and drilling at MEA | [4, Table 9]; [3, p. 3] |

**Chemistry.** Magnesium oxide thickens the paste so that the sheet can be handled. In the hot mould a peroxide starts the reaction between styrene and the polyester. One SMC patent names *tert*-butyl perbenzoate as a typical initiator, at 0.5–2.5 parts per 100 parts of resin system [5, col. 7]. The US survey lists a methyl ethyl ketone peroxide initiator instead [1, Table 16]. The choice is **OPEN**.

**One press** makes 30 panels an hour at 120 s. At an ASSUMED 6,000 h/a and 85% uptime, it gives about 1,170 t/a of accepted parts (*calculated*). The compounding line could then feed about 37 such presses. Plant capacity is **OPEN**.

## Recipe

| Feed | wt% of compound | kg per functional unit |
| --- | ---: | ---: |
| Glass fibre | 29 | 305.7 |
| Unsaturated polyester resin, including styrene | 33 | 347.8 |
| Calcium carbonate | 33 | 347.8 |
| Magnesium oxide | 1 | 10.5 |
| Initiator, release agent and modifiers | 4 | 42.2 |
| **Total** | **100** | **1,054.0** |

Shares are from the outer panel in [4, Table 9]. Three points need care:

- **Resin type.** The report's life cycle study models a polyester, but the project text calls the same grade vinyl ester based [4, p. 35]. We take the polyester.
- **Additives.** The source labels the 4% "other solvents", but describes it as catalyst, release agent and modifiers. Its split is **OPEN**.
- **Styrene.** We take 35.5 wt% of the resin from the [polyester resin brief](1165-unsaturated-polyester-resin.md) (**ASSUMED** for SMC). The compound then holds 11.7 wt% styrene, or 123 kg per functional unit.

## Balance per tonne of accepted part

| Loss | Value | Basis |
| --- | --- | --- |
| Discard at the press | 1% of the charge | [4, Table 9] |
| Trim | 2% of the moulded part | [4, Table 9] |
| Rejected parts | 2% of trimmed parts | **ASSUMED**. No source for series production |
| Styrene at the press | 1.5% of the styrene in the compound | Industry emission standard [6, section 6.0] |
| Styrene at the compounding line | 1.2 kg per tonne of resin | US limit of 2.4 lb/ton for SMC manufacture [7, Table 5]. Used as the emission; "ton of resin" is **ASSUMED** |

| Output | kg |
| --- | ---: |
| **Accepted parts** | **1,000.0** |
| Rejected parts | 20.4 |
| Trim | 20.8 |
| Discard at the press | 10.5 |
| Styrene, press | 1.85 |
| Styrene, compounding | 0.42 |
| **Total** | **1,054.0** |

**Arithmetic.** Trimmed parts: 1,000 / 0.98 = 1,020.4. Moulded parts: 1,020.4 / 0.98 = 1,041.2. Compound to the press: 1,041.2 / (1 − 0.01 − 0.015 × 0.11715) = 1,053.6. Styrene at the line: 347.8 × 1.2 / 1,000 = 0.42.

The residual is **0.0 kg only because the feed is calculated from the losses**. Start-up waste, film, dust, other cure vapours and trimming water are left out and **OPEN**.

### Check against the plant survey

Table 16 of [1] averages US compression-moulding plants in 2010. Its product also contains 240 kg/t of aluminium trihydrate, and it does not say whether the compound is sheet or bulk.

| Survey, kg per tonne of part | Value |
| --- | ---: |
| Material inputs without boxes (*calculated* sum) | 1,028.3 |
| Parts | 1,000.0 |
| Solid waste and material sold for recycling | 95.7 |
| Styrene, other organics and dust | 2.7 |
| **Open residual, in minus out** | **−70.1** |

- **The survey does not close.** Adding the 27 kg of boxes still leaves −43 kg. Packaging or other plant waste in the waste line could explain it, but the report does not say.
- **Our waste lies between its two answers.** Its inputs allow only 26 kg of solid loss, its waste line shows 96 kg, and we have 52 kg.
- **Glass agrees.** 280 / 1,028.3 is 27 wt%, against 29 wt% here.
- **Styrene agrees.** 2.2 kg against our 2.27 kg. This is about 2.1% of the survey's styrene input (*calculated*, with 35.5% styrene in its resin) and 1.8% of ours. The older US factor for closed moulding is 1–3% [8, Table 4.4-2].

### Sensitivity

| Change | Feed, kg | Styrene lost, kg |
| --- | ---: | ---: |
| Base case | 1,054 | 2.27 |
| No rejected parts | 1,033 | 2.22 |
| 10 of 60 parts rejected, as in the project's trial of the inner panel [4, p. 61] | 1,240 | 2.67 |
| Trim 5% instead of 2% | 1,087 | 2.34 |
| Press styrene factor 1% or 3% | 1,053 or 1,056 | 1.65 or 4.13 |

The trial was a prototype run and does not represent a production line.

## Energy

**Use the survey value: 1,594 kWh of electricity and 7.9 m³ of natural gas per tonne of part** [1, Table 16]. It covers whole plants. The survey also lists 2.67 L of liquefied petroleum gas (LPG) and 0.24 L of diesel.

**Electricity is about 94% of the energy delivered to the plant, not 98%.** The survey's 98% counts primary energy: it includes the fuel burned in power stations, grid losses and the energy to supply each fuel [1, Table 18; method on p. 15]. All values are per tonne of part and *calculated*.

| Carrier | Delivered to the plant, GJ | Primary energy [1, Table 18], GJ |
| --- | ---: | ---: |
| Electricity | 5.74 | 18.12 |
| Natural gas | 0.30 | 0.33 |
| LPG | 0.07 | 0.08 |
| Diesel | 0.01 | 0.01 |
| **Total** | **6.12** | **18.54** |
| **Electricity share** | **94%** | **98%** |

- **Delivered:** 1 kWh is 3.6 MJ. Heating values are ASSUMED: 38 MJ/m³ for gas, 25.5 MJ/L for LPG and 38.7 MJ/L for diesel. With electricity and gas alone, the share is 95%.
- **Primary:** converted from million Btu per 1,000 lb, at 2.326 GJ/t each. The survey counts 3.16 MJ of primary energy per MJ of electricity delivered.
- **Which to use:** size plant utilities from the delivered column. Do not add the two columns or mix their shares.

The project's data give a split by step (*calculated*). It is a check and must not be added to the survey value.

| Step | Source value | kWh per tonne of part |
| --- | --- | ---: |
| Compounding | 0.06 kWh for 14.63 kg | 4 |
| Pressing | 7.3 kWh per 8.07 kg panel, on a 4,000 ton press | 953 |
| Water-jet trimming | 100 hp motor for 3 min, taken at full load | 487 |
| **Sum** | [4, Table 9] | **1,444** |

- **Trimming energy is corrected.** The source states 25.8 kWh for two parts in 6 min. That means 258 kW, but the motor is rated at 100 hp (75 kW), or 7.5 kWh. We use the rating.
- **Compounding looks too low.** It equals 37 kW for a 9.1 t/h line. Paste mixing, chillers and the maturation room are probably missing. Their energy is **OPEN**.
- **The close match to the survey is partly chance.** The parts, recipes and trimming methods differ.

**Production rate matters most.** The press averages 219 kW whatever the part weighs, if cycle and power stay the same (**ASSUMED**):

| Pressing case | kWh per tonne of part |
| --- | ---: |
| 8.07 kg per cycle, 120 s | 953 |
| 8.07 kg per cycle, 180 s | 1,430 |
| 4 kg per cycle, 120 s | 1,924 |
| 16 kg per cycle, 120 s | 481 |

Heating the compound by 125 °C needs only about 42 kWh/t, with an ASSUMED heat capacity of 1.2 kJ/(kg K). Most press energy therefore goes to hydraulics and to heat lost from the mould. Operating hours do not change these figures unless idle power is added, which is **OPEN**.

## Upstream burden

**Resin comes first and glass fibre second among the named feeds.** In the US survey, polyester resin takes 25% of the cradle-to-gate energy, glass fibre 15%, all other materials together 24% and the moulding plant's process energy 33% [1, Table 17]. These shares are also on the primary basis, so the 33% includes losses in power generation. MEA's declaration puts raw materials well above 70% of the potential impacts and names the resin as the most important [3, p. 7]. Our recipe holds more resin than the survey's, so its resin share should be higher.

**The library has no process that supplies the resin or the fibre.** It has only discovery briefs and screening data for them:

| Feed | Library status |
| --- | --- |
| Polyester resin | [#1165 brief](1165-unsaturated-polyester-resin.md) and the screening activity `unsaturated-polyester-resin` |
| Glass fibre | [#987 brief](987-glass-fibre.md) and the screening activity `glass-fibre-continuous`. That brief selects 6 mm chopped strand; an SMC line chops **roving**, so its winding step fits but its cutter does not |
| Epoxy resin | [#972 brief](972-epoxy-resins.md). Not used here; needed only for a vinyl ester grade |
| Calcium carbonate | [#1123 brief](1123-ground-calcium-carbonate.md) and the screening activity `calcium-carbonate-ground-limestone-filler` |
| Magnesium oxide | Screening activity `magnesium-oxide-magnesite-calcination`. The reactive grade for thickening is **OPEN** |
| Peroxide initiator | [#1663 brief](1663-organic-peroxides.md) |

## Library crosswalk

- [`styrene-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/styrene-1), [`maleic-anhydride-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/maleic-anhydride-1), [`phthalic-anhydride-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/phthalic-anhydride-1) and [`propylene-glycol-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/propylene-glycol-1) feed the resin, not this plant directly.
- **#1400, composite materials processing,** covers the same step. Use this brief there instead of opening a second SMC case.
- **#892 and #1083** share no feed with this plant.
- **Recycling** of cured parts by grinding or pyrolysis is a separate process and has no brief here.

## Hazards and emissions

| Hazard | What to control |
| --- | --- |
| Styrene vapour | US authorities list it as reasonably anticipated to be a human carcinogen [9]. Cover the paste tanks and extract air at the line and the press |
| Styrene loss from the sheet | US rules require a nylon-containing film around the SMC, and allow only one charge per press cycle to be uncovered [7, Table 4] |
| Peroxide initiator | Can decompose with heat. Store cool and apart from the resin. Limits depend on the grade and are **OPEN** |
| Matured or mixed compound | It already holds initiator. Control storage temperature and time |
| Hot press | Crushing and burns. Needs guarding and interlocks |
| Trim and dust | Glass and filler dust. Water-jet trimming moves it to the wastewater, whose load is **OPEN** |

Rows without a source are general engineering judgement.

## Open points

1. A plant balance that closes, with trim, rejects and start-up waste weighed separately.
2. Styrene content of the SMC paste, and measured emissions at the line and in maturation.
3. Metered electricity for the press, chillers, mixing and maturation, with idle load.
4. The additive split: initiator, release agent and low-profile additive.
5. Film use per tonne and its disposal.
6. Capacity and yearly hours of one named plant.
7. Tensile strength limit for the panel, with its test method.

**Recommended next step.** Build the polyester resin and glass-fibre processes first (#1165, #987), because they carry more of the burden than any gap here. Then ask an SMC moulder for one month of weighed inputs, waste and electricity. **Keep the issue at P3 until then.**

## Source register

Read on 2026-12-30. Only single facts are used, in our own words. No text, table or figure is reproduced. "Facts only" means that no licence to reproduce the source was found.

1. Franklin Associates for the American Composites Manufacturers Association, [*Life Cycle Inventory of Polymer Composites*](https://acmanet.org/wp-content/uploads/2025/03/ACMA-Life-Cycle-Inventory-2012.pdf), July 2012, printed pages: energy method (p. 15), chapter 4 (pp. 48–54), Table 16 (p. 50), Table 17 (p. 52), Table 18 (p. 54). Facts only.
2. E. Witten and V. Mathes, AVK, [*The European Composites Market 2024*](https://compositesuk.co.uk/wp-content/uploads/2021/12/AVK-European-Market-Report-for-2024.pdf), March 2025, Table 1 (p. 16) and section 4.1 (p. 18). Facts only.
3. MEA Group, [*SMC Products*](https://www.heinze.de/epd/pdf/smc-produkte/8361ffb2-8f8a-477a-bdd4-14ea54974f91), environmental product declaration EPD-MEA-20240245-IBI1-EN, Institut Bauen und Umwelt, 28 January 2025. PDF pages. It gives neither recipe shares nor plant energy. Facts only; its background database was not opened.
4. H. Mainka et al., Institute for Advanced Composites Manufacturing Innovation, [*Reduction of CO2 Emissions Through Lightweight Body Panels*](https://iacmi.org/wp-content/uploads/2021/08/3.7-Reduction-of-CO2-Emissions-Through-Lightweight-Body-Panel.pdf), project report 3.7 for the US Department of Energy, pp. 16–17, 35, 37, 61 and Table 9 (pp. 72–74). Approved for public release; facts only. Its impact results use ecoinvent and are not used here.
5. [US 5,290,854](https://patentimages.storage.googleapis.com/pdfs/US5290854.pdf), low-profile additives for SMC, column 7. Patent; facts only.
6. American Composites Manufacturers Association, ANSI/ACMA/ICPA UEF-1-2011a, *Estimating Emission Factors*, p. 12, read in the [State of Vermont permit file](https://anrweb.vt.gov/PubDocs/DEC/Air/Permits/2454.pdf). Copyright standard; one factor used as a fact.
7. US Code of Federal Regulations, [40 CFR part 63, subpart WWWW](https://www.govinfo.gov/content/pkg/CFR-2015-title40-vol13/pdf/CFR-2015-title40-vol13-part63-subpartWWWW.pdf), 2015 edition, Tables 4 and 5. Later amendments were not checked. US federal work, public domain.
8. US EPA, [AP-42, section 4.4](https://www.epa.gov/sites/default/files/2020-10/documents/c04s04.pdf), February 2007, Table 4.4-2 (p. 4.4-8). The closed-moulding factor is rated D and borrowed from marble casting. US federal work, public domain.
9. National Toxicology Program, [*Report on Carcinogens*, 15th edition: Styrene](https://ntp.niehs.nih.gov/sites/default/files/ntp/roc/content/profiles/styrene.pdf). US federal work.

**Classification only:** the Ullmann ([10.1002/14356007.a07_369.pub2](https://doi.org/10.1002/14356007.a07_369.pub2)) and Kirk-Othmer chapters named in the issue. They were not opened; scope notes come from the issue comment. **Not read:** a 2022 journal paper on [compression moulding energy](https://link.springer.com/article/10.1007/s40684-021-00412-w), whose site refused automated access. It is the best lead for metered press energy.
