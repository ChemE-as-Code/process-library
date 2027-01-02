---
stage: design-brief/v1
issue: 1002
author: claude
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: present
acceptance:
  brief:
    document: 1002-fluorine.md
    issue: 1002
    author: claude
  sha256: b681c4dde3433849f315ff0038da995f1295c7acd763431381144368ad160852
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Recommendation fixes a 100 t/a on-site plant and the Product table sets the functional
          unit at 1,000 kg of contained F2 at the plant outlet; the brief notes the application itself
          also states 415 kg/day (151 t/a) and a 150 t/a footprint and keeps the nominal 100 t/a.
      feeds:
        state: present
        evidence: Balance per tonne of fluorine gives 1,092.7 kg HF in (1,053.1 kg by reaction plus 39.6
          kg carried to the hydrogen scrubber) and 14.8 MWh DC (15.5 MWh grid); salt, anode and sodium
          fluoride make-up are named and marked OPEN, and nitrogen could reach 17.7 t/t if it alone diluted
          the hydrogen to 4 vol%.
      product_grade_state:
        state: present
        evidence: 'Product table: undiluted F2 gas, at least 99.0 vol% F2 and at most 0.2 vol% HF (the
          supplier''s technical grade, transfer to the on-site plant ASSUMED), delivered at about 1.5
          barg by double-walled pipe.'
      route:
        state: present
        evidence: Routes table selects medium-temperature cells on KF.2HF salt with on-site supply as
          the reference; central production, captive uranium/fluorochemical cells and a near-room-temperature
          ammonium fluoride salt are each named and rejected with a reason.
      boundary:
        state: present
        evidence: 'Process and boundary table gives In/Inside/Out/Outside: HF evaporation, cells, compression,
          HF removal and hydrogen scrubbing inside; HF manufacture, air separation, cylinder filling and
          all F2 uses outside.'
      assumptions:
        state: present
        evidence: 'Marked ASSUMED throughout: 10 V and 95 % current efficiency for the reference electricity,
          96 % rectifier, 7 vol% HF in both gases with the hydrogen side lost and the F2 side returned,
          no F2 loss, HF treated as single molecules.'
      comparison:
        state: present
        evidence: Links table compares the brief's 14.8 MWh DC / 15.5 MWh grid per tonne with the library's
          own sulfur-hexafluoride-from-sulfur-and-fluorine estimate of 14 kWh/kg (9.5 V, 95 %) and attributes
          the difference to voltage and rectifier; the electricity table also ranges 11.2 to 18.8 MWh/t
          over sourced cell data.
      target:
        state: present
        evidence: Priority recommendation states the mass balance and cell electricity are ready for a
          concept-stage model, to be built before the processes that consume F2, with points 1 to 3 settled
          before an inventory is published. This names the next output only as a concept-stage model and
          inventory, not a specific diagram or stream table.
    consistency:
      confirmed: true
      evidence: 'Recomputed: 1 t F2 = 26.318 kmol, 2x20.006 = 1,053.1 kg HF; H2 53.1 kg; 7 vol% carry-over
        39.6 kg; in and out both 1,092.7 kg. 2x96485/3600/37.997 = 1.4107 MWh per tonne per volt, so 10
        V at 95 % = 14.85 and /0.96 = 15.5 MWh. Splitting 2 HF at 272.7 kJ/mol HF = 2.83 V = 3.99 MWh/t,
        leaving 10.9 MWh (39 GJ, 124 kW at 100 t/a). Six 26-anode cells at 5,382 A and 95 % = 21.7 kg/h
        = 190 t/a, so the nominal 100 t/a is about half load as stated. 1,000/2.7 = 371 cylinders, 15,000
        t U to UF6 needs 2,394 t F2, 12 MAh at 91.7 % = 7.8 t F2, KF.2HF = 40.8 wt% HF, 39.6 kg HF needs
        73 kg Ca(OH)2 for 77 kg CaF2, 24 volumes of nitrogen = 17.7 t/t, isothermal compression 27 kWh
        and cooling 78 MJ all reproduce. The eight items agree.'
    sources:
      confirmed: false
      evidence: 'Confirmed: [1] six cells of 26 anodes, 100 t/a at 12 and 20 kg/h peak, 415 kg/day, the
        150 t/a footprint, 8-12 V, trap, towers and delivery; [3] cylinder limits; [4] Onsan test; [5]
        installed base and 1-5% HF; [6] Tricastin capacities; [7] cell sizes; [8] about 20 cells and the
        F2 price; [9] 6-8 vol% HF, 10 V, 90%; [10] second building in 2020; [11] 5,382 A and the voltage
        range; [13] voltages and efficiencies; [14]-[20] and [22] the listed limits, thresholds, classes
        and codes. Unreachable: [2] and [21], excluded by robots.txt. For [12] only the project page was
        read, which shows the licence but not the property values.'
    open:
    - 'Sources not read: [2] the Solvay brochure (robots.txt), which carries the reference purity of 99.0
      vol% F2 and 0.2 vol% HF, the supply model, the 28 bar cylinders and the 2 t HF tanks; [21] 40 CFR
      415 subpart AN (robots.txt), the discharge ban; [12] the chemicals package, whose page does not
      show the molar masses, formation enthalpy and heat capacity used. Needed: a reader who opens [2]
      and [21] and checks the [12] values in the package.'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Metered plant electricity, cell voltage and efficiency over anode life, and the refrigeration duty
      including HF condensation belong to a later inventory phase.
    - Nitrogen consumption, salt and anode make-up and the fate of the scrubber liquor are quantified
      only as bounds here and need plant data before an LCI.
    - Hazard and emission assessment is explicitly not attempted; the regulatory table is a screen, and
      a safety review belongs to a later phase.
