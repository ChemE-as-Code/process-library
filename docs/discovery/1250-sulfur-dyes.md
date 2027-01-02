---
stage: design-brief/v1
issue: 1250
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: out-of-taxonomy
family_note: dyes and pigments
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: present
---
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
- **Selected grade: a modified C.I. Sulphur Black 1 liquid at 85.4% of the strength of a similar standard liquid.** Strength,
  cake mass and recipe all come from the same laboratory batch.
- **One tonne of this liquid needs about 191 kg of DNCB, 137 kg of sulfur, 227 kg of caustic soda and 139 kg of sodium
  hydrosulfide** (both as 100%). This is *calculated* from that batch, not from a plant.
- **More dissolved salt leaves than dye.** The filtrate carries about 246 kg of salts per tonne of liquid, against about 154 kg
  of dye in the product. A further 25 kg of dye is predicted but not found in the cake. The amounts rest on an **ASSUMED** sulfur chemistry.
- **The press cake is not pure dye.** No washing is reported, so it holds salt. Counting the cake as dye overstates the yield.
- **Forming the thiosulfate would release about 1.2 GJ per tonne of liquid if air were the only oxidant.** The heat with the nitro groups
  as oxidant, and the heat of hydrolysis, are **OPEN**: no openly licensed enthalpies were found.
- **Main gaps:** hydrogen sulfide and ammonia released, oxygen taken up, washing, and all plant utilities.

