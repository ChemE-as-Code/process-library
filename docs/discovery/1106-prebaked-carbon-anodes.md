---
stage: design-brief/v1
issue: 1106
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
    document: 1106-prebaked-carbon-anodes.md
    issue: 1106
    author: claude
  sha256: 3429334a8f8e9d8e0fb2159c991d7832e2dde1cdd32b05dec3a1d884cb994ae5
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Product and grade sets a functional unit of 1 t of calcined coke; the mass balance adds
          the rate of one kiln, 225-300 short t/d. No design capacity is chosen.
      feeds:
        state: present
        evidence: 'Screening balance: 1,333.3 kg of wet green coke per tonne with 8% water and 11% volatiles,
          plus about 42 m³ of natural gas and 13.2 kWh.'
      product_grade_state:
        state: present
        evidence: 'Calcined petroleum coke, cooled, at the calciner silo, described by smelter averages:
          real density 2.07-2.08 g/cm³, 1.05-2.83% sulfur, 0.05-0.19% ash. A specification with limits
          is OPEN.'
      route:
        state: present
        evidence: 'Route table selects the rotary kiln over the rotary hearth and the shaft calciner,
          because it has a matched feed and product rate; the anode plant itself is left to #889.'
      boundary:
        state: present
        evidence: 'Boundary table: coke receipt, kiln, cooler, dust collection, afterburner, boiler and
          flue gas cleaning are in; delayed coking, paste, baking, rodding and smelting are out.'
      assumptions:
        state: present
        evidence: 'Four ASSUMED choices are listed: paired feed and product rates giving 0.75 yield, 11%
          volatiles, 8% water and no volatiles left in the product; 96% carbon in the product is a further
          one.'
      comparison:
        state: present
        evidence: 'The 0.75 yield on wet feed, 0.82 dry, is set against the 0.85 in the library''s prebaked-anode
          estimate, and coke demand against the 770.7 kg per tonne of anode of #889.'
      target:
        state: present
        evidence: 'Named next deliverable: a block flow diagram with a carbon, sulfur and ash balance
          for one plant, after open points 1 to 3 are settled.'
    consistency:
      confirmed: true
      evidence: 'Recomputed the base balance and its 80.0 kg residual, all sensitivity rows (residuals
        157.1, 12.5, 186.7, 26.7 kg and CO2 of 783, 245, 845, 322 kg), the carbon balance with its 40.5
        kg residual, the 9.7 kg/t of SO2 and its range, the fuel conversions and the links to #889, aluminium-1
        and titanium-dioxide-1. All agree within rounding. The items describe one product, route and boundary;
        the residual is stated openly as unexplained.'
    sources:
      confirmed: false
      evidence: 'Confirmed: [2] calciner temperature, water cooling, utility table, emission values, the
        four stacks and the EU dust and SO2 requirements; [3] four rotary kilns, markets and 2,200-2,700
        °F; [5] 1,600 t/d, gas flow, SO2 range and 2.6% sulfur; [6] the coke assay. Mismatch: [8] no longer
        holds the cited method. In the current text paragraph (g) is reserved and Equation Y-13 is absent.
        Not read: [1], which carries the yield, and [9], fuel gas (HTTP 429); [4], coke properties, and
        [7], shaft scale (robots.txt excludes them). The Edwards article the brief lists as blocked is
        readable and carries no claim here.'
    open:
    - 'The brief makes its own points 1 to 5 a condition of a first entry: one plant''s green coke, product
      and dust rates on a stated moisture basis, coke burn-off, feed and product assays, an anode-grade
      specification and the steam credit. Needed: one plant record covering points 1 to 3, and a decision
      on the last two.'
    - 'The brief cites 40 CFR 98.253(g), Equation Y-13, for its CO2 method; the current section shows
      paragraph (g) as reserved and has no such equation. Needed: the rule now in force for coke calciners,
      or the dated edition that was used.'
    - 'Sources still to be read: [1] carries the 0.75 yield and the volatiles range on which the balance
      rests, [9] the natural gas use (both HTTP 429, host rate limit); [4] the product properties and
      [7] the shaft calciner scale (robots.txt excludes both). Needed: a reading of each cited passage.'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Kiln air rate, gas flow, devolatilisation kinetics and heat transfer.
    - Measured SO2, NOx, dust and metal emissions per tonne, and sorbent use.
    - 'The #889 brief already quotes a study with 1,033.2 kg of green coke for 728.8 kg of product, a
      yield of 0.71 wet; the sensitivity range covers it, and it is a second yield to weigh.'
