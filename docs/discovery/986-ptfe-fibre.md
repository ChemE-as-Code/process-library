# PTFE fibre: staple for filter felt

[Issue #986](https://github.com/ChemE-as-Code/process-library/issues/986) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · priority P3

**Proposed brief, unreviewed.** Calculation maturity is not assessed and no process ID is reserved.

**Recommendation: model PTFE staple fibre made from purchased PTFE fine powder by paste extrusion, oil removal,
stretching and mechanical splitting.** A Chinese plant of 300 t/a was commissioned with this route, and its public
acceptance report gives the feeds, the conditions and measured air emissions [1]. That is better evidence than the
patents available for the other routes. Four gaps matter most: the plant reports staple and yarn together, so
staple-only figures rest on an allocation; about 9 kg of oil per tonne of fibre is unexplained; fibre-line energy is not
metered separately; and the library has no dataset for the PTFE feed.

Numbers in brackets refer to the [source register](#source-register). **ASSUMED** marks our own choices, *calculated*
marks our arithmetic, and **OPEN** marks what we could not source. Tonnes are metric unless stated.

## Product

| Item | Reference case | Basis |
| --- | --- | --- |
| Product | Loose PTFE staple fibre, crimped and opened | [1, p. 26] |
| Cut length | 4–5 cm | [1, p. 26] |
| Linear density | 7.4 dtex (6.7 denier), ASSUMED | A common grade of the competing matrix-spun staple [2, p. 5]. Split fibres vary in width: 2–15 denier is the narrowest preferred range in [3, description] |
| Strength, shrinkage, residual oil | **OPEN** | Not in the plant report |
| Use | Needled felt for hot-gas filters | [4, description] |
| **Functional unit** | **1 t of packed staple fibre at the plant gate** | Felt making is outside |

The reference plant also makes continuous yarn on a second line from the same film. Its report contradicts itself on the
split: 200 t/a staple and 100 t/a yarn on page 8, the reverse on page 11. Resin, oil and power are reported only for
both products together. [From plant to functional unit](#from-plant-to-functional-unit) states how they are assigned to
the staple.

## Routes and demonstrated scale

| Route | Demonstrated scale | Decision |
| --- | --- | --- |
| **Paste extrusion, stretching, splitting** | 300 t/a commissioned at Jixi, China [1, p. 3]. A trade association credits one Chinese producer with 2,300 t/a of yarn and 2,200 t/a of staple by film splitting, in 2015 [5] | **Reference.** Plant data, no process water, no carrier to burn off |
| Matrix (emulsion) spinning with a cellulose carrier, then sintering | Up to 662 short tons (601 t) a year at Toray, Decatur, Alabama, the maximum used in its air permit file [6, p. 2] | Documented alternative, see [below](#the-alternative-matrix-spinning) |
| Expanded PTFE sheet, slit into yarn | Described in [7, background]. Tonnage **OPEN** | Not selected: a yarn, not a staple |
| Skived from a sintered block, with a scratching tool that cuts threads directly | Patent examples, 3–7 dtex [8, description]. Tonnage **OPEN** | Not selected |

Deployment of the selected route can therefore be recorded as **verified, commercial**. The 2015 tonnages are a trade
report and were not checked against company filings.

## Boundary and conditions

**In:** PTFE fine powder, light white oil, electricity, cooling, activated carbon, packaging. **Out:** staple fibre,
fibre waste, oil vapour, spent carbon. **Outside:** PTFE polymerisation, felt making, use and disposal of the fibre.

| Step | Reference plant [1, pp. 25–26] | Other sources |
| --- | --- | --- |
| Mixing | 0.15 kg of oil per kg of resin, closed drum, 30 min in each direction | 17–29 % oil in the mix; 22 % in the example [4] |
| Ageing | 50 °C, 24 h, electric | Room temperature, 2 days [3, Example 1] |
| Extrusion and calendering | Film; pressure and thickness **OPEN** | Film of 5–300 µm before stretching [3] |
| Oil removal (drying) | 300 °C, 2 min, electric, with a chilled condenser | 220 °C [4, example] |
| Stretching (staple line only, as described) | About 300 °C, 10 m/min, 400 %. The vent goes to the roof | 6 times at 350 °C [4, example] |
| Splitting, crimping, cutting, opening (staple line only) | Mechanical. Fibre waste arises at splitting, cutting and opening | Needle rolls [3] |
| **Sintering** | **None reported.** The plant stays below the 327 °C it gives as the melting point | Semi-sintering between 327 °C and 337–347 °C, before stretching. Heat setting at 300–380 °C after it [3] |

**Whether the reference fibre is sintered is OPEN.** The patent prefers semi-sintered or sintered film for stretching
[3]. A process should carry sintering as an option until a producer confirms it.

**Auxiliaries and where they go**

| Auxiliary | Outlet |
| --- | --- |
| Light white oil, boiling at 201–230 °C [1, p. 25] | At least 95 % condensed and reused. The rest goes to an oil-mist filter, two carbon beds and a 15 m stack [1, pp. 25–26, 29] |
| Activated carbon | Hazardous waste, sent to a licensed contractor [1, p. 31]. Amount for the fibre line **OPEN**: the 24.35 t/a reported covers the whole site [1, p. 28] |
| Oil drums | Returned to the supplier [1, p. 31] |
| Cooling water | Closed loop. Amount for the fibre line **OPEN** |

There is no carrier polymer, coagulation bath, wash water or salt in this route.

## Plant balance per tonne of combined fibre

This balance covers **staple and yarn together**. One tonne here is one tonne of the plant's mixed output, not yet the
functional unit.

**Inputs.** The plant lists 301 t/a of PTFE resin and 5 t/a of white oil [1, p. 17] for 300 t/a of fibre [1, p. 11].

- Resin: 301 / 300 × 1,000 = 1,003.3 kg
- Oil bought: 5 / 300 × 1,000 = 16.7 kg
- Oil in the paste: 1,003.3 × 0.15 = 150.5 kg, of which 95 %, or 143.0 kg, is condensed and returned
- Oil not condensed: 150.5 × 0.05 = 7.5 kg

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| PTFE fine powder | 1,003.3 | **Staple fibre and yarn, combined** | 1,000.0 |
| White oil, make-up | 16.7 | PTFE waste, by difference | 3.3 |
| | | Oil not condensed, to filter and carbon | 7.5 |
| | | **Oil not explained** | **9.1** |
| **Total** | **1,020.0** | **Total** | **1,020.0** |

The printed outputs add up to 1,019.9 kg because each row is rounded.

**Residual: 9.1 kg of oil**, 55 % of the oil bought. It may be oil held in the fibre, drum residues, leaks, lower
recovery than stated, or a rounded purchase figure. All of this is **OPEN**. If the purchase figure is right and all of
it is lost in oil removal, recovery is 89 %, not 95 %. Oil left in the film could also leave through the roof vent of
the staple stretching machine, which the report describes as a heat vent only [1, p. 26].

**How far to trust it**

- **The production rate fits.** The line made 986 and 969 kg on the two test days [1, p. 40]. At that rate, 300 t takes
  307 days (*calculated*).
- **The resin yield of 99.7 % looks like a planning figure.** A matrix-spinning machine run for five months wasted 1.8 %
  of its yarn with the better of two dispersions, and 14.9 % with the other [9, Table 1]. At 1.8 % waste, this route
  would need 1,018 kg of resin.
- **The oil measured before the carbon beds is far below the stated loss.** The six samples average 0.032 kg/h, or
  0.0043 kg/h after the beds (*calculated* from [1, Table 7-3]). Even over 24 h a day that is at most 0.8 kg per tonne
  of fibre entering the beds, not 7.5 kg. The missing oil leaves by another path or was collected before the sampling
  point.

## From plant to functional unit

**Allocation, ASSUMED: by mass, with equal consumption.** Each tonne of packed staple is taken to use the same resin and
oil as each tonne of yarn. The functional unit, 1 t of packed staple, therefore carries the numbers of the table above
unchanged: 1,003.3 kg of resin, 16.7 kg of oil bought and 150.5 kg of oil in the paste. Fibre waste is sold, but gets no
credit.

- **Why this choice.** Both lines start from the same oil-free film [1, pp. 25–26], so resin and oil follow the mass of
  film each line takes. No price, feed or waste figure is given per line, so neither an economic allocation nor separate
  balances are possible. With equal consumption, the contradictory split does not change the result.
- **What it hides.** Equal consumption means equal yield after the shared film. The lines differ there, as the next table
  shows, so this is a modelling assumption and not a plant finding.

| Section | Steps [1, pp. 25–27] | Treatment |
| --- | --- | --- |
| Shared | Mixing, ageing, extrusion and calendering, oil removal | Allocated by mass |
| Staple only | Stretching at about 300 °C, splitting, crimping, cutting, opening, packing | Belongs wholly to the staple. **Loss and power not reported** |
| Yarn only | Slitting, heat setting at 130 °C for 3 min, twisting, a second heat setting, winding, packing | Must not be charged to the staple. Not separable from the plant totals |

**Staple finishing losses are excluded, not zero.** The report names fibre waste at splitting, cutting and opening
[1, p. 26] but gives no amount, and its list of waste quantities has no line for fibre waste [1, p. 28]. The 3.3 kg in
the balance is an average over both products and all steps. The effect on 1 t of packed staple is (*calculated*):

| Case | PTFE, kg | Oil in the paste, kg |
| --- | ---: | ---: |
| Equal consumption, **reference** | 1,003.3 | 150.5 |
| All 1 t/a of excess resin charged to staple, at 200 t/a of staple: 201 / 200 | 1,005.0 | 150.8 |
| The same, at 100 t/a of staple: 101 / 100 | 1,010.0 | 151.5 |
| Staple finishing loses 5 % of the film, an ASSUMED illustration: 1,000 / 0.95 | 1,052.6 | 157.9 |

The second and third rows only redistribute the plant's own planning figure. The last row shows that a real finishing
loss could matter more than the allocation. A process should therefore carry the staple finishing yield as an explicit
parameter.

## Energy

**Plant value: OPEN.** The whole site uses 2.1 million kWh/a [1, p. 17], but it also makes 1 million m²/a of glass-fibre
filter fabric. Charging all of it to the 300 t/a of staple and yarn gives 7,000 kWh per tonne of combined fibre. This is
an upper limit for the average of the two products, not for the staple alone. The heat for the PTFE steps is electric.

A lower check for 1 t of packed staple, *calculated* with the equal-consumption assumption and without heat losses, air
heating, motors or heat recovery:

| Step, per tonne of staple | Section | kWh |
| --- | --- | ---: |
| Heat the resin from 20 to 300 °C for oil removal: 1,003.3 kg × 1.0 kJ/(kg K) × 280 K | Shared | 78 |
| Heat the oil to 215 °C and evaporate it: 150.5 kg × (2.2 kJ/(kg K) × 195 K + 250 kJ/kg) | Shared | 28 |
| Reheat the film from 20 to 300 °C for stretching | Staple only | 78 |
| **Total** | | **184** |
| Option: sinter from 300 to 370 °C, 1,003.3 kg × (1.0 × 70 + 82) kJ/kg | Staple only | +42 |

**Excluded from the 184 kWh:**

- **Staple finishing:** the drives for stretching, splitting, crimping, cutting, opening and packing, and the shared
  heating of any extra film that becomes finishing waste.
- **Shared section:** mixing, the 24 h ageing at 50 °C, extrusion and calendering, the oil chiller and the exhaust fans.

All of these are **OPEN**. The yarn's own heat setting and twisting are left out because they do not serve the staple.

**Temperatures used**

| Temperature | Status |
| --- | --- |
| 20 °C, resin and oil at the start | ASSUMED, room temperature. The heat for ageing at 50 °C is left out, and the paste is taken to cool again before oil removal |
| 20 °C, film before stretching | ASSUMED. The film is wound up after oil removal [1, p. 26], and is taken to cool fully on the roll. The report gives no temperature. Film stretched while still at 300 °C would not need the 78 kWh |
| 215 °C, oil evaporation | ASSUMED as one temperature for the whole oil: the middle of the reported boiling range, (201 + 230) / 2 = 215.5 °C [1, p. 25], rounded down. In reality the oil evaporates over a range |
| 300 °C, oil removal and stretching | Plant values [1, pp. 25–26]; the report says "about" for stretching |
| 300 to 370 °C, sintering option | ASSUMED: sintering follows stretching without cooling, and 370 °C is the lower end of the matrix-spinning range in [9, Example I] |

The heat capacities (1.0 for PTFE, 2.2 for oil), the heat of evaporation (250 kJ/kg) and the heat of melting (82 kJ/kg)
are also ASSUMED. The check and the site figure differ by a factor of 38 and cover different products, so
**neither should be used as an inventory value.**

## The alternative: matrix spinning

PTFE dispersion is mixed with a dissolved cellulose carrier, spun into an acid salt bath, washed, dried and sintered.
The carrier burns off and leaves a brown fibre, which can be bleached.

| Step | Viscose carrier [9, Example I] | Carboxymethylcellulose (CMC) carrier [10, Example 1] |
| --- | --- | --- |
| PTFE to carrier, by weight | 28.0 : 2.8 | 8.1 : 1 |
| Bath | 7 % sulfuric acid, 17 % sodium sulfate, 1 % zinc sulfate, 55 °C | 5 % sulfuric acid, 18 % sodium sulfate, 52 °C |
| Wash | Water, 95 °C | 0.4 % acetic acid, 44 °C |
| Drying | Heated rolls | Rolls at 250 °C |
| Sintering | 370–388 °C, 16.5 s | Rolls at 375 °C |
| Draw ratio | 8.6 | 8.08 |

**Screening balance with the CMC recipe, per tonne of fibre.** These are patent-example ratios, not plant data. ASSUMED:
1.8 % PTFE waste from [9], dispersion with 60 % solids, the 8.1 ratio on dry CMC, and all caustic neutralised by
sulfuric acid. The recipe dissolves 1.58 kg of CMC (6.2 % water) in 17.7 kg of water and 12.3 kg of 23 % caustic soda.

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| PTFE: 1,000 / 0.982 | 1,018.3 | **Fibre** | 1,000.0 |
| CMC, dry: 1,018.3 / 8.1 | 125.7 | PTFE waste | 18.3 |
| Sodium hydroxide: 125.7 × 2.829 / 1.482 | 240.0 | Carrier burnt off | 125.7 |
| Sulfuric acid: 240.0 × 98.08 / 79.99 | 294.2 | Sodium sulfate: 240.0 × 142.04 / 79.99 | 426.1 |
| Water with the dispersion | 678.9 | Water, to bath, wash and dryer | 3,100.2 |
| Water with the CMC solution | 2,313.2 | | |
| **Total** | **4,670.3** | **Total** | **4,670.3** |

The output water includes 108.1 kg formed by neutralisation. **Not included:** the dispersion's surfactant, wash water,
acetic acid, bath carry-over, the sodium already bound in the CMC, and carbon left in the fibre. All are **OPEN**.

- **Plant check on the carrier:** the permit file counts 1 t of cellulose breakdown products per 10.64 t of fibre
  [6, p. 2], or 94 kg per tonne. The patents give 100 and 123 kg per tonne of PTFE (*calculated*).
- **Plant emission control:** duct spray and scrubber with at least 80 % removal of volatile organics [6, p. 3].
  Bleaching ovens are electric, with a catalyst on the exhaust [11, p. 14 of 16]. The carrier used at Decatur is **OPEN**.
- **A viscose carrier adds carbon disulfide**, which is hazardous, forms explosive mixtures with air and is generally vented [12, background].

This route would be the better choice if the product must be a round, even, sintered fibre. It makes about 0.4 t of
sodium sulfate per tonne of fibre, and the reference route makes none.

## Hazards, emissions and PFAS rules

**Breakdown of PTFE.** A 1977 review by the US occupational health institute NIOSH [13, pp. 16–17] collects these
findings:

| Temperature | Reported from heated PTFE |
| --- | --- |
| Above 200 °C | Fine dust or sublimate |
| Above 300 °C | Hydrogen fluoride |
| 380–400 °C | Perfluoroisobutylene, which is highly toxic |
| Up to about 500 °C | Mainly tetrafluoroethylene, with hexafluoropropylene and waxy particles |
| 500–800 °C | Mainly carbonyl fluoride, which reacts with moist air to hydrogen fluoride |

- The reference steps run at about 300 °C and matrix sintering at 370–388 °C, so **both need local extraction and an
  over-temperature trip.** The fumes can cause polymer fume fever [13].
- **The reference plant measured only total hydrocarbons on this stack** [1, p. 37]. Fluorinated emissions are **OPEN**.
- PTFE waste must not go to a low-temperature fire or oven. The plant collects waste fibre and sells it [1, p. 10].
- Oil vapour is flammable. The report gives a flash point above 70 °C [1, p. 25].

**Fluorinated processing aids.** They are used in making the PTFE, upstream of this boundary, and can remain in it as
traces. Which one a supplier uses, and how much remains, is **OPEN**. Toray states that its fibres are made without PFOA
or PFOS [14].

**Rules, read on 29 December 2026.** This is a summary, not legal advice.

| Jurisdiction | Status | What it means here |
| --- | --- | --- |
| EU, PFOA | **In force.** Trace limit of 0.025 mg/kg for PFOA and its salts, and 1 mg/kg for PFOA-related compounds, in substances, mixtures and articles [15, Annex I, PFOA entry, points 1 and 2]. **The general 1 mg/kg exemption for PTFE micropowders, and for industrial goods containing them, expired on 18 August 2023.** The text keeps 1 mg/kg only for micropowders moved or treated to bring PFOA below 0.025 mg/kg [15, point 4] | The 0.025 mg/kg limit applies to residues in the resin and fibre. No higher micropowder limit can be used for them |
| EU, long-chain acids (C9–C21 PFCAs) | **In force since 16 December 2026** [16]. Trace limit of 0.025 mg/kg for the sum of these acids and their salts [15, Annex I, PFCA entry, point 1]. PTFE micropowders made by irradiation or thermal degradation have higher limits, which tighten after 16 December 2030 [15, point 5] | The 0.025 mg/kg limit applies to the resin and fibre. The feed is fine powder, not such a micropowder (our reading), so the higher limits do not apply |
| EU, PFHxA | **In force**, with staged dates. The textile bans cover clothing and other goods for the general public [17] | Industrial filter fibre does not appear to be a target (our reading) |
| EU, all PFAS | **A proposal, not law.** The agency ECHA sent its committees' final opinions to the Commission on 14 December 2026. The Commission must now decide with the member states [18] | Polymers such as PTFE are PFAS under the proposal. Technical textiles were not assessed in detail, and a temporary exemption was recommended [19]. The outcome for filter fibre is **OPEN** |
| US, federal | **Reporting rule in force**, submissions not yet open. They start on 31 January 2027 or earlier, 60 days after a pending rule takes effect [20] | Whether PTFE fibre falls under it was not determined |
| China | **OPEN**, not checked | Location of the reference plant |

ECHA's own pages refused access, so the EU proposal row rests on two secondary sources.

## Library links and LCI gaps

| Item | State |
| --- | --- |
| [`tetrafluoroethylene-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/tetrafluoroethylene-1) | Upstream monomer. **A design brief only**, with no flowsheet or inventory |
| **PTFE polymerisation (fine powder and dispersion)** | **LCI gap: no library entry.** At 1,003 kg per tonne of fibre, this feed will probably dominate the footprint |
| White oil | **LCI gap:** no open dataset found. `n-paraffins-c10-c13-from-kerosene-adsorption` in `lci/open/chemicals-feeds-c2.yaml` is a possible stand-in |
| Activated carbon | Open estimate in `lci/open/chemicals-feeds-b.yaml` |
| `polyester-fibre` in `lci/open/fibres-textiles.yaml` | Shows the form a fibre dataset takes. Its energy does not transfer |

## Open points

1. A PTFE polymerisation entry, starting from `tetrafluoroethylene-1`, with its fluorinated processing aid.
2. Metered electricity for the fibre line.
3. The 9.1 kg of unexplained oil, and residual oil in the fibre.
4. Whether the staple is sintered, and at what temperature and time.
5. Resin, waste and power per line: the staple finishing yield, the drives of the staple line, and the true split between
   staple and yarn. These would replace the equal-consumption assumption.
6. Linear density, strength and shrinkage of the product sold.
7. Fluorinated compounds in the oven exhaust.
8. The Commission's decision on filter media in the EU proposal.

**Priority: keep P3, and do not start before point 1.** The route is commercial and simple, but a fibre process without a
PTFE feed dataset would leave out most of its burden. The EU proposal adds uncertainty about future demand.

## Source register

Read on 29 December 2026. Only facts were taken, restated in our own words. No text, table or figure is copied. Patents
were read as Google Patents text, except [9], whose page 2 was also read as a scan. No patent clearance is implied.

| No. | Source | Used for | Reuse |
| --- | --- | --- | --- |
| 1 | Jixi Hualin Environmental Protection Technology, [acceptance monitoring report for a 300 t/a PTFE fibre project](https://www.anhjzh.com/uploads/20220513/b18a9de1279029f4d12b19d4dc4c7a48.pdf), April 2022, in Chinese. Printed page numbers | Reference plant: feeds, conditions, emissions | No open licence found, facts only |
| 2 | Toray Fluorofibers (America), [product catalogue](https://www.torayfluorofibers.com/products/pdf/catalog.pdf) | Staple grades | No open licence found, facts only |
| 3 | [US 6,133,165](https://patents.google.com/patent/US6133165A/en), Daikin, 2000. Read in part | Splitting, semi-sintering, heat setting | US patent, facts only |
| 4 | [US 2008/0166938 A1](https://patents.google.com/patent/US20080166938A1/en), Teadit, 2008. Withdrawn application, read in part | Oil share, oil removal, stretching, felt use | US patent application, facts only |
| 5 | China Chemical Fibers Association, [article on PTFE fibre](https://www.ccfa.com.cn/14/201506/312.html), 12 June 2015, in Chinese | Chinese capacity | No open licence found, facts only |
| 6 | Alabama Department of Environmental Management, [statement of basis, Toray Fluorofibers, permit 712-0086](https://adem.alabama.gov/sites/default/files/2025-10/11-25toray-analysis.pdf), 2025. Read as a scan | Matrix-spinning scale, carrier check, emission control | State government document, facts only |
| 7 | [US 5,281,475](https://patents.google.com/patent/US5281475A/en), 1994. Background only | Slit expanded PTFE yarn | US patent, facts only |
| 8 | [US 4,025,598](https://patents.google.com/patent/US4025598A/en), Lenzing, 1977. Read in part | Skiving route | US patent, facts only |
| 9 | [US 3,655,853](https://patents.google.com/patent/US3655853A/en), 1972 | Viscose recipe, sintering, yarn waste | US patent, facts only |
| 10 | [US 5,723,081](https://patents.google.com/patent/US5723081A/en), 1998 | CMC recipe, drying and sintering | US patent, facts only |
| 11 | Alabama Department of Environmental Management, [draft operating permit 712-0086](https://adem.alabama.gov/sites/default/files/2025-10/11-25toray-permit.pdf), 2025. The final permit was not checked | Bleaching ovens | State government document, facts only |
| 12 | [US 5,820,984](https://patents.google.com/patent/US5820984A/en), 1998. Read in part | Drawbacks of viscose | US patent, facts only |
| 13 | NIOSH, [Criteria for a recommended standard: decomposition products of fluorocarbon polymers](https://stacks.cdc.gov/view/cdc/19394), 1977. Printed page numbers. Read in part | Breakdown products | US government document |
| 14 | Toray Fluorofibers (America), [About TFA](https://www.torayfluorofibers.com/about/) | Statement on PFOA and PFOS | No open licence found, facts only |
| 15 | [Regulation (EU) 2019/1021 on persistent organic pollutants](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:02019R1021-20261216), consolidated text of 16 December 2026, Annex I. Consolidated texts have no legal effect of their own. The micropowder end date comes from [Delegated Regulation (EU) 2023/866](https://eur-lex.europa.eu/eli/reg_del/2023/866/oj/eng) | PFOA and PFCA limits, expired micropowder exemption | EU legal text, facts only |
| 16 | [Delegated Regulation (EU) 2026/1972](https://eur-lex.europa.eu/eli/reg_del/2026/1972/oj/eng), 7 September 2026 | Start date of the PFCA entry | EU legal text, facts only |
| 17 | [Regulation (EU) 2024/2462](https://eur-lex.europa.eu/eli/reg/2024/2462/oj/eng) | PFHxA restriction | EU legal text, facts only |
| 18 | The Acta Group, [note on the ECHA opinions](https://www.actagroup.com/echa-sends-final-rac-and-seac-opinions-on-proposed-pfas-restriction-to-the-ec/), 21 December 2026 | Status of the EU proposal | No open licence found, facts only |
| 19 | Kemxpro, [article on the final PFAS opinions](https://www.kemxpro.com/en/resources/articles/pfas-european-court-of-auditors-special-report-31-2026-and-seac-s-final-opinion-on-the-uni), 2026 | Technical textiles in the EU proposal | No open licence found, facts only |
| 20 | US EPA, [Federal Register document 2026-07062](https://www.federalregister.gov/documents/2026/04/13/2026-07062/modification-to-the-start-of-the-submission-period-for-perfluoroalkyl-and-polyfluoroalkyl-substances), 13 April 2026. Abstract and dates | US reporting rule | US government document |

**Not used:** the Ullmann chapter on PTFE fibres named in the issue was not read, and no value here comes from it.
