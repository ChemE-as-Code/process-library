---
stage: design-brief/v1
issue: 1130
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
    document: 1130-municipal-solid-waste-landfill.md
    issue: 1130
    author: claude
  sha256: 38c404249c64154c05b7fd5b65feb717e44462b14153cc464a9e3fd7089c02c0
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Decision sets the functional unit at disposal of 1 t of wet mixed municipal waste with
          emissions counted for 100 years; no plant capacity is fixed, and Evidence of scale gives Twin
          Creeks at 1,399,386 t in 2024 for orientation.
      feeds:
        state: present
        evidence: 'Reference waste takes the waste-incineration-1 composition: 27.5% water, 725 kg dry
          matter, 273.91 kg carbon of which 160.23 kg is biogenic, and 6.16 kg nitrogen per tonne. Diesel
          is 1.6 L/t; electricity is OPEN.'
      product_grade_state:
        state: present
        evidence: 'The product is a service, 1 t of waste disposed. Methane split and Leachate state what
          leaves it: 35.30 kg methane flared, 16.31 kg emitted and 0.329 m³ leachate with 3,300 mg/L COD
          and 1,675 mg/L ammonia nitrogen.'
      route:
        state: present
        evidence: Decision selects an engineered, lined landfill with gas collection, flare and leachate
          treatment; gas engine, pipeline gas and no collection are variants and inert-waste landfill
          is out of scope.
      boundary:
        state: present
        evidence: Boundary and operations puts weighing, placement, cover, wells, flare, leachate treatment,
          final cover and aftercare inside; waste transport, liner and pipe manufacture, construction
          and later mining outside.
      assumptions:
        state: present
        evidence: 'Marked in place: degradable carbon equal to biogenic carbon, age bands of 2, 10 and
          40 years with their collection rates, aftercare ending at 40 years, fossil carbon inert and
          constant leachate strength.'
      comparison:
        state: present
        evidence: Library fit sets the 16.31 kg methane per tonne against 24.7 kg in the existing msw-landfill
          activity (51% higher) and lists waste-incineration-1 on the same waste; Methane generation compares
          64 kg methane potential with 72 kg at Twin Creeks.
      target:
        state: present
        evidence: 'Thin. Recommendation proceeds to a concept-stage folder with the flare base case, and
          Decision names what that folder must add: a decay model, leachate and a carbon balance. No diagram
          or stream table is named.'
    consistency:
      confirmed: true
      evidence: Recomputed the waste carbon split, 80.12 kg decaying carbon, 53.41 kg methane potential,
        all four age bands, 66.3% lifetime collection, the low, base and high methane splits, five sensitivity
        rows, 440 kg CO₂e, 0.329 and 0.151 m³ leachate per tonne, 113 mm/a, 2.4 m³/t, 1.6 L diesel and
        172 kWh (95 to 222). All agree. The waste composition matches waste-incineration-1 and the 24.7
        kg methane matches the library activity. The eight items fit together.
    sources:
      confirmed: false
      evidence: 'Confirmed: [E] 217 Mt; [H] tonnage, leachate, 155 wells, 43, 49 and 50% collection, 0.75
        t/m³; [I], in the hosted copy, every decay default and the waste-component table; [P] 75% within
        50 to 95% and 30 to 40% engine efficiency; [S] the new default classes; [T1] tonnage and airspace;
        [T3] 99.7% burnout, 1 t/m³, 19.15 t/day and 2,681 kg/kL; [T4] volumes, area shares and alkalinity;
        [T5] the 2024 samples. [T1] also repeats the 75 and 90% collection, the three infiltration rates
        and the cover thickness credited to [T2]. Unread: [T2], whose PDF could not be extracted, and
        [F], excluded by robots.txt. For [C] only the package page was seen, not the formation enthalpies.'
    open:
    - 'Sources not confirmed. [T2] (conceptual design report, PDF could not be extracted) alone carries
      the site check of 108 m³ methane per tonne at k = 0.045 and 60% methane, and the finding that the
      water model overestimated leachate. [F] (40 CFR 98 Subpart HH, robots.txt) carries the US defaults
      that back the IPCC values. [C] (chemicals package) was seen only as a project page, so the enthalpies
      behind 50.03 MJ/kg are unchecked. The IPCC originals are also excluded by robots.txt and were checked
      only in a third-party copy. Needed: a reading of [T2] p. 14 and 16 and [F] Tables HH-1 and HH-4,
      and a lookup of the enthalpies.'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Lifetime gas collection, long-term cap infiltration and ageing leachate can stay as ranges in the
      first model.
    - Leachate treatment design, site electricity and metered diesel belong to sizing and inventory work.
    - Whether a new process replaces the msw-landfill activity, and how an engine variant is allocated,
      can be decided before publication.
