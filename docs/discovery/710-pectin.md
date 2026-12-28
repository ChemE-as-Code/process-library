# Pectin from citrus peel

**Unreviewed discovery brief for [#710](https://github.com/ChemE-as-Code/process-library/issues/710)**
under #174. No process ID is reserved. Calculation maturity and review are *not assessed*.
Numbers in brackets refer to the source register. **ASSUMED** marks a choice made here,
**OPEN** a missing input.

## Decision

| Item | Proposal |
| --- | --- |
| Feed | Dried, washed lemon peel from a juice plant. Apple pomace is a later variant |
| First model | Extraction with dilute nitric acid, precipitation with aqueous isopropanol, alcohol recovery by distillation |
| Product | Dry, high-methoxyl, non-amidated pectin powder to E 440(i), degree of esterification (DE) about 75 % |
| Functional unit | 1 kg of standardised dry pectin, 150 grade: 0.67 kg isolated pectin and 0.33 kg sucrose, **ASSUMED** from the grade calculation below |
| Intermediate | The wet extract, at about 0.6 % pectin. It is not a saleable output of this model |
| Capacity, site, utilities | **OPEN** |

**Industrial status.** Cargill reports that its high-methoxyl plant in Bebedouro, Brazil, started
in September 2021 and takes fresh fruit peel from the surrounding citrus region [1]. The page
gives no process conditions or yields. US food law describes the same route in outline: hot
dilute acid on citrus peel, apple pomace or beet pulp, filtration, then precipitation with
ethanol or isopropanol [2].

### Why citrus peel

| | Citrus peel | Apple pomace |
| --- | --- | --- |
| Pectin on dry matter | about 20–30 % [3, section 5] | about 10–15 % [3, section 5] |
| Dry matter, fresh | 22.4 % for orange peel [4, col. 27, Table 11] | **OPEN** |
| Dry matter, dried | about 90 % or more [5, col. 5 l. 34–37] | **OPEN** |
| Extraction data with alcohol volumes | Yes [6] | Not found in an open source |

Citrus peel holds about twice as much pectin, and only for citrus was a full recipe found.
[3] adds that pomace spoils through its own pectin-splitting enzymes unless it is dried at once.
A 2025 paper reports 9.6 wt% pectin from pomace, but with a recyclable organic solvent instead of
dilute acid [7, abstract]; that yield is not used here.

**Dried rather than fresh peel** is chosen because the recipe in [6] starts from it, and because
dried peel can be shipped to a plant that has no juice factory next door. Peel is commonly
dried in combustion gas from natural gas [4, col. 1 l. 40–42]. That burden sits upstream and must
be counted there. Fresh peel is a variant with no dryer.

### Degree of esterification

DE is the share of the galacturonic acid groups that carry a methyl ester. Above 50 % the pectin
is high-methoxyl, below 50 % low-methoxyl [3, section 4].

- **Reference: DE 74.6 %**, measured on the nitric acid product of [6, col. 10 l. 31–32].
- **Low-methoxyl** pectin needs an added de-esterification step, with its own acid or alkali.
- **Amidated** pectin also needs ammonia, and has its own specification, E 440(ii).

Both are later variants with their own product records. Stronger extraction also lowers DE: three
successive extractions of one peel at pH 2.5, 1.7 and 1 gave 75.9, 69.0 and 56.2 %
[5, col. 13 l. 56 to col. 14 l. 39]. A yield may therefore not be raised in the model without
also changing the grade.

## Product specification

Limits for E 440(i) in Regulation (EU) No 231/2012 [8], as replaced by Regulation (EU) 2026/196
[17, Annex II] and applicable from 18 August 2026, in our own words:

| Property | Limit |
| --- | --- |
| Galacturonic acid, ash-free and dry, after washing with acid and alcohol | at least 65 % |
| Loss on drying, 105 °C for 2 h | at most 12 % |
| Methanol, ethanol and isopropanol together, free of volatile matter | at most 1 % |
| Sulfur dioxide, dry basis | at most 50 mg/kg |
| Nitrogen, after washing with acid and ethanol | at most 1.0 % |
| Total insolubles / acid-insoluble ash | at most 3 % / at most 1 % |
| *Escherichia coli* (new in 2026) | absent in 10 g |
| Residual enzyme activity in the final product (new in 2026) | none |

Contaminant limits, mg/kg. The new entry separates pectin for foods for infants and young children
from all other uses:

| Element | Until 17 August 2026 | Now, general use | Now, foods for infants and young children |
| --- | ---: | ---: | ---: |
| Arsenic | 3 | 0.1 | 0.1 |
| Lead | 5 | 1 | 0.3 |
| Mercury | 1 | 0.1 | 0.1 |
| Cadmium | 1 | 0.5 | 0.1 |
| Aluminium | no limit | 200 | 120 |

**ASSUMED**: the reference product is for general use. Pectin for certain dried infant products must
also meet these microbiological limits [17, Annex II]:

| Organism | Limit | Dried products concerned |
| --- | --- | --- |
| Enterobacteriaceae | absent in 10 g | Infant formula, follow-on formula, medical foods for infants below 6 months |
| *Salmonella* | absent in 25 g | The same three |
| *Cronobacter* | absent in 10 g | Infant formula, medical foods for infants below 6 months |

**Transitional provisions** [17, Articles 3 and 4]. The regulation applies from 18 August 2026.

- Pectin lawfully placed on the market before that date may still be added to food until stocks
  run out.
- Food to which such pectin is added may be marketed until its date of minimum durability or
  use-by date.
- Food lawfully on the market before that date that does not meet the revised conditions of use in
  Annex I may also be marketed until its date of minimum durability or
  use-by date.

These provisions cover old stock only. The model describes new production, so it must meet the new
limits. Annex I of [17] also revises the conditions of use of pectin in certain foods, among them medical
foods for infants and young children. That does not affect this model.

**Consequences for the model.** Whether the reference recipe meets the new limits is **OPEN**: no
metals analysis of the peel, the filter aid or the product was found. The metals balance needs
one, and the aluminium limit bears on the choice of filter aid.

Only methanol, ethanol and isopropanol may be used as organic precipitants. **The entry sets no
DE limit** for E 440(i), so DE is a grade choice, not an identity test. For E 440(ii) it limits the
degree of amidation to 25 % and nitrogen to 2.5 %.

### Standardising sugar

Commercial pectin is diluted with dextrose or sucrose to 150 SAG, meaning that 1 g sets 150 g of
sugar in a standard gel [9, col. 8 l. 20–23]. The dilution is calculated from the three
fractions of [5, col. 13 l. 64 to col. 14 l. 41, Table 1.1]:

| Fraction | Yield, g | US-SAG grade | Anhydrogalacturonic acid, % |
| --- | ---: | ---: | ---: |
| 1 | 44.4 | 244 | 87.0 |
| 2 | 51.8 | 231 | 85.1 |
| 3 | 23.5 | 175 | 77.5 |
| Mass-weighted | 119.7 | 224.8 | 84.3 |

Pectin share = 150 / 224.8 = **0.667**, so the sugar share is **0.333**.
**ASSUMED**: grades mix linearly, and this strength (measured after an extra
acid-alcohol wash to remove calcium) applies to the pectin of [6], whose grade was
not reported. The result contains 0.667 × 84.3 = 56 % anhydrogalacturonic acid. That lies
inside the 50–60 % that [9, col. 8 l. 24–27] gives for 150 SAG products.

## Boundary

| | Inside | Outside |
| --- | --- | --- |
| Feed | Dried, washed peel at the gate | Orchard, juice and oil plant, peel washing and drying |
| Extraction | Hot dilute nitric acid, holding time | Acid manufacture (`nitric-acid-1`) |
| Clarification | Separation of spent peel, filtration with filter aid, cation exchange | Resin and filter-aid manufacture |
| Concentration | Vacuum evaporation of the extract | |
| Recovery | Isopropanol precipitation, pressing, alcohol wash, second pressing | Isopropanol manufacture |
| Finishing | Drying with solvent recovery, milling, blending with sucrose | Sucrose manufacture, packaging |
| Alcohol loop | Distillation of spent alcohol, make-up, purge | |
| Leaving | Spent peel, spent filter aid, still bottoms, evaporator condensate, vents | Feed or fuel use of spent peel, wastewater treatment |

**Allocation is OPEN.** Juice, peel oil and peel leave the same fruit. The peel may enter as a
waste without burden or as a priced co-product. Washing and drying serve only the peel, so they
belong to it under either choice. Spent peel sold as feed raises the same question at the outlet.

## Operating conditions found

These are reported values, not design values.

| Quantity | Value | Locator |
| --- | --- | --- |
| Conventional extraction | 65–85 °C, pH below 2.2, 1 to 10 h | [6, col. 1 l. 25–28] |
| Range in US food law | 70–90 °C, pH 1.0–3.5 | [2] |
| Yield of the conventional counter-current process | 20–30 % | [6, col. 1 l. 30–32] |
| **Reference recipe:** liquor | 30 L water per kg dried peel, then 10 L more | [6, col. 9 l. 59–66] |
| Acid | 15 mL, then 50 mL, of 62 % nitric acid per kg peel | [6, col. 9 l. 60–64] |
| Temperature and time | 72.5 °C for 30 + 120 min, then 75 °C for 30 min | [6, col. 9 l. 61–67] |
| pH, measured at 25 °C | 2.05 | [6, col. 10 l. 19–20] |
| Pectin isolated from the extract | 5.95 g/kg | [6, col. 10 l. 20–21] |
| Yield on dried peel, as calculated in the patent | 24.7 % | [6, col. 10 l. 22–29] |
| Precipitation | 3 volumes of 80 % isopropanol per volume of extract | [6, col. 10 l. 8–11] |
| Wash | 60 % isopropanol, about one extract volume | [6, col. 10 l. 12–16] |
| Concentration before precipitation, other example | about 1–2 % pectin, by vacuum evaporation | [5, col. 24 l. 11–12] |
| Precipitation in that example | 2 volumes of 100 % isopropanol | [5, col. 24 l. 12–14] |
| Alcohol-wet pectin before a later step | 900 kg holding about 300 kg dry pectin | [10, col. 3 l. 59–62] |

Percentages in [6] are by weight [6, col. 5 l. 30–32]. The reference recipe is the comparative
example of a patent for an oxalic acid process. It is a bench batch of 1 kg of peel.

**The 24.7 % yield is an upper value.** It multiplies 5.95 g/kg by the whole 41.5 kg mixture, so
it counts liquor still held in the wet residue, and the solids themselves, as recovered extract.
The patent calls the formula an approximation [6, col. 4 l. 38–49]. Washing losses at plant scale
are **OPEN**. A second source gives a similar figure: 119.7 g from 600 g of dry lemon peel, or
20.0 %, over three extractions [5, Example 1].

**Feed per kg of isolated pectin**, at 24.7 %:

- Dried peel: 1 / 0.247 = 4.05 kg.
- Water: 40 L × 4.05 = 162 L.
- Nitric acid: 65 mL × 1.38 g/mL × 0.62 = 55.6 g HNO₃ per kg peel, or 0.23 kg. The density is
  **ASSUMED**.
- Filter aid: 0.4 kg wood cellulose per kg peel [6, col. 9 l. 65–66], or 1.6 kg. This is a bench
  dose; the plant dose is **OPEN**.

## Alcohol and water balance of the precipitation loop

Basis: 1 kg of isolated pectin, before sugar. Multiply by 0.667 for 1 kg of the functional unit.

**Inputs that are ASSUMED**

- Density 1.00 kg/L for the extract, 0.85 for 80 wt% and 0.89 for 60 wt% isopropanol.
- Extract is pectin and water only. Acid, sugars and salts are ignored.
- The volume ratios of [6] also hold for a concentrated extract. This is not tested in [6].
- The cake enters the dryer with 2 kg of liquid per kg of pectin, from the 900 : 300 ratio in
  [10], and this liquid has the strength of the wash, 60 wt%.
- The dried pectin holds no liquid, and the still bottoms hold no alcohol.
- The still returns 80 wt% isopropanol, the strength needed for precipitation.

**Steps for the extract as made**

1. Extract: 1 / 0.00595 = 168.1 kg, of which 167.1 kg is water.
2. Precipitation alcohol: 3 × 168.1 L × 0.85 = 428.6 kg, or 342.9 kg isopropanol and 85.7 kg water.
3. Wash: 168.1 L × 0.89 = 149.6 kg, or 89.7 kg isopropanol and 59.8 kg water.
4. To the dryer: 2 kg, or 1.2 kg isopropanol and 0.8 kg water.
5. To the still: 342.9 + 89.7 − 1.2 = 431.4 kg isopropanol and 167.1 + 85.7 + 59.8 − 0.8 = 311.8 kg water.
6. Distillate at 80 wt%: 431.4 / 0.80 = 539.3 kg, which carries 107.9 kg water. Bottoms: 204.0 kg water.
7. The two alcohol feeds need 85.7 + 59.8 = 145.5 kg water. The distillate brings 107.9 kg, so
   37.7 kg of bottoms is reused and 166.3 kg leaves.

| kg per kg isolated pectin | Extract as made, 0.595 % | Concentrated to 2 % |
| --- | ---: | ---: |
| Water evaporated before precipitation | 0 | 118.1 |
| Liquor to precipitation | 168.1 | 50.0 |
| Isopropanol circulating | 432.6 | 128.7 |
| Isopropanol strength after precipitation, pectin-free | 57.6 wt% | 57.8 wt% |
| Isopropanol strength of the pooled spent alcohol | 58.0 wt% | 58.2 wt% |
| Still feed | 743.2 | 219.0 |
| Distillate at 80 wt% | 539.3 | 159.4 |
| Still bottoms leaving, after reuse | 166.3 | 48.2 |
| Isopropanol to the dryer | 1.2 | 1.2 |
| the same, as a share of the circulation | 0.28 % | 0.93 % |

**Closure.** Water in with the liquor equals water out: 167.1 = 166.3 + 0.8, and
49.0 = 48.2 + 0.8. Isopropanol make-up equals the alcohol that the dryer does not return.

**What the sketch shows**

- **Make-up is OPEN.** The missing quantity is the solvent recovery at the dryer. The limits are 0
  with full recovery and 1.2 kg/kg with none. Losses in vents, spent peel, bottoms and product
  come on top.
- **State recovery per kg of pectin, not only as a percentage.** At 97 % recovery of the
  circulation, the figure the library assumes for xanthan gum, make-up here would be 13.0 or
  3.9 kg per kg of pectin.
- **Concentration sets the size of the loop.** Going from 0.595 % to 2 % cuts it by a factor of
  3.4. Viscosity and thermal breakdown of the pectin limit the end point, **OPEN**.
- **Two recipes agree on the final strength.** Two volumes of pure isopropanol, at an **ASSUMED**
  0.785 kg/L, give 1.57 / 2.57 = 61 wt%, close to the 58 wt% above.
- **No entrainer is needed for 80 wt%.** The azeotrope lies near 88 wt% isopropanol, as recorded in
  the `isopropanol-1` design file. One column can in principle reach the return strength.

### Heat to boil the two streams once

Latent heats: isopropanol 39.85 kJ/mol at 355.4 K [11], or 663 kJ/kg; water 2,308 kJ/kg at
353.15 K [12].

| MJ per kg isolated pectin | As made | Concentrated to 2 % |
| --- | ---: | ---: |
| Distillate: isopropanol × 0.663 + water × 2.308 | 535 | 158 |
| Evaporated water × 2.308, single effect | 0 | 273 |
| Same with four effects, **ASSUMED** ideal division by four | 0 | 68 |
| **Total with four effects** | **535** | **226** |

This is an order of magnitude, not a steam demand. It leaves out reflux, sensible heat,
boiling-point rise, extraction heat, drying and any heat recovery. The reflux ratio needs
vapour–liquid data and is **OPEN**. The table does show that the alcohol still and the evaporator
must be solved together. No open plant figure for steam or power was found.

## First flowsheet

**ASSUMED** sequence, for the first stream table:

1. Heat water and nitric acid, add dried peel, hold at about 72 °C.
2. Drain and press the spent peel, then wash it counter-current so that the wash returns to extraction.
3. Filter the extract with filter aid and pass it over a cation exchanger.
4. Concentrate under vacuum to about 2 % pectin.
5. Precipitate in 80 wt% isopropanol, press, wash with 60 wt% isopropanol, press again.
6. Dry with solvent condensation, mill, and blend with sucrose to grade.
7. Distil the pooled spent alcohol to 80 wt%, reuse part of the bottoms, and purge the rest.

A regulatory review by EFSA describes the same order of cation exchange, evaporation and
alcohol precipitation [13, section 3.1.3]. It names precipitation with aluminium salts as the
alternative. That route avoids evaporating a dilute extract, but adds an acid-alcohol wash to
remove the aluminium, and the product must now stay within 200 mg/kg aluminium, or 120 mg/kg for
infant foods [17, Annex II]. It is not selected.

**Nitrate** has no product outlet. It leaves with the still bottoms, the spent peel or the resin
regenerant. The split is **OPEN**, and it decides whether spent peel can go to feed.

## Library linkage

| Entry | Link |
| --- | --- |
| `isopropanol-1` | Can supply the make-up. Its product is 99.96 wt%, dried with cyclohexane. The loop only needs 80 wt%, so its internal distillate of 86 wt% would be strong enough, but it is not a product there |
| `nitric-acid-1` | Can supply the acid, at 60 wt% instead of the 62 % in [6] |
| Sucrose | Has a chemical entry, but no process here was found to deliver it |
| Xanthan gum estimate, `lci/open/chemicals-organics-b3.yaml` | Also precipitates with isopropanol. Its alcohol figures are ASSUMED and are not evidence for pectin |
| #713 xanthan gum | Shares the precipitation and alcohol recovery sections as model structure |

**No producer of pectin exists in the library.** `grep -rIi pectin` over `processes/`, `lci/`,
`chemicals/` and `coverage.yaml` returns one match, the word "expecting" in a HAZOP
file of `lng-terminal-1`. Neither `coverage.yaml` nor `chemicals/chemicals.yaml` lists pectin.
This brief changes none of these files.

## Hazards

**Not assessed.** Points for the later study:

- **Flammable vapour.** Isopropanol is UN 1219, class 3, packing group II [14]. It is present at
  precipitation, pressing, drying and distillation. The dryer drives off alcohol, so its atmosphere
  control is a design question. The OSHA exposure limit is 400 ppm [15].
- **Dust.** Pectin and sucrose powders are milled and blended. Explosion data are **OPEN**.
- **Nitric acid with alcohol.** Nitrate and acid reach the still with the spent alcohol. Whether
  they concentrate or react there is **OPEN**.

## Open items

- **Peel:** pectin, sugar, calcium and moisture content by fruit and season; price or waste status.
- **Extraction:** plant yield, number of stages, washing loss, spent-peel moisture.
- **Concentration:** end point, number of effects, loss of gel strength.
- **Alcohol loop:** solvent recovery at the dryer, cake liquid, reflux, purge composition.
- **Product:** grade of the reference pectin, moisture as sold, actual sugar addition; arsenic, lead,
  mercury, cadmium and aluminium against the 2026 limits.
- **Utilities:** steam, power, cooling, resin regeneration.
- **Wastewater:** organic load and nitrate.

## Next deliverable

A solved stream table for steps 4 to 7, starting from a specified clarified extract, with closed
pectin, isopropanol, water and nitrate balances. It needs vapour–liquid data for
isopropanol and water and a sourced cake moisture. Extraction follows once a peel analysis
is fixed.

## Source register

US patents are cited by column and line, taken from the text layer of the scans. The pages with the
reference recipe [6, col. 9–10], the fractions and the concentration step [5, col. 13–14 and 24],
Table 11 of [4] and the 150 SAG passage of [9] were also read as images. Patent facts are restated
in our own words.

1. Cargill, [Production begins at our newest pectin plant](https://www.cargill.com/food-beverage/global/csst/our-new-brazilian-pectin-plant), read in a 2024 web archive copy. All rights reserved: site, start date and feed cited as facts.
2. [21 CFR 184.1588](https://www.ecfr.gov/current/title-21/section-184.1588), Pectins, text of 2 January 2025. US federal regulation, public domain.
3. V. Chandel et al., [Current advancements in pectin](https://doi.org/10.3390/foods11172683), *Foods* 11, 2683, 2022. CC BY 4.0. A review; the works behind its ranges were not read.
4. [US 8,323,513 B2](https://patents.google.com/patent/US8323513B2/en), dewatering of polysaccharide biomass with alcohol, 2012. US patent.
5. [US 6,261,626 B1](https://patents.google.com/patent/US6261626B1/en), selected pectin fractions, 2001. US patent.
6. [US 8,592,575 B2](https://patents.google.com/patent/US8592575B2/en), extraction of pectin, 2013. Comparative Example 2 is the reference recipe. US patent.
7. W. Wang et al., [pectin extracted by a recyclable molecular mixture](https://doi.org/10.1021/acssuschemeng.5c07306), *ACS Sustainable Chem. Eng.*, 2025. CC BY 4.0. Value taken from the summary in #710; the paper was not read here.
8. [Commission Regulation (EU) No 231/2012](https://eur-lex.europa.eu/eli/reg/2012/231/oj), Annex, entries E 440(i) and E 440(ii). [Consolidated text of 8 November 2026](https://eur-lex.europa.eu/eli/reg/2012/231/2026-11-08) read on 28 December 2026; both entries are as set by [17]. The former contaminant limits are from the consolidated text of 9 May 2026. Reuse permitted with acknowledgement under Commission Decision 2011/833/EU.
9. [US 5,567,462](https://patents.google.com/patent/US5567462A/en), pecto-cellulosic product from citrus peel, 1996. US patent.
10. [US 3,622,559](https://patents.google.com/patent/US3622559A/en), low-methoxyl pectin from citrus peel, 1971. US patent. Its pectin was first precipitated with aluminium, so the cake may differ from one made with alcohol.
11. [NIST Chemistry WebBook, 2-propanol](https://webbook.nist.gov/cgi/cbook.cgi?ID=C67630&Units=SI&Mask=4), enthalpy of vaporisation, citing Majer and Svoboda, 1985 (not read here). One value cited as a fact.
12. `chemicals` 1.5.2 (MIT), IAPWS-95 water equation (Wagner and Pruß, 2002; not read here), saturation at 353.15 K. The molar mass of isopropanol, 60.095 g/mol, is from the same package.
13. EFSA ANS Panel, re-evaluation of pectin (E 440i) and amidated pectin (E 440ii), *EFSA Journal*, 2017, [PMC7010145](https://pmc.ncbi.nlm.nih.gov/articles/PMC7010145/). CC BY-ND 4.0: route facts in our own words, no process numbers.
14. [49 CFR 172.101](https://www.ecfr.gov/current/title-49/section-172.101), hazardous materials table, 2 January 2025. Public domain.
15. [29 CFR 1910.1000](https://www.ecfr.gov/current/title-29/section-1910.1000), Table Z-1, 2 January 2025. Public domain.
16. [Kirk-Othmer chapter](https://doi.org/10.1002/0471238961.0721131902010918.a01.pub2) and Ullmann's Encyclopedia, [Foods, 1. Survey](https://doi.org/10.1002/14356007.a11_491.pub3) and [Polysaccharides](https://doi.org/10.1002/14356007.a21_a25.pub2). Proprietary, scope pointers from the issue. Not accessed, no value used.
17. [Commission Regulation (EU) 2026/196](https://eur-lex.europa.eu/eli/reg/2026/196/oj) of 28 January 2026, OJ L, 2026/196, 29.1.2026: Articles 3 and 4, Annex I (conditions of use) and Annex II (specifications). English text read. The corrigendum of 21 April 2026 was found in the EU Publications Office catalogue in Estonian only, and was not read. Reuse permitted with acknowledgement under Commission Decision 2011/833/EU.
