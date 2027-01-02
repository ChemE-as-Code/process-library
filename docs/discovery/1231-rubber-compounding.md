---
stage: design-brief/v1
issue: 1231
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: out-of-taxonomy
family_note: rubber processing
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
# Rubber compounding: black-filled SBR compound from an internal mixer

**Unreviewed discovery brief for [#1231](https://github.com/ChemE-as-Code/process-library/issues/1231) under trackers [#174](https://github.com/ChemE-as-Code/process-library/issues/174) and [#306](https://github.com/ChemE-as-Code/process-library/issues/306).** Priority P3. No process ID is reserved. Calculation maturity and review: **not assessed**.

**Recommendation: model one tonne of uncured styrene-butadiene rubber (SBR) compound with 31 wt% carbon black, mixed in two passes through an internal mixer.** The plant buys rubber, filler and chemicals, mixes them, and sells or passes on cooled sheet. It makes no polymer and cures nothing.

Numbers in brackets point to the [source register](#source-register). **ASSUMED** marks our own choices, *calculated* marks our arithmetic, and **OPEN** marks missing data. Recipes are in **phr**: parts per hundred parts of rubber, by mass.

**Main results, per tonne of accepted compound:**

- **Feeds:** 546 kg of SBR, 320 kg of carbon black, 55 kg of zinc oxide and 94 kg of oil and chemicals (*calculated*).
- **Mixer electricity:** about 203 kWh, from a patent that measured both passes on a similar SBR compound [3].
- **Whole-site electricity:** 295 to 472 kWh at three US custom mixers, median 437 (*calculated* from [4]).
- **Heat check:** warming the rubber to the discharge temperatures takes 79 to 100 kWh. That is 39 to 49% of the mixer electricity, so the patent figure is physically possible.
- **Main gap:** no open source gives recipe, energy, scrap and cooling for one and the same line.

## Why this compound

| Candidate | Decision |
| --- | --- |
| **General-purpose SBR compound, 58.5 phr black** | **Selected.** Complete two-pass recipe with temperatures [1], emission factors for the same recipe [2], and mixing energy for a similar SBR compound [3]. Its rubber, SBR 1502, is the grade chosen in the [SBR brief, #1155](1155-styrene-butadiene-rubber.md) |
| Tyre tread, SBR with polybutadiene | Best next variant. Complete recipe in the same source [1, p. 4.12-5], and it would use `polybutadiene-1`. It needs three passes, and we have no energy figure for three |
| Natural rubber belt compound | Not selected. Four passes [1, p. 4.12-4] and a cobalt additive. Suits the [natural rubber brief, #816](816-natural-rubber.md) |
| EPDM profile compound | Not selected. Very high filler and oil levels [1, p. 4.12-6] |
| Silica tread | Not selected. Silica needs a silane reaction in the mixer, which is a different model |

The selected recipe is number 22 of 23 generic compounds that the US EPA publishes. EPA says that most US rubber products use one or more of these 23 [1, p. 4.12-2].

**Deployment: the route is commercial, but this exact recipe is not confirmed at a named plant.** US energy audits record three sites whose product is custom mixed rubber [4]. Loc Performance states that its site in St Marys, Ohio, can mix up to 30 million lb (13.6 kt) a year for outside customers [5]. The issue's deployment flag stays unverified.

## Product and functional unit

**1,000 kg of accepted, uncured compound, sheeted, cooled and stacked at the plant gate, without packaging.** The mass excludes dried anti-tack coating, whose amount is **OPEN**.

| Property | Value | Basis |
| --- | --- | --- |
| Carbon black | 31.5 wt%, grade N330 | *Calculated* from [1] |
| Rubber | 53.8 wt% | *Calculated* from [1] |
| Density | About 1,120 kg/m³ at 40 phr black; higher here | Measured on cured SBR with 40 phr [6, Table 2]. Value for this recipe OPEN |
| Viscosity, scorch time, cure curve, strength | **OPEN** | Buyer's specification |

The compound contains its curing system, so it ages in storage. Shelf life and storage temperature are **OPEN**.

## Boundary

| Item | Place |
| --- | --- |
| Rubber in bales | Purchased. Polymerisation is upstream; so are drying and baling ([rubber finishing, #1524](1524-rubber-finishing.md)) |
| Carbon black, zinc oxide, stearic acid, process oil, wax, sulfur | Purchased |
| Antidegradants and accelerator | Purchased. Their synthesis is upstream ([rubber chemicals, #1527](1527-rubber-chemicals.md)) |
| Unloading, storage, weighing and charging | **Inside** |
| Internal mixer, both passes, with its cooling water loop | **Inside** |
| Drop mill or sheeter, anti-tack dip, batch-off cooling, stacking | **Inside** |
| Dust filter, fume extraction, compressed air, quality testing | **Inside**. Several flows OPEN |
| Treatment of waste and discharged water | Outside. Quantities are reported |
| Warming up, extrusion, calendering, moulding, curing, tyre building ([#1260](https://github.com/ChemE-as-Code/process-library/issues/1260)) | Outside |
| Making reclaim or ground rubber ([#1358](https://github.com/ChemE-as-Code/process-library/issues/1358)) | Outside |

## Route

1. Weigh rubber, black, oil and powders for one batch.
2. **First pass (non-productive).** Mix everything except sulfur and accelerator. The rotors shear the rubber, break up the black and heat the batch.
3. Drop the batch onto a mill, form a sheet, dip it in anti-tack liquid and cool it.
4. **Second pass (productive).** Return the cooled sheet to the mixer with sulfur and accelerator. Keep it cooler and shorter, or the compound starts to cure ("scorch").
5. Sheet, dip and cool again, then test, stack and release.

The sequence follows [1, pp. 4.12-1 and 4.12-14].

| Condition | First pass | Second pass | Basis |
| --- | --- | --- | --- |
| Discharge temperature, this recipe | 166 °C (330 °F) | 104 °C (220 °F) | [1, p. 4.12-12] |
| Discharge temperature, similar SBR tread | 160 °C | 110 °C | [3, 8:66–9:2] |
| Mixing time, same tread | 120 s | 75 s | [3, 8:68–9:3] |
| Rotor speed, same tread | 40 rpm | 40 rpm | [3, 9:1–3] |
| Feed temperature | 25 °C | 25 °C | **ASSUMED** |

| Cooling and handling | Value | Basis |
| --- | --- | --- |
| Sheet temperature for stacking | At most 50 °C, preferably 45 °C | [7, 1:42–46] |
| Cooling time with fans only | More than 12 min | [7, 1:42–46] |
| Cooling time with water sprays before the fans | Less than 5 min | [7, 1:46–49] |
| Anti-tack liquid | Water with whiting, clay or wax | [7, 1:53–56] |

Water sprays wash off an ordinary clay dip [7, 1:49–52], so the reference case uses fans (**ASSUMED**).

**Proposed size: one mixer, about 1.9 t/h.** This combines two sources that do not describe the same line, so the match is **ASSUMED**:

- Batch: 211 kg (465 lb), the largest batch in the EPA emission tests [8, p. 3-1].
- Batch cycle: 3.39 min, the daily average of a tyre plant's mixer after a control upgrade [9, section 4].
- Batches: 60 / 3.39 = 17.7 per hour. Each tonne of finished mix needs 0.98 t through pass one and 1 t through pass two.
- Output: 17.7 × 211 / 1.98 = 1,884 kg/h of finished mix. At 6,240 h/year, the hours of the audited plant WV0667 [4], this is about 11.6 kt/year of accepted compound (*calculated*).

## Recipe and mass balance

Recipe from [1, p. 4.12-12, compound 22]. Everything else in this table is *calculated*.

| Feed | Pass | phr | wt% | kg/t accepted |
| --- | --- | ---: | ---: | ---: |
| SBR 1502 | 1 | 100.0 | 53.82 | 546.2 |
| Carbon black N330 | 1 | 58.5 | 31.49 | 319.5 |
| Zinc oxide | 1 | 10.0 | 5.38 | 54.6 |
| Aromatic process oil (Sundex 790) | 1 | 7.0 | 3.77 | 38.2 |
| Stearic acid | 1 | 2.0 | 1.08 | 10.9 |
| Antioxidant (Agerite Resin D) | 1 | 2.0 | 1.08 | 10.9 |
| Protective wax | 1 | 1.5 | 0.81 | 8.2 |
| Antiozonant (Flexone 7P) | 1 | 1.0 | 0.54 | 5.5 |
| **First-pass mix** | | **182.0** | **97.95** | **994.0** |
| Sulfur | 2 | 2.0 | 1.08 | 10.9 |
| Accelerator TBBS | 2 | 1.8 | 0.97 | 9.8 |
| **Total in** | | **185.8** | **100.00** | **1,014.8** |

Rounded lines may differ from the totals by 0.1 kg. The source gives trade names for the oil, antioxidant and antiozonant. We read the last two as TMQ and 6PPD, the usual rubber chemicals; this reading is **ASSUMED**.

| Output | kg/t accepted | Basis |
| --- | ---: | --- |
| Accepted compound | 1,000.0 | Functional unit |
| Off-grade compound | 14.21 | 1.4% of the mix, from a quality rate of 98.6% [9, Table 1]. Sent to waste: **ASSUMED** |
| Dust to the filter and stack | 0.46 | 0.45 kg per tonne of mix [2, row 7] |
| Organic vapour | 0.12 | 0.123 kg per tonne of mix [2, row 2] |
| Anti-tack solids and water, moisture in the feeds | **OPEN** | Not in the total |
| **Total out** | **1,014.8** | |

The mix is 1,000 / (1 − 0.014 − 0.00045 − 0.000123) = 1,014.8 kg. **The balance closes by construction, because the feed is found from the outputs. It is not an independent check.** Off-grade, dust and vapour are taken to have the recipe's composition, which is **ASSUMED**; real dust is mostly fine powder.

**Quality rate.** The tyre plant reports 98.6% good batches after its control upgrade and 96.76% before [9, Table 1]. It tracks both rework and scrap but does not give the split. Many off-grade batches can be blended into later ones, so two extremes are shown below.

**Sensitivity**, each case recomputed in full:

| Case | Fresh feed | SBR | Carbon black | Off-grade made | Mixed in total |
| --- | ---: | ---: | ---: | ---: | ---: |
| **Reference: 1.4% off-grade, all wasted** | **1,014.8** | **546.2** | **319.5** | **14.2** | **1,014.8** |
| 1.4% off-grade, all blended back | 1,000.6 | 538.5 | 315.0 | 14.2 | 1,014.8 |
| 3.24% off-grade, all wasted [9, before the upgrade] | 1,034.1 | 556.6 | 325.6 | 33.5 | 1,034.1 |
| 54 kg/t wasted, as in audit WV0075 [4] | 1,054.9 | 567.8 | 332.2 | 54.3 | 1,054.9 |
| Black 48.5 phr (27.6 wt%), ASSUMED | 1,014.8 | 577.2 | 280.0 | 14.2 | 1,014.8 |
| Black 68.5 phr (35.0 wt%), ASSUMED | 1,014.8 | 518.3 | 355.0 | 14.2 | 1,014.8 |

All values are kg per tonne accepted. Audit WV0075 lists 2,063,880 lb of non-hazardous solid waste for 38 million lb of product [4]. That covers the whole site, including cardboard, so the case is a stress test and not a compound scrap rate.

## Energy

### Mixer

A patent compares its own process with ordinary two-pass mixing of an oil-extended SBR tread. For the ordinary route it reports **0.13 kWh/kg in the first pass and 0.07 kWh/kg in the second, 0.20 in total** [3, 8:58–65 and table in column 9]. That compound has more black and oil than ours, so using the figure here is **ASSUMED**. It dates from 1978–79. The patent does not say whether it is motor input or shaft power.

Per tonne accepted: 200 × 1.0148 = **203 kWh**.

**Second look at the figure.** A modern tyre plant measured about 23 and 22 kWh per batch for a first-stage and a second-stage compound, plus about 2 kWh per batch for auxiliary drives [9, section 4]. It gives no batch mass. Two passes at 0.20 kWh/kg would match a batch of 45 / 0.20 = 225 kg, close to the 211 kg batch in [8]. This shows the order of magnitude is right; it is not proof.

### Heat check

The mixer must supply at least the heat that warms the batch. It has no other large heat source.

| Step, per kg of finished mix | Low case, kJ | High case, kJ |
| --- | ---: | ---: |
| First pass, 25 to 165.6 °C, on 0.9795 kg | 177.9 | 226.2 |
| Second pass, 25 to 104.4 °C, on 1 kg | 102.6 | 126.9 |
| **Sum** | **280.5** | **353.1** |
| **kWh per tonne accepted** | **79** | **100** |

- **Low case:** constant 1.292 kJ/(kg K), measured on cured SBR with 40 phr of N220 black [6, Table 2]. We ASSUME that it holds for our uncured recipe and its temperatures.
- **High case:** sum of the ingredients. SBR uses the US National Bureau of Standards data for GR-S, the early emulsion SBR: 1.900 kJ/(kg K) at 300 K and 2.001 at 330 K [10, Table 2]. We extend that line to 439 K (**ASSUMED**), which gives 299.4 kJ/kg for the first pass and 161.1 for the second. ASSUMED heat capacities: 2.1 for oil and organic chemicals including sulfur, 0.9 for carbon black, 0.5 for zinc oxide.
- The two sources disagree on pure SBR as well (1.635 in [6] and 1.894 at 298 K in [10]). This spread is why we show a range.

**Result:** 39 to 49% of the mixer electricity ends up as heat in the rubber. The rest must leave during mixing, mainly through the cooled mixer walls and rotors and as motor losses. A figure below 79 to 100 kWh/t would be impossible for two full passes from 25 °C.

### Whole site

US energy audits give yearly output and energy for entire sites. *Calculated* from [4] with 1 lb = 0.45359 kg and 1 MMBtu = 1,055 MJ.

| Audit | State, year | Output, t/year | Electricity, kWh/t | Natural gas, MJ/t |
| --- | --- | ---: | ---: | ---: |
| GT0664 | Georgia, 1999 | 39,009 | 295 | 297 |
| **WV0075** | Ohio, 1995 | 17,237 | **437** | 2,218 |
| WV0667 | West Virginia, 2024 | 15,876 | 472 | 1,221 |

All three name custom mixed rubber as their product. The recipes, the number of passes and any later shaping at the site are not recorded.

**Use 437 kWh/t, the median, for a first inventory, with 295 to 472 as the range.** Do not add the mixer's 203 kWh; the site figure already contains it. The difference of about 234 kWh/t would cover mills, fans, pumps, compressed air, lighting and building services, but no source gives this split (**OPEN**).

Natural gas varies by a factor of seven. The audits do not say what it heats. The mixing itself needs no fuel, so the gas demand of a design is **OPEN**.

## Cooling

Nearly all mixer electricity becomes heat that must be removed. Per tonne accepted (*calculated*):

| Heat leaves by | MJ/t | Basis |
| --- | ---: | --- |
| Batch-off cooling of the sheet, both passes, back to 25 °C | 285–358 | Heat check × 1.0148 |
| Mixer cooling water and motor losses | 446–372 | Difference from the total |
| **Total** | **731** | 203 kWh |

- Sheet stacked at 45 °C still holds part of its heat, so the batch-off duty is slightly overstated.
- The mills and sheeter add more heat. Their power is **OPEN**.
- If cooling water carried the whole 731 MJ and warmed by 10 K (**ASSUMED**), 17.5 m³/t would circulate. This is an upper figure for the mixer circuit, because fans remove part of the heat.
- Fresh water, evaporation and purge are **OPEN**. Audit GT0664 reports 4,859 units of discharged water a year for $8,258 [4]. The database heading says gallons. We read thousand gallons, because the price would otherwise be $1.70 per gallon. This gives 0.47 m³/t (*calculated*, unit **ASSUMED**).

## Releases and hazards

EPA measured emissions while mixing this same recipe [2, column "Cmpd #22"]. The factors combine both passes. EPA rates all of them **E, its lowest quality grade** [2, row 88]. They were found not to depend on mixer size [1, p. 4.12-16].

| Release | Per tonne accepted | Status |
| --- | ---: | --- |
| Dust before the filter | 0.46 kg | *Calculated* from [2, row 7]. We read it as uncontrolled, because samples were taken in the duct leading to the filter [8, p. 3-1] |
| Dust after the filter | 3.2 g | *Calculated* with 99.3% collection, observed on one filter [2, note in rows 77–79] |
| Organic vapour, total | 0.12 kg | *Calculated* from [2, row 2]; no control assumed |
| of which styrene | 1.5 g | *Calculated* from [2, row 64] |
| of which 1,3-butadiene | 0.13 g | *Calculated* from [2, row 10] |
| Vapour from the drop mill | **OPEN** | No factor for this recipe. Factors for four other compounds average 0.08 kg/t [2, sheet "Milling"]. Partial overlap with the mixing factor is possible, so it is not added |
| Off-grade compound | 14.2 kg | See the balance |
| Collected dust | 0.45 kg | Reuse or disposal **OPEN** |
| Oil leaking from rotor seals, spent dip, packaging | **OPEN** | |
| Zinc and oil in wastewater | **OPEN** | |

**Hazards: not assessed.** A later model must cover:

- **Fire and dust:** carbon black, sulfur and organic powders; hot batches that can ignite or start to cure.
- **People:** mixer fume, powder exposure, rotating mills. Exposure data are **OPEN**.
- **Process oil:** whether this aromatic oil would meet today's European limits for tyre oils is **OPEN**. The legal text could not be loaded.
- **Antiozonant:** 6PPD is under regulatory review in the US; see the [rubber chemicals brief](1527-rubber-chemicals.md).
- **US rules:** the hazardous air pollutant standard for tyre plants sets no limits for mixing [11]. Rules for independent mixers, and for wastewater, are **OPEN**.

## Links to the library

| Feed | kg/t | Library item | What to watch |
| --- | ---: | --- | --- |
| SBR 1502 | 546 | [SBR brief, #1155](1155-styrene-butadiene-rubber.md); screening activity `styrene-butadiene-rubber-emulsion` | Same grade. No process folder yet |
| Carbon black N330 | 320 | [`carbon-black-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/carbon-black-1) | Concept design. It does not model product grades, so N330 is not confirmed |
| Zinc oxide | 55 | Screening activity `zinc-oxide-zinc-metal-indirect-process` | Tier 0 estimate |
| Aromatic process oil | 38 | None | The library's gas oil is only a rough stand-in |
| Sulfur | 11 | [`sulfur-recovery-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/sulfur-recovery-1) | Grinding to rubber grade is missing |
| Accelerator TBBS | 10 | Variant in the [rubber chemicals brief, #1527](1527-rubber-chemicals.md) | That brief balances CBS, not TBBS |
| Antiozonant 6PPD | 5 | Variant in the same brief | Not balanced there |
| Stearic acid | 11 | **No supplier** | |
| Antioxidant TMQ | 11 | **No supplier** | #1527 names it but did not research it |
| Protective wax | 8 | **No supplier** | |

[`polybutadiene-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/polybutadiene-1) supplies nothing to this recipe. It would feed the tread variant.

**Existing estimate.** `tyre-rubber-compound-synthetic-blend` in `lci/open/chemicals-organics-b3.yaml` already covers a tyre tread with an ASSUMED recipe and an ASSUMED 0.35 kWh/kg. The audits here give 0.30 to 0.47 kWh/kg, so that guess lies inside the range. A later process could replace it, but this brief changes no data.

## Decision and next steps

**Keep P3.** The recipe, boundary and mixing energy are ready for a concept model. Model it as two batch mixing steps without reaction, each with a heat balance, plus sheet cooling.

Before a process folder is started, obtain in this order:

1. A metered run of this recipe: motor energy, batch mass, times and temperatures for both passes.
2. Off-grade, rework and scrap per tonne over a normal production month.
3. Cooling water flows and temperatures, and power of mills, fans and pumps.
4. Anti-tack solids and water used per tonne. The only open figures found are for small dipped samples [7], which do not scale to sheet.
5. A product specification: viscosity, scorch time, cure curve and shelf life.
6. Heat capacity of this uncured compound up to 170 °C.

## Source register

All sources were read on 30 December 2026. Only facts are used, in our own words and units. Patent citations give column:line.

1. US EPA, [AP-42, Section 4.12, *Manufacture of Rubber Products*](https://www.epa.gov/sites/default/files/2020-10/documents/d04s12.pdf), November 2008. Process, pp. 4.12-1 and 4.12-14; compounds, p. 4.12-2; recipes, Table 4.12-2, pp. 4.12-3 to 4.12-13; mixer size, p. 4.12-16. US federal publication, public domain. Recipes come from a 1995 industry test programme.
2. US EPA, [emission factor tables for Section 4.12](https://www.epa.gov/sites/default/files/2020-10/rel04s12.xls), sheets "Mixing - 30800111" and "Milling - 30800128". Row numbers are those of the spreadsheet. US federal publication, public domain.
3. Sommer, N., Nordsiek, K.-H. and Ehrlich, J. (Chemische Werke Hüls), [US 4,250,082](https://patentimages.storage.googleapis.com/pdfs/US4250082.pdf), *Process for the preparation of a pulverulent filled rubber*, 1981. Comparison Example A. US patent; facts only.
4. J. Smegal (US Department of Energy) and M. Muller (Rutgers University), Industrial Training and Assessment Centers, [assessment database](https://itac.university/download), file of 30 December 2026. Records [GT0664](https://itac.university/assessment/GT0664), [WV0075](https://itac.university/assessment/WV0075) and [WV0667](https://itac.university/assessment/WV0667). [CC BY 4.0 by its OpenEI record](https://data.openei.org/submissions/281). Changes: converted to metric units and divided by output. Water and waste figures are only in the download.
5. Loc Performance, [press release on St Marys, Ohio](https://www.prnewswire.com/news-releases/loc-performance-expands-custom-rubber-compounding-at-st-marys-ohio-facility-301620596.html). Company statement, copyright; used only as evidence of deployment.
6. Kyei-Manu, W. A. and others (2021), [*Thermomechanical Characterization of Carbon Black Reinforced Rubbers During Rapid Adiabatic Straining*](https://doi.org/10.3389/fmats.2021.743146), Frontiers in Materials 8, 743146, Table 2, p. 4. CC BY.
7. Kuan, T. H. and others (General Tire & Rubber), [US 4,436,857](https://patentimages.storage.googleapis.com/pdfs/US4436857.pdf), *Coating rubber with a composition which resists removal by water*, 1984. Background, column 1. US patent; facts only.
8. US EPA, [background document for Section 4.12](https://www.epa.gov/sites/default/files/2020-10/documents/db04s12.pdf), section 3.1.1, p. 3-1. Published by a US federal agency; facts only.
9. Temel, Ayaz and Aygül (2023), [*Digital transformation for improved energy and product efficiency in tire production: a case study*](https://doi.org/10.1088/2631-8695/ad0877), Engineering Research Express 5, 045048, section 4 and Table 1. CC BY 4.0.
10. Rands, R. D., Ferguson, W. J. and Prather, J. L. (1944), [*Specific heat and increases of entropy and enthalpy of the synthetic rubber GR-S from 0° to 330° K*](https://nvlpubs.nist.gov/nistpubs/jres/33/jresv33n1p63_A1b.pdf), J. Res. Natl. Bur. Stand. 33, 63, Table 2, p. 70. US federal work, public domain.
11. US Code of Federal Regulations, [40 CFR part 63, subpart XXXX](https://www.ecfr.gov/current/title-40/chapter-I/subchapter-C/part-63/subpart-XXXX), § 63.5982(b)(4). US federal work, public domain.

**Could not be read:** Directive 2005/69/EC on process oils in tyres (EUR-Lex returned an empty page) and an open-access paper on continuous mixing at MDPI (access denied). Neither was tried again.

**Classification only:** the Ullmann chapters *Rubber, 4.*, *9. Chemicals and Additives* and *10. Technology*, and the Kirk-Othmer chapter *Rubber Compounding*, named in the issue. They were not opened; scope notes come from the issue comments.