---
# Fluorine: on-site electrolysis of hydrogen fluoride

[Issue #1002](https://github.com/ChemE-as-Code/process-library/issues/1002) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · priority P3

**Proposed brief, unreviewed.** Calculation maturity is not assessed and no process ID is reserved.

**Recommendation: model a 100 t/a on-site plant that electrolyses hydrogen fluoride (HF) in a molten potassium
fluoride salt and delivers purified fluorine gas (F₂) by pipe.** Solvay has described this plant in a patent
application and offers it as a 100 t/a module.

- **HF:** 1,053 kg per tonne of F₂ by stoichiometry. With an assumed loss through the hydrogen scrubber it is about 1,093 kg.
- **Electricity:** about **14.8 MWh of direct current per tonne**, or 15.5 MWh from the grid (*calculated* from an **ASSUMED** 10 V
  and 95% current efficiency). No metered plant figure was found.
- **Main gaps:** metered electricity, the fate of the HF carried out with the gases, nitrogen use, and salt and anode replacement.

Numbers in brackets refer to the [source register](#source-register). **ASSUMED** marks our own choices, *calculated*
marks our arithmetic, and **OPEN** marks what we could not source. Tonnes are metric. Granted patents are cited as
column:line and published applications by paragraph.

## Product

| Item | Reference case | Basis |
| --- | --- | --- |
| Product | Undiluted F₂ gas | [1, para. 0139] |
| Purity | At least 99.0 vol% F₂, at most 0.2 vol% HF | Solvay's technical grade [2, p. 9]. Applying it to the on-site plant is **ASSUMED** |
| Delivery | About 1.5 barg, by double-walled pipe to a flat-panel display factory | [1, para. 0145] |
| Supply model | A gas supplier's plant on the customer's site, delivered "over the fence" | [2, p. 8] |
| **Functional unit** | **1,000 kg of contained F₂ at the plant outlet** | Impurities are not counted |

The guaranteed purity of the gas from the on-site plant is **OPEN**. The electronic grade in the brochure is a mixture of 20% F₂ in
nitrogen, with limits of 500 ppm HF, 160 ppm CF₄ and 400 ppm O₂ by volume [2, p. 9].

**Main variant: cylinders.** Solvay fills pure F₂ at 28 bar [2, p. 9]. US rules allow at most 400 psig and 2.7 kg of F₂ per
cylinder [3], so one tonne needs at least 371 cylinders (*calculated*: 1,000 / 2.7 = 370.4, rounded up). Cylinder filling, blending with nitrogen and return of empties would
be added after the boundary below.

## Routes and demonstrated scale

| Route | Demonstrated scale | Decision |
| --- | --- | --- |
| **Medium-temperature cells, KF·2HF salt, on-site supply** | Solvay announced the test of a 100 t/a unit at Onsan, South Korea, in 2011 [4]. Linde reported over 30 generators in 11 countries by 2016, from 1 to more than 100 t/a each [5] | **Reference** |
| Same cells, central producer | Solvay makes electronic-grade F₂ at two sites, in Germany and South Korea [2, p. 7]. Tonnage **OPEN** | Cylinder variant |
| Same cells, captive in uranium conversion | Orano Tricastin, France: capacity 4,000 t/a of F₂, beside 15,000 t/a of uranium as UF₆ [6, p. 4]. Honeywell Metropolis, USA: 5, 6 and 15 kA cells [7, PDF p. 23] | Not selected. Largest scale found, but the F₂ is not sold as such |
| Same cells, captive in fluorochemicals | Pelchem, South Africa: about 20 cells in 2015 [8]. Cell size and tonnage **OPEN** | Not selected |
| Ammonium fluoride salt near room temperature | Proposed in patents [9, 2:36–48]. Industrial use **OPEN** | Not selected |

- **The Onsan source reports a planned test,** followed by installation at a customer. We found no confirmation of the installation or its output.
- **The Tricastin figures are capacities from a 2018 brochure.** The second F₂ building started in 2020 [10, p. 11].
  Turning 15,000 t of uranium from UF₄ into UF₆ needs 2,390 t of F₂ (*calculated*), so the stated F₂ capacity exceeds the minimum.
- **Metropolis also made liquid F₂** [7, PDF p. 9]. The cell list comes from the 2005 licence renewal report, and does not give the number of cells.

**Merchant or captive?** The reference case is neither a central merchant plant nor captive production. The F₂ is sold, but it is used next door.

## Process and boundary

| | Content |
| --- | --- |
| **In** | Anhydrous HF, make-up salt, carbon anodes, electricity, nitrogen (liquid and gas), scrubber water and alkali, sodium fluoride pellets |
| **Inside** | HF storage and evaporation, cells and rectifiers, cell cooling, dust removal, compression, HF removal, buffer storage, hydrogen scrubbing, F₂ destruction |
| **Out** | F₂ gas, hydrogen in nitrogen to air, dilute HF or spent scrubber liquor, spent salt, anodes and pellets, heat to air |
| **Outside** | HF production ([`hydrogen-fluoride-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hydrogen-fluoride-1)), air separation, cylinder filling, chamber cleaning, UF₆, SF₆ and other uses of F₂ |

The steps of the reference plant [1, paras. 0139–0145]:

1. HF is evaporated and fed to six cells with 26 anodes each. The salt is kept at 80–120 °C.
2. F₂ forms at the anodes and hydrogen at the cathodes: 2 HF → F₂ + H₂.
3. Water at 75–95 °C cools the cells. Colder water could freeze the salt [1, para. 0085].
4. The F₂ is freed of salt dust, cooled, and compressed to about 3.5 barg.
5. A trap at about −70 °C, cooled with nitrogen, condenses most of the HF. Two sodium fluoride towers take up the rest.
6. The towers are regenerated at 350–400 °C under nitrogen.
7. The hydrogen is washed with dilute HF and then water, diluted with nitrogen and released.

**Check of the plant size.** Another Solvay patent reports a 26-anode cell running at 5,382 A [11, 3:8–11]. Six such cells at 95%
current efficiency would make 21.7 kg/h, or 190 t/a (*calculated*). The application gives 12 kg/h on average and 20 kg/h at peak. So
the cells fit the peak rate, and the plant would run at a little over half load. The application is not consistent: it also gives 415 kg/day
[1, para. 0142], which is 151 t/a, and a footprint for a 150 t/a plant [1, para. 0128]. We use its nominal 100 t/a.

## Balance per tonne of fluorine

Molar masses are 20.006 (HF), 37.997 (F₂) and 2.016 g/mol (H₂) [12]. One tonne of F₂ is 26.318 kmol.

- HF used by the reaction: 2 × 26.318 × 20.006 = **1,053.1 kg**
- Hydrogen formed: 26.318 × 2.016 = **53.1 kg**

**HF carried out with the gases.** A 1979 patent gives 6–8 vol% HF in both gases [9, 2:20–23]. Linde gives 1–5% [5]. At 7 vol%, each gas
carries 26.318 × 0.07 / 0.93 × 20.006 = **39.6 kg of HF** per tonne of F₂. This treats HF as single molecules (**ASSUMED**).

**ASSUMED for the reference:** HF removed from the F₂ goes back to the cells, HF washed out of the hydrogen is lost, and no F₂ is lost.

| kg per t F₂, *calculated* | In | Out |
| --- | ---: | ---: |
| HF | 1,092.7 | |
| F₂ | | 1,000.0 |
| Hydrogen, before dilution | | 53.1 |
| HF to the hydrogen scrubber | | 39.6 |
| **Total** | **1,092.7** | **1,092.7** |

**Residual: 0.0 kg, by construction**, because the feed is set from the outputs. It checks the arithmetic, not a plant.

| HF case, *calculated* | HF feed, kg per t F₂ |
| --- | ---: |
| No losses | 1,053 |
| 1 vol% HF in the gases, hydrogen side lost | 1,058 |
| **Reference: 7 vol%, hydrogen side lost** | **1,093** |
| 7 vol%, both sides lost | 1,132 |

Current efficiency does not change these figures if the lost F₂ and hydrogen recombine to HF inside the cell (**ASSUMED**). It does change the electricity.

**Salt, anodes and pellets are OPEN.**

- KF·2HF holds 40.8 wt% HF (*calculated*). Tested cells held 39.7–42.0% [13, pp. 10–11]. The reaction uses no potassium fluoride, so make-up
  covers only dust and discarded salt. We found no amount, and also no salt inventory per cell.
- A 1955 US report says carbon anodes are not measurably consumed, even after long use [13, p. 9]. Anodes do break, and breakage can make CF₄ [11, 2:17–20].
  One cell was removed after 12 million Ah [13, p. 11]. At its measured 91.7% efficiency that is about 7.8 t of F₂ (*calculated*).

## Electricity

### Cells

Two electrons are needed per F₂ molecule: 2 × 96,485 / 3,600 / 37.997 = 1.4107 Ah/g, or **1.4107 MWh per tonne for each volt**.

**Electricity = 1.4107 × voltage / current efficiency.**

| Source | Voltage | Current efficiency |
| --- | --- | --- |
| Three normal new cells at 3,560–4,000 A, K-25 plant, 1955 [13, p. 10] | 7.8–9.5 V | 94.5–98.2% |
| Industrial cell described in a 1979 patent [9, 2:24–26] | About 10 V | About 90% |
| Reference plant [1, para. 0139] | 8–12 V | Not given |
| Usual practice, Solvay [11, 1:20–21] | 8 to 10 or 11 V | Not given |

| Case, *calculated* | Voltage | Efficiency | MWh DC per t F₂ |
| --- | ---: | ---: | ---: |
| Best normal cell at 4,000 A (run 5) | 7.8 | 98.2% | 11.2 |
| Highest of the normal cells above 3,500 A (run 9) | 9.5 | 97.0% | 13.8 |
| **Reference** | **10 (ASSUMED)** | **95% (ASSUMED)** | **14.8** |
| 1979 patent | 10 | 90% | 15.7 |
| Unfavourable | 12 | 90% | 18.8 |

- **Rectifier:** 96% efficiency is **ASSUMED**, which gives 14.85 / 0.96 = **15.5 MWh of grid electricity per tonne**.
- **Broken anodes cost a lot.** A failed cell with 21 broken anodes needed 16–17 V at 77.5% efficiency [13, p. 11]. That is about 30 MWh/t.
- **Load matters.** In the same tests a cell fell from 9.3 V at 4,000 A to 6.0 V at 970 A [13, p. 10]. A plant at half load should need less.

### Heat to remove

Splitting gaseous HF at 25 °C takes 272.7 kJ/mol [12], equal to 2.83 V or 3.99 MWh per tonne of F₂. The rest of the DC power becomes heat:
14.85 − 3.99 = **10.9 MWh per tonne, or 39 GJ** (*calculated*). For 100 t/a this is an average of 124 kW. The estimate leaves out warming
the feed and gases, and the heat of dissolving HF in the salt. The heat leaves at 75–95 °C, through a dry cooler in the reference plant [1, para. 0085].

### Purification and hydrogen dilution

| Duty per t F₂ | Estimate | Basis |
| --- | ---: | --- |
| Compression to 3.5 barg | 54 kWh | *Calculated*: 27 kWh for ideal isothermal work at 25 °C, 50% efficiency **ASSUMED** |
| Cooling F₂ from 25 to −70 °C | 78 MJ | *Calculated* with 31.3 J/(mol K) [12] |
| Condensing the HF | **OPEN** | HF vapour forms clusters, so a simple latent heat would mislead |
| Liquid nitrogen for the trap | **OPEN** | |
| Regenerating the towers, cell heating at standstill, pumps, fans | **OPEN** | |

**Nitrogen could be a large hidden input.** Linde says it dilutes the hydrogen to below 4 vol% but does not name the gas [5]. Solvay dilutes with nitrogen
[1, para. 0141], or more generally with inert gas [11, 11:38–39], but gives no ratio. If nitrogen alone brought the hydrogen to 4 vol%, it would take 24 volumes per volume, or **17.7 t of nitrogen per tonne of
F₂** (*calculated*). The real practice must be settled before any inventory.

## Hydrogen: decision

**In the reference case hydrogen is an emission, not a product.** Both Solvay and Linde release it after washing and dilution [1, para. 0141; 5]. The F₂
therefore carries the whole burden (`single-output` in the [system model](../system-model.md)), and no credit is given.

If a plant sells or uses the hydrogen, it becomes a co-product. F₂ has no heating value, so allocation by energy content does not apply. The system model then
allocates by price if the prices per kg differ by more than a factor of five, and by mass otherwise. A 2015 paper gives 15–20 US$/kg for F₂ [8].
A matching hydrogen price is **OPEN**. The 53 kg of hydrogen holds about 1.8 MWh (*calculated*, lower heating value), or roughly 11% of the grid electricity of the cells.

## Emissions, wastes and hazards

**Not assessed.** This is not a safety review. The hazard and emission rules below are US regulations, cited as examples of what applies.
Rules elsewhere were not checked. Amounts released are **OPEN** unless stated.

| Topic | What the regulation says |
| --- | --- |
| Worker exposure | 8-hour limits of 0.1 ppm for F₂ and 3 ppm for HF [14] |
| Process safety | F₂ and anhydrous HF are listed as highly hazardous chemicals, each with a threshold of 1,000 lb (454 kg) [15] |
| Accidental release | F₂ and HF are listed as toxic substances, each with a threshold of 1,000 lb [16] |
| F₂ in transport | Toxic gas, also oxidising and corrosive. Forbidden on aircraft [17] |
| HF in transport | Corrosive, also toxic [17] |
| Hydrogen in transport | Flammable gas [17] |
| Hydrogen near F₂ | Flammable gases may not share a road vehicle with toxic gases of hazard zone A, which includes F₂ [17; 18] |
| HF to air | HF is a listed hazardous air pollutant [19] |
| CF₄ to air | Listed greenhouse gas with a 100-year warming potential of 7,390 [20] |
| Wastewater | Plants that make F₂ by HF electrolysis may not discharge process wastewater pollutants to navigable waters [21] |
| Discarded chemicals | Discarded unused F₂ and HF are listed hazardous wastes, P056 and U134 [22] |

What this means for the reference plant:

- **HF storage.** The brochure mentions HF tanks of 2 t [2, p. 8]. One full tank exceeds the 1,000 lb threshold in both lists [15; 16].
- **Hydrogen and F₂** leave the same cell. Partitions that dip into the salt keep them apart [9, 2:5–17].
- **Scrubber liquor.** The US discharge ban [21] means that the outlet of the hydrogen scrubber must be modelled, not assumed to go to the sewer. If the 39.6 kg of HF
  were neutralised with lime, it would take 73 kg of Ca(OH)₂ and give 77 kg of CaF₂ (*calculated*). The real outlet, and its waste class, are **OPEN**.
- **Off-spec F₂** is destroyed with potassium hydroxide and thiosulfate [1, para. 0145]. The amount is **OPEN**.
- **CF₄** can form when a carbon anode breaks or burns [11, 2:17–20]. The amount is **OPEN**.

## Links to the library

| Entry | Relation |
| --- | --- |
| `hydrogen-fluoride-1` | Feed |
| `asu-1` | Possible source of nitrogen |
| `sulfur-hexafluoride-from-sulfur-and-fluorine` in `lci/open/inorganics-gases-fertilisers.yaml` | Contains its own F₂ estimate: 14 kWh/kg from an assumed 9.5 V and 95%. Our reference gives 14.8 DC and 15.5 from the grid. The difference is the voltage and the rectifier |
| [#1166](https://github.com/ChemE-as-Code/process-library/issues/1166), uranium conversion | Uses F₂ made on site |
| [#1122](https://github.com/ChemE-as-Code/process-library/issues/1122), specialty fluorinated gases | Uses F₂ |
| [#1003](https://github.com/ChemE-as-Code/process-library/issues/1003), fluorine compounds | Related topic |

No library data were changed.

## Open points

1. Metered electricity per tonne for a whole plant, and the voltage and efficiency of present-day cells over their life.
2. HF content of both gases, how much HF returns to the cells, and what happens to the scrubber liquid.
3. How the hydrogen is diluted, and how much nitrogen the plant uses in total.
4. Salt inventory and make-up, and the life of anodes and sodium fluoride pellets.
5. Purity guaranteed at the outlet of an on-site plant.
6. Whether the 100 t/a unit was installed, where, and its real output.
7. Losses of F₂ and releases of CF₄, F₂ and HF.
8. Refrigeration duty, including HF condensation.

## Priority recommendation

**Keep P3, but do it before the processes that use F₂.** Uranium conversion, SF₆ and other fluorinated gases need the same cell section, so one
sourced model would replace separate estimates. The mass balance and cell electricity are ready for a concept-stage model. Points 1 to 3 should be settled before an
inventory is published. For uranium conversion, the captive plant should be a scaled variant, because it may skip the deep purification (**ASSUMED**).

## Source register

Read on 2026-12-29. All facts are restated in our own form. Patent status and freedom to operate were not checked.

| No. | Source | Used for | Reuse terms |
| ---: | --- | --- | --- |
| 1 | Morelle, P. et al., [US 2013/0175161 A1](https://patents.google.com/patent/US20130175161A1/en), Plant for fluorine production and a process using it, Solvay SA, 11 July 2013 | Reference plant | US patent text. Facts only |
| 2 | Solvay Special Chemicals, [Elemental Fluorine](https://www.solvay.com/sites/g/files/srpend221/files/2018-07/Elemental%20Fluorine%20product%20information_0.pdf), product brochure, undated (posted 2018), the brochure named in the issue | Grades, supply forms, sites | No open licence. Single facts, producer's statements |
| 3 | [49 CFR 173.302a(f)](https://www.govinfo.gov/content/pkg/CFR-2023-title49-vol2/xml/CFR-2023-title49-vol2-sec173-302a.xml), 2023 edition | Cylinder limits | US government work |
| 4 | PROCESS Worldwide, [New On-Site Fluorine Gas Production](https://www.process-worldwide.com/new-onsite-fluorine-gas-production-a-328240/), 26 August 2011 | Onsan test unit | All rights reserved. Single fact |
| 5 | Stockman, P. (Linde Electronics), [On-site generated fluorine](https://siliconsemiconductor.net/article/99265/On-site_generated_fluorine_effective_safe_and_reliable_source_of_fluorine_for_electronics_for_over_15_years), Silicon Semiconductor, 27 April 2016 | Installed generators, HF in gases, hydrogen handling | All rights reserved. Single facts, producer's statements |
| 6 | Orano, [Tricastin site brochure](https://cdn.orano.group/orano/docs/default-source/orano-doc/expertises/tour-des-implantations/tricastin-conversion-chimie-enrichissement/orano-plaquette-tricastin409671654.pdf?sfvrsn=54d6c06f_6), August 2018 (in French) | F₂ and UF₆ capacity | No open licence. Single facts |
| 7 | Honeywell Specialty Materials, [Environmental Report, renewal of licence SUB-526, Metropolis Works](https://www.grandcanyontrust.org/sites/default/files/WhiteMesaAlternateFeeds/AlliedSignal/2005_05_25_Envtl_Report_Renew_of_Lic_SUB-526_Metropolis_Works.pdf), May 2005 | Cell sizes, liquid F₂ | Licensee's filing to the US NRC. Single facts |
| 8 | Crouse, P. L., Fluorine: A key enabling element in the nuclear fuel cycle, J. S. Afr. Inst. Min. Metall. 115 (2015), [doi:10.17159/2411-9717/2015/v115n10a5](https://doi.org/10.17159/2411-9717/2015/v115n10a5) | Pelchem cells, F₂ price | Open access. Licence not checked, single facts |
| 9 | Faron, R. and Cathala, A., [US 4,139,447](https://patents.google.com/patent/US4139447A/en), Electrolyzer for industrial production of fluorine, Produits Chimiques Ugine Kuhlmann, 13 February 1979 | Conventional cell: voltage, efficiency, HF in gases | As [1] |
| 10 | Orano, [Tricastin site information report](https://cdn.orano.group/orano/docs/default-source/orano-doc/groupe/publications-reference/tricastin---malv%C3%A9si-2023/orano-tricastin_tsn_2023.pdf), 2023 (in French), PDF page | Second F₂ building | No open licence. Single fact |
| 11 | Morelle, P. et al., [US 9,353,450 B2](https://patents.google.com/patent/US9353450B2/en), Electrolyzer apparatus, Solvay SA, 31 May 2016 | Cell current, voltage range, CF₄ from broken anodes | As [1] |
| 12 | Bell, C. and contributors, [`chemicals` 1.5.2](https://github.com/CalebBell/chemicals) | Molar masses, enthalpy of formation of HF, heat capacity of F₂ | MIT |
| 13 | Katz, S. et al., [The current efficiency of medium temperature fluorine cells, K-1213](https://www.osti.gov/servlets/purl/4395755), K-25 Plant, Oak Ridge, 11 May 1955 | Measured voltage and efficiency, anode life | Report under a US government contract, public on OSTI. No open licence stated. Single facts |
| 14 | [29 CFR 1910.1000](https://www.govinfo.gov/content/pkg/CFR-2023-title29-vol6/xml/CFR-2023-title29-vol6-sec1910-1000.xml), Tables Z-1 and Z-2, 2023 edition | Exposure limits | US government work |
| 15 | [29 CFR 1910.119](https://www.govinfo.gov/content/pkg/CFR-2023-title29-vol5/xml/CFR-2023-title29-vol5-sec1910-119.xml), Appendix A, 2023 edition | Threshold quantities | US government work |
| 16 | [40 CFR 68.130](https://www.govinfo.gov/content/pkg/CFR-2023-title40-vol17/xml/CFR-2023-title40-vol17-sec68-130.xml), 2023 edition | Threshold quantities | US government work |
| 17 | [49 CFR 172.101](https://www.govinfo.gov/content/pkg/CFR-2023-title49-vol2/xml/CFR-2023-title49-vol2-sec172-101.xml), Hazardous Materials Table, 2023 edition. Hazard zone A follows from special provision 1 in the F₂ entry | Transport classes of F₂ (UN1045), HF (UN1052) and hydrogen (UN1049) | US government work |
| 18 | [49 CFR 177.848](https://www.govinfo.gov/content/pkg/CFR-2023-title49-vol2/xml/CFR-2023-title49-vol2-sec177-848.xml), segregation table, 2023 edition | Separation of flammable and toxic gases | US government work |
| 19 | [42 U.S.C. 7412(b)(1)](https://www.govinfo.gov/content/pkg/USCODE-2022-title42/html/USCODE-2022-title42-chap85-subchapI-partA-sec7412.htm), 2022 edition | HF as hazardous air pollutant | US government work |
| 20 | [40 CFR part 98, subpart A](https://www.govinfo.gov/content/pkg/CFR-2023-title40-vol23/xml/CFR-2023-title40-vol23-part98-subpartA.xml), Table A-1, 2023 edition | Warming potential of CF₄ | US government work |
| 21 | [40 CFR part 415, subpart AN](https://www.ecfr.gov/current/title-40/chapter-I/subchapter-N/part-415/subpart-AN), §§ 415.400–415.406, text of 1 July 2023 | Wastewater from F₂ production | US government work |
| 22 | [40 CFR 261.33](https://www.govinfo.gov/content/pkg/CFR-2023-title40-vol28/xml/CFR-2023-title40-vol28-sec261-33.xml), 2023 edition | Waste codes | US government work |

The Ullmann and Kirk-Othmer chapters named in the issue were not read, and no value was taken from them. The issue thread's summary of the Ullmann chapter was used only
as a pointer to topics.
