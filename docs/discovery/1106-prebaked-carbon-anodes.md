# Prebaked carbon anodes: calcined petroleum coke

**Unreviewed discovery brief for [#1106](https://github.com/ChemE-as-Code/process-library/issues/1106) under trackers [#174](https://github.com/ChemE-as-Code/process-library/issues/174) and #306.** Library priority P3. No process ID, tier or maturity is assigned.

Numbers in brackets point to the [source register](#source-register). **ASSUMED** marks a value chosen here, **OPEN** a value without a usable source, and *calculated* our own arithmetic.

**Selected product:** calcined petroleum coke. The other half of the issue, the anode plant, already has a brief: [prebaked carbon anodes (#889)](889-prebaked-carbon-anode.md). It buys coke calcined and leaves the calciner to this issue.

Main findings:

1. **The route is industrial.** Rotary kilns in California and calciners at four European stacks are documented in public files [2, 3, 4].
2. **The mass balance does not close.** For 1,000 kg of product, 143.9 kg of the green coke (9.8%) is neither water, volatiles, product nor dust. Coke burnt in the kiln is the likely cause, but no source confirms it.
3. **Direct CO₂ is therefore uncertain:** 904 kg/t in the base case, with 476 to 1,025 kg/t across the yields tested (*calculated*).
4. **Little or no purchased fuel is needed.** The volatiles heat the kiln, and the off-gas raises about 2.2 t of steam per tonne.
5. **The library's anode estimate looks optimistic.** It assumes a calcining yield of 0.85; the data here give 0.74–0.82 on dry coke.

## Product and grade

**Functional unit:** 1 t of calcined petroleum coke (CPC), cooled, at the calciner silo.

| Property | Value | Status |
| --- | --- | --- |
| Real density | 2.0–2.1 g/cm³; at least 2.04 preferred | [1] |
| Sulfur | About 2.6% in the coke planned for the Cherry Point calciner, intended for aluminium smelters | [5, PDF p. 9]. One 1977 project, not a specification |
| Ash | Below 0.35%, with 98.5–99% carbon and about 1% sulfur | Target of a high-temperature, desulfurising process [6, PDF p. 14]. Ordinary anode coke will hold more sulfur |
| Vanadium, nickel | **OPEN** for the coke | The [#889 brief](889-prebaked-carbon-anode.md) quotes a 150 ppm vanadium limit for the anode |
| Air and CO₂ reactivity, sizing, bulk density | **OPEN** | No open specification was read |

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
| **Rotary kiln** | The Carbon Plant in Rodeo, California: kilns started in 1960 and 1968 [3, p. 5]. Three of the four European stacks in the BREF sample [2, Table 4.34, p. 326] | **Selected.** It has a matched feed and product rate [1] |
| Rotary hearth | One of those four stacks [2]. Two units, 1,600 short t/d of coke in total, were planned at Cherry Point in 1977 [5, PDF p. 8–9] | Variant |
| Shaft (pot) calciner | Modelled in a 2026 paper at 95 kg/h per pot [7, Table 4] | Variant. No plant balance found |
| Fluidised bed, electrically heated | Development project [6] | Not selected |

The Carbon Plant sold most of its coke to a titanium dioxide maker, not to smelters [3, p. 5]. It proves the kiln, not the anode grade. Whether it still runs was not checked. World CPC output is **OPEN**.

## Process steps

1. **Feed** wet green coke to the upper end of a sloped, turning kiln.
2. **Dry and devolatilise** it against the hot gas. Air blown in through the shell burns part of the volatiles.
3. **Calcine.** The preferred peak coke temperature is about 1,315 °C (2,400 °F) [1]; the BREF gives up to 1,380 °C [2, p. 60].
4. **Cool** the coke in a rotary cooler with a direct water spray [2, p. 60].
5. **Burn out the off-gas,** which carries unburnt volatiles and coke fines.
6. **Recover heat** in a boiler, then remove dust and, where required, SO₂.

## Screening mass balance

**Basis:** 1,000 kg of product. A US patent gives one matched example: 28 short t/h of green coke with 12.34% volatiles and 8% moisture gives about 19 short t/h of product [1]. Dust loss is about 3% of the product, from tests with the same method at 22–24 short t/h [1]. We take both percentages on wet feed, **ASSUMED**.

| Stream | Calculation | kg |
| --- | --- | ---: |
| **Green coke in** | 1,000 × 28 / 19 | **1,473.7** |
| Water | 1,473.7 × 8% | 117.9 |
| Volatiles | 1,473.7 × 12.34% | 181.9 |
| Product | Basis | 1,000.0 |
| Dust | 1,000 × 3% | 30.0 |
| **Accounted for** | | **1,329.7** |
| **Residual (in minus out)** | 1,473.7 − 1,329.7 | **+143.9** |

The displayed terms are rounded; the residual comes from unrounded values. Air, cooling water and flue gas are left out.

The residual is 9.8% of the feed. Kiln coke burnt by the air would explain it, yet the patent says its method keeps that loss small. The word "about" matters just as much, because the residual reacts strongly to the product rate:

| Product at 28 short t/h of feed | Yield, wet | Yield, dry | Residual, kg/t |
| ---: | ---: | ---: | ---: |
| 18.5 short t/h | 0.661 | 0.718 | +175.7 |
| **19 short t/h (base)** | **0.679** | **0.738** | **+143.9** |
| 21 short t/h, the top of the range in [1] | 0.750 | 0.815 | +32.1 |

The study quoted in the #889 brief gives 0.71 on wet coke and 0.78 on dry coke, inside this range.

## Carbon balance

The patent gives no carbon assay, so one is borrowed: a sponge coke with 90.37% C, 3.73% H, 3.20% S and 1.06% ash, dry [6, Table 1, PDF p. 14]. Product and dust are taken at 95% C, **ASSUMED**: the rest is ash and sulfur, which stay mostly in the coke.

| Carbon | Calculation | kg C |
| --- | --- | ---: |
| **In, green coke** | 1,355.8 kg dry × 90.37% | **1,225.2** |
| Product | 1,000 × 95% | 950.0 |
| Dust | 30 × 95% | 28.5 |
| Volatiles, at most | 181.9 − 50.6 H − 4.7 S | 126.6 |
| **Out, accounted for** | | **1,105.1** |
| **Residual (in minus out)** | | **+120.2** |

- **The residual is 9.8% of the carbon.** It is the mass gap seen again, not a second proof of it.
- **The volatile carbon is an upper limit.** All hydrogen is assumed to leave with the volatiles. Nitrogen and oxygen in them are ignored; counting them would widen the gap.
- **Direct CO₂** follows the US reporting rule: carbon in, minus carbon in product and dust, all burnt [8, Equation Y-13]. That is (1,225.2 − 978.5) × 44.009 / 12.011 = **904 kg/t**. About 440 kg of it is the unexplained residual.
- **Range:** the same sum gives 476 kg/t at 21 short t/h of product and 1,025 kg/t at 18.5. One point of carbon in the product moves the result by 38 kg/t.
- All of this carbon is fossil. Dust is counted as collected, not burnt.

## Energy

| Quantity per t of product | Value | Source |
| --- | ---: | --- |
| Purchased kiln fuel | Usually none in steady operation | [1], at 25 short t/h and up to 12% volatiles. Start-up fuel **OPEN** |
| Refinery fuel gas | 0.03 kg | [2, Table 3.46, p. 173] |
| Electricity | 13.2 kWh | [2, Table 3.46]. Whether it covers fans and gas cleaning is not stated |
| Steam raised | About 2.2 t at 115 bar gauge | [2, Table 3.46]; the table prints t/h, read here as t/t, **ASSUMED** |

**The steam figure has a second witness.** The Carbon Plant boilers are designed for 117,865 lb/h of steam each [4, p. 9]. The district's SO₂ limit implies a kiln capacity of 719 / 18.21 = 39.5 short t/h of green coke [3, p. 12]. That is 1.49 t of steam per t of green coke, or 2.20 t per t of product at the base yield (*calculated*, one boiler per kiln **ASSUMED**). The permit also states a duty of 23.4 MMBtu/h, which is far too small for that steam flow, so it is not used.

Steam is a real co-product. Its credit or allocation must follow the [system model](../system-model.md) and is not chosen here.

## Emissions

| Emission | Per t of product | Status |
| --- | --- | --- |
| CO₂ | 904 kg; 476 kg at the best yield | *Calculated* above |
| SO₂ before cleaning | 9.4 kg | *Calculated*: source tests at the Carbon Plant averaged 12.81 lb per short ton of green coke [3, p. 12], or 6.41 kg/t, times 1.4737 |
| SO₂ after cleaning | 5.5 kg at 42% removal; 1.9 kg at 80% | *Calculated*. 42% was measured with dry sorbent, 80% was the proposed target [3, p. 12–14] |
| NOₓ | 450–875 mg/Nm³ without abatement | [2, Table 4.33, p. 325]. Mass per tonne **OPEN** |
| Dust | EU limit range 10–50 mg/Nm³, up to 150 where a precipitator cannot be used | [2, Table 5.8, p. 608] |
| CO, hydrocarbons | 100 and 20 mg/Nm³ attainable | [2, Table 4.33] |
| PAH, metals in dust | **OPEN** per tonne | |

The BREF gives a flue gas flow of 1.8–3 Nm³ per tonne of wet feed [2, p. 326]. That is about a thousand times too small for a combustion process and is probably a unit slip, so no concentration is converted to kg/t here.

**Sulfur mostly stays in the coke.** The SO₂ above carries 4.7 kg of sulfur per tonne. The borrowed assay would bring in 43.4 kg, which leaves about 3.8% sulfur in product and dust. So that coke is too sour for a 2% sulfur anode. A real entry needs assay, yield and SO₂ from one plant.

## Overlap with the library

| Entry | Relation |
| --- | --- |
| `delayed-coking-1` | Upstream. Makes fuel-grade green coke; its fitness for anodes is **OPEN** |
| [#889 brief](889-prebaked-carbon-anode.md) | **Main user.** Needs 770.7 kg of CPC per t of anode (755.7 in the recipe, 15 as packing coke), hence 1,136 kg of green coke at the base yield (*calculated*) |
| `aluminium-1` | User through the anode. 430 kg of net anode is 537.5 kg gross, so 414 kg of CPC per t of metal (*calculated*) |
| `titanium-dioxide-1` | **Direct user.** Takes 0.316 kg of fixed carbon as CPC per kg of TiO₂, with no producer in the library |
| `prebaked-anode-from-coke-and-pitch` | Open estimate with calcining at a yield of 0.85. Review it once a plant yield is known; nothing is changed here |

**Proposed split:** one calciner entry from this issue and one anode plant entry from #889. A combined entry would hide the titanium dioxide outlet.

## Hazards

A hazard review is **not assessed**. Points for it: unburnt volatiles in the kiln, ducts and afterburner; CO in the off-gas; hot coke igniting in air at the cooler; coke dust, explosibility **OPEN**; high-pressure steam.

## Open points

**These block a Tier 1 entry**

1. What are the green coke, product and dust rates of one plant over one period, on a stated moisture basis?
2. How much coke burns in the kiln? This decides whether CO₂ is near 480 or 900 kg/t.
3. What are the carbon, hydrogen, sulfur and ash contents of the feed and product of that plant?
4. What is an open specification for anode-grade CPC, including reactivity and vanadium?
5. How is the steam credited?

**These also block a Tier 2 entry**

6. What are the air rate, flue gas flow and gas composition at the kiln exit?
7. What are the devolatilisation kinetics and the kiln heat transfer for the chosen coke?
8. What are the start-up fuel, cooling water, sorbent use and spent sorbent?
9. What are the measured NOₓ, dust, PAH and metal emissions in kg/t?

**Read first:** Edwards, [The history and future challenges of calcined petroleum coke production and use in aluminum smelting](https://doi.org/10.1007/s11837-014-1248-9), JOM (2014), listed as CC BY. The publisher's page blocked automated access, so nothing here comes from it.

**Next deliverable:** a block flow diagram with a carbon, sulfur and ash balance for one plant. Settle points 1 to 3 first.

## Source register

Opened on 30 December 2026. Facts are restated in our own words; no text, table or figure is copied. The Ullmann articles and databases named in the issue were not opened, and no value comes from them.

| No. | Source | Used for | Access and terms |
| --- | --- | --- | --- |
| 1 | [US 3,966,560 A, Method of calcining coke in a rotary kiln (1976)](https://patents.google.com/patent/US3966560A/en), description | Feed, volatiles, yield, dust, density, temperature | Published US patent, free to read; facts only |
| 2 | [Barthe et al., BREF for the Refining of Mineral Oil and Gas, EUR 27140 EN (2015)](https://doi.org/10.2791/010758), read in the [Spanish PRTR copy](https://en.prtr-es.miteco.gob.es/Data/images/REF_BREF_2015.pdf); printed page numbers | Steps, utilities, emissions, EU limits | Free re-use with acknowledgement; third-party parts keep their own rights |
| 3 | [Bay Area Air Quality Management District, staff report on Regulation 9, Rule 14 (October 2015)](https://www.baaqmd.gov/~/media/files/planning-and-research/public-hearings/2015/102215/staffreport2-pdf.pdf) | Plant history, SO₂ factor and control | Public agency record, no open licence found; facts only |
| 4 | [Same district, statement of basis for the permit of facility A0022 (2017)](https://www.baaqmd.gov/~/media/files/engineering/title-v-permits/a0022/a0022_10_2017_renewal_proposed_sob_04-pdf.pdf) | Boiler design steam flow | Public permit file, no open licence found; facts only |
| 5 | [US EPA, applicability memoranda on the ARCO Cherry Point calciner (1977)](https://19january2017snapshot.epa.gov/sites/production/files/2015-07/documents/arcopetr.pdf) | Planned size, product sulfur | US government work, public domain |
| 6 | [Chudnovsky and Kozlov, Gas Technology Institute, final report to the US DOE (2013)](https://doi.org/10.2172/1123883) | Green coke assay, product target | Free on OSTI, no open licence found; facts only |
| 7 | [Materials 19, 4569 (2026)](https://doi.org/10.3390/ma19214569) | Shaft calciner scale | Open access, CC BY |
| 8 | [40 CFR 98.253(g)](https://www.law.cornell.edu/cfr/text/40/98.253) | CO₂ calculation method | US federal regulation, public domain |
