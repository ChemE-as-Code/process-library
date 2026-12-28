# Sodium hydroxymethanesulfinate, its zinc salt, and thiourea dioxide

**First model proposed for [#1689](https://github.com/ChemE-as-Code/process-library/issues/1689)**: technical sodium hydroxymethanesulfinate dihydrate (rongalite, HOCH2SO2Na·2H2O), made in batches from zinc dust, sulfur dioxide, formaldehyde and caustic soda. The basic zinc salt and thiourea dioxide (formamidinesulfinic acid) are named variants with their own boundaries.

This is an unreviewed brief. No process ID is reserved, maturity is unassessed, and grade and capacity await agreement. Numbers in parentheses such as (1) point to the source register, which states the reuse basis of each source. Patent places are given as page or column and line. Values without a source are marked **ASSUMED** or left open.

## Choice of product and route

The sodium salt is the reference because its route is the best documented: one patent gives a full charge and sequence (1), and a Chinese producer's patent calls the route from the same four feeds mature (9). The zinc salt is a shortened version of the same plant. Thiourea dioxide shares only the use, not a feed, reactor or by-product.

| Route | Decision | Reason |
| --- | --- | --- |
| Zinc dust + SO2 → zinc dithionite, then formaldehyde, more zinc and caustic soda → sodium salt | **Reference case** | All the sulfur can end in the product. The price is a zinc oxide and hydroxide cake |
| Sodium bisulfite + zinc dust + formaldehyde in one pot → sodium salt | Variant | Same zinc demand in principle. The one charge found points to a low yield (see below) |
| Sodium dithionite + formaldehyde + caustic soda → sodium salt | Alternative | No zinc, but half the sulfur leaves as sodium sulfite. The library has no dithionite process |
| Hydrogenation of the formaldehyde–bisulfite adduct over nickel → sodium salt | Not selected | 40–57% yield after 40–70 h at 120–150 atm (3) |
| Zinc dust + SO2 + formaldehyde, no caustic → basic zinc salt | **Variant A** | Same first stage. The zinc stays in the product |
| Thiourea + hydrogen peroxide → thiourea dioxide | **Variant B** | Separate cold crystallisation plant |

**One entry or several?** Model the sodium salt first, add the zinc salt as a case of the same process, and give thiourea dioxide its own entry if it is modelled. The calcium salt can be made from calcium dithionite and lime (2) and needs evidence of industrial production before it gets a case. Aromatic sulfinates and derivatives of other aldehydes stay **out of scope**: no evidence of an industrial route was collected for them. No child issue is proposed.

## Reported conditions

| Step | Reported | Source |
| --- | --- | --- |
| Zinc dithionite | 62 lb zinc dust in 269 lb water, about 100 lb liquid SO2 added below 105 °F (41 °C) | (1) p. 2, col. 1, l. 6–19 |
| Formaldehyde addition | 129 lb of 37 wt% solution, not over 110 °F (43 °C), about 30 min | (1) p. 2, col. 1, l. 20–30 |
| Reduction with caustic | 79.75 lb zinc dust and 64.75 lb NaOH in a closed vessel, 185–190 °F (85–88 °C), about 25 psi (1.7 bar), usually about 3 h, never neutral or acid | (1) p. 2, col. 1, l. 36 to col. 2, l. 19 |
| Work-up | Filter press, cake wash reused in new charges, filtrate evaporated and crystallised | (1) p. 2, col. 2, l. 20–30 |
| One-pot bisulfite charge | 3700 lb water, 600 lb ice, 2580 lb sodium bisulfite, 2650 lb zinc dust, 2025 lb of 40% formaldehyde, about 6 h | (4) p. 1, col. 2, l. 1–18 |
| Dithionite route | Equal moles of dithionite, caustic and formaldehyde, the last two at 35%. Sulfite removed by evaporation or with alcohol. "Good yield", no figure | (2) p. 1, l. 24–39 and Example 2 from l. 87 |
| Basic zinc salt | SO2 and formaldehyde 1:1 with slightly more than one mole of zinc, above 70 °C and preferably near boiling. The salt precipitates and is filtered, washed and dried | (5) l. 64–75 |

**What the charge in (1) tells us.** Per mole of SO2 it holds 1.39 mol zinc, 1.02 mol formaldehyde and 1.04 mol NaOH. The caustic and formaldehyde are close to the equation; the zinc is 39% above it. The patent claims near-complete reaction but **states no yield or product mass**.

**The bisulfite charge does not add up.** The patent (4) gives 5000–5500 lb of filtrate at about 30% product. That is 51–56% of theory on bisulfite if the percentage means the anhydrous salt, and 39–43% if it means the dihydrate. It also puts 47% product in the reaction mixture. On the 11,555 lb charged that would be 5431 lb, more than the 3821 lb of dihydrate that the bisulfite allows. Use this source for the sequence only.

**Current practice.** The Chinese patent (9) reduces with zinc first, so that the basic zinc salt settles and its liquor can be drawn off as waste water before caustic is added. It then filters, concentrates under vacuum to a melt and solidifies the melt on a steel-belt flaker. This differs from (1) in the order of the zinc and caustic steps, and it creates an extra waste water. The zinc still leaves as a cake after the caustic step, ideally all as Zn(OH)2 (645 kg/t, calculated). No numbers are taken from it, because the reuse rights of its text are not established.

## Proposed basis and boundary

| Item | Basis | Evidence |
| --- | --- | --- |
| Functional unit | 1 t HOCH2SO2Na·2H2O contained in the technical product, packed at the gate | **ASSUMED** choice of unit |
| Assay | At least 90% as dihydrate | (4) p. 1, col. 1, l. 14–16 gives over 90% for the solids on sale, without naming the basis. A technical lot in (6) assayed about 95% as dihydrate (p. 1, col. 2, l. 45–48) |
| Impurity limits | Zinc, iron, free formaldehyde and sulfide open | (10) names heavy metals as harmful in use and sulfide precipitation as the usual removal |
| Water of crystallisation | 233.8 kg/t, 23.4 wt% | Calculated from the formula |
| Capacity | 2 kt/a | **ASSUMED**, for scale only. No plant size with open terms was found |
| Operation | Batch, 330 d/a, 2 batches a day | **ASSUMED**. Gives about 3.0 t of dihydrate from 10.8 t of charge per batch |
| Site | Europe, unspecified, with purchased liquid SO2 | **ASSUMED** |
| Feeds | Zinc dust, liquid SO2, 37 wt% formaldehyde, 50 wt% caustic soda | Formaldehyde strength from (1); caustic strength of `chlor-alkali-1`; pure zinc and SO2 **ASSUMED** |

**Batch sequence:** slurry zinc in water; add SO2 with cooling; add formaldehyde; transfer to the closed reactor; add zinc and caustic; heat and hold; cool; filter and wash; polish heavy metals; evaporate under vacuum; solidify, flake and pack under dry conditions.

**Finishing choice: vacuum evaporation to a melt, then flaking.** It is what (4) and (9) describe, and it produces the hydrate without a mother liquor. Its drawback is that every soluble salt stays in the product. Crystallisation, as in (1), gives a purer product but needs a purge. Spray drying is **not** proposed: no source for it was found, and it would have to stop at the hydrate while exposing a heat-sensitive reducing agent to warm gas.

**Inside the boundary:** the steps above, SO2 unloading and vent scrubbing, cake washing, evaporator condensate and packing.

**Outside the boundary:** zinc smelting and dust making, SO2, formaldehyde and caustic manufacture, processing of the zinc cake after the gate, textile use, and dithionite sold as a product.

## Balance of the reference case

The four equations in (1), p. 1, col. 2, add up to:

Zn + SO2 + CH2O + NaOH + ½ H2O → HOCH2SO2Na + ½ ZnO + ½ Zn(OH)2

### Ideal case

Complete conversion, no excess, no losses. One tonne of dihydrate is 6.4885 kmol. Atomic masses are from (8).

| Component | In, kg | Out, kg |
| --- | ---: | ---: |
| Zinc | 424.22 | |
| SO2 | 415.68 | |
| Formaldehyde (100%) | 194.82 | |
| NaOH (100%) | 259.52 | |
| Water: reaction 58.45, crystal water 233.79 | 292.23 | |
| HOCH2SO2Na·2H2O | | 1000.00 |
| ZnO | | 264.02 |
| Zn(OH)2 | | 322.46 |
| **Total** | **1586.48** | **1586.48** |

| Element | C | H | O | S | Na | Zn |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| In = out, kg | 77.93 | 52.32 | 674.78 | 208.05 | 149.17 | 424.22 |

Mass and all six elements close to 0.00 kg on unrounded values.

### Screening case with excess and losses

**ASSUMED:** 90% of the SO2 ends as product. The other 10% stays as the unreduced intermediate, sodium hydroxymethanesulfonate (HOCH2SO3Na). Feed ratios and the 269 lb of process water per 100 lb of SO2 are those of (1). Excess zinc stays metallic, zinc is insoluble, and the filter cake is reported dry.

| Component | In, kg | Out, kg | Leaves with |
| --- | ---: | ---: | --- |
| SO2 | 461.87 | | |
| Zinc | 654.70 | 230.48 | Cake |
| Formaldehyde (100%) | 220.45 | 3.98 | Evaporator vapour |
| NaOH (100%) | 299.06 | 10.70 | Product |
| Water: process 1242.42, with formaldehyde 375.36, with caustic 299.06 | 1916.84 | 1618.11 | Evaporator vapour |
| HOCH2SO2Na·2H2O | | 1000.00 | Product |
| HOCH2SO3Na | | 96.67 | Product |
| ZnO | | 234.68 | Cake |
| Zn(OH)2 | | 358.29 | Cake |
| **Total** | **3552.91** | **3552.91** | |

| Element | C | H | O | S | Na | Zn |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| In = out, kg | 88.18 | 236.83 | 2170.14 | 231.17 | 171.89 | 654.70 |

The case closes on mass and on every element. The displayed rows can differ from the totals by 0.01 kg through rounding. Closure confirms the arithmetic, not plant performance.

### What the balance shows

- **Zinc cake is the main waste.** It is 823 kg/t dry and holds 655 kg of zinc, of which 230 kg is unreacted metal in this case. At 2 kt/a that is about 1.3 kt/a of contained zinc. Moisture and washed-out product add to the mass.
- **Assay is tied to yield.** Without a purge, the technical product weighs 1107 kg per tonne of dihydrate and assays 90.3%. A yield below about 90% would therefore miss the assay unless the salts are purged.
- **Salt effluent depends on the finishing.** The melt route has none in this case. With crystallisation, up to 97 kg/t of sulfonate has to leave with the purge. The chemistry forms no sulfate. If all the lost sulfur oxidised, it would be 102 kg/t of Na2SO4.
- **Zinc in water is open.** The crude solution carries dissolved zinc (10), and the liquor drawn off in (9) is a second path. No concentration with open terms was found.
- **Evaporation is about 1.6 t water per tonne**, about 3.9 GJ/t in a single effect at 2.4 MJ/kg (**ASSUMED** latent heat). Returning cake wash as process water, as (1) does, avoids adding to it. Less process water would lower it, and (1) reports that concentrated slurries work (p. 1, col. 2, l. 7–18).

## The dithionite alternative

Na2S2O4 + CH2O + NaOH → HOCH2SO2Na + Na2SO3

| Component, ideal | In, kg | Out, kg |
| --- | ---: | ---: |
| Na2S2O4 (100%) | 1129.70 | |
| Formaldehyde (100%) | 194.82 | |
| NaOH (100%) | 259.52 | |
| Crystal water | 233.79 | |
| HOCH2SO2Na·2H2O | | 1000.00 |
| Na2SO3 | | 817.83 |
| **Total** | **1817.83** | **1817.83** |

Closure in kg, in = out: C 77.93, H 45.78, O 830.50, S 416.11, Na 447.51.

It avoids zinc on this site, but 818 kg/t of sulfite must be separated from a very soluble product and sold, and it would compete with `sodium-sulfite-1`. If the dithionite itself was made with zinc, the zinc waste only moves upstream. Reconsider this route when [#1248](https://github.com/ChemE-as-Code/process-library/issues/1248) delivers a zinc-free dithionite.

## Variant A: basic zinc salt

Zn + SO2 + CH2O + H2O → Zn(OH)(HOCH2SO2)

| Component, ideal, per t of dry salt | In, kg | Out, kg |
| --- | ---: | ---: |
| Zinc | 368.37 | |
| SO2 | 360.95 | |
| Formaldehyde (100%) | 169.17 | |
| Water | 101.50 | |
| Zn(OH)(HOCH2SO2) | | 1000.00 |
| **Total** | **1000.00** | **1000.00** |

Closure in kg, in = out: C 67.67, H 22.72, O 360.58, S 180.66, Zn 368.37.

**Boundary:** the first stage of the reference plant, reduction with zinc alone, filtration, washing, drying and milling. No caustic, evaporator or zinc cake is needed, because the salt is insoluble (1, p. 2, col. 2, l. 31–44). Excess zinc stays in the product, so its limit sets the zinc charge. The zinc reaches the environment through the user's effluent, which a cradle-to-gate result would hide. The more soluble normal zinc salt and its route are open.

## Variant B: thiourea dioxide

CH4N2S + 2 H2O2 → CH4N2O2S + 2 H2O

| Component, ideal, per t | In, kg | Out, kg |
| --- | ---: | ---: |
| Thiourea | 704.04 | |
| H2O2 (100%) | 629.20 | |
| Thiourea dioxide | | 1000.00 |
| Water | | 333.25 |
| **Total** | **1333.25** | **1333.25** |

Closure in kg, in = out: C 111.09, H 74.58, N 259.10, O 591.91, S 296.57.

**Boundary:** thiourea dissolving or solids dosing, cooled reaction and crystallisation, centrifuge, low-temperature dryer, liquor recycle with sulfate removal, and packing. Thiourea supply is described in the [thiourea brief](1684-thiourea.md) and is not repeated here.

| Topic | Reported | Source |
| --- | --- | --- |
| Conditions | 0–10 °C, pH 2–6 and preferably 3–5, small thiourea excess in solution | (7a) col. 2, l. 1–51 |
| Why the pH window | Disulfide forms below about pH 2; the product hydrolyses near pH 6.4 | (7a) col. 1, l. 57 to col. 2, l. 16 |
| Yield, slurry batch with recycled liquor | About 91%, at 96.3% purity | (7a) col. 3, l. 15–24 |
| Yield, plain batch | 69%, at 95.3% purity | (7b) col. 5, l. 3–19 |
| Yield with ammonium bicarbonate | 87%, at 99.2% purity | (7b) col. 6, l. 6–26 |
| Reaction heat | About 103 kcal/mol | (7c) col. 1, l. 28–30 |
| Continuous reactor | 5–15 °C preferred, about 1 min, then quench to about 0 °C | (7c) col. 2, l. 17–29 |

- **Cooling dominates.** The reported heat is 4.0 GJ per tonne, removed below 10 °C. It needs chilled water or brine, not cooling water. `utility-chiller` and `utility-ice-water` are the library candidates.
- **The yields are gross crystal mass.** Recalculated on pure product, (7a) gives 87% instead of 91%. Example 1 of (7b) gives 83% gross and 82% pure from its own masses, not the stated 87%.
- **One charge is misprinted.** Column 3 of (7a) says 22 parts of peroxide in the first run. (7c) quotes the same example with 222 parts, which matches the 252 parts of the second run.
- **By-products.** Over-oxidation and hydrolysis give sulfuric acid, which lowers the pH and promotes the disulfide (7b, col. 2, l. 2–20). The amount per tonne is open.
- **Status.** The examples are small batches, bench-scale runs or recipes in parts by weight. No plant description with open terms was found, so the gap named in #1689 is narrowed but not closed.

## Supply chain and overlap with the library

`coverage.yaml` has no entry for any of these products.

| Interface | Need, reference case per t | Library status |
| --- | ---: | --- |
| Formaldehyde | 596 kg at 37 wt% | `formaldehyde-1`, which makes 50 wt%; dilution replaces process water |
| Caustic soda | 598 kg at 50 wt% | `chlor-alkali-1` |
| Liquid SO2 | 462 kg | No process sells it. `lci/mappings.yaml` has an estimate from the sulfur of `sulfur-recovery-1`. `sulfuric-acid-1` makes an SO2 gas internally, which is a precedent for a sulfur burner and not a supplier |
| Zinc dust | 655 kg | **Gap.** `lci/mappings.yaml` has zinc metal only; dust making is missing |
| Sodium dithionite, alternative route | 1130 kg at 100% | **Gap.** Only a screening proxy built on sodium sulfite; see #1248 |
| Hydrogen peroxide, variant B | 1258 kg at 50 wt% | `hydrogen-peroxide-1` |
| Thiourea, variant B | 704 kg | [Brief](1684-thiourea.md) and an estimate proxy, no process |

The variant B needs are the ideal amounts. Users of these products are tracked in [#1287](https://github.com/ChemE-as-Code/process-library/issues/1287), [#1255](https://github.com/ChemE-as-Code/process-library/issues/1255), [#1256](https://github.com/ChemE-as-Code/process-library/issues/1256) and [#1257](https://github.com/ChemE-as-Code/process-library/issues/1257), outside the gate.

**Zinc will probably dominate the climate result.** With the library's open figure of 3.1 kg CO2-eq per kg of zinc metal, the zinc charge alone is about 2.0 t CO2-eq per tonne, before any dust-making energy. Returning the unreacted zinc or the cake to a smelter is therefore the first improvement to study.

**The cake needs a decision under [the system model](../system-model.md).** It far exceeds 1% of the output mass. As a co-product (section 2) its price decides the allocation; as a residue for material recovery (section 3) it leaves without burden and without credit.

## Hazards

| Hazard | Open evidence | Design consequence |
| --- | --- | --- |
| Sulfinate decomposition | Unstable with acids and strong alkalis; air slowly forms thiosulfate, sulfite and sulfur, with a garlic-like odour from reaction with formaldehyde (6, p. 1, col. 1, l. 10–18). Damp solid can release H2S (9) | Keep mildly alkaline, dry and cool. Limit the evaporator and melt hold time. Detect H2S at the evaporator and store |
| Formaldehyde release | The ion in solution can break down to formaldehyde and sulfite, to an extent (11) calls unknown. The ceiling is 195 kg per tonne of dihydrate (calculated) | Extract air at the flaker and packing |
| Formaldehyde exposure | U.S. limits: 0.75 ppm over 8 h, 2 ppm over 15 min (12) | Closed dosing below the liquid surface; treat the evaporator condensate |
| Sulfur dioxide | Transport class 2.3, toxic gas, with corrosive subsidiary hazard (13); U.S. limit 5 ppm over 8 h (12) | Isolation at the tank, detection, alkaline scrubber, SO2 stop on loss of cooling or stirring |
| Zinc dust | Class 4.3, dangerous when wet, with spontaneous combustion as subsidiary hazard (13) | Dry store, inert dosing. If all the excess zinc reacted with water it would release 7.1 kg H2 per tonne (calculated), so vent the reactor and the wet cake |
| Thiourea dioxide | Class 4.2, spontaneously combustible, UN 3341 (13) | Dryer limit well below decomposition; temperature monitoring in storage |
| Sodium dithionite, alternative route | Class 4.2, UN 1384 (13) | Keep dry; separate store |
| Closed reactor | About 1.7 bar at 85–88 °C with formaldehyde, methanol and SO2 in the gas space (1, p. 2) | Relief to a scrubber, not to air |

The hazardous materials table (13) was searched for sulfinate and sulfoxylate names and lists none for the sodium salt. That is not evidence of safety: it would be classified by test, for example as a self-heating solid. **No onset temperature or self-heating test with open reuse terms was found.** Supplier data sheets seen in the search disagree widely and are not used.

Copper and brass discolour the product after filtration (1, p. 2, col. 2, l. 71 to p. 3), so keep them out of the liquor side.

## Weakest numbers

1. **Yield, 90% on SO2.** ASSUMED. No source gives a yield for the reference route, and it drives the assay, the salt load and every feed.
2. **Zinc excess, 39%.** One 1935 charge. It sets the cake and probably the climate result.
3. **Fate of the lost sulfur.** Taken as one intermediate. Sulfite, thiosulfate, sulfide and sulfate are likely as well.
4. **Evaporation, 1.6 t/t.** Follows from the water in one patent example and an ASSUMED caustic strength.
5. **Decomposition limits.** Missing for the sodium salt, although the evaporator and melt stage depend on them.

**Property model.** Start with specified splits. An electrolyte model such as electrolyte NRTL (**ASSUMED** starting point) covers SO2, sulfite and caustic, but no open data were found for the solubility, density, heat of crystallisation or melt of the sulfinate, for zinc solubility in the liquor, or for the reaction heats and kinetics of the zinc route.

## Open questions

1. Which grade is the target: technical lumps for textile printing, or a low-zinc grade for polymerisation?
2. Is the caustic added after the second zinc reduction, as in (9), or together with it, as in (1)? This changes the waste water and the make-up of the cake.
3. Can the cake go back to a zinc producer, and in what form and at what price?
4. Can an operator publish yield, zinc use, evaporation and waste water per tonne?
5. Should liquid SO2 be bought, or should sulfur be burned on site?
6. Is thiourea dioxide wanted as its own entry before a thiourea process exists?

## Next deliverable

A block flow diagram and component balance of the reference case, comparing the two orders of zinc and caustic addition and the two finishing options. Agree the grade, capacity and cake treatment first. Compare the feed ratios with (1). There is **no benchmark for yield or energy** yet. No 3D work is proposed.

## Source register

**Numerical sources**

| No. | Source | Used for | Licence or reuse basis |
| --- | --- | --- | --- |
| 1 | Virginia Smelting Co., [US 2,013,125 A, Method of making alkali-metal formaldehyde sulphoxylate](https://patents.google.com/patent/US2013125A/en), 1935. Description and claims read; numbers checked on the page scan, which shows 100 lb SO2 where the machine text has 109 | Reference route, equations, charge | Patent note |
| 2 | Badische Anilin & Soda Fabrik, [US 793,559 A, Formaldehyde sulfoxylate and process of making same](https://patents.google.com/patent/US793559A/en), 1905. Read | Dithionite route, calcium salt | Patent note |
| 3 | Grasselli Dyestuff Corp., [US 1,714,636 A, Production of formaldehyde sulphoxylates](https://patents.google.com/patent/US1714636A/en), 1929. Read; Examples 2–4, p. 2, l. 15–83. Example 3 states only that the yield exceeds 50% | Hydrogenation | Patent note |
| 4 | A. Pfister, [US 2,109,708 A, Reducing composition](https://patents.google.com/patent/US2109708A/en), 1938. Page 1 read | Bisulfite route, evaporation, assay | Patent note |
| 5 | H. A. Metz, [US 814,032 A, Process of making basic zinc formaldehyde hydrosulfite](https://patents.google.com/patent/US814032A/en), 1906. Read | Zinc salt | Patent note |
| 6 | Winthrop Chemical Co., [US 2,046,507 A, Stable sodium formaldehyde sulphoxylate](https://patents.google.com/patent/US2046507A/en), 1936. Pages 1–2 read | Hydrate, assay, stability | Patent note |
| 7a | E. I. du Pont de Nemours, [US 2,783,272 A, Production of formamidine sulfinic acid](https://patents.google.com/patent/US2783272A/en), 1957. Read | Variant B | Patent note |
| 7b | Tokai Denka Kogyo, [US 4,235,812 A, Process for preparing thiourea dioxide](https://patents.google.com/patent/US4235812A/en), 1980. Read | Variant B | Patent note |
| 7c | FMC Corp., [US 3,355,486 A, Continuous process of synthesizing amino-iminomethane-sulfinic acid](https://patents.google.com/patent/US3355486A/en), 1967. Description and Example I read | Variant B | Patent note |
| 8 | C. Bell and contributors, [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2, `chemicals.elements.periodic_table` | Atomic masses | [MIT](https://github.com/CalebBell/chemicals/blob/master/LICENSE.txt) |
| 12 | U.S. OSHA, [29 CFR 1910.1048(c)](https://www.ecfr.gov/current/title-29/section-1910.1048) for formaldehyde and [29 CFR 1910.1000, Table Z-1](https://www.ecfr.gov/current/title-29/section-1910.1000) for SO2, version of 1 June 2026 | Exposure limits | U.S. federal regulation, public domain |
| 13 | U.S. DOT, [49 CFR 172.101, Hazardous Materials Table](https://www.ecfr.gov/current/title-49/section-172.101), version of 1 June 2026 | Transport classes | U.S. federal regulation, public domain |

Patent note: the [USPTO terms of use](https://www.uspto.gov/terms-use-uspto-websites) state that the text of a US patent is typically not subject to copyright restrictions, except where it carries a notice under 37 CFR 1.71(d). No such notice was seen in the parts read. Only facts are used, in our own words. This concerns copyright, not freedom to operate.

**Qualitative sources (no numerical values used)**

| No. | Source | Used for | Licence or reuse basis |
| --- | --- | --- | --- |
| 9 | Jiangsu Dongtai Fine Chemical, [CN 102633608 B, Production method of sodium formaldehyde sulfoxylate](https://patents.google.com/patent/CN102633608B/en). Machine translation of the description read | Current process sequence, melt finishing, H2S from damp solid | None established for the text |
| 10 | Sumitomo Seika Chemicals, [DE 4439128 A1, Purification of sodium formaldehyde sulphoxylate](https://patents.google.com/patent/DE4439128A1/en). Opening part of the description read | Heavy metals and their removal | None established for the text |
| 11 | [US 10,940,407 B2, Application of formaldehyde sulfoxylates for scavenging H2S](https://patents.google.com/patent/US10940407B2/en). Passage on stability read | Formaldehyde release | Patent note |
| 14 | [Sulfinic Acids and Derivatives, Ullmann's Encyclopedia of Industrial Chemistry](https://doi.org/10.1002/14356007.a25_461) | Scope pointer from #1689; not accessed for this brief | All rights reserved |

Library records used: `coverage.yaml`, `lci/mappings.yaml` (the zinc figure there is from Nuss and Eckelman 2014, CC BY 4.0) and the folders of `formaldehyde-1`, `chlor-alkali-1`, `hydrogen-peroxide-1`, `sulfuric-acid-1`, `sulfur-recovery-1` and `sodium-sulfite-1`. Data under CC BY 4.0.
