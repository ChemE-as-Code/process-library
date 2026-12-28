# Calcium chloride from natural brine

**First model proposed for [#741](https://github.com/ChemE-as-Code/process-library/issues/741)** (tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174)): a natural calcium–magnesium chloride brine is freed of magnesium with lime, concentrated until sodium chloride crystallises, and sold as solution or finished as flakes or anhydrous product. Recovery from Solvay (ammonia-soda) liquor and dedicated production from limestone and hydrochloric acid stay as variants. All results are per tonne of 100% CaCl2. Candidate name `calcium-chloride-1`; no process ID is reserved. This is an unreviewed brief: maturity is unassessed, and the feed brine, capacity and grade split await agreement. Numbers in parentheses such as (1) point to the source register, which also states the reuse terms. Every design value without a source is **ASSUMED** or left **OPEN**.

## Route choice and variants

Natural brines and the Solvay process supplied over 90% of calcium chloride as of 2003 (2, p. 14).

| Route | What the sources show | Decision |
| --- | --- | --- |
| Natural brine, magnesium removed inside the plant | Seven US plants in the early 1980s: four in California, three in Michigan. Brine gave 71.6% of the 735,700 t made in the US in 1980 (3, p. 431). A plant brine analysis and waste loads are public (1, p. V-53) | **Selected**: operating precedent, a feed analysis and a complete flowsheet |
| Brine already depleted of magnesium | From the early 2000s the Ludington plant in Michigan bought the brine left after a neighbour's magnesium hydroxide recovery (2, p. 26). It is the present form of the same route | Variant of the selected case: move the feed gate to after the magnesium filter. Closest match to the "recovered brine" of the issue |
| Solvay distiller liquor | One US soda ash plant recovered about 21% of the calcium chloride in its waste, limited by the market (1, p. V-111). A British patent holder describes this liquor as the usual starting point (4, col. 1 l. 6–9) | Variant, as an add-on to `soda-ash-1`. It is dilute, so it carries by far the largest evaporation load |
| Limestone and hydrochloric acid | Described in a Dow patent (5); used at Kokkola, Finland, according to the operator as cited in 2 (p. 20) | Variant, the **dedicated** route. The liquor leaves the reactor at sales strength, but all the chloride must be bought as acid |

Recovered and dedicated production differ mainly in where the burden sits: in evaporation for the brines, in the acid for limestone. The balances below show this in numbers.

## Product basis and grades

**Functional unit:** 1 t of CaCl2, counted as 100%, at the plant gate, with the grade stated. Product mass is 1000 / *w*, where *w* is the CaCl2 mass fraction. The water column treats everything that is not CaCl2 as water, so it is an upper limit for a product with impurities.

| Grade | CaCl2, wt% | Product, kg per t CaCl2 | Water in it, kg | Source of the strength |
| --- | ---: | ---: | ---: | --- |
| Solution, low end | 32 | 3125.0 | 2125.0 | 2, p. 16: sold at 32–45% |
| Solution | 36 | 2777.8 | 1777.8 | Inside the same range |
| **Solution, reference** | **38** | **2631.6** | **1631.6** | 1, Fig. 44, p. V-52 |
| Solution, high end | 45 | 2222.2 | 1222.2 | 2, p. 16 |
| Dihydrate, pure | 75.49 | 1324.6 | 324.6 | Calculated from the formula |
| **Flakes, reference** | **77** | **1298.7** | **298.7** | 6, col. 1 l. 39–49; Type 1 minimum in 6, col. 3 |
| **Anhydrous, reference** | **94** | **1063.8** | **63.8** | Type 2 minimum in 6, col. 3; dryer product in 2, p. 18 |
| Anhydrous, high strength | 97 | 1030.9 | 30.9 | **ASSUMED**: upper end of the requested 94–97% range; no source with this assay was found |

Flakes at 77% hold slightly less water than the pure dihydrate. "Anhydrous" is a trade name for the 94% grade: up to 6% is water and salts.

**Moisture is not assay.** The strengths above are CaCl2 assays: the mass fraction of CaCl2 in the product as sold. Reference 6 (col. 4 l. 56–59) calls a product anhydrous when it holds at most 2% *moisture*. That limits the water only and says nothing about salts, so it does not imply 98% CaCl2:

- A product with 1% water and 5% sodium chloride meets the moisture limit, but its assay is 94%.
- A 97% product whose other 3% is all water misses the moisture limit. It needs at least 1% of salts in place of water to meet it.

The conversion to 100% CaCl2 therefore always uses the assay. A specification needs both numbers; the moisture of the reference grades is **OPEN**.

**Purity limits**

| Limit | Flakes, Type 1 | Anhydrous, Type 2 | Food additive E 509 |
| --- | --- | --- | --- |
| CaCl2 assay | At least 77%, product as sold | At least 94%, product as sold | At least 93% on the anhydrous basis, so after the water is subtracted |
| Alkali chlorides, as NaCl | At most 2% | At most 5% | Together with magnesium: at most 5% as sulfates, dried basis |
| Magnesium, as MgCl2 | At most 0.5% | At most 0.5% | See the row above |
| Other, without water | At most 1% | At most 1% | Fluoride at most 40 mg/kg, lead at most 2 mg/kg |

Type 1 and Type 2 are the limits of ASTM D98-48 as quoted in 6 (col. 3). That edition is old, and the current standard was not read: **OPEN**. The E 509 limits are EU law (7). In the US, food-grade product may come from the Solvay process, natural brine or other salts (8, paragraph a); the assay there refers to the Food Chemicals Codex, which was not read.

## Proposed basis and battery limits

| Item | Basis | Evidence |
| --- | --- | --- |
| Feed brine, wt% | CaCl2 19.3, MgCl2 3.1, NaCl 4.9, KCl 1.4, bromides 0.25, other minerals 0.5, water 70.55 by difference | Sourced: 1, p. V-53. Reference 3 (p. 432) repeats it with 70.8% water, which adds up to 100.25% |
| Capacity | 450 t/d of product | Sourced: US plant 185 in 1973 (1, p. VIII-75); its product strength is not stated. As a design basis **ASSUMED** |
| Operating time, site | Not set | **OPEN** |
| Magnesium removal | Slaked lime, stoichiometric, complete | Reagent sourced (9, p. 1 l. 61–68); dose and conversion **ASSUMED** |
| Concentration | Multiple effect to 45%, single effect to 73% | Triple effect to 40–50%, then single effect: 2, p. 18; three effects also at plant 166 (1, Fig. 56). Liquor of about 73% to the flaker: 6, col. 1 l. 42–45. The switch at 45% is **ASSUMED** |
| Flaking and drying | Cooled drum, then a dryer heated with flue gas or hot air | Sourced: 2, pp. 16 and 18; 4, col. 1 |
| Anhydrous product | Further drying of the hydrate to 94% | Gas-fired dryers for 78% and for 94% product, both fed from the flakers, at US plant 166: 1, Fig. 56. Spraying on a recycled bed is the alternative (6, col. 1 l. 50–55) |
| Included | Brine handling, lime slurry, magnesium hydroxide filter, evaporators, salt centrifuge, flaker, dryer, dust scrubber, storage and packing | Units sourced from 1 (Fig. 44) and 2 (p. 16); lime slurry and storage **ASSUMED** |
| Excluded | Brine wells, bromine and iodine recovery, lime making, processing of magnesium hydroxide and salt after the gate, distribution, use | **ASSUMED** |
| Reinjection of purge and dissolved salt | Practised in Michigan (2, pp. 16 and 26) | Whether it lies inside the gate is **OPEN** |

**First flowsheet.** Brine from bromine recovery → lime reactor → thickener and filter (magnesium hydroxide out) → multiple-effect evaporator → salt centrifuge (sodium chloride out) → **solution to sale**, or → single-effect evaporator → flaker → dryer → **flakes**, or → second drying stage → **anhydrous**. The three grades share everything up to the salt centrifuge, so the finishing steps should be separate sections with their own heat demand.

The order of steps differs between sources. Figure 44 of 1 takes magnesium out before the first evaporator and purifies once more after the salt. The text of the same report puts purification after the first evaporation.

## Stoichiometric balance per tonne

MgCl2 + Ca(OH)2 → CaCl2 + Mg(OH)2

Atomic masses (kg/kmol) are those of the MIT-licensed `chemicals` library (10): H 1.00794, C 12.0107, O 15.9994, Mg 24.305, Cl 35.453, Ca 40.078, Na 22.98977, K 39.0983.

1. CaCl2 formed per kg of brine: 0.031 / 95.211 × 110.984 = 0.036136 kg.
2. CaCl2 available per kg of brine: 0.193 + 0.036136 = 0.229136 kg. Brine per tonne: 1000 / 0.229136 = 4364.229 kg.
3. Magnesium: 4364.229 × 0.031 / 95.211 = 1.42096 kmol.
4. Lime: 1.42096 × 74.0927 = 105.283 kg Ca(OH)2. Hydroxide: 1.42096 × 58.3197 = 82.870 kg.

| Component | Molar mass, kg/kmol | In, kg | Out, kg |
| --- | ---: | ---: | ---: |
| CaCl2 | 110.9840 | 842.296 | 1000.000 |
| MgCl2 | 95.2110 | 135.291 | 0.000 |
| Ca(OH)2 | 74.0927 | 105.283 | 0.000 |
| Mg(OH)2 | 58.3197 | 0.000 | 82.870 |
| NaCl | 58.4428 | 213.847 | 213.847 |
| KCl | 74.5513 | 61.099 | 61.099 |
| Bromides | – | 10.911 | 10.911 |
| Other minerals | – | 21.821 | 21.821 |
| Water | 18.0153 | 3078.963 | 3078.963 |
| **Total** | | **4469.511** | **4469.511** |

Closure residual: **0.000 kg** at the displayed precision, from unrounded values. **ASSUMED**: no loss of calcium chloride, no excess lime, dry lime without its slurry water, and complete separation of all other salts. This checks the stoichiometry only.

**What follows from it:**

- The lime reaction supplies 15.8% of the calcium chloride. Leaving magnesium in would lose this and break the 0.5% limit.
- With slaked dolomitic lime, as used at Ludington (2, p. 16), the same calcium enters with 1.42 kmol more Mg(OH)2. The hydroxide output doubles to 165.7 kg.
- After magnesium removal, the brine holds 23.0% CaCl2, before slurry water and with bromides and other minerals removed. Reference 2 (p. 16) reports 24–25% at the evaporator inlet for a different brine.
- Type 1 flakes may hold 26.0 kg of alkali chlorides as NaCl per tonne of CaCl2. The brine brings 261.7 kg on that basis, so at least 90% must leave. Type 2 needs at least 80%, and magnesium removal for Type 1 at least 95%.
- **Potassium is the difficult one.** If all 61.1 kg of KCl stayed with the product, it would count as 71.4 kg of sulfate, or 6.7% of the dried salts. That exceeds the 5% limit of E 509 with no sodium or magnesium at all. A purge or a potassium outlet is needed for food grade and for flakes.

**Losses.** Plant 185 lost 29.7 kg of CaCl2 per tonne of product in 1973, nearly all from the evaporators (1, p. V-53). Applied to this balance, brine use rises from 4,364 to about 4,494 kg/t. By 1983 the condensate was recycled and that plant discharged only cooling water (3, p. 433).

### Limestone and hydrochloric acid, for comparison

CaCO3 + 2 HCl → CaCl2 + CO2 + H2O

Per tonne of CaCl2: 901.814 kg CaCO3 and 657.049 kg HCl give 1000.000 kg CaCl2, 396.539 kg CO2 and 162.323 kg water. In 1558.862 kg, out 1558.862 kg, residual **0.000 kg**. No excess and pure limestone are **ASSUMED**.

With the 33 wt% acid of `hydrogen-chloride-1`, 1,334 kg of water enters with the HCl. The liquor then holds 1,496 kg of water and 40.1% CaCl2. This lies inside the 28–45% that 5 reports at the reactor outlet (col. 3 l. 53–57).

## Evaporation load per grade

Water to remove = water in the feed liquor − water left in the product, both per tonne of CaCl2.

| Feed liquor | Water in the feed, kg | To 38% solution | To 77% flakes | To 94% anhydrous | To 97% anhydrous |
| --- | ---: | ---: | ---: | ---: | ---: |
| Natural brine after magnesium removal | 3,079 | 1,447 | 2,780 | 3,015 | 3,048 |
| Solvay liquor of `soda-ash-1` (9.31% CaCl2, 85.96% water) | 9,232 | 7,600 | 8,933 | 9,168 | 9,201 |
| Limestone with 33 wt% acid | 1,496 | None; 135 kg to add | 1,198 | 1,433 | 1,465 |

Worked example for flakes from brine: 3078.963 − (1000 / 0.77 − 1000) = 3078.963 − 298.701 = 2780.262 kg.

- **The grade decides the load.** From brine, flakes need 1.9 times the evaporation of the solution. One figure for "calcium chloride" would hide this.
- The last step from flakes to anhydrous is only 235 kg of water to 94%, or 268 kg to 97%, but it is bound as hydrate and needs hot gas instead of multiple-effect steam.
- Lime added as a 20 wt% slurry (**ASSUMED**) would bring another 421 kg of water per tonne. Slaking in recycled brine avoids most of it.

### Heat estimate

All of this is **ASSUMED** except the latent heat of 2.256 MJ/kg for water at 100 °C, calculated with 10. The steam economy is 2.5 kg of water per kg of steam up to 45%, and 1.0 above. Preheating, boiling-point elevation, dryer losses and the enthalpy changes of concentration and crystallisation are left out. These are screening figures, not dryer or evaporator duties.

| Grade, from natural brine | Water evaporated in multiple effect, kg | Water evaporated above 45%, kg | Heat, MJ per kg CaCl2 | kWh per kg CaCl2 |
| --- | ---: | ---: | ---: | ---: |
| 38% solution | 1,447 | 0 | 1.3 | 0.36 |
| 77% flakes | 1,857 | 924 | 3.8 | 1.04 |
| 94% anhydrous | 1,857 | 1,158 | 4.3 | 1.19 |
| 97% anhydrous | 1,857 | 1,191 | 4.4 | 1.21 |

The same assumptions give 9.3 MJ/kg for flakes from the Solvay liquor and 2.3 MJ/kg from the limestone liquor. The second figure leaves out the energy to make the acid.

**Two checks from the literature:**

- For a Solvay plant, 1 (p. VIII-85) estimates 315,000 × 10⁶ kcal/a for calcium chloride recovery with deep-well disposal, and 12,500 × 10⁶ kcal/a for disposal alone. Table 77 (p. VIII-86) values the recovered product at $8.28 million at $44/t, which is about 188,000 t/a. The difference is 6.7 MJ per kg of product (calculated). This is below the 9.3 MJ/kg above, but of the same order. The product strength and the liquor strength are not stated.
- Drying 70% solid to 75% takes at least 65 kcal per kg of 75% product, and hot-air drying uses far more in practice (4, col. 2 l. 5–20). That is 0.36 MJ per kg of CaCl2 (calculated).

**Heat of dissolution: a reference value, not an extra duty.** The standard enthalpy of dissolution is −81.7 kJ/mol, or −0.74 MJ per kg of CaCl2, from formation enthalpies of −795.4 kJ/mol for the solid (10) and −877.1 kJ/mol for the solution (`soda-ash-1`). It applies to anhydrous salt dissolving in a very large amount of water at 25 °C. The process starts from a concentrated liquor, works hot and passes through hydrates, so this value must not be added to the latent heat as a drying duty.

The correction can even have the opposite sign. Crystallising the dihydrate from hot liquor of about 72% CaCl2 releases enough heat to evaporate the remaining water, so solid of 75 to 76% forms without added heat in the ideal case (4, col. 2 l. 42 to col. 3 l. 6 and col. 3 l. 38–67). Removing the hydrate water beyond that point does take heat. The net duty of each step is **OPEN**: it needs an enthalpy balance between the actual liquor (strength and temperature) and the actual solid (hydrate state and temperature).

## Overlap with the library

`coverage.yaml` has no entry for calcium chloride and no process sells it. `lci/open/coverage/candidates.yaml` ranks it 684, with ASSUMED volume and intensity.

| Existing entry | Relation to this brief |
| --- | --- |
| `calcium-chloride-limestone-hydrochloric-acid` in `lci/open/chemicals-feeds-c1.yaml` | **The present inventory.** A Tier-0 estimate for anhydrous product by the dedicated route |
| `calcium-chloride` in `lci/mappings.yaml` | Links the open profile to that estimate |
| `iodomethane-1` (`consumable:calcium-chloride`) | **Consumer.** Anhydrous product as drying agent |
| `ziegler-natta-catalyst` and `polypropylene-catalyst-system` in `lci/mappings.yaml` | **Consumers by analogy.** They count a magnesium chloride support as calcium chloride. A brine-based inventory would make that analogy weaker, because it rests on the carbonate-plus-acid route |
| `soda-ash-1` | **Feed of the Solvay variant.** Its distiller waste carries 1.04 t of CaCl2 per tonne of soda ash, now sent to ponds. Its CaCl2 to NaCl ratio is 2.6; plant 166 had about 1.4 (1, p. V-113), so real liquors may bring more salt |
| `soda-ash-trona-1` | Comparison: soda ash without this by-product |
| `hydrated-lime-1`, `lime-1` | **Feed.** Hydrated lime with 96.9 wt% Ca(OH)2 for magnesium removal |
| `hydrogen-chloride-1`, `chlor-alkali-1` | **Feed of the dedicated variant.** 33 wt% acid, and the chlorine behind it. `chlor-alkali-1` could also take the recovered salt after purification |
| `bromine-1` | **Neighbour.** Its reinjected tail brine holds about 8.2 wt% CaCl2, with a different salt mix from the reference brine |
| `propylene-oxide-1` | Comparison: its Tier-0 chlorohydrin route makes a dilute calcium chloride effluent, 1.91 t in about 40 t per tonne |
| `magnesium-hydroxide-magnesia-hydration` in `lci/open/inorganics-gases-fertilisers.yaml` | Possible substitute for the hydroxide co-product; it is a different route |

**What a process would change in the Tier-0 estimate**

| Tier-0 item, per kg | Finding here |
| --- | --- |
| Limestone 0.90182 kg, HCl 0.65704 kg, CO2 0.39656 kg | Confirmed by the balance above for the dedicated route. With brine, all three disappear and lime, brine and co-products take their place. The lime brings its own kiln CO2, stoichiometrically 63 g/kg |
| Steam heat 1.0 kWh | Evaporating all 1,496 kg of water in a single effect takes 0.94 kWh/kg of latent heat. The assumed value is of the same size, so it is plausible for anhydrous product from 33% acid; concentration and hydrate enthalpies, reaction heat and dryer losses are not in this comparison. It is far too high for a solution, which needs no evaporation |
| Electricity 0.1 kWh | Still without a source |
| One product, anhydrous | Three grades should be separate products, each per kg of CaCl2 |
| Route | The estimate represents the dedicated route. The brine and Solvay routes supplied most of the market in 2003 (2, p. 14) |

## Open points

**Energy.** No measured steam, fuel or power use for the brine route was found with open terms. The estimate needs boiling-point elevation, which limits the number of effects at 40–50%, enthalpies of concentrated liquor and hydrates, and a real dryer balance.

**Allocation.** The brine route yields 82.9 kg of magnesium hydroxide and up to 214 kg of salt per tonne, and shares its wells with bromine. For the Solvay variant, the choice is between a burden-free waste liquor with recovery steam only, and a share of the soda ash burden. Neither is decided. The avoided discharge of chloride also needs a rule.

**Brine impurities and purge.** The fate of potassium, bromide and "other minerals" is not described. Plant 185 separated 155.5 kg of sodium and potassium chloride per tonne of product (1, p. V-53), against 275 kg in this balance; the product basis and earlier removal may explain the gap. A purge loses calcium chloride and must be sized.

**Phase equilibrium.** The salt centrifuge depends on the solubility of NaCl and KCl in strong CaCl2 solution. One indication: at 35% CaCl2, about 1% sodium chloride stays dissolved in a Californian brine (2, p. 17). The model needs an electrolyte method for Na–K–Mg–Ca–Cl up to 73%, and the hydrate transitions. Data with open terms are still to be found.

**Age of the plant data.** The brine analysis, waste loads and capacity are from 1973. They come from a draft contractor's report that EPA marked as not reviewed and not an official publication. The later EPA document (3) repeats the brine analysis.

**Capacity.** 450 t/d is one historical plant. For scale, `soda-ash-1` at 1,000 t/d sends about 1,040 t/d of CaCl2 to waste.

**Hazards and materials. Not assessed.** Points to resolve: hot concentrated chloride and stress corrosion, hydrogen chloride from magnesium chloride left in hot brine (9, p. 1 l. 74–83), heat released when the product dissolves, carbon dioxide and foam in the limestone reactor, and leaks of brine to groundwater.

## Next deliverable

A block flow diagram with separate concentration, flaking and anhydrous sections, and a component balance that closes on calcium, magnesium, sodium, potassium and water, with a purge that meets the Type 1 limits. Before that, agree on the feed gate (raw or magnesium-depleted brine), the capacity and the treatment of the co-products. No 3D work is proposed.

## Source register

**Numerical sources**

1. General Technologies Corporation for the US Environmental Protection Agency, [Development Document for Effluent Limitations Guidelines and Standards of Performance: Inorganic Chemicals, Alkali and Chlorine Industries](https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=91022TYE.TXT), EPA 440/R-73-001, draft contractor's report, June 1973. Read in the scan: Fig. 44 (p. V-52), sections 3.2.1 and 3.2.1.1 (p. V-53), Fig. 56 (the page after V-111), Table 31 (p. V-113), section 1.5.2.4 (p. VIII-75), p. VIII-85 and Table 77 (p. VIII-86); section 3.4.1.5 (p. V-111) in the text version. No copyright notice was seen in the parts read. Only facts are used; reuse terms of the contractor's text were not confirmed.
2. Organic Materials Review Institute for the US Department of Agriculture, [Technical Evaluation Report: Calcium Chloride, Handling/Processing](https://www.ams.usda.gov/sites/default/files/media/2024TechnicalReportCalciumChlorideHandling.pdf), 19 April 2024. Read: evaluation question 1 (pp. 14–20) and the environmental section on manufacture (pp. 26–27); page numbers are those printed in the footer. It relies largely on Garrett (13). Only facts are used; reuse terms were not confirmed.
3. US Environmental Protection Agency, [Development Document for Effluent Limitations Guidelines and Standards for the Inorganic Chemicals Manufacturing Point Source Category (Phase II)](https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=000015DT.TXT). Read: calcium chloride section, pp. 431–434. US government work.
4. Hedley (Imperial Chemical Industries), [US 2,556,184, Anhydrous calcium chloride process](https://patents.google.com/patent/US2556184A/en), 1951. Columns 1 to 4 read in the scan. Reuse: see the patent note.
5. Krohn, Heidner, Pittman and Roberts (Dow Chemical), [US 4,704,265, Process for the manufacture of calcium chloride](https://patents.google.com/patent/US4704265A/en), 1987. Columns 1 to 4 read in the scan. Reuse: see the patent note.
6. Bowden and Terry (Wyandotte Chemicals), [US 3,339,618, Process for preparing powder and granular calcium chloride products](https://patents.google.com/patent/US3339618A/en), 1967. Columns 1 to 4 read in the scan. Reuse: see the patent note.
7. European Commission, [Regulation (EU) No 231/2012](https://eur-lex.europa.eu/eli/reg/2012/231/oj), Annex, entry E 509. Text as adopted in 2012, read in the copy at [legislation.gov.uk](https://www.legislation.gov.uk/eur/2012/231/annex/adopted); later amendments were not checked. Reuse with acknowledgement under [Commission Decision 2011/833/EU](https://eur-lex.europa.eu/eli/dec/2011/833/oj); the copy is under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/).
8. US Food and Drug Administration, [21 CFR 184.1193, Calcium chloride](https://www.ecfr.gov/current/title-21/section-184.1193), text of 1 January 2025. US federal regulation, public domain.
9. Martin (Texaco Salt Products), [US 1,875,070, Process of preparing calcium chloride](https://patents.google.com/patent/US1875070A/en), 1932. Page 1 read in the scan. Reuse: see the patent note.
10. C. Bell and contributors, [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2: `elements.periodic_table`, `iapws.iapws95_properties` for the latent heat and `reaction.Hfs` for solid calcium chloride. [MIT licence](https://github.com/CalebBell/chemicals/blob/master/LICENSE.txt).
11. Library records at the time of writing: `coverage.yaml`, `lci/open/`, `lci/mappings.yaml` and the process folders named above. Data under CC BY 4.0. The Solvay liquor is stream S24 of `soda-ash-1`, whose composition is itself assumed there.

Patent note: the [USPTO terms of use](https://www.uspto.gov/terms-use-uspto-websites) state that the text of a US patent is typically not subject to copyright restrictions, except where it carries a notice under 37 CFR 1.71(d). No such notice was seen in the parts read. By their dates, all patents listed here are past their term.

**Scope pointers, not used for values**

12. [Calcium Chloride, Ullmann's Encyclopedia of Industrial Chemistry](https://doi.org/10.1002/14356007.a04_547), the discovery source named in #741. All rights reserved; not accessed for this brief.
13. Garrett, *Handbook of Lithium and Natural Calcium Chloride*, 2004. All rights reserved; not accessed. Its facts reach this brief only through 2.
14. [40 CFR part 415, subpart D](https://www.ecfr.gov/current/title-40/part-415/subpart-D), US effluent limits for calcium chloride by brine extraction. Public domain. Relevant once the purge is defined.
