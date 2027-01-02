---
stage: design-brief/v1
issue: 1116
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
    document: 1116-dicalcium-phosphate.md
    issue: 1116
    author: claude
  sha256: 11464eddb1b9fa33326913560cc3fdf9225879a0c11649830686d72bcbf77f74
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: The recommendation sets 1,000 kg of dried product, crystal water included. Named plants
          assumes 75,000 t/a over 8,000 h, or 9.4 t/h.
      feeds:
        state: present
        evidence: Material balance uses 671 kg of 85% purified phosphoric acid, 617 kg of limestone at
          97.3% CaCO3 and 280 kg of dilution water per tonne.
      product_grade_state:
        state: present
        evidence: Product gives granular feed grade with 18.0% P, 24.0% Ca and 1.8% moisture, as an assumed
          mix of 75% dihydrate and 20% anhydrous salt, and a fluorine limit.
      route:
        state: present
        evidence: Routes selects purified acid with limestone in a granulator, then drying and sieving.
          Lime, slurry precipitation, hydrochloric acid, bone and defluorination routes are set aside.
      boundary:
        state: present
        evidence: Boundary and process chain runs from acid dilution to sieved product and gas cleaning.
          Mining, acid making and purification, limestone grinding, fuel supply and bagging are outside.
      assumptions:
        state: present
        evidence: Inputs to the calculation states a 3% limestone excess, complete acid reaction, inert
          stone minerals, 2 kg of waste dust and neglected acid impurities. The hydrate split is a fit.
      comparison:
        state: present
        evidence: Checks against the sources sets P2O5, Ca and water use per tonne against the European
          ranges. Limestone is also compared with quicklime on heat and carbon dioxide.
      target:
        state: present
        evidence: Open points and next deliverable names a block flow diagram with phosphorus, calcium,
          water, fluorine and heat balances and the recycle loop as a stream.
    consistency:
      confirmed: true
      evidence: Recomputed the full balance (1,568.0 kg each way), the hydrate split of 751 and 197 kg,
        all sensitivity rows, the fluorine cases, recycle moisture and, from the quoted heats of formation,
        182 kWh of net heat. All agree within rounding. The purified-acid fluorine, merchant-acid and
        limestone figures match our process records.
    sources:
      confirmed: false
      evidence: 'Confirmed: [1], in the copy read, capacities, Tables 6.14, 6.15 and 6.17 and the defluorination
        statement; [7] the Polish inputs and the Klucze lime reaction; [9] 77,000 t at New Wales, 29,900
        t at Pocatello and the national range; [10] feed plant and limestone silo; [11] product names;
        [12] and [13] the planned line and its withdrawal. No mismatch found in these. Unchecked: heats
        of formation in [15] and [16] (scanned tables without usable text) and atomic masses [14]. Not
        read: [3], [5], [8] (rate limit); [2], [4], [6] (empty responses).'
    open:
    - 'Sources not read or not legible: [3] (rate limit) carries the granulator, bed temperature, acid
      strength, recycle, dryer and feed-ratio conditions that define the selected process; [4] and [2]
      (empty responses) the fluorine limit and the legal product definition; [5] (rate limit) the loss
      of crystal water; [8] (rate limit) the slurry variant; [6] (empty response) the food-grade limits;
      [15] and [16] (scans without usable text) the heats of formation behind the 182 kWh. Needed: a reading
      of the cited passages, first [3] and [4].'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Measured hydrate phases and the real calcium ratio, which the brief wants settled ahead of its block
      flow diagram.
    - Dryer heat balance with exhaust flow and fuel.
    - Fluorine split and a cheaper defluorinated acid supply.
---
# Dicalcium phosphate: feed grade from purified phosphoric acid and limestone

