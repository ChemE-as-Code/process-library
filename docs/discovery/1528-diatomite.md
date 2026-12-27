# Diatomite filter aids and fillers (#1528)

P3 discovery brief for review under #306 and #174. `diatomite-1` stays a candidate ID, with no process folder, capacity approval or validation status. Read on 2026-12-27.

**Proposed decision:** study flux-calcined filter aid from wet open-pit crude, with a natural-gas-fired flash dryer, a direct-fired rotary kiln and soda ash flux, and with the fabric-filter fines sold as filler. Natural and straight-calcined grades are cases of the same line: the first bypasses the kiln, the second runs it without flux.

## Coverage, overlap and handoffs

`coverage.yaml` and `processes/` have no diatomite entry. The library holds one open Tier-0 activity, `diatomite-mined-calcined` in `lci/open/inorganics-gases-fertilisers.yaml`, whose processing inputs are all ASSUMED ([open coverage](../open-coverage.md)). It is compared with the evidence below and not changed here.

| Neighbour | Boundary |
|---|---|
| `lime-1`, `cement-clinker-1`, `alumina-1` | Patterns for a kiln or calciner heat balance only. `lime-1` is a parallel-flow regenerative shaft kiln, not a rotary kiln, so it is not a template for this kiln. |
| `soda-ash-1`, `soda-ash-trona-1` | Supply the flux. |
| #1236 synthetic amorphous silica | Different product: precipitated or pyrogenic, not mined. |
| #1154 refractories | Takes diatomite for insulating brick; shaping and firing stay there. |
| [Bleaching earth, #1473](1473-bleaching-earth.md) | Adsorbent clay with acid activation; only drying, milling and dust collection are shared. |

The scope of the issues is taken from the text of #1528; their live status was not checked.

**Inside the boundary:** crushing of delivered crude, milling and drying, separation of heavy impurities, air classification, flux dosing, calcination, cooling, finish milling and classification, dust collection, gas scrubbing, and packing or bulk loading.
**Outside:** mining, overburden and haulage (a separate upstream activity, to be linked), acid-washed high-purity grades, pellets and catalyst carriers, synthetic silicates, diatomite-perlite composites, and the use and disposal of spent filter cake.

## Sources

Facts are restated here with their source. No table, figure or passage is reproduced, and reading a patent gives no right to practise it.

| No. | Source | Read | Reuse and limits |
|---|---|---|---|
| S1 | US EPA (1985), *Calciners and Dryers in Mineral Industries: Background Information for Proposed Standards*, EPA-450/3-85-025a, [NEPIS](https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=00002CZK.txt) | §3.2.4 (pp. 3-41 to 3-46), Tables 6-11 to 6-13 (pp. 6-19 to 6-21), §9.1.3, as scanned text | US Government work. Model facilities, not measured plants; 1980s practice. |
| S2 | US EPA (1995), [AP-42 §11.22](https://19january2021snapshot.epa.gov/sites/static/files/2020-10/documents/c11s22.pdf) | Whole section | US Government work. Based on S1. States that it gives no emission factors, for lack of data. |
| S3 | Santa Barbara County APCD (August 2024), [Permit to Operate 5840-R7](https://www.ourair.org/wp-content/uploads/Final-Combined-PT-70-PTO-5840-R7.pdf), Imerys Lompoc plant | Selected parts of the main-plant permit: pp. 8-9, 32, 46, 90-92, 128 (its own page numbers), from the Internet Archive copy | Public record, copyright status not checked: facts only. Permit limits and burner ratings, not operating data. |
| S4 | USGS (February 2026), [Mineral Commodity Summaries, Diatomite](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-diatomite.pdf) | Both pages | US Government work. 2025 values are estimates. |
| S5 | USGS (May 2024), [Minerals Yearbook 2019, Diatomite](https://pubs.usgs.gov/myb/vol1/2019/myb1-2019-diatomite.pdf) | Production and consumption text | US Government work. |
| S6 | [EP 3 365 098 B1](https://data.epo.org/publication-server/rest/v1.2/patents/EP3365098NWB1/document.xml), EP Minerals | Background and Examples 1-22 in part | Facts only. The owner sells the products it describes; most samples are from a laboratory muffle furnace. |
| S7 | [US 4,325,844 A](https://patents.google.com/patent/US4325844A/en) | Description in part | Facts only. Proposes balled feed for rapid calcination. |
| S8 | [US 5,179,062 A](https://patents.google.com/patent/US5179062A/en) | Background and examples in part | Facts only. Laboratory and pilot tests. |
| S9 | [US 8,410,017 B2](https://patents.google.com/patent/US8410017B2/en) | Example with Table 2, in part | Facts only. Muffle furnace, one Hungarian ore. |
| S10 | Ersoy et al. (2022), *Crystals* 12(4), 503, [DOI 10.3390/cryst12040503](https://doi.org/10.3390/cryst12040503) | Methods and mineralogy, HTML | Open access; facts only. Laboratory furnace, two Turkish ores. |
| S11 | IARC (1997), [Volume 68, silica, summary](https://inchem.org/documents/iarc/vol68/silica.html) | Summary page, not the monograph | Facts only. |
| S12 | [40 CFR 60.732](https://www.law.cornell.edu/cfr/text/40/60.732) and [29 CFR 1910.1053](https://www.law.cornell.edu/cfr/text/29/1910.1053) | Limit paragraphs, at Cornell LII | US regulations; other countries differ. |
| S13 | *Silica*, Ullmann's Encyclopedia, [DOI 10.1002/14356007.a23_583.pub4](https://doi.org/10.1002/14356007.a23_583.pub4), pp. 29-36 | Not read here; reading reported in #1528 | Pointer only, no value used. |

Leads not read: the Oregon DEQ review report 23-0032-TV-01 (2017) for the EP Minerals plant at Vale, which could give a second plant's dryer and kiln data (the server's certificate had expired and no archive copy was found), and the US BLM environmental impact statement for the Celatom mine (2012) for ore tonnage.

## Grades and route choice

| | Natural | Straight-calcined | Flux-calcined |
|---|---|---|---|
| Heat treatment | Drying only | Kiln, no flux | Kiln with soda ash |
| Colour (S1) | That of the ore | Pink, from oxidised iron | White, iron thought to be bound in silicates |
| Main use | Fillers and other non-filter uses (S1) | Medium-flow filter aid (S1) | Fast filter aid; fines as filler |
| Permeability (S6, S8) | Below 0.01 to about 0.1 darcy | S8's low-cristobalite pink grades: 0.06 to 0.4 darcy | Laboratory samples at 2 to 8 wt% soda ash: 1.2 to 8.9 darcy |
| Crystalline silica | Low; up to about 4 wt%, mostly quartz (S6) | Depends on ore, temperature and test method | Highest; see below |

Across all commercial calcined grades S6 reports 0.01 to over 20 darcy. One darcy is 0.987 µm².

| Calcination equipment | Evidence | Decision |
|---|---|---|
| Direct-fired rotary kiln | S1: the industry's equipment for both calcined grades, 4.5 to 10 Mg/h design, 650 to 1200 °C, 30 to 80 min | Base case |
| Multi-deck furnace with rabble arms | S8: displaced by rotary kilns, for low productivity and high maintenance | Historical, excluded |
| Fluidised bed | S8 tested one at 0.6 kg/h and 4 min. S7: loose powder is entrained and lost, so the feed is balled first (15 to 50 wt% water) | Alternative; needs pilot data |
| Seconds-long contact with hot gas | S8: about 850 to 1250 °C, cristobalite below 1 wt%, but only 0.06 to 0.4 darcy | Alternative for low-flow pink grades, not a substitute for flux-calcined |

No diatomite-specific fuel comparison between these calciners was found.

## Process train and conditions

1. **Crushing and milling-drying.** Crude is crushed, then milled while suspended in hot gas. S1 gives a flash dryer furnace at 760 to 820 °C, dryer gas from 70 to 430 °C, about 60 s, and powder leaving at about 15 % moisture. Rotary dryers are the alternative.
2. **Removal of impurities and first classification.** Sand, chert, clay and dense opal are rejected: typically less than 7.5 % of the raw diatomite (S1). Afterwards about 90 % of the particles are below 44 µm. Natural grades leave here.
3. **Flux dosing.** Soda ash at 3 to 10 wt% of dry diatomite (S7); 2 to 8 wt% in the examples of S6; 8 wt% in S10. With one ore at 982 °C and 30 min, raising soda ash from 2 to 5 % raised permeability from 0.09 to 0.33 darcy (S9). The dose is therefore set by grade and ore.
4. **Rotary kiln.** Conditions as above. Powder sinters at incipient fusion, so the discharge is coarser than the feed. S1 describes kiln exhaust reused for drying.
5. **Finish end.** Cooling, dispersion milling, separation of fused lumps, and air classification into coarse and fine cuts.
6. **Fines recovery and filler.** S5 states that fine diatomite, especially from baghouses, goes mostly to filler, and coarser particles to filtration. Collected dust is thus product, not waste, if its grade and silica content are acceptable. The split between filler and filter aid was not found.

**Reactions.** The main change is dehydration, sintering and ordering of opal, SiO₂·nH₂O → SiO₂ + n H₂O, with no catalyst. S6 gives 4 to 6 wt% structural water in opal-A and 0.2 to 1 wt% in opal-C. The flux decomposes into the glass phase: Na₂CO₃ → Na₂O (in silicate) + CO₂, 0.415 kg CO₂ per kg. Side reactions are opal → cristobalite, oxidation of iron and organic matter, decomposition of any calcite, and release of sulfur as SO₂. No kinetics suitable for a kiln model were found.

**Property model.** Conventional solids by oxide composition plus free and structural water, with ideal gas for combustion products and humid air. VLE and LLE do not apply. Needed inputs are the heat capacity and dehydration heat of the ore, particle size distributions, and separator curves.

## Cristobalite, dust and gas cleaning

- S8 reports slow crystallisation below 850 °C and very fast above 900 °C, with 40 to 80 % cristobalite in flux-calcined filter aids. In S10 (1100 °C, 1 h, 8 wt% flux) the amorphous phase turned almost completely into cristobalite.
- **The test method matters.** S6 argues that common X-ray practice counts opal-C as cristobalite. One ore with 4 wt% soda ash gave about 35 wt% by both methods. The same ore with 8 wt% sodium aluminate gave about 32 wt% by the traditional method and 0.1 wt% by S6's own. This comes from the product's owner and needs independent confirmation. Record method, phase and respirable fraction with every silica value, and do not claim "crystalline-silica-free".
- S11 places inhaled crystalline silica (quartz or cristobalite) from occupational sources in Group 1. The US exposure limit is 50 µg/m³ respirable crystalline silica, with an action level of 25 µg/m³ (S12). Filler from the finish-end filters is the finest cut, so enclosure, extraction and packing belong inside the boundary for every calcined grade.
- US particulate limits for new mineral plants are 0.092 g/dscm for calciners, also in series with a dryer, and 0.057 g/dscm for dryers (S12). S1 and S2 name fabric filters and wet scrubbers. Lompoc's main line has filters throughout, plus a venturi scrubber and packed tower on the wet end with an SO₂ limit of 99.75 % removal or 0.05 lb/min, whichever is less stringent (S3, p. 90).
- Ore sulfur drives that scrubber. Its reagent, liquor purge and water use were not established. Lompoc slurries its waste dust and pumps it back to the mine (S3, p. 9).

## Basis

**ASSUMED for the first model:** a stand-alone plant in the western United States, 50,000 t/a finished flux-calcined powder (filter aid and filler together) in 7,200 h/a. That is 6.94 t/h finished and 7.3 t/h at the kiln discharge, a single kiln inside the 4.5 to 10 Mg/h of S1. For scale, US output of about 720,000 t from 9 processing facilities in 2025 (S4) averages 80,000 t/a each, all grades together.

**Feed.** Moisture is on a wet basis throughout: 40 to 45 % in the ground at Lompoc (S3), commonly 40 % and often above 60 % (S1), up to 65 % (S5). Lompoc's crushing plant is rated at 322 wet or about 178 dry short tons per hour, equal to 44.7 % moisture. The base case is 45 %.

| Crude moisture, wet basis | Wet crude per t dry | Water per t dry |
|---:|---:|---:|
| 40 % | 1.67 t | 0.67 t |
| 45 % | 1.82 t | 0.82 t |
| 60 % | 2.50 t | 1.50 t |
| 65 % | 2.86 t | 1.86 t |

One analysed Nevada ore is, on an ignited basis, 92.7 wt% SiO₂, 3.2 % Al₂O₃ and 1.7 % Fe₂O₃, with 7.4 % loss on ignition (S6, Table 12). It is a comparator only: S6 finds that ore chemistry governs cristobalite formation, so the design needs its own ore.

**Product.** Dry white powder at ambient conditions, bulk or bagged. Permeability of 1 to 5 darcy is ASSUMED as the filter-aid target. Wet cake density, sieve residue, soluble iron and other metals, pH, brightness (filler), final moisture and crystalline silica need values agreed with a buyer.

## Screening balance

Basis: 1,000 kg finished powder, taken as dry, filter aid plus filler. This is our own calculation, not plant data.

Inputs: 45 % crude moisture (S3); 7.5 % of dry crude rejected (upper value of S1); powder and rejects at 15 % moisture (S1, ASSUMED for rejects); 5 % structural water lost (mid-range of S6, ASSUMED complete); soda ash 5 wt% of dry kiln feed (ASSUMED, within S6 and S7); 95 % finish-end recovery with all filter dust sold or returned (ASSUMED, no source found).

With finish yield Y, structural water w and flux dose s, dry kiln feed is F = (1000/Y) / (1 − w + s(1 − 0.415)). Dry crude is C = F/(1 − 0.075), and delivered crude is C/(1 − 0.45).

| In | kg | Out | kg |
|---|---:|---|---:|
| Dry crude | 1,162 | Finished powder | 1,000 |
| Free water in crude | 951 | Wet-end rejects, dry | 87 |
| Soda ash | 54 | Finish-end rejects | 53 |
| | | Structural water | 54 |
| | | CO₂ from soda ash | 22 |
| | | Free water | 951 |
| **Total** | **2,167** | **Total** | **2,167** |

Delivered crude is thus 2,113 kg/t, of which the dryer evaporates 746 kg water. At 40 % and 60 % crude moisture, delivered crude becomes 1,937 and 2,905 kg/t, and dryer evaporation 570 and 1,538 kg/t. Combustion air, fuel and flue gas are left out. Overall dry yield, 1,000 kg from 1,162 kg dry crude (86 %), rests mainly on the two ASSUMED or upper-bound losses.

## Fuel and power

| Evidence | Value | Converted to 1 t finished powder |
|---|---|---:|
| S1 model flash dryer and rotary calciner | 4.1 and 5.2 GJ/Mg | 11.1 GJ |
| S3 Lompoc line 7, burner ratings of 45 (furnace) and 50 (kiln) MMBtu/h against a limit of 45 short tons/h wet crude | 4.1 to 4.5 GJ per t dry crude at 40 to 45 % moisture | 4.8 to 5.2 GJ |
| Library Tier-0 activity | 1.5 kWh/kg, ASSUMED | 5.4 GJ |

- S1 values are applied to 1,367 kg dried powder at 15 % moisture and 1,053 kg kiln discharge. S1 does not say whether its "Mg" is feed or product, nor whether the heating value is gross or net. Adding the units gives no credit for kiln exhaust reused in the dryer, so 11.1 GJ is ASSUMED to be a high case. S1 also gives 5.2 GJ/Mg for a rotary dryer.
- S3 gives ratings and limits that need not occur together, and the line also makes natural powder that skips the kiln. Its fuel is on 1,050 Btu/scf, and is read here as gross heating value. It is a cross-check, not a specific consumption.
- A floor for comparison: evaporating the 951 kg free and 54 kg structural water at an ASSUMED 2.6 MJ/kg takes 2.6 GJ, before heating solids and gas. The structural-water part is approximate.

Use **5 to 11 GJ/t** as the open range, and close it with a heat balance that includes heat recovery. Do not use a midpoint as data. Energy is 25 to 30 % of production cost (S5), which supports the priority of this gap.

No source was found for electricity (fans, mills, conveying), cooling, compressed air or water. The library's 0.08 kWh/kg stays an ASSUMED placeholder.

**Finding for the open LCI:** at 45 % moisture, even a loss-free plant needs 1.82 kg wet crude per kg dry powder, against 1.5 kg "crushed ore" in the Tier-0 activity. That entry does not state its moisture basis. A separate change should state it and could cite S1 and S3 for the heat.

## Materials, wastes and co-products

- Silica dust is abrasive, and sodium vapour or silicate attacks refractory: lining and cyclone wear parts need vendor advice. Wet acidic gas at the scrubber needs corrosion-resistant material. These are engineering judgements, not sourced findings.
- Wastes are wet-end sand, chert and clay, fused lumps, off-grade dust, scrubber liquor and spent filter bags. Mine return is Lompoc's practice, not a general permission.
- Filler is a co-product. Collect mass, price and silica content of both cuts before choosing an allocation. S4's average for filtration grades is about 580 USD/t; no filler price was read.

## Gaps and next step

| Missing evidence | Closes |
|---|---|
| Ore analysis, moisture, sulfur, and flux response in a pilot rotary kiln | Dose, temperature, sulfur and cristobalite |
| Measured fuel and power of dryer, kiln, fans and mills, with their basis | Energy range |
| Separator curves; filler share; recovery at wet and finish ends | Yield and allocation |
| Independent phase analysis and respirable fraction per grade | Hazard labelling |
| Scrubber reagent, water balance and purge | Wastewater and SO₂ |

**Next deliverable after review:** a block flow diagram with a stream register for the flux-calcined case, with natural and straight-calcined product as bypass cases, solved for dry solids, free and structural water, sodium and heat. Reusable operations are the flash dryer, rotary kiln, cyclones, air classifier, fabric filters and gas scrubber.

A balanced PFD waits for the fuel, recovery and split data. As benchmarks, S1 gives gas flows and temperatures for its model units, and S3 a real line's burner ratings and feed limit. Reviewers should accept or change the grade, the capacity and the boundary at the mill gate. Nothing here moves on to 3D.
