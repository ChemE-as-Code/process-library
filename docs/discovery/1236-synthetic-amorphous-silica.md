---
stage: design-brief/v1
issue: 1236
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: inorganic-chemicals
family_note: ''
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
# Synthetic amorphous silica: precipitated silica, 125 m²/g

**Unreviewed discovery brief for [#1236](https://github.com/ChemE-as-Code/process-library/issues/1236) under trackers [#174](https://github.com/ChemE-as-Code/process-library/issues/174) and [#306](https://github.com/ChemE-as-Code/process-library/issues/306).** Priority P3. No process ID is reserved. Calculation maturity: **not assessed**.

**Recommendation: model precipitated silica with a BET surface area of 125 m²/g, made in batches from sodium silicate solution and sulfuric acid, then filtered, washed, flash dried and granulated.** It is a rubber filler. The other large route, fumed silica, already has its own brief ([#1097](1097-nanostructured-materials.md)).

Numbers in brackets point to the [source register](#source-register). Patent locations are page:line. **ASSUMED** marks our own choices, *calculated* marks our arithmetic, and **OPEN** marks missing data.

**Main results, per tonne of product as sold (5.7% moisture), all *calculated*:**

- **Feeds:** 3.36 t of sodium silicate solution, 0.446 t of 96% sulfuric acid and about 40 m³ of water.
- **Waste:** 0.61 t of dissolved sodium sulfate, in about 39 m³ of dilute wastewater.
- **Drying:** 3.1 t of water to evaporate. This sets the energy demand.
- **Fuel:** about 12.0 GJ. A real plant used about 9.4 GJ of gas for its whole site [4], so our case is probably somewhat high.
- **Main gap:** the cake solids, the fuel use and the wash water have not been measured together on one plant.

## Which silica

| | Precipitated silica | Fumed (pyrogenic) silica |
| --- | --- | --- |
| Silicon feed | Sodium silicate solution | Silicon tetrachloride or methyltrichlorosilane |
| Reaction | Neutralisation with sulfuric acid in water at 76–90 °C [2] | Hydrolysis in a hydrogen–air flame at 1,200–1,600 °C [1, p. 262] |
| Co-product or waste | Sodium sulfate in wastewater, 0.61 t/t | Hydrogen chloride. **Formed:** 2.44 t/t from silicon tetrachloride or 1.80 t/t from methyltrichlorosilane. **Recovered:** 2.37 t/t in the silicon tetrachloride case, at 97% recovery, with the other 3% assumed to go to a caustic scrubber; not calculated for methyltrichlorosilane ([#1097](1097-nanostructured-materials.md)) |
| Main energy use | Drying the filter cake | Hydrogen fuel, silane evaporation, HCl recovery |
| Typical total energy | 15–24 GJ/t, silica gel included [1, Table 5.11, p. 275] | 15–18 GJ/t [1, Table 5.6, p. 273] |
| Typical purity | Above 95% SiO₂ [1, Table 5.2, p. 258] | Above 99.8% SiO₂ [1, Table 5.1, p. 258] |
| EU-15 output in 2000 | 285,500 t [1, Table 5.3, p. 259] | 72,000 t [1, Table 5.3, p. 259] |
| Decision | **Selected** | Leave to #1097 |

Precipitated silica is selected for three reasons:

1. It has the larger output, and no brief covers it yet.
2. One patent example gives feeds, temperatures, cake solids, moisture and surface area for the same product, made in a vessel of about 90 m³ [2].
3. A US energy audit gives output, electricity and gas for a real precipitated silica plant [4].

**Not covered here:**

| Material | Where it belongs |
| --- | --- |
| Silica gel and colloidal silica | Later variants on the same silicate feed |
| Diatomite, a mined silica | [#1528](1528-diatomite.md) |
| Fused silica, a glass | [#1363](https://github.com/ChemE-as-Code/process-library/issues/1363) |
| Aerogels | [#831](831-aerogels.md) |
| Dental abrasive silica | [#1638](1638-toothpaste.md) buys it. It needs its own grade data and must not be taken from this case |

**Evidence that the route is used:**

- **Warrington, UK (PQ Silicas):** the 2017 permit describes sodium silicate and sulfuric acid reacting in two-stage batch reactors, then filtration, washing, ring drying, milling and classification [5, PDF pp. 3 and 16]. Capacity is not stated.
- **Illinois, US:** 77,161,792 lb of precipitated silica a year, or 35,000 t [4]. The record does not name the company or its feeds.
- **Expansions:** 20,000 t at Evonik's Chester site in Pennsylvania in 2014 [6], and 14,000 t/a announced for Huber's site in Tennessee [7].

None of these sources shows our exact grade, dryer and granulation together. The issue's deployment flag therefore stays **unverified**.

## Product and functional unit

**1,000 kg of granulated precipitated silica as sold, at the plant gate, without packaging.**

| Property | Value | Method and source |
| --- | --- | --- |
| BET surface area (nitrogen) | **125 m²/g** | ISO 5794-1, Annex D [2, 19:11 and 10:42–45] |
| CTAB surface area (outer surface only) | 113 m²/g | [2, 19:13] |
| Oil absorption (DBP) | 244 g per 100 g | [2, 19:14] |
| Moisture | **5.7%** | Loss after 2 h at 105 °C, ISO 787-2 [2, 19:7 and 10:39] |
| pH / conductivity | 7.2 / 400 µS/cm | In water at 5% and 4% [2, 19:9–10] |
| Form | Granules from a roll press | [2, 17:55–18:3] |
| SiO₂, dry basis | 95.5% | **ASSUMED**, see below |

**Commercial match.** Evonik sells ULTRASIL® VN 2 GR with 130 m²/g BET and 125 m²/g CTAB, and ULTRASIL® 5000 GR with 115 and 110. Both are granules with a typical drying loss of 5.5% [3, p. 2]. The patent product falls between them in BET area. Treating it as a saleable grade of this family is **ASSUMED**.

**Composition of the dry product, ASSUMED:** 95.5% SiO₂, 3.5% bound water and 1.0% Na₂SO₄. The European reference document gives an ignition loss of 2–10%, above 95% SiO₂ and 0.2–3.0% sulfate as SO₃ [1, pp. 257–258]. Bound water stays in the solid at 105 °C and leaves only on ignition.

## Boundary

| Item | Place |
| --- | --- |
| Sodium silicate solution | Purchased. Production is in the [sodium silicate brief, #1158](1158-sodium-silicate.md) |
| Sulfuric acid, natural gas, electricity, raw water | Purchased |
| Storage, precipitation, filter press and washing | **Inside** |
| Flash dryer with gas burner, bag filter | **Inside** |
| Roll granulation, sieving, silo and loading | **Inside** |
| Steam boiler | **Inside** |
| Wastewater settling and pH correction | **Inside**. Sludge handling OPEN |
| Treated wastewater with sodium sulfate | Leaves as waste. No sulfate recovery |
| Off-specification material, packaging, sludge disposal | Outside. Quantities below |
| Silane treatment, rubber mixing | Outside |

**Sodium sulfate is a waste in this case, not a product.** At about 16 g/L it is very dilute. The reference document says that recovery is generally not economic [1, pp. 270 and 287].

## Route

Steps 1 to 5 follow Example 1 of [2] (17:36–55). The other examples in that patent use smaller vessels.

1. **Fill.** Charge 41.6 m³ of water and 4.4 m³ of silicate solution (density 1.348 kg/L, 27.0% SiO₂, 8.05% Na₂O).
2. **First precipitation.** At 76 °C, add 9.13 m³/h of silicate for 41 min together with about 680 L/h of 96% sulfuric acid. Then stir for 60 min at 78 °C.
3. **Second precipitation.** Add 12.50 m³/h of silicate for 46 min with about 930 L/h of acid. The batch reaches 81 °C.
4. **Finish.** Add acid to pH 9, heat to 90 °C with open steam in 20 min and stir for 60 min. Then add acid to pH 3.9.
5. **Filter and wash** in a membrane filter press, to a cake with **23% solids**.
6. **Dry** in a spin flash dryer [2, 17:55]. Collect the powder in a bag filter.
7. **Granulate** between rolls, break, and sieve at 1.2 mm. Fines return to the press [2, 17:55–18:3].

**Batch size, *calculated*:** total silicate is 4.4 + 9.13 × 41/60 + 12.50 × 46/60 = 20.22 m³, or 27.26 t. It holds 7.36 t of SiO₂ and gives about **8.1 t of product**. The final slurry holds about 115 g of SiO₂ per litre, within the usual 50–200 g/L solids [1, p. 266].

**Proposed size: 35,000 t/a over 8,520 h, or 4.1 t/h**, the output and hours of the audited plant [4]. This is about 4,300 batches a year, one every 2.0 h. The steps above take about 4.6 h, if the remaining acid is added at 930 L/h. Filling, emptying and cleaning come on top. Three vessels would allow 5.9 h per batch (**ASSUMED** layout).

## Mass balance

**Na₂O·nSiO₂ + H₂SO₄ → n SiO₂ + Na₂SO₄ + H₂O**

For this silicate, *n* = (27.0/60.084) / (8.05/61.979) = 3.46. Molar masses in g/mol [8]: SiO₂ 60.084, Na₂O 61.979, H₂SO₄ 98.078, Na₂SO₄ 142.042, H₂O 18.015.

**Basis:**

- Silicate reacts completely, with exactly one mole of acid per mole of Na₂O (**ASSUMED**; checked below).
- Lost solids: 6.6 kg/t in wastewater [1, p. 277] and 0.7 kg/t as dust after the filter of a fast dryer [1, Table 5.14, p. 276]. We ASSUME that these are dry solids with the composition of the product.
- Total water: 40 m³/t [1, Table 5.10, p. 275], counted as 40,000 kg. We ASSUME that it includes condensed steam.
- Water per batch: 41.6 m³ for 27.26 t of silicate, counted as 1,000 kg/m³ (**ASSUMED**).

**Main steps:**

- SiO₂ in product: 1,000 × 0.943 × 0.955 = 900.6 kg. With losses: 907.5 kg.
- Silicate solution: 907.5 / 0.270 = 3,361.2 kg. It brings 270.6 kg, or 4.366 kmol, of Na₂O.
- Acid: 4.366 × 98.078 = 428.2 kg, or 446.0 kg at 96%.
- Sodium sulfate formed: 4.366 × 142.042 = 620.1 kg. Of this, 9.5 kg stays with product and lost solids.
- Filter cake: 943.7 / 0.23 = 4,103 kg. Water evaporated: 4,103.0 − 943.7 − 57.0 = 3,102.3 kg.

| kg per tonne as sold | In | Out |
| --- | ---: | ---: |
| Sodium silicate solution | 3,361.2 | |
| Sulfuric acid, 96% | 446.0 | |
| Water: 5,129.5 for the batch, 34,870.5 for washing and other uses | 40,000.0 | |
| Product: 900.6 SiO₂, 33.0 bound water, 9.4 Na₂SO₄, 57.0 moisture | | 1,000.0 |
| Water vapour from the dryer | | 3,102.3 |
| Dust after the filter | | 0.7 |
| Suspended solids in wastewater | | 6.6 |
| Sodium sulfate in wastewater | | 610.6 |
| Water in wastewater | | 39,087.0 |
| **Total** | **43,807.3** | **43,807.3** |

Rounded lines may differ from the totals by 0.1 kg.

| Element, kg | In | Out | Residual |
| --- | ---: | ---: | ---: |
| Si | 424.21 | 424.21 | 0.00 |
| Na | 200.73 | 200.73 | 0.00 |
| S | 139.99 | 139.99 | 0.00 |
| H | 4,731.02 | 4,731.02 | 0.00 |

Oxygen follows from the total mass and the four elements. **The balance closes by construction:** silicate is found from the product, acid from the reaction, and wastewater by difference. It is not a plant measurement.

### Checks against other data

- **Acid demand.** A second patent makes 170 m²/g silica from 400 L of silicate and about 527 L of dilute acid [9, 10:27–41]. Our calculation gives 43.0 kg of H₂SO₄ needed for the alkali and 42.0 kg used, a ratio of 0.98. The acid strength (7.6%) comes from its printed density of 1.050 with the density model in [8]. This supports the 1:1 assumption.
- **Acid rates in the main patent.** By the end of step 3, the printed "about" rates deliver 2.07 t of H₂SO₄ per batch, 60% of the 3.47 t we calculate. The rest is added in step 4, but the patent does not give that amount. Example 1 therefore does not confirm the acid total.
- **Wastewater.** 39 m³/t lies within the range of 21–46 m³/t, average 35 [1, Table 5.13, p. 275].
- **Sulfate.** 610.6 kg of Na₂SO₄ is 413 kg of SO₄. The reference document gives up to 588 kg/t [1, p. 277].

**Not in the balance:** dissolved silica in the wastewater. At 100 mg/L (**ASSUMED**) it would be 4 kg/t, similar to the other losses. The real value is **OPEN**.

## Energy

Heat demand per tonne as sold. Water and steam enthalpies come from [8]. Fuel uses the lower heating value (LHV).

| Step | Heat, GJ | Basis |
| --- | ---: | --- |
| Evaporate 3,102 kg of water and warm the solids | 7.93 | Cake at 40 °C, vapour and solids leave at 110 °C, solids 1.0 kJ/(kg K): **ASSUMED** |
| **Dryer fuel** | **10.14** | 7.93 / 0.782. Gas enters at 450 °C and leaves at 110 °C, air at 15 °C: **ASSUMED**, so (450 − 110) / (450 − 15) |
| Heat the batch water from 15 to 76 °C | 1.31 | 5,129.5 kg. No heat recovery and all condensate returned: **ASSUMED** |
| Open steam, 81 to 90 °C | 0.35 | 128 kg of steam at 6 bar, on boiler heat with feedwater at 15 °C. Slurry 8,937 kg at 3.8 kJ/(kg K): **ASSUMED** |
| **Boiler fuel** | **1.84** | (1.31 + 0.35) / 0.90, boiler efficiency **ASSUMED** |
| **Total fuel** | **11.98** | *Calculated* |

Heat from diluting and neutralising the acid is not credited. It would lower the steam demand. Its size is **OPEN**.

**Electricity: 349 kWh/t for the whole site**, *calculated* from 12,216,000 kWh and 35,000 t at the audited plant [4]. The split between pumps, stirrers, press, fans and granulation is **OPEN**. Milling needs extra energy, but our granulated grade is not milled.

### Is this realistic?

| Source | Fuel, GJ/t | Electricity, GJ/t | Total, GJ/t |
| --- | ---: | ---: | ---: |
| This brief | 12.0 | 1.26 (from [4]) | 13.2 |
| Audited plant, Illinois, 2005 [4] | 9.4 | 1.26 | 10.6 |
| European reference document [1, Table 5.11, p. 275] | – | – | 15–24 |

- The audit reports 344,493 MMBtu of gas, or 10.4 GJ/t. We read this as higher heating value and divide by 1.108 (**ASSUMED**) to get 9.4.
- **Our fuel figure is 28% above the audited plant.** With our other assumptions, that plant would need a cake of about 29% solids to match. Heat recovery or another grade could also explain the gap. The audit gives neither.
- The European range also covers silica gel and may include milling. It dates from 2002 and does not split fuel from electricity.
- **Dryer gas flow** gives a separate check. Our dryer needs about 20,600 m³ of gas and vapour per tonne at 0 °C and 1 atm, with 1.08 kJ/(kg K) for the gas (**ASSUMED**). The reference document gives about 25,000 m³/t for fast dryers, conditions not stated [1, Table 5.15, p. 276].

**CO₂ from fuel:** 11.98 GJ × 56.1 kg/GJ [10, Table 1] = 672 kg/t. The reaction itself releases none.

## What changes the result

Each case is recomputed in full, in kg or GJ per tonne as sold.

| Case | Silicate | Acid, 96% | Water evaporated | Total fuel, GJ | Na₂SO₄ in wastewater |
| --- | ---: | ---: | ---: | ---: | ---: |
| **Reference: 23% cake solids** | **3,361** | **446** | **3,102** | **12.0** | **611** |
| Cake 15% solids | 3,361 | 446 | 5,291 | 19.1 | 611 |
| Cake 18% solids | 3,361 | 446 | 4,242 | 15.7 | 611 |
| Cake 21% solids | 3,361 | 446 | 3,493 | 13.2 | 611 |
| Cake 25% solids | 3,361 | 446 | 2,774 | 10.9 | 611 |
| Silicate of #1158 (28.7% SiO₂, 8.9% Na₂O) | 3,162 | 464 | 3,102 | 11.9 | 635 |
| Ten times more solids lost to wastewater, ASSUMED | 3,571 | 474 | 3,102 | 12.1 | 649 |
| Bound water 6.0% instead of 3.5%, ASSUMED | 3,273 | 434 | 3,102 | 11.9 | 594 |

**Cake solids decide the energy demand.** The normal range is 15–25% [1, p. 267]. Finer silica can hold more water: the 170 m²/g example reached 21% on a filter press [9, 10:44–46], and other examples in that patent reached only 12–14% on rotary vacuum filters [9, paras. 0184, 0194 and 0202]. A model of another grade needs its own value.

Less wash water does not change the fuel in this model, but makes the wastewater saltier. With 26 m³/t in total (**ASSUMED**), it holds 24 g/L of Na₂SO₄ instead of 16. The effect on product purity is **OPEN**.

## Emissions and waste

| Release | Per tonne | Status |
| --- | --- | --- |
| Wastewater | 39 m³ with 611 kg of Na₂SO₄ | *Calculated* |
| Suspended solids | 6.6 kg on average | [1, p. 277] |
| Organic load (COD) | 1.2 kg on average | [1, p. 277] |
| Dust | 0.7 kg for fast dryers | [1, Table 5.14, p. 276] |
| Nitrogen oxides / carbon monoxide | 0.72 / 0.83 kg on average | [1, Table 5.16, p. 276]. Old data |
| Solid waste to landfill | 29 kg on average | [1, Table 5.12, p. 275]. Includes sludge and packaging, so do not add it to the balance |

For comparison, the Warrington permit limits particulates from the precipitation plant's stack to 20 mg/m³. It limits suspended solids in the plant's treated effluent to 150 mg/L [5, PDF pp. 23 and 26].

**Hazards: not assessed.** A later model must cover:

- hot alkaline silicate and concentrated acid, and the heat released when acid is added;
- loss of stirring or a wrong dosing order, which can turn the batch into a gel;
- the gas burner and hot dryer;
- breathing of fine silica dust. Workplace limits are **OPEN**;
- salt discharge to rivers. Local sulfate limits are **OPEN**.

## Links to the library

| Item | Use | What to watch |
| --- | --- | --- |
| [Sodium silicate brief, #1158](1158-sodium-silicate.md) | Main feed | Its grade has a SiO₂ to Na₂O mass ratio of 3.22; the patent uses 3.35. See the case above |
| [`sulfuric-acid-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/sulfuric-acid-1) | Acid | It makes 98.5% acid, so 435 kg/t replaces 446 kg of 96% acid |
| [Silicon tetrachloride brief, #1695](1695-silicon-tetrachloride.md) and [`hydrogen-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hydrogen-1) | Fumed silica only | Not used in this case |
| [Rubber compounding brief, #1231](1231-rubber-compounding.md) | Possible user | Its silica tread variant is not modelled |

### Comparison with the existing estimate

`silica-precipitated-water-glass-sulfuric-acid` in `lci/open/inorganics-gases-fertilisers.yaml` is a screening estimate from the reference document. This brief does not change it.

| Per kg of silica | Existing estimate | This brief | Reason for the difference |
| --- | ---: | ---: | --- |
| Solid sodium silicate, at 0.772 kg SiO₂/kg | 1.364 kg | 1.175 kg | The estimate feeds 1.053 kg of SiO₂, we feed 0.908 |
| Sulfuric acid | 0.660 kg at 96% | 0.446 kg at 96% | The estimate uses 28% more acid per kg of SiO₂ fed |
| Heat | 19.5 GJ/t | 12.0 GJ/t fuel | The estimate takes the middle of 15–24 GJ/t and treats all energy as heat |
| Water and sulfate effluent | Not counted | 40 m³ and 0.61 t per tonne | |

- **Silica:** about two thirds of the gap disappears if the reference document means a tonne of pure, dry SiO₂. We would then feed 1.008 kg. Its basis is not stated.
- **Acid:** the reference document averages precipitated silica and gel, and allows silicates with molar ratios from 2 to 4 [1, p. 265]. A more alkaline silicate or excess acid would explain a higher figure. Which one applies is **OPEN**.
- **Next step:** consider an update of the estimate only when plant data settle these points. An open-access life cycle study [11, Table 1] uses the same reference document, so it is not independent evidence.

## Decision and next steps

**Keep P3.** Reaction, grade, boundary and a first balance are ready for a concept model with one batch reactor train, a filter and a dryer.

Before a process folder is started, obtain in this order:

1. Cake solids, gas use and output measured together on one plant for a grade near 125 m²/g.
2. Dryer gas temperatures and heat recovery.
3. Wash water per tonne and the salt left in the product.
4. Acid total per batch, including the final step to pH 3.9.
5. Silica yield, including dissolved silica and off-specification material.
6. Electricity split by equipment.
7. A producer's specification for one named grade, with SiO₂ content and ignition loss.
8. Local limits for sulfate discharge and silica dust.

## Source register

All sources were read on 30 December 2026. Facts are restated in our own words and units; no text, table or figure is copied.

1. European Commission, *Reference Document on Best Available Techniques for the Manufacture of Large Volume Inorganic Chemicals – Solids and Others industry*, August 2007, chapter 5. Printed pages are cited. Read in the [copy of the Spanish environment ministry](https://prtr-es.miteco.gob.es/Data/images//BREF%20Industria%20Qu%C3%ADmica%20Inorg%C3%A1nica%20de%20gran%20volumen%20de%20producci%C3%B3n%20(s%C3%B3lidos%20y%20otros%20productos)-02FDB2732F82B5AE.pdf), because the [official link](https://eippcb.jrc.ec.europa.eu/sites/default/files/2019-11/lvic-s_bref_0907.pdf) returned an outage page. Reuse with acknowledgement under [Decision 2011/833/EU](https://eur-lex.europa.eu/eli/dec/2011/833/oj), except third-party rights. Its tables credit the industry association CEFIC-ASASP (2002); single facts only.
2. Degussa, [EP 1 764 344 B1](https://data.epo.org/publication-server/rest/v1.2/patents/EP1764344NWB1/document.pdf), precipitated silica with a specific pore size distribution, 2012, in German. Example 1 and Table 1, product 1b. No open licence stated; restated facts only.
3. Evonik, [Product Overview 104, *Precipitated Silica for the Rubber Industry*](https://products.evonik.com/assets/50/39/PO104_Precipitated_Silica_for_the_Rubber_Industry_pdf_EN_245039.pdf), July 2026, p. 2. Company document, all rights reserved; typical values used as facts only.
4. J. Smegal (US Department of Energy) and M. Muller (Rutgers University), Industrial Training and Assessment Centers, [assessment IC0112](https://itac.university/assessment/IC0112), 2005, and the [database file](https://itac.university/download) of 30 December 2026. [CC BY 4.0 by its OpenEI record](https://data.openei.org/submissions/281). Changes: converted with 1 lb = 0.45359 kg and 1 MMBtu = 1.0551 GJ, and divided by output.
5. Environment Agency (England), [variation notice EPR/RP3233GW/V007, Warrington Silicas](https://assets.publishing.service.gov.uk/media/5a82ae2fe5274a2e87dc26e3/RP3233GW_V007_Warrington_Silicas_Variation_Notice.pdf), December 2017. Published on GOV.UK, whose content is under the Open Government Licence v3.0 unless stated otherwise.
6. European Rubber Journal, [Evonik completes US precipitated silica expansion](https://www.european-rubber-journal.com/2014/09/10/evonik-completes-us-precipitated-silica-expansion), 10 September 2014. All rights reserved; used only as evidence of deployment.
7. CHEManager, [Huber increases capacity at its precipitated silica plant in Tennessee](https://chemanager-online.com/en/news/huber-increases-capacity-at-its-precipitated-silica-plant-in-tennessee), 24 September 2012. Announcement; completion not checked. All rights reserved; used only as evidence of deployment.
8. C. Bell and contributors, [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2 (`molecular_weight`, `iapws95_properties`) and [`thermo`](https://github.com/CalebBell/thermo) 0.6.1 (`Laliberte_density`). MIT licence.
9. Rhodia Chimie, [EP 0 520 862 B1](https://data.epo.org/publication-server/rest/v1.2/patents/EP0520862NWB1/document.pdf), 2000, in French. Example 1. No open licence stated; restated facts only.
10. Regulation (EU) 2018/2066, [Annex VI, Table 1](https://www.legislation.gov.uk/eur/2018/2066/annex/VI), natural gas. Reuse under Decision 2011/833/EU.
11. E. Errington, M. Guo and J. Y. Y. Heng, [*Synthetic amorphous silica: environmental impacts of current industry and the benefit of biomass-derived silica*](https://doi.org/10.1039/D2GC01433E), Green Chemistry 25 (2023) 4244–4259. CC BY 3.0. Text read from the [Imperial College repository](https://spiral.imperial.ac.uk/entities/publication/19ed5c56-1241-4af6-8f68-159b0ea6f8f3).

**Could not be read:** Google Patents and the USPTO patent server refused automated requests, so the US versions of these patents were not checked. The Royal Society of Chemistry site refused access to [11] and its supplement.

**Classification only, not opened:** *Silica* in Ullmann's Encyclopedia, and *Silica* and *Silica, Amorphous* in the Kirk-Othmer Encyclopedia. Scope notes come from the issue comments.
