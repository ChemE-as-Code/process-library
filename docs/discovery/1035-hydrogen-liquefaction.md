---
stage: design-brief/v1
issue: 1035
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
    document: 1035-hydrogen-liquefaction.md
    issue: 1035
    author: claude
  sha256: c9a3603ea480978aa4cbe4dea0b0b0c9c6470fbb62f1a05ffe531e7edcc456f6
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: 'Product and feed: 1,000 kg of liquid hydrogen in the plant tank. Capacity is 1,000
          kg/h, or 24 t/d, with an assumed 8,000 h/a.'
      feeds:
        state: present
        evidence: 'Product and feed plus Balances: 1,005 kg/t of hydrogen at 31 bar and 305 K, normal
          ortho-para ratio and at least 99.999%, with about 0.23 kg/kg of nitrogen make-up.'
      product_grade_state:
        state: present
        evidence: 'Product and feed: saturated liquid at 1.38 bar and 21.4 K, 97.5% para, at least 99.995
          vol% by the US propellant specification.'
      route:
        state: present
        evidence: 'Routes and demonstrated scale: hydrogen Claude cycle with closed nitrogen precooling.
          Helium Brayton and mixed-refrigerant designs are variants.'
      boundary:
        state: present
        evidence: 'Process and boundary: 80 K purification, both cycles, converters, tank and boil-off
          return are inside. Hydrogen production, compression to 31 bar, trailer loading and transport
          are outside.'
      assumptions:
        state: present
        evidence: Electricity and Balances label as assumed 95% motor efficiency, auxiliaries scaled from
          IDEALHY, 99.5% hydrogen mass efficiency, a 305 K reference temperature and the seal type.
      comparison:
        state: present
        evidence: 'Electricity: 9.44 kWh/kg of compressor power beside Leuna at 11.9 or 10.3 and IDEALHY
          at 6.40. Exergy efficiency puts the cases at 29%, 23% and 42%.'
      target:
        state: present
        evidence: 'Next deliverable: a concept entry that rebuilds Example 1 of the patent and compares
          flows, temperatures and power with its Table 1.'
    consistency:
      confirmed: true
      evidence: 'The eight items agree. Recomputed: 10.28 kWh/kg, 9,938 kJ/kg of ideal work from the stated
        enthalpy and entropy sums, the efficiencies, IDEALHY conversions, isothermal nitrogen compressor
        powers, 1,005 and 1,016.5 kg feeds, 21 kg/t boil-off, 38.5 GJ/t and 15.8 t of water. The CoolProp
        state values were not rerun. In the library, 2,070.5 kg/h and 57.31 kWh/kg of hydrogen-pem-electrolysis-1
        and the 12,510 and 470 kg/h nitrogen streams of asu-1 match.'
    sources:
      confirmed: false
      evidence: 'Confirmed: [1] 305 K and 31 bar feed, product state at 21.4 K and 1.38 bar, 3,256 + 6,184
        = 9,440 kW, 30 t/d largest plants, 70% boil-off; [7] 90 and 30 t/d plants, cycles to 60 and 30
        t/d; [10] 10.3 kWh/kg at Leuna without feed compression, 12.5-15 for Praxair, regional capacities
        adding to 348 t/d; [11] 10-20 and 2.88 kWh/kg; [14] UN 1966; [16] 10,000 lb; [17] insulation and
        asphalt rules. [2] is only a listing page, so the purity limits are unread. Unreachable: [3],
        [5], [6], [15] (robots.txt), [4] (HTTP 429), [8] (HTTP 403), [9], [13] (host or its robots.txt
        not reachable). [12]''s page names the package only; its calculated properties are unchecked.
        Library figures match the repository.'
    open:
    - 'Sources not read: [2] propellant specification (only its listing page) carries the 99.995 vol%
      purity grade; [3] IDEALHY D3.16 and [5] D1.1 (robots.txt) the auxiliaries, adsorber loss, Leuna
      at 11.9 kWh/kg and the IDEALHY comparison; [4] the TU Munich dissertation (HTTP 429) the feed purity,
      motor efficiency and nitrogen seal loss; [6] (robots.txt) cycle use by plant size; [8] (HTTP 403)
      the plant list and boil-off rate; [9] and [13] (host not reachable) the Ogishima plant and the 99.5%
      mass efficiency; [15] (robots.txt) the EU thresholds. Needed: a person''s reading, first [2], [3],
      [4], [5] and [13].'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Whether the 3,256 kW of the nitrogen cycle is net of the expanders, to be tested in the first model.
    - Metered electricity and hydrogen losses of an operating plant, which the brief wants settled before
      an inventory is published.
    - Catalyst and adsorbent amounts, tank size, relief and flare loads.
---
# Hydrogen liquefaction: nitrogen-precooled hydrogen Claude cycle