**Unreviewed discovery brief for [#1116](https://github.com/ChemE-as-Code/process-library/issues/1116) under tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** Priority P3. No process ID is reserved. Calculation maturity: **not assessed**.

**Recommendation: model granular feed-grade dicalcium phosphate (DCP) with 18% phosphorus, made by reacting purified phosphoric acid with ground limestone in a granulator, then drying and sieving.** There is no filter and no mother liquor. The functional unit is **1,000 kg of dried product**, crystal water included.

**Main results** (*calculated* for the reference case, per 1,000 kg of product):

- **Feeds: 671 kg of 85% phosphoric acid and 617 kg of limestone.**
- **CO₂ from the limestone: 256 kg.**
- **Water to evaporate: 310 kg.** This needs about 180 kWh of heat under ideal conditions.
- **Lime instead of limestone releases enough reaction heat to dry the product**, but its CO₂ is emitted at the lime kiln.
- **Fluorine decides which acid can be used.** The library's merchant acid would give about 3.5 times the EU feed limit.

**The hydration state is the weakest point.** The product is usually described as the dihydrate, but this warm process probably gives a mixture of dihydrate and anhydrous salt. The mixture changes the feeds, the water and the drying heat.

Numbers in brackets point to the [source register](#source-register). **ASSUMED** marks our own choices, *calculated* marks our arithmetic, and **OPEN** marks missing data. Patents are cited by column and line. Tonnes are metric and percentages are by mass.

## Product

| Item | Reference case | Basis |
| --- | --- | --- |
| Grade | Feed grade, "DCP 18%" | The grade used for the EU consumption data [1, Table 6.14] |
| Phosphorus | 18.0% | **ASSUMED**, to match that grade |
| Calcium | 24.0% | *Calculated* in the balance below |
| Ca/P by mass | 1.33 | EU law requires more than 1.2 for the name dicalcium phosphate [2, entry 11.3.1] |
| Free moisture | 1.8% | **ASSUMED**. A plant example dried to below 1.8% [3, 7:10]; the patent's general limit is 2.5% [3, 4:12–13] |
| Crystal water | 15.7% | *Calculated*, follows from the hydration split |
| Fluorine | At most 2,000 mg/kg at 12% moisture | EU limit for phosphates as feed materials [4, Annex I, Section I, item 3] |

**Neither pure salt is an 18% product with normal impurities** (*calculated* from the formulas):

| Salt | P | Ca |
| --- | ---: | ---: |
| Dihydrate, CaHPO₄·2H₂O | 18.0% | 23.3% |
| Anhydrous, CaHPO₄ | 22.8% | 29.5% |

- **The dihydrate reaches 18.0% P only when perfectly pure and dry.** With the moisture and limestone residues used here it holds 17.1%.
- **The plant example held more P than that.** Its "substantially pure" DCP analysed 18.6% P and 23.2% Ca [3, 7:20–39]. It must therefore have contained some anhydrous or monocalcium phosphate.
- **Heat drives the water out.** Unstabilised dihydrate lost 66% of its crystal water in three hours at 100 °C [5, 5:22–25]. The granules in the granulation patent leave the dryer at about 116 °C [3, 6:36–37].
- **EU law accepts both forms** under one name, with n = 0 or 2 waters [2, entry 11.3.1].

The reference product is therefore a **mixture of 75% dihydrate and 20% anhydrous salt**, fitted to give 18.0% P. The rest is moisture, unreacted limestone and stone impurities. The split is a fit, not a measurement; a measured one is **OPEN**.

**Food grade (E 341(ii)) is a variant.** It allows at most 50 mg/kg of fluoride and 1 mg/kg each of arsenic, cadmium, lead and mercury [6, E 341(ii)]. It needs purer acid and lime.

## Routes and demonstrated scale

| Route | Demonstrated scale | Decision |
| --- | --- | --- |
| **Purified phosphoric acid with limestone, in a granulator** | Industrial. All feed phosphates by the acid route: 1,655–1,925 kt/a of European capacity, around 2004 [1, Table 6.13]. A plant was built for the patent [3, 6:60–62] | **Selected** |
| Same, with lime | The EU reference document names quicklime and calcium carbonate as alternatives [1, 6.4.2.1.1]. A works in Klucze (PL) used the lime reaction to evaporate its water from 1995 [7, p. 85]; its product is listed as monocalcium phosphate [7, Table 2] | Variant, compared below |
| Precipitation from lime slurry at 45 °C or less, then filtering and drying | Patent for toothpaste grade [8]. Plant scale **OPEN** | Variant for a true dihydrate |
| Phosphate rock with hydrochloric acid, then limestone or lime | Industrial, 545–600 kt/a in Europe together with the bone route [1, Table 6.13] | Not selected, see below |
| Bone minerals from gelatin making | Industrial [1, 6.4.2.2.2] | Co-product of the bone route; the [gelatin brief](1017-gelatin.md) selects another raw material |
| Defluorination of rock above 1,200 °C | Not used in the EU [1, 6.4.1.3] | Other product: tricalcium and calcium-sodium phosphate |

**Why not hydrochloric acid.** Per tonne of DCP it discharges 20–34 m³ of waste water with 30–70 kg of CaCl₂ per m³ and leaves 100–240 kg of solid residue [1, Table 6.17]. It is usually tied to potassium sulfate production, which supplies the acid [1, 6.4.4.2.1]. It is a separate process, not a detail of this one.

### Named plants

| Plant | Evidence | What stays OPEN |
| --- | --- | --- |
| **Mosaic, New Wales, Florida (US)** | Reports **manufacturing 77,000 t** of the substance (CAS 7757-93-9) in 2023, all as pellets or large crystals [9]. The site makes its own phosphoric acid and has an animal feed plant and a limestone silo [10, p. 6] | How the tonnage divides over products. The site ships its feed phosphate as Biofos and Nexfos [11], so the figure may be the DCP inside mixed products |
| **J.R. Simplot, Pocatello, Idaho (US)** | Reports manufacturing 29,900 t in 2023, same form [9] | Route |
| Fosfory, Gdańsk (PL) and Bonarka, Kraków (PL) | DCP from phosphoric acid and calcium hydroxide or carbonate, with consumption data [7, pp. 85–87] | Tonnage and present status |

- **The link between the New Wales tonnage and the limestone route is our inference.** The EPA data name the substance, not the process.
- **One permitted plant was never built.** PCS Phosphate in Aurora, North Carolina, held a permit for a line of this type: milled limestone, 54% phosphoric acid and recycle in a pug mill, then a dryer and screens [12, p. 45]. The owner later asked to remove it because it will not be constructed [13, p. 4]. It supports the flowsheet, not the deployment.
- **US volume:** 113,000–181,000 t/a, production and imports together, in every year from 2020 to 2023 [9].

**Reference capacity: 75,000 t/a over 8,000 h (ASSUMED)**, close to the New Wales figure. That is 9.4 t/h, with 50,000 t/a of 85% acid and 46,000 t/a of limestone.

## Boundary and process chain

**In:** purified phosphoric acid, ground limestone, dilution water, dryer fuel, electricity.
**Out:** DCP, CO₂ from limestone, dryer exhaust with water vapour and dust, a little waste dust.
**Outside:** rock mining, wet-process acid, acid purification and defluorination, limestone quarrying and grinding, fuel supply, bagging.

| Step | What happens | Reference value |
| --- | --- | --- |
| 1 Acid dilution | Water or scrubber liquor is mixed into the acid | To 60% H₃PO₄, as in the DCP example [3, 7:31–34]. Range for DCP: 58–63% [3, 5:6–7] |
| 2 Reaction and granulation | Acid is sprayed on a moving bed of recycled fines and limestone | About 66 °C bed [3, 7:36–37]; 3–5 min [3, 4:58–60]; limestone mostly below 200 mesh [3, 3:60–64] |
| 3 Drying | Rotary dryer with hot gas | Gas at about 430 °C in the patent's MCP example [3, 7:7–10]. Product kept below 132 °C, because hotter material turns into pyro- and metaphosphates [3, 4:25–30] |
| 4 Sieving and crushing | Oversize is crushed and returned with the fines | Recycle 5–8 kg per kg of product [3, 4:47–49] |
| 5 Dust and gas cleaning | Cyclones, filters or scrubbers; dust and liquor go back | [1, 6.4.4.1.1 and 6.4.4.1.2] |

The issue's "milling" is therefore the crushing of oversize inside the recycle loop. Limestone grinding is bought in.

### What keeps the product DCP

| Process | Control | Too little calcium | Too much calcium |
| --- | --- | --- | --- |
| Granulation (selected) | Feed ratio CaO:P₂O₅. The patent gives 1.7–1.9 mol/mol for DCP [3, 5:4–6]; pure DCP needs 2.0 | Monocalcium phosphate or free acid | Unreacted limestone [3, 3:47–51] |
| Slurry precipitation (variant) | End point at pH 5.4–5.9, before a small addition of pyrophosphoric acid [8, 2:45–52] | Monocalcium phosphate stays dissolved | More basic phosphates are expected; pH limit **OPEN** |

- **Temperature sets the hydrate in the slurry variant.** Above about 45 °C, anhydrous crystals can form [8, 3:64–68]. The granulator runs hotter than that.
- **The patent's calcium does not add up.** Example II feeds 0.86 mol Ca per mol P (1.71 ÷ 2), but its product analyses 0.96 (*calculated*). Other calcium in the feed or an inexact ratio could explain it; the text does not say.
- **We use 1.03 mol Ca per mol P (ASSUMED).** The EU consumption ranges give 1.01 when both upper ends are paired and 1.04 when both lower ends are (*calculated* from [1, Table 6.14]).

## Material balance

All values are *calculated* per 1,000 kg of product.

**Reactions**

- H₃PO₄ + CaCO₃ + H₂O → CaHPO₄·2H₂O + CO₂
- H₃PO₄ + CaCO₃ → CaHPO₄ + CO₂ + H₂O

**Inputs to the calculation**

- **Acid:** bought at 85%, the strength of `phosphoric-acid-purified-1`, and diluted to 60%. Its impurities are neglected (**ASSUMED**).
- **Limestone:** 97.3% CaCO₃, dry, as the stone in `lime-1`. The patent asks for at least 95% [3, 3:56–60]. All other stone minerals stay in the product unreacted (**ASSUMED**).
- **Limestone excess:** 3% over the acid. All acid reacts (**ASSUMED**).
- **Waste dust:** 2 kg with the product's composition (**ASSUMED**), the top of the reported 0–2 kg [1, Table 6.15].
- **Atomic masses** come from the `chemicals` package [14].

**Steps**

1. Solids made: 1,000 + 2 = 1,002 kg. At 18.0% P they hold 180.4 kg of P, or **5.823 kmol**.
2. Acid: 5.823 × 97.995 = 570.6 kg of H₃PO₄, or **671.3 kg at 85%** (413.3 kg of P₂O₅).
3. Dilution to 60% gives 951.0 kg and needs **279.7 kg** of water.
4. Limestone: 5.823 × 1.03 × 100.087 ÷ 0.973 = **616.9 kg**. Of this, 582.8 kg reacts.
5. CO₂: 5.823 × 44.010 = **256.3 kg**.
6. The solids must add up to 1,002 kg. This gives 4.373 kmol of dihydrate and 1.450 kmol of anhydrous salt.
7. Water: 380.4 kg comes with the diluted acid and 5.823 kmol forms in the neutralisation. Crystals bind 8.746 kmol and 18.0 kg stays as moisture. The rest, **309.7 kg**, evaporates.

| kg | P₂O₅ | Ca | Total mass |
| --- | ---: | ---: | ---: |
| **In:** phosphoric acid, 85% | 413.3 | 0.0 | 671.3 |
| **In:** dilution water | 0.0 | 0.0 | 279.7 |
| **In:** limestone | 0.0 | 240.4 | 616.9 |
| **Total in** | **413.3** | **240.4** | **1,568.0** |
| **Out:** DCP | 412.5 | 239.9 | 1,000.0 |
| **Out:** waste dust | 0.8 | 0.5 | 2.0 |
| **Out:** CO₂ from limestone | 0.0 | 0.0 | 256.3 |
| **Out:** water vapour | 0.0 | 0.0 | 309.7 |
| **Total out** | **413.3** | **240.4** | **1,568.0** |

**Residual: 0.0 kg before rounding.** The balance closes by construction, because the hydration split and the vapour are found by difference. Closure does not test the data. Rounded entries can differ from the totals by 0.1 kg.

**Product composition:** 751 kg dihydrate, 197 kg anhydrous salt, 17 kg unreacted CaCO₃, 17 kg other stone minerals and 18 kg moisture.

### Checks against the sources

| Quantity per tonne | This balance | EU range, acid route [1, Table 6.14] |
| --- | ---: | ---: |
| P₂O₅ | 0.413 t | 0.41–0.49 t |
| Ca | 0.240 t | 0.24–0.28 t |
| Water | 0.28 m³ | 0–0.45 m³ |

- **The upper end of the P₂O₅ range is unexplained.** 0.49 t of P₂O₅ holds 214 kg of P, more than a tonne of 18% product can carry. Losses, or products richer in P, may be included.
- **Granulator moisture fits.** With 5 to 8 kg of recycle at 1.8% moisture, and no evaporation in the granulator, the wet material holds 5.1–6.6% water. The patent reports 6–10% [3, 4:7–10].
- **The Polish data cannot serve as a balance.** Per tonne of P₂O₅ in the product, Fosfory lists 1,344 kg of H₃PO₄, below the 1,381 kg that the P₂O₅ itself needs. Its 463 kg of Ca(OH)₂ covers only 44% of the calcium for DCP [7, Table 2]. The flowsheet also shows CaCO₃ [7, Fig. 2], which the table leaves out.

### Sensitivity

One input changes at a time. Product P stays at 18.0% unless stated, and the hydration split is refitted.

| Case | 85% acid, kg | Limestone, kg | CO₂, kg | Evaporated, kg | Net ideal heat, kWh |
| --- | ---: | ---: | ---: | ---: | ---: |
| **Reference** | **671** | **617** | **256** | **310** | **182** |
| All dihydrate, 17.1% P | 638 | 586 | 243 | 244 | 131 |
| All anhydrous, 21.4% P | 799 | 735 | 305 | 560 | 371 |
| Acid at 58% H₃PO₄ | 671 | 617 | 256 | 342 | 204 |
| Acid at 63% H₃PO₄ | 671 | 617 | 256 | 264 | 151 |
| No limestone excess | 671 | 599 | 256 | 292 | 167 |
| 10% limestone excess | 671 | 659 | 256 | 352 | 216 |
| Limestone at 95% CaCO₃ | 671 | 632 | 256 | 325 | 194 |

**Compare products per kilogram of phosphorus, not per tonne.** The anhydrous and dihydrate cases differ by 25% in acid per tonne, but not at all per kilogram of P.

## Fluorine

All fluorine in the feeds is assigned to the product (**ASSUMED**). The EU data report fluorine in the exhaust as below detection or not available [1, Table 6.15]. The split between product, scrubber liquor and gas is **OPEN**.

| Acid | F brought by the acid | Product at 12% moisture | Within 2,000 mg/kg? |
| --- | ---: | ---: | --- |
| Feed grade, 1 part F per 100 parts P, the patent's upper limit [3, 3:21–27] | 1.80 kg | 1,610 mg/kg | Yes, with little margin |
| `phosphoric-acid-purified-1`, 1.29 mg/kg F | 0.9 g | About 1 mg/kg | Yes |
| `phosphoric-acid-1`, 54% P₂O₅ with 1.28% H₂SiF₆ | 7.75 kg | 6,930 mg/kg | **No** |

- **Limestone can use up the margin.** At its own legal limit of 350 mg/kg [4, Annex I, Section I, item 3] it adds 0.22 kg of F. The first case then rises to 1,810 mg/kg.
- **The library's purified acid is cleaner than feed grade needs.** Its fluorine figure rests on assumed splits, as its `DESIGN.md` says. A cheaper route that only defluorinates merchant acid would fit better. The library has none, and the EU document gives no data for this step [1, 6.4.3.1].
- **Defluorination leaves a phosphate-bearing residue.** It belongs to the acid purification, not to this plant.

## Energy

**Drying heat** is *calculated* from heats of formation at 25 °C [15, 16].

| Item | Limestone | Quicklime |
| --- | ---: | ---: |
| Heat released, dihydrate | 22 kJ/mol | 200 kJ/mol |
| Heat released, anhydrous | 5 kJ/mol | 183 kJ/mol |
| Heat released per tonne | 103 MJ | 1,142 MJ |
| Evaporation at 2,443 kJ/kg | 757 MJ | 753 MJ |
| **Net heat needed** | **654 MJ (182 kWh)** | **−389 MJ (surplus)** |

Values used, in kcal/mol: CaHPO₄·2H₂O −574.47, CaHPO₄ −433.65, calcite −288.46, CaO −151.79, H₃PO₄ in 3.6 H₂O −306.47 (interpolated), liquid water −68.315, water vapour −57.796 and CO₂ −94.051. One kcal is 4.184 kJ.

- **This is an ideal figure, not a fuel consumption.** It leaves out hot exhaust air, warm product and shell losses. A design needs a dryer heat balance.
- **It is consistent with plant data.** The acid route uses 37–348 kWh/t in total, of which 20–120 kWh is electricity. The ranges for gas and for fuel oil both start at zero [1, Table 6.14].
- **Lime may explain plants with little fuel.** The surplus above is a third of the reaction heat. The Klucze works used this effect, for monocalcium phosphate [7, p. 85 and Table 2]. Whether real losses leave enough heat is **OPEN**.
- **Polish plants:** Bonarka used 15 m³ of gas and 75 kWh, Fosfory 36 kg of fuel oil and 48 kWh (*calculated* per tonne of our product from [7, Table 2]). The oil figure is above the EU range of 0–28 kg.
- **Electricity: 20–120 kWh/t** for the whole plant [1, Table 6.14]. The share for crushing, recycle and fans is **OPEN**.

### Limestone or lime

| Per 1,000 kg of product | Limestone | Quicklime from `lime-1` |
| --- | ---: | ---: |
| Calcium feed | 617 kg | 359 kg |
| CO₂ at this plant, without fuel | 256 kg | 0 |
| CO₂ at the lime kiln, process and fuel | 0 | 350 kg |
| Dryer fuel | Needed | Possibly none |

- **Lime moves the CO₂ to the kiln and raises it.** The comparison leaves out dryer fuel, which adds CO₂ on the limestone side; that amount is **OPEN**.
- **Limestone is the reference** because the patent prefers it. Lime sometimes gave too much fine material [3, 3:53–55].

## Emissions, wastes and hazards

| Outlet | Amount per 1,000 kg | Basis |
| --- | --- | --- |
| CO₂ from limestone | 256 kg | *Calculated* |
| CO₂ from dryer fuel | **OPEN** | Needs the dryer heat balance |
| Exhaust gas | 1,950–7,800 m³ | [1, Table 6.15] |
| Dust | 0.13–25 mg per m³ of exhaust | [1, Table 6.15] |
| Waste water | 0–0.15 m³, with 0–5 g P per m³ | [1, Table 6.15]. Scrubber liquor can dilute the acid instead [1, 6.4.4.1.1] |
| Solid waste | 0–2 kg of dust, to fertiliser or disposal | [1, Table 6.15] |

**Hazards are not assessed.** A later design has to cover at least: corrosive acid sprayed at up to 63%, CO₂ released in enclosed equipment, hot gas and product, respirable dust, and fluoride in the gas if poorly purified acid is used.

## Links to the library

| Neighbour | Interface |
| --- | --- |
| `phosphoric-acid-purified-1` | **Supplies the acid.** Its 49,000 t/a of 85% acid would cover 73,000 t/a of DCP, almost our reference capacity. Its own sulfate target is not met, which matters more for food grade |
| `phosphoric-acid-1` | Feeds the purification. Not usable directly, see [Fluorine](#fluorine) |
| `limestone` in `lci/open` | Supplies crushed stone. Grinding to 200 mesh is a gap; `calcium-carbonate-ground-limestone-filler` is a possible stand-in |
| `lime-1`, `hydrated-lime-1` | Supply the lime variants. Hydrated lime releases less heat here, because slaking has already released part of it |
| `diammonium-phosphate-1` | Same type of plant: granulator, recycle, rotary dryer, screens, scrubber. Reuse its structure |
| `sodium-tripolyphosphate-1` | Competes for purified acid. No direct exchange |
| [Superphosphates](1642-superphosphates.md) (#1642) | **No overlap.** They are fertilisers made by acidulating rock; this product starts from purified acid and limestone |
| [Compound feed](980-compound-feed.md) (#980) | Possible user, inside its mineral and vitamin blend. That brief does not name the phosphate |
| [Toothpaste](1638-toothpaste.md) (#1638) | Uses DCP as a polishing agent in one recipe. That needs the precipitated variant, not feed granules |

## Open points and next deliverable

1. Measured product phases: dihydrate, anhydrous, monocalcium phosphate and residual limestone, on one plant sample.
2. Real calcium-to-phosphorus feed ratio and limestone conversion.
3. Dryer heat balance: exhaust flow and temperature, fuel per tonne, and heat lost.
4. Fluorine split, and a defluorinated feed-grade acid with its residue.
5. Electricity by step, including crushing and recycle.
6. New Wales: the DCP share of its products and the calcium source.
7. Limestone grinding to 200 mesh as a library supply.

**Next deliverable: a block flow diagram with a phosphorus, calcium, water, fluorine and heat balance**, with the recycle loop as a stream. Settle points 1 to 3 first. No 3D work follows from this brief.

## Priority recommendation

**Keep P3.** The route is industrial, simple, and closes on phosphorus and calcium. Most of its burden will come from the purified acid, which the library already has as a concept entry. Raise it if a feed or livestock process needs a phosphate supply.

## Source register

Read on 30 December 2026. Only facts were taken, restated in our own words. No text, table or figure is copied.

| No. | Source | Used for | Reuse |
| --- | --- | --- | --- |
| 1 | European Commission, [Reference Document on Best Available Techniques for the Manufacture of Large Volume Inorganic Chemicals – Solids and Others](https://eippcb.jrc.ec.europa.eu/sites/default/files/2019-11/lvic-s_bref_0907.pdf), August 2007, Section 6.4, pp. 321–337. [Copy read](https://eipie.eu/wp-content/uploads/2025/06/lvic-s_bref_0907.pdf). Its feed-phosphate data come from the industry association CEFIC-IFP, 2004 | Routes, capacities, consumption, emissions | Commission document, reuse allowed with acknowledgement under Decision 2011/833/EU |
| 2 | [Regulation (EU) 2022/1104](https://eur-lex.europa.eu/eli/reg/2022/1104/oj), amending the Catalogue of feed materials, entry 11.3.1 | Product name, Ca/P limit, hydrates | EU law, as source 1 |
| 3 | [US 3,467,495](https://patents.google.com/patent/US3467495A/en), F. T. Nielsson, Preparation of calcium phosphates, 1969. Read as a scan; the web text misprints the phosphorus content of Example II | Process conditions, plant examples | US patent text, generally free of copyright under USPTO terms |
| 4 | [Directive 2002/32/EC](https://eur-lex.europa.eu/eli/dir/2002/32/2019-11-28), undesirable substances in animal feed, consolidated version of 28 November 2019. Later changes not checked | Fluorine limits | EU law, as source 1 |
| 5 | [US 3,012,852](https://patents.google.com/patent/US3012852A/en), Stabilized calcium phosphates and process therefor, 1961 | Loss of crystal water | As source 3 |
| 6 | [Regulation (EU) No 231/2012](https://eur-lex.europa.eu/eli/reg/2012/231/2024-04-23), specifications for food additives, consolidated version of 23 April 2024. Later changes not checked | Food grade | EU law, as source 1 |
| 7 | Kowalski, Z. et al., [Comparative evaluation of calcium feed phosphate production methods using life cycle assessment](https://www.journals.pan.pl//Content/123234/PDF/10_AE_VOL_33_1_2007_Kowalski_Comparative.pdf), *Archives of Environmental Protection* 33(1), 2007, pp. 83–94 | Polish plants. Used for comparison only, not in the balance | The file carries a 2007 copyright notice. The journal now publishes under CC BY-SA 4.0. Treated as facts only |
| 8 | [US 4,312,843](https://patents.google.com/patent/US4312843A/en), Dicalcium phosphate dihydrate having improved monofluorophosphate compatibility, 1982 | Slurry variant: pH and temperature | As source 3 |
| 9 | US EPA, [2024 Chemical Data Reporting, public CSV files](https://www.epa.gov/system/files/other-files/2026-04/2024-cdr-public-csv-data.zip), April 2026. Volumes converted from pounds | US plants and volumes | US federal work, no copyright |
| 10 | Florida Department of Environmental Protection, [SIP Submittal 2017-04, Polk SO₂](https://floridadep.gov/sites/default/files/SIP%202017-04%20Polk%20SO2%20Final%20Submittal.pdf), 1 December 2017 | Units at New Wales | State record, no licence stated. Facts only |
| 11 | Mosaic, [New Wales fact sheet](https://mosaicfloridaphosphate.com/wp-content/uploads/2025/07/New-Wales-Fact-Sheet.pdf), August 2023 | Product names | All rights reserved. One fact |
| 12 | North Carolina Division of Air Quality, [draft permit review for PCS Phosphate, Aurora](https://deq.nc.gov/air-quality/permits/public-communication/notices/draft-review/20221104pcsrevpdf/open), 2022 | Flowsheet of the planned line | As source 10 |
| 13 | North Carolina Division of Air Quality, [permit review for PCS Phosphate, Aurora](https://www.deq.nc.gov/permit-review-pcs-phosphate-company-inc-aurorapdf/open), 2025 | Withdrawal of that line | As source 10 |
| 14 | C. Bell et al., [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2, `elements.periodic_table` | Atomic masses | MIT |
| 15 | National Bureau of Standards, [Technical Note 270-6](https://nvlpubs.nist.gov/nistpubs/Legacy/TN/nbstechnicalnote270-6.pdf), 1971, pp. 30, 44 and 45 | Heats of formation of calcium compounds | US federal work |
| 16 | National Bureau of Standards, [Technical Note 270-3](https://nvlpubs.nist.gov/nistpubs/Legacy/TN/nbstechnicalnote270-3.pdf), 1968, pp. 13, 87 and 106 | Heats of formation of water, phosphoric acid and CO₂ | US federal work |

**Not used for any value:** [Phosphoric Acid and Phosphates](https://doi.org/10.1002/14356007.a19_465.pub4) (Ullmann), of which we read only the scope notes in the issue, and the USLCI dataset named there, which was not opened.

**Library records.** The entries named above. Data under CC BY 4.0.
