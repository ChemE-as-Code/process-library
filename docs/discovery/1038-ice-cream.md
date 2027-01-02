---
stage: design-brief/v1
issue: 1038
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
    document: 1038-ice-cream.md
    issue: 1038
    author: claude
  sha256: 8aa8537bf68e801383baad526d3a7a6fe2ed8a47ce133580ff1af041c7867202
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: 'Product and functional unit: 1 t at -18 °C at the cold-store gate, equal to 1.727 m3.
          Reference size is an assumed 5,000 L/h, or 11,600 t/a at 4,000 h.'
      feeds:
        state: present
        evidence: 'Mass balance: per tonne 297.9 kg of cream, 93.4 kg skim milk powder, 165 kg sugar,
          5.2 kg stabiliser and emulsifier and 469.6 kg of water.'
      product_grade_state:
        state: present
        evidence: 'Product and functional unit: hardened vanilla dairy ice cream with 10.5% milk fat,
          37.5% total solids and 90% overrun (0.579 kg/L), meeting the US standard of identity.'
      route:
        state: present
        evidence: 'Variants and demonstrated scale: continuous freezing, tub filling and tunnel hardening.
          Extruded and moulded sticks are later variants.'
      boundary:
        state: present
        evidence: 'Plant boundary: ingredient intake to the buffer cold store, with cleaning and refrigeration.
          Farming, dairy feeds, packaging manufacture, distribution and wastewater treatment are outside.'
      assumptions:
        state: present
        evidence: Mix composition, 3% loss, 55% of water frozen at -6 °C, 75% heat recovery and the -45
          °C evaporation level are labelled as assumed where they are introduced.
      comparison:
        state: present
        evidence: 'Comparison with plants: a calculated 42 kWh/t for the product cooling duty beside a
          median of 495 kWh/t for 20 audited US plants. The difference in scope is stated.'
      target:
        state: present
        evidence: 'Open points, next deliverable: an energy and mass balance for one line at 5,000 L/h
          that adds the missing loads and is checked against 261 to 362 kWh/m3.'
    consistency:
      confirmed: true
      evidence: 'The eight items agree. Recomputed: the cream and powder equations, 1,030.93 kg on both
        sides, density, 104% overrun limit, freezing-point results at -6 and -18 °C, the 311.2 MJ/t duty,
        42.3 kWh/t, pasteurisation heat, unit conversions of the audit values and the 8.9 kg/t BOD load.
        The COP values of utility-ice-water (4.41) and utility-brine-minus-30 (1.954, 59% of Carnot) fit
        the factors used.'
    sources:
      confirmed: false
      evidence: 'Confirmed: [3] overrun 75-120%; [4] fat, solids and weight limits, 175 °F for 25 s; [5]
        plant UD1018 only; [6] line ratings; [7] brine temperatures, 5,000-10,000 L/h layout; [8] 45-63%
        frozen; [9] 438,000 t/a and 1,200 t/d; [10] 13 lines, 90 t/d; [12] 140 bar, 4 °C, 2 h at -35 °C;
        [13] 13.45% and 14.8% means, 7,427 L; [14] 334 kJ/kg, 6,003 J/mol, freezing equation; [16] ammonia,
        energy benchmark not applicable; [18] ammonia. The [5] database, recounted with the stated selection,
        gives 19 plants, a median of 282 kWh/m3 and a middle half of 259-357. Unread: [1] (service outage
        page), [2a-c] (HTTP 404), [11] and [17] (robots.txt). [15]''s figure values are not in the text;
        only its frozen-juice basis was located. [13]''s 1.33-40.5% range was not located in its poorly
        scanned text.'
    open:
    - 'The brief says it should not become a process folder until refrigeration power per step and the
      drive, fan, defrost and cold-store loads have a source or an agreed assumption. Needed: that source,
      or a person''s agreement to assumed loads.'
    - 'Sources not read: [1] the JRC food and dairy document (service outage page) carries the composition
      and process ranges; [2a-c] USDA records (HTTP 404) the cream and milk powder compositions behind
      the mass balance; [11] (robots.txt) the commercial status; [17] 40 CFR 405 (robots.txt) the BOD5
      factors; [15] Fig. 4.6 (values only in a chart) 659, 37 and 92 Btu/lb; [13] the 1.33-40.5% range
      (not located in the scan text). Needed: a person''s reading, first [1] and [2].'
    - 'Source [5] nearly reproduces the energy check but not exactly: the brief gives 20 plants and a
      median of 287 kWh/m3, a recount of the database file of 1 January 2027 gives 19 and 282. Needed:
      the list of audit records used.'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Measured freezing curve for this recipe and the tunnel residence time.
    - Tub format, packaging mass, cleaning water and chemicals.
    - A refined sugar producer and a cold utility near -45 °C, both missing in the library.