**ASSUMED** marks a value chosen here, *calculated* our own arithmetic, and **OPEN** a value not found. Numbers in brackets
refer to the [source register](#source-register). Patent locations are page:line of the printed EP documents, which have one
text column per page.

## Product and scope

| Item | Choice | Basis |
| --- | --- | --- |
| Dye | C.I. Sulphur Black 1, C.I. No. 53185. In reduced form: C.I. Leuco Sulphur Black 1 | [3, 3:26–29]. Still the textile dye with the largest volume when the ITC report was written [2, p. I-6, note 7] |
| Sold form | Pre-reduced liquid, ready to use | Most sulfur dye made in the United States was sold this way [2, p. I-7] |
| **Functional unit** | **1,000 kg of liquid at the plant gate, at 85.4% of standard strength, made with 266 kg of dry press cake solids** | 172.2 g of cake at 51.55% solids in 333.4 g of liquid [1, 13:7–9] |
| Strength basis | 100% is a similarly formulated C.I. Sulphur Black 1 liquid, dyed at the same 150 g/l of liquid | [1, 13:10–11]. The standard is not named and its solids are not given |
| Same colour as 1,000 kg of the standard | 1,171 kg of this liquid if colour rises in proportion to dose; **more than 1,250 kg** by the dyeing at a higher dose | *Calculated*: 1,000 / 0.854. At 1.25 times the dose the colour reached only 96.3% [1, 13:11–12] |
| Modifiers | Glyoxylic acid and urea, added before thionation | [1, 13:3–4]. They belong to the measured batch. The ordinary grade leaves them out |
| Standardising water | Counted in the 1,000 kg | It is part of the sold product |

**Why this liquid:** it is the only batch we found with every charge from DNCB to the liquid, the cake mass **and** a measured strength.
Example 1 of the same patent gives a liquid too, but no strength.

**Strength is not a yield and not a dye content.** The 85.4% compares the colour of two liquids. It does not mean that the liquid or the cake holds 85.4% dye. In an Indian trade
case, the authority noted that no universal strength standard exists and that each producer or user sets its own
[4, p. 5, ¶10].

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

**Deployment of the selected configuration stays unverified.** The Sandoz record matches the feeds, the temperature and
the isolation with air. Sandoz also used sulfuric acid there; the batch balanced here needed none. The record gives no yield, charge ratio or salt load.

## Boundary and process chain

| | Content |
| --- | --- |
| **In** | DNCB, sulfur, caustic soda, sodium hydrosulfide, glyoxylic acid and urea (modifiers of the balanced batch only), water, air, heat, electricity |
| **Inside** | Hydrolysis, polysulfide make-up, coupling, thionation, aeration, acid adjustment, filtration, dissolving and standardising, storage, off-gas scrubber |
| **Internal flows** | Hydrogen sulfide to the scrubber, and the hydrosulfide it makes back to step 2 |
| **Out** | Liquid dye, overhead water, filtrate with salts, scrubbed off-gas |
| **Outside** | Production of the feeds, recovery of thiosulfate from the filtrate, waste water treatment, packing, dyeing |

| Step | What happens | Conditions in the batch |
| --- | --- | --- |
| 1. Hydrolysis | C₆H₃ClN₂O₄ + 2 NaOH → C₆H₃N₂O₅Na + NaCl + H₂O | 100 °C, 1–1.5 h [1, 10:15–16] |
| 2. Polysulfide | Sulfur dissolves in hydrosulfide and caustic soda | [1, 10:17–18]. Heating to 70–80 °C in a sister example [1, 13:19–21] |
| 3. Coupling | Phenolate is fed to hot polysulfide over 20 min. Exothermic [1, pp. 6–7, ¶34–35] | 90–100 °C, then 104–106 °C for 30 min while water distils off [1, 10:16–21] |
| 4. Thionation | Modifiers are added and the dye forms in a closed autoclave | 8 h at 122 °C [1, 13:3–5] |
| 5. Aeration | Air oxidises the dye, which precipitates | 65 °C, 2 h [1, 13:5–6] |
| 6. Isolation | Filtration. The pH was 7.64, so no acid was needed. Example 1 needed 25% sulfuric acid to reach 7.5 [1, 10:28–30] | [1, 13:6–7] |
| 7. Finishing | Cake dissolved in hydrosulfide, caustic soda and water | 2 h at reflux [1, 13:8–9] |

**No equation for the dye is given for steps 3 to 5.** The dye is a mixture whose composition for many sulfur dyes is not known
[2, p. I-6, note 8].

## Balance per tonne of liquid

### The batch

The basis is Example 15 of EP 0 741 168 B1 [1, 13:3–11]. It uses 700 g of coupling mass made as in Example 1 [1, 10:15–22].

| Charge | As charged | Contained | mol per mol DNCB |
| --- | ---: | ---: | ---: |
| DNCB | 100.5 g | 0.496 mol | 1.00 |
| Caustic soda, 50%, hydrolysis | 87 g | 43.5 g | 2.19 |
| Sulfur | 72 g | 2.245 mol | 4.53 |
| Sodium hydrosulfide, 45% | 89 g | 40.05 g | 1.44 |
| Caustic soda, 50%, polysulfide | 57.2 g | 28.6 g | 1.44 |
| Glyoxylic acid monohydrate | 20.25 g | 16.29 g as anhydrous acid | 0.44 |
| Urea | 11.2 g | 0.186 mol | 0.38 |
| **Result: press cake** | **272.12 g** | **140.3 g dry** (51.55%) | |

- **Polysulfide:** 1.44 mol of hydrosulfide and 4.53 mol of sulfur give 5.97 mol of sulfur atoms per mole of DNCB.
- **Water:** 400 g and 50 g are added, about 200 g distils off, and water then brings the mass to 700 g. That last addition
  is 855.7 − 200 = 655.7 g, so 44.3 g (*calculated*, taking 200 ml as 200 g of pure water).
- **Finishing:** 172.2 g of cake, 60 g of 50% caustic soda, 46.6 g of 45% hydrosulfide and 54.6 g of water add up to the reported
  333.4 g exactly, so no water is added or lost in this step.
- **Modified grade.** The modifiers reduce the loss of fabric strength on ageing. Their effect on yield and colour strength is
  **OPEN**, and no cake mass was found for the same recipe without them.

### Yield: gross, strength-corrected and salt-corrected

All rows are for the same batch: 140.3 g of dry cake from 100.5 g of DNCB.

| Measure | kg per kg DNCB | How |
| --- | ---: | --- |
| **Gross cake solids** | **1.40** | 140.3 g / 100.5 g |
| **Strength-corrected**, as cake solids of the standard liquid | **1.19** | 140.3 g × 0.854 = 119.8 g. **ASSUMED**: the standard also holds 266 kg of cake solids per tonne, because the patent calls it similarly formulated |
| Strength-corrected by dose | below 1.12 | 140.3 g / 1.25 = 112.2 g, because 1.25 times the dose still gave only 96.3% [1, 13:11–12]. Same assumption |
| **Salt-corrected**, as dye | **0.81** | 80.9 g. See below. **ASSUMED** chemistry |

- **Never apply a strength and a salt correction together.** Salt in the cake already lowers its strength, so doing both would remove the salt twice.
- **No percentage yield is given,** because the dye has no agreed molar mass.
- **On a strength basis,** the DNCB needed is 191 kg per tonne of this liquid, or 223 kg for the colour of one tonne of the standard
  (190.8 / 0.854). By dose it is more than 239 kg (190.8 × 1.25).

**Salt correction.** No washing is reported, so the 131.8 g of water in the cake is taken as mother liquor (**ASSUMED**).

1. Sodium in the melt: 1.803 mol from caustic soda + 0.714 mol from hydrosulfide = 2.517 mol.
2. All chlorine leaves as sodium chloride: 0.496 mol = 29.0 g.
3. The other sodium, 2.517 − 0.496 = 2.021 mol, leaves as thiosulfate (**ASSUMED**): 1.010 mol = 159.8 g.
4. The salts total 188.8 g in 419.3 g of water. The cake water carries 131.8 / 419.3 of them, or 59.3 g.
5. Dye: 140.3 − 59.3 = 80.9 g, from unrounded values.

**Independent check of the salt-free yield.** Another patent makes water-soluble dyes from a C.I. Leuco Sulphur Black 1 solution
and washes them free of salt [3, 7:50–57 and p. 8]. Each batch starts from 202.6 g of DNCB. We subtract the acid groups added there,
using the reported COO⁻ content. In Example 1 that content is 242.6 g × 10.5% / 44.01 = 0.579 mol, and each mole adds 80.0 g
(CH₂COONa in place of H):

| Example in [3] | Salt-free product | Dye without the added groups | kg per kg DNCB |
| --- | ---: | ---: | ---: |
| 1 | 242.6 g at 10.5% COO⁻ | 196.3 g | 0.97 |
| 2 | 227.3 g at 8.3% | 193.0 g | 0.95 |
| 3 | 252.6 g at 13.7% | 189.7 g | 0.94 |
| 4 (propionate, 94.0 g per mole) | 263.1 g at 9.9% | 207.4 g | 1.02 |

This gives **0.94–1.02 kg of salt-free dye per kg of DNCB**. It assumes that no other sodium and no free sulfur stay in the product (**ASSUMED**). The
0.81 of the reference is lower, so the salt correction may take out too much, or some dye stays in the filtrate.

### Reference balance: thiosulfate case

**Basis:** the synthesis is scaled by 172.2 / 272.12 × 1,000 / 333.4 = 1.898 kg per g, and the finishing charge by 1,000 / 333.4 = 2.999.
No hydrogen sulfide is released. The water rows include the water in the 50% and 45% solutions and in the glyoxylic acid monohydrate.

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| DNCB | 190.8 | **Liquid dye, 85.4% strength** | **1,000.0** |
| Sulfur | 136.7 | Overhead water, step 3 | 379.6 |
| Caustic soda, synthesis (100%) | 136.8 | Filtrate: water | 545.6 |
| Caustic soda, finishing (100%) | 90.0 | Filtrate: sodium thiosulfate | 207.9 |
| Sodium hydrosulfide, synthesis (100%) | 76.0 | Filtrate: sodium chloride | 37.7 |
| Sodium hydrosulfide, finishing (100%) | 62.9 | Off-gas after the scrubber | **OPEN** |
| Glyoxylic acid (anhydrous) | 30.9 | Ammonia | **OPEN** |
| Urea | 21.3 | | |
| Water, synthesis | 1,175.5 | | |
| Water, finishing | 330.6 | | |
| Oxygen from air | **OPEN** | | |
| **Total** | **2,251.5** | **Total** | **2,170.8** |

**Residual: +80.6 kg, or 3.6% of the feed** (unrounded; the rounded totals differ by 80.7). It is not spread over other streams.
The charge and the cake are measured. The filtrate is not: its salts are *calculated* from sodium.

**What the residual can be: the mass model.** The salts fix how much sulfur is oxidised. If the nitro groups of the DNCB are the only oxidant
(**ASSUMED**), the rest of the dye follows from atoms and electrons, per mole of DNCB:

1. The melt holds 1.439 mol of hydrosulfide and 4.526 mol of sulfur. The salts take 2 × 2.036 = 4.073 mol, so 1.892 mol of S is left for the dye.
2. Taking dye sulfur as S(0), the salts need 1.439 × 2 + 2.036 × 4 = 11.03 mol of electrons. The two nitro groups can take up 12.
3. That turns 11.03 / 6 = 1.838 nitro groups into amino groups. Each loses two O and gains two H, or 29.98 g.
4. Dye: 184.1 (dinitrophenol) − 55.1 + 1.892 × 32.06 = **189.7 g per mole of DNCB, 32.0% sulfur**. This is 0.94 kg per kg, at the lower end of the
   0.94–1.02 found above.

The model predicts 178.6 kg of dye per tonne of liquid. The cake holds 153.6 kg. **The other 25.0 kg is called unplaced dye.** It may be
dissolved or fine dye in the filtrate, or an error of the salt correction. Its place is **OPEN**. The residual then splits as follows:

| Part of the residual | kg | of which sulfur | of which nitrogen |
| --- | ---: | ---: | ---: |
| Unplaced dye | 25.0 | 8.0 | 3.7 |
| Glyoxylic acid and urea, whose products are not placed in any stream | 52.2 | 0 | 9.9 |
| Net reaction water | 3.4 | 0 | 0 |
| **Total** | **80.6** | **8.0** | **13.6** |

This is an explanation from assumed chemistry, not a measurement. It takes no oxygen from air. Any oxygen taken up would add to the input and change
the dye formula, so the model would no longer hold.

**The liquid contains** 154 kg of dye, 113 kg of salts from the mother liquor, 90 kg of caustic soda, 63 kg of hydrosulfide and
581 kg of water (rounded; they add up to 1,000 kg unrounded). The last three are as charged, before they react with the dye.

| Element, kg | In | Liquid | Filtrate salts | Unplaced | How it is split |
| --- | ---: | ---: | ---: | ---: | --- |
| Sulfur | 216.1 | 123.8 | 84.3 | 8.0 | Liquid: 49.1 in dye, 38.7 in salts, 36.0 in finishing hydrosulfide |
| Sodium | 187.3 | 112.0 | 75.3 | 0 | By the assumed salts |
| Chlorine | 33.4 | 10.5 | 22.9 | 0 | By the assumed salts |
| Nitrogen | 36.3 | 22.7 | 0 | 13.6 | Mass model with no ammonia. 3.7 in unplaced dye and 9.9 from urea |

- **One rule for all dye:** every kilogram of dye carries the same 32.0% of sulfur, whether it is in the cake or unplaced. The 8.0 kg of sulfur in the unplaced
  dye is therefore **not** counted in the liquid.
- **Ammonia** is **OPEN**. The limit is 44.1 kg, if all nitrogen of the DNCB and the urea left that way. That limit and the nitrogen row exclude each other.
- The rows check the arithmetic, not the plant. The 1.9 atoms of sulfur per DNCB are a result of the assumptions and not an analysis.

**Water:** 1,506 kg in, 581 kg in the liquid, 925 kg out. Water for washing the cake is **OPEN**.

### Named cases

The split of the sulfur rests on assumptions, so the cases are **illustrations. The true value may lie outside them in either
direction.**

| kg per tonne of liquid | Thiosulfate case | Mixed-salt case | Vent case |
| --- | ---: | ---: | ---: |
| Sodium not bound to chloride | All as thiosulfate | Half as thiosulfate, half as sulfite | All as thiosulfate |
| Sulfur released as hydrogen sulfide | 0% | 0% | 5% of the sulfur in the melt |
| **Feeds that change** | | | |
| Bought hydrosulfide, synthesis | 76.0 | 76.0 | 60.3 |
| Caustic soda, scrubber | 0 | 0 | 11.2 |
| Water, synthesis | 1,175.5 | 1,175.5 | 1,170.4 |
| **Total in** | **2,251.4** | **2,251.4** | **2,241.9** |
| **Outputs that change** | | | |
| Thiosulfate in the filtrate | 207.9 | 103.9 | 207.9 |
| Sulfite in the filtrate | 0 | 82.9 | 0 |
| All salts in the filtrate, with 37.7 of chloride | 245.6 | 224.5 | 245.6 |
| **Total out** | **2,170.9** | **2,149.8** | **2,170.9** |
| **Residual** | **+80.6** | **+101.7** | **+71.0** |
| **Mass model of the dye** | | | |
| Predicted dye, g per mole of DNCB | 189.7 | 222.3 | 183.1 |
| Predicted dye, kg per kg DNCB | 0.94 | 1.10 | 0.90 |
| Sulfur in the dye | 32.0% | 42.0% | 27.9% |
| Dye in the liquid | 153.6 | 163.3 | 153.6 |
| Unplaced dye | 25.0 | 46.1 | 18.8 |
| Modifiers | 52.2 | 52.2 | 52.2 |
| Net reaction water | 3.4 | 3.4 | 0.0 |
| **Sulfur** | | | |
| In | 216.1 | 216.1 | 207.1 |
| In the liquid | 123.8 | 133.5 | 117.5 |
| In the filtrate salts | 84.3 | 63.2 | 84.3 |
| In unplaced dye | 8.0 | 19.4 | 5.3 |

In each case, unplaced dye, modifiers and reaction water add up to the residual, and the three sulfur outputs add up to the sulfur in.
The salt-free check above gave 0.94–1.02 kg of dye per kg of DNCB. Only the thiosulfate case reaches that range, at its lower end. This supports it, but does not prove it.

All percentages and splits in the first two rows are **ASSUMED**. Totals are from unrounded values, so they can differ by 0.1 from the
sum of the rows.

**Off-gas scrubber, vent case.** The scrubber and its return are inside the boundary: H₂S + NaOH → NaHS + H₂O. Only its caustic soda crosses
the boundary.

| Internal flow | kg | Where it goes |
| --- | ---: | --- |
| Hydrogen sulfide into the scrubber | 9.6 | From the melt, 9.0 kg of sulfur |
| Caustic soda into the scrubber | 11.2 | Boundary input |
| **Scrubber in** | **20.8** | |
| Sodium hydrosulfide out | 15.7 | To step 2. Bought hydrosulfide falls from 76.0 to 60.3 |
| Water formed | 5.1 | To step 2 with the hydrosulfide. Bought water falls by 5.1 |
| **Scrubber out** | **20.8** | |

- **The hydrogen sulfide is not a boundary output.** Counting it as one and also returning its sulfur would count it twice.
- **The melt still gets its full charge** of 76.0 kg of hydrosulfide: 60.3 bought and 15.7 returned.
- **Sulfur closes:** 9.0 kg less is bought, 6.3 kg less ends in the liquid and 2.8 kg less in unplaced dye (rounded).
- **Sodium closes:** the caustic soda brings the 6.5 kg that the bought hydrosulfide no longer does.
- **The residual falls by 9.6 kg,** the mass of the hydrogen sulfide, because the measured cake mass is kept while the predicted dye falls by 6.2 kg and the reaction water by 3.4 kg.
- Water used to dissolve the caustic soda is part of the synthesis water. Complete uptake is **ASSUMED**, and the emission after the scrubber is **OPEN**.

### How the cake result moves the feeds

Every row makes 266 kg of dry cake solids from the same coupling mass. **Only the first row has a strength,** so the
rows are equal in solids and not in colour.

| Batch in [1] | Dry cake | kg per kg DNCB | DNCB | Sulfur | Caustic soda, synthesis |
| --- | ---: | ---: | ---: | ---: | ---: |
| **Example 15, reference** | **140.3 g** | **1.40** | **191** | **137** | **137** |
| Example 1, glyoxal, 200 g at 60% [1, 10:29–31] | 120.0 g | 1.19 | 223 | 160 | 160 |
| Example 1, lowest: 190 g at 57% | 108.3 g | 1.08 | 247 | 177 | 177 |
| Example 1, highest: 210 g at 63% | 132.3 g | 1.32 | 202 | 145 | 145 |
| Example 23, monoethanolamine, 209.29 g at 53.8% [1, 14:45–53] | 112.6 g | 1.12 | 238 | 170 | 171 |

The spread comes from different modifiers and different amounts of retained salt. It is not a plant range. The gross 1.19 of Example 1 equals the
strength-corrected 1.19 of Example 15 by chance: they are different measures.

### Checks

- **Another recipe in the same patent** charges 400 g of DNCB with 280 g of sulfur and 417 g of 43% hydrosulfide in the melt
  [1, 14:17–20]. That is 0.70 kg of sulfur and 0.45 kg of hydrosulfide per kg of DNCB, against 0.72 and 0.40 here.
- **Same loading in a second liquid:** Example 1 dissolves 74 g of cake at 60% solids to 166.7 g of liquid [1, 10:30–33]. This is also 266 kg of solids per tonne.
- **Thiosulfate as a co-product:** a project profile of the Indian government describes a similar DNCB and polysulfide process and sells crystallised
  thiosulfate next to the dye [6, p. 118]. This supports thiosulfate as the main salt. No open licence was found for
  that document, so its amounts are not used. A maintainer may want to clear it, because it is the only plant-size set of
  feeds and utilities we found.

## Wastes

| Stream | Amount per tonne | Status |
| --- | ---: | --- |
| Filtrate | 791 kg, with 246 kg of salts | Thiosulfate case. Dissolved dye and organic matter **OPEN** |
| Overhead water | 380 kg | Sulfide and organic content **OPEN**. Reuse for dissolving is possible, not sourced |
| Hydrogen sulfide | 0 or 9.6 kg before the scrubber | Named cases only. Internal flow; the emission after the scrubber is **OPEN** |
| Ammonia | **OPEN**, at most 44.1 kg | *Calculated* from the nitrogen in the DNCB and the urea |
| Spent air | **OPEN** | Air rate not reported |
| Sulfur dioxide | **OPEN** | Not mentioned in [1] |

**Washing moves salt from the product to the waste water.** A Chinese producer said that its cake is washed free of thiosulfate and
chloride when a stronger grade is needed, and that salt is added for a weaker one [4, p. 21]. Up to 113 kg of salt per tonne of
liquid could move this way in the thiosulfate case.

## Energy

No measured plant value was found in a source we can use. These duties are *calculated* without heat losses or heat recovery.

| Item, per tonne of liquid | GJ | Arithmetic |
| --- | ---: | --- |
| Distilling water in step 3 | 0.86 | 379.6 kg × 2,256.5 kJ/kg |
| Heating the autoclave charge from 35 to 122 °C | 0.50 | 731.45 g × 1.898 = 1,388 kg × 4.18 kJ/(kg K) × 87 K. Water heat capacity for the whole charge and the 35 °C start of Example 1 are **ASSUMED** |
| Reaction heat, thiosulfate formed with air only | −1.20 | See [Reaction heat](#reaction-heat). **Estimate** for one named case |
| Reaction heat, other oxidants and hydrolysis | **OPEN** | No openly licensed enthalpies found |
| Concentrating the filtrate to dryness, outside the boundary | 1.23 | 545.6 kg × 2,256.5 kJ/kg, single stage |
| Heating for hydrolysis, aeration and finishing | **OPEN** | |
| Electricity, cooling water, air | **OPEN** | |

The reaction heat is not subtracted from the heating duties. How much of it can be used depends on when it is released, which is **OPEN**.

The latent heat of water at 100 °C is from the IAPWS-95 functions in [7]. Its heat capacity is 17.995 cal/(mol K) [12, p. 13], or 4.18 kJ/(kg K). **Operating hours are OPEN.** No figure here depends on them.

### Drying, powder variant only

**The powder is dried from the press cake, not from the liquid.** The cake is mixed with water and dilution chemicals and evaporated to dryness
[2, p. I-12]. The caustic soda, hydrosulfide and water of step 7 are never added. This duty is therefore **per tonne of dry cake solids**, and it is
not added to the table above.

| Cake solids | Water, kg per tonne of dry solids | Evaporation, GJ | Heating that water from 25 to 100 °C, GJ |
| --- | ---: | ---: | ---: |
| **51.55%, reference batch** | **940** | **2.12** | **0.29** |
| 57%, Example 1 low | 754 | 1.70 | 0.24 |
| 63%, Example 1 high | 587 | 1.33 | 0.18 |

- **Arithmetic for the reference:** 1,000 × (1 − 0.5155) / 0.5155 = 939.9 kg; × 2,256.5 kJ/kg = 2.12 GJ; 939.9 × 4.18 × 75 = 0.29 GJ.
- **Added slurry water is OPEN.** Each extra 100 kg needs another 0.23 GJ to evaporate and 0.03 GJ to heat.
- **Diluent is OPEN.** With a dry diluent share *d* in the powder, the duty per tonne sold is (1 − *d*) times the value above.
- **Not included:** heating the solids, residual moisture in the powder (taken as zero) and dryer losses.
- **DNCB:** one tonne of dry cake solids needs 1,000 / 1.396 = 716 kg. Its strength as a powder is **OPEN**; the 85.4% holds for the liquid.
- **Compared with one tonne of liquid:** the same 266 kg of cake solids would need 0.56 GJ of evaporation.

### Reaction heat

The patent says only that the coupling is exothermic [1, pp. 6–7, ¶34–36]. No formation enthalpy exists for the dye. **Only one part can be
estimated from openly usable values:** the formation of thiosulfate at 25 °C with oxygen from air.

**Formation enthalpies** from NBS Technical Note 270-3 [12], converted with 4.184 kJ/kcal. Sulfur and oxygen are zero.

| Species | kcal/mol | kJ/mol | Page in [12] |
| --- | ---: | ---: | ---: |
| OH⁻ in water | −54.970 | −230.0 | 12 |
| H₂O, liquid | −68.315 | −285.8 | 13 |
| S₂O₃²⁻ in water | −155.9 | −652.3 | 47 |
| HS⁻ in water | −4.2 | −17.6 | 47 |

| Reaction | Arithmetic | kJ per mol thiosulfate |
| --- | --- | ---: |
| A. 2 HS⁻ + 2 O₂ → S₂O₃²⁻ + H₂O | −652.3 − 285.8 + 2 × 17.6 | −903.0 |
| B. 2 S + 2 OH⁻ + O₂ → S₂O₃²⁻ + H₂O | −652.3 − 285.8 + 2 × 230.0 | −478.1 |

Per mole of DNCB, the thiosulfate case makes 1.439 / 2 = 0.720 mol of thiosulfate from hydrosulfide and 2.036 − 0.720 = 1.317 mol from sulfur.

- **Air-only case:** 0.720 × 903.0 + 1.317 × 478.1 = **1,280 kJ released per mole of DNCB**. With 190.8 / 202.552 = 0.942 kmol of DNCB, this is
  **1.20 GJ per tonne of liquid**.
- **This case is not the mass model.** It needs 83 kg of oxygen per tonne of liquid (2 × 0.720 + 1.317 = 2.756 mol per mole of DNCB). The mass model
  takes none, because there the nitro groups oxidise the sulfur. The two are separate assumptions: do not combine this heat with the residual or the
  dye formula above.
- **Nitro groups as oxidant: OPEN.** This needs enthalpies for a nitro and an amino compound, and none with an open licence was found. Active
  Thermochemical Tables list nitrobenzene and aniline, but no licence is stated on the pages we read.
- **Hydrolysis of DNCB: OPEN.** No openly licensed enthalpy was found for solid DNCB or 2,4-dinitrophenol.
- **Also left out:** bonds between sulfur and the ring, ring closure, dissolving sulfur, the modifiers, heats of dilution and the step from 25 °C to the
  process temperature. The true heat may be higher or lower than 1.20 GJ.
- **Not for safety design.** The heat rate, the adiabatic temperature rise and any decomposition heat of the dinitro compounds are **OPEN** and need calorimetry.

## Library links

| Stream | Library entry | Relation |
| --- | --- | --- |
| **DNCB, 191 kg** | None | **Gap.** `chloronitrobenzenes-1` makes the mononitro compounds and excludes DNCB as a product |
| Sulfur, 137 kg | `sulfur-recovery-1` | Supplies the feed |
| Caustic soda, 227 kg | `chlor-alkali-1` | Supplies 50% solution, the strength used in the batch |
| Sodium hydrosulfide, 139 kg | [Hydrosulfide and polysulfide brief](1707-sodium-hydrosulfide-polysulfides.md) (#1707) | Its reference product is 45% solution, the strength used in the batch |
| Sulfuric acid, 0 kg | `sulfuric-acid-1` | Only for a batch that ends above pH 7.5 after aeration |
| Glyoxylic acid, 31 kg, and urea, 21 kg | [Glyoxal brief](1021-glyoxal.md) for the related glyoxal | Only for the modified grade |
| Sodium sulfide | [Sulfate and sulfide brief](1364-sodium-sulfate-sodium-sulfide.md) (#1364) | Not used here. Bought by the Chinese producer in [4, p. 16] |
| Thiosulfate in the filtrate | [#1248](https://github.com/ChemE-as-Code/process-library/issues/1248) | Possible product if recovered |
| Liquid dye | [#1256](https://github.com/ChemE-as-Code/process-library/issues/1256) | Textile dyeing |

[#1193](https://github.com/ChemE-as-Code/process-library/issues/1193) surveys dyes in general.

## Hazards

**Not assessed.** This list shows what a review has to cover. It does not show that any design is safe.

| Material | US exposure limit [8] | US process safety threshold [9] | US risk management threshold [10] |
| --- | --- | --- | --- |
| Hydrogen sulfide | Ceiling 20 ppm; conditional peak 50 ppm (Table Z-2, conditions below) | 1,500 lb | 10,000 lb |
| DNCB | Not listed | 5,000 lb | Not listed |
| Sodium hydroxide | 2 mg/m³ | Not listed | Not listed |
| Sulfuric acid | 1 mg/m³ | Not listed | Not listed |

**Hydrogen sulfide peak, full conditions** [8, paragraph (b)(2) and Table Z-2]. Exposure may not exceed the 20 ppm ceiling at any time during an
8-hour shift, with one exception. A peak above 20 ppm is allowed only if **all** of these hold:

- it does not exceed 50 ppm;
- it lasts no more than 10 minutes;
- it happens only once in the 8-hour shift;
- **no other measurable exposure to hydrogen sulfide occurs** during that shift.

A shift with any other measurable exposure therefore has no peak allowance, and 20 ppm is the limit throughout. Table Z-2 gives no 8-hour average for
hydrogen sulfide. These are the federal general industry limits; which rules apply to a given plant is **OPEN**.

**Transport classes** in 49 CFR 172.101 [11]:

- DNCB, solid: 6.1, UN3441, packing group II.
- Alkali metal dinitrophenolates, dry or with less than 15% water: **1.3C, explosive**, with 6.1, UN0077. With at least 15% water: 4.1 with 6.1, UN1321.
- Hydrogen sulfide: 2.3 with 2.1, UN1053.

The thresholds apply to the amount held in a process. No inventory was estimated, so **whether they apply is OPEN**.

**To review first:** hydrogen sulfide when sulfide-bearing liquor meets acid or an autoclave is opened; the exothermic coupling and
the order of addition; DNCB, dinitrophenolate and any dry residue of them; hot concentrated caustic soda; ammonia in the off-gas; and dust in
the powder variant.

## Open points

1. **Ordinary grade:** cake mass and strength of the same recipe without modifiers.
2. **Unplaced dye and filtrate analysis:** thiosulfate, sulfite, sulfate, sulfide, ammonia and dissolved dye. It replaces the largest assumption.
3. **Off-gas:** hydrogen sulfide and ammonia per batch, and the scrubber emission.
4. **Oxygen:** uptake and air rate in step 5.
5. **Washing:** water per tonne, and the salt left in the cake.
6. **Strength:** the name and solids content of the standard behind the 85.4%, and a strength for the powder.
7. **Reaction heat:** calorimetry of the coupling and the thionation, or openly licensed enthalpies for DNCB, dinitrophenol, nitrobenzene and aniline.
8. **Utilities:** measured steam, electricity and water from a plant.
9. **Plant:** capacity, batch size, hours and route of one plant in operation.
10. **Patents not read:** Google Patents, the USPTO server and FreePatentsOnline limited or refused our requests. US 1,909,162, US 2,059,579 and US 2,418,816 came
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
| 1 | Clariant, [EP 0 741 168 B1](https://data.epo.org/publication-server/rest/v1.2/patents/EP0741168NWB1/document.pdf), *Sulphur dyes*. Pages 6–8, 10, 13 and 14 | Recipe, conditions, cake and liquid masses, strength | **CC BY 4.0** through the EPO full-text data set, see [Licence of the patent data](#licence-of-the-patent-data) |
| 2 | US International Trade Commission, [Sulfur Dyes from China and the United Kingdom, Publication 2602](https://www.usitc.gov/publications/701_731/pub2602.pdf), 1993, pp. I-6 to I-13 | Route, feeds, temperature, sold forms | US government work |
| 3 | Hoechst, [EP 0 592 838 B1](https://data.epo.org/publication-server/rest/v1.2/patents/EP0592838NWB1/document.pdf), 17 September 1997 (in German). Pages 3, 7 and 8 | Reflux conditions, salt-free dye per DNCB | As [1] |
| 7 | Bell et al., [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2 | Atomic masses (`elements.periodic_table`), latent heat (`iapws`). No formation enthalpies are taken from it | MIT |
| 8 | [29 CFR 1910.1000](https://www.ecfr.gov/current/title-29/section-1910.1000), Tables Z-1 and Z-2, as of 1 December 2026 | Exposure limits | US government work |
| 9 | [29 CFR 1910.119](https://www.ecfr.gov/current/title-29/section-1910.119), Appendix A, as of 1 December 2026 | Process safety thresholds | US government work |
| 10 | [40 CFR 68.130](https://www.ecfr.gov/current/title-40/section-68.130), as of 1 December 2026 | Risk management thresholds | US government work |
| 11 | [49 CFR 172.101](https://www.ecfr.gov/current/title-49/section-172.101), Hazardous Materials Table, as of 1 December 2026 | Transport classes | US government work |
| 12 | US National Bureau of Standards, [Technical Note 270-3](https://nvlpubs.nist.gov/nistpubs/Legacy/TN/nbstechnicalnote270-3.pdf), *Selected Values of Chemical Thermodynamic Properties*, January 1968. Pages 12, 13 and 47, read on the page images | Formation enthalpies of OH⁻, H₂O, S₂O₃²⁻ and HS⁻; heat capacity of water | US government work |

### Licence of the patent data

- **Grant:** the EPO licenses its data set *EP full-text data for text analytics* under the
  [Creative Commons Attribution 4.0 International licence](https://creativecommons.org/licenses/by/4.0/). See the
  [user guide, version 1.4](https://link.epo.org/web/ep_full_text_data_for_text_analytics-user_guide_v1.4_en.pdf), section 2.2, p. 5.
- **Coverage:** all EP publications from 1978 to January 2019 in the edition that the guide describes (p. 5), with the description text of B1 documents (p. 9). Both patents, of
  1999 [1] and 1997 [3], fall inside this range.
- **Limit of this check:** we read the two patents as PDF files on the EPO publication server, and did not open the data set itself. The PDF files carry no licence note, and the
  [EPO website terms](https://www.epo.org/en/terms-of-use/terms-and-conditions-use-website-european-patent-office) do not grant one. All numbers used here are in the description text, not in drawings.
- **Attribution:** source of the numbers from [1] and [3]: European Patent Office, EP full-text data, CC BY 4.0. **Changes made:** single values were selected, restated in our own words,
  converted and scaled to one tonne of liquid.
- The licence covers the data. It grants no right under any patent.

Molar masses in g/mol from [7]: DNCB 202.552, NaOH 39.997, NaHS 56.063, NaCl 58.443, Na₂S₂O₃ 158.108,
Na₂SO₃ 126.043, H₂S 34.081, glyoxylic acid 74.035 (monohydrate 92.051), urea 60.055.

**Used for statements only, no process numbers taken**

| No. | Source | Used for | Reuse terms |
| ---: | --- | --- | --- |
| 4 | Government of India, Directorate General of Anti-Dumping, [Final Findings on Sulphur Black from China PR](https://dgtr.gov.in/sites/default/files/2024-07/adfin_sulphur_Black_ChinaPR.pdf), 24 September 2008 | Strength, washing, feeds of a Chinese producer | Reproduction needs permission. Facts only |
| 5 | Indian Chemical News, [Atul expands sulphur black manufacturing capacity](https://www.indianchemicalnews.com/chemical/atul-expands-sulphur-black-manufacturing-capacity-to-26000-mta-12706), 8 March 2022 | Producer | Copyright. Facts only |
| 6 | Small Industries Service Institute, Ahmedabad, [Sulphur Black Dye](https://web.archive.org/web/20101122182012/http://dcmsme.gov.in/publications/pmryprof/chemical/ch22.pdf), January 2003, printed pp. 117–121 | Thiosulfate as a co-product | No open licence found. Facts only |
