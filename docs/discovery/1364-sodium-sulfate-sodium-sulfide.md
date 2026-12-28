# Sodium sulfate and sodium sulfide

**Discovery brief for [#1364](https://github.com/ChemE-as-Code/process-library/issues/1364)** (parent tracker [#306](https://github.com/ChemE-as-Code/process-library/issues/306), coverage tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174)). The issue covers two products, and this brief keeps them as two separate boundaries:

- **A. Sodium sulfate (Na2SO4), the reference case and first model:** anhydrous salt recovered from by-product Glauber's salt (Na2SO4·10H2O), with a viscose spin bath as the source.
- **B. Sodium sulfide (Na2S), the second case:** 60 wt% flakes made by reducing sodium sulfate with coal, then leaching and evaporating. Product A can be its feed.

This is an unreviewed brief. No process ID is reserved and maturity is unassessed. Numbers in parentheses such as (1) point to the source register. Values without a source are marked **ASSUMED** or left open.

## Route decision

### Sodium sulfate

| Route | Decision | Reason |
| --- | --- | --- |
| By-product Glauber's salt → anhydrous salt | **Reference case** | A host process in the library, `viscose-staple-1`, already crystallises the salt. The balance follows from the hydrate formula, without assuming a brine composition |
| Natural brine or mirabilite → Glauber's salt → anhydrous salt | Main variant | Natural salt was the larger world source in the last estimates found: about 4 Mt/a, against 1.5–2.0 Mt/a of by-product (1). Finishing is similar, but the front end depends on a brine analysis that is still open |
| Mannheim furnace, 2 NaCl + H2SO4 → Na2SO4 + 2 HCl | Variant | A joint process with hydrochloric acid. Per tonne of sulfate it takes 823 kg NaCl and 690 kg H2SO4 and gives 513 kg HCl (stoichiometry). The furnace is close to the one in the [potassium sulfate brief](1670-potassium-sulfate.md), so model it there first |
| Caustic soda + sulfuric acid | Not a production route to model | It consumes 563 kg NaOH per tonne. It exists only as the library's Tier 0 upper bound |

The choice of reference is about data and library fit, not market share: natural salt has the larger volume. The figures in (1) are more than 20 years old, so current shares are open.

### Sodium sulfide

| Route | Decision | Reason |
| --- | --- | --- |
| Sodium sulfate + coal, rotary furnace, leach, evaporate, flake | **Case B** | A patent gives the furnace charge, cycle and product analysis (2). It also uses product A |
| Sodium sulfate + hydrogen | Variant | Runs at about 700 °C without a melt and needs no leaching (3), but takes 103 kg H2 per tonne of Na2S (stoichiometry). Recent work describes it as still at laboratory stage (4), although a 1958 patent mentions commercial product (5). The present status is open |
| Hydrogen sulfide + caustic soda | Variant | Simple, but tied to an H2S source. See [below](#variant-hydrogen-sulfide-and-caustic-soda) |
| Methanol extraction of the crude melt | Specialty variant | Gives an iron-free anhydrous grade (5) |

## Overlap with the library

`coverage.yaml` has no entry for either product. `sodium-sulfate` is in the chemicals registry; sodium sulfide is not.

| Existing entry or issue | Relation to this brief |
| --- | --- |
| `viscose-staple-1` | **Proposed source for A.** It assumes 900 kg of sodium sulfate (anhydrous basis) crystallised for sale per tonne of fibre. Bath evaporation and crystallisation are inside its boundary, so A starts after them |
| `kraft-pulp-1` | Buys saltcake make-up, 3.28 kg Na2SO4 per air-dry tonne of pulp. Its white liquor contains Na2S, but that stays in the mill's own recovery cycle |
| `2-naphthol-1` | Buys anhydrous sulfate for the sulfonation, about 192 kg/t of product, and lists the missing supplier as a gap |
| `sodium-percarbonate-1` | Uses sulfate as a coating, 0.05 kg/kg (**ASSUMED** there) |
| `sodium-sulfite-1` | A separate sodium–sulfur salt. Its product carries some sulfate as an impurity and gives no sulfate supply |
| `phenylhydrazine-1`, `sebacic-acid-1` | Make sulfate as waste, mixed with sodium chloride or in an aqueous purge. Not a feed for A without purification |
| `chlorine-dioxide-1` | Makes an acid salt cake, Na3H(SO4)2, used inside the pulp mill |
| Tier 0 activity `sodium-sulfate-from-sulfuric-acid-and-caustic-soda` | The current stand-in. It calls itself an upper bound; A would replace it |
| [Hydrosulfide and polysulfide brief](1707-sodium-hydrosulfide-polysulfides.md) (#1707) | Leaves the sale of sodium sulfide to this issue. Its sulfide-fed variant could buy product B |
| [Potassium sulfate brief](1670-potassium-sulfate.md) (#1670) | Its glaserite variant consumes sodium sulfate |
| [#1248](https://github.com/ChemE-as-Code/process-library/issues/1248), [#1033](https://github.com/ChemE-as-Code/process-library/issues/1033) | Thiosulfate and sulfite as products; hydrogen sulfide supply |
| [#1250](https://github.com/ChemE-as-Code/process-library/issues/1250), [#1151](https://github.com/ChemE-as-Code/process-library/issues/1151) | Possible consumers of B: sulfur dyes and polyphenylene sulfide |

Library processes already buy sulfate, and none was found that buys sulfide. That is the main reason to model A first.

## Case A: anhydrous sodium sulfate

### Basis and boundary

| Item | Basis | Evidence |
| --- | --- | --- |
| Functional unit | 1 t anhydrous Na2SO4, bulk, at the gate | **ASSUMED**; the balance is on a 100% basis |
| Feed | Crude Glauber's salt from a viscose spin bath, with small amounts of sulfuric acid and zinc sulfate | (6), col. 1, lines 4–25 |
| Product limits | Purity, zinc, chloride, pH and particle size open | No openly reusable specification was found |
| Conversion route | Melt, neutralise, filter, evaporate and crystallise above the transition point, centrifuge, dry | (7), col. 1, lines 20–33 describes the melting and evaporation options; neutralisation is an option in (6), col. 5, lines 14–18 |
| Capacity, hours, site | Open | Set by the host plant |

**Inside:** receipt of crude salt, melting, neutralisation, zinc and insolubles removal, evaporative crystallisation, centrifuge, dryer, dust collection, storage and loading.

**Outside:** the viscose plant with its bath evaporation and Glauber's salt crystalliser, reagent manufacture, power and steam supply, distribution.

**Outlets:** water vapour or condensate, a mother-liquor purge with sodium sulfate, zinc-bearing filter solids, dryer exhaust with salt dust.

### Balance per tonne

Na2SO4·10H2O → Na2SO4 + 10 H2O

Molar masses follow the chemicals registry: Na2SO4 142.036, H2O 18.015, so 322.186 kg/kmol for the decahydrate, which holds 44.09 wt% salt.

- **Ideal:** pure dry feed, no losses.
- **Sensitivity (all ASSUMED):** 95% of the salt recovered, 3 wt% adhering water in the feed, and the lost salt leaving as a 31.2 wt% solution. That strength is the solubility quoted in (6), col. 4, lines 59–61. Acid, zinc and neutralisation reagents are left out.

| kg per t product | Ideal | Sensitivity |
| --- | ---: | ---: |
| **In:** crude Glauber's salt | 2268.3 | 2461.6 |
| of which adhering water | 0 | 73.8 |
| **Out:** Na2SO4 product | 1000.0 | 1000.0 |
| Na2SO4 in purge | 0 | 52.6 |
| Water in purge | 0 | 116.1 |
| Water evaporated | 1268.3 | 1292.9 |
| **Total out** | **2268.3** | **2461.6** |
| Sodium in / out | 323.7 / 323.7 | 340.8 / 323.7 + 17.0 |
| Sulfur in / out | 225.7 / 225.7 | 237.6 / 225.7 + 11.9 |

Both cases close; differences of 0.1 are rounding.

### Heat

From heats of formation at 25 °C (8, 9):

- Splitting the hydrate into solid salt and liquid water takes 81.9 kJ/mol, or **0.58 GJ/t**.
- Evaporating the 1268 kg of water takes 44.0 kJ/mol of water, or **3.10 GJ/t**.
- Together **3.68 GJ/t, or 1.02 kWh/kg**, for the ideal case with a single evaporation effect and no heat recovery.

The Tier 0 activity assumes 1.5 kWh/kg of heat, but for evaporating a neutralised solution, not for Glauber's salt. Multiple-effect evaporation or mechanical vapour recompression, both named in (7), would cut the steam a lot. Their steam or power use is open.

### Design points

- **Melting alone is not enough.** At the transition point of about 32.5 °C only about 16 of the 44 parts of salt in the hydrate separate as anhydrous solid; the rest stays dissolved ((6), col. 1, lines 26–44). That is 36%. Evaporation, salting-out or recycling has to recover the remainder.
- **Scaling.** Sodium sulfate becomes less soluble as it warms above the transition point, so it cakes on hot surfaces ((6), col. 2, lines 1–13). Forced circulation and a small temperature rise per pass are **ASSUMED** starting points.
- **Benchmarks for recovery.** The counter-current process in (6) reports about 85% or more (col. 4, lines 9–18). Salting out with sodium chloride gives about 90%, or 97% with extra salt, but leaves around 2% NaCl in the unwashed product ((10), p. 2, left col., lines 48–62 and right col., lines 4–6). The 95% used above needs a purge calculation.
- **Zinc and acid** set the purge and the filter duty. Their content in the crude salt is open.

## Case B: sodium sulfide flakes

### Basis and boundary

| Item | Basis | Evidence |
| --- | --- | --- |
| Functional unit | 1 t flakes with 60 wt% Na2S (600 kg Na2S), packed at the gate | 60% is the commercial grade described in (5), col. 1, lines 33–53. Always state results per tonne of contained Na2S as well |
| Feed | Saltcake, 95 wt% Na2SO4, and coal | (2), p. 1, right col., lines 24–26. Product A could replace the saltcake |
| Reduction | Batch rotary furnace with a direct burner and a slightly reducing gas, about 2 h per charge | (2), p. 1, right col., lines 18–34. About 1000 °C according to (3), col. 1, lines 6–9 |
| Leach liquor | 24 wt% Na2S | Lies in the usual 20–30 wt% range of (5), col. 2, line 70, and is the strength of its energy example |
| Carbonate, iron and thiosulfate limits | Open | No openly reusable specification was found |

**Inside:** feed handling, furnace and burner, sealed cooler, leaching and filtration, evaporator, flaker, packing, furnace gas cleaning, sulfide wastewater and vent treatment.

**Outside:** sulfate, coal and fuel supply, residue disposal, transport and use.

### Reactions and balance

- Main reaction: Na2SO4 + 2 C → Na2S + 2 CO2
- Sulfur loss, lumped by us: 2 Na2SO4 + C + CO2 → 2 Na2CO3 + 2 SO2

Molar masses (kg/kmol): Na2S 78.040, C 12.011, CO2 44.009, Na2CO3 105.988, SO2 64.058.

**Sensitivity assumptions (ASSUMED):** 95% of the sodium ends as Na2S and 5% as Na2CO3; 97% of both salts is recovered in the leach; all recovered carbonate stays in the flakes; no other by-products and no oxidation after the furnace. The 95% is guided by (2), which gives 95–96% as an achievable average (p. 2, right col., lines 73–76).

| kg per t flakes | Ideal | Sensitivity |
| --- | ---: | ---: |
| **In:** Na2SO4 (100%) | 1092.0 | 1185.1 |
| Carbon reacted | 184.7 | 192.9 |
| Water that stays in the flakes | 400.0 | 357.1 |
| **Total in** | **1676.7** | **1735.1** |
| **Out:** Na2S in flakes | 600.0 | 600.0 |
| Na2CO3 in flakes | 0 | 42.9 |
| Water in flakes | 400.0 | 357.1 |
| CO2 from the reactions | 676.7 | 688.5 |
| SO2 | 0 | 26.7 |
| Na2S and Na2CO3 left in the residue | 0 | 18.6 + 1.3 |
| **Total out** | **1676.7** | **1735.1** |

Element check of the sensitivity case, in kg:

| Element | In | Out |
| --- | ---: | --- |
| Sodium | 383.6 | 372.1 flakes + 11.5 residue = 383.6 |
| Sulfur | 267.5 | 246.5 flakes + 7.6 residue + 13.4 SO2 = 267.5 |
| Carbon | 192.9 | 187.9 CO2 + 5.0 carbonate = 192.9 |

Per tonne of contained Na2S, the ideal demand is 1820 kg Na2SO4 and 308 kg carbon, with 1128 kg of reaction CO2.

The table leaves out excess coal, saltcake impurities, ash, burner fuel, combustion air and wash water. It is a check of the chemistry, not a plant balance.

### Comparison with the patent charge

- **Coal.** Source (2) charges 2200 lb of coal per 6000 lb of saltcake. At that ratio the sensitivity case needs 1247 kg of 95% saltcake and **457 kg of coal** per tonne of flakes. The main reaction uses 190.4 kg of carbon, equal to about 42% of the coal mass, so much of the coal is excess, ash or volatiles. Coal analysis and burn-off are open. They decide the direct CO2, which will be higher than the table shows.
- **Residue.** The good run in (2) (Run I) contained 78.98% Na2S and, by difference, 17.7% coke and insolubles. That scales to about **139 kg of dry residue per tonne of flakes**, before the unleached salts and retained water.
- **Added sulfur.** Source (2) adds 50 lb of sulfur per charge to replace SO2 losses, about 10 kg per tonne of flakes. The modelled SO2 loss contains 13.4 kg of sulfur, so the assumption is of the right size. The addition is not in the balance.
- **A definition to check.** Source (2) defines conversion as sulfide sulfur over total sulfur in the product (p. 2, left col., lines 15–18) and reports 96.66% and 93.32% for its two runs. Recalculating from its analyses gives about 99.0% and 95.3% on sulfur, but 97.1% and 92.7% on sodium (polysulfide taken as Na2S4, **ASSUMED**). The sodium basis fits better, so this brief applies the yield to sodium.

### Heat

- **Reduction:** +235 kJ/mol at 25 °C (8, 9). That is 3.01 GJ per tonne of Na2S, or **1.86 GJ per tonne of flakes** in the sensitivity case. Heating and melting the charge, flue gas and wall losses come on top. Burner fuel is open and may dominate the footprint.
- **Evaporation:** reaching 60 wt% from 24 wt% liquor removes about 1500 kg of water per tonne of flakes. The example in (5), col. 3, lines 1–6 scales to **3.4 GJ per tonne**. Our estimate with the latent heat at 25 °C is 3.7 GJ. Both assume a single effect and ignore the heat of solution.

### Design points

- **Furnace life.** The sulfide melt attacks the lining ((3), col. 1, lines 15–19), and sulfate–sulfide mixtures melt at about 620–750 °C, well below either salt (lines 36–40).
- **Re-oxidation.** Hot dry product turns back to sulfate in air. Source (2) cools it in a sealed cooler to below 400 °F (about 200 °C) and discharges it straight into the leach tank (p. 2, left col., line 58 to right col., line 9).
- **Carbonate.** Barium sulfide in the leach tank precipitates carbonate and sulfate ((2), p. 2, right col., lines 26–43). It adds a barium residue, so it is an option here, not part of the base case.
- **Evaporator materials.** Concentrating to 60% needs special alloys or accepts heavy wear ((5), col. 1, lines 50–54).

## Variant: hydrogen sulfide and caustic soda

H2S + 2 NaOH → Na2S + 2 H2O

One tonne of 60 wt% flakes ideally needs 262 kg H2S and 615 kg NaOH. With 50 wt% caustic the solution reaches 40.2 wt% Na2S, and 492 kg of water must still be evaporated. With 32 wt% caustic these become 27.5 wt% and 1184 kg.

The route avoids the furnace, its CO2 and the solid residue. In return it carries the burden of caustic soda and needs concentrated H2S that is low in CO2. The hydrosulfide brief covers the same absorber, so this route should share its design. Choose it over case B only where an H2S source exists.

## Allocation and the link between A and B

- **Source of the crude salt.** `viscose-staple-1` lists sodium sulfate as a co-product, subject to purity and market confirmation. If the crude salt is a co-product, viscose burdens are allocated to it by the [system model](../system-model.md). If it is a waste recovered from the host, it enters A without burden. The brief does not choose; the decision must be the same in both process folders.
- **Mannheim variant.** Sulfate and hydrochloric acid need an allocation decision, as in the potassium sulfate brief.
- **Scale of the link.** The 900 kg of sulfate crystallised per tonne of viscose fibre gives 855 kg of product A at the 95% recovery of the case A sensitivity. At the 1185.1 kg per tonne of flakes of the case B sensitivity, that makes about 0.72 t of flakes.
- **Use of A in B.** B does not need to be crystallised to a high-grade salt first. A crude dry salt cake may do, if its zinc and chloride are acceptable. This is open.

## Hazards and emissions

- **Hydrogen sulfide is the critical hazard of B.** Acid converts sulfide to H2S, a toxic (2.3) and flammable (2.1) gas under US transport rules (11). Complete acidification of 1 t of flakes would release 262 kg (stoichiometry). Keep acids and acidic drains apart from sulfide, and provide fixed detection and scrubbed vents.
- **Self-heating and corrosion.** US transport rules class anhydrous sodium sulfide, or product with less than 30% water of crystallisation, as spontaneously combustible (4.2, UN1385), and product with at least 30% as corrosive (8, UN1849) (11). The 60 wt% flakes hold 36–40% water in the balance above, so drying during storage matters.
- **Furnace of B.** Hot corrosive melt, carbon monoxide in the reducing gas, SO2, dust and fuel CO2. Emission factors are open.
- **Sulfide wastewater.** Leach-residue washings and spills need oxidation or another treatment before discharge. Oxidant demand and limits are open.
- **Case A** has low chemical hazard. Its issues are salt dust, zinc-bearing solids, dissolved sulfate in the purge and acid in the crude feed.

## Still to be sourced before a dataset

| Case | Missing item |
| --- | --- |
| A | Crude Glauber's salt analysis: adhering water, acid, zinc, organics |
| A | Purge ratio needed for a stated product grade, and real salt recovery |
| A | Steam and power of the evaporator, centrifuge and dryer |
| A | Openly reusable product specification, and current market shares of by-product and natural salt |
| A | Solubility data in the Na2SO4–H2SO4–ZnSO4–H2O system, for an electrolyte model |
| B | Furnace fuel, coal analysis, coal burn-off and flue gas composition |
| B | Leach recovery, wash water, residue composition and disposal route |
| B | Evaporator and flaker duties, and materials |
| B | Specification for carbonate, thiosulfate and iron |
| B | Evidence of a present-day coal-based plant and of its yield. (2) and (5) date from 1944 and 1958 |
| Both | Capacity, operating hours, geography and the allocation decision |

## Next deliverable

A block flow diagram and component balance for case A, attached to the `viscose-staple-1` crude salt stream, after a reviewer accepts the route and the allocation decision. Case B follows as its own process, with its own functional unit. No 3D work is proposed.

## Source register

**Numerical sources**

| No. | Source | Used for | Licence or reuse basis |
| --- | --- | --- | --- |
| 1 | U.S. Geological Survey, [Mineral Commodity Summaries 2003, Sodium Sulfate](https://web.archive.org/web/2008id_/http://minerals.usgs.gov/minerals/pubs/commodity/sodium_sulfate/620303.pdf), pp. 156–157. Archive copy read | World production estimates, p. 157. The [2005 edition](https://web.archive.org/web/2008id_/http://minerals.usgs.gov/minerals/pubs/commodity/sodium_sulfate/nasulmcs05.pdf), p. 155, repeats them | US government work, public domain |
| 2 | Du Pont, [US 2,344,104 A, Manufacture of sodium sulphide](https://patents.google.com/patent/US2344104A/en), 1944. Read in full on the page scan | Furnace charge, cycle, product analysis | Patent note |
| 3 | BASF, [US 2,690,958 A, Production of sodium sulfide from sodium sulfate](https://patents.google.com/patent/US2690958A/en), 1954. Page scan read | Temperatures, lining attack, hydrogen route | Patent note |
| 4 | F. He et al., H2 Reduction of Na2SO4 to Na2S Based on Dilute-Phase Fluidization, Processes 2024, 12, 776, [doi:10.3390/pr12040776](https://doi.org/10.3390/pr12040776). Abstract and introduction read | Status of the hydrogen route | CC BY 4.0 |
| 5 | Bayer, [US 2,838,374 A, Process for the production of sodium sulphide](https://patents.google.com/patent/US2838374A/en), 1958. Page scan read | 60% grade, liquor strength, evaporation heat, methanol route | Patent note |
| 6 | Courtaulds, [US 2,592,139 A, Continuous process for the production of anhydrous Glauber's salt](https://patents.google.com/patent/US2592139A/en), 1952. Cols. 1–5 read on the page scan | Viscose source, melting yield, scaling, solubility | Patent note |
| 7 | [US 5,529,764 A, Co-production of potassium sulfate and sodium sulfate](https://patents.google.com/patent/US5529764A/en), 1996. Cols. 1–2 read on the page scan | Conventional finishing routes | Patent note |
| 8 | National Bureau of Standards, [Technical Note 270-8](https://nvlpubs.nist.gov/nistpubs/Legacy/TN/nbstechnicalnote270-8.pdf), Table 99, pp. 30–32 | Heats of formation (kcal/mol): Na2S −87.2, Na2SO4 −331.52, Na2SO4·10H2O −1034.24 | US government work |
| 9 | National Bureau of Standards, [Technical Note 270-3](https://nvlpubs.nist.gov/nistpubs/Legacy/TN/nbstechnicalnote270-3.pdf), pp. 13 and 106 | Heats of formation (kcal/mol): H2O liquid −68.315, H2O gas −57.796, CO2 −94.051 | US government work |
| 10 | American Viscose, [US 2,374,004 A, Glauber's salt conversion](https://patents.google.com/patent/US2374004A/en), 1945. Pp. 1–2 read, p. 2 on the page scan | Salting-out yields | Patent note |
| 11 | [49 CFR 172.101](https://www.ecfr.gov/current/title-49/subtitle-B/chapter-I/subchapter-C/part-172/subpart-B/section-172.101), hazardous materials table, read through the eCFR | Transport classes | US government work |

Heats are converted with 4.184 kJ/kcal.

Patent note: the [USPTO terms of use](https://www.uspto.gov/terms-use-uspto-websites) state that the text of a US patent is typically not subject to copyright restrictions, except where it carries a notice under 37 CFR 1.71(d). No such notice was seen in the parts read. Only facts are used, in our own words. This concerns copyright, not freedom to operate.

**Route pointers (not read for this brief, no values used)**

- Kirk-Othmer Encyclopedia of Chemical Technology, [Sodium Sulfates and Sulfides](https://doi.org/10.1002/0471238961), named in #1364.
- Ullmann's Encyclopedia of Industrial Chemistry: [Sodium Sulfates](https://doi.org/10.1002/14356007.a24_355), [Sulfides, Polysulfides, and Sulfanes](https://doi.org/10.1002/14356007.a25_443) and [Hydrochloric Acid](https://doi.org/10.1002/14356007.a13_283). Scope notes are in the comments of #1364.

**Library records used:** `coverage.yaml`, `chemicals/chemicals.yaml`, `lci/open/chemicals-feeds-w7.yaml`, the process folders named in the overlap table and the two linked briefs. Data under CC BY 4.0.