---
# Ice cream: hardened vanilla dairy ice cream in tubs

[Issue #1038](https://github.com/ChemE-as-Code/process-library/issues/1038) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · priority P2

**Proposed brief, unreviewed.** Discovery only: no process ID is reserved.

**Recommendation: model one continuous freezing line that fills tubs and hardens them in an air tunnel.** The
product is a vanilla dairy ice cream with 10.5% milk fat and 90% overrun. One tonne fills 1.73 m³.

- **Ingredients:** 298 kg of cream, 93 kg of skim milk powder, 165 kg of sugar, 5 kg of stabiliser and emulsifier
  and 470 kg of water per tonne, at an ASSUMED loss of 3%.
- **Cooling the product itself:** 311 MJ/t (86 kWh/t). Freezing takes about half.
- **Main finding:** that duty explains about 42 kWh/t of electricity. Audited US ice cream plants use a median of
  about 495 kWh/t for the whole site. **A model built only on the product heat balance would miss most of the
  power demand.**

**ASSUMED** marks our own choices, *calculated* marks results worked out here, **OPEN** marks what is missing.
Numbers in brackets point to the source register.

## Product and functional unit

**Functional unit:** 1 t of hardened ice cream at −18 °C at the cold-store gate, net of packaging. This equals
**1.727 m³** at 90% overrun.

| Component | wt% of mix | Status | Typical range [1, p. 346] |
| --- | ---: | --- | ---: |
| Milk fat | 10.5 | ASSUMED | 6–12 |
| Milk solids-not-fat | 10.5 | ASSUMED | 7.5–11.5 |
| Sucrose | 16.0 | ASSUMED | 13–18 (all sugars) |
| Stabiliser and emulsifier | 0.5 | ASSUMED | Not given |
| **Total solids** | **37.5** | sum | – |
| Water | 62.5 | by difference | – |

For comparison, US food composition data list vanilla ice cream at 11.0% fat and 61.0% water [2a]. Vanilla flavour
is left out of the balance; its dose is **OPEN**.

### Overrun and density

**Overrun** is the volume of air added, as a percentage of the mix volume. With a mix density of 1.10 kg/L
(ASSUMED):

- Product density = 1.10 / (1 + 0.90) = 0.579 kg/L.
- Volume = 1,000 / 0.579 = 1,727 L/t, of which 909 L is mix and 818 L is air.
- The mass of the air, about 1 kg/t, is left out.

Mainstream ice cream is described as preferably at 75–120% overrun [3, para. 0067], so 90% is an ASSUMED point
inside that range.

| Overrun | Density, kg/L | Volume, m³/t | Total solids, kg/L |
| ---: | ---: | ---: | ---: |
| 60% | 0.688 | 1.455 | 0.258 |
| **90%** | **0.579** | **1.727** | **0.217** |
| 100% | 0.550 | 1.818 | 0.206 |

### Legal limits used

The grade follows the US standard of identity [4, § 135.110(a)(2)]. UK or EU naming rules were not checked.

| Requirement | Limit | This product |
| --- | ---: | ---: |
| Milk fat | At least 10% | 10.5% |
| Nonfat milk solids, at 10% fat | At least 10% | 10.5% |
| Weight | At least 4.5 lb/gal = 0.539 kg/L | 0.579 kg/L |
| Total solids | At least 1.6 lb/gal = 0.192 kg/L | 0.217 kg/L |

The weight limit binds first: 1.10 / 0.539 − 1 gives a **maximum overrun of 104%** for this mix.

## Plant boundary

| Inside | Outside |
| --- | --- |
| Ingredient intake and chilled storage | Farming, cream and milk powder production, sugar refining |
| Mixing, homogenisation, pasteurisation, cooling, ageing | Making tubs, lids and cases |
| Continuous freezing with air, tub filling, tunnel hardening | Inclusions, coatings, cones and sticks |
| Buffer cold store up to dispatch | Off-site cold storage, distribution, retail |
| Cleaning in place, refrigeration, steam or hot water | Wastewater treatment |

Packaging materials enter as purchases. Their mass per tonne is **OPEN**. The duty calculated below stops where the
product reaches −18 °C; the load of the cold store is **OPEN**.

## Variants and demonstrated scale

| Variant | Scale found | Decision |
| --- | --- | --- |
| **Continuous freezing, tub filling, tunnel hardening** | 20 US plants reporting only ice cream: median 14,800 t/a, range 2,400–43,800, *calculated* from gallons at an ASSUMED 0.579 kg/L [5]. The audits do not name the hardening equipment | **Selected.** Fewest steps, no coating or stick, and the best energy record |
| Extruded sticks and sandwiches, hardened on trays [7] | Vendor offers lines of 18,000–43,200 pieces/h [6]. No named plant found | Later variant. Needs piece mass, coating and wrapping data |
| Moulded sticks, frozen in moulds in brine at −40 to −38 °C [7] | Vendor offers 10,000–43,000 pieces/h [6]. No named plant found | Later variant. Different freezer and lower cold level |
| Low-temperature extrusion after the freezer | Patent proposal without a plant rate [8, 5:59-63] | Not selected. Could shorten or replace the tunnel |

**Named sites.** These make mixed ranges, so they show scale and not the selected product:

- **Leeming Bar, UK (Froneri):** stated capacity 438,000 t/a [9, p. 2]. This equals the permit limit of 1,200 t/d
  [9, p. 14] over 365 days, so it is a ceiling and not output.
- **Gloucester, UK (Unilever at the permit date):** 13 production lines, limited to 90 t/d [10, p. 15].
- **Unilever, 2025:** an ice cream supply chain across 60 countries with 35 factory production lines. The page's own
  summary says 35 factories instead [11]. It is used only as evidence of commercial operation.

**Reference size (ASSUMED):** 5,000 L/h of product, the low end of a vendor plant layout [7, Fig. 21.31].
5,000 × 0.579 = 2,895 kg/h. At 4,000 h/a this gives 11,600 t/a. The 20 audited plants ran a median of 4,140 h/a
[5].

## Process steps

| Step | Value for the model | Source |
| --- | --- | --- |
| Blending and homogenisation | 70–75 °C; 140 bar | [1, p. 346]; [12, para. 0064] |
| Pasteurisation | 83 °C for at least 25 s | 80–85 °C in [1, p. 346]. The US minimum is 175 °F (79.4 °C) for 25 s [4, § 135.3] |
| Cooling and ageing | 4 °C for at least 4 h | 4–24 h at chill temperature [1, p. 346]; 4 °C [12, para. 0064] |
| Continuous freezing with compressed air | Outlet −6 °C | [1, p. 346] |
| Filling | Tub size **OPEN** | – |
| Tunnel hardening | Air at −35 °C, product to −18 °C | Tunnel at −30 to −40 °C [1, p. 346]; −18 °C mean product temperature is ASSUMED |

The 25 s hold follows US law. The EU document gives 2–15 s [1, p. 346]. Tunnel residence time is **OPEN**: a patent
hardens 500 mL cartons for 2 h at −35 °C, on laboratory scale [12, para. 0065].

## Mass balance

**Loss: 3% of the mix, ASSUMED**, all as mix composition. Mix made = 1,000 / 0.97 = 1,030.93 kg.

**Ingredient compositions** [2b, 2c]:

- Cream has 36.1% fat and 6.21% nonfat solids (protein, carbohydrate and ash).
- Skim milk powder has 0.77% fat and 96.13% nonfat solids.
- Sugar, stabiliser and emulsifier are ASSUMED dry.

Fat and nonfat solids must each reach 0.105 × 1,030.93 = 108.25 kg. With C for cream and S for powder:

- 0.361 C + 0.0077 S = 108.25
- 0.0621 C + 0.9613 S = 108.25

This gives C = 297.86 kg and S = 93.36 kg.

| Stream, kg per t of product | Total | Fat | Total solids |
| --- | ---: | ---: | ---: |
| Cream | 297.86 | 107.53 | 126.03 |
| Skim milk powder | 93.36 | 0.72 | 90.47 |
| Sugar | 164.95 | 0 | 164.95 |
| Stabiliser and emulsifier | 5.15 | 0 | 5.15 |
| Added water | 469.61 | 0 | 0 |
| **In** | **1,030.93** | **108.25** | **386.60** |
| Ice cream | 1,000.00 | 105.00 | 375.00 |
| Lost mix | 30.93 | 3.25 | 11.60 |
| **Out** | **1,030.93** | **108.25** | **386.60** |

**The balance closes by construction**: added water is found by difference, and the lost mix is set by the 3%.
It does not prove that a plant closes. Packaging, cleaning water and start-up losses are not in the table.

**How uncertain is the loss?** EPA's 1974 study of ten US ice cream plants found 1.33–40.5% of the incoming BOD₅ in
the raw wastewater, with a mean of 13.45% [13, Table 11, p. 48]. The text of the same report gives a mean of 14.8%
[13, p. 47]. The data are 50 years old, and a current plant figure is **OPEN**.

## Heat and refrigeration

### Frozen water

A patent states that 45–63% of the water is frozen at −5 to −7 °C [8, 5:38-41]. The reference case takes **55% at
−6 °C (ASSUMED)**.

The value at −18 °C comes from the freezing-point equation for ideal solutions [14, eq. 10]:

ln x = (6,003 / 8.314) × (1/273.15 − 1/T), where x is the mole fraction of water in the unfrozen liquid.

1. Solutes per kg of mix: sucrose 0.467 mol, lactose 0.162 mol and milk salts 0.134 mol, together 0.763 mol. Lactose
   is taken as the carbohydrate in the milk solids. The salts are the ash at an ASSUMED 65 g/mol of particles.
2. At −6 °C, x = 0.9424. Liquid water is 0.763 × 0.9424 / 0.0576 × 0.018 = 0.225 kg, so 64% of 0.625 kg is ice.
3. The ideal result is above the ASSUMED 55%. The gap, 9% of the water, is treated as bound water that never freezes.
4. At −18 °C, x = 0.830. The same steps give 0.067 kg of liquid water, or 89% ice. Less the bound water, **80% is frozen**.

The product then holds 0.80 × 62.5 = 50 wt% ice. No measured freezing curve for this recipe was found. **OPEN**.

### Cooling duty

Specific heats are *calculated* from the component equations in [14, Table 2 and eqs. 5–7]: 3.25 kJ/(kg K) for warm
mix, 3.22 near 2 °C, 2.50 for the part-frozen product at −3 °C and 2.31 at −12 °C. The latent heat is 334 kJ/kg of
ice [14, p. 6]. All rows use 1,030.93 kg of mix, as if every loss happened after hardening (ASSUMED).

| Step | Calculation, kJ per kg of mix | MJ/t | kWh/t |
| --- | --- | ---: | ---: |
| Cooling the mix, 28.25 → 4 °C | 3.25 × 24.25 | 81.2 | 22.6 |
| Freezing, 4 → −6 °C | 3.22 × 4 + 0.625 × 0.55 × 334 + 2.50 × 6 | 147.1 | 40.9 |
| Hardening, −6 → −18 °C | 0.625 × (0.802 − 0.55) × 334 + 2.31 × 12 | 82.8 | 23.0 |
| **Total** | | **311.2** | **86.4** |

The mix leaves the pasteuriser's heat recovery at 28.25 °C. This follows from 75% regeneration on a feed at 10 °C
heated to 83 °C, both ASSUMED: 83 − 0.75 × 73 = 28.25.

**Not included, all OPEN:** heat from the freezer's scraper drive, tunnel fans, defrosting, packaging cooled with the
product, heat leaks and the cold store.

| Case | Total cooling, MJ/t |
| --- | ---: |
| Reference | 311 |
| 45% frozen at the freezer outlet | 313 |
| 63% frozen at the freezer outlet | 310 |
| No bound water: 64% at −6 °C, 89% at −18 °C | 329 |
| 50% regeneration | 372 |
| 90% regeneration | 275 |
| 13.45% loss, the 1974 mean for BOD₅ applied to all mix | 349 |

The freezer outlet mainly shifts load between freezer and tunnel. **Heat recovery matters more for the total.**

### Electricity for this duty

| Step | Cold supply | Electricity per kWh of cold | kWh/t |
| --- | --- | ---: | ---: |
| Cooling the mix | `utility-ice-water`, 1 °C | 0.252 | 5.7 |
| Freezing | `utility-brine-minus-30` | 0.554 | 22.6 |
| Hardening | Ammonia evaporating at −45 °C, no library entry | 1 / 1.64 = 0.610 | 14.0 |
| **Total** | | | **42.3** |

The −45 °C level is ASSUMED, 10 K below the tunnel air. Its COP is an estimate: the Carnot value between −45 °C and
37 °C is 228.15 / 82 = 2.78, times the 59% of Carnot that `utility-brine-minus-30` reaches, gives 1.64. The two
library figures include their circulation pumps; the third does not.

### Comparison with plants

US energy audits record yearly electricity, gas and output in thousand gallons [5]. The selection takes every record
under industry code 2024 whose product is only "ice cream" or "hard packed ice cream" and whose output is in that
unit. Of 23 records, two were dropped because outputs above five billion gallons cannot be right, and one because it
has no electricity figure. The 20 plants were audited between 1982 and 2019.

| Whole site, 20 plants | Electricity | Fuel |
| --- | ---: | ---: |
| Median, kWh/m³ | 287 | 162 |
| Middle half, kWh/m³ | 261–362 | 97–234 |
| **Median, kWh/t at 0.579 kg/L** | **495** | **280** |
| Middle half, kWh/t | 450–625 | 167–404 |

The gallons are ASSUMED to be finished ice cream, not mix, at this product's density. Density at the plants is
unknown, so **kWh/m³ is the firmer number**.

A US industry guide estimates 659 Btu/lb (426 kWh/t) of electricity for refrigeration and 37 Btu/lb (24 kWh/t) for
the rest [15, Fig. 4.6, p. 27]. It derives the freezing part from frozen juice, so it is weak evidence for ice cream.
It leaves cleaning out [15, p. 25].

**The calculated 42 kWh/t is about 9% of the audited median.** The comparison mixes scopes: the audits cover the
whole site. Likely contributors to the difference are the omitted loads listed above, part-load running, compressed
air, pumps and packing machines. How much each one adds is **OPEN**. The first model should carry these loads as
separate items, not hide them in a lower COP.

The EU energy benchmarks for dairies cover milk, cheese, powder and fermented milk. The regulator found that they do
not apply to the Gloucester site [16, p. 17], so they are not used here.

### Pasteurisation heat

1,030.93 × 3.25 × 73 × (1 − 0.75) = 61 MJ/t, or **17 kWh/t** of heat to the product. At 50% regeneration it doubles
to 34 kWh/t. The US guide estimates 92 Btu/lb (59 kWh/t) of steam [15, Fig. 4.6, p. 27]. Hot water for cleaning and
boiler losses are **OPEN**; they are part of the audited fuel use.

Homogenisation at 140 bar needs at least 14 MPa × 0.937 m³ = 13.1 MJ/t, or 3.6 kWh/t, before pump and motor losses.
Its heating effect on the mix is not credited.

## Water, wastewater and refrigerant

**Water in the product:** 470 kg/t is added as an ingredient.

**Organic load.** US rules convert fat, protein and carbohydrate to BOD₅ with factors of 0.890, 1.031 and 0.691
[17, § 405.81(b)].

- The mix holds 10.5% fat, 4.10% protein and 22.03% carbohydrate. Stabiliser is counted as carbohydrate (ASSUMED).
- BOD₅ = 105 × 0.890 + 41.0 × 1.031 + 220.3 × 0.691 = 288 kg per t of mix, or 297 kg per t of product.
- If the whole 3% loss goes to the drain, the load is **8.9 kg of BOD₅ per tonne**. At the 1974 mean loss of 13.45%
  it is 45 kg/t.

**Wastewater volume.** Neither figure below describes the selected line:

| Source | Basis | m³/t |
| --- | --- | ---: |
| Twelve US plants, 1974 [13, Table 14, p. 54] | Mean 7,427 L per 100 kg BOD₅ received, × 2.97 | 22 |
| Same, range | 767–13,144 L per 100 kg | 2.3–39 |
| One US plant, 2020, ice cream and beverages [5, UD1018] | 38,169 / 31,000 gal/gal × 1.727 | 2.1 |

The 2020 plant bought 87,924 / 31,000 × 1.727 = 4.9 m³ of water per tonne. Its beverages make the tonne basis
uncertain. Cleaning water and chemicals for the reference line are **OPEN**.

Both UK sites treat effluent on site before the sewer [9, p. 2; 10, p. 2]. Leeming Bar reuses part of the treated
water after reverse osmosis [9, p. 2].

**Refrigerant: ammonia.** It is the only refrigerant in Gloucester's manufacturing processes [16, p. 10] and the main
one at Leeming Bar [18, p. 10]. Charge and losses at an ice cream plant are **OPEN**. Ammonia hazards: **not
assessed**.

## Library overlap

Checked 2026-12-29 in `coverage.yaml`, `processes/`, `lci/open/` and `docs/discovery/`. **None contains ice cream.**

| Entry | Relation |
| --- | --- |
| [#760 market milk and cream](760-market-milk-cream.md) | Its surplus cream (40% fat, unpasteurised) could supply this plant after its own treatment. This brief uses 36.1% cream |
| [#762 dairy powders](762-dairy-powders.md) | Skim milk powder is the milk solids feed |
| [#764 cultured dairy](764-cultured-dairy-products.md) | Yoghurt, not frozen. A frozen yoghurt variant would need it |
| [#766 dairy spreads and desserts](766-dairy-spreads-desserts.md) | Dulce de leche, stored at room temperature. No overlap in steps |
| [#943 dairy products](943-dairy-products.md) | Non-dairy coffee creamer powder. No overlap |
| [#716 locust bean gum](716-locust-bean-gum.md), [#711 carrageenan](711-carrageenan.md), [#714 guar gum](714-guar-gum.md) | Possible stabilisers |
| Sugar | `bioethanol-sugarcane-1` makes ethanol. No refined sugar entry found: a feed gap |
| `lci/open/` | Electricity, heat and steam only. No dairy or food dataset |

**Is the library's cold low enough?**

| Utility | Supply | Fit |
| --- | ---: | --- |
| `utility-chiller` | 6 °C | Too warm for 4 °C mix; could take the first part of the cooling |
| `utility-ice-water` | 1 °C | Fits mix cooling and ageing |
| `utility-brine-minus-15` | −15 °C | Colder than the −6 °C outlet, but with a small temperature difference |
| `utility-brine-minus-30` | −30 °C | Fits the continuous freezer (ASSUMED, supply through brine instead of evaporating ammonia) |
| None | below −30 °C | **Gap.** Tunnel air at −35 °C needs a colder level |

## Open points

1. Metered refrigeration power per step, with output in both tonnes and litres.
2. Scraper drive, fan, defrost and cold-store loads.
3. A measured freezing curve for this recipe.
4. Mix and product losses, and how much is reworked.
5. Cleaning water, chemicals and hot water per run.
6. Tub format, packaging mass and tunnel residence time.
7. A named plant that makes mainly tubs, with its actual output.
8. A refined sugar producer and a cold utility near −45 °C.

**Next deliverable:** a one-line energy and mass balance at 5,000 L/h that adds the missing refrigeration loads one by
one and checks the sum against 261–362 kWh/m³. It should not start as a process folder until points 1 and 2 have a
source or an agreed assumption.

## Source register

Only facts and our own calculations are used. No text, table or figure is copied. Patent locations are column:line or
paragraph number.

1. [European Commission JRC, *BAT Reference Document for the Food, Drink and Milk Industries*](https://eippcb.jrc.ec.europa.eu/reference/food-drink-and-milk-industries-0),
   JRC118627, 2019, section 5.2.6, p. 346. Reuse allowed with acknowledgement (Decision 2011/833/EU). Read from an
   incomplete web.archive.org copy whose text drops repeated characters. The upper limit of 11.5% for nonfat solids was
   read as such from "1.5"; check it against a full copy. Ice cream energy data elsewhere in the document: **not
   checked**. Used for composition and operating ranges.
2. [USDA FoodData Central](https://fdc.nal.usda.gov/), SR Legacy, public domain (CC0):
   (a) [167575](https://fdc.nal.usda.gov/food-details/167575/nutrients), vanilla ice cream;
   (b) [170859](https://fdc.nal.usda.gov/food-details/170859/nutrients), heavy whipping cream;
   (c) [170877](https://fdc.nal.usda.gov/food-details/170877/nutrients), nonfat dry milk. Used for compositions.
3. [US 2018/0084801 A1](https://patents.google.com/patent/US20180084801A1/en), *Frozen aerated confectionery product
   and a method for preparing such a product*, para. 0067. US patent text is generally free of copyright. Overrun range.
4. [21 CFR 135.3 and 135.110](https://www.govinfo.gov/content/pkg/CFR-2024-title21-vol2/pdf/CFR-2024-title21-vol2-sec135-110.pdf),
   2024 edition, pp. 542–543. US government work, public domain. Legal limits and pasteurisation.
5. Industrial assessment database, funded by the US Department of Energy,
   [full download](https://itac.university/storage/ITAC_Database.zip), file of 29 December 2026, sheet ASSESS. No licence
   stated. Records used for energy: AM0005, AM0230, CO0052, CO0077, CO0559, GT0640, IA0125, MA0003, ME0251, OK0704,
   SD0271, SU0481, TN0153, UD0180, UL0244, UM0272, UU0057, WI0050, WI0138, WV0244. Dropped: CO0454, ME0248, UU0095.
   Water: [UD1018](https://itac.university/assessment/UD1018), in thousand gallons as shown on
   that page. Screening only.
6. Tetra Pak, [*Ice cream sticks*](https://www.tetrapak.com/en-ie/solutions/categories/ice-cream/sticks), web page.
   All rights reserved, no open licence. Line ratings only, no model input.
7. Tetra Pak, [*Dairy Processing Handbook*, chapter "Ice cream"](https://dairyprocessinghandbook.tetrapak.com/chapter/ice-cream),
   section "Moulding process" and Fig. 21.31. Status as source 6. Brine temperature and layout size only.
8. [US 6,082,120 A](https://patents.google.com/patent/US6082120A/en), *Apparatus and process for cooling foam products*,
   column 5, read from the page scan. Status as source 3. Frozen water fraction.
9. Environment Agency, [permit EPR/BP4062IB/V012](https://assets.publishing.service.gov.uk/media/66c492bd2e8f04b086cdf44d/Application_Variation_Permit_Issued_-_09082024.pdf),
   Leeming Bar Ice Cream Factory, 2024, pp. 2 and 14. Open Government Licence v3.0. Scale and effluent.
10. Environment Agency, [permit EPR/AP3530KM/V006](https://assets.publishing.service.gov.uk/media/65965e17614fa2000df3a88d/Application_Variation_Notice_Issued_-_19122023.pdf),
    Gloucester Ice Cream Factory, 2023, pp. 2 and 15. Licence as source 9. Scale and effluent.
11. Unilever, [*How AI is transforming Unilever Ice Cream's end-to-end supply chain*](https://www.unilever.com/news/news-search/2025/how-ai-is-transforming-unilever-ice-creams-end-to-end-supply-chain/),
    2025, read from a web.archive.org copy. No open licence. Commercial status only.
12. [US 2008/0069940 A1](https://patents.google.com/patent/US20080069940A1/en), *Process for making frozen aerated
    confections*, Example 2, paras. 0064–0065. Status as source 3. Process conditions on laboratory scale.
13. US EPA, [*Development Document … Dairy Product Processing*](https://19january2021snapshot.epa.gov/sites/static/files/2018-09/documents/dairy-products_dd_1974.pdf),
    EPA-440/1-74/021a, May 1974, pp. 47, 48 and 54. EPA publication based on a contractor's study; no licence stated.
    Used as a dated comparison for losses and wastewater, not as an input to the balance.
14. M. E. Castell-Perez, [*Freezing of Food*](https://vtechworks.lib.vt.edu/bitstream/handle/10919/93254/Freezing_Food.pdf),
    in *Introduction to Biosystems Engineering*, ASABE and Virginia Tech Publishing. CC BY 4.0. Specific heats, latent
    heat and freezing equation. It cites Choi and Okos (1986), **not read**.
15. Lawrence Berkeley National Laboratory, [*Energy Efficiency Improvement and Cost Saving Opportunities for the Dairy
    Processing Industry*](https://www.osti.gov/servlets/purl/1171534), LBNL-6261E, 2011, pp. 25 and 27. US
    government-funded report, no open licence stated. Comparison only.
16. Environment Agency, [decision document, Gloucester](https://assets.publishing.service.gov.uk/media/65965e34c23a10000d8d0b44/Application_Variation_Decision_Document_-_19122023.pdf),
    2023, pp. 10 and 17. Licence as source 9. Refrigerant and benchmark scope.
17. [40 CFR part 405, subpart H](https://www.ecfr.gov/current/title-40/part-405/subpart-H), § 405.81. Status as
    source 4. BOD₅ factors.
18. Environment Agency, [decision document, Leeming Bar](https://assets.publishing.service.gov.uk/media/66c492ced10184fe9b13e41e/Application_Variation_Decision_Document_-_09082024.pdf),
    2024, p. 10. Licence as source 9. Refrigerant.

**Not opened, no values used:** Ullmann, *Ice Cream and Frozen Desserts* (licensed); Konstantas, Stamford and Azapagic,
*Environmental impacts of ice cream*, J. Cleaner Prod. 209 (2019) 259–272; the energy.gov.au case study of Golden
North.
