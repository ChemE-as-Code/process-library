# Calcium carbide from lime and coke in a closed electric furnace

**Unreviewed discovery brief for [#883](https://github.com/ChemE-as-Code/process-library/issues/883) under tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** Priority P3. No process ID is selected or reserved. Calculation maturity and review: **not assessed**.

Keys in brackets point to the [source register](#source-register). **ASSUMED** marks a value chosen here, **OPEN** a value without a usable source, and *calculated* our own arithmetic. A tonne is metric unless it says short ton (0.90718 t).

**Reference case:** technical calcium carbide of 80 wt% CaC₂ from purchased quicklime and dry coke in one closed submerged-arc furnace. The CO-rich furnace gas is cleaned and leaves as fuel. The plant gate is crushed, screened and packed carbide.

Main findings:

1. **The route is proven at scale.** One furnace in Louisville, USA, is rated 50 MW and 120,000 short tons a year [C, p. 2].
2. **One coherent feed set exists:** 930 kg lime, 550 kg dry coke, 20 kg electrode and 3,200 kWh per tonne, for a closed furnace [B, p. 366]. A US furnace week supports its lime-plus-coke total within 3% (*calculated*, [below](#cross-check)).
3. **The mass balance does not close.** 150 kg per tonne has no reported outlet: about 65 kg is carbon and 85 kg is minerals (*calculated*).
4. **CO₂ depends on the coke figure.** Three published feed sets give 0.79, 1.09 and 1.22 t CO₂ per tonne (*calculated*). A model needs its own carbon balance, not a default factor.

## Product and functional unit

| Item | Value | Basis |
| --- | --- | --- |
| Product | Technical calcium carbide lumps for acetylene generators | Making acetylene is a main use [E, PDF p. 2; B, p. 357] |
| CaC₂ content | 80 wt%, the rest mostly CaO with SiO₂ and Al₂O₃ | "About 80%" [B, p. 359]. US commercial range 75–85% [C, p. 3] |
| Gas yield | 295 L acetylene per kg | *Calculated* for 80 wt%: dry ideal gas at 15 °C and 101.325 kPa. Pure CaC₂ gives 369 L/kg |
| A sold grade | 291 L/kg ± 3% for 25–80 mm lumps, with at most 600 ppm PH₃ and 700 ppm H₂S in the raw acetylene | Nordic Carbide, Sweden [N, p. 2]. Its gas reference conditions are not stated |
| Functional unit | **1 t technical carbide at 80 wt% CaC₂**, packed | State the gas yield with every result, because carbide is valued by its gas |

A US patent calls 4.7–5.2 ft³/lb commercially saleable [P1, col. 12, ll. 4–7]. That is 293–325 L/kg (*calculated*), again without stated gas conditions. The same furnace can serve iron desulfurisation, which is a second use and not the reference grade.

## Relation to library entries

| Entry | What it covers | Why it does not cover carbide |
| --- | --- | --- |
| `acetylene-1` | Acetylene by partial oxidation of natural gas | It never forms carbide. Its D-001 rejects carbide hydrolysis as a different boundary |
| `lime-1` | Quicklime from limestone | It ends at our feed. Its lime (93.6 wt% CaO, 1.59 wt% MgO, 1.5 wt% CO₂, D-006) is close to the 94% CaO basis [B, p. 366] but exceeds the 0.5% MgO limit in [E, PDF p. 2] |
| `silicon-carbide-1` | SiC in batch Acheson resistance furnaces | Different product, and the solid ingot is not tapped as a melt |
| `coke-oven-1` | Metallurgical coke from coal | It ends at our feed. Its coke still needs a check against the ash, moisture and size limits below |
| `silicon-metal-1` | Silicon in a semi-closed submerged-arc furnace | The nearest equipment pattern, but it burns its furnace gas under the hood instead of exporting CO |

The open LCI data (`lci/open/inorganics-gases-fertilisers.yaml`) hold a screening estimate for calcium carbide. It is not a process design. Cyanamides ([#935](https://github.com/ChemE-as-Code/process-library/issues/935)) are a neighbouring topic.

**Second brief on this product.** The [brief for #887](887-calcium-carbide.md) also selects acetylene-grade carbide. It works from a published furnace scale-up balance and compares it with the screening estimate. This brief adds the EU closed-furnace data, US furnace records and the carbon balance. The two use different feed sets, so their residuals differ. A process design should cover both issues in one folder and reconcile the feeds first.

## Routes and demonstrated scale

The reaction is CaO + 3 C → CaC₂ + CO, at 1,800–2,100 °C [B, p. 356].

### Furnace type

| Route | Demonstrated scale | Decision |
| --- | --- | --- |
| **Closed furnace**, gas collected as fuel | Landeck, Austria (closed): national output about 35,000 t/a. Trostberg, Germany (closed): national output 120,000–130,000 t/a [B, pp. 357, 361]. Louisville: 50 MW, 120,000 short tons/a [C, p. 2]; it has a cover and a vent to a wet scrubber [C, p. 5], and calling it closed is our reading | **Reference.** It has the only full feed set tied to a furnace type, and it recovers the CO |
| Semi-covered furnace, part of the gas collected | Sweden: about 35,000 t/a [B, pp. 357, 361]. Ashtabula, Ohio: a semi-covered furnace was emission-tested in 1989 and 1992 [E, PDF p. 5]; tonnage OPEN | *Variant* |
| Open furnace, CO burns above the charge | Spain: about 35,000 t/a. Ruše, Slovenia: tonnage OPEN [B, pp. 357, 361] | *Rejected* as reference: no usable CO. It accepts a wider range of raw materials [B, p. 361] |
| Plasma injection of powdered lime | About 500 kg made in a 1 MW trial, at about 4 kWh/kg [P3, col. 3, example 1] | *Rejected*: trial scale only |
| Oxygen-fired shaft furnace | Named in the issue comments. No open source read, so scale is OPEN | *Rejected* for lack of data |

- **The European figures are from about 2004** and are national outputs, not furnace ratings.
- **Sources disagree on Spain.** The BREF lists its furnace as open [B, p. 361]. The Spanish inventory describes fully closed furnaces and one active plant [S, p. 1]. The present type is OPEN.
- **The US has shrunk.** The CSB counted two producers in 2013 [C, pp. 2–3]. EPA counted one in 2023, at Louisville [F, p. 32895].
- **China is the largest gap.** A 2006 thesis reports one site with three furnaces and 158,000 t made in 2005 [T, p. 33]. We found no openly licensed plant balance, and current capacity is OPEN.

### Carbon source

| Carbon | Evidence | Decision |
| --- | --- | --- |
| **Coke from coal**, dry | The closed-furnace feed set uses coke with 10% ash [B, p. 366]. Limits: below 2% moisture, below 15% ash, 3–25 mm [B, p. 357] | **Reference** |
| Petroleum coke | US practice: "usually petroleum coke" [F, p. 32895]. Ash 0.2–1.0%, sulfur 5–6% [E, PDF p. 2] | *Variant*: less ash, much more sulfur |
| Anthracite | Used with coke in closed furnaces [P3, col. 1, ll. 20–23]. Its share is OPEN | *Variant*, as a blend |

No source splits production by carbon source, so the scale of each is OPEN.

## Boundary

| | Content |
| --- | --- |
| Inside | Coke drying and screening, lime screening, weighing and mixing, the furnace with its self-baking electrodes, tapping and fume filter, block cooling, crushing, magnetic separation, screening, packing, furnace-gas cleaning, cyanide destruction in the scrubber water |
| Outside | Lime kiln, coke making, electrode-paste making, power generation, use of the furnace gas, acetylene generation and its carbide lime |
| Feeds in | Quicklime, coke, electrode paste, power, cooling water, scrubber water, inert gas, water-treatment chemicals |
| Leaving | Packed carbide, cleaned CO-rich gas, magnetic metal, sludge or dust, treated water, filtered air |
| Scale | **ASSUMED** 35,000 t/a at 8,000 h/a, the size of the national outputs above. That is 14 MW average furnace load (*calculated*), below the 17 MW and 50 MW US furnaces [C, pp. 2–3] |

```text
 quicklime      coke
     |            |
 [screen]   [dry + screen] <--- some cleaned gas (ASSUMED)
     |            |
     +--[weigh, mix]
             |
 paste --> [closed arc furnace] --raw gas--> [wet cleaning] --> CO-rich gas
 power -->   |                                    |             (to user)
             | melt                          scrubber water
             v                                    |
 [tap + fume filter] --> dust        [cyanide removal, settling]
             |                            |             |
 [cool in blocks]                       sludge     treated water
             |
 [crush, magnet, screen] --> metal
             |
 [pack, airtight] --> 1 t carbide, 80 wt% CaC2
```

- **Gas cleaning is wet** in the reference case, because Landeck runs it and reports its water use [B, pp. 360, 362], although the BREF also lists it as an example for the dry process [B, p. 362]. Dry candle filters are the variant. They avoid the wastewater but leave dust with soluble cyanide, which must be calcined [B, p. 362].
- **Gas use.** Landeck burns the gas in a lime kiln and Trostberg sends it to a nearby site [B, p. 364]. `lime-1` fires natural gas, so linking the two needs a new fuel case.
- **Carbide lime.** Returning it from acetylene plants would change the lime feed. It belongs to a linked acetylene case.

## Reported operation

All values are per tonne of technical carbide unless stated.

| Quantity | Value | Source |
| --- | --- | --- |
| Lime, closed furnace | 930 kg at 94% CaO | [B, p. 366], also Landeck [B, p. 360] |
| Coke, closed furnace | 550 kg, dry, 10% ash | [B, p. 366] |
| Electrode, closed furnace | 20 kg | [B, p. 366] |
| Electricity, closed furnace | 3,200 kWh | [B, p. 366], also Landeck [B, p. 360]. Whether auxiliaries are included is OPEN |
| Lime, coke, electrode paste (US) | 991 kg, 683 kg, 17–20 kg | [E, PDF p. 2], furnace type not stated |
| Lime, petroleum coke, electrodes (inventory guide) | 950 kg CaO, 640 kg, 20 kg | [I, p. 3.44] |
| Lime, US test, 3 months | 870 kg automatic, 910 kg manual | [P1, col. 20, table] |
| Furnace power, same test | 3,041 and 3,181 kWh | *Calculated* from 0.725 and 0.693 lb/kWh [P1, col. 20, table] |
| Furnace power, one week at 21.2 MW | 3,197 kWh | *Calculated* from 1.45 kWh/lb, net of recycled fines [P2, col. 7, table] |
| Electrode, same week | 13.3 kg | *Calculated* from 26.6 lb per short ton [P2, col. 7, table] |
| Furnace power and auxiliaries, general | About 3,500 plus 300 kWh | [P3, col. 1, ll. 36–39] |
| Gas yield in the US test | 4.90 ft³/lb = 306 L/kg automatic, 4.70 = 293 L/kg manual | [P1, col. 20, table], conversion *calculated* |
| Furnace gas, vol% | CO 80–90, H₂ 6–15, N₂ 2–7, CO₂ 0.5–3, CH₄ 1 | [B, p. 364] |
| Furnace gas volume | OPEN. 280 Nm³ CO from the reaction alone | *Calculated* |
| Dust to air, Landeck | 49 g, plus 80.9 g where the gas is burnt | [B, Table 7.10, p. 359] |
| Dust, open furnace on petroleum coke | 13 kg uncontrolled and 0.32 kg after a fabric filter, **per tonne of lime and coke fed** | [A, Table 11.4-1, p. 11.4-4], rated E and C |
| Wastewater, wet cleaning | 28–32 m³, containing cyanide | [B, p. 360] |
| Sludge, Landeck | About 1,000 t/a, of which about 200 t/a is recycled | [B, p. 360] |

The unit in [P2] is printed as "KW/lb". We read it as kWh/lb, because 21,226 kW over 168 h at 97.9% operating time for 1,207.5 short tons gives 1.45 kWh/lb (*calculated*).

### Cross-check

- **Lime plus coke.** In [P2] the recycled carbide fines were 132.5 short tons, or 7.6% of the lime and coke used [P2, col. 7, table and ll. 31–34]. So 1,743 short tons of lime and coke made 1,207.5 short tons net: **1.44 t/t** (*calculated*). The closed-furnace set gives 1.48 t/t, the US set 1.67 t/t.
- **What it means.** The closed-furnace set fits a measured week better than the US set. One furnace week is not proof, and its carbide was slightly richer (4.90 ft³/lb).
- **A ratio we do not use.** [P1, col. 19, l. 13] gives a mix of 60% coke and 40% lime. At 870 kg lime that means 1,305 kg coke, about 2.5 times the carbon the reaction needs. It cannot describe the whole charge.

## Mass balance per tonne

**Basis:** the closed-furnace set [B, p. 366] with product at 80 wt% CaC₂ [B, p. 359]. The two pages do not say that they describe the same plant. **ASSUMED:** dry coke is 90% carbon (all that is not ash) and electrodes are 100% carbon. Moisture, volatiles, sulfur, nitrogen and leaking air are left out. CO is the reaction amount only.

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Quicklime | 930.0 | Technical carbide | 1,000.0 |
| Coke, dry | 550.0 | CO from the reaction | 349.6 |
| Electrode | 20.0 | **Residual, no reported outlet** | **150.4** |
| Total | 1,500.0 | Total | 1,500.0 |

The residual is found by difference, so the equal totals prove nothing. It is **10% of the feed**. Splitting it by component:

| Component | In, kg | Accounted for, kg | Unassigned, kg |
| --- | ---: | ---: | ---: |
| Carbon | 515.0 | 449.7: 299.8 in CaC₂ and 149.9 in CO | 65.3 |
| CaO | 874.2 | 699.9 reacted | 174.3 |
| Lime impurities and coke ash | 110.8 | 0 | 110.8 |
| Room for minerals in the product | | 200.0 | −200.0 |
| **Sum** | 1,500.0 | 1,349.6 | **150.4** |

- **Minerals:** 285.1 kg of unreacted CaO, impurities and ash must fit into 200 kg of non-carbide product. So 85.1 kg leaves elsewhere, or the inputs do not belong to an 80% product.
- **Known outlets are smaller.** Landeck's sludge is about 29 kg/t (*calculated* from 1,000 t/a and about 35,000 t/a). Magnetic metal, screened fines and calcium vapour are OPEN.
- **Carbon:** the 65.3 kg may leave as more CO, as CO₂, in dust or in the product. No source splits it.

We leave the gap open and fit no number to close it.

## Carbon balance and CO₂

| Carbon, kg per tonne | Closed furnace [B] | Inventory guide [I] | US set [E] |
| --- | ---: | ---: | ---: |
| In coke, **ASSUMED** 90% C | 495.0 | 576.0 | 614.7 |
| In electrode, **ASSUMED** 100% C (US: 18.5 kg) | 20.0 | 20.0 | 18.5 |
| **Total in** | **515.0** | **596.0** | **633.2** |
| In product, 80 wt% CaC₂ | 299.8 | 299.8 | 299.8 |
| In reaction CO | 149.9 | 149.9 | 149.9 |
| Unassigned | 65.3 | 146.3 | 183.5 |
| **CO₂ if all carbon outside the product is burnt, kg** | **788** | **1,085** | **1,222** |

- **Lower bound:** the reaction CO alone burns to 549 kg CO₂ per tonne (*calculated*).
- **The default factor is 1,090 kg CO₂ per tonne**, from raw-material use at a Norwegian plant [I, p. 3.44]. Our 90% carbon assumption gives nearly the same value for that feed set. For the closed-furnace set the default would overstate CO₂ by about 38%.
- **Method:** use the carbon mass balance of 40 CFR 98.503(b): reductant and electrode carbon in, less product and other carbon out [R].
- **Where it is emitted:** a closed furnace exports most of this carbon as CO. The CO₂ forms at the gas user. The model must say who carries it and count it once. IPCC assigns it to carbide production, not to the energy sector [I, Box 3.4, p. 3.40].
- **Not included:** calcining the lime releases about 686 kg CO₂ for 874.2 kg CaO (*calculated*). This belongs to `lime-1`. Acetylene use releases the product carbon later.

**Gas energy.** The reaction CO holds 3.53 GJ, or 981 kWh, per tonne (*calculated* with 282.9 kJ/mol from [L]). That equals 31% of the furnace power, so the allocation or credit for the gas matters. Our suggestion is to report it as an energy co-product and to show the result with and without the credit.

## Hazards to carry into a design

This is not a hazard assessment.

- **Water in the furnace:** an explosion at Louisville on 21 March 2011 killed two workers and injured two. The CSB found worn cover lining and repeated cooling-water leaks into the furnace [C, pp. 2, 9–10].
- **Acetylene:** carbide reacts with moist air. Crushing is done in swept air while the carbide is still warm, or under inert gas [E, PDF p. 4].
- **Toxic gas:** the furnace gas is mostly CO, and its dust carries cyanide [B, pp. 362, 364].

## Open questions

1. Where do the 85 kg of minerals and 65 kg of carbon go? A plant record with product assay, dust, sludge and metal from the same period would settle it.
2. What are the gas volume and its CO content for a stated coke? This sets the energy credit.
3. Does 3,200 kWh include gas cleaning, crushing and coke drying? One source puts auxiliaries at about 300 kWh/t [P3].
4. Can `lime-1` and `coke-oven-1` meet the feed limits, above all MgO, ash, phosphorus and size?
5. What are the PH₃ and H₂S limits for the chosen acetylene user, and which phosphorus and sulfur feeds meet them?
6. What do closed Chinese furnaces achieve today? An openly licensed source is needed.
7. Does the furnace heat balance support 3,200 kWh? The reaction heat, melt heat and losses are not worked out here.

## Source register

Read on 2026-12-29. Facts are restated in our own words. No table, figure or text is reproduced. Patent expiry or public access is not treated as a copyright licence.

| Key | Source | Reuse status |
| --- | --- | --- |
| E | US EPA, *Emission Factor Documentation for AP-42, Section 11.4, Calcium Carbide Manufacturing, Final Report*. [PDF](https://www.epa.gov/sites/default/files/2020-10/documents/b11s04.pdf). Pages are PDF pages | US EPA publication, treated as US government work. The file names no contractor and states no terms |
| A | US EPA, [AP-42, Section 11.4](https://www.epa.gov/sites/default/files/2020-10/documents/c11s04.pdf), January 1995 | As E |
| B | European Commission, *Reference Document on Best Available Techniques for the Manufacture of Large Volume Inorganic Chemicals – Solids and Others industry*, August 2007, section 7.2, pp. 356–366. [Official file](https://eippcb.jrc.ec.europa.eu/sites/default/files/2019-11/lvic-s_bref_0907.pdf), read as the [Internet Archive copy](https://web.archive.org/web/2020id_/https://eippcb.jrc.ec.europa.eu/sites/default/files/2019-11/lvic-s_bref_0907.pdf) | Commission document, reuse with acknowledgement under Decision 2011/833/EU. We found no terms in the document itself. See the note below |
| C | US Chemical Safety and Hazard Investigation Board, *Carbide Industries Case Study*, February 2013. [PDF](https://www.csb.gov/file.aspx?DocumentId=5665). The copy read is marked as the board voting copy | US government work |
| F | US EPA, supplemental proposal for the Greenhouse Gas Reporting Rule, 88 FR 32852, 22 May 2023. [Federal Register](https://www.federalregister.gov/documents/2023/05/22/2023-10047/) | US government work |
| R | [40 CFR Part 98, Subpart XX](https://www.ecfr.gov/current/title-40/part-98/subpart-XX), § 98.503, version of 1 January 2026 | US government work |
| I | IPCC, *2006 Guidelines for National Greenhouse Gas Inventories*, volume 3, chapter 3, section 3.6. [PDF](https://www.ipcc-nggip.iges.or.jp/public/2006gl/pdf/3_Volume3/V3_3_Ch3_Chemical_Industry.pdf), read as an Internet Archive copy | IPCC copyright, no open licence. Single facts, used for comparison only |
| P1 | [US 4,213,955](https://patents.google.com/patent/US4213955A/en), Union Carbide, 1980 | US patent text, typically free of copyright (USPTO terms). Applicant's data |
| P2 | [US 4,491,568](https://patents.google.com/patent/US4491568A/en), Elkem Metals, 1985 | As P1 |
| P3 | [US 4,594,236](https://patents.google.com/patent/US4594236A/en), SKF Steel Engineering, 1986 | As P1 |
| N | Alzchem and Nordic Carbide, [*Calcium Carbide* flyer](https://www.alzchem.com/fileadmin/Marken/Sekundaermetallurgie/Calcium_Carbid/Alzchem-_CalciumCarbide_Nordic_Carbide-Flyer.pdf), July 2026 | Company copyright. One grade specification as facts, not used in the balance |
| S | Spanish Emission Inventory System, [method sheet 04.04.12](https://www.miteco.gob.es/content/dam/miteco/es/calidad-y-evaluacion-ambiental/temas/sistema-espanol-de-inventario-sei-/040412-carburocalcio_tcm30-590210.pdf), June 2022 | Reuse terms not checked. Plant status as a fact only |
| T | C.-E. Larsson, *Emission Problems and Opportunities from Calcium Carbide Production*, master's thesis, KTH Stockholm, 2006. [DiVA](https://www.diva-portal.org/smash/get/diva2:411529/fulltext01.pdf), read as an Internet Archive copy | No open licence seen. One scale fact, not used in the balance |
| L | `chemicals` 1.5.2 (Caleb Bell and contributors, MIT), `Hfg`, method `ATCT_G` (Active Thermochemical Tables, not read here): CO −110.525 and CO₂ −393.474 kJ/mol | MIT package, single facts |

**Note on B.** Page 360 of the BREF credits some consumption figures to Ullmann's Encyclopedia, and says that Landeck uses the same coke and electrode amounts. We cite the BREF's own conclusion on page 366 instead, and use none of the figures it credits only to Ullmann. The coke and electrode values may still share that origin, so they are not an independent measurement. Ullmann and Kirk-Othmer were not consulted, and no licensed database was used.

**Atomic masses** (calculation convention): C 12.011, O 15.999, Ca 40.078. Molar masses: CaC₂ 64.100, CaO 56.077, CO 28.010, CO₂ 44.009 kg/kmol. Gas volumes in Nm³ are at 0 °C and 101.325 kPa.