[Issue #1035](https://github.com/ChemE-as-Code/process-library/issues/1035) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · priority P3

**Proposed brief, unreviewed.** Calculation maturity is not assessed and no process ID is reserved.

**Recommendation: model a 24 t/d liquefier that precools hydrogen with a closed nitrogen cycle and liquefies it with a
hydrogen Claude cycle.** This is the established cycle family for larger plants, and an Air Products patent gives a
simulated stream table with power at exactly this size [1].

- **Electricity:** 9.44 kWh of compressor power per kg of liquid hydrogen [1], or about **10.3 kWh/kg from the grid** (*calculated* with
  **ASSUMED** motor losses and auxiliaries). These are design values. No metered plant figure was found.
- **Ideal minimum work:** **2.76 kWh/kg** (*calculated*), of which 0.57 is due to ortho-para conversion. The exergy efficiency is 29% on compressor power.
- **Hydrogen feed:** about 1,005 kg per tonne of product with an **ASSUMED** loss of 0.5%.
- **Main gaps:** metered electricity, real hydrogen losses, nitrogen make-up, and catalyst and adsorbent amounts.

Numbers in brackets refer to the [source register](#source-register). **ASSUMED** marks our own choices, *calculated* marks our
arithmetic, and **OPEN** marks what we could not source. Tonnes are metric and pressures are absolute. Patents are cited as column:line.

## Product and feed

| Item | Reference case | Basis |
| --- | --- | --- |
| Product | Liquid hydrogen, saturated at 1.38 bar and 21.4 K | [1, Table 1, stream 121] |
| Para-hydrogen | 97.5 mol% | [1, Table 1, stream 121] |
| Purity | At least 99.995 vol% | US propellant specification, which also asks for at least 95% para-hydrogen [2, p. 3, Table I]. Applying it to this plant is **ASSUMED** |
| Capacity | 1,000 kg/h, or 24 t/d | [1, Table 1] |
| Operating time | 8,000 h/a, so 8,000 t/a | Default of a European design study [3, p. 12, Table 3]. **ASSUMED** here |
| **Functional unit** | **1,000 kg of liquid hydrogen in the plant's storage tank, ready for loading** | Boil-off from the tank returns to the liquefier |

| Feed hydrogen | Value | Basis |
| --- | --- | --- |
| Pressure, temperature | 31 bar, 305 K | [1, 12:54–57] |
| Ortho/para | 75% / 25% | [1, 12:54–57] |
| Purity | At least 99.999%, with at most 10 ppm impurities, mainly nitrogen | Typical cold-box feed [4, p. 54]. The patent simulates pure hydrogen |

The specification allows at most 9 ppm of nitrogen, water and hydrocarbons together, 1 ppm of oxygen and argon, 39 ppm of helium and 1 ppm of carbon oxides
[2, p. 3]. We read revision E of 2013. A later revision exists and was not checked.

**Why para-hydrogen matters.** Warm hydrogen is 75% ortho. If it were liquefied without conversion, the slow change to para in the
tank would boil off almost 70% of the liquid [1, 1:59–2:1]. Sellers therefore specify a minimum para content [1, 2:1–3].

## Routes and demonstrated scale

| Route | Status and scale | Decision |
| --- | --- | --- |
| **Hydrogen Claude cycle, nitrogen precooling** | **Operating.** Leuna, Germany: 5 t/d since 2007 [5, pp. 4–5]. Used for larger liquefiers, up to 15 t/d or more [6, p. 2]. Air Liquide offers it up to 60 t/d with a closed nitrogen loop [7] | **Reference** |
| Helium Brayton cycle, nitrogen precooling | **Operating**, in plants of up to 3 t/d [4, p. 34]. Air Liquide offers it up to 30 t/d [7]. We found no named plant of that size with this cycle | Small-plant variant |
| Mixed-refrigerant precooling with helium-neon Brayton cycles (IDEALHY) | **Design study** for 40 and 50 t/d, 2013. The report calls all its figures estimates [3, pp. 7, 11] | Efficient variant |
| Mixed-refrigerant precooling with a high-pressure hydrogen Claude cycle | **Design study** for 25–150 t/d [6, pp. 4–5, 8] | Later variant |

**Plants by status.** The sources do not name the cycle for the plants in this table.

| Plant | Capacity | Status |
| --- | ---: | --- |
| South Korea, equipment by Air Liquide | 90 t/d | Operating. The supplier calls it the largest in the world [7] |
| North Las Vegas, USA, Air Liquide | 30 t/d | Operating since May 2022 [7] |
| La Porte, USA, Air Products and Praxair | 27.2 t/d each | Listed as built in 2021 in a 2022 review [8, Table 4, p. 2701] |
| Ogishima, Kawasaki, Japan, Kawasaki Heavy Industries | 50 t/d | **Under construction.** Completion planned for the end of 2028, demonstration use from 2030 [9] |

- **World capacity** in 2019 was about 348 t/d (*calculated* from regional totals in [10, slide 9]), of which 241 t/d in the USA.
- **The issue's link is the Ogishima plant.** It is under construction, not operating. Its cycle and energy use are not published there.
- **Largest single liquefier:** about 30 t/d according to the 2024 patent [1, 1:8–9]. The reference case stays below this.
- **Why not the most efficient design?** IDEALHY promises about a third less electricity, but we found no plant built to it. A study from Linde and
  TU Munich also expects its liquefaction cost to be about 20% higher than that of a simpler 50 t/d design [6, p. 3].

## Process and boundary

| | Content |
| --- | --- |
| **In** | Gaseous hydrogen at 31 bar, electricity, nitrogen make-up, cooling water make-up, catalyst, adsorbent |
| **Inside** | Final purification at 80 K, nitrogen cycle, hydrogen cycle, ortho-para converters, cold boxes, storage tank, return of boil-off, cooling system, vent or flare |
| **Out** | Liquid hydrogen in the tank, hydrogen lost to vent or flare, nitrogen to air, water vapour, blowdown, spent catalyst and adsorbent |
| **Outside** | Hydrogen production and bulk purification, feed compression to 31 bar, trailer loading, transport, regasification |

The steps in the reference design [1]:

1. The feed is cooled to about 80 K against nitrogen [1, 7:1–8].
2. Swing adsorbers remove residual methane, oxygen and nitrogen, which would freeze later [1, 8:14–21].
3. A first catalyst bed converts part of the ortho-hydrogen. The gas is then cooled again to 80 K [1, 8:22–27].
4. The hydrogen is cooled to about 25 K, with three more catalyst beds on the way [1, 8:28–44].
5. A last bed converts the cold, dense liquid at high pressure, so that no vapour forms in the catalyst [1, 8:44–52].
6. The liquid is flashed in stages. Vapour returns to the compressors and liquid goes to the tank [1, 9:1–28].
7. A hydrogen recycle at 34.7 bar, expanded in three turbines, supplies the cold below 80 K [1, 10:4–18; Table 1].

Older plants differ. Leuna evaporates imported liquid nitrogen once and fills the catalyst into the heat exchangers [5, p. 4].

**Loading is outside the boundary** because its losses depend on the trailer and the customer. The design can take back vapour from
tankers being loaded [1, 10:44–49], so a later version could include it.

## Electricity

### Reported values

None of these is stated to be a metered value.

| Case | kWh per kg | Label | What is included |
| --- | ---: | --- | --- |
| **Reference: hydrogen Claude, closed nitrogen cycle, 24 t/d** [1, Table 1] | **9.44** | Design, simulated | Nitrogen cycle 3.26, hydrogen cycle 6.18. No feed compression. Motor losses, auxiliaries and heat leak are not mentioned |
| Leuna, 5 t/d, hydrogen Claude [5, pp. 4–5] | 11.9 | Built plant, calculated by the source | Includes liquid nitrogen at an assumed 0.4 kWh per litre. Feed arrives at 24 bar |
| Leuna, second figure [10, slide 11] | 10.3 | Built plant, published by the supplier | No feed compression. Treatment of liquid nitrogen not stated |
| Ingolstadt, 4.4 t/d, closed [5, pp. 3, 5] | 13.6 | Built plant, calculated by the source | As the first Leuna row, feed at 21 bar |
| Praxair plants, USA [8, p. 2701] | 12.5–15 | Reported as typical | Boundary not stated [10, slide 11] |
| Improved 5 t/d hydrogen Claude [6, p. 2] | 10 | Design | Includes liquid nitrogen at 0.40 kWh per litre |
| Helium Brayton, up to 3 t/d [4, pp. 34–35] | 12–13.5 | Reported | Liquid nitrogen precooling. Its share is not stated |
| Industrial liquefiers, US DOE [11, p. 3] | 10–20 | Reported range | Boundary not stated |
| IDEALHY, 50 t/d [3, p. 13, Table 5] | 6.40 | **Projected** | Includes feed compression from 20 bar |
| IDEALHY, whole plant [3, p. 13, Table 5] | 6.75 | **Projected** | Adds cooling system, tank boil-off and other auxiliaries [3, p. 12, Section 4.3] |

The IDEALHY rows are *calculated* from the power list: 13,332 kW × 24 / 50,000 = 6.40, and 14,057 kW gives 6.75. The report prints 6.76 for the second.
Its feed compressor takes 1,520 kW, or 0.73 kWh/kg [3, p. 13, Table 5], so 5.67 is the value to compare with the rows without feed compression.

**Storage and boil-off boundary of each figure.** Flash gas forms when the liquid is let down in pressure. Boil-off forms later, from heat leaking into the tank.
"In" means that the source counts it in the figure. A tank or return line that is only drawn or described does not show that its load is counted.

| Case | Storage tank | Tank boil-off |
| --- | --- | --- |
| Reference, 9.44 | In the flowsheet: product stream 121 is drawn from tank 14 [1, 9:1–28; Table 1]. Tank size and heat leak: **OPEN** | The design can return it to the low-pressure compressor [1, 10:44–49]. Table 1 lists no boil-off stream, so whether 9.44 counts it is **OPEN** |
| Reference, grid, 10.28 (next section) | In, by our boundary. Size: **OPEN** | Return is in, by our boundary. The only allowance is an unknown share of the auxiliaries scaled from IDEALHY. The real load is **OPEN** |
| Leuna, 11.9 | **OPEN** | The plant has an ejector that reliquefies boil-off and flash gas [8, p. 2700]. Whether 11.9 counts tank boil-off is **OPEN** |
| Leuna, second figure, 10.3 | **OPEN** | **OPEN** |
| Ingolstadt, 13.6 | The plant had a vacuum-insulated tank [5, p. 3]. Whether 13.6 counts it is **OPEN** | **OPEN**. The source describes recycling of flash gas only [5, p. 3] |
| Praxair plants, 12.5–15 | **OPEN** | **OPEN** |
| Improved 5 t/d hydrogen Claude, 10 | **OPEN** | **OPEN** |
| Helium Brayton, 12–13.5 | **OPEN** | **OPEN** |
| Industrial liquefiers, US DOE, 10–20 | **OPEN** | **OPEN**. The record's note on boil-off concerns its supply-chain cost model, not this range [11, p. 6, note 16] |
| IDEALHY, 6.40, and 5.67 without feed compression | Out. The figure covers the liquefaction process only [3, pp. 12–13, Section 4.3, Table 5] | Out. The flash-gas cycle is in, at 100 kW [3, p. 13, Table 5]; the extra flow from tank boil-off is an auxiliary [3, p. 12, Section 4.3] |
| IDEALHY whole plant, 6.75 | In: on-site storage of up to three weeks of production [3, pp. 11–12, Sections 4.1 and 4.3] | In, within the 725 kW of auxiliaries [3, p. iii; p. 12, Section 4.3; p. 13, Table 5]. Its own share and the boil-off rate are **OPEN** |

Only the two IDEALHY figures have a stated boundary for boil-off. The others can therefore not be corrected to a common basis.

**The two Leuna figures do not agree.** Neither source explains the gap of 1.6 kWh/kg. We use 11.9 because its nitrogen basis is stated.

### Reference case

| Step, *calculated* | kWh/kg |
| --- | ---: |
| Compressor power: 9,440 kW / 1,000 kg/h [1, Table 1] | 9.44 |
| Divided by 95% motor and drive efficiency, the value used in [4, p. 94, Table 8.4], **ASSUMED** here | 9.94 |
| Plus auxiliaries: 725 kW × 24 / 50,000 = 0.35, scaled from IDEALHY [3, p. 13], **ASSUMED** | **10.28** |

**Check of the nitrogen cycle.** The patent lists compressors 29, 31, 33 and 35 together at 3,256 kW. Two of them (33, 35) are driven by the nitrogen
expanders [1, 7:59–61]. Ideal isothermal work at 305 K, with *RT* = 90.5 kJ/kg and flows and pressures from Table 1, is:

| Compressor | Flow, kg/h | Pressure, bar | Ideal power, kW |
| --- | ---: | --- | ---: |
| 29 | 4,002 | 1.06 → 10.31 | 229 |
| 31 | 71,747 | 10.31 → 30.53 | 1,959 |
| 33 and 35 | 39,285 | 30.53 → 64.12 | 733 |

The flow of 31 is the sum of streams 161, 181, 183 and 186. Pressure drops are ignored. If 3,256 kW covered all four machines, their isothermal efficiency would be 90%, which looks too
good. For 29 and 31 alone it is 67%. We therefore read 3,256 kW as net power. This is our reading, and the first model should test it.

### Ideal minimum work

The minimum work is *w* = (*h*₂ − *h*₁) − *T*₀ (*s*₂ − *s*₁), with state 1 the feed and state 2 the liquid.

**States:** feed at 305 K and 31 bar with 25% para. Product is saturated liquid at 1.38 bar (21.36 K) with 97.5% para. The surroundings are at *T*₀ = 305 K, equal to the feed temperature (**ASSUMED**).

| Contribution, *calculated* | Δ*h*, kJ/kg | Δ*s*, kJ/(kg K) | *w*, kJ/kg | *w*, kWh/kg |
| --- | ---: | ---: | ---: | ---: |
| Cooling and liquefying at 25% para | −4,030.1 | −39.056 | 7,882 | 2.19 |
| Conversion from 25% to 97.5% para | −507.7 | −8.406 | 2,056 | 0.57 |
| **Total** | **−4,537.8** | **−47.462** | **9,938** | **2.76** |

Total: 305 × 47.462 − 4,537.8 = 9,938 kJ/kg, and 9,938 / 3,600 = 2.76 kWh/kg. At *T*₀ = 298.15 K with the same feed it is 2.67.

**Property method** [12]:

- CoolProp 8.2.0, `PropsSI`, equations of state for normal hydrogen and para-hydrogen. CoolProp takes both from Leachman et al. (2009), which we did not read.
- The feed uses the pressure correction of normal hydrogen, and the liquid uses para-hydrogen.
- Ortho and para are put on one scale through their ideal-gas heat capacities (`CP0MOLAR`). At 1,000 K their enthalpies are set equal and the entropy of ortho is set *R* ln 3 higher.
- Ideal mixing entropy is added. The 2.5% ortho in the liquid is treated as an ideal mixture (**ASSUMED**).
- The conversion heat at 21.36 K comes out as 700.3 kJ per kg of ortho converted, and 72.5% of the hydrogen is converted: 0.725 × 700.3 = 507.7. A separate rigid-rotor calculation at 20.4 K gives 704.

**Checks against published ideal work:**

| Published case | Published | Our method |
| --- | ---: | ---: |
| 20 bar feed [11, p. 3]. We assume 298.15 K, 1.01 bar and 99.8% para | 2.88 | 2.91 |
| 25 bar and 303.15 K feed, liquid at 2 bar [4, p. 92; 6, p. 3]. We assume 98% para | about 2.7 | 2.77 |
| 1.01 bar and 303 K feed, 99.8% para [4, p. 25] | about 3.8 | 4.02 |

The first two agree within 3%. The third differs by 6%, and we did not find out why.

### Exergy efficiency

**States used.** The product is saturated liquid at the stated pressure in each case.

| Case | Feed | Product | Surroundings *T*₀ |
| --- | --- | --- | --- |
| Reference | 31 bar, 305 K, 25% para [1, 12:54–57] | 1.38 bar, 97.5% para [1, Table 1, stream 121] | 305 K, **ASSUMED** |
| Leuna | 24 bar [5, p. 5, Table 1]. 300 K **ASSUMED**, as the source gives only "below 313 K". 25% para **ASSUMED** | 1.3 bar, 95% para [5, p. 5, Table 1] | 300 K, **ASSUMED** |
| IDEALHY, both rows | 20 bar, 293 K, 25% para [3, p. 5, Table 1] | 2 bar, 22.8 K, 98% para, the stated minimum [3, p. 5, Table 1; p. 11, Section 4.1] | 293 K, the ambient temperature assumed by the source [3, p. 5, Section 3.1.2] |

IDEALHY, *calculated* with [12]: Δ*h* = −4,347.6 kJ/kg and Δ*s* = −48.130 kJ/(kg K), so *w* = 293 × 48.130 − 4,347.6 = 9,754 kJ/kg, or 2.71 kWh/kg.
Its electricity is from [3, p. 13, Table 5].

| Case, *calculated* | Ideal work, kWh/kg | Electricity, kWh/kg | Efficiency |
| --- | ---: | ---: | ---: |
| **Reference, compressor power** | 2.76 | 9.44 | **29%** |
| **Reference, grid electricity** | 2.76 | 10.28 | **27%** |
| Leuna | 2.75 | 11.9 | 23% |
| IDEALHY process | 2.71 | 6.40 | 42% |
| IDEALHY whole plant | 2.71 | 6.75 | 40% |

The source gives 23.6% for Leuna [5, p. 5]. Each row uses its own inlet and outlet, so the percentages can be compared better than the kWh values. Differences in the storage and boil-off boundary remain.

**Feed pressure is a hidden input.** Ideal isothermal compression to 31 bar at 305 K takes 0.16 kWh/kg from 20 bar and 1.20 kWh/kg from 1.01 bar
(*calculated*, same method). Real compressors need more. A comparison of liquefiers must state the feed pressure.

## Balances per tonne of liquid hydrogen

### Hydrogen

The patent's table closes without any loss: 1,000.0 kg/h in and 999.9 kg/h out [1, Table 1]. Real plants lose some hydrogen.

| kg per t, reference | In | Out | Basis |
| --- | ---: | ---: | --- |
| Hydrogen feed | 1,005.0 | | 1,000 / 0.995 |
| Liquid hydrogen in the tank | | 1,000.0 | Functional unit |
| Adsorber regeneration, to flare | | 1.0 | 0.1% [3, p. 12, Table 3] |
| Compressor seals and purge, to vent or flare | | 4.0 | By difference |
| **Total** | **1,005.0** | **1,005.0** | |

**The balance closes by construction** and does not check a plant. The 99.5% mass efficiency is a modelling assumption of a US national laboratory
[13, p. 7]. Using it here is **ASSUMED**.

- **High-loss case:** IDEALHY assumes 1.5% loss in the feed compressor, 0.1% in the adsorbers and 0.025% in the flash-gas compressor, so 1,016.5 kg of feed [3, pp. 12, 16–17].
  The reference has no feed compressor, but its recycle compressor handles about seven times the feed flow. Its seal loss is **OPEN**.
- **Purge:** helium and neon pass the adsorbers and need a purge if the feed contains them [1, 9:61–10:3]. The amount is **OPEN**.

**Boil-off.** Large tanks are designed for less than 0.1% per day [8, p. 2709]. IDEALHY plans a tank for up to three weeks of production
[3, p. 8]. For 24 t/d that is 504 t, which would boil off 0.50 t/d, or **21 kg per tonne of product** (*calculated*, full tank, 0.1% per day). In the
reference it returns to the liquefier, so it costs electricity but no feed. If it were vented, the feed would rise by about 2%.

### Nitrogen

| Case | Nitrogen, kg per kg of liquid hydrogen | Basis |
| --- | --- | --- |
| **Reference, closed cycle** | About **0.23** make-up as gas | *Calculated*: 0.2% of the compressor flow for carbon-ring seals [4, p. 51], times 115,000 kg/h through the compressors. The seal type is **ASSUMED** |
| Variant, liquid nitrogen evaporated once | More than **7.9** | *Calculated*: more than 40% of 9.9 kWh/kg, at 0.5 kWh per kg of nitrogen [4, pp. 94–95] |

**Check of the variant.** Cooling the feed from 305 to 80 K, including conversion to 48.6% para, takes 3,186 kJ/kg. Liquid nitrogen at 1.2 bar warmed to 300 K takes up 430 kJ/kg.
The feed alone therefore needs 7.4 kg/kg (*calculated* with [12]). The hydrogen recycle needs more on top.

Nitrogen for purging, inerting and seal gas is **OPEN**.

### Cooling

The heat to remove is the compressor power plus the heat given up by the hydrogen: 9,440 + 4,537.8 × 1,000 / 3,600 = 10,700 kW, or **38.5 GJ per tonne**.
If a wet cooling tower removed all of it by evaporation, it would evaporate **15.8 t of water per tonne** (*calculated* with 2,442 kJ/kg at 25 °C from [12]). Blowdown, drift and
motor losses are left out. IDEALHY states 15 m³ of cooling water per tonne for its design [3, p. 16].

### Catalyst and adsorbent

- **Catalyst:** hydrous ferric oxide is used in most industrial liquefiers [4, p. 19]. Amount and life are **OPEN**.
- **Adsorbent:** charcoal or molecular sieve at about 80 K, regenerated with warm hydrogen [4, p. 54]. Amount and life are **OPEN**.

## Hazards and emissions

**Not assessed.** This is not a safety review. The rules below show what applies in the USA and the EU.

| Topic | What the source says |
| --- | --- |
| Transport | Refrigerated liquid hydrogen is UN 1966, flammable gas, division 2.1. Forbidden on aircraft [14] |
| Major accidents, EU | Hydrogen thresholds are 5 t (lower tier) and 50 t (upper tier) [15, Annex I, part 2, entry 15]. A 504 t tank is ten times the upper tier |
| Accidental release, USA | Hydrogen is a listed flammable substance with a threshold of 10,000 lb, or 4.5 t [16] |
| Air condensation | Liquid-hydrogen piping can condense air. The US rule for consumer sites asks for vapour-tight insulation, to avoid oxygen enrichment, and bans uninsulated cold piping above asphalt [17, (c)(1)(v)] |

The last rule does not cover hydrogen producers' own plants [17, (a)(2)(ii)]. It is cited because it describes the hazard.

- **Solid impurities:** air gases freeze in the cold section and can damage it, so the adsorbers are a safety item too [4, p. 54].
- **Cold and pressure:** liquid trapped between valves evaporates and builds up pressure. Relief design, vent and flare loads are **OPEN**.
- **Asphyxiation and cold burns** from hydrogen and nitrogen need a site assessment.
- **Hydrogen to air:** up to 5 kg per tonne in the reference, if none is burnt. The split between vent and flare and the climate effect are **OPEN**.

## Links to the library

The specifications are cited to fixed versions of the files, so the line numbers stay valid.

| Entry | Relation |
| --- | --- |
| [`hydrogen-pem-electrolysis-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hydrogen-pem-electrolysis-1) | **Best match as feed.** 2,070.5 kg/h, or 49.7 t/d ([`DESIGN.md`, D-002, line 74](https://github.com/ChemE-as-Code/process-library/blob/bef7fb503a43399c9859281e5089719eeef4bcc4/processes/hydrogen-pem-electrolysis-1/DESIGN.md?plain=1#L74)), at 30 bar, at least 99.999 mol%, with about 5 ppm oxygen ([D-006, lines 148–149](https://github.com/ChemE-as-Code/process-library/blob/bef7fb503a43399c9859281e5089719eeef4bcc4/processes/hydrogen-pem-electrolysis-1/DESIGN.md?plain=1#L148-L149)). It would supply two reference liquefiers. At 30 bar the ideal work changes by less than 1% |
| [`hydrogen-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hydrogen-1) | Feed only after more purification: 99.9 mol%, rest nitrogen, at 28.5 bar and 313 K ([`DESIGN.md`, D-002, lines 36–37](https://github.com/ChemE-as-Code/process-library/blob/bef7fb503a43399c9859281e5089719eeef4bcc4/processes/hydrogen-1/DESIGN.md?plain=1#L36-L37)) |
| [`asu-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/asu-1) | Can supply the gaseous make-up nitrogen, about 230 kg/h, from its product of 12,510 kg/h at 9.0 bar ([`DESIGN.md`, stream 9, line 89](https://github.com/ChemE-as-Code/process-library/blob/bef7fb503a43399c9859281e5089719eeef4bcc4/processes/asu-1/DESIGN.md?plain=1#L89)). **It cannot supply the once-through variant:** that needs more than 7,900 kg/h of liquid nitrogen, and the plant sends only 470 kg/h to its storage tank ([stream 11, line 91](https://github.com/ChemE-as-Code/process-library/blob/bef7fb503a43399c9859281e5089719eeef4bcc4/processes/asu-1/DESIGN.md?plain=1#L91)) |
| [#1034](https://github.com/ChemE-as-Code/process-library/issues/1034), hydrogen purification | Its brief targets at least 99.97% hydrogen ([lines 11–12](https://github.com/ChemE-as-Code/process-library/blob/c227c36e3ba0a547bbec2b5436a68b0010f729f8/docs/discovery/1034-hydrogen-purification.md?plain=1#L11-L12)), delivered at 2,000 kPa gauge, or about 21 bar ([lines 50–51](https://github.com/ChemE-as-Code/process-library/blob/c227c36e3ba0a547bbec2b5436a68b0010f729f8/docs/discovery/1034-hydrogen-purification.md?plain=1#L50-L51)). That is below the purity and pressure of our feed, so it would need more purification and compression. The adsorbers at 80 K belong here, because they share the cold box |
| [#1645](https://github.com/ChemE-as-Code/process-library/issues/1645), natural gas liquefaction | Separate product and plant. Mixed-refrigerant precooling could reuse its methods, but not its flowsheet |

**Size of the step.** Liquefaction adds 10.3 kWh/kg to the 57.31 kWh/kg of `hydrogen-pem-electrolysis-1` ([`DESIGN.md`, D-005, line 136](https://github.com/ChemE-as-Code/process-library/blob/bef7fb503a43399c9859281e5089719eeef4bcc4/processes/hydrogen-pem-electrolysis-1/DESIGN.md?plain=1#L136)), or 18%.

The plant has one product, so no allocation is needed (`single-output` in the [system model](../system-model.md)). No library data were changed.

## Open points

1. Metered electricity of an operating plant, with feed pressure and nitrogen supply stated.
2. Whether the patent's power is shaft or electrical power, and whether it is net of the expanders.
3. Hydrogen losses from compressor seals, purge and regeneration, and how much of them is burnt.
4. Nitrogen make-up and seal gas.
5. Amount and life of catalyst and adsorbent.
6. Size of the tank, real boil-off, and losses during loading. Also whether each published electricity figure counts the tank and its boil-off.
7. Cycle used at the 27–50 t/d plants.
8. The difference between the two Leuna figures.
9. Part-load behaviour, which matters with electrolytic hydrogen.

## Next deliverable

A concept-stage process entry, limited to the reference case:

- Rebuild the patent's Example 1 and compare flows, temperatures and power with Table 1. Its Examples 2 and 3 give two more test cases.
- Use separate property models for ortho- and para-hydrogen. A model with normal hydrogen only would miss 0.57 kWh/kg of ideal work.
- Feed it from `hydrogen-pem-electrolysis-1` at 30 bar.
- Add once-through liquid nitrogen and mixed-refrigerant precooling later as variants.

## Priority recommendation

**Keep P3, and mark the topic ready for a concept model.** The route is proven at industrial scale, and the stream table is good enough
to test a model. The mass balance is simple. The world market is small, about 350 t/d in 2019, so more widely used products should come first. Points 1 and 3
should be settled before an inventory is published.

## Source register

Read on 2026-12-29. All facts are restated in our own form. Patent status and freedom to operate were not checked. "No open licence" means that we
found none stated in the document. Only single facts are used from such sources.

| No. | Source | Used for | Reuse terms |
| ---: | --- | --- | --- |
| 1 | Higginbotham, P., Petrik, J. H. and Harris, C. F., [US 12,181,215 B2](https://patents.google.com/patent/US12181215B2/en), Hydrogen liquefier, Air Products and Chemicals, 31 December 2024. Table 1 is in columns 13–14 | Reference design, streams, power | US patent text. Facts only |
| 2 | US Department of Defense, [MIL-PRF-27201E](https://everyspec.com/MIL-PRF/MIL-PRF-010000-29999/MIL-PRF-27201E_53011/), Propellant, Hydrogen, 2013 | Product grade | US government work, approved for public release |
| 3 | Stolzenburg, K. et al., [Hydrogen Liquefaction Report, IDEALHY D3.16](https://www.idealhy.eu/uploads/documents/IDEALHY_D3-16_Liquefaction_Report_web.pdf), 16 December 2013, EU grant 278177. Read as the copy on web.archive.org | Advanced cycle, auxiliaries, losses, cooling water | Public report. No open licence |
| 4 | Cardella, U. F., [Large-scale hydrogen liquefaction under the aspect of economic viability](https://mediatum.ub.tum.de/doc/1442078/1442078.pdf), dissertation, TU Munich, 2018. Printed page numbers. Read as the copy on web.archive.org | Feed purity, catalyst, nitrogen, seal losses, efficiencies | No open licence |
| 5 | Essler, J. et al., [Report on technology overview and barriers, D1.1](https://www.idealhy.eu/uploads/documents/IDEALHY_D1-1_Report_Tech_Overview_and_Barriers_web2.pdf), EU grant 278177. Read as the copy on web.archive.org | Leuna and Ingolstadt | Public report. No open licence |
| 6 | Cardella, U., Decker, L. and Klein, H., Economically viable large-scale hydrogen liquefaction, IOP Conf. Ser.: Mater. Sci. Eng. 171 (2017) 012013, [doi:10.1088/1757-899X/171/1/012013](https://doi.org/10.1088/1757-899X/171/1/012013) | Cycle use by size, design studies, costs | CC BY 3.0 |
| 7 | Air Liquide Engineering & Technologies, [Hydrogen Liquefier, small to mid-scale](https://engineering-technologies.airliquide.com/technologies/hydrogen-syngas/hydrogen-liquefier-small-mid-scale), web page | Plants in operation, cycles offered | No open licence. Supplier's statements |
| 8 | Al Ghafri, S. Z. S. et al., Hydrogen liquefaction: a review of the fundamental physics, engineering practice and future opportunities, Energy Environ. Sci. 15 (2022) 2690–2731, [doi:10.1039/D2EE00099G](https://doi.org/10.1039/D2EE00099G) | Plant list, Leuna boil-off ejector, Praxair energy use, tanks | CC BY 3.0 |
| 9 | Kawasaki Heavy Industries, [press release](https://global.kawasaki.com/en/corp/newsroom/news/detail/?f=20261019_6788), 19 October 2026, the link in the issue | Plant under construction | No open licence. Company's statements |
| 10 | Decker, L. (Linde), [Latest global trend in liquid hydrogen production](https://www.sintef.no/globalassets/project/hyper/presentations-day-1/day1_1430_decker_latest-global-trend-in-liquid-hydrogen-production_linde.pdf), HYPER closing seminar, Brussels, 10 December 2019 | World capacity, second Leuna figure | No open licence. Supplier's statements |
| 11 | Connelly, E. et al., [DOE Hydrogen and Fuel Cells Program Record 19001](https://www.hydrogen.energy.gov/pdfs/19001_hydrogen_liquefaction_costs.pdf), Current status of hydrogen liquefaction costs, 9 September 2019 | Energy range, ideal work | US Department of Energy publication. Facts only |
| 12 | Bell, I. H. et al., [CoolProp 8.2.0](https://github.com/CoolProp/CoolProp), equations of state for normal, para- and ortho-hydrogen, nitrogen and water | All calculated properties | MIT |
| 13 | Bracci, J., Koleva, M. and Chung, M., Levelized Cost of Dispensed Hydrogen for Heavy-Duty Vehicles, National Renewable Energy Laboratory, March 2024, [NREL/TP-5400-88818](https://www.nrel.gov/docs/fy24osti/88818.pdf), Figure 4.2. Read as the copy on web.archive.org | Mass efficiency of 99.5% | US national laboratory report. Facts only |
| 14 | [49 CFR 172.101](https://www.govinfo.gov/content/pkg/CFR-2023-title49-vol2/xml/CFR-2023-title49-vol2-sec172-101.xml), Hazardous Materials Table, 2023 edition | Transport class | US government work |
| 15 | [Directive 2012/18/EU](https://www.legislation.gov.uk/eudr/2012/18/annex/I), Annex I | Major-accident thresholds | EU law, reuse under Decision 2011/833/EU |
| 16 | [40 CFR 68.130](https://www.govinfo.gov/content/pkg/CFR-2023-title40-vol17/xml/CFR-2023-title40-vol17-sec68-130.xml), 2023 edition | Threshold quantity | US government work |
| 17 | [29 CFR 1910.103](https://www.govinfo.gov/content/pkg/CFR-2023-title29-vol5/xml/CFR-2023-title29-vol5-sec1910-103.xml), 2023 edition | Air condensation | US government work |

**Set aside, no values used:** Ullmann's *Hydrogen, 4. Liquefaction* and the ProBas data set named in the issue. Neither was read. The issue thread's summary of the
Ullmann properties chapter was used only as a pointer to topics.
