# Sodium hydrosulfide and sodium polysulfides

**First model proposed for [#1707](https://github.com/ChemE-as-Code/process-library/issues/1707)**: 45 wt% sodium hydrosulfide (NaHS) solution from hydrogen sulfide and 50 wt% caustic soda, in a closed absorption loop with a caustic vent scrubber. Polysulfide solution from sulfur and caustic, with thiosulfate as co-product, is the second case. Anhydrous sodium tetrasulfide is a specialty variant.

This is an unreviewed brief. No process ID is reserved, maturity is unassessed, and capacity and product grade await agreement. Numbers in parentheses such as (1) point to the source register, which states the reuse basis of each source. Design values without a source are marked **ASSUMED** or left open.

## Route decision

| Route | Decision | Reason |
| --- | --- | --- |
| H2S + caustic soda → NaHS solution | **Reference case** | It is the usual commercial chemistry (6), both feeds have a place in the library, and 50 wt% caustic reaches the 45 wt% grade without evaporation (calculated below) |
| H2S + sodium sulfide solution → NaHS solution | Variant | A patent describes the closed tower used here (1), but the route needs sodium sulfide, which belongs to [#1364](https://github.com/ChemE-as-Code/process-library/issues/1364) |
| Selective absorption from refinery sour gas | Variant | Demonstrated at plant scale (2, 3), but at about 20–31 wt% NaHS. Its main service is gas treating, so the burden would be shared with the sweet gas |
| Sulfur + caustic soda → polysulfide solution | **Second case** | Simple feeds, but one fifth of the sulfur ends in thiosulfate even in the ideal reaction |
| NaHS + caustic soda + sulfur → polysulfide solution | Low-thiosulfate alternative to the second case | It uses the reference product as feed. A pending patent application demonstrates it on a laboratory scale (4) |
| Sodium + sulfur → anhydrous Na2S4 | Specialty variant, note only | Needs sodium metal and a corrosion-resistant melt reactor (5) |

Hydrogen polysulfides (sulfanes) are unstable, as #1707 states, and are not a product here.

**One entry or three?** Keep three separate boundaries. The products share caustic and sulfur chemistry but have different feeds, reactors and co-products. Only the hydrosulfide case is proposed for modelling now, and **no child issue is proposed**.

## Overlap with the library

`coverage.yaml` has no entry for sodium hydrosulfide, sodium sulfide or sodium polysulfides.

| Existing entry or issue | Relation to this brief |
| --- | --- |
| `sulfur-recovery-1` | Competes for the same H2S. Its feed is refinery acid gas with 90% H2S and 9.5% CO2 (dry), too rich in CO2 for the reference case (see below). It supplies sulfur for the second case |
| `chlor-alkali-1` | Supplies the 50 wt% caustic soda as a co-product of chlorine |
| Thioglycolic acid ([brief](1651-thioglycolic-acid.md)) | A consumer of NaHS solution, assumed there at 30 wt%. It is a brief; there is no `thioglycolic-acid-1` folder yet |
| `phosphorus-pentasulfide-1` | Another sulfur consumer. Its caustic scrubber forms hydrosulfide in a waste liquor, not a product |
| #1364 sodium sulfate and sodium sulfide | Sodium sulfide is the intermediate here (Na2S) and the feed of variant (1). Selling sodium sulfide stays in #1364 |
| [#1033](https://github.com/ChemE-as-Code/process-library/issues/1033) hydrogen sulfide | The supplier of concentrated H2S that this case needs |
| [#1248](https://github.com/ChemE-as-Code/process-library/issues/1248), `sodium-sulfite-1` | Thiosulfate as a product belongs to #1248. `sodium-sulfite-1` covers sulfite only |
| [#1250](https://github.com/ChemE-as-Code/process-library/issues/1250), [#1151](https://github.com/ChemE-as-Code/process-library/issues/1151), [#1550](https://github.com/ChemE-as-Code/process-library/issues/1550), [#847](https://github.com/ChemE-as-Code/process-library/issues/847) | Downstream uses, outside the gate |

## Proposed basis and boundary of the reference case

| Item | Basis | Evidence |
| --- | --- | --- |
| Functional unit | 1 t of 45 wt% NaHS solution, loaded at the plant gate | **ASSUMED** choice of unit |
| Strength | 45 wt% NaHS | Top of the 40–45 wt% range that (1) gives for solution product |
| Impurity limits | Na2S, Na2CO3, thiosulfate and iron open | (1) reports 0.1 to 6 wt% residual Na2S depending on the use. No complete specification with open reuse terms was found |
| Dispatch state | Liquid at about 70 °C, heated and insulated | (1); (6) gives 71–82 °C for storage across the commercial strengths |
| Hydrogen sulfide | At least 99 vol%, low in CO2, slightly above atmospheric pressure | **ASSUMED**; (1) uses 99.5 vol% as its example and accepts up to about 5% inert gas |
| Caustic soda | 50 wt% NaOH | Product strength of `chlor-alkali-1` |
| Capacity and operating time | Capacity open; 8,000 h/a | **ASSUMED** operating time |
| Geography | Europe, site unspecified | **ASSUMED** |

**Inside the boundary:** caustic and water dosing, packed absorber with liquor recirculation and cooler, vent scrubber, product filter, heated storage and loading, H2S detection and emergency relief treatment.

**Outside the boundary:** H2S production and purification, caustic manufacture, the flare or incinerator for scrubbed inert gas, sodium sulfide sales, flaking, transport and use.

**Vents and effluent.** The only routine vent is the inert purge, which leaves through the caustic scrubber. Spent scrubber liquor contains sodium sulfide and returns to the absorber. Filter solids, wash water and drained liquor are sulfide-bearing wastes and must stay out of acid drains. Their amounts are open.

## Balance of the reference case

H2S + NaOH → NaHS + H2O

This is the sum of two steps: H2S + 2 NaOH → Na2S + 2 H2O, then Na2S + H2S → 2 NaHS.

**ASSUMED:** pure feeds, complete conversion, no losses. Atomic masses are from the `chemicals` package (7). One tonne of product holds 450 kg or 8.0267 kmol of NaHS.

| Component | In, kg | Out, kg | Sulfur in, kg | Sulfur out, kg |
| --- | ---: | ---: | ---: | ---: |
| H2S | 273.56 | | 257.38 | |
| NaOH (100%) | 321.05 | | | |
| Water with the 50 wt% caustic | 321.05 | | | |
| Dilution water | 84.35 | | | |
| NaHS | | 450.00 | | 257.38 |
| Water (144.60 kg formed by reaction) | | 550.00 | | |
| **Total** | **1000.00** | **1000.00** | **257.38** | **257.38** |

Residuals: 1000.00 − 1000.00 = **0.00 kg** and 257.38 − 257.38 = **0.00 kg S**, on unrounded values. The displayed inputs add to 1000.01 through rounding. This confirms the stoichiometry, not plant performance.

**Caustic strength sets the grade.** Without evaporation, the highest NaHS strengths are:

| Caustic feed | Ideal NaHS strength |
| ---: | ---: |
| 27.5 wt% | 31.2 wt% |
| 32 wt% | 35.2 wt% |
| 50 wt% | 49.1 wt% |

The first row agrees with the plant run in (2), which fed 27.5 wt% caustic and made 29.1 wt% NaHS with 0.70 wt% Na2CO3. The 32 wt% catholyte of `chlor-alkali-1` is therefore too weak for the 45 wt% grade.

## Design points to carry into the model

**Solids in the absorber.** Fresh caustic meeting the liquor first forms Na2S, which can precipitate. Patent (3) avoids this by recycling product and keeping Na2S below about 10 wt% in the liquid entering the contactor. If all the caustic for 1 t of product turned to Na2S on mixing, it would form 626 kg. Holding that to 10 wt% takes about **5.5 t of recycled product per tonne made**. Patent (1) independently reports a similar loop, 75 gal/min recirculated for 15 gal/min of product, although with sodium sulfide feed. The 10 wt% limit comes from more dilute liquor, so solubility at 45 wt% NaHS and 70 °C must be checked.

**Absorber conditions.** For about 45 wt% product, (1) runs a packed tower with about 70 °C recirculated liquor and H2S admitted on pressure control at about 0.07 bar gauge, with relief at about 0.14 bar gauge. Using this tower with caustic instead of sodium sulfide is an **ASSUMED** adaptation. It adds the heat of the first neutralisation step, so the loop needs a cooler.

**Inert purge.** Patent (1) opens the vent once inerts reach about 10–25% of the gas at the top. With 99.5 vol% H2S feed and the rest of the purge being H2S, the purge carries 4.5% of the consumed H2S at 10% inerts and 1.5% at 25%. That is 12.4 or 4.1 kg H2S per tonne of product. The scrubber is therefore a process unit that recovers sulfur as well as a safeguard.

**Carbon dioxide.** Each mole of CO2 absorbed consumes two moles of NaOH and leaves as Na2CO3:

- Selective contactors reached about 25 (small tube) to 60 mol H2S per mol CO2 with sour gas and 27.5 wt% caustic (2). At the same selectivity, a tonne of 45 wt% product would hold 34 to 14 kg of Na2CO3.
- If all CO2 in the acid gas composition of `sulfur-recovery-1` were absorbed, the figure would be about 90 kg, with 21% more caustic.

This is why the reference case takes low-CO2 H2S. Acid gas is a variant that first needs selective absorption or CO2 removal.

**Iron.** #1707 asks for iron control. Steel equipment is a likely source (**ASSUMED**), and no openly reusable limit or removal method was verified. Leave the limit and filter duty open.

**Flakes need a different front end.** Patent (1) places flakes at about 65–75 wt% NaHS. It warns that evaporating weaker solutions without H2S pressure drives off H2S, and that this eases only at about 55 wt% and above. The caustic route stops at 49.1 wt%, so flakes cannot simply be boiled down from the reference product. The patent feeds 60 wt% sodium sulfide instead, which gives at most 68.3 wt% NaHS by our calculation, then evaporates a 64 wt% solution under vacuum to 70–74 wt%. Going from 64 to 72 wt% removes 125 kg of water per tonne of flakes. Treat flakes as a later variant linked to #1364.

## Second case: polysulfide solution

6 NaOH + 10 S → 2 Na2S4 + Na2S2O3 + 3 H2O

Source (4) gives this equation for the conventional route. The product is a mixture of chain lengths, so Na2S4 is only an average formula. In one patent example, the sulfur was spread over chains from S2 to S8, with 13% of it as thiosulfate (8).

The basis is 1 t of solution with 38 wt% dissolved salts, the commercial strength quoted in (4). **ASSUMED:** complete conversion exactly by the equation, with 50 wt% caustic feed.

| Component | In, kg | Out, kg | Sulfur in, kg | Sulfur out, kg |
| --- | ---: | ---: | ---: | ---: |
| Sulfur | 240.53 | | 240.53 | |
| NaOH (100%) | 180.02 | | | |
| Water with the 50 wt% caustic | 180.02 | | | |
| Dilution water | 399.44 | | | |
| Na2S4 | | 261.40 | | 192.42 |
| Na2S2O3 | | 118.60 | | 48.11 |
| Water (40.54 kg formed by reaction) | | 620.00 | | |
| **Total** | **1000.00** | **1000.00** | **240.53** | **240.53** |

Residuals: **0.00 kg** and **0.00 kg S**, on unrounded values; the displayed rows differ by up to 0.01 kg through rounding.

- **Real product is worse than the ideal.** The equation gives 2.2 kg of Na2S4 per kg of thiosulfate. Source (4) reports about 1.3 for commercial solution, with 14–17 wt% sodium thiosulfate. It comes from a company promoting its own alternative, so check it against a producer's analysis.
- **Thiosulfate stays in the solution.** It is a co-product in the chemistry but not a separate stream. Unless it is separated, the functional unit is the whole solution and no allocation arises.
- **Temperature and strong caustic matter.** Example 1 of (8) reached 62 °C by the heat of dissolving solid NaOH, then took up the sulfur in 25 minutes. Its text gives a final 98–104 °C. With excess 45–52 wt% caustic at 130–150 °C, the products shift to sulfide and sulfite (9).
- **Low-thiosulfate alternative.** NaHS + NaOH + 3 S → Na2S4 + H2O. The same 261.40 kg of Na2S4 needs 84.11 kg NaHS (187 kg of 45 wt% solution), 60.01 kg NaOH and 144.32 kg sulfur, and forms 27.03 kg of water. Both sides total 288.43 kg. Source (4) ran it at 75 °C for 2 h in total. It is a pending application, so check patent rights before proposing a commercial design.

## Specialty variant: anhydrous sodium tetrasulfide

2 Na + 4 S → Na2S4 needs 263.9 kg sodium and 736.1 kg sulfur per tonne. Patent (5) doses the two alternately into a stirred tetrasulfide melt under argon, at 340–360 °C by preference, with wetted parts of aluminium-magnesium alloy or glassy carbon. Its laboratory batch used 1.176 kg sodium and 3.281 kg sulfur for 4.457 kg of product, matching the equation. The library has no sodium metal process. No commercial-scale energy data were found.

## Utilities and feed interfaces

| Interface | Need in the reference case | Status |
| --- | --- | --- |
| H2S | 273.6 kg/t, before losses | No library supplier of concentrated H2S; see #1033 |
| Caustic soda, 50 wt% | 642.1 kg/t, before scrubber and carbonate demand | `chlor-alkali-1` |
| Water | 84.4 kg/t dilution; quality open | Low hardness and iron, **ASSUMED** |
| Cooling water | Removes the heat of absorption and reaction | Duty open: needs sourced enthalpies for concentrated NaOH and NaHS solutions |
| Low-pressure steam | Heating of tanks, lines and loading to about 70 °C | Amount open. Reaction heat may cover part of it |
| Electricity | Mainly the recirculation pump, about 5.5 t/t | Head and power open |
| Nitrogen | Purging and blanketing | Amount open |

**Accounting for the H2S.** The library treats refinery acid gas sent to sulfur recovery as burden-free at the point of recovery. Whether H2S diverted to this plant gets the same treatment must be agreed under [the system model](../system-model.md). Purification to the feed quality above would carry its own burden.

## Hazards

- **Hydrogen sulfide** is highly toxic and flammable and dulls the sense of smell, so odour is no warning (6). Fixed detection, a closed absorber and scrubbed relief belong in the first design.
- **Acid contact is the critical scenario.** NaHS + H⁺ → Na⁺ + H2S. Complete acidification of 1 t of product would release 274 kg of H2S (calculated above). The U.S. Chemical Safety Board (CSB) counted 45 incidents with 32 deaths from 1971 to 2004, a third of them from wrong mixing or transfer (6). Use separate unloading connections, containment and drains for acids and NaHS.
- **pH and heat.** H2S release is small in strongly alkaline solution and rises steeply toward neutral pH (10). High heat also releases H2S (6). Set a minimum pH for storage and shipping; the value is open.
- **Corrosion and contact.** The solutions are strongly alkaline and injure skin and eyes. Producers advise against copper, zinc and aluminium (6). Patent (3) mentions caustic embrittlement of carbon steel that has not been stress-relieved. Material selection is open.
- **Freezing.** Concentrated solution crystallises when it cools, so lost heat tracing can block lines, including relief and scrubber lines.
- **Variants.** Hot sulfur and polysulfide liquor can also release H2S. Sodium metal reacts violently with water and vigorously with sulfur.

## Property and model gaps

- **Property model:** an electrolyte model such as electrolyte NRTL (**ASSUMED** starting point) with H2O, H2S, CO2, Na⁺, OH⁻, HS⁻, S²⁻, CO3²⁻ and HCO3⁻. Solid Na2S and NaHS hydrates and Na2CO3 are needed for the solubility limits.
- **Data not found in openly reusable form:** solubility in the Na2S–NaHS–NaOH–H2O system near 45 wt% NaHS and 70 °C, H2S pressure over the product, solution enthalpies and density, and absorption rates.
- **Polysulfide speciation:** a stoichiometric reactor with a measured product analysis is enough for a first balance. It cannot predict chain length.
- **Benchmarks:** the solution composition in (2) for selective absorption, the 45 wt% operation in (1) for the loop, and the commercial analysis in (4) for polysulfide.

## Open questions

1. Which consumer sets the grade: pulp, flotation, tanning, or chemicals such as thioglycolic acid?
2. Where does concentrated, low-CO2 H2S come from, and what is its burden (#1033)?
3. What capacity suits the H2S source? As a scale only, 10 kt/a of solution takes about 2.7 kt/a of H2S.
4. Is a single absorber enough, or are two stages needed to reach low Na2S without H2S slip?
5. What carbonate and iron limits apply, and is filtration sufficient?
6. Does the polysulfide case sell the whole solution, or must thiosulfate be separated (#1248)?

## Next deliverable

A block flow diagram and component balance for the reference case, covering the recirculation loop, inert purge and scrubber return. Agree the H2S source, grade and capacity first. No 3D work is proposed.

## Source register

**Numerical sources**

| No. | Source | Used for | Licence or reuse basis |
| --- | --- | --- | --- |
| 1 | FMC Corp., [US 4,439,411 A, Production of sodium hydrosulfide](https://patents.google.com/patent/US4439411A/en), 1984. Description and claims read | Strengths, tower conditions, purge, flakes | Patent note |
| 2 | Lion Oil Co., [US 3,969,081 A, Two-phase contact reactor](https://patents.google.com/patent/US3969081A/en), 1976. Description and examples 1–3 read | Selective absorption, carbonate, 29.1 wt% benchmark | Patent note |
| 3 | Kerr-McGee Refining Corp., [US 4,395,385 A, Process for removing hydrogen sulfide from sour gas streams](https://patents.google.com/patent/US4395385A/en), 1983. Description and example read | Na2S limit and product recycle, strengths, embrittlement | Patent note |
| 4 | Tessenderlo Kerley Inc., [US 2022/0396483 A1, Polysulfide compositions and processes for making same](https://patents.google.com/patent/US20220396483A1/en), 2022. Relevant description and example 1 read; listed as pending | Conventional equation and product analysis, low-thiosulfate route | Patent note |
| 5 | Degussa, [US 4,640,832 A, Process for the production of sodium polysulfides from the elements sodium and sulfur](https://patents.google.com/patent/US4640832A/en), 1987. Description and examples read | Anhydrous tetrasulfide | Patent note |
| 6 | U.S. Chemical Safety and Hazard Investigation Board, [Safety Bulletin 2003-03-B, Sodium Hydrosulfide: Preventing Harm](https://www.csb.gov/assets/1/20/SodiumHydrosulfideBulletin.pdf), reprinted November 2004. Relevant sections read | Incident counts, storage temperature, hazards, commercial chemistry | U.S. government publication. The [CSB site policy](https://www.csb.gov/privacy-policy/) allows its public information to be copied unless otherwise specified. Third-party market shares in the bulletin are not used |
| 7 | C. Bell and contributors, [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2, `chemicals.elements.periodic_table` | Atomic masses of Na, H, O, S and C | [MIT](https://github.com/CalebBell/chemicals/blob/master/LICENSE.txt) |
| 8 | [US 5,451,327 A, Compound and method for treating water containing metal ions and organic and/or inorganic impurities](https://patents.google.com/patent/US5451327A/en), 1995. Example 1 and related description read | Sulfur dissolution temperature, time and product distribution | Patent note |
| 9 | Allied Chemical and Dye Corp., [US 2,705,187 A, Manufacture of sodium sulfide and sulfite](https://patents.google.com/patent/US2705187A/en), 1955. Machine-read scan with some garbled characters | Shift to sulfide and sulfite | Patent note |

Patent note: the [USPTO terms of use](https://www.uspto.gov/terms-use-uspto-websites) state that the text of a US patent is typically not subject to copyright restrictions, except where it carries a notice under 37 CFR 1.71(d). No such notice was seen in the texts read. Only facts are used, in our own words. This concerns copyright, not freedom to operate.

**Qualitative sources (no numerical values used)**

| No. | Source | Used for | Licence or reuse basis |
| --- | --- | --- | --- |
| 10 | NOAA, [CAMEO Chemicals, Sodium hydrosulfide, solution](https://cameochemicals.noaa.gov/chemical/4498) | Effect of acid and pH on H2S release | Some of its data belong to third parties under the [site's terms](https://cameochemicals.noaa.gov/help/reference/terms_and_conditions.htm), so no values are taken |
| 11 | [Sulfides, Polysulfides, and Sulfanes, Ullmann's Encyclopedia of Industrial Chemistry](https://doi.org/10.1002/14356007.a25_443) | Scope pointer from #1707; not accessed for this brief | All rights reserved |

Library records used: `coverage.yaml`, `lci/mappings.yaml` and the folders of `sulfur-recovery-1`, `chlor-alkali-1`, `phosphorus-pentasulfide-1` and `sodium-sulfite-1`. Data under CC BY 4.0. The scope of the linked issues is taken from #1707 and existing briefs.
