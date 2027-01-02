---
stage: design-brief/v1
issue: 1156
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
    document: 1156-fish-seafood-processing.md
    issue: 1156
    author: claude
  sha256: 646b9179f61e62f4d5e4b11b4cfb210b5c1e0117ca59eeaa9788439a7cb2c5f3
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Functional unit is 1,000 kg of whole fishmeal at 8.5% moisture with 481 kg of oil. Evidence
          of commercial scale proposes 740 t/d of raw fish over a 196-day season.
      feeds:
        state: present
        evidence: Mass balance takes 3,834.8 kg of whole Gulf menhaden (16.11% protein, 15.40% fat, 63.98%
          water, 4.51% ash) with unloading water, cleaning water and 12.7 kg of acid.
      product_grade_state:
        state: present
        evidence: Meal property table sets 8.5% moisture, 61.8% protein, 10.9% fat and 18.8% ash in bulk.
          Crude oil quality is OPEN and the oil is treated as pure fat.
      route:
        state: present
        evidence: Route choice selects cooking, pressing, centrifuging, stickwater evaporation and direct-fired
          drying to whole meal. Filleting, freezing and canning are deferred.
      boundary:
        state: present
        evidence: Boundary runs from pumping the fish ashore to stored meal and oil, with odour scrubbing
          and steam raising inside. Fishing, vessel ice, oil refining and feed mixing are outside.
      assumptions:
        state: present
        evidence: ASSUMED items include equal sharing of landings among three plants, 87% boiler efficiency,
          dryer temperatures and losses, pure-fat oil and a yield uncertainty of about 10%.
      comparison:
        state: present
        evidence: Independent checks set 26.1% meal beside 28.7% and 27.8% on a whole-meal basis. Fuel
          of 7.5 GJ per tonne of meal is set beside 8.1 GJ from a US audit.
      target:
        state: present
        evidence: Open points names one plant record over a season (fish, meal, oil, fuel, power) as the
          most useful next step, and Priority points to a concept flowsheet.
    consistency:
      confirmed: true
      evidence: Ran the calculation in the brief. It returns the reference row, all nine other cases and
        a zero mass residual. Also recomputed 738 t/d, the annual outputs, the fish-only split, both whole-meal
        yields, the audit at 8.1 GJ and 173 kWh, and the allocation shares. All agree. The 36% against
        40% dry matter gap is stated openly. Six-sample means match the published composition.
    sources:
      confirmed: false
      evidence: '[2] supports cooker, press, dryer and evaporator conditions, acid use, product balance,
        effluent loads and the deferred operations. [3] supports the six samples. [6] supports both audits,
        [7] the rendering inventory, yields and filleting energy, and [11] the emission factors. [12]
        documents the property functions. The library links hold. Not read: [1], [4], [8] and [9] (404),
        [5] (a catalogue page and an archive banner only) and [10] (robots rule).'
    open:
    - '[1] the 1983 fishery plan was not reachable (404). Its flowsheet carries all splits of protein,
      fat and ash, the added water and acid, cooker steam and evaporator economy, so the whole balance
      rests on it. Needed: a reading of section 8.3.4 and figure 8.3.'
    - 'Other unreachable sources: [5] the EU reference document (catalogue page and archive banner only)
      carries the 47 kWh/t electricity, named European plants and energy and water ranges; [9] (404) the
      434,118 t landed that sets capacity; [4] (404) season length, whole-meal practice and Gulf yields;
      [8] (404) the three running plants; [10] (robots rule) the US effluent limits. Needed: a reading
      of each, with [5] and [9] first.'
    - 'Open point 8 asks a maintainer to confirm that facts from the Gulf States commission''s reports
      [1], [4] and [8] may be published, as no licence statement was found. Needed: that confirmation,
      because [1] supplies the balance.'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Allocation between meal and oil, and the wild-catch dataset with boat fuel.
    - Evaporator steam economy, dryer type at the Gulf plants and vapour reuse.
    - Oil quality, emissions after controls, and the deferred fillet, frozen and canned products as separate
      issues.
---
# Fish and seafood processing: fishmeal and fish oil from Gulf menhaden