---
# Prebaked carbon anodes: calcined petroleum coke

**Unreviewed discovery brief for [#1106](https://github.com/ChemE-as-Code/process-library/issues/1106) under trackers [#174](https://github.com/ChemE-as-Code/process-library/issues/174) and #306.** Library priority P3. No process ID, tier or maturity is assigned.

Numbers in brackets point to the [source register](#source-register). **ASSUMED** marks a value chosen here, **OPEN** a value without a usable source, and *calculated* our own arithmetic.

**Selected product:** calcined petroleum coke. The other half of the issue, the anode plant, already has a brief: [prebaked carbon anodes (#889)](889-prebaked-carbon-anode.md). It buys coke calcined and leaves the calciner to this issue.

Main findings:

1. **The route is industrial.** EPA describes a four-kiln plant in Texas that makes coke for aluminium anodes [3]. The European reference document lists calciners at four stacks [2].
2. **The mass balance does not close.** For 1,000 kg of product, 80.0 kg of the green coke (6.0%) is neither water, volatiles nor product. It must hold the dust, the coke burnt in the kiln and any error in the assumed moisture.
3. **Direct CO₂ is therefore uncertain:** 496 kg/t in the base case, with 245 to 845 kg/t in the **ASSUMED** scenarios (*calculated*).
4. **Volatiles carry much of the heat,** and the off-gas raises about 2.2 t of steam per tonne.
5. **The library's anode estimate needs a check.** It assumes a calcining yield of 0.85. The patent used here gives 0.75 on coke as fed, or 0.82 on dry coke if the feed held 8% water, **ASSUMED**.

## Product and grade

**Functional unit:** 1 t of calcined petroleum coke (CPC), cooled, at the calciner silo.

| Property | Three cokes used at one smelter [4, Table 2] | Note |
| --- | --- | --- |
| Real density | 2.07–2.08 g/cm³ | |
| Sulfur | 1.05–2.83% | EPA papers give about 2.6% for coke planned for smelters in 1977 [5, PDF p. 9] |
| Ash | 0.05–0.19% | |
| Vanadium | 50–240 ppm | |
| Nickel | 80–220 ppm | |
| Volatile matter | 0.40–0.44% | |
| CO₂ reactivity | 2.7–12.2% | Test method not stated in the table |
| Air reactivity | 0.07–0.29 %/min | Test method not stated in the table |

These are averages of cokes in use at Emirates Aluminium, not purchase limits. A specification with limits is **OPEN**.

## Boundary

| Step | In or out | Reason |
| --- | --- | --- |
| Green coke receipt, crushing, feeding | In | |
| Kiln, rotary cooler, dust collection | In | |
| Afterburner, waste-heat boiler, flue gas cleaning | In | Most volatiles burn here, and the steam is a co-product |
| Delayed coking | **Out** | `delayed-coking-1` |
| Anode paste (coke, butts and pitch), forming, baking | **Out** | [#889 brief](889-prebaked-carbon-anode.md) |
| Rodding | **Out** | At the smelter |
| Smelting | **Out** | `aluminium-1` |

Because the anode plant is outside, this brief has no pitch, butts, packing coke, PAH-from-pitch or fluoride stream. The #889 brief gives those numbers per tonne of anode.

## Route and demonstrated scale

| Route | Evidence | Decision |
| --- | --- | --- |
| **Rotary kiln** | Oxbow, Jefferson County, Texas: four kilns, selling to anode makers and the titanium dioxide industry [3, PDF p. 6]. Three of the four European stacks in the BREF sample [2, Table 4.34, p. 326] | **Selected.** It has a matched feed and product rate [1] |
| Rotary hearth | One of those four stacks [2]. Two units, 1,600 short t/d of coke in total, were planned at Cherry Point in 1977 [5, PDF p. 8–9] | Variant |
| Shaft (pot) calciner | One of the three smelter cokes came from one [4, Table 2]. A 2026 model uses 95 kg/h per pot [7, Table 4] | Variant. No plant balance found |

The Oxbow description dates from an EPA order of June 2022; its present status was not checked. World output of CPC is **OPEN**.

## Process steps

1. **Feed** wet green coke to the upper end of a sloped, turning kiln.
2. **Dry and devolatilise** it against the hot gas. Air blown in through the shell burns part of the volatiles.
3. **Calcine.** Oxbow runs at 1,204–1,482 °C (2,200–2,700 °F) [3, PDF p. 6]; the BREF gives up to 1,380 °C [2, p. 60].
4. **Cool** the coke in a rotary cooler with a direct water spray [2, p. 60].
5. **Burn out the off-gas,** which carries unburnt volatiles and coke fines.
6. **Recover heat** in a boiler, then remove dust and, where required, SO₂.

## Screening mass balance

**Basis:** 1,000 kg of product. A US patent describes one kiln that takes 300 to 400 short t/d of green coke with about 10–12% volatiles and makes around 225 to 300 short t/d of product with less than 1% volatiles [1, column 10].

Four choices are ours:

- **ASSUMED:** the low feed rate goes with the low product rate, and the high with the high. Both pairs then give a yield of 0.75.
- **ASSUMED:** volatiles are 11%, the middle of the range, on coke as fed.
- **ASSUMED:** the feed holds 8% water. The patent does not state moisture.
- **ASSUMED:** volatiles left in the product are ignored.

| Stream | Calculation | kg |
| --- | --- | ---: |
| **Green coke in** | 1,000 / 0.75 | **1,333.3** |
| Water | 1,333.3 × 8% | 106.7 |
| Volatiles | 1,333.3 × 11% | 146.7 |
| Product | Basis | 1,000.0 |
| **Accounted for** | | **1,253.3** |
| **Residual (in minus out)** | 1,333.3 − 1,253.3 | **+80.0** |

The residual is 6.0% of the feed. The patent gives no dust rate and no coke burn-off, so both sit in this number. Air, cooling water and flue gas are left out.

### Sensitivity

**Every row except the base yield is an ASSUMED scenario, not a plant result.** Each row changes one input and keeps the rest of the base feed, including its composition. A real kiln would not behave this way: a different yield normally comes with a different coke, moisture or air rate.

| Scenario | Yield, as fed | Yield, dry | Residual, kg/t | Direct CO₂, kg/t |
| --- | ---: | ---: | ---: | ---: |
| **Base:** yield from [1], other inputs as above | **0.750** | **0.815** | **+80.0** | **496** |
| **ASSUMED** lower yield, base feed unchanged | 0.700 | 0.761 | +157.1 | 783 |
| **ASSUMED** higher yield, base feed unchanged | 0.800 | 0.870 | +12.5 | 245 |
| **ASSUMED** dry feed, 0% water | 0.750 | 0.750 | +186.7 | 845 |
| **ASSUMED** wetter feed, 12% water | 0.750 | 0.852 | +26.7 | 322 |

Volatiles of 10% or 12%, the ends of the patent's range, give residuals of +93.3 and +66.7 kg/t.

## Carbon balance

The patent gives no assay, so one is borrowed. It is a petroleum coke with 89.3% C, 3.82% H, 2.27% N, 2.76% S, 1.69% O and 0.18% ash, dry, and 10.0% volatiles [6, Table 1]. The product is taken at 96% C, **ASSUMED**; sulfur, ash, nitrogen and residual volatiles make up the rest.

| Carbon | Calculation | kg C |
| --- | --- | ---: |
| **In, green coke** | 1,226.7 kg dry × 89.3% | **1,095.4** |
| Product | 1,000 × 96% | 960.0 |
| Volatiles, at most | 146.7 − 46.9 H − 4.8 S | 95.0 |
| **Out, accounted for** | | **1,055.0** |
| **Residual (in minus out)** | | **+40.5** |

- **The residual is 3.7% of the carbon in.** It is the mass gap seen again, not independent proof of it.
- **The volatile carbon is an upper limit.** All hydrogen is assumed to leave with the volatiles. Nitrogen and oxygen in them are ignored; counting them would widen the gap.
- **Some scenarios overshoot.** The carbon residual turns negative at a yield of 0.800 (−21.8 kg) and at 12% water (−9.2 kg). With this assay those two cases are not consistent.
- **Direct CO₂** follows the US reporting rule: carbon in, minus carbon in product and collected dust, all burnt [8, Equation Y-13]. Dust is unknown, so none is subtracted: (1,095.4 − 960.0) × 44.009 / 12.011 = **496 kg/t**. About 148 kg of it is the residual. Each 10 kg of dust collected would remove about 35 kg.
- **One point of carbon in the product** moves the result by 37 kg/t.
- All of this carbon is fossil.

## Energy

| Quantity per t of product | Value | Source |
| --- | ---: | --- |
| Natural gas | 42 m³, about 1.6 GJ gross | *Calculated* from 1,350 cubic feet per short ton of coke in a kiln with air blown through the shell [9, column 5]. The same kiln without it burnt 2,500, or 3.0 GJ/t. Heating value 1,020 Btu per cubic foot **ASSUMED**; the patent does not say whether the ton is feed or product, read here as product, **ASSUMED** |
| Refinery fuel gas | 0.03 kg | [2, Table 3.46, p. 173]. Far below the gas figure above; the two are not reconciled |
| Electricity | 13.2 kWh | [2, Table 3.46]. Whether it covers fans and gas cleaning is not stated |
| Steam raised | About 2.2 t at 115 bar gauge | [2, Table 3.46]; the table prints t/h, read here as t/t, **ASSUMED** |

The fuel gas is not in the direct CO₂ above. How much a modern kiln buys is **OPEN**. The steam figure rests on one source.

Steam is a real co-product. Its credit or allocation must follow the [system model](../system-model.md) and is not chosen here.

## Emissions

| Emission | Per t of product | Status |
| --- | --- | --- |
| CO₂ from the coke | 496 kg; 245–845 kg in the scenarios | *Calculated* above |
| SO₂ before cleaning | 9.7 kg; 8.5–10.8 kg | *Calculated* below from 1977 design data [5]. No measured value |
| SO₂ after cleaning | **OPEN** | The EU requires scrubbing options to be considered [2, BAT 31, p. 608]; no plant result was read |
| NOₓ | 450–875 mg/Nm³ without abatement | [2, Table 4.33, p. 325]. Mass per tonne **OPEN** |
| Dust | EU limit range 10–50 mg/Nm³, up to 150 where a precipitator cannot be used | [2, Table 5.8, p. 608] |
| CO, hydrocarbons | 100 and 20 mg/Nm³ attainable | [2, Table 4.33] |
| PAH, metals in dust | **OPEN** per tonne | |

**SO₂ arithmetic.** The Cherry Point plan had 100,000 standard cubic feet per minute of wet gas, 1,125–1,425 ppm SO₂ (dry, 7% O₂) and 1,600 short t/d of coke [5, PDF p. 8–9]. At 379.5 cubic feet per lb-mol, that is 379,447 lb-mol/d of gas. At the middle, 1,275 ppm, it carries 30,991 lb/d of SO₂, or 19.4 lb per short ton: 9.7 kg/t. We treat the flow as if it were dry and at 7% O₂, **ASSUMED**; the water in it would lower the result. This was a rotary hearth, not a kiln.

The BREF gives a flue gas flow of 1.8–3 Nm³ per tonne of wet feed [2, p. 326]. That is about a thousand times too small for a combustion process and is probably a unit slip, so no concentration is converted to kg/t here.

**Sulfur mostly stays in the coke.** The SO₂ above carries 4.8 kg of sulfur per tonne. The borrowed assay brings in 33.9 kg, which leaves 29.0 kg, or about 2.9% in the product (*calculated*). That is close to the sourest smelter coke in [4], at 2.83%. The inputs come from different plants, so this is a plausibility check only.

## Overlap with the library

| Entry | Relation |
| --- | --- |
| `delayed-coking-1` | Upstream. Makes fuel-grade green coke; its fitness for anodes is **OPEN** |
| [#889 brief](889-prebaked-carbon-anode.md) | **Main user.** Needs 770.7 kg of CPC per t of anode (755.7 in the recipe, 15 as packing coke), hence 1,028 kg of green coke at the base yield (*calculated*) |
| `aluminium-1` | User through the anode. 430 kg of net anode is 537.5 kg gross, so 414 kg of CPC per t of metal (*calculated*) |
| `titanium-dioxide-1` | **Direct user.** Takes 0.316 kg of fixed carbon as CPC per kg of TiO₂, with no producer in the library |
| `prebaked-anode-from-coke-and-pitch` | Open estimate with calcining at a yield of 0.85. On which moisture basis is not stated. Review it once a plant yield is known; nothing is changed here |

**Proposed split:** one calciner entry from this issue and one anode plant entry from #889. A combined entry would hide the titanium dioxide outlet.

## Hazards

A hazard review is **not assessed**. Points for it: unburnt volatiles in the kiln, ducts and afterburner; CO in the off-gas; hot coke igniting in air at the cooler; coke dust, explosibility **OPEN**; high-pressure steam.

## Open points

**These block a Tier 1 entry**

1. What are the green coke, product and dust rates of one plant over one period, on a stated moisture basis? The yield used here is from 1957.
2. How much coke burns in the kiln? The scenarios put CO₂ anywhere from 245 to 845 kg/t.
3. What are the carbon, hydrogen, sulfur and ash contents of the feed and product of that plant?
4. What is an open specification with limits for anode-grade CPC?
5. How is the steam credited?

**These also block a Tier 2 entry**

6. What are the air rate, flue gas flow and gas composition at the kiln exit?
7. What are the devolatilisation kinetics and the kiln heat transfer for the chosen coke?
8. What are the purchased fuel, cooling water, sorbent use and spent sorbent?
9. What are the measured SO₂, NOₓ, dust, PAH and metal emissions in kg/t?

**Read first:** Edwards, [The history and future challenges of calcined petroleum coke production and use in aluminum smelting](https://doi.org/10.1007/s11837-014-1248-9), JOM (2014), listed as CC BY. The publisher's page blocked automated access, so nothing here comes from it.

**Next deliverable:** a block flow diagram with a carbon, sulfur and ash balance for one plant. Settle points 1 to 3 first.

## Source register

Opened on 30 December 2026. **Every source below is in the public domain or under an open licence.** Facts are restated in our own words; no text, table or figure is copied. The Ullmann articles and databases named in the issue were not opened, and no value comes from them.

| No. | Source | Used for | Terms |
| --- | --- | --- | --- |
| 1 | [US 2,813,822, Collier, Apparatus and method for calcining petroleum coke (19 November 1957)](https://patents.google.com/patent/US2813822A/en), column 10 | Feed, volatiles, product rate | Public domain in the US; see the note below |
| 2 | [Barthe et al., BREF for the Refining of Mineral Oil and Gas, EUR 27140 EN (2015)](https://doi.org/10.2791/010758), read in the [Spanish PRTR copy](https://en.prtr-es.miteco.gob.es/Data/images/REF_BREF_2015.pdf); printed page numbers | Steps, utilities, emissions, EU limits | Free re-use with acknowledgement under Commission Decision 2011/833/EU; third-party parts keep their own rights |
| 3 | [US EPA, order responding to the petition on the Oxbow Calcining LLC operating permit (June 2022)](https://www.epa.gov/system/files/documents/2022-07/Oxbow%20Order%206-14-22.pdf) | Plant description, temperature | US government work, public domain (17 USC 105) |
| 4 | [Khaji and Al Qassemi, Metals 6, 128 (2016)](https://doi.org/10.3390/met6060128) | Coke properties | Open access, CC BY 4.0 |
| 5 | [US EPA, applicability memoranda on the ARCO Cherry Point calciner (1977)](https://19january2017snapshot.epa.gov/sites/production/files/2015-07/documents/arcopetr.pdf) | Planned size, product sulfur, SO₂ | US government work, public domain (17 USC 105) |
| 6 | [Syngas Conversion Performance of Petroleum Coke Slurry, IntechOpen (2026)](https://doi.org/10.5772/intechopen.1016876), Table 1 | Green coke assay | Open access, CC BY 4.0 |
| 7 | [Materials 19, 4569 (2026)](https://doi.org/10.3390/ma19214569) | Shaft calciner scale | Open access, CC BY |
| 8 | [40 CFR 98.253(g)](https://www.law.cornell.edu/cfr/text/40/98.253) | CO₂ calculation method | US federal regulation, public domain (17 USC 105) |
| 9 | [US 4,053,365, Welter, Rotary calciner (11 October 1977)](https://patents.google.com/patent/US4053365A/en) | Fuel gas | Public domain in the US; see the note below |

**Patents [1] and [9].** Both were first published in the United States before 1978. Both name an inventor and an assignee in the United States, have no foreign family listed and carry no copyright notice in the text read. The US Copyright Office states that notice was required for works first published before March 1989, and that a work published without it generally lost protection ([Circular 3](https://www.copyright.gov/circs/circ03.pdf), p. 1). Later restoration covers works first published abroad ([17 USC 104A](https://www.law.cornell.edu/uscode/text/17/104A)), which these were not. This is our reading of the rule, not a legal opinion.

The atomic weights used are 44.009 for CO₂ and 12.011 for carbon.
