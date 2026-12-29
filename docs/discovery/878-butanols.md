# sec-Butanol by sulfuric acid hydration of n-butenes

[Issue #878](https://github.com/ChemE-as-Code/process-library/issues/878) · P3 ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174)

**Recommendation: of the butanols, take merchant sec-butanol, made from raffinate-2 by the indirect (sulfuric acid) route, as the next reference case.** The library already produces the other three butanols. It also models sec-butanol by *direct* hydration, but only as an intermediate inside `butanone-1`. The route screen below is restricted to the competing ways of making sec-butanol; routes to the other butanols were not screened. The acid route had a capacity of 105 kt/a at one named site (1, Table S.1, p. 4), and an open patent gives enough data to close its acid loop (2, 4:44 to 5:14).

This is an unreviewed discovery brief, not a design. No process ID is selected or reserved. Calculation maturity and review are both **not assessed**.

Numbers in parentheses such as (1) point to the [sources](#sources). **ASSUMED** marks a choice or estimate without a source, **OPEN** a gap, and *calculated* a value derived here. Patent locations are given as column:line, those in other documents as page, table or paragraph. A source number is followed by its location each time a value is used. A calculated value names its inputs, or the section or table here that derives it. Library values name the process file and decision.

## What the library already covers

| Butanol | Library status | Decision |
| --- | --- | --- |
| n-Butanol, isobutanol | `oxo-butanols-1`: propylene hydroformylation and hydrogenation, 100 kt/a n-butanol (**ASSUMED** there) with isobutanol as co-product (its DESIGN.md, D-001 and D-002) | Covered |
| tert-Butanol | `tert-butanol-1`: hydration of the isobutene in a C4 raffinate (its DESIGN.md, D-001) | Covered |
| sec-Butanol, direct hydration | `butanone-1`: made on an acidic resin, fed undistilled to the dehydrogenation, not sold (its DESIGN.md, D-001) | Route covered, product not |
| **sec-Butanol, sulfuric acid route** | No process. `butanone-1` rejected it because no open mass balance had been found (its DESIGN.md, D-001) | **Selected** |

The patent example used below (2, 4:44 to 5:14) partly fills the gap that `butanone-1` recorded (its DESIGN.md, D-001): it balances the acid loop, but not the purification.

## Competing sec-butanol routes and demonstrated scale

**Scope of this screen: routes from n-butenes to sec-butanol only.** It compares the acid route with direct hydration on two kinds of catalyst. It does not screen routes to n-butanol, isobutanol or tert-butanol, including fermentation (acetone-butanol-ethanol or isobutanol) and synthesis from methanol or synthesis gas. Those are other products, and the library already covers each of them by one route (table above). No statement about their scale or merit is made here; a brief on an alternative route to one of them would need its own screen.

| Route to sec-butanol | Evidence of scale | Decision |
| --- | --- | --- |
| **n-Butenes with sulfuric acid (indirect)** | **Industrial.** Shell Pernis: 105 kt/a capacity, from raffinate-2 (1, Table S.1, p. 4). US producers in 1991: two butanone plants of 104 kt/a each, at Baton Rouge and Norco, running on sec-butanol (3, Table 4-1 and its note b, p. 4-2). The same report shows the hydration step with sulfuric acid (3, section 4.1.1, reaction 1, p. 4-5). Idemitsu, which uses a competing route, calls the sulfuric acid method the one generally used (6, "Features" text) | **Selected** |
| Direct hydration, dissolved heteropolyacid catalyst | **Industrial.** Idemitsu started a butanone plant with this step in September 1985 and separates the alcohol with supercritical butene (6, "Features" text). Its Tokuyama site lists one butanone unit of 40 kt/a (15, equipment list). That this is the 1985 plant is **ASSUMED**: neither page says so | Not selected: the sources read give no mass balance, and patents on this route were not searched in depth |
| Direct hydration, acidic ion-exchange resin | **Bench data only in the sources read.** A patent example with 1.2 litres of resin (4, 3:45): 52.6 % gas conversion (4, 3:67–68), selectivity above 99 % (4, 4:16–17). Plant capacity **OPEN** | Variant, reuse the step in `butanone-1` |

A 1990 patent says the direct route was progressively replacing the acid route (5, 2:10–12). The Idemitsu plant shows that direct hydration has run commercially, but the split of present capacity between the routes is **OPEN**.

*Calculated*: 104 kt/a of butanone (3, Table 4-1, p. 4-2) needs at least 104 × 74.12 / 72.11 = 107 kt/a of sec-butanol (molar masses: 12, `MW`). Each US plant therefore implied a sec-butanol unit about the size of Pernis, 105 kt/a (1, Table S.1, p. 4). On the same basis the 40 kt/a unit at Tokuyama (15, equipment list) needs at least 40 × 74.12 / 72.11 = 41 kt/a.

**Present-day operation of the acid route is OPEN.** Its scale evidence is historical: 1991 for the US plants (3, Table 4-1, p. 4-2), and for Pernis a 2020 report (1, p. 2) with production estimates for 2015 (1, Table 7, p. 27). The search listing of a trade-press article dated 25 March 2025 (7, listing title and date only) suggests that Shell has closed butanone production at Pernis. The article itself could not be opened, so this is unconfirmed, as is any effect on the sec-butanol unit.

The direct route avoids the sulfation step (5, 2:12–20). Idemitsu names less corrosion, lower energy use and no acid treatment as its advantages (6, "Features" text), a producer's own claim without figures. It also makes less ether: 1–7 % by weight on resins, against 5–15 % with sulfuric acid (11, 1:31–36). This brief therefore does not claim that the acid route is better. It is selected because it is an industrial route that the library lacks and for which open data close the acid loop.

## Product, feed and functional unit

- **Functional unit:** 1 kg of liquid sec-butanol (butan-2-ol, CAS 78-92-2; 14, Table Z-1, row sec-Butyl alcohol) at the plant gate, 99.5 wt% alcohol and 0.5 wt% water (**ASSUMED**).
- **Grade:** a merchant grade exists. ExxonMobil publishes sales specifications for it, and ASTM D1007 is a standard specification for sec-butyl alcohol (8, listing titles only). Both are copyrighted, so their limits are not repeated here. Limits for assay, water, acidity, ether and odour are **OPEN**.
- **Feed:** raffinate-2, the C4 stream left after isobutene removal. In the library this is `butadiene-1` (raffinate-1; its DESIGN.md, D-001), then `mtbe-1` (raffinate-2; its DESIGN.md, D-001 and D-006).
- **Feed gap:** `mtbe-1` represents all its inert C4 as 1-butene (its DESIGN.md, D-003), so the split between n-butenes and butanes is **OPEN**. The balance uses the 72/28 butene/butane feed of (2, 4:48–49), read as a mass ratio (**ASSUMED**).
- **Feed purity:** butadiene and isobutene add to the polymer formed in the acid and must be removed first (5, 1:57–68). `mtbe-1` leaves 0.28 wt% isobutene (its `process/design-basis.yaml`, product Raffinate-2). Whether that is low enough is **OPEN**.
- **Plant scale: OPEN.** 105 kt/a (1, Table S.1, p. 4) is a reference point, not a design basis.

## Process and boundary

1. **Absorption.** n-Butenes react with concentrated acid to form butyl sulfates and some alcohol (2, 4:47–52). The patent gives 73–80 % acid as preferred (2, 2:43–44), 40–60 °C and 16–20 atm (2, 2:44–47). Its sec-butanol example uses 75 % acid at 53 °C (2, 4:47–48).
2. **Dilution and hydrolysis.** Water is added at 80 °C and the mixture held for 0.5–1 h (2, 4:52–54).
3. **Stripping.** Steam takes the crude alcohol overhead (2, 4:67 to 5:2) and leaves about 42 % acid (2, 5:5–8).
4. **Acid reconcentration.** Steam-heated evaporators (2, 3:3–7) bring the acid to 55–65 % (2, 3:17–20), and their vapour is the stripping steam (2, 3:25–28). A direct-fired stage finishes the job and burns off organics (2, 1:57–62).
5. **Purification.** A heads tower removes di-sec-butyl ether and C8 hydrocarbons (9, 1:57–63 and 2:15–18), and a water wash returns alcohol from that stream (9, 2:20–25). The later removal of water is **OPEN**: the patent only refers to known methods (9, 2:25–27).

**Inside:** the five steps above, acid make-up, treatment of the direct-fired stage's exhaust, wastewater treatment and product storage.

**Outside:** production of raffinate-2 and sulfuric acid, the use of the returned C4 stream, dehydrogenation to butanone, and distribution.

**Leaving the plant:** sec-butanol, unconverted C4 (raffinate-3), di-sec-butyl ether, C8 hydrocarbons, exhaust gas and wastewater. Whether the ether and C8 are sold, recycled or burnt is **OPEN**.

## Acid loop: check of the patent example

Example 2 (2, 4:44 to 5:14) feeds 1,320 g/h of diluted reaction mixture to the stripper (2, 4:55–58). It contains 3.9 mol of combined butene (2, 4:58–59) and 37.0 % sulfuric acid (2, 4:64–65), so 0.370 × 1,320 = 488.4 g/h of H2SO4 (*calculated*). The stripper takes 349 g/h of steam (2, 4:67–68) and gives 507 g/h of crude alcohol at about 57 wt% (2, 5:1–2). The table uses these inputs and the molar mass 74.12 (12, `MW`).

| Check (*calculated*) | Result | Patent |
| --- | ---: | ---: |
| Alcohol in the stripper feed, 3.9 × 74.12 = 289 g; 289 / 1,320 | 21.9 % | 21.9 % (2, 4:65) |
| Alcohol in the crude, 289 / 507 | 57.0 % | about 57 % (2, 5:2) |
| Acid leaving the stripper, 488.4 / (1,320 + 349 − 507) | 42.0 % | 42 % (2, 5:7–8 and 5:13–14) |
| Acid after supplying 349 g of steam, 488.4 / (1,162 − 349) | 60.1 % | 55–65 % (2, 3:17–20, and claim 1, 5:36 to 6:1) |

The stripper and evaporators therefore agree with each other. **The absorption charge does not match them.** The patent absorbs 0.675 kg of butene in 1.83 kg of 75 % acid (2, 4:47–48), or 0.675 / (1.83 × 0.75) = 0.492 kg per kg of H2SO4 (*calculated*). The stripper feed holds 3.9 mol of butene (2, 4:58–59), or 3.9 × 56.106 = 218.8 g (12, `MW`), and 218.8 / 488.4 = 0.448 kg per kg. So 1 − 0.448 / 0.492 = 8.9 % of the absorbed butene is unaccounted for (*calculated*). Ether, polymer, losses or rounding could each explain it (**OPEN**). The balance below scales from the stripper feed.

## Mass balance per kg of product

**Inputs to the calculation** (molar masses in this section: 12, `MW`)

- By-products: 2 kg of ether and 2 kg of C8 hydrocarbons per 70 kg of sec-butanol, the average crude in (9, 2:1–9, table). Those averages add up to 2 + 70 + 2 + 20 = 94 %, not 100 % (*calculated* from the same table), and the patent says the composition varies considerably with the source (9, 1:64–67).
- C8 hydrocarbons are counted as butene dimer, so 1 kg takes 1 kg of butene.
- 98 % of the sec-butanol made reaches the product (**ASSUMED**), so 0.995 / 0.98 = 1.0153 kg must be made (*calculated*, with the **ASSUMED** 99.5 wt% grade). Ether and C8 are each 1.0153 × 2 / 70 = 0.0290 kg (*calculated* from 9, 2:1–9, table).
- Water in the crude alcohol all returns to the dilution step (**ASSUMED**).
- Water boiled off in the direct-fired stage leaves with its exhaust (**ASSUMED**).
- Acid losses are left out, since no source was found.

**Demand by reaction** (*calculated*)

| Reaction | Amount formed (kg) | n-Butenes (kg) | Water (kg) |
| --- | ---: | ---: | ---: |
| C4H8 + H2O → C4H10O | 1.0153 | 1.0153 × 56.106 / 74.122 = 0.7685 | 1.0153 × 18.015 / 74.122 = 0.2468 |
| 2 C4H8 + H2O → C8H18O (ether) | 0.0290 | 0.0290 × 112.21 / 130.23 = 0.0250 | 0.0290 × 18.015 / 130.23 = 0.0040 |
| 2 C4H8 → C8H16 | 0.0290 | 0.0290 | 0 |
| **Total** | | **0.8225** | **0.2508** |

Selectivity of butenes to sec-butanol is 0.7685 / 0.8225 = 93 % (*calculated* from the table above).

**Plant balance** (*calculated*; reaction terms from the table above, exhaust water from the acid loop table below)

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| n-Butenes converted | 0.823 | Product (0.995 alcohol, 0.005 water) | 1.000 |
| Fresh water | 0.843 | Water in the direct-fired exhaust | 0.587 |
| | | Di-sec-butyl ether | 0.029 |
| | | C8 hydrocarbons | 0.029 |
| | | sec-Butanol lost | 0.020 |
| **Total** | **1.666** | **Total** | **1.665** |

The 0.001 kg residual is rounding. The table closes **by construction**, because fresh water is the sum of reaction water (0.251), exhaust water (0.587) and product water (0.005). It is not evidence of real plant performance.

Stoichiometry alone needs 18.015 / 74.122 = 0.243 kg of water per kg of sec-butanol (*calculated*). Reaction water, 0.251 kg, is close to that; most of the fresh water makes up what the acid reconcentration boils off. Condensing that vapour could lower the demand, but its quality is **OPEN**.

**C4 around the absorber.** Example 2 does not give the share of butenes absorbed. Another patent runs acid extraction until the hydrocarbon holds 40–50 vol% n-butenes (10, claim 1, 4:66–71). Taking 45 %, and volume as mass (**ASSUMED**), 1 − (45 / 55) / (72 / 28) = 68 % of the butenes in the 72/28 feed (2, 4:48–49) are absorbed (*calculated*). One kg of product then needs 0.8225 / (0.682 × 0.72) = 1.68 kg of raffinate-2 and returns 1.68 − 0.82 = 0.85 kg of raffinate-3 (*calculated*, from unrounded values). At the ends of the range, 40 % and 50 % (10, 4:68), the absorbed share is 74 % and 61 % (*calculated*).

**Internal acid loop** (*calculated*, scaled from Example 2 by combined butene: 0.7685 + 0.0250 = 0.7935 kg against 0.2188 kg from 3.9 mol (2, 4:58–59), a factor of 3.627)

| Stream | Derivation and patent input | kg per kg product |
| --- | --- | ---: |
| H2SO4 circulating, counted as 100 % | 3.627 × 0.4884; 37.0 % of 1,320 g (2, 4:58 and 4:64–65) | 1.77 |
| The same acid at 75 % | 1.771 / 0.75; acid strength (2, 4:47–48) | 2.36 |
| Dilution water | 3.627 × 1.320 − 2.362 − 0.7935; stripper feed (2, 4:58) | 1.63 |
| Stripping steam, raised in the first evaporators | 3.627 × 0.349 (2, 4:67–68 and 5:11–14) | 1.27 |
| Crude alcohol overhead | 3.627 × 0.507 (2, 5:1–2) | 1.84 |
| Water removed in the direct-fired stage, 60 % to 75 % acid | 1.771 / 0.6007 − 2.362, from unrounded values; 60.1 % from the check above, 75 % (2, 4:47–48) | 0.587 |

**Acid make-up is OPEN.** Each 0.1 % of the circulating acid lost is 1.8 g of H2SO4 per kg of product (*calculated* from 1.77 kg in the table above). Losses with the organics, the exhaust and any purge need a source.

## How far the by-products move the result

| Case | Source of the ether share | n-Butenes (kg per kg product, *calculated*) |
| --- | --- | ---: |
| Base: ether 2.9 % of the sec-butanol | 2 / 70 (9, 2:1–9, table) | 0.82 |
| Ether 5 % | Low end (11, 1:31–33) | 0.84 |
| Ether 15 % | High end (11, 1:31–33 and 3:62–64) | 0.93 |

A 2016 patent gives 5–15 % ether by weight as typical for the acid process (11, 1:31–33), so the base case, 2.9 % (9, 2:1–9, table), is below that range. It may describe a plant that recycles ether, which (9) does not say. The passage in column 1 does not state its basis. A later one gives equilibrium ether as about 7–15 % by weight of the alcohol produced (11, 3:62–64). The same basis is used here for the 5 % case (**ASSUMED**).

Two outside checks on butene use, both per kg of sec-butanol made and both *calculated*:

- Example 2's absorption charge, 0.675 kg of butene per 1.83 kg of 75 % acid (2, 4:47–48), would give 0.675 × 74.122 / 56.106 = 0.892 kg of alcohol. With 8.9 % of the butene missing (acid loop check above) this falls to 0.812 kg, so 0.675 / 0.812 = 0.83 kg, against 0.8225 / 1.0153 = 0.81 kg in the base case.
- The Pernis report estimates 85 kt of feedstock for 90 kt of sec-butanol at 80 % yield (1, Table 7, p. 27), or 85 / 90 = 0.94 kg. Per kg of product that is 0.944 × 1.0153 = 0.96 kg. The report calls these figures tentative estimates, not actual plant results (1, p. 27, first paragraph).

A design should therefore test 0.82–0.96 kg per kg of product (*calculated*: the base case and the Pernis check above).

## Energy

- **Reconcentration only** (*calculated*): evaporating 1.27 kg of water in the first stage takes about 2.9 MJ, and 0.59 kg in the direct-fired stage about 1.3 MJ, per kg of product (amounts from the acid loop table above). This uses 2,256 kJ/kg for pure water at 101.325 kPa and 373.12 K (12, `iapws95_saturation` and `iapws95_properties`). It leaves out boiling point rise, acid dilution heat, feed heating and losses, so both figures are lower bounds.
- **Whole plant:** the Pernis report quotes a literature value of 12 GJ of steam and 0.65 GJ of electricity per tonne (1, Table 5, p. 25). The work it cites, Streich, Geng and Renger (2016), was not read here.
- **Gap:** the two lower bounds add up to 4.2 MJ/kg (*calculated*), about a third of the quoted 12 GJ of steam per tonne (1, Table 5, p. 25). The report names separation of sec-butanol and water as decisive for energy use (1, p. 18). That separation is not modelled here, so its duty is **OPEN**.

## Safety and environment

**Not assessed.** Points a design must cover:

- The loop holds hot sulfuric acid from about 42 % (2, 5:7–8) to 75 % (2, 4:47–48). The source patent calls the direct-fired stage very corrosive and its burner life unusually short (2, 1:29–36). Materials of construction are **OPEN**.
- The C4 feed is a liquefied flammable gas under pressure. Butanols are regulated in US transport as UN1120, class 3 (13, table row Butanols, columns 2 to 4).
- The US workplace limit for sec-butanol is 150 ppm, or 450 mg/m³, as an 8-hour average (14, Table Z-1, row sec-Butyl alcohol, and paragraph (a)(2)).
- Peroxide formation in stored sec-butanol and di-sec-butyl ether needs a check, as `butanone-1` also records (its DESIGN.md, open item O-6).
- Emissions of SO2, acid mist and organics from the direct-fired stage are **OPEN**, as is the wastewater load.

## Open items before a process folder

1. A present-day operating plant that uses the acid route.
2. Buyer limits for a merchant grade, from a source that may be published.
3. Assay of raffinate-2 with n-butenes, butanes, isobutene and butadiene listed separately.
4. Butene absorption per pass at the chosen acid strength.
5. Ether and C8 make, and the source of the 8.9 % butene gap in Example 2 (*calculated* in the acid loop check from 2, 4:47–48, 4:58–59 and 4:64–65).
6. Acid make-up and purge.
7. Water removal: vapour-liquid and liquid-liquid data for sec-butanol, water and ether, then column duties.
8. A comparison on the same basis with the direct hydration step of `butanone-1`, and a search for an open mass balance of the heteropolyacid route.

**Stop rule:** if items 1 and 7 cannot be sourced, extend `butanone-1` with a sold sec-butanol case instead of building this route.

## Sources

US patent text is typically free of copyright unless the patent carries a notice; none was seen in those used here. The patents were read as page scans or from their text layer, and only facts are restated.

| No. | Source | Used for | Reuse |
| --- | --- | --- | --- |
| 1 | Block, T.J., Gamboa Palacios, S., Van Dril, A.W.N. (2020), [Decarbonisation options for Large Volume Organic Chemical Production, Shell Pernis](https://pbl.nl/downloads/pbl-2020-decarbonisation-options-for-large-volume-organic-chemical-production-shell-pernis-4274pdf), PBL and TNO, publication 4274 | Capacity, route, energy, yield estimate | © PBL and TNO; parts may be reproduced if the source is stated (p. 2) |
| 2 | Strehlke, G., Osterburg, G. (1976), [US 3,979,465](https://patents.google.com/patent/US3979465A/en), Process for the production of lower aliphatic alcohols, Deutsche Texaco | Conditions, acid loop, Example 2 | US patent |
| 3 | US EPA (1994), Locating and Estimating Air Emissions from Sources of Methyl Ethyl Ketone, EPA-454/R-93-046, [archived copy](https://web.archive.org/web/2020/https://www3.epa.gov/ttn/chief/le/mek_l%26e.pdf) | US plants in 1991, hydration step | US government publication; its capacities are attributed there to another source, not read here |
| 4 | [US 4,476,333](https://patents.google.com/patent/US4476333A/en) (1984), Process for the continuous production of secondary butyl alcohol, Deutsche Texaco | Direct route, bench example | US patent |
| 5 | [US 4,954,660](https://patents.google.com/patent/US4954660A/en) (1990), Process for the direct hydration of linear olefins | Drawbacks of the acid route, feed impurities | US patent |
| 6 | Idemitsu Kosan, [MEK (methyl ethyl ketone)](https://www.idemitsu.com/en/business/ipc/products/mek.html), undated product page, read 2026-12-29 | Commercial direct hydration, its catalyst and start date; general use of the acid route | Company page, no open licence; facts only, restated |
| 7 | ICIS, [article of 25 March 2025](https://www.icis.com/explore/resources/news/2025/03/25/11086994/shell-mulls-us-partnerships-europe-closures-for-chems-assets/), search listing only, article not read | Lead on the Pernis closure | Copyrighted; no values used |
| 8 | ExxonMobil, [SBA sales specification](https://www.exxonmobilchemical.com/en/chemicals/webapi/dps/v1/datasheets/130000000363/1/en), and ASTM, [D1007](https://store.astm.org/d1007-11.html), search listings only, documents not read | Existence of a merchant grade | Copyrighted; no values used |
| 9 | Staib, J.H. (1957), [US 2,809,927](https://patents.google.com/patent/US2809927A/en), Separation of sec-butyl ether from polymeric hydrocarbons, Esso | Crude composition, heads tower | US patent |
| 10 | Patterson, J.A. (1950), [US 2,514,291](https://patents.google.com/patent/US2514291A/en), Production of secondary butyl alcohol, Standard Oil Development | Butenes left after acid extraction | US patent |
| 11 | [US 9,266,801](https://patents.google.com/patent/US9266801B2/en) (2016), Olefin hydration process | Typical ether make and its basis | US patent |
| 12 | Bell, C. and contributors, [`chemicals` 1.5.2](https://github.com/CalebBell/chemicals), functions `MW` (by CAS number), `iapws95_saturation` and `iapws95_properties` (IAPWS-95; the underlying work was not read here) | Molar masses, enthalpy of evaporation of water | MIT |
| 13 | [49 CFR 172.101](https://www.ecfr.gov/current/title-49/section-172.101), hazardous materials table, entry Butanols | Transport class | US government |
| 14 | [29 CFR 1910.1000](https://www.ecfr.gov/current/title-29/section-1910.1000), Table Z-1 | Exposure limit | US government |
| 15 | Idemitsu Kosan, [Tokuyama Complex, equipment list](https://www.idemitsu.com/en/business/factory/tokuyama/ability/index.html), undated, read 2026-12-29 | Butanone unit capacity | Company page, no open licence; one fact used |

The Ullmann and Kirk-Othmer entries named in the issue were not opened, and no value from them, from the issue's cross-reference or from a licensed database is used.
