---
stage: design-brief/v1
issue: 1046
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
    document: 1046-inorganic-polymers.md
    issue: 1046
    author: claude
  sha256: 09fb6dcffc5c73249d23d786ea6f33a024ec14c4e7443ba2a59d6f5adca36311
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: The opening text uses 1 t of solution with 34.8% dissolved silicate. Routes assumes
          33,112 t/a of glass, about 95,000 t/a of solution, over 8,760 h/a.
      feeds:
        state: present
        evidence: Whole plant table gives 269 kg dry sand, 139.2 kg soda ash, 552 kg softened water and
          100 kg steam per tonne of solution.
      product_grade_state:
        state: present
        evidence: 'Product sets the liquid German 37/40 grade: 26.7% SiO2, 8.1% Na2O and a weight ratio
          of 3.30 at about 1,350 kg/m³.'
      route:
        state: present
        evidence: Routes selects a tank furnace at 1,300 to 1,400 °C followed by pressure dissolving at
          6 bar.
      boundary:
        state: present
        evidence: Boundary covers raw material storage to solution storage, with off-gas filter and heat
          recovery. Quarrying, soda ash making, powder drying and users are out.
      assumptions:
        state: present
        evidence: 'Assumptions are labelled in place: the US audit tonnage is solid glass, steam stays
          in the product, and recovered furnace heat all goes to dissolving.'
      comparison:
        state: present
        evidence: Energy compares seven furnace fuel figures per tonne of glass, including 6.05 GJ in
          the BREF record against a benchmark of up to 5.
      target:
        state: present
        evidence: Before building the process ends with a block flow diagram carrying SiO2, Na2O, water
          and heat balances.
    consistency:
      confirmed: true
      evidence: 'Recomputed the furnace and solution balances (residuals 4.9 and 1.7 kg), weight ratio,
        fuel of 2.30 GJ, CO2 of 187 kg, feed demand and the audit conversions; all agree. Quartz-sand-1
        and soda-ash-1 match the purities quoted. The clash with #1158 is listed as open.'
    sources:
      confirmed: false
      evidence: 'Confirmed: [1], whose cited link returned an outage page, was checked in the Spanish
        environment ministry''s copy of the same 2007 document: 37/40 grade, furnace record (772.1 and
        399.6 kg, 6,053 and 708 MJ, 540 kg CO2), 0.1 t steam, temperatures, filter aid, capacity shares,
        5 GJ/t benchmark. [2] two and three US sites; [7] one furnace, two boilers, a spray dryer; [9]
        36,500 tons, 8,760 h, 1,068,875 kWh, 217,873 MMBtu, product basis not stated. Unread: [3]-[6],
        [10], [11] (HTTP 429, host rate limit), [8], [13] (robots.txt). [7]''s 6.0 lb/ton limit and [12]''s
        property values are unchecked. Quartz-sand-1, soda-ash-1 and the open glass estimate match the
        repository.'
    open:
    - 'The brief asks for agreement that #1158 owns the single process and that #1046 closes into it.
      Needed: a maintainer''s decision, so that no second scope starts here.'
    - 'The #1158 brief now states that it governs the process and uses a different basis: PQ grade N at
      37.6% solids and ratio 3.22, with 150 t/d of glass, against 34.8%, 3.30 and 91 t/d here. Needed:
      one agreed grade and capacity.'
    - 'Sources not read: [3], [4], [5] (HTTP 429, host rate limit) carry the scale of the members not
      selected; [6] the 5.1-5.8 GJ/t furnace comparison; [10] and [11] the dissolving cycle and continuous
      dissolving; [8] the Diatom permit (robots.txt) the 4.0 GJ/t design value and dust load; [13] Regulation
      2018/2066 (robots.txt) the 56.1 and 77.4 kg/GJ factors behind the 187 kg of CO2; [7] the NOx limit
      and [12] the property values are unchecked. Needed: a person''s reading, first [13].'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Furnace fuel identity and the heat balance of off-gas recovery.
    - Dissolving cycle, cake losses and the split of electricity.
    - Feed assays and dust composition to close both oxides.
---
# Inorganic polymers: sodium silicate solution by the furnace route