[Issue #1156](https://github.com/ChemE-as-Code/process-library/issues/1156) · P3 ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent #306](https://github.com/ChemE-as-Code/process-library/issues/306)

**Recommendation: model one plant that cooks, presses and dries whole Gulf menhaden into fishmeal and crude fish oil.**
Gulf menhaden (*Brevoortia patronus*) is a small, oily sea fish. It is **caught wild**, and fishing stays outside the boundary.

- **One tonne of meal** takes about 3.8 t of fish and brings about 0.48 t of oil with it (*calculated*).
- **The oil yield is not a constant.** The six fish samples used here give 330 to 740 kg of oil per tonne of meal.
- **Fuel:** about 7.5 GJ per tonne of meal (*calculated*). A plant audit gives 8.1 GJ for another fishmeal plant [6].
- **Electricity:** about 180 kWh per tonne of meal, taken from a named Danish plant [5].
- **Main obstacle:** the split of protein, fat and ash between press cake and liquid comes from one published flowsheet of 1983. No plant record
  with matching feed, product and energy data was found.

This is a proposed, unreviewed brief, not a design. Calculation maturity is **not assessed** and no process ID is reserved.

Numbers in brackets refer to the [source register](#source-register). **ASSUMED** marks our own choice, **OPEN** a gap and *calculated* a result of
the [script](#calculation). "BREF" is the EU reference document for slaughterhouses and animal by-products [5]. t is a metric tonne.

## Route choice

The issue covers four operations. This brief takes one and defers three.

| Operation | Product yield, % of raw fish | Wastewater and BOD, per t of raw fish | Energy found | Decision |
| --- | --- | --- | --- | --- |
| **Fishmeal and oil, whole menhaden** | Meal 26, oil 13 (*calculated* below) | See [effluent](#water-and-effluent) | Named EU plants [5] and an audit [6] | **Selected** |
| Filleting, herring | Fillets 42–45; heads and viscera 55–58 [2, Table 92, p. 240] | 10.2 m³; 34 kg | 787 kWh of electricity and 503 MJ of fuel per t of raw *white fish* [7, Table 5] | Deferred |
| Freezing, whiting | Food 50; heads, scales and viscera 48; waste about 2 [2, Table 66, p. 210] | 13.5 m³; 14 kg | None for whiting. Freezing load, refrigerant and charge **OPEN** | Deferred |
| Canning, sardine | Food 30–60; heads and tails 35–65; scales 1–2 [2, Table 87, p. 233] | 7.6 m³; 10 kg | **OPEN** | Deferred |

**Why rendering:**

- It is the only one of the four that is mainly a heat and separation process: cooking, pressing, centrifuging, evaporating and drying. The others
  are mostly cutting, packing and cold storage.
- It has the best open data. We found the composition of the fish, a plant flowsheet and energy per tonne for named plants.
- It can take the heads and viscera of the other three. In [2] they go to reduction, which is the trade name for this process.

**Why the others wait:** the filleting data mix species, and the canning yield spans a factor of two. In [7] the white-fish outputs add to 944 kg
per 1,000 kg of fish (*calculated*), so 56 kg are unexplained. Each needs its own issue with one named species and pack.

**Variants of the selected route:**

- **Whole meal or press-cake meal.** We choose *whole meal*: the concentrated press water goes back into the meal. Most Gulf producers do this [4, p. 7-3].
  Otherwise the concentrate is sold as "fish solubles", a third product.
- **Direct-fired or steam-heated dryer.** We choose direct-fired, the more typical type in the US survey of 1975 [2, p. 69]. European plants mostly
  dry with steam, vacuum or hot air [5, p. 368].

## Evidence of commercial scale

| Evidence | Date |
| --- | --- |
| **Gulf of Mexico:** plants at Abbeville and Empire (Louisiana) and Moss Point (Mississippi) appear in the 2024 season review [8, pp. 17, 19]. 335,551 t of menhaden had been landed by 30 September 2024 [9, slide 2] | 2024 |
| The same coast made 182,440 t of meal and 46,579 t of oil in 2012 [4, Table 7.2] | 2012 |
| **Europe:** 29 fishmeal and fish oil plants [5, p. 367]. Named ones include TripleNine (Thyborøn, code DK091), FF Skagen (DK092) and Pelagia Feed (Killybegs, IE149) [5, pp. 466, 473] | Data 2016–2018 |

Deployment can be recorded as **verified, commercial**.

**Proposed size: 740 t/d of raw fish.** We scale it from the three named Gulf plants, because no capacity of a single one was found (**OPEN**):

- 434,118 t landed in 2023 [9, slide 8] ÷ 3 plants, shared equally (ASSUMED) = 144,700 t/a each.
- The season runs from the third Monday in April to 1 November [4, p. 5-22]. That is 28 weeks, or 196 days.
- 144,700 ÷ 196 = **738 t/d**, giving about 193 t/d of meal and 93 t/d of oil. Per year: 37,700 t of meal and 18,200 t of oil.

This is an average over calendar days, not a peak. The boats rest at weekends [4, p. 5-12], so the plant must take more on fishing days. In 1973 one unnamed menhaden plant ran 73.3 short tons/h for 22.2 h/d [2, Table 43], or 1,476 t/d (*calculated*).
The two plants behind the EPA product balance averaged 540 t/d [2, Table 41].

## Product and boundary

**Functional unit: 1,000 kg of whole fishmeal at 8.5% moisture**, in bulk at the plant gate, with 481 kg of crude fish oil as co-product.

| Meal property | Reference | Basis |
| --- | ---: | --- |
| Moisture | 8.5% | 2.23 ÷ 26.27 in the flowsheet [1, Fig. 8.3]. EU plants dry to below 12% [5, p. 368] |
| Protein | 61.8% | *Calculated.* The trade expects at least 60% [4, p. 7-6] |
| Fat | 10.9% | *Calculated* |
| Ash | 18.8% | *Calculated*, with salt from the unloading water and the acid |

Oil quality (free fatty acids, moisture, iodine value) is **OPEN**. The balance treats the oil as pure fat (ASSUMED).

- **Inside:** pumping the fish ashore, cooking, pressing, solids removal and oil separation, evaporation, drying, milling, storage; also odour scrubbing,
  steam raising and hand-over of effluent.
- **Outside:** fishing, ice and refrigeration on the vessels, oil refining and hardening, transport, feed mixing.

**Fishing needs its own dataset.** Boat fuel is likely to matter much for a life-cycle result, and this brief gives no number for it (**OPEN**).

| Step | Reference condition | Source |
| --- | --- | --- |
| 1. Unloading | Water carries the fish through pumps and screens and is reused; the spent water goes to the evaporator | [1, Fig. 8.3; 2, p. 68] |
| 2. Cooker | Screw conveyor with steam, about 110 °C at the inlet and 116 °C at the outlet, 10–15 min. EU plants cook at 90–95 °C | [2, p. 68; 5, p. 368] |
| 3. Screw press | Cake with 50% water | [1, Fig. 8.3]. [2, p. 68] gives about 55% |
| 4. Decanter and centrifuges | Solids go to the cake, oil is washed ("polished"), water phase is *stickwater* | [2, p. 69] |
| 5. Evaporator | Stickwater from 8% to 50% solids, usually in three stages, first stage heated with steam at 2 atm (absolute) and 121 °C | [2, pp. 69–70]; 8% is *calculated* |
| 6. Dryer | Rotating drum, gas in at about 540 °C, out at 93 °C, about 15 min | [2, p. 69] |
| 7. Mill, antioxidant, store | Meal is ground and stabilised | [4, p. 7-6] |

## Mass balance

**Feed.** Mean of the six Gulf menhaden samples of 1972 [3, Table 2], scaled from 100.9% to 100%.

| % by mass | Protein | Fat | Water | Ash |
| --- | ---: | ---: | ---: | ---: |
| Mean as reported | 16.25 | 15.54 | 64.55 | 4.55 |
| **Used here** | **16.11** | **15.40** | **63.98** | **4.51** |
| Range of the six | 14.62–16.99 | 10.58–23.90 | 59.45–68.01 | 4.25–5.16 |

**Splits.** All from the flowsheet in the 1983 fishery plan [1, Fig. 8.3], turned into fractions:

- To press cake: 76.5% of protein (12.17 ÷ 15.91), 11.7% of fat (2.01 ÷ 17.22), 83.5% of ash (3.80 ÷ 4.55).
- To stickwater: the rest of protein and ash, and 6.9% of fat (1.18 ÷ 17.22). The remaining 81.5% of fat is the oil.
- Added per 100 kg of fish: 10.07 kg of unloading water with 0.08 kg of salt, 7.16 kg of cleaning water, 0.33 kg of acid (0.31 kg stays as ash).

**Result per 1,000 kg of meal** (*calculated*):

| kg | Total | Water | Protein | Fat | Ash |
| --- | ---: | ---: | ---: | ---: | ---: |
| Raw fish | 3,834.8 | 2,453.4 | 617.8 | 590.6 | 172.9 |
| Unloading water kept | 389.2 | 386.2 | | | 3.1 |
| Cleaning water | 274.6 | 274.6 | | | |
| Acid | 12.7 | 0.8 | | | 11.9 |
| **In** | **4,511.3** | **3,115.0** | **617.8** | **590.6** | **187.9** |
| **Fishmeal** | **1,000.0** | 84.9 | 617.8 | 109.4 | 187.9 |
| **Fish oil** | **481.2** | | | 481.2 | |
| Evaporator condensate | 2,202.1 | 2,202.1 | | | |
| Dryer vapour | 827.9 | 827.9 | | | |
| **Out** | **4,511.3** | **3,115.0** | **617.8** | **590.6** | **187.9** |

**The same, for the fish alone.** 1,000 kg of raw fish becomes:

> 256.9 kg in the meal + 125.5 kg of oil + 617.6 kg of water removed = 1,000 kg

The meal itself weighs 260.8 kg, because 3.9 kg of salt and acid stay in it. Dry matter: 360.2 kg per tonne of fish, of which 234.7 kg goes to the meal
and 125.5 kg to the oil.

**Inside the plant**, per tonne of meal: 1,370 kg of press cake, 2,648 kg of stickwater (8.2% solids) and 458 kg of concentrate, all of it returned to the meal.
There are no frames, heads or trimmings as separate by-products, because the whole fish is cooked.

**Closure is by construction.** Solids can only go to meal or oil in this model, so a zero residual proves nothing. The effluent does carry some solids,
and the dryer loses some dust. Both are small and are listed under [effluent](#water-and-effluent) and [air](#wastes-air-and-hazards).

### Independent checks

| Check | Result |
| --- | --- |
| Our method with the flowsheet's own feed [1] | Meal 26.27 and oil 14.03 per 100 t of fish, the same as printed. Checks our arithmetic only |
| EPA survey, plants M3 (menhaden) and A2 (anchovy) [2, Table 41] | Meal 20–21%, solubles 15%, oil 6–8%, water 56–59%. Midpoints add to 100%. With solubles at 50% solids returned to the meal, whole meal would be 28.7%, against our 26.1%. Oil is lower: those plants had other fish |
| Gulf coast, 1980–2012 [4, Tables 7.1, 7.2] | Meal 24.2%, solubles 6.6%, oil 14.4% of landings. As whole meal: 27.8%, against our 26.1% |
| Same data, oil by year | 8.0% (2012) to 19.9% (2001). Our six samples span 8.6–19.0% |
| Literature value for Gulf menhaden [7, Table 7] | Meal 21%, oil 16%. The low meal yield fits press-cake meal, but the paper does not say which type it is |

**An unexplained gap:** the Gulf data hold 39.9% dry matter in the products (*calculated*, solubles at 50% and meal at 91.5% solids). Our fish contain only 36.0%, and
those of [1] 37.7%. Landings, sample or product moisture could be the cause. We cannot tell which, so the yield carries about ±10% (ASSUMED).

## Energy

### Heat, calculated

| Per tonne of raw fish | Arithmetic | Steam, kg | Delivered heat, MJ | Fuel (net), MJ |
| --- | --- | ---: | ---: | ---: |
| Cooker | 137.5 kg of steam [1, Fig. 8.3] | 138 | 302 | 362 |
| Evaporator | 574 kg evaporated × 36 ÷ 55.53 [1, Fig. 8.3] | 372 | 819 | 979 |
| Dryer, direct-fired | 216 kg evaporated | none | 509 | 615 |
| **Total** | | **510** | **1,630** | **1,956** |

- **Steam:** saturated at 121 °C, condensing at that temperature: 2,199 kJ/kg. Condensate returns at 100 °C (ASSUMED), so the boiler supplies 2,288 kJ/kg.
  Boiler efficiency 87% on net heating value (ASSUMED, as in `utility-steam-ng-boiler`).
- **Dryer heat:** water from 80 °C (ASSUMED) to vapour at 93 °C is 2,329 kJ/kg; warming the meal adds 6 MJ, with 1.5 kJ/(kg·K) for the solids (ASSUMED).
- **Dryer efficiency:** (540 − 93) ÷ (540 − 25) = 87%, for gas with constant heat capacity and 25 °C ambient air (ASSUMED), then 5% for other losses (ASSUMED).

**Per tonne of meal** (× 3.835): 1,955 kg of steam, 5.14 GJ of boiler fuel and 2.36 GJ of dryer fuel. **Total 7.5 GJ of fuel.**

**The evaporator steam looks high.** The flowsheet gives 1.54 kg evaporated per kg of steam, but a three-stage evaporator should do much better. At 2.5 kg/kg
(ASSUMED) the total falls to 6.1 GJ. Modern plants can also heat the evaporator with vapour from a *steam-heated* dryer [5, p. 381]. That is a design option, not in this case.

### Heat and electricity at real plants

| Source | Heat or fuel | Electricity |
| --- | ---: | ---: |
| **This brief, per t of raw fish** | **544 kWh of fuel** | **47 kWh** (from DK091) |
| TripleNine, Thyborøn (DK091) [5, Fig. 4.38] | about 470 kWh | about 47 kWh |
| FF Skagen (DK092) [5, Fig. 4.38] | about 430–550 kWh | about 47–58 kWh |
| Pelagia Feed, Killybegs (IE149) [5, Fig. 4.38] | about 420 kWh | about 38–44 kWh |
| Default inventory for rendering [7, Table 6] | 1,670 MJ (464 kWh) | 19.5 kWh |
| EU best-practice range, heat and electricity together [5, Table 5.8] | 420–710 kWh | included |
| **This brief, per t of meal** | **7.5 GJ net, about 8.3 GJ gross** | **180 kWh** |
| US audit OR0214, fishmeal, Oregon, 1994 [6] | 8.1 GJ | 173 kWh |

- **BREF values are read from a chart,** within about 10 kWh for heat and 2 kWh for electricity. These plants also use offcuts, and other species.
- **Audit arithmetic:** 34,769 MMBtu and 786,928 kWh for 5,000 short tons (4,536 t). We take the tonnage as meal and the gas as gross heating value (both ASSUMED).
  Gross is net ÷ 0.9025 for natural gas (ASSUMED).
- **Not used:** audit OR0225 [6] gives 0.5 GJ/t. That is too little to dry meal, so its scope must differ.
- **Cooking check:** our cooker takes 84 kWh/t. Six EU plants report about 80–160 kWh/t [5, Fig. 4.39].
- **Drying check:** our dryer takes 171 kWh/t. The EU plants report about 110 to 490 kWh/t [5, Fig. 4.40].

**Cooling and refrigerant.** EU fishmeal plants do not refrigerate raw material; ice is added at sea [5, p. 369]. This case therefore has no refrigeration plant, no cold store
and **no refrigerant charge**. Whether the Gulf plants chill their storage bins is **OPEN**.

## Water and effluent

| Item | Per t of raw fish | Per t of meal | Basis |
| --- | ---: | ---: | --- |
| Unloading and cleaning water kept in the process | 0.17 m³ | 0.66 m³ | [1, Fig. 8.3] |
| **Evaporator condensate, to treatment** | **0.57 m³** | **2.2 m³** | *Calculated* |
| Total discharge with once-through surface water | 22.5–35 m³ | 86–134 m³ | Menhaden plants M2 and M3 [2, Tables 43, 44] |
| BOD (5 days) | 2.9 kg | 11 kg | Average, solubles plant only [2, Table 18] |
| COD | 3.3–6.9 kg | 13–26 kg | Plants M2 and M3 [2, Tables 43, 44] |
| Suspended solids | 1.0 kg | 3.8 kg | [2, Table 18] |
| Oil and grease | 0.7 kg | 2.7 kg | [2, Table 18] |

- **Condensate is mixed with cooling water** in the old plants, which condense by direct contact. A new design should keep them apart. The EU range is 0.20–1.25 m³/t,
  and may not apply to seawater [5, Table 5.9].
- **Part of the load comes in with the surface water:** on average 8% of BOD, 52% of suspended solids and 78% of oil and grease [2, p. 176].
- **Evaporating the stickwater is essential.** Plants that discharged it lost 59 kg BOD per tonne of fish, about 20 times as much [2, Table 18].
- **US limits** for such plants, as a 30-day average: 3.9 kg BOD, 1.5 kg suspended solids and 0.76 kg oil and grease per tonne of fish [10, § 408.152(a)].
- **Fresh-water demand** of boiler, scrubber and oil washing is **OPEN**.

## Other inputs

| Input | Per t of meal | Basis |
| --- | ---: | --- |
| Acid for the stickwater | 12.7 kg | [1, Fig. 8.3]. Sulfuric acid to pH 4.5 [2, p. 70]. It protects stickwater in storage, so a plant that evaporates at once may not need it |
| Antioxidant | 0.75 kg | 0.196 kg/t of fish [7, Table 6]. Type **OPEN** |
| Sodium hydroxide, cleaning | 2.4 kg | 0.628 kg/t of fish [7, Table 6] |
| Packaging | 0 kg | Meal and oil leave in bulk (ASSUMED). In bags: 0.55 kg, from 0.143 kg/t of fish [7, Table 6] |

Antioxidant and sodium hydroxide are left out of the mass balance.

## Sensitivity

Each row changes one input and repeats the whole balance, per tonne of meal.

| Case | Raw fish, kg | Oil, kg | Condensate, kg | Dryer vapour, kg | Fuel, GJ |
| --- | ---: | ---: | ---: | ---: | ---: |
| **Reference** | **3,835** | **481** | **2,202** | **828** | **7.50** |
| Feed as in the 1983 plan [1] | 3,807 | 534 | 2,116 | 828 | 7.35 |
| Leanest sample, 3 December [3] | 3,843 | 331 | 2,362 | 828 | 7.78 |
| Fattest sample, 12 September [3] | 3,912 | 743 | 2,031 | 828 | 7.24 |
| Press cake with 55% water [2] | 3,835 | 481 | 2,047 | 983 | 7.67 |
| Concentrate with 40% solids (ASSUMED) | 3,835 | 481 | 2,088 | 943 | 7.63 |
| Meal with 10% moisture (ASSUMED) | 3,771 | 473 | 2,166 | 798 | 7.33 |
| Fat to stickwater 3% (ASSUMED) | 3,933 | 517 | 2,282 | 828 | 7.67 |
| No unloading water to the evaporator (ASSUMED) | 3,835 | 481 | 1,816 | 828 | 6.84 |
| Evaporator at 2.5 kg/kg (ASSUMED) | 3,835 | 481 | 2,202 | 828 | 6.06 |

- **The fish sets the oil,** but moves the meal yield by only about 5% across the six samples.
- **The evaporator sets the fuel.** Its steam economy matters more than any other input tested.
- **Drier press cake moves water** from the dryer to the evaporator, where removing it costs less fuel.

## Co-products and allocation

Meal and oil come from the same fish, so a life-cycle dataset must share the burden of fishing and processing. **The choice stays open here.**

| Candidate basis | Share of meal | Share of oil | Remark |
| --- | ---: | ---: | --- |
| Mass, as sold | 67.5% | 32.5% | 1,000 and 481.2 kg, *calculated* |
| Dry mass | 65.5% | 34.5% | 915.1 and 481.2 kg, *calculated* |
| Energy content | **OPEN** | **OPEN** | Heating values need a source |
| Economic value | **OPEN** | **OPEN** | Both prices move strongly; use an average of several years. Source [7] uses economic allocation |

Selling solubles adds a third product. A process folder must state its method in `lca/README.md`
([ADR 0070](../adr/0070-a-multi-output-process-states-its-allocation-in-lca-readme.md)).

## Wastes, air and hazards

**Not assessed.** Points for a later review:

- **Odour** is the main nuisance, mostly from the dryer [11, p. 9.13.1-6]. Dryer vapour needs scrubbing, burning or both.
- **Dust before controls:** 4 kg per tonne of fish for a direct-fired dryer, or 15 kg per tonne of meal. A steam-tube dryer gives 2.5 kg per tonne of fish [11, Table 9.13.1-1].
- **Cooker gas, fresh fish:** 0.15 kg of trimethylamine and 0.005 kg of hydrogen sulfide per tonne of fish. Stale fish give over ten times more [11, Table 9.13.1-1].
- **Also to study:** self-heating of stored meal, dust explosion, hydrogen sulfide in fish holds and tanks, hot surfaces, contaminants in the oil.

## Library links

| Entry | Relation |
| --- | --- |
| `biodiesel-1`, `epoxidized-soybean-oil-1` | **No direct link.** Both are designed for soybean oil. Crude fish oil has other fatty acids and unknown acidity, so it is only a possible feed after refining and a new design case |
| [#977, edible oil refining](977-edible-oil-refining.md) | Shows caustic refining for soybean oil. Fish oil refining would follow the same steps, with its own losses |
| `utility-steam-ng-boiler` | Steam source. It makes 11 bar(a); this plant needs about 2 bar(a) at the evaporator |
| `utility-wwtp`, `wwtp-mle`, `wwtp-a2o` | Treatment of condensate and cleaning water. They are set up for a municipal reference inflow, so about 420 t/d of condensate with fat and ammonia needs a check |
| `wwtp-adm1` | Digests sludge; a possible outlet for sludge from pretreatment, not studied |
| `sulfuric-acid-1`, `chlor-alkali-1` | Acid and sodium hydroxide |
| `lci/open`: `natural-gas-supply`, `heat-natural-gas-furnace`, `wastewater-treatment` | Dryer fuel and effluent background |
| `lci/open` coverage list: `fish-wild-capture`, `fish-farmed-aquaculture` | Both listed, **neither has a dataset**. The first is the missing feed |
| [#980, compound feed](980-compound-feed.md) | A user of protein meals. Its broiler recipe does not make this product a direct input |
| [#1079, meat processing](1079-meat-processing.md) | Nearest food brief. No shared step |
| [#1017, gelatin](1017-gelatin.md), [#904, chitosan](904-chitin-chitosan.md), [#1669, protein hydrolysates](1669-protein-hydrolysates.md) | Other uses of animal or shellfish by-products. No shared stream |
| [#1009, food packaging](1009-food-packaging.md) | Covers PET preforms, not cans, frozen packs or meal bags |

## Open points

1. **A plant record:** fish, meal, oil, fuel and power of one named plant over one season. This is the most useful next step.
2. **Capacity** of Abbeville, Empire or Moss Point, from an air or water permit.
3. **Dry-matter gap** of 36% in the fish against 40% in the products.
4. **Evaporator** type and steam economy; whether dryer vapour can be reused.
5. **Dryer type** at the Gulf plants today, and their emissions after controls.
6. **Oil quality** and any sludge from oil polishing.
7. **Wild catch:** boat fuel per tonne of menhaden.
8. **Reuse terms** of the Gulf States commission's reports [1, 4, 8]: we found no licence statement. A maintainer should confirm that the facts taken from them may be published.
9. **Deferred operations:** open separate issues for one frozen fillet, one canned fish and one whole frozen fish.

**Priority: keep P3.** The balance is good enough for a concept flowsheet, and the unit operations (press, decanter, evaporator, dryer) can be reused for rendering.
The missing fishing dataset limits the value of a life-cycle result.

## Calculation

Enthalpies in kJ/kg are IAPWS-95 values from [12]: steam at 121 °C 2,707.4, water at 100 °C 419.2 and at 80 °C 335.0, vapour at 93 °C 2,664.4.

```python
def balance(protein, fat, water, ash, cake_water=17.95/35.96, solubles_water=0.50, wash=10.07,
            stick_fat=1.18/17.22, meal_water=2.23/26.27, evap_steam=36/55.53, steam_eff=0.87):
    s = 100 / (protein + fat + water + ash)                       # kg per 100 kg of fish
    p, f, w, a = protein*s, fat*s, water*s, ash*s
    cake = p*12.17/15.91 + f*2.01/17.22 + a*3.80/4.55             # dry press cake
    cake_w = cake * cake_water / (1 - cake_water)
    conc = (p + a - p*12.17/15.91 - a*3.80/4.55) + f*stick_fat + 0.08 + 0.31   # with salt and acid
    conc_w = conc * solubles_water / (1 - solubles_water)
    meal = (cake + conc) / (1 - meal_water)
    oil = f * (1 - 2.01/17.22 - stick_fat)
    condensate = w - cake_w + wash + 7.16 + 0.02 - conc_w
    vapour = cake_w + conc_w - meal*meal_water
    k = 1000 / meal                                               # to 1,000 kg of meal
    steam = (13.75 + evap_steam*condensate) * k
    boiler_fuel = steam * (2707.4 - 419.2) / steam_eff / 1e6      # GJ
    dryer = (vapour*(2664.4 - 335.0) + (cake + conc)*1.5*13 + meal*meal_water*4.2*13) * k / 1e6
    dryer_fuel = dryer / ((540 - 93) / (540 - 25)) * 1.05
    gap = 100 + wash + 0.08 + 7.16 + 0.33 - meal - oil - condensate - vapour
    return [100*k, oil*k, condensate*k, vapour*k, steam, boiler_fuel, dryer_fuel, boiler_fuel + dryer_fuel, gap]

ref = (16.2533, 15.5383, 64.5467, 4.5500)
cases = {
    "Reference": balance(*ref),
    "Plan composition": balance(15.91, 17.22, 62.32, 4.55),
    "Lean, 3 December": balance(16.92, 10.58, 68.01, 4.56),
    "Fat, 12 September": balance(14.62, 23.90, 59.45, 4.53),
    "Cake 55% water": balance(*ref, cake_water=0.55),
    "Concentrate 40% solids": balance(*ref, solubles_water=0.60),
    "Meal 10% water": balance(*ref, meal_water=0.10),
    "Stickwater fat 3%": balance(*ref, stick_fat=0.03),
    "No unloading water kept": balance(*ref, wash=0),
    "Steam economy 2.5": balance(*ref, evap_steam=1/2.5),
}
for name, r in cases.items():
    print(f"{name:26}", *(f"{x:8.0f}" for x in r[:5]), *(f"{x:6.2f}" for x in r[5:8]), f"{r[8]:.1e}")
```

Columns: raw fish, oil, condensate, dryer vapour and steam in kg; boiler, dryer and total fuel in GJ; mass residual. All per tonne of meal.

## Source register

Read on 30 December 2026, in the parts cited. Facts are restated in our own words; no text, table or figure is copied.

| No. | Source | Used for | Reuse terms |
| ---: | --- | --- | --- |
| 1 | J. Y. Christmas, D. J. Etzold, L. B. Simpson (eds.), [*The Menhaden Fishery of the Gulf of Mexico, United States: A Regional Management Plan*](https://gsmfc.org/publications/GSMFC%20Number%20008.pdf), 1983 revision, Gulf States Marine Fisheries Commission No. 8, with the US National Marine Fisheries Service. Section 8.3.4 and Fig. 8.3, pp. 8-8 to 8-10 | Component splits, water, acid, steam | No licence statement found. Single facts only, in our own form; see open point 8 |
| 2 | US EPA, [*Development Document … Fish Meal, Salmon, Bottom Fish, Clam, Oyster, Sardine, Scallop, Herring, and Abalone Segment*](https://www.epa.gov/sites/default/files/2014-12/documents/seafood_processing_dd_sept_1975.pdf), EPA 440/1-75/041a, September 1975; printed pages | Conditions, product balance, effluent, deferred operations | US government work, public domain in the US |
| 3 | D. Dubrow, M. Hale, A. Bimbo, [*Seasonal Variations in Chemical Composition and Protein Quality of Menhaden*](https://spo.nmfs.noaa.gov/sites/default/files/pdf-content/MFR/mfr389/mfr3892.pdf), Marine Fisheries Review Paper 1199, September 1976, Table 2, p. 14 | Fish composition | Published by NOAA. Two authors were federal staff, one worked for a fish processor. No copyright notice in the paper |
| 4 | S. J. VanderKooy, J. W. Smith (eds.), [*The Gulf Menhaden Fishery of the Gulf of Mexico: A Regional Management Plan*](https://www.gsmfc.org/publications/GSMFC%20Number%20240.pdf), 2015 revision, Gulf States Marine Fisheries Commission No. 240 | Landings, production, season, product | As 1; paid for by a NOAA grant |
| 5 | European Commission, JRC, [*Best Available Techniques (BAT) Reference Document for the Slaughterhouses, Animal By-products and/or Edible Co-products Industries*](https://doi.org/10.2760/18199), EUR 31752 EN (2024) ([copy read](https://web.archive.org/web/20240525215454/https://eippcb.jrc.ec.europa.eu/sites/default/files/2024-02/SA%20BREF.pdf)). Section 4.4, BAT 24, annex; printed pages | Named plants, energy, water, steps | CC BY 4.0 |
| 6 | US Department of Energy, Industrial Training and Assessment Centers database (J. Smegal, M. Muller), assessments [OR0214](https://itac.university/assessment/OR0214) and [OR0225](https://itac.university/assessment/OR0225) | Plant energy check | [CC BY 4.0](https://data.openei.org/submissions/281). Units converted by us |
| 7 | R. W. Newton, S. Maiolo, W. Malcorps, D. C. Little, *Life Cycle Inventories of marine ingredients*, Aquaculture 565 (2023) 739096 ([copy read](https://www.stir.ac.uk/research/hub/file/1896016)), Tables 5–7, p. 6 | Default rendering inventory, yields, filleting energy | CC BY 4.0. Some of its data come from other databases; we use only what the paper prints |
| 8 | Gulf States Marine Fisheries Commission, [Menhaden Advisory Committee minutes, 15 October 2024](https://gsmfc.org/ann_mtgs/2024-10/S-FFMC-Menhaden/_OCR_Menhaden%20Advisory%20Committee%20Minutes%2010-15-2024.pdf) | Plants in operation | As 1 |
| 9 | NOAA Fisheries, [*2024 Gulf Menhaden Fishery Update*](https://gsmfc.org/ann_mtgs/2024-10/S-FFMC-Menhaden/02%20%20Update%20on%20Gulf%20Menhaden%20Fishery%202024.pdf), 15 October 2024 | Landings 2023 and 2024 | US government work |
| 10 | [40 CFR Part 408, Subpart O](https://www.ecfr.gov/current/title-40/chapter-I/subchapter-N/part-408/subpart-O), Fish Meal Processing | Effluent limits | US government work |
| 11 | US EPA, AP-42 [Section 9.13.1, *Fish Processing*](https://www.epa.gov/sites/default/files/2020-10/documents/c9s13-1.pdf), January 1995 | Air emissions | US government work |
| 12 | C. Bell et al., `chemicals` 1.5.2, module [`iapws`](https://chemicals.readthedocs.io/chemicals.iapws.html) | Water and steam enthalpy | MIT |

**Leads not used as evidence:**

- **Agribalyse** (ADEME) is named in the issue as covering this field. It was not opened, and no value was taken from a licensed database.
- **Ullmann's Encyclopedia** articles named in the issue were not read.
- **FAO Fisheries Technical Paper 142**, on the production of fish meal and oil, is a detailed manual. We did not use its numbers, because its reuse terms were not checked.
