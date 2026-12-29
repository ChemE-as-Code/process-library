# Mercury (recovered from waste by retorting)

**Unreviewed discovery brief** for [#1082](https://github.com/ChemE-as-Code/process-library/issues/1082) under tracker
[#174](https://github.com/ChemE-as-Code/process-library/issues/174). Priority P3. No process ID reserved. Calculation maturity is not assessed.
Numbers in square brackets point to the [source register](#source-register). Unlabelled numbers are taken from the cited source,
*calculated* values follow from the printed inputs, **ASSUMED** values are ours, and **OPEN** means not found.

**Recommendation: do not open a process entry yet.** Use refined mercury from retorted waste, sold inside the United States, as the reference
case. The route is commercial and one plant filed emission data for 2025. No source gives a plant balance that measures feed, metal, residue and
water together, and none gives the retort energy. If either appears, open an entry.

## Product decision

| Candidate | Decision |
| --- | --- |
| **Refined liquid mercury, at least 99.9 wt% Hg, from retorted hazardous waste** | **Selected.** It has a buyer, a documented feed and a gas-cleaning step that can be calculated. 99.9% is the purity after one distillation of primary metal [1, p. 441], **ASSUMED** here for recovered metal |
| Mercury distilled several times | Later finishing option. Two recyclers advertise 99.9995% [2, 3]. These are company claims without an assay method |
| Treatment into mercury sulfide for disposal | **Alternative outlet** for the same metal, and the required one for the large EU sources below. It is a waste service, not a product. Kept outside the boundary |
| Primary mercury from cinnabar | Rejected for a new design: the Minamata Convention does not allow new mines and ends existing ones |

## Routes, scale and status

| Route and site | Demonstrated scale | Present status |
| --- | --- | --- |
| Cinnabar roasting, Almadén, Spain | 390 t/a at an ore grade above 3% Hg [1, Table 1.17] | Mining stopped in 2003 [4] |
| Cinnabar, Khaydarkan plant, Kyrgyzstan | Estimated 5 t in 2024, sole producer in the country, run by Duvatash LLC [5, p. 3 and production table] | Operating in 2024 according to [5], on domestic ore and imports from Afghanistan. Reported exports (111, 48 and 4 t to three countries) far exceed that output. The reason is **OPEN** |
| Cinnabar, China | Estimated 200 t in 2024 [4]. An older USGS estimate for 2019 is 3,600 t [6, Table 4], while China reported 109 t for 2020 [7, pp. 3618–3619] | Producing, but the three figures disagree and no plant is named. Site and scale **OPEN** |
| By-product of gold, Goldstrike, Nevada | 13 t of elemental mercury and 41 t of calomel in 2010. Nevada mines together averaged 96 t/a of contained mercury over 2001–2011 [8, p. 6] | By-product recovery continued in Nevada in 2025, amounts not reported [4]. Status of this site not checked, **OPEN** |
| By-product of zinc, copper and lead smelting | 0.02–0.8 kg Hg per tonne of metal, usually as calomel from gas washing [1, p. 441] | Norway is listed with an estimated 1 t in 2024 [4]. The plant, and whether metal or calomel is made, are **OPEN** |
| Waste retorting, Bethlehem Apparatus, Hellertown, Pennsylvania | More than 900 t/a of waste processed [8, p. 7]. 9.8 t of mercury recycled on site in 2025 (*calculated* from 21,594.92 lb) [9] | **Filed for 2025**, certified 2026-06-30 [9] |
| Waste in a rotary kiln, Nomura Kohsan, Japan | Kiln at about 600–800 °C with wet cooling and purification [10, col. 1]. Japan recovered 65 t of mercury from all products and by-products in 2016 [7, p. 3608] | National figure, not a plant output. Plant scale and status **OPEN** |
| Waste retorting on mercury-cell chlor-alkali sites, United States | Six plants around 2000, see [Industrial envelope](#industrial-envelope) [11] | Historical. Mercury emissions from existing mercury-cell production facilities have been prohibited since 6 May 2025 [12, §§ 63.8186(a)(5) and 63.8190(a)(2)(ii)]. Units still running: **OPEN** |

United States context for 2024: 64,616 lb (29.3 t) of elemental mercury was manufactured, which in this inventory includes recovery from waste and
by-products, and 55,827 lb (25.3 t) was sold domestically [13, Tables 2 and 3]. The inventory does not split waste from gold by-product.

**Why this route.** It is the only one with a named plant and a 2025 filing. It needs no mine, and its product may still be sold in at least one market.
Gold and smelter by-products belong to their host processes.

## Legal position

Read on 2026-12-29. This is a reading of the texts, not legal advice.

| Topic | Minamata Convention [14] | European Union, Regulation 2017/852 as amended to July 2024 [15] | United States |
| --- | --- | --- | --- |
| Mining | No new primary mines. Existing ones may run up to 15 years after entry into force for the Party, for restricted uses only (Art. 3(3) and (4)) | Mercury extracted from cinnabar ore in the Union is waste (Art. 11(d)) | None mined as a principal product since 1992 [4]. No federal mining ban was looked for: **OPEN** |
| Export | Only with written consent, for an allowed use or interim storage (Art. 3(6)) | Prohibited (Art. 3(1)) | Prohibited since 2013, 15 U.S.C. 2611(c)(1). Narrow essential-use exemption in (c)(4). Five compounds prohibited since 2020, (c)(7) [16] |
| Import | Non-Party must certify the source (Art. 3(8)) | Prohibited except as waste for disposal, or with written consent for an allowed use (Art. 4(1)) | 25,765 lb of elemental mercury reported for 2024 [13, Table 2] |
| Recovered mercury | Only for a use allowed to the Party, or for sound disposal (Art. 11(3)(b)). Excess mercury from closed chlor-alkali plants may not be recovered or re-used (Art. 3(5)(b)) | Mercury from chlor-alkali, natural gas cleaning, non-ferrous mining and smelting, and cinnabar is waste and may not be reclaimed (Art. 11) | Retorting is the required treatment for inorganic waste at or above 260 mg/kg Hg, 40 CFR 268.40, code D009 [17] |
| Disposal | Environmentally sound management (Art. 11(3)(a)) | Conversion to sulfide before permanent storage (Art. 13(3)). The derogation for temporary liquid storage ended on 1 January 2026 (Art. 13(1)), unless extended under Art. 13(2), which was not checked | The Department of Energy must provide long-term storage, 42 U.S.C. 6939f(a) [18]. A storage contract was awarded in November 2024 [4]. Whether it accepts mercury: **OPEN** |

**May the selected product still be sold?**

- **United States: yes, domestically.** EPA counts mercury recovered from waste as a commodity unless its holder has decided to store or discard it
  [13, p. 14], and domestic sales were reported for 2024. Federal agencies may not sell it, 15 U.S.C. 2605(f) [16]. State restrictions are **OPEN**.
- **European Union: only from other wastes and only for permitted uses.** Mercury from lamps or amalgam is outside the list in Art. 11, but the uses are
  limited by Arts. 5, 7, 8 and 10. Dental use has been restricted to strict medical need since 1 January 2025 (Art. 10(2a)). Size of the remaining market: **OPEN**.
- **Export from either: no**, apart from the narrow exemption named above.

So the reference site must be in the United States, sell there, and exclude mercury from closed chlor-alkali plants.

## Boundary and basis

- **Feed:** drummed inorganic hazardous waste above 260 mg/kg Hg (code D009, high-mercury inorganic subcategory [17]), such as filter sludge.
  Lamps need separate pre-treatment and are excluded.
- **Mercury content: 44 kg per tonne of waste as received (ASSUMED).** EPA gives about 4.4% for mercuric sulfide sludge from chlor-alkali water treatment,
  mostly water and diatomaceous earth [19, p. 28954]. This sludge is only a **composition proxy**, because no open assay of a merchant D009 mix was found.
  EPA does not say whether 4.4% is wet or dry. We read it as wet.
- **Inside:** receipt, retort, scrubber, condenser, carbon bed, one distillation, filling. Spent carbon goes back to the retort.
- **Outside:** collection, lamp crushing, residue landfill, sulfide conversion, long-term storage, use.
- **Functional unit:** 1 kg of refined mercury at the gate, **with** the treated waste reported beside it. The plant is paid to treat waste as well as for metal,
  so any footprint must state its allocation. No allocation is proposed here.
- **Capacity basis:** 177 t/a of waste over 6,500 h/a, the mid-points of the EPA oven plants below (**ASSUMED** as one plant). That gives at most 7.7 t/a of mercury (*calculated*).

## Retort and condenser conditions

| Item | Value | Source |
| --- | --- | --- |
| Batch oven, indirectly heated, under vacuum | about 1,000 °F (538 °C), 24–48 h | [11, p. 44685] |
| Rotary kiln, gas fired | above 1,300 °F (704 °C), about 3 h, then an afterburner near 2,000 °F (1,093 °C) | [11, p. 44685] |
| European batch retort | 700 °C, about 100 mm Hg (13.3 kPa), up to 18 h | [1, p. 442] |
| Laboratory vacuum unit | 400 °C, 6.67 kPa, 3 h after drying at 100 °C, with a 230 °C filter that removes arsenic and sulfur before the condenser | [10, Table 3 and Example 2] |
| Gas after the condenser, best oven plant | around 70 °F (21.1 °C), then about 700 lb (318 kg) of activated carbon per train | [11, p. 44687] |
| Gas before carbon, kilns | 55 °F (12.8 °C) on average | [11, p. 44687] |

The reference case is the **batch oven under vacuum**. It heats indirectly, so less gas dilutes the vapour.

### Industrial envelope

EPA collected data from six chlor-alkali plants for its 2002 proposal [11, pp. 44675 and 44685–44687]. Converted from short tons and cubic feet (*calculated*):

| | Three oven plants | Three kiln or hearth plants |
| --- | --- | --- |
| Waste treated | 82–272 t/a | 45–454 t/a |
| Mercury recovered | 2.7–18 t/a | 2.7–11 t/a |
| Operating time | 6,000–7,000 h/a | 1,500–5,000 h/a |
| Average vent flow | 130 scfm (221 m³/h) | 1,000 scfm (1,699 m³/h) |

EPA gives ranges, not matched plant data, so they do not yield a recovery.

## Vapour carry-over at the condenser

Vapour pressure p comes from the NIST correlation, eq. (4) with Tables 3a and 3b, stated uncertainty 1% from 273 to 400 K [20]. **ASSUMED:** ideal gas,
saturated vapour, no droplets, total pressure 101.325 kPa. The concentration on the dry standard basis (20 °C, 101.325 kPa) is

    c = p / (P − p) × 200.59 g/mol × 101325 Pa / (8.314472 J/(mol K) × 293.15 K)

| Condenser outlet | p, Pa | c, mg/dscm | Against 23 (oven) | Against 4 (kiln) |
| --- | ---: | ---: | --- | --- |
| 12.8 °C (55 °F) | 0.0906 | 7.5 | below | **above** |
| 21.1 °C (70 °F) | 0.1884 | 15.5 | below | **above** |
| 26.7 °C (80 °F) | 0.2999 | 24.7 | **above** | **above** |
| 37.8 °C (100 °F) | 0.7226 | 59.5 | **above** | **above** |

- **Limits.** 23 mg/dscm for oven units and 4 mg/dscm for other units, 40 CFR 63.8190(a)(3) [12]. Saturated gas meets them only below about **25.8 °C** and **6.1 °C** (*calculated*).
- **Who is bound.** This rule covers recovery units **at mercury-cell chlor-alkali plants** (§ 63.8184). A merchant plant needs its own federal or state air limit to count as
  a retorting facility, 40 CFR 268.42 [17]. The Hellertown permit value is **OPEN**. We use 23 mg/dscm as a design reference only.
- **European comparison.** The associated emission level for pyrometallurgical non-ferrous processes with mercury-bearing feed is 0.01–0.05 mg/Nm³ [21, BAT 11].
  Going from 15.5 to 0.05 needs about a 310-fold reduction after the condenser. Carbon is therefore part of the process. Whether BAT 11 applies to a merchant retort is **OPEN**.
- **Vacuum makes it worse.** At 21.1 °C but 6.67 kPa the same formula gives 235 mg/dscm, and 118 at 13.3 kPa. Condense again after the vacuum pump, near atmospheric pressure.
- **Reality check.** The best oven plant measured up to 26.4 mg/m³ **after** carbon at about 21 °C [11, p. 44687], above the 15.5 calculated for saturated gas **before** carbon.
  Mist, warmer gas or an exhausted bed could explain it. The source does not say. Do not treat the saturation value as a guaranteed ceiling.

## Mercury balance

No source closes this balance. Three partial views follow.

### A. Laboratory, all outlets measured

Arsenic-rich wastewater sludge with 1,755 mg/kg Hg and 47% moisture [10, Table 1]. We read this basis as wet: 989 g holds the 1,735.58 mg charged.
Per tonne of sludge, *calculated* from [10, Tables 5 and 6]:

| Outlet | Example 2, g Hg | % of feed | Example 3, g Hg | % of feed |
| --- | ---: | ---: | ---: | ---: |
| Recovered metal | 1,211 | 69.0 | 1,089 | 62.0 |
| Retort residue | 60 | 3.4 | 53 | 3.0 |
| Filter dust | 121 | 6.9 | 94 | 5.4 |
| Wastewater | 1.2 | 0.07 | 0.9 | 0.05 |
| **Not accounted for (open residual)** | **362** | **20.6** | **518** | **29.5** |
| Feed | 1,755 | 100 | 1,755 | 100 |

Example 3 charged 1,749.84 mg, which is 0.997 kg at the Table 1 assay (*calculated*). Air and carbon were not reported for these runs. A run with 70.58 g of pure mercury
also lost track of 22.9% and found only 0.02% in the vent gas [10, Example 1], so the gap is probably not vent loss. Holdup in the equipment is possible but not shown.
**These are not plant recoveries.**

### B. Screening balance for the reference case

Per **1 t of waste as received**, both outlets set at their limits. *Calculated*, with metal **by difference**:

| Stream | Basis | kg Hg |
| --- | --- | ---: |
| Feed | 44 kg/t (**ASSUMED**) | 44.000 |
| Residue | 750 kg/t (**ASSUMED**) at 260 mg/kg, above which the residue must be retorted again [17] | 0.195 |
| Air | 8,116 m³/t at 23 mg/dscm. 221 m³/h × 6,500 h / 177 t, flow taken as dry (**ASSUMED**) | 0.187 |
| Wastewater | 206 kg/t (all other mass loss taken as water, **ASSUMED**) at 0.15 mg/L, the D009 wastewater standard [17]. Scrubber water not included | 0.00003 |
| Spent carbon | Returned to the retort, so no net outlet at steady state (**ASSUMED**). Capture and loading **OPEN** | 0 |
| **Metal plus everything not identified** | **By difference** | **43.62** |

- 43.62 kg is 99.1% of the feed, but it is an **upper case, not a recovery**. It closes by construction and hides sludge, holdup and distillation residue.
- Per **1 kg of mercury**, on that basis: 22.9 kg of waste, 17.2 kg of residue, 4.5 g Hg to residue and 4.3 g Hg to air.
- The gas volume matters. With the ends of the EPA ranges, 4,869 to 18,936 m³/t, air takes 0.11 to 0.44 kg/t at the same limit. The ends are paired by us (**ASSUMED**).
- The condenser alone would pass 8,116 × 15.5 mg = 0.126 kg/t to the carbon bed at 21.1 °C.

| Feed grade (rest unchanged) | By difference, kg/t | Share of feed |
| --- | ---: | ---: |
| 44,000 mg/kg | 43.62 | 99.1% |
| 5,500 mg/kg | 5.12 | 93.1% |
| 1,755 mg/kg | 1.37 | 78.2% |

At 260 mg/kg the two losses would exceed the feed, so the limits cannot describe operation at low grade. The plant's service there is waste treatment, not metal.

**Residue check.** A demonstration at Brookhaven treated 3,050 lb of soil and other waste at 650–700 °C under vacuum and left about 2,360 lb. The seven drums ended at 0.41–8.1 mg/kg Hg
[22, pp. 12–13]. Well below 260 mg/kg is therefore possible for soil. The report gives no mass of recovered metal.

### C. Plant-wide filing, Hellertown

Quantities of mercury for the year, from the Toxics Release Inventory [9], converted from pounds (*calculated*):

| Destination | 2024, kg | 2025, kg |
| --- | ---: | ---: |
| Recycled on site | 8,151 | 9,795 |
| Sent off site for recycling | 202 | 1,045 |
| Air, fugitive plus stack | 0.55 | 0.47 |
| Off-site landfill and other off-site disposal | 31,859 | 721 |
| **Sum of these lines** | **40,212** | **11,562** |

- Air is about **0.05 g per kg recycled on site** in 2025 and 0.07 g/kg in 2024. In 2025 fugitive losses (0.85 lb) exceeded the stack (0.18 lb).
- This is a list of outlets, not a balance. Feed, sales and stock change are not in it, and mercury may be counted at more than one step, so recycled mercury is not proven sales.
- In 2024 four fifths went to disposal. Nearly all of that was reported as solidification or stabilisation. Mercury recovery and retirement coexist at this plant.
- **Other emission figures** per kg of mercury: 0.85 g at Mercury Refining Company in 1994–1995 [23, p. 4-48], and 0.002 g for European secondary production in 1997 [1, Table 7.3].
  With case B at 4.3 g, the span is about 2,000-fold. Do not use one of them as a typical value.

## Energy and reagents

**Plant energy per tonne: OPEN.** EPA estimated 473 MWh/a of *extra* electricity for better controls at the three oven plants together [11, p. 44687]. That is not the retort demand.

As an illustration only, heat per tonne of waste (*calculated*), without furnace losses, sulfide decomposition or heat recovery:

| Step | Inputs | MJ/t |
| --- | --- | ---: |
| Heat residue, 25 to 538 °C | 750 kg × 1.0 kJ/(kg K) (**ASSUMED**) × 513 K | 385 |
| Water at 25 °C to steam at 538 °C, 1 atm | 206 kg × 3,465 kJ/kg [24] | 714 |
| Vaporise mercury | 44 kg × 296 kJ/kg, from the slope of the NIST correlation at 356.6 °C (Clausius–Clapeyron, ideal vapour) | 13 |
| **Sum** | | **1,112** |

This is 309 kWh/t of waste, or 25 MJ per kg of mercury in case B. Water dominates, so drying decides the energy use. Actual demand may differ widely.

| Reagent | Amount |
| --- | --- |
| Caustic for the wet scrubber | Actual **OPEN**. If all 44 kg Hg were present as HgS and all its sulfur were burned and scrubbed to sodium sulfite: 7.0 kg S, 14.1 kg SO₂ and 17.5 kg NaOH per tonne (*calculated*, **ASSUMED** chemistry). Chloride would add to it. The vacuum oven may not form SO₂ at all |
| Sulfur scavenger, if mercuric sulfide is retorted without air | Actual **OPEN**. HgS + Fe → Hg + FeS needs at least 12.2 kg Fe per tonne on the same assumption (*calculated*) |
| Activated carbon | About 318 kg in each of two trains at one plant [11, p. 44687]. Replacement rate and loading **OPEN** |
| Cooling water, chilled water, nitrogen, sodium sulfide for wastewater | **OPEN** |

Atomic masses are from `chemicals` 1.5.2 [25]: Hg 200.59, S 32.065, O 15.9994, Na 22.98977, H 1.00794, Fe 55.845.

## Relation to the library

- **`mercury` in `lci/open/metals-alloys.yaml`** holds 12.1 kg CO₂-eq per kg, one literature value for primary metal from cinnabar with a 2008 reference year. It covers climate change only.
  It does **not** represent retorted mercury. This brief gives no replacement value, because energy and allocation are open. The file is unchanged.
- **[Gold recovery and refining (#791)](791-gold-recovery-refining.md)**: its future ore-recovery case ends at doré and does not mention mercury. For mercury-bearing ore it needs a retort between electrowinning and
  smelting. EPA describes 600–700 °C for 12–24 h under vacuum, removing up to 99% of the mercury [26, p. 22475]. The interface is crude mercury or calomel at the mine gate.
  Its emission limit is per tonne of concentrate (2.2 lb per short ton for existing carbon processes with retorts, 40 CFR 63.11645(b) [27]), not the vent limit used here.
- **[Gold chemicals (#1023)](1023-gold.md)** buys fine gold. No mercury stream crosses that boundary.
- **Mercury-cell chlor-alkali plants** are not modelled: [`chlor-alkali-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/chlor-alkali-1) is a membrane plant. Their sludge supplies our composition proxy and their retorts the envelope.
  Their excess metal is a disposal stream, not feed.
- **[Primary lead (#1063)](1063-primary-lead.md)** and other smelters would send calomel or sludge, not refined metal.

## Hazards and exposure

- **Classification** in the European Union: fatal if inhaled (H330), may damage the unborn child (H360D), organ damage on prolonged or repeated exposure (H372), very toxic to aquatic life (H400, H410) [28].
  EPA notes rapid uptake through the lungs, and passage to the brain and to the unborn child [11, p. 44675].
- **Workplace limits.** United States: ceiling of 1 mg per 10 m³, that is 0.1 mg/m³, 29 CFR 1910.1000 Table Z-2 [29]. European Union: indicative 0.02 mg/m³ as an 8-hour average for mercury and divalent
  inorganic compounds, with biological monitoring [30]. Meeting a limit does not show that an exposure is harmless.
- **Scale.** Air saturated at 20 °C holds 14.1 mg/m³ [20, Table 4], about 700 times the European value. Any open mercury surface, including spills and residue unloading, needs enclosure and extraction.
- **Residues.** Retort residue below 260 mg/kg must also pass 0.20 mg/L in the leaching test, 40 CFR 268.40 [17]. Arsenic, cadmium and lead may remain or carry over: the laboratory sludge blocked a condenser
  with arsenic trioxide [10, Comparative Example].
- **Not assessed:** worker exposure, releases during upsets, vacuum loss with air ingress, combustible feeds.

## Open points and next step

1. A matched campaign: waste mass and assay, metal, residue, dust, water, carbon and holdup.
2. Fuel and electricity per tonne for an oven retort and for the still.
3. The air permit of a merchant plant, with its limit and vent flow.
4. Assays of merchant D009 waste, its moisture and the chemical form of its mercury.
5. Carbon type, loading and replacement, and caustic use.
6. Assay of the sold metal and the split between sale and disposal.
7. Names and output of present Chinese mines, and of smelters that sell mercury.

**Next step:** request the state air and hazardous waste permit files for the two Bethlehem Apparatus sites (Hellertown and Bethlehem, Pennsylvania). They are the most likely public source for points 1 to 4.
If they hold a feed assay and fuel use, open a concept-level entry for the vacuum oven, condenser and carbon train. Otherwise keep #1082 parked at P3.

## Source register

All accessed on 2026-12-29. Facts and single values only, in our own words. "US work" means a United States federal agency text, not subject to copyright in the United States (17 U.S.C. 105).

| No. | Source | Reuse and role |
| --- | --- | --- |
| 1 | European Commission, IPPC Bureau, *Reference Document on Best Available Techniques in the Non Ferrous Metals Industries*, December 2001, §1.7 and chapter 7, [archived copy](https://web.archive.org/web/2012id_/http://eippcb.jrc.ec.europa.eu/reference/BREF/nfm_bref_1201.pdf) | Commission document, reuse with acknowledgement (Decision 2011/833/EU). Superseded, so historical data only |
| 2 | Bethlehem Apparatus, [Mercury distillation](https://www.bethlehemapparatus.com/mercury-distillation/) | No open licence. Purity claim only, no calculation uses it |
| 3 | Batrec Industrie, [brochure on mercury wastes](https://batrec.ch/app/uploads/2021/12/EN_Brochure_Hg-wastes_-BATREC_-April21-1.pdf), April 2021 | No open licence. Purity claim only, no calculation uses it |
| 4 | USGS, *Mineral Commodity Summaries 2026*, [Mercury](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-mercury.pdf), both pages | US work |
| 5 | USGS, *2024 Minerals Yearbook*, [Kyrgyzstan](https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-kyrgyzstan.pdf) | US work |
| 6 | USGS, *2019 Minerals Yearbook*, [Mercury](https://pubs.usgs.gov/myb/vol1/2019/myb1-2019-mercury.pdf), Table 4 | US work |
| 7 | Sodeno R, 2023, Projected global mercury supply, demand, and excess to 2050 based on impacts of the Minamata Convention, *Journal of Material Cycles and Waste Management* 25, 3608–3624, [doi:10.1007/s10163-023-01780-y](https://doi.org/10.1007/s10163-023-01780-y) | CC BY 4.0. The Chinese national report it cites was not read |
| 8 | USGS, *Changing Patterns in the Use, Recycling, and Material Substitution of Mercury in the United States*, [SIR 2013–5137](https://pubs.usgs.gov/sir/2013/5137/pdf/sir2013-5137.pdf) | US work |
| 9 | EPA, Toxics Release Inventory, facility 18055BTHLH890FR, mercury, 2024 and 2025: [recycling and disposal](https://data.epa.gov/efservice/tri_reporting_form/tri_facility_id/18055BTHLH890FR/tri_source_reduct_qty/JSON), [releases](https://data.epa.gov/efservice/tri_reporting_form/tri_facility_id/18055BTHLH890FR/tri_release_qty/JSON), [transfers](https://data.epa.gov/efservice/tri_reporting_form/tri_facility_id/18055BTHLH890FR/tri_transfer_qty/JSON) | Public EPA database. Figures are the company's own report |
| 10 | [US 10,758,860 B2](https://patents.google.com/patent/US10758860B2/en), 1 September 2020 | US patent text, checked in the page scan. Patent rights are separate from text reuse and appear to be in force |
| 11 | EPA, proposed rule for mercury-cell chlor-alkali plants, [67 FR 44672](https://www.govinfo.gov/content/pkg/FR-2002-07-03/html/02-15873.htm), 3 July 2002 | US work |
| 12 | [40 CFR part 63, subpart IIIII](https://www.ecfr.gov/current/title-40/part-63/subpart-IIIII), text of 1 December 2026 | US work |
| 13 | EPA, *Inventory of Mercury Supply, Use, and Trade in the United States, 2026 Report* (reporting year 2024), [PDF](https://www.epa.gov/system/files/documents/2026-11/2026-mercury-inventory-report_03.31.2026_final_0.pdf) | US work. Replaces the 2020 report linked in the issue, which was not opened |
| 14 | *Minamata Convention on Mercury*, text in UK Treaty Command Paper [Cm 9538](https://assets.publishing.service.gov.uk/media/5a81dc8f40f0b623026998eb/Misc_4.2017_Cm_9538_WEB_Minamata.pdf), 2017 | Open Government Licence. Later decisions of the Parties were not checked |
| 15 | [Regulation (EU) 2017/852](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:02017R0852-20240730), consolidated text of 30 July 2024, including Regulation (EU) 2024/1849 | EU law, reuse under Decision 2011/833/EU. Later amendments were not checked |
| 16 | [15 U.S.C. 2611](https://www.govinfo.gov/content/pkg/USCODE-2023-title15/html/USCODE-2023-title15-chap53-subchapI-sec2611.htm) and [2605](https://www.govinfo.gov/content/pkg/USCODE-2023-title15/html/USCODE-2023-title15-chap53-subchapI-sec2605.htm), 2023 edition | US work |
| 17 | [40 CFR 268.40](https://www.ecfr.gov/current/title-40/section-268.40) (D009 entries) and [268.42](https://www.ecfr.gov/current/title-40/section-268.42) (RMERC), text of 1 December 2026 | US work |
| 18 | [42 U.S.C. 6939f](https://www.govinfo.gov/content/pkg/USCODE-2023-title42/html/USCODE-2023-title42-chap82-subchapIII-sec6939f.htm), 2023 edition | US work |
| 19 | EPA, advance notice on mercury-bearing wastes, [64 FR 28949](https://www.govinfo.gov/content/pkg/FR-1999-05-28/html/99-13659.htm), 28 May 1999 | US work. The 1989 background document it cites was not read |
| 20 | Huber ML, Laesecke A, Friend DG, *The Vapor Pressure of Mercury*, [NISTIR 6643](https://www.nist.gov/document/nistir-6643pdf), April 2006 | US work |
| 21 | [Implementing Decision (EU) 2016/1032](https://eur-lex.europa.eu/eli/dec_impl/2016/1032/oj), BAT 11 and Table 1 | EU law, as 15 |
| 22 | US Department of Energy, *The SepraDyne-Raduce System for Recovery of Mercury from Mixed Waste*, [DOE/EM-0633](https://frtr.gov/costperformance/pdf/20030616_319.pdf) | Prepared for DOE with a university, no licence statement seen. Cross-check only, no balance input |
| 23 | EPA, *Mercury Study Report to Congress*, [Volume II](https://www.epa.gov/sites/default/files/2015-09/documents/volume2.pdf), December 1997, §4.2.5 | US work |
| 24 | CoolProp 8.2.0, function `PropsSI`, water, IAPWS-95 formulation | MIT licence. Underlying paper (Wagner and Pruß 2002) not read here |
| 25 | `chemicals` 1.5.2, `elements.periodic_table`, [GitHub](https://github.com/CalebBell/chemicals) | MIT licence |
| 26 | EPA, proposed rule for gold mine ore processing, [75 FR 22470](https://www.govinfo.gov/content/pkg/FR-2010-04-28/html/2010-9363.htm), 28 April 2010 | US work |
| 27 | [40 CFR part 63, subpart EEEEEEE](https://www.ecfr.gov/current/title-40/part-63/subpart-EEEEEEE), § 63.11645, text of 1 December 2026 | US work |
| 28 | Regulation (EC) No 1272/2008, Annex VI entry for mercury as reproduced by [PubChem](https://pubchem.ncbi.nlm.nih.gov/compound/23931#section=GHS-Classification) | EU law, as 15. The regulation itself was not opened |
| 29 | [29 CFR 1910.1000](https://www.ecfr.gov/current/title-29/section-1910.1000), Tables Z-1 and Z-2, text of 1 December 2026 | US work |
| 30 | [Directive 2009/161/EU](https://eur-lex.europa.eu/eli/dir/2009/161/oj), Annex | EU law, as 15 |

**Read and set aside, no values used.** Science Applications International Corporation, *Waste Specific Evaluation of RMERC Treatment Standard*, 1998, a contractor report hosted by
[EPA](https://archive.epa.gov/epawaste/hazard/web/pdf/rmerc2.pdf). It lists merchant retort sites, but its reuse terms are not stated.

**Not read.** The Ullmann and Kirk-Othmer chapters named in the issue (only the issue's scope notes were used) and the ProBas, BAFU and LC-Inventories datasets.