**Proposed brief, unreviewed**, for [#1046](https://github.com/ChemE-as-Code/process-library/issues/1046) under tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174). Priority P3. No process ID is reserved. Calculation maturity: **not assessed**.

**Recommendation: carry forward one product, sodium silicate solution of the German 37/40 grade, made by melting sand with soda ash and dissolving the glass.** "Inorganic polymers" is a family, not a product. Of its members, this one has both an industrial furnace inventory in the open and no process folder yet. The functional unit is **1 t of solution with 34.8% dissolved silicate, at the storage tank outlet**.

**This product already has its own issue, [#1158](https://github.com/ChemE-as-Code/process-library/issues/1158).** Build one process, under #1158, and use this brief as its starting point. #1046 should not lead to a second folder.

**Main results**, per tonne of solution (*calculated* from the sources below):

- **Feeds:** 269 kg of dry sand, 139 kg of soda ash and 652 kg of water, of which 100 kg enters as steam.
- **Balance:** 1.7 kg more goes in than comes out. That is 0.4% of the dry feed.
- **Fuel:** 2.30 GJ in total. The furnace burns 2.11 GJ and gives back 0.25 GJ of heat. Dissolving needs 0.42 GJ, as steam and preheated water, so a boiler burns another 0.19 GJ.
- **CO₂:** 58 kg from the carbonate, plus about 129 kg from fuel if the plant burns natural gas.
- **Capacity and electricity are ASSUMED.** Both rest on one US audit that does not say whether its tonnage is solid glass or solution.
- **Data gap:** the only full furnace record does not name its fuel. Its CO₂ and SO₂ point to some oil firing, so it is not a clean gas case.

Numbers in brackets point to the [source register](#source-register). **ASSUMED** marks our own choices, *calculated* marks our arithmetic, and **OPEN** marks missing data. Percentages are by mass and tonnes are metric. "WR" is the weight ratio of SiO₂ to Na₂O. "Glass" means solid sodium silicate.

## Narrowing the class

| Member | Demonstrated scale in the sources read | Open process data | Library position | Decision |
| --- | --- | --- | --- | --- |
| **Sodium silicate (water glass)** | **Industrial.** 704,000 t in 1995 from 13 West European plants, of which 300,000 t was WR 3.3 furnace solution [1, p. 436]. Furnaces of under 40 to 350 t/d [1, p. 451] | Feeds, energy, water and emissions of one furnace, and steam for dissolving [1] | Solid glass has a screening estimate. The solution has none, and no folder exists | **Selected** |
| Polyphosphates | Industrial. Two US sites for hexametaphosphate and three for tripolyphosphate in 2015 [2, p. 1]. One hexametaphosphate furnace run at 544 kg/h [3, col. 4, ll. 3–6] | Partial, in patents | [`sodium-tripolyphosphate-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/sodium-tripolyphosphate-1) covers tripolyphosphate | Not selected. Hexametaphosphate is the best second choice |
| Silicones | Sold industrially; polymer tonnage **OPEN** here | Stoichiometry in the library's own brief | [#1706 brief](1706-dimethylsiloxane-intermediates.md) for the rings, `methylchlorosilanes-1` upstream, [#1237](https://github.com/ChemE-as-Code/process-library/issues/1237) for the polymers | Covered elsewhere |
| Polysulfides | A plant recipe is known; tonnage **OPEN** | Patents | [#1550 brief](1550-polysulfide-rubber.md) | Covered elsewhere |
| Polysilazanes | Laboratory only in the patent read: a 6 L reactor [4, Example 1]. Plant scale **OPEN** | None at plant scale | None | Not selected |
| Polyphosphazenes | Laboratory only in the patent read: a 12 L flask [5, col. 2, ll. 55–61]. Plant scale **OPEN** | None at plant scale | None | Not selected |

The other materials named in the issue have their own trackers: aerogels ([#831](831-aerogels.md)), ceramic fibres (#988), boron nitride (#747) and silicon nitride ([#1471](1471-silicon-nitride-powder.md)).

**Why the solution and not the solid.** The solid glass is already an open activity, `sodium-silicate-solid-glass-furnace` in [`lci/open/inorganics-gases-fertilisers.yaml`](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/inorganics-gases-fertilisers.yaml). That estimate leaves out dissolving, batching power and emissions other than CO₂. Most commercial silicate is sold as a concentrated solution [1, p. 437], and the library's users of silicate dose it as a liquid.

## Product

| Property | Reference case | 37/40 grade [1, Table 7.51, p. 438] |
| --- | ---: | ---: |
| SiO₂ | 26.7% | 26.6–27.0% |
| Na₂O | 8.1% | 7.8–8.2% |
| Dissolved silicate | 34.8% | 34.4–35.2% |
| WR | 3.30 | 3.30–3.40 |
| Molar ratio | 3.41 | 3.40–3.51 |
| Density at 20 °C | about 1,350 kg/m³ | 1,345–1,355 kg/m³ |
| Viscosity at 20 °C | in range | 50–100 mPa·s |
| pH at 20 °C | in range | 11.4 |

We choose the middle of the solids range (**ASSUMED**). The ratio follows from the furnace feeds, not from the grade: 772.1 kg of sand over 233.7 kg of Na₂O gives 3.30. This sits at the lower edge of the range, so a real plant would aim slightly higher.

The BREF calls 37/40 the largest liquid grade in Germany [1, p. 438]. Limits for iron, chloride and insolubles are **OPEN**.

**State the basis with every figure.** One tonne can mean solution, solid glass or SiO₂. German capacity, for instance, is given as about 350,000 t/a *counted as SiO₂* [1, p. 436].

## Routes and demonstrated scale

| Route | Conditions | Demonstrated scale | Decision |
| --- | --- | --- | --- |
| **Tank furnace, then pressure dissolving** | 1,300–1,400 °C, usually 12–18 h in the furnace [1, p. 442] | The usual technique [1, p. 440]. The furnace route holds 70–80% of EU capacity [1, p. 456] | **Selected** |
| Revolving hearth furnace, then dissolving | 1,100–1,200 °C, about 5 h [1, p. 444] | One plant identified in the EU [1, p. 456] | Comparison. Less fuel and NOₓ, but more sand left undissolved |
| Hydrothermal: sand in hot caustic soda | One step in an autoclave [1, p. 436] | 20–30% of EU capacity [1, p. 456] | Not selected. It gives a different grade: WR 2.0 and 48% solids |
| Submerged-burner reactor | Burners fire into the melt | Patent proposal [6]. Plant scale **OPEN** | Not selected |

**Named plants**

- **Germany:** Wurzen, Düsseldorf and Ludwigshafen make both solid glass and solution [1, Table 7.49, p. 436]. The list dates from 2001. Whether they still run is **OPEN**.
- **PQ, Chester, Pennsylvania (US):** one sodium silicate furnace, two boilers and a spray dryer, in operation in 2025 [7, pp. 1-1 and 1-2]. Tonnage **OPEN**.
- **Diatom US, South Carolina (US):** a 2023 construction permit for two gas-fired furnaces of 14.38 MMBtu/h each [8, p. 1]. Whether it was built is **OPEN**.
- **A plant in Georgia (US), not named:** 36,500 short tons of "sodium silicate" in 1995, running 8,760 h/a [9]. The audit does not state the basis. We take it as solid glass (**ASSUMED**).

**Reference capacity (ASSUMED): 33,112 t/a of glass, or about 95,000 t/a of solution**, over 8,760 h/a. This is the output of the Georgia plant, read as solid glass. It equals 91 t/d of glass, well inside the BREF's furnace range. If that output was solution, the same plant would make only 33,112 t/a of solution from about 11,500 t/a of glass.

## Boundary and process chain

| Position | Items |
| --- | --- |
| **Inside** | Sand and soda ash storage, batching, furnace, off-gas filter and heat recovery, glass cooling, dissolving, filtration, storage |
| **Purchased** | Dry quartz sand, soda ash, fuel, electricity, softened water, make-up steam, filter aid |
| **Outside** | Quarrying and soda ash production, transport, drying to powder, ratio adjustment with caustic soda, and all users of the solution |

| Step | What happens | Known values |
| --- | --- | --- |
| 1 Batching | Sand and soda ash are weighed and mixed | Sand of about 99.7% SiO₂ and 0.1–0.5 mm grain [1, p. 440]. One plant receives it with 5–6% moisture and corrects for that [1, p. 443] |
| 2 Melting | CO₂ is released and a silicate melt forms | 1,300–1,400 °C [1, p. 442] |
| 3 Off-gas | Heat goes to regenerators and a hot-water exchanger. Dust is filtered and returned to the furnace | About 500 °C after the regenerators [1, p. 445]; dust recycle [1, p. 442] |
| 4 Cooling | The melt sets on rollers or a conveyor and breaks into lumps | [1, p. 442] |
| 5 Dissolving | Lumps, softened water and steam in a pressure vessel | 6 bar and 160 °C [1, p. 445] |
| 6 Filtration | Filter aid is added and undissolved sand is pressed out | 0.3–0.4 kg of filter aid per tonne of solution [1, p. 447] |
| 7 Storage | Finished solution | – |

**Dissolving is a batch step between two continuous ones.** A 1941 patent puts the usual commercial cycle at 60 to 90 min, with 4 to 5 times more glass in the vessel than one batch dissolves [10, p. 2, col. 1, ll. 5–14]. Its own improvement is water preheated to 170 °C and no stirring, which cut the time to 5–7 min [10, p. 2, col. 1, ll. 45–58]. A 1957 patent dissolves thin, still warm glass ribbon continuously at atmospheric pressure [11, col. 1, ll. 55–63]. Neither patent proves present practice.

## Material balance

**Reaction.** For a molar ratio *n* of 3.41:

`Na2CO3 + n SiO2 → Na2O·n SiO2 + CO2`

Molar masses are 105.988, 60.084 and 44.010 g/mol for soda ash, silica and CO₂, and 61.979 g/mol for Na₂O [12].

### Furnace, per tonne of glass

Feeds, dust and solid waste are measured inputs and outputs of one plant [1, Table 7.55, p. 450]. The BREF took them from the older Glass Manufacturing BREF and does not name the plant.

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Sand, dry | 772.1 | **Solid glass** | **1,000.0** |
| Soda ash | 399.6 | CO₂ from the carbonate | 165.9 |
| | | Solid waste | 0.65 |
| | | Dust to air | 0.21 |
| **Total** | **1,171.7** | **Total** | **1,166.8** |

**Residual: 4.9 kg, or 0.42% of the feed.** We do not close it by adjustment.

- CO₂ = 399.6 × 44.010 / 105.988 = 165.9 kg.
- Na₂O = 399.6 × 61.979 / 105.988 = 233.7 kg.
- Sand and Na₂O together make 1,005.8 kg, for 1,000 kg of glass.
- Rounding, soda ash purity, moisture and alkali vapour could each explain part of the gap. The source gives none of them.

### Whole plant, per tonne of solution

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Sand, dry | 269.0 | **Sodium silicate solution** | **1,000.0** |
| Soda ash | 139.2 | CO₂ from the carbonate | 57.8 |
| Softened water | 552.0 | Furnace solid waste | 0.23 |
| Steam, condensed into the solution | 100.0 | Furnace dust to air | 0.07 |
| Filter aid | 0.35 | Filter cake, dry | 0.77 |
| **Total** | **1,060.6** | **Total** | **1,058.9** |

**Residual: 1.7 kg.** It is the furnace gap carried forward: 0.16% of all inputs, or 0.42% of the 408 kg of sand and soda ash. Judge it on the dry feed, because the water closes by construction.

How the lines were obtained:

1. **Dissolved silicate:** 34.8% of 1,000 kg is 348.0 kg.
2. **Undissolved sand:** 1.2 kg per tonne of glass, or 0.42 kg. This is the middle of the 0.8–1.6 kg given for the revolving hearth plant [1, p. 449], used here by analogy (**ASSUMED**). A tank furnace should leave less [1, p. 442].
3. **Glass needed:** 348.42 kg. All furnace lines are the table above times 0.34842.
4. **Steam:** 0.1 t per tonne of solution [1, p. 445]. We assume that it is injected directly and stays in the product (**ASSUMED**).
5. **Softened water:** 1,000 − 348 − 100 = 552 kg.
6. **Filter cake:** 0.35 kg of filter aid plus the undissolved sand. Solution lost with the wet cake is **OPEN**.

Fuel, combustion air and flue gas are left out of this table. They are treated under energy and emissions.

### Component check

| kg per tonne of solution | In | Out, known | Gap |
| --- | ---: | ---: | ---: |
| SiO₂, with sand at 99.7% (**ASSUMED** from the general value [1, p. 440]) | 268.21 | 267.57 | 0.64 |
| Na₂O, with pure soda ash (**ASSUMED**) | 81.42 | 80.85 | 0.57 |

The outputs are the solution and the undissolved sand. Both oxides are short by a similar small amount, before counting dust and furnace waste. The other 0.3% of the sand, 0.8 kg, ends in the product or the filter cake. That split is **OPEN**.

### Other water

The furnace record also lists 0.28 m³ of process water, 0.94 m³ of cooling water and 0.18 m³ of washing water per tonne of glass, with 0.28 m³ of waste water [1, Table 7.55, p. 450]. That is 0.10, 0.33, 0.06 and 0.10 m³ per tonne of solution. The BREF also says that a tank furnace plant discharges no waste water unless its glass elevator is water-cooled [1, p. 446]. The two statements may describe different plants. The water loop is **OPEN**.

## Energy

### Furnace fuel compared

| Source | GJ per tonne of glass | What it covers |
| --- | ---: | --- |
| BREF record, total | 6.05 | One plant with a heat recovery boiler [1, p. 450] |
| BREF record, net of 0.71 GJ recovered | **5.34** | The value used by the library's screening estimate |
| BREF benchmark for a continuous tank furnace | up to 5 | [1, p. 457] |
| BREF revolving hearth plant | 3.96 | *Calculated*: 120 m³ of gas at 33 MJ/m³ [1, p. 448] |
| Conventional furnaces, 1998 patent | 5.1–5.8 | 2,200–2,500 BTU/lb [6, col. 2, ll. 12–15] |
| Georgia plant, 1995 | 6.9 (**ASSUMED** basis) | *Calculated*, with the output taken as solid glass: 217,873 MMBtu over 36,500 short tons [9]. All gas used on site |
| Diatom design, 2023 | 4.0 | *Calculated*: 28.76 MMBtu/h over 9.92 short tons/h of feed [8, pp. 1 and 4], at 1.17 t of feed per tonne of glass |

- **The tank furnace figures agree at about 5 to 6 GJ/t.** The Georgia figure is higher because it is a whole site. If it is on the higher heating value, it falls to about 6.2 GJ/t (**ASSUMED** ratio 0.90).
- **Read the Diatom figure with care.** It compares burner rating with maximum feed rate, and it is a design value.
- **The Georgia output is taken as solid glass (ASSUMED).** The audit does not say so. The reading is plausible, because a 34.8% solution would mean about 20 GJ per tonne of glass, far above every other source. That supports the assumption but does not prove it. Capacity and electricity below depend on it.

### Reference case, per tonne of solution

| Item | Value | Basis |
| --- | ---: | --- |
| Fuel to the furnace | 2.109 GJ | 6,053 MJ × 0.34842. Treating the whole total as fuel is **ASSUMED** |
| Heat recovered from the off-gas | −0.247 GJ | 708 MJ × 0.34842, all used for dissolving (**ASSUMED**) |
| Dissolving steam | 0.280 GJ | 0.1 t of steam, about 280 MJ [1, p. 445] |
| Preheating the dissolving water | 0.139 GJ | 552 kg from 25 to 85 °C: 552 × (356.4 − 105.4) kJ/kg [12]. Start temperature **ASSUMED** |
| Heat still needed from a boiler | 0.172 GJ | 280 + 139 − 247 MJ |
| Boiler fuel | 0.191 GJ | 172 MJ / 0.90 boiler efficiency (**ASSUMED**) |
| **Total fuel** | **2.30 GJ** | Furnace fuel plus boiler fuel |
| Electricity (**ASSUMED**) | about 11 kWh | Output taken as solid glass: 1,068,875 kWh over 33,112 t of glass is 32.3 kWh/t [9], times 0.34842 |

**The recovered heat is counted once.** Steam and water preheating together need 419 MJ, and the record gives only 247 MJ. The BREF draws an off-gas exchanger for the water [1, p. 445], but no source shows that it delivers heat beyond the 708 MJ. We therefore make up the gap with boiler fuel. The choice matters:

| Case, per tonne of solution, natural gas | Boiler fuel, GJ | Total fuel, GJ | CO₂ with carbonate, kg |
| --- | ---: | ---: | ---: |
| A separate off-gas exchanger preheats all the water (unproven) | 0.04 | 2.15 | 178 |
| **Reference: 247 MJ shared by steam and preheating** | **0.19** | **2.30** | **187** |
| None of the recovered heat can be used | 0.47 | 2.57 | 202 |

**The electricity figure is a whole-site value from 1995, on an ASSUMED product basis.** If the audited tonnage was solution, the figure would be 32 kWh per tonne of solution instead of 11. The audit also does not say whether the plant dissolves its glass or how it filters its off-gas. For scale, the hydrothermal route uses 53 MJ, or 15 kWh, per tonne of its own solution [1, Table 7.56, p. 450]. A split between batching, fans, cooling and dissolving is **OPEN**.

### Does the dissolving steam add up?

Yes, if the water is preheated (*calculated* with steam enthalpies from [12]):

- 100 kg of saturated steam at 160 °C, cooling to water at 150 °C, gives 100 × (2,757 − 632) kJ/kg = 213 MJ.
- Heating 552 kg of water from 85 to 150 °C takes 552 × (632 − 356) kJ/kg = 152 MJ.
- Heating 348 kg of glass from 25 to 150 °C takes 44 MJ at 1.0 kJ/kg K (**ASSUMED**).
- The need is 196 MJ, so 17 MJ is left for losses. Heat of dissolution is ignored.

With water at 25 °C the need would be 334 MJ and the steam would fall short. The BREF scheme does preheat the water, to 80–90 °C with furnace off-gas [1, p. 445]. That is 139 MJ on top of the steam. It is included in the reference case above, and the off-gas exchanger belongs inside the boundary.

### CO₂ and the unknown fuel

| Per tonne of glass | kg CO₂ |
| --- | ---: |
| Record, reaction and fuel together [1, p. 450] | 540 |
| Carbonate, *calculated* | 166 |
| **Fuel, by difference** | **374** |
| Fuel if all 6,053 MJ were natural gas, at 56.1 kg/GJ [13] | 340 |
| Fuel if only 5,344 MJ were burned, as natural gas | 300 |

**Natural gas alone does not explain the record.** Its fuel CO₂ is 61.8 kg/GJ on the total energy and 70.0 kg/GJ on the net energy. Heavy fuel oil gives 77.4 kg/GJ [13]. A blend with 27% oil, or 65% on the net basis, would fit. The SO₂ in the record, 1.3 kg/t, points the same way, since the BREF calls SO₂ from gas firing very low [1, p. 446]. The real fuel is **OPEN**.

**Compared with the library's screening estimate.** It uses the same sand, soda ash and carbonate CO₂. It counts 5.34 GJ/t as natural gas, which gives 466 kg of direct CO₂ per tonne of glass against 540 kg in the record. The estimate states its gas assumption. It fits a gas-fired plant that can use the recovered heat, not the plant behind the record.

**Reference case with natural gas:** 57.8 kg from the carbonate and 2.30 GJ × 56.1 kg/GJ = 129 kg from fuel, **187 kg of CO₂ per tonne of solution**. Of the fuel part, 118 kg comes from the furnace and 11 kg from the boiler. The recorded plant emits 188 kg from its furnace alone, before any boiler.

## Emissions and wastes

| Outlet | Per tonne of glass, BREF record [1, p. 450] | Per tonne of solution | Other values, per tonne of glass |
| --- | ---: | ---: | --- |
| NOₓ, as NO₂ | 2.03 kg | 0.71 kg | 0.075–0.32 kg, revolving hearth [1, p. 449]. 3.0 kg limit at PQ, 6.0 lb per short ton [7, p. 2-1]. 0.39 kg, Diatom |
| SO₂ | 1.32 kg | 0.46 kg | Falls with gas firing; amount **OPEN** |
| Dust, after control | 0.21 kg | 0.07 kg | 0.045–0.085 kg, revolving hearth [1, p. 449]. 0.24 kg, Diatom |
| CO | 0.26 kg | 0.09 kg | – |
| HCl | 0.024 kg | 0.008 kg | From chloride in the soda ash [1, p. 454] |
| HF | 0.4 g | 0.14 g | From fluoride in the sand [1, p. 455] |
| Furnace solid waste | 0.65 kg | 0.23 kg | – |
| Dry filter cake | – | 0.77 kg | Tank furnace plants do not recycle it [1, p. 446] |

- **The Diatom values are estimates for a permit.** They rest on a 2023 stack test at a sister plant in Brazil [8, pp. 1 and 4]. We converted 0.66 lb of NOₓ and 0.40 lb of dust per short ton of feed (*calculated*), at 1.17 t of feed per tonne of glass.
- **The filter carries a real recycle.** The same permit expects 873.4 short tons of dust a year before a filter of 98% efficiency [8, p. 2]. That is about 12 kg per tonne of glass (*calculated* for 8,760 h/a). Its composition is **OPEN**. The permit's hourly dust figure on p. 2 does not match its annual figure. We use the annual one, which agrees with the 199.41 lb/h on p. 4.
- **BREF benchmarks for a continuous tank furnace:** 10–20 mg/m³ of dust, 100–200 mg/m³ of SO₂ and 400–600 mg/m³ of NOₓ [1, pp. 456–457]. They apply to dry gas at normal conditions with 8% oxygen [1, p. 446].

**Hazards: not assessed.** The design has to deal with hot melt, steam pressure in the dissolvers, a hot alkaline liquid, crystalline silica dust from the sand and alkaline dust from the filter. No exposure limit or safety study was read.

## Library links and overlap

| Entry | Relation |
| --- | --- |
| [Sodium silicate, #1158](https://github.com/ChemE-as-Code/process-library/issues/1158) | **Same product and route.** One folder should serve both issues |
| `sodium-silicate-solid-glass-furnace` in `lci/open/` | Screening estimate for the solid, on the same BREF table (sand 772.1 kg/t). Not a process, and it stops before dissolving |
| `quartz-sand-1` | Sand supply. 25,600 t/a is needed at the **ASSUMED** capacity (*calculated*), about 2.9 t/h of its 10 t/h. Its assumed sand holds 98.5% SiO₂ and 1% water, so its purity must be checked against the 99.7% used here |
| `soda-ash-1`, `soda-ash-trona-1` | Soda ash supply, 13,200 t/a at the **ASSUMED** capacity. `soda-ash-1` assumes 0.5% NaCl. The BREF gives 0.05–0.15% [1, p. 454], and chloride sets the HCl emission |
| `water-softening-1`, `utility-steam-ng-boiler` | Softened water and make-up steam |
| [Synthetic zeolites, #759](759-synthetic-zeolites.md) | Buys silicate solution, in a different grade |
| [Colloidal silica, #927](927-colloids.md) | Buys solid silicate and names #1158 as its missing feed |
| `sodium-percarbonate-1` | Uses a little silicate solution as stabiliser |
| Synthetic amorphous silica, [#1236](https://github.com/ChemE-as-Code/process-library/issues/1236) | Large user of the solution |
| [Glass manufacture, #1019](1019-glass-manufacture.md) | Similar furnace. That brief excludes water glass |

## Before building the process

1. **Agree that #1158 owns the folder**, and close #1046 as narrowed to it.
2. **Fix the fuel and the heat recovery.** Get one furnace record with its fuel named, or design the furnace from a heat balance for natural gas. Show how much off-gas heat reaches the steam and the water.
3. **Confirm capacity and electricity.** Replace the ASSUMED solid-glass basis of the Georgia audit with a plant that states its product, and split the electricity between furnace and dissolving.
4. **Settle the dissolving step:** water temperature, steam injected or not, cycle time, excess glass, and solution lost with the filter cake.
5. **Close the two oxides** with real assays of sand, soda ash and glass, and with the dust composition.
6. **Confirm the grade:** ratio, solids, iron and insolubles from a buyer's specification.
7. **Replace the 1990s data.** The BREF is from 2007, its furnace record is older, and the audit is from 1995.

**Next deliverable:** a block flow diagram with SiO₂, Na₂O, water and heat balances. Points 2 and 4 come first. No 3D work follows from this brief.

**Priority: keep P3 for #1046.** The route is proven at industrial scale. The case for building it belongs to #1158, where two briefs already wait for the product.

## Source register

Read on 29 December 2026. Only facts were taken, restated in our own words and units. No text, table or figure is copied.

| No. | Source | Read and used for | Reuse |
| --- | --- | --- | --- |
| 1 | European Commission, Joint Research Centre, *Reference Document on Best Available Techniques for the Manufacture of Large Volume Inorganic Chemicals – Solids and Others industry*, August 2007. [PDF](https://eippcb.jrc.ec.europa.eu/sites/default/files/2019-11/lvic-s_bref_0907.pdf), read in the Internet Archive copy | Section 7.8, pp. 435–458, in full. Grade, routes, plants, furnace record, steam, emissions, benchmarks | EU document, reuse with acknowledgement under Commission Decision 2011/833/EU |
| 2 | US EPA, *Sodium Salts of Polyphosphates Supply Chain – Full Profile*, EPA 817-F-22-048, December 2022. [PDF](https://epa.gov/system/files/documents/2023-03/Sodium%20Salts%20of%20Polyphosphate%20Supply%20Chain%20Profile.pdf) | Pp. 1–3. Number of US sites | US government work |
| 3 | [US 4,997,638](https://patents.google.com/patent/US4997638A/en), *Production of hexametaphosphates from other phosphates*, 1991 | Col. 3–4. Furnace rate | US patent text, generally free of copyright under USPTO terms. Facts only |
| 4 | [US 6,329,487](https://patents.google.com/patent/US6329487B1/en), *Silazane and/or polysilazane compounds and methods of making*, 2001 | Example 1, col. 19. Scale only | As source 3 |
| 5 | [US 3,970,533](https://patents.google.com/patent/US3970533A/en), *Process for conversion of elastomeric phosphazene*, Firestone, 1976 | Col. 2. Scale only | As source 3 |
| 6 | [US 5,785,940](https://patents.google.com/patent/US5785940A/en), *Silicate reactor with submerged burners*, 1998 | Col. 1–6. Energy of conventional furnaces | As source 3 |
| 7 | PQ LLC, *Alternative RACT and Compliance Proposal, Chester, PA*, July 2025, published by the Pennsylvania Department of Environmental Protection. [PDF](https://files.dep.state.pa.us/RegionalResources/SERO/SEROPortalFiles/Community%20Info/RACT_III/PQ%20Significant%20Modification%20Application,%20July%202025.pdf) | Sections 1–3. Units on site, NOₓ limit | Company filing, no open licence stated. Single facts only; no value enters the balance |
| 8 | South Carolina Department of Health and Environmental Control, *Statement of Basis, Diatom US Inc*, permit CP-50000109, 12 October 2023. [PDF](https://des.sc.gov/sites/des/files/media/document/BAQ_Diatom_StatementofBasis.pdf), read in the Internet Archive copy | In full. Burner rating, feed rate, dust, NOₓ | State document, no licence stated. Single facts for comparison; no value enters the balance |
| 9 | US Department of Energy industrial assessment database, [assessment GT0570](https://iac.university/assessment/GT0570), Georgia Institute of Technology, 1995 | Full record. Output (product basis not stated), hours, electricity, gas | Public database of a US government programme, no licence stated on the page. Facts only. The plant is not named |
| 10 | [US 2,251,515](https://patents.google.com/patent/US2251515A/en), *Manufacture of alkali metal silicate solutions*, Philadelphia Quartz Company, 1941 | Pp. 1–2. Dissolving pressure, time and excess glass | As source 3 |
| 11 | [US 2,783,129](https://patents.google.com/patent/US2783129A/en), *Process for the production of clear aqueous solution of alkali metal silicate*, W. R. Grace, 1957 | Col. 1–2. Continuous dissolving | As source 3 |
| 12 | Bell, C. et al., [`chemicals` 1.5.2](https://github.com/CalebBell/chemicals), `periodic_table` and `iapws.iapws95_properties` | Atomic masses, water and steam enthalpies | MIT licence |
| 13 | Commission Implementing Regulation (EU) 2018/2066, Annex VI, Table 1, read on [legislation.gov.uk](https://www.legislation.gov.uk/eur/2018/2066/annex/VI) | CO₂ factors of natural gas and residual fuel oil, on the net calorific value | EU law, reuse under Decision 2011/833/EU |

**Pointers only, no value used:**

- *Inorganic Polymers*, Ullmann's Encyclopedia ([doi:10.1002/14356007.a14_241.pub2](https://doi.org/10.1002/14356007.a14_241.pub2)). Not read.
- Fawer, Concannon and Rieber, *Life cycle inventories for the production of sodium silicates*, Int. J. LCA 4 (1999) 207–212 ([record](https://doc.rero.ch/record/321980)). It averages 12 European producers and is the obvious next source. The article was not read, because no open licence was found.
- The [market listing](https://wp.primaryinfo.com/industry/inorganic-polymers.htm) linked in the issue. Not read; it is a commercial directory.