---
# Municipal solid waste landfill with gas collection and leachate treatment

[Issue #1130](https://github.com/ChemE-as-Code/process-library/issues/1130) ·
[Coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
**Proposed, unreviewed · P3**

Discovery brief only. No process ID is reserved. Letters in square brackets point to the
[source register](#source-register). *Calculated* values are our arithmetic from the printed
inputs, **ASSUMED** values are our choices and **OPEN** means no usable source was found.

## Decision

**Functional unit: disposal of 1 t of wet, mixed municipal solid waste (MSW), with emissions
counted for 100 years after placement.** All kg values below are per tonne of this waste.

| Candidate | Decision |
| --- | --- |
| **Engineered landfill with liner, gas collection, flare and leachate treatment** | **Selected.** The flare is the base case because the plant then has one function and needs no allocation |
| The same landfill with a gas engine | Variant. Adds electricity as a second output |
| Upgrading the gas to pipeline quality | Variant. Both sites named below are adding it [H, p. 10; T3, p. 19] |
| Landfill without gas collection | Variant. Only the methane split changes, see the [sensitivity table](#methane-split) |
| Inert-waste landfill | Out of scope. Almost no degradable carbon, so a different process |

**The library already holds a screening activity for this service.**
[`msw-landfill`](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/waste-screening.yaml)
takes one US average factor and has no decay model, leachate or carbon balance. A process folder
would have to add those.

## Evidence of scale

| Site or statistic | Figure | What it does not show |
| --- | --- | --- |
| United States | About 217 Mt placed in MSW landfills in 2022 [E, p. 7-6] | An extrapolated estimate, not a weighed total |
| Twin Creeks, Ontario, Canada | **1,399,386 t** disposed in 2024 [T1, Table 3-1, p. 15], under a limit of 1.4 Mt/a. Lined, with leachate pumping [T4, p. 3] and gas wells [T3, p. 19] | Not pure MSW. Most waste is industrial, commercial and institutional [T1, p. 15], and the limit includes contaminated soil |
| Hartland, British Columbia, Canada | 186,525 t received in 2024, 461,488 m³ leachate discharged in 2024/2025, 155 gas wells [H, pp. 2, 10] | Gas was flared while an upgrading plant was finished [H, p. 10] |

The selected system is therefore in commercial use. Twin Creeks supplies most operating data below.
Its waste differs from our reference waste, so those data are an analogy, not a match.

## Boundary and operations

**Inside:** weighing and inspection, placement and compaction, daily and intermediate cover,
gas wells, blower and flare, leachate collection and treatment, final cover, and aftercare.
**Outside:** waste collection and transport to the site, manufacture of liner and
pipes, site construction and later mining of the waste.

1. Receive and weigh the waste. Spread and compact it in cells above the liner and drainage layer.
2. Cover the active face each day. Place intermediate cover on areas that wait for more waste.
3. Extend the gas wells as the waste rises. Draw the gas to a flare.
4. Pump leachate from the drainage layer to a tank, then to treatment.
5. Place the final cover: 1.85 m clay and 0.15 m topsoil at Twin Creeks [T2, p. 16].
6. Keep the gas, leachate and monitoring systems running through aftercare, **ASSUMED** to end
   40 years after placement. What is released later is still counted, up to year 100.

## Reference waste

The waste is that of [waste-incineration-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/waste-incineration-1/DESIGN.md)
(decision D-003), so both treatments can be compared on the same tonne.

| Quantity | Calculation | kg |
| --- | --- | ---: |
| Water | 27.5% of wet waste | 275.0 |
| Dry matter | 1,000 − 275.0 | 725.0 |
| Total carbon | 725.0 × 37.78% | 273.91 |
| Fossil carbon | 273.91 × 41.5% | 113.67 |
| Biogenic carbon | 273.91 − 113.67 | 160.23 |
| Nitrogen | 725.0 × 0.85% | 6.16 |

The last digit can differ by 0.01 because the calculation keeps unrounded values.

**Degradable organic carbon (DOC) is ASSUMED equal to biogenic carbon, 160.23 kg.** The IPCC default
contents for separate materials [I, Table 2.4, p. 2.14] support this: DOC divided by non-fossil carbon
is 38 / 38 = 1.00 for food, 50 / 50 = 1.00 for wood and 44 / (46 × 0.99) = 0.97 for paper.
Textiles are lower, 30 / (50 × 0.80) = 0.75. The result, 0.160 kg/kg, is also close to the US
default of 0.17 for bulk waste since 2010 [F, Table HH-1].

## Methane generation

First-order decay for one tonne placed at time zero, from [I, Equations 3.2 to 3.6, pp. 3.9–3.10]:

```text
DDOCm      = W × DOC × DOCf × MCF
decayed(t) = DDOCm × (1 − exp(−k × t))
CH4(t)     = decayed(t) × F × 16/12
```

DDOCm is the carbon that can decay. Time zero is the start of decay. The IPCC default starts it on
1 January after the year of placement [I, p. 3.9], and we ignore that delay.

| Parameter | Value | Source |
| --- | ---: | --- |
| DOC | 0.16023 | Above, **ASSUMED** equal to biogenic carbon |
| DOCf, fraction that decays | 0.5 | [I, section 3.2.3, p. 3.13]. Same in [F, Table HH-1] |
| MCF, methane correction, managed anaerobic site | 1.0 | [I, Table 3.1, p. 3.14]. Same in [F, Table HH-1] |
| F, methane fraction of the gas by volume | 0.5 | [I, section 3.2.3, p. 3.15]. Same in [F, Table HH-1] |
| k, bulk waste, wet boreal and temperate climate | 0.09 per year | [I, Table 3.3, p. 3.17] |
| Oxidation in a soil cover | 0.1 | [I, Table 3.2, p. 3.15]. Also in [F, Table HH-4] |

*Calculated*:

- DDOCm = 160.23 × 0.5 × 1.0 = 80.12 kg C
- Methane potential = 80.12 × 0.5 × 16 / 12 = 53.41 kg CH₄
- Decayed in 100 years = 80.12 × (1 − exp(−9.0)) = 80.11 kg C
- **Methane generated in 100 years = 80.11 × 0.5 × 16 / 12 = 53.40 kg**

**Check against a site.** Twin Creeks models 108 m³ of methane per tonne with k = 0.045 per year and 60%
methane in the gas [T2, p. 16]. At 0.667 kg/m³ (ideal gas, 20 °C, conditions **ASSUMED**), that is
72 kg. With F = 0.6 our waste would give 53.41 × 0.6 / 0.5 = 64 kg. Most of the gap comes from F.

**2019 Refinement.** IPCC slides [S, slides 5–6] say that it adds DOCf defaults by waste type and new
site classes. We could not open the chapter, so no value from it is used here.

## Methane split

Collection depends on the cover, so the split follows the age of the waste. The ages and
the zero values are **ASSUMED**. The 75% and 90% are the design values of Twin Creeks for areas
without and with final cover [T2, p. 16].

| Age, years | Condition | CH₄ generated, kg | Collected | CH₄ collected, kg |
| --- | --- | ---: | ---: | ---: |
| 0–2 | Active filling | 8.80 | 0% | 0.00 |
| 2–10 | Intermediate cover | 22.90 | 75% | 17.17 |
| 10–40 | Final cover | 20.26 | 90% | 18.23 |
| 40–100 | After aftercare, gas system off | 1.45 | 0% | 0.00 |
| **0–100** | | **53.40** | **66.3%** | **35.40** |

Each generation value is 53.41 × (exp(−0.09 × start) − exp(−0.09 × end)). Rows may differ from the total by 0.01.

The 66.3% is a lifetime figure and an estimate. The **low case, 43%**, is the Hartland result for 2024 with the
provincial model. Two other models gave 49% and 50% for the same year [H, p. 10]. The **high case, 75%**, is
the average most often assumed for US sites with full well coverage, within a reported range of 50–95%
[P, p. 2-4]. Both are yearly site figures, **ASSUMED** here to hold for the whole life of the tonne.

| CH₄, kg | Low, 43% | **Base, 66.3%** | High, 75% |
| --- | ---: | ---: | ---: |
| Collected and burned, 99.7% of collected [T3, p. 34] | 22.90 | **35.30** | 39.93 |
| Collected but unburned, emitted | 0.07 | **0.11** | 0.12 |
| Oxidised in the cover, 10% of uncollected | 3.04 | **1.80** | 1.34 |
| Emitted through the cover | 27.40 | **16.20** | 12.02 |
| **Sum** | 53.41 | **53.41** | 53.41 |
| Residual against 53.40 generated | −0.01 | **−0.01** | −0.01 |
| **Total emitted** | **27.47** | **16.31** | **12.14** |

The residual is rounding only. The split closes by construction, so closure does **not** confirm it.
The 99.7% is a flare value. Methane slip of an engine is **OPEN**.

**Climate effect of the methane alone**, with a GWP100 of 27.0 for non-fossil methane
(IPCC AR6, WG1, Table 7.15, as recorded in the library's
[method file](https://github.com/ChemE-as-Code/process-library/blob/main/lci/methods/ipcc-ar6-gwp.yaml)):
16.31 × 27.0 = **440 kg CO₂e** in the base case, 328 to 742 kg in the high and low cases.

| Change to the base case | CH₄ generated, kg | Collected | CH₄ emitted, kg |
| --- | ---: | ---: | ---: |
| k = 0.05 per year (dry temperate climate [I, Table 3.3]) | 53.05 | 65% | 16.7 |
| DOCf = 0.4 (**ASSUMED**) | 42.72 | 66% | 13.0 |
| DOCf = 0.6 (**ASSUMED**) | 64.09 | 66% | 19.6 |
| Gas system kept at 90% to year 100 (**ASSUMED**) | 53.40 | 69% | 15.1 |
| No gas collection, cover still oxidises 10% | 53.40 | 0% | 48.1 |

Collection efficiency matters most, and it is always inferred from a model because total generation
cannot be metered [P, p. 2-4].

## Carbon balance

*Calculated* at 100 years, in kg C.

| Where the carbon goes | Calculation | Biogenic | Fossil |
| --- | --- | ---: | ---: |
| Methane generated | 53.40 × 12 / 16 | 40.05 | 0 |
| CO₂ generated with it | 80.11 × (1 − 0.5) | 40.05 | 0 |
| Dissolved organic carbon in leachate | 0.329 m³ × 1.0025 kg/m³, see below | 0.33 | 0 |
| Remaining in the landfill | Remainder | 79.80 | 113.67 |
| **Sum** | | **160.23** | **113.67** |
| Carbon in | Reference waste | 160.23 | 113.67 |

- **The remainder closes the balance**, so closure is not evidence for the 79.80 kg.
- Fossil carbon is **ASSUMED** inert for 100 years and absent from the leachate.
- The leachate takes 0.33 / 160.23 = 0.2% of the DOC. The IPCC says that it is generally below 1% [I, p. 3.13].
- Some CO₂ leaves dissolved as bicarbonate and is still counted as gas here. At the highest alkalinity
  reported for the leachate tank, 10,000 mg/L [T4, Table 6], and with all of it bicarbonate expressed as CaCO₃
  (**ASSUMED**), it would be 10.0 / 100.09 × 2 × 12.011 × 0.329 = 0.79 kg C.
- **Released to air:** 16.31 × 12 / 16 = 12.23 kg C as methane and 80.11 − 12.23 = 67.88 kg C as biogenic
  CO₂, which is 67.88 × 44 / 12 = 249 kg CO₂.
- The library counts biogenic CO₂ as zero and gives no credit for carbon that stays in the landfill.
  How to report the 79.80 kg is **OPEN**.

## Leachate

**Volume.** The Twin Creeks design uses infiltration of 450 mm/a on active areas, 150 mm/a under
interim cover and 100 mm/a under the final cap [T2, p. 13]. We apply these to the ages above.

- Water per m²: 2 × 0.45 + 8 × 0.15 + 90 × 0.10 = 11.1 m³ in 100 years.
- Waste per m²: the expansion adds 26,508,000 − 3,072,000 = 23,436,000 m³ on 101.8 − 32.4 = 69.4 ha
  [T1, p. 4]. That is 33.8 m³/m², or 33.8 t/m² at the 1 t/m³ that the site's study assumes [T3, p. 18].
- **Leachate = 11.1 / 33.8 = 0.329 m³ per tonne.** Only 0.151 m³ of it arises in the first 40 years.
- A shallower landfill gives more: 20 m (**ASSUMED**) at Hartland's 0.75 t/m³ [H, p. 3] holds
  15 t/m², so 11.1 / 15 = 0.74 m³ per tonne.

| Check against measured volume | Result | Reading |
| --- | ---: | --- |
| Twin Creeks expansion, 60,767 m³ in 2024 [T4, p. 27] over an estimated 54 ha | 113 mm/a | Close to the design values. The area is ours: 32.4 ha × 62.5 / 37.5, from the area shares in [T4, p. 27] |
| Hartland, 461,488 m³ [H, p. 10] per 195,078 t landfilled in 2024 [H, p. 3] | 2.4 m³/t | Seven times our value. It counts water from the whole site against one year of waste, so it is not a lifetime value |

The site itself found that its water model overestimated leachate [T2, p. 14]. The amount that passes the cap over
decades remains **OPEN**.

**Loads.** Means of the 2024 samples from the Twin Creeks equalisation tank [T5, Table G-2]. They are **ASSUMED**
constant for 100 years, although organic load usually falls as waste ages.

| Parameter | 2024 samples, mg/L | Mean | Load, kg |
| --- | --- | ---: | ---: |
| COD | 3,700 and 2,900 | 3,300 | 1.08 |
| Ammonia, as N | 1,910 and 1,440 | 1,675 | 0.55 |
| Dissolved organic carbon | 1,000, 1,100, 950 and 960 | 1,002.5 | 0.33 |
| Total Kjeldahl nitrogen | 1,800, 2,200, 2,000 and 2,700 | 2,175 | 0.71 |

The tank also receives some leachate from the older landfill. COD there was much higher in earlier years, with several
samples above 10,000 mg/L between 2010 and 2015 [T5, Table G-2]. The Kjeldahl load is 0.71 / 6.16 = 12% of the
nitrogen in the waste.

## Energy

| Flow | Value | Basis |
| --- | --- | --- |
| Diesel for equipment on the landfill | **1.6 L** | *Calculated*. The site study models 19.15 t CO₂ per day for dozers and the roads on the landfill, 6 days a week [T3, Appendix 3H, PDF p. 243]. 19.15 × 312 / 1,400,000 t = 4.27 kg CO₂, divided by 2.681 kg CO₂/L [T3, Appendix 3H, PDF p. 242] |
| Trucks on the site's haul roads | 0.57 kg CO₂ | *Calculated* from the same table: (6,779.5 − 5,975.4) t / 1,400,000 t. Modelled for peak traffic |
| Electricity for blower, pumps and buildings | **OPEN** | Not found |
| Electricity for leachate treatment | **OPEN** | See library fit |
| Electricity from an engine, variant only | 172 kWh gross | *Calculated* below |

The diesel figure comes from a vehicle emission model of the site in 2031, not from fuel purchases. The tonnage is the
permitted yearly limit.

**Engine variant.** Landfill gas engines reach 30–40% electrical efficiency [P, p. 3-4]. The lower heating value of
methane is 50.03 MJ/kg, from the formation enthalpies in [C]: (393.474 + 2 × 241.822 − 74.534) / 16.0425.
Gross output = 35.30 × 50.03 × 0.35 / 3.6 = **172 kWh**. The efficiency of 35% is **ASSUMED** as the midpoint.
It is a ceiling: it assumes that every kilogram collected in 40 years goes to an engine and that the flare's burnout
applies. The span is 95 kWh (low collection, 30%) to 222 kWh (high collection, 40%).

## Library fit

| | This landfill | [waste-incineration-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/waste-incineration-1/DESIGN.md) |
| --- | --- | --- |
| Waste | Same composition | Same composition |
| Functional unit | 1 t of waste disposed | 1 kWh of net electricity. Waste enters burden-free |
| Energy out per tonne | None in the base case, about 172 kWh gross as a variant | 312.5 kWh net electricity and 1,639.5 kWh heat |
| Fossil carbon | Stays in the landfill (**ASSUMED**) | Leaves as CO₂ |
| Main climate burden | Methane over decades | Fossil CO₂ at once |

The two functional units differ, so results cannot be compared directly. Convert both to 1 t of waste first.

- **Existing activity.** `msw-landfill` emits 24.7 kg CH₄ per tonne. That is inside our range of 12.1 to 27.5 kg but
  51% above our base case. Its 22.0 kg fossil CO₂ also covers transport to the site, which we leave out.
  A new process should replace or sit beside it by an explicit decision, which is **OPEN**.
- **[`inert-waste-landfill`](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/fuels-waste.yaml)**
  counts transport to the landfill and site operation only. It must not stand in for MSW, because it has no emissions from the waste itself.
- **Leachate.** [utility-wwtp](https://github.com/ChemE-as-Code/process-library/blob/main/processes/utility-wwtp/DESIGN.md)
  is designed for 381 g/m³ COD and 54 g/m³ Kjeldahl nitrogen. This leachate is 3,300 / 381 = 9 times stronger in
  COD and 2,175 / 54.4 = 40 times in nitrogen. A link by mass of water would understate the burden. Pretreatment for
  ammonia is needed, and its design is **OPEN**.
- **Electricity.** Landfill without recovery stays in the waste producer's system, and exported electricity is a
  co-product without credit in the cut-off build ([system model, sections 2 and 3](../system-model.md#3-wastes-recyclables-and-energy-recovery)).
  How to divide the burden between disposal and electricity is **OPEN**. The flare base case avoids the question.
- **Coverage list.** [`candidates.yaml`](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/coverage/candidates.yaml)
  has two matching entries: `waste-municipal-landfill` with gas recovery, covered by `msw-landfill`, and
  `waste-municipal-landfill-no-recovery`, uncovered. The no-collection variant above could fill the second. This brief
  does not edit the list.

## Hazards

**Not assessed.** A design would have to cover at least explosive gas in and around the site, toxic gas in wells and
leachate sumps, fires in the waste, slope failure, and leachate reaching groundwater.

## Recommendation and missing evidence

**Keep P3 and proceed to a concept-stage folder with the flare as base case.** The waste matches an existing process, the decay
model can be reproduced from public defaults, and one large site publishes its operating data. The result
will stay uncertain, because lifetime gas collection sets it and no one can measure that directly.

Still **OPEN**, most important first:

1. Gas collection over the life of one tonne, especially in the first two years and after aftercare.
2. DOC and DOCf of the reference waste, including the 2019 Refinement values by waste type.
3. Long-term infiltration through the cap, and how leachate strength changes over 100 years.
4. Leachate treatment: process, electricity, chemicals, sludge and nitrous oxide.
5. Site electricity, and metered diesel use.
6. Whether to replace `msw-landfill`, and how to allocate burden if an engine is added.
7. Cover soil, liner and pipe quantities. Hartland could not track its cover use in 2024 [H, p. 3].
8. Hydrogen sulfide, organic trace gases, engine emissions, metals and per- and polyfluoroalkyl substances.
9. Reporting of carbon that remains after 100 years, and emissions after that date.

## Source register

All links were opened on 2026-12-30. Only facts are used, in our own words.

| Key | Source and place used | Reuse terms |
| --- | --- | --- |
| [C] | [`chemicals` 1.5.2](https://github.com/CalebBell/chemicals), Caleb Bell and contributors. Function `Hfg`, method ATCT_G (Active Thermochemical Tables, not read here), and element masses | MIT licence |
| [E] | [US EPA, Inventory of U.S. Greenhouse Gas Emissions and Sinks 1990–2022, chapter 7 Waste](https://www.epa.gov/system/files/documents/2024-04/us-ghg-inventory-2024-chapter-7-waste_04-17-2024.pdf), 2024, p. 7-6 | Work of the US Government |
| [F] | [40 CFR Part 98, Subpart HH](https://www.ecfr.gov/current/title-40/chapter-I/subchapter-C/part-98/subpart-HH), Tables HH-1 and HH-4, text in force on 1 December 2026 | US federal regulation, public domain |
| [H] | [Capital Regional District, Hartland Landfill Operating and Environmental Monitoring 2024/2025 Report](https://www.crd.ca/media/file/hartland-landfill-operating-environmental-monitoring-2024-2025-annual-reportpdf), November 2025, pp. 2, 3, 10 | Public report, no open licence assumed. Facts only |
| [I] | IPCC, 2006 Guidelines for National Greenhouse Gas Inventories, Volume 5, [chapter 2](https://www.ipcc-nggip.iges.or.jp/public/2006gl/pdf/5_Volume5/V5_2_Ch2_Waste_Data.pdf), p. 2.14, and [chapter 3](https://www.ipcc-nggip.iges.or.jp/public/2006gl/pdf/5_Volume5/V5_3_Ch3_SWDS.pdf), pp. 3.9–3.17. The IPCC site refused automated access, so we read the [full copy hosted by a Vietnamese inventory platform](https://beta.ghg.inergy.vn/upload/others/2025/03/27/Vol%205%20-%20IPCC%202006%20-%20Waste%20-%20B%E1%BA%A3n%20%C4%91%E1%BA%A7y%20%C4%91%E1%BB%A7-a511a878-db26-4b1c-a702-426b7e571c3c.pdf). A reviewer should check the values against the original | Copyright IPCC, no open licence assumed. Facts only |
| [P] | [US EPA, LFG Energy Project Development Handbook](https://www.epa.gov/system/files/documents/2024-01/pdh_full.pdf), January 2024 file, pp. 2-4 and 3-4 | EPA publication. Facts only |
| [S] | [IPCC, 2019 Refinement: Refinements in Volume 5 (Waste)](https://www.ipcc.ch/site/assets/uploads/2019/06/2019-Refinement_Waste_SBSTA-IPCC_Special-Event.pdf), slides of 21 June 2019, slides 5–6. No numbers used | As [I] |
| [T1] | [WM Canada, Twin Creeks Environmental Assessment Study Report](https://www.wm.com/content/dam/wm/assets/landfills/twin-creeks/environmental-assessment-study-report-june2026.pdf), June 2026, pp. 4, 15 | Copyright of the operator. Facts only |
| [T2] | [WM Canada, Twin Creeks Conceptual Design Report](https://www.wm.com/content/dam/wm/assets/landfills/twin-creeks/sd2-conceptual-design-report-june2026.pdf), May 2026, pp. 13, 14, 16 | As [T1] |
| [T3] | [WM Canada, Twin Creeks Air Quality Effects Assessment Report](https://www.wm.com/content/dam/wm/assets/landfills/twin-creeks/sd3-1-air-quality-effects-assessment-report-june2026.pdf), May 2026, pp. 18, 19, 34 and Appendix 3H (PDF pp. 242–243) | As [T1] |
| [T4] | [Twin Creeks 2024 Annual Monitoring Report, Volume 1](https://www.wm.com/content/dam/wm/assets/landfills/twin-creeks/2024-annual-report-vol1-compliance-report.pdf), 25 February 2025, pp. 3, 27 and Table 6 (PDF p. 69) | As [T1] |
| [T5] | [Twin Creeks 2024 Annual Monitoring Report, Volume 2A](https://www.wm.com/content/dam/wm/assets/landfills/twin-creeks/2024-annual-report-vol2a-appendices-a-g.pdf), Table G-2 (PDF pp. 399–405) | As [T1] |

Pointers only, not used for any value:

- [IPCC 2019 Refinement, Volume 5, chapter 3](https://www.ipcc-nggip.iges.or.jp/public/2019rf/pdf/5_Volume5/19R_V5_3_Ch03_SWDS.pdf). Not opened.
- [Sich and Barlaz, landfill process model documentation, 2000](https://mswdst.rti.org/docs/Landfill_Model_OCR.pdf). Opened and set
  aside: the draft asks not to be cited, quoted or copied. Its published successor should be sought for leachate and fuel use.

The licensed databases named in the issue were not opened.
