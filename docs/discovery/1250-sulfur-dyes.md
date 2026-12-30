# Sulfur dyes: C.I. Sulphur Black 1 as a pre-reduced liquid

[Issue #1250](https://github.com/ChemE-as-Code/process-library/issues/1250) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent #306](https://github.com/ChemE-as-Code/process-library/issues/306)

**Unreviewed discovery brief · P3 · no process ID reserved** · calculation maturity *not assessed*.

**Recommendation: model C.I. Sulphur Black 1 made from 2,4-dinitrochlorobenzene (DNCB) in an aqueous polysulfide melt under
pressure, and sold as a pre-reduced liquid. Dyeing of textiles is outside the boundary.**

**Main findings**

- **The route has been used commercially.** Sandoz made its main sulfur dye this way in the United States [2, p. I-10]. The
  exact configuration balanced here remains **unverified**.
- **One tonne of liquid needs about 223 kg of DNCB, 160 kg of sulfur, 250 kg of caustic soda and 152 kg of sodium
  hydrosulfide** (both as 100%). This is *calculated* from one laboratory batch, not from a plant.
- **More dissolved salt leaves than dye.** The filtrate carries about 340 kg of salts per tonne of liquid, against about 190 kg
  of dye in the product. The amount rests on an **ASSUMED** sulfur chemistry.
- **The press cake is not pure dye.** It was not washed, so it holds salt. Counting the cake as dye overstates the yield.
- **Main gaps:** hydrogen sulfide and ammonia released, oxygen taken up, washing, and all plant utilities.

**ASSUMED** marks a value chosen here, *calculated* our own arithmetic, and **OPEN** a value not found. Numbers in brackets
refer to the [source register](#source-register). Patent locations are page:line of the printed EP documents, which have one
text column per page.

## Product and scope

| Item | Choice | Basis |
| --- | --- | --- |
| Dye | C.I. Sulphur Black 1, C.I. No. 53185. In reduced form: C.I. Leuco Sulphur Black 1 | [3, 3:26–29]. Still the textile dye with the largest volume when the ITC report was written [2, p. I-6, note 7] |
| Sold form | Pre-reduced liquid, ready to use | Most sulfur dye made in the United States was sold this way [2, p. I-7] |
| **Functional unit** | **1,000 kg of liquid at the plant gate, made with 266 kg of dry press cake solids** | *Calculated*: 74 g of cake at 60% solids in 166.7 g of liquid [1, 10:30–33] |
| Standardising water | Counted in the 1,000 kg | It is part of the sold product |
| Colour strength | **OPEN** | The patent gives no colour strength for this batch |

**Why the liquid:** it is the only form for which we found every charge from DNCB to the sold product in one source.

**Solids are not strength.** The 266 kg includes salt, and colour strength is a comparison with a standard dye. In an Indian trade
case, the authority noted that no universal strength standard exists and that each producer or user sets its own
[4, p. 5, ¶10]. A strength figure is a property of the product, never a yield.

**Synthesis and application are separate.** The boundary ends at the storage tank for the liquid. Outside it are:

- the dye bath, with its extra reducing agent, alkali and wetting agent [1, 10:34–36];
- fixing and oxidising the dye on the fibre, rinsing, and dyehouse waste water.

These belong to [#1256](https://github.com/ChemE-as-Code/process-library/issues/1256). The ITC report draws the same line between
dye finishing (making a saleable dye) and textile dyeing [2, p. I-10, note 28].

## Routes

| Route | Demonstrated scale | Decision |
| --- | --- | --- |
| **Aqueous polysulfide melt under pressure**, from DNCB through sodium dinitrophenolate | Commercial: Sandoz, with DNCB, sodium hydrosulfide, caustic soda and sulfur at 120–130 °C [2, pp. I-10, I-12]. The recipe in [1] is laboratory scale, about 0.7 kg per batch | **Reference** |
| Same melt at atmospheric reflux | 110–120 °C for 48–72 h [3, 3:27–29]. Named plant **OPEN** | Not selected: much longer batch. No matched recipe found |
| Sulfur bake or polysulfide bake in oil-heated rotary reactors | Commercial for sulfur vat dyes [2, p. I-12]. Tonnage **OPEN** | Not selected: used for other dyes |
| Solvent melt in butanol | 30 h at 108 °C for C.I. Leuco Sulphur Black 11 [3, 3:46–48]. Tonnage **OPEN** | Not selected: a different dye and precursor |

**Finishing is a separate step** that starts from the same press cake:

| Finishing | What is done | Decision |
| --- | --- | --- |
| **Pre-reduced liquid** | Cake dissolved with sodium hydrosulfide, caustic soda and water, then set to strength [2, p. I-12] | **Reference** |
| Powder or grain | Cake mixed with water and dilution chemicals, then evaporated to dryness [2, p. I-12] | Variant. Diluent per tonne **OPEN** |
| Solubilised (thiosulfonic acid derivative) | Chemical reaction of the cake, usually sold as powder [2, pp. I-6, I-13] | Not selected: a different product |

### Producers

| Producer | Evidence | Limit |
| --- | --- | --- |
| Sandoz Chemicals, United States (formerly Southern Dyestuff, "Sodyeco") | Route and feeds for Sulphur Black 1 [2, pp. I-6, I-10, I-12] | 1993. Capacity withheld in the public report. Present status **OPEN** |
| Dalian Green Peak, China | Made DNCB and caustic soda on site, and bought sulfur and sodium sulfide [4, p. 16, ¶36] | 2008. Capacity withheld |
| Atul, India | Expansion of its sulphur black plant announced in 2022 [5] | Trade press. Route not stated |

**Deployment of the selected configuration stays unverified.** The Sandoz record matches the feeds, the temperature and the
air-and-acid isolation. It gives no yield, charge ratio or salt load.

## Boundary and process chain

| | Content |
| --- | --- |
| **In** | DNCB, sulfur, caustic soda, sodium hydrosulfide, glyoxal (modifier of the balanced batch only), sulfuric acid, water, air, heat, electricity |
| **Inside** | Hydrolysis, polysulfide make-up, coupling, thionation, aeration, acid adjustment, filtration, dissolving and standardising, storage, off-gas scrubber |
| **Out** | Liquid dye, overhead water, filtrate with salts, scrubbed off-gas |
| **Outside** | Production of the feeds, recovery of thiosulfate from the filtrate, waste water treatment, packing, dyeing |

| Step | What happens | Conditions in the batch |
| --- | --- | --- |
| 1. Hydrolysis | C₆H₃ClN₂O₄ + 2 NaOH → C₆H₃N₂O₅Na + NaCl + H₂O | 100 °C, 1–1.5 h [1, 10:15–16] |
| 2. Polysulfide | Sulfur dissolves in hydrosulfide and caustic soda | [1, 10:17–18]. Heating to 70–80 °C in a sister example [1, 13:19–21] |
| 3. Coupling | Phenolate is fed to hot polysulfide over 20 min. Exothermic [1, pp. 6–7, ¶34–35] | 90–100 °C, then 104–106 °C for 30 min while water distils off [1, 10:16–21] |
| 4. Thionation | The dye forms in a closed autoclave | 12 h at 122 °C [1, 10:23–24] |
| 5. Aeration | Air oxidises the dye, which precipitates | 65 °C, 2 h [1, 10:25–27] |
| 6. Isolation | 25% sulfuric acid to pH 7.5, then vacuum filtration | [1, 10:28–30] |
| 7. Finishing | Cake dissolved in hydrosulfide and caustic soda | 85 °C, then 2 h at 105 °C [1, 10:30–33] |

**No equation is given for steps 3 to 5.** The dye is a mixture whose composition for many sulfur dyes is not known
[2, p. I-6, note 8].

## Balance per tonne of liquid

### The batch

The basis is Example 1 of EP 0 741 168 B1 [1, 10:15–33].

| Charge | As charged | Contained | mol per mol DNCB |
| --- | ---: | ---: | ---: |
| DNCB | 100.5 g | 0.496 mol | 1.00 |
| Caustic soda, 50%, hydrolysis | 87 g | 43.5 g | 2.19 |
| Sulfur | 72 g | 2.245 mol | 4.53 |
| Sodium hydrosulfide, 45% | 89 g | 40.05 g | 1.44 |
| Caustic soda, 50%, polysulfide | 57.2 g | 28.6 g | 1.44 |
| Glyoxal, 40% | 28 g | 11.2 g | 0.39 |
| Sulfuric acid, 25% | about 25 g | 6.25 g | 0.13 |

- **Polysulfide:** 1.44 mol of hydrosulfide and 4.53 mol of sulfur give 5.97 mol of sulfur atoms per mole of DNCB.
- **Water:** 400 g and 50 g are added, about 200 g distils off, and water then brings the mass to 700 g. That last addition
  is 855.7 − 200 = 655.7 g, so 44.3 g (*calculated*, taking 200 ml as 200 g of pure water).
- **Glyoxal makes this a modified grade.** The patent adds it to reduce the loss of fabric strength on ageing [1, 10:41–45]. The ordinary dye is
  made "without the glyoxal" [1, 10:41–42], but its cake mass is not reported. We keep the glyoxal
  because it belongs to the measured result. Leaving it out of the recipe is right for an ordinary grade, and its effect
  on yield is **OPEN**.

### Yield: gross, salt-corrected and strength-corrected

| Measure | kg per kg DNCB | How |
| --- | ---: | --- |
| **Gross cake solids** | **1.19** (1.08–1.32) | 200 g × 60% = 120 g. The range uses both ends of 190–210 g and 57–63% [1, 10:29–30] |
| **Without salt from the mother liquor** | **0.86** (0.74–0.99) | 86.7 g. See below. **ASSUMED** chemistry |
| Second batch, other modifiers, gross | 1.40 | 140.3 g of dry cake [1, 13:7] |
| Second batch, strength-corrected | 1.19 | 140.3 g × 85.4% strength against a standard liquid [1, 13:10] = 119.8 g |
| Dye solution in another patent | 0.95 | 769.4 g at 25% from 202.6 g of DNCB [3, 7:50–51] |

- **No percentage yield is given,** because the dye has no agreed molar mass.
- **The 85.4% is a colour strength, not a yield.** It only turns the mass of the second batch into an equal amount of standard dye.
  Its agreement with 1.19 shows no more than that the two batches are compatible, since the first has no reported strength.
- **The 0.95** may include salt or not. The patent does not say.

**Salt correction.** The cake was filtered without a washing step in the text, so its 80 g of water is taken as mother liquor
(**ASSUMED**).

1. Sodium in the melt: 1.803 mol from caustic soda + 0.714 mol from hydrosulfide = 2.517 mol.
2. All chlorine leaves as sodium chloride: 0.496 mol = 29.0 g.
3. The added acid leaves as sodium sulfate: 0.064 mol = 9.05 g.
4. The other sodium, 2.517 − 0.496 − 0.127 = 1.893 mol, leaves as thiosulfate (**ASSUMED**): 0.947 mol = 149.7 g.
5. The salts total 187.7 g in 450.9 g of water. The cake water carries 80 / 450.9 of them, or 33.3 g.
6. Dye: 120 − 33.3 = 86.7 g.

### Reference balance: thiosulfate case

**Basis:** the batch above scaled by 74 / 200 × 1,000 / 166.7 = 2.220 kg per g, the finishing charge scaled by 1,000 / 166.7, no
hydrogen sulfide released, and reaction water left out.

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| DNCB | 223.1 | **Liquid dye** | **1,000.0** |
| Sulfur | 159.8 | Overhead water, step 3 | 443.9 |
| Caustic soda, synthesis (100%) | 160.0 | Filtrate: water | 823.2 |
| Caustic soda, finishing (100%) | 90.0 | Filtrate: sodium thiosulfate | 273.3 |
| Sodium hydrosulfide, synthesis (100%) | 88.9 | Filtrate: sodium chloride | 52.9 |
| Sodium hydrosulfide, finishing (100%) | 62.9 | Filtrate: sodium sulfate | 16.5 |
| Glyoxal (100%) | 24.9 | Hydrogen sulfide to scrubber | 0 in this case |
| Sulfuric acid (100%) | 13.9 | Ammonia | **OPEN** |
| Water, synthesis and isolation | 1,444.7 | | |
| Water, finishing | 403.2 | | |
| Oxygen from air | **OPEN** | | |
| **Total** | **2,671.4** | **Total** | **2,609.8** |

**Residual: +61.4 kg, or 2.3% of the feed** (unrounded; the rounded totals differ by 61.6). It is left open and not spread over other streams. It holds
the reaction water, ammonia, any organic matter dissolved in the filtrate and the measuring error, minus the oxygen taken up.
The charge is measured, but the filtrate is not: its salts are *calculated* from sodium.

**The liquid contains** 192 kg of dye, 74 kg of salts from the mother liquor, 90 kg of caustic soda, 63 kg of hydrosulfide and
581 kg of water. The last three are as charged, before they react with the dye.

| Element, kg | In | Liquid | Filtrate | How it closes |
| --- | ---: | ---: | ---: | --- |
| Sulfur | 251.2 | 136.6 | 114.6 | By difference: the dye takes what the salts leave |
| Sodium | 205.9 | 100.3 | 105.6 | By the assumed salts |
| Chlorine | 39.0 | 6.9 | 32.1 | By the assumed salts |
| Nitrogen | 30.9 | **OPEN** | **OPEN** | At most 37.5 kg of ammonia, if all of it left that way |

The element rows check the arithmetic, not the plant. The sulfur left for the dye is 2.1 atoms per DNCB, a result of the
assumption and not an analysis.

**Water:** 1,848 kg in, 581 kg in the liquid, 1,267 kg out. Water for washing the cake is **OPEN**.

### Named cases

The split of the sulfur rests on assumptions, so the cases are **illustrations. The true value may lie outside them in either
direction.**

| kg per tonne of liquid | Thiosulfate case | Mixed-salt case | Vent case |
| --- | ---: | ---: | ---: |
| Sodium not bound to chloride or sulfate | All as thiosulfate | Half as thiosulfate, half as sulfite | All as thiosulfate |
| Sulfur released as hydrogen sulfide | 0% | 0% | 5% of the sulfur in the melt |
| Thiosulfate in the filtrate | 273.3 | 136.6 | 273.3 |
| Sulfite in the filtrate | 0 | 108.9 | 0 |
| **All salts in the filtrate** | **342.7** | **314.9** | **342.7** |
| Sulfur in the filtrate | 114.6 | 86.9 | 114.6 |
| Sulfur in the liquid | 136.6 | 164.3 | 125.8 |
| Hydrogen sulfide to the scrubber | 0 | 0 | 11.4 |
| Dye in the liquid | 192.4 | 198.4 | 192.4 |
| Residual of the total | +61.4 | +89.1 | +50.0 |

All percentages and splits in the first two rows are **ASSUMED**.

**Off-gas scrubber.** It is inside the boundary. In the vent case it takes up 11.4 kg of hydrogen sulfide with 13.4 kg of caustic
soda and gives 18.8 kg of sodium hydrosulfide (H₂S + NaOH → NaHS + H₂O). Returned to step 2, this would replace the same amount
of bought hydrosulfide. Complete uptake is **ASSUMED**, and the emission after the scrubber is **OPEN**.

### How the cake result moves the feeds

Every row makes 266 kg of dry cake solids. Salts are for the thiosulfate case.

| Cake result | DNCB | Sulfur | Caustic soda, synthesis | Salts in filtrate |
| --- | ---: | ---: | ---: | ---: |
| 190 g at 57% | 247 | 177 | 177 | 378 |
| **200 g at 60%** | **223** | **160** | **160** | **343** |
| 210 g at 63% | 202 | 145 | 145 | 313 |

The range is the spread the patent gives for its own batch, not a plant range.

### Checks

- **Another recipe in the same patent** charges 400 g of DNCB with 280 g of sulfur and 417 g of 43% hydrosulfide in the melt
  [1, 14:17–20]. That is 0.70 kg of sulfur and 0.45 kg of hydrosulfide per kg of DNCB, against 0.72 and 0.40 here.
- **Same loading in a second liquid:** 172.2 g of cake at 51.55% solids in 333.4 g of liquid [1, 13:7–9] is also 266 kg of solids per tonne.
- **Thiosulfate as a co-product:** a project profile of the Indian government describes a similar DNCB and polysulfide process and sells crystallised
  thiosulfate next to the dye [6, p. 118]. This supports thiosulfate as the main salt. No open licence was found for
  that document, so its amounts are not used. A maintainer may want to clear it, because it is the only plant-size set of
  feeds and utilities we found.

## Wastes

| Stream | Amount per tonne | Status |
| --- | ---: | --- |
| Filtrate | 1,166 kg, with 343 kg of salts | Thiosulfate case. Dissolved dye and organic matter **OPEN** |
| Overhead water | 444 kg | Sulfide and organic content **OPEN**. Reuse for dissolving is possible, not sourced |
| Hydrogen sulfide | 0 or 11 kg before the scrubber | Named cases only |
| Ammonia | **OPEN**, at most 37.5 kg | *Calculated* from the nitrogen in the DNCB |
| Spent air | **OPEN** | Air rate not reported |
| Sulfur dioxide | **OPEN** | Not mentioned in [1] |

**Washing moves salt from the product to the waste water.** A Chinese producer said that its cake is washed free of thiosulfate and
chloride when a stronger grade is needed, and that salt is added for a weaker one [4, p. 21]. Up to 74 kg of salt per tonne of
liquid could move this way.

## Energy

No measured plant value was found in a source we can use. These duties are *calculated* without heat losses or heat recovery.

| Item, per tonne of liquid | GJ | Arithmetic |
| --- | ---: | --- |
| Distilling water in step 3 | 1.00 | 443.9 kg × 2,256.5 kJ/kg |
| Heating the autoclave charge from 35 to 122 °C | 0.59 | 728 g × 2.220 = 1,616 kg × 4.18 kJ/(kg K) × 87 K. Water heat capacity is **ASSUMED** for the whole charge |
| Drying, powder variant only | 1.31 | 580.8 kg × 2,256.5 kJ/kg, evaporating the water in the liquid |
| Concentrating the filtrate to dryness, outside the boundary | 1.86 | 823.2 kg × 2,256.5 kJ/kg, single stage |
| Reaction heat | **OPEN** | The coupling is exothermic [1, pp. 6–7, ¶34–35]. No formation enthalpy was found for solid DNCB, sodium hydrosulfide or thiosulfate in [7], and none exists for the dye |
| Heating for hydrolysis, aeration and finishing | **OPEN** | |
| Electricity, cooling water, air | **OPEN** | |

The latent heat of water at 100 °C is from the IAPWS-95 functions in [7]. **Operating hours are OPEN.** No figure here depends on them.

## Library links

| Stream | Library entry | Relation |
| --- | --- | --- |
| **DNCB, 223 kg** | None | **Gap.** `chloronitrobenzenes-1` makes the mononitro compounds and excludes DNCB as a product |
| Sulfur, 160 kg | `sulfur-recovery-1` | Supplies the feed |
| Caustic soda, 250 kg | `chlor-alkali-1` | Supplies 50% solution, the strength used in the batch |
| Sodium hydrosulfide, 152 kg | [Hydrosulfide and polysulfide brief](1707-sodium-hydrosulfide-polysulfides.md) (#1707) | Its reference product is 45% solution, the strength used in the batch |
| Sulfuric acid, 14 kg | `sulfuric-acid-1` | Supplies the feed |
| Glyoxal, 25 kg | [Glyoxal brief](1021-glyoxal.md) | Only for the modified grade |
| Sodium sulfide | [Sulfate and sulfide brief](1364-sodium-sulfate-sodium-sulfide.md) (#1364) | Not used here. Bought by the Chinese producer in [4, p. 16] |
| Thiosulfate in the filtrate | [#1248](https://github.com/ChemE-as-Code/process-library/issues/1248) | Possible product if recovered |
| Liquid dye | [#1256](https://github.com/ChemE-as-Code/process-library/issues/1256) | Textile dyeing |

[#1193](https://github.com/ChemE-as-Code/process-library/issues/1193) surveys dyes in general.

## Hazards

**Not assessed.** This list shows what a review has to cover. It does not show that any design is safe.

| Material | US exposure limit [8] | US process safety threshold [9] | US risk management threshold [10] |
| --- | --- | --- | --- |
| Hydrogen sulfide | 20 ppm ceiling, 50 ppm peak for 10 min (Table Z-2) | 1,500 lb | 10,000 lb |
| DNCB | Not listed | 5,000 lb | Not listed |
| Sodium hydroxide | 2 mg/m³ | Not listed | Not listed |
| Sulfuric acid | 1 mg/m³ | Not listed | Not listed |

**Transport classes** in 49 CFR 172.101 [11]:

- DNCB, solid: 6.1, UN3441, packing group II.
- Alkali metal dinitrophenolates, dry or with less than 15% water: **1.3C, explosive**, with 6.1, UN0077. With at least 15% water: 4.1 with 6.1, UN1321.
- Hydrogen sulfide: 2.3 with 2.1, UN1053.

The thresholds apply to the amount held in a process. No inventory was estimated, so **whether they apply is OPEN**.

**To review first:** hydrogen sulfide when sulfide-bearing liquor meets acid or an autoclave is opened; the exothermic coupling and
the order of addition; DNCB, dinitrophenolate and any dry residue of them; hot concentrated caustic soda; ammonia in the off-gas; and dust in
the powder variant.

## Open points

1. **Ordinary grade:** cake mass of the same recipe without glyoxal.
2. **Filtrate analysis:** thiosulfate, sulfite, sulfate, sulfide, ammonia and dissolved dye. It replaces the largest assumption.
3. **Off-gas:** hydrogen sulfide and ammonia per batch, and the scrubber emission.
4. **Oxygen:** uptake and air rate in step 5.
5. **Washing:** water per tonne, and the salt left in the cake.
6. **Strength:** a colour strength for the reference liquid against a named standard.
7. **Utilities:** measured steam, electricity and water from a plant.
8. **Plant:** capacity, batch size, hours and route of one plant in operation.
9. **Patents not read:** Google Patents, the USPTO server and FreePatentsOnline limited or refused our requests. US 1,909,162, US 2,059,579 and US 2,418,816 came
   up in a search as patents on black sulfur dyes and may hold older recipes.

## Next deliverable

A **block flow diagram with a stream register** for 1,000 kg of liquid, with separate balances for sodium and sulfur. The
thiosulfate share, hydrogen sulfide release and wash ratio should be parameters.

## Priority recommendation

**Keep P3.** Look for an open DNCB route first, because it is the largest organic feed and nothing in the library supplies it.

## Source register

Facts and single values are restated in our own words. No table, figure or passage was copied.

**Used for numbers**

| No. | Source | Used for | Reuse terms |
| ---: | --- | --- | --- |
| 1 | Clariant, [EP 0 741 168 B1](https://data.epo.org/publication-server/rest/v1.2/patents/EP0741168NWB1/document.pdf), *Sulphur dyes*. Pages 6–8, 10, 13 and 14 | Recipe, conditions, cake and liquid masses | Published patent. The EPO offers its [EP full-text data for text analytics](https://www.epo.org/searching-for-patents/data/bulk-data-sets/text-analytics) under CC BY 4.0; the PDF itself carries no licence note |
| 2 | US International Trade Commission, [Sulfur Dyes from China and the United Kingdom, Publication 2602](https://www.usitc.gov/publications/701_731/pub2602.pdf), 1993, pp. I-6 to I-13 | Route, feeds, temperature, sold forms | US government work |
| 3 | Hoechst, [EP 0 592 838 B1](https://data.epo.org/publication-server/rest/v1.2/patents/EP0592838NWB1/document.pdf), 17 September 1997 (in German). Pages 3 and 7 | Reflux conditions, dye per DNCB | As [1] |
| 7 | Bell et al., [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2 | Atomic masses (`elements.periodic_table`), latent heat (`iapws`) | MIT |
| 8 | [29 CFR 1910.1000](https://www.ecfr.gov/current/title-29/section-1910.1000), Tables Z-1 and Z-2, as of 1 December 2026 | Exposure limits | US government work |
| 9 | [29 CFR 1910.119](https://www.ecfr.gov/current/title-29/section-1910.119), Appendix A, as of 1 December 2026 | Process safety thresholds | US government work |
| 10 | [40 CFR 68.130](https://www.ecfr.gov/current/title-40/section-68.130), as of 1 December 2026 | Risk management thresholds | US government work |
| 11 | [49 CFR 172.101](https://www.ecfr.gov/current/title-49/section-172.101), Hazardous Materials Table, as of 1 December 2026 | Transport classes | US government work |

Molar masses in g/mol from [7]: DNCB 202.552, NaOH 39.997, NaHS 56.063, NaCl 58.443, Na₂S₂O₃ 158.108, Na₂SO₄ 142.042,
Na₂SO₃ 126.043, H₂SO₄ 98.078, H₂S 34.081.

**Used for statements only, no process numbers taken**

| No. | Source | Used for | Reuse terms |
| ---: | --- | --- | --- |
| 4 | Government of India, Directorate General of Anti-Dumping, [Final Findings on Sulphur Black from China PR](https://dgtr.gov.in/sites/default/files/2024-07/adfin_sulphur_Black_ChinaPR.pdf), 24 September 2008 | Strength, washing, feeds of a Chinese producer | Reproduction needs permission. Facts only |
| 5 | Indian Chemical News, [Atul expands sulphur black manufacturing capacity](https://www.indianchemicalnews.com/chemical/atul-expands-sulphur-black-manufacturing-capacity-to-26000-mta-12706), 8 March 2022 | Producer | Copyright. Facts only |
| 6 | Small Industries Service Institute, Ahmedabad, [Sulphur Black Dye](https://web.archive.org/web/20101122182012/http://dcmsme.gov.in/publications/pmryprof/chemical/ch22.pdf), January 2003, printed pp. 117–121 | Thiosulfate as a co-product | No open licence found. Facts only |
