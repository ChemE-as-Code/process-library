# Cough remedies: guaifenesin and dextromethorphan syrup in 237 mL bottles

[Issue #932](https://github.com/ChemE-as-Code/process-library/issues/932) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · priority P3

**Proposed brief, unreviewed.** Calculation maturity is not assessed and no process ID is reserved.

**Recommendation: model one over-the-counter cough syrup with 100 mg guaifenesin and 10 mg dextromethorphan
hydrobromide per 5 mL, made in 4,000 L batches and filled into 237 mL bottles.** At 250 batches a year (ASSUMED) that is
about 1,190 t of syrup. The functional unit is 1 t of declared net syrup in closed bottles at the plant gate. The route is
dissolve, blend, adjust to volume and fill, with no reaction. Making the two active ingredients and the bottles is outside.

Per tonne, the screening case needs about 1,031 kg of ingredients. Half of that is high fructose corn syrup, and under
2 % is active ingredient. The only heating step in the recipe takes about 27 MJ, less than the 42 MJ for hot
cleaning water under our assumptions. The losses, cleaning volumes and most densities behind these figures are assumptions.

Numbers in brackets refer to the [source register](#source-register). **ASSUMED** marks our own choices, *calculated*
marks our arithmetic, and **OPEN** marks what we could not source.

## Product and boundary

| Item | Reference case | Basis |
| --- | --- | --- |
| Strength | 100 mg guaifenesin and 10 mg dextromethorphan hydrobromide per 5 mL | Label [1, active ingredients and strength fields]. Same strength in the patent recipe [2, 7:1–25] |
| Pack | 237 mL bottle | Label [1, How supplied]. Bottle material not stated there |
| **Functional unit** | **1,000 kg of declared net syrup in 3,440 closed bottles, at the plant gate** | *Calculated*: 1,000 / (0.237 × 1.2264) |
| Batch | 4,000 L, or 4,906 kg of bulk syrup | Size from [3] and [4]. Mass *calculated* |
| Yearly output | 250 batches, 1,190 t net, 4.1 million bottles | 250 batches ASSUMED, the rest *calculated* |

- **Inside:** receiving and testing, weighing, melting, dissolving, blending, final volume, filling, capping and
  equipment cleaning. Purified water is made on site.
- **Outside:** making the active ingredients, the other ingredients and the bottle; distribution, use and disposal.
  Closures, dosing cups, labels, cartons and pallets are **OPEN**.
- This brief makes no statement on medical use or effect.

**Why this product.** Both active ingredients and their combination are named in the US over-the-counter monograph
[5, PDF pp. 6, 7 and 9, item (h)]. Current labels show the product on the market. One patent example has the same strength
and gives a charge for every ingredient except the water, which it fills up to volume.

## Forms and demonstrated scale

| Form | Example on the market | Demonstrated scale | Decision |
| --- | --- | --- | --- |
| **Syrup** | Label [1] | A permit for a plant in Elkhart, Indiana, describes a cough syrup line of 375 US gal/h (1,420 L/h, *calculated*). It has two mixing vessels of 1,520 gal and two process vessels of 1,360 gal [6, p. 4, item A.2(a)]. Adragos states batches up to 4,000 L in Leipzig [3]. A supplier describes a line for Cinfa with a 4,000 L reactor and a 400 L premix reactor [4] | **Selected.** It has a named line, a rate, vessel sizes and a recipe |
| **Lozenge** | Dextromethorphan lozenge, 5 mg, on an isomalt and starch hydrolysate base [7] | Ricola states nine billion herb drops a year [8]. Those are herb drops, not this medicine. Tonnage and medicated lozenge output are **OPEN** | Not selected. It adds cooking, forming and cooling, which the [confectionery brief](929-confectionery.md) covers |
| **Dry powder in sachets** | Packets with 20 mg dextromethorphan hydrobromide and 500 mg paracetamol on a sucrose base [9] | Haleon announced a new unit in Cape Town for 1,200 sachets a minute [10]. The article does not tie it to a cough product. Batch size and tonnage are **OPEN** | Not selected. Dry blending and filling only, and no open recipe with charges was found |

- **What the permit proves.** It authorised construction and describes capacity. It is not a production record. The
  copy we read has no issue date filled in; the application is from December 1998 and the public notice from August 1999
  [6, PDF pp. 23 and 31]. Whether the line was built or still runs is **OPEN**.
- At 8,760 h a year (ASSUMED) 375 gal/h would be 12,400 m³ a year (*calculated*). That is a ceiling, not an output.
- The supplier catalogue linked in the issue shows products for sale. It gives no manufacturing scale and is not used here.
- **Total market tonnage for this syrup is OPEN.**

## Recipe

The charges come from Example 7 of US 5,563,177 [2, 7:1–25], which is written per litre. The two right-hand columns are
*calculated*.

| Ingredient | Per litre in the patent | Density used, kg/L | g/L | Per 4,000 L batch, kg |
| --- | ---: | ---: | ---: | ---: |
| Guaifenesin | 20.0 g | – | 20.0 | 80.0 |
| Dextromethorphan hydrobromide | 2.0 g | – | 2.0 | 8.0 |
| Polyethylene glycol 1450 | 70.0 g | – | 70.0 | 280.0 |
| Propylene glycol | 150 mL | 1.04 [11] | 156.0 | 624.0 |
| Glycerin | 50 mL | 1.261 [12] | 63.1 | 252.2 |
| High fructose corn syrup "95" | 450 mL | 1.38 ASSUMED | 621.0 | 2,484.0 |
| Sorbitol solution | 50 mL | 1.30 (note b) | 65.0 | 260.0 |
| Menthol | 0.24 g | – | 0.2 | 1.0 |
| Citric acid, anhydrous | 6.0 g | – | 6.0 | 24.0 |
| Sodium benzoate | 1.5 g | – | 1.5 | 6.0 |
| Saccharin sodium | 5.6 g | – | 5.6 | 22.4 |
| Colour and sweetener | 1.1 g | – | 1.1 | 4.4 |
| Sodium carboxymethylcellulose | 2.5 g | – | 2.5 | 10.0 |
| Flavour | 0.6 mL | 1.0 ASSUMED | 0.6 | 2.4 |
| Purified water | To 1 L | 0.998 ASSUMED | 211.8 | 847.3 |
| **Sum** | **1 L** | | **1,226.4** | **4,905.7** |

- **a) Corn syrup.** A US Coast Guard sheet gives a specific gravity of 1.4 at 37 °C for ordinary corn syrup [13]. We use
  1.38 and 77 % dry solids for the fructose syrup, both ASSUMED. The number 95 is printed in the patent and not explained there.
- **b) Sorbitol solution.** ASSUMED 70 % sorbitol. From 1.49 for sorbitol [14] and ideal mixing: 1 / (0.70/1.49 + 0.30/1.00) = 1.30 kg/L.
- **c) Menthol.** The 5 mL column prints "1.20 ML". The per-litre column gives 0.24 g, which equals 1.2 mg per 5 mL. We use the per-litre value.

**The water is estimated, because the patent does not state it.**

1. Weighed solids: 20 + 2 + 70 + 0.24 + 6 + 1.5 + 5.6 + 1.1 + 2.5 = 108.9 g/L.
2. Their volume at 1.25 kg/L (ASSUMED): 108.9 / 1.25 = 87 mL.
3. Measured liquids: 150 + 50 + 450 + 50 + 0.6 = 700.6 mL.
4. Water: 1,000 − 700.6 − 87 = 212 mL, assuming volumes simply add.

This is 21 mL per 100 mL. Claim 4 of the patent, whose ranges include this recipe's amounts, gives about 15 to 35 mL of
water [2, 7:53–8:8]. So the estimate is plausible, but the patent gives **no measured density**, and the final
1.226 kg/L needs a check in the laboratory.

| Changed input | Water, mL/L | Syrup density, kg/L |
| --- | ---: | ---: |
| **Reference** | **212** | **1.226** |
| Solids at 1.10 kg/L | 200 | 1.215 |
| Solids at 1.50 kg/L | 227 | 1.241 |
| Corn syrup at 1.35 kg/L | 212 | 1.213 |
| Corn syrup at 1.41 kg/L | 212 | 1.240 |
| Mixing shrinks the volume by 20 mL/L | 232 | 1.246 |

**Is this a sold recipe?** Not exactly. Label [1] has the same strength and also lists high fructose corn syrup, glycerin,
menthol, citric acid, sodium benzoate and saccharin. It does not list polyethylene glycol, propylene glycol or
carboxymethylcellulose. Another syrup of the same strength uses maltitol and sorbitol instead of corn syrup [15]. A simpler recipe
without the polyethylene glycol would not need the melting step.

## Process outline

The order follows Example 1 [2, 3:53–4:2]. Example 7 refers back to it through Examples 3 and 2. Amounts in brackets are
that example's split, *calculated* per 4,000 L.

| Step | Conditions | Basis |
| --- | --- | --- |
| 1. Test and release ingredients | Test glycerin, propylene glycol, sorbitol solution and polyethylene glycol for toxic glycols | See [hazards](#hazards) |
| 2. Melt polyethylene glycol, add most of the propylene glycol (500 L) | 50 to 60 °C | [2, 3:53–55] |
| 3. Dissolve both active ingredients in the melt | Time **OPEN** | [2, 3:55–56] |
| 4. Disperse the cellulose in glycerin. Add it to benzoate and saccharin in water (480 L) | At least 30 min, until thick | [2, 3:56–62] |
| 5. Add step 4 to the melt, then sorbitol solution and corn syrup | Stirred | [2, 3:62–65] |
| 6. Dissolve menthol in the remaining propylene glycol (100 L) and add | Room temperature ASSUMED | [2, 3:65–66] |
| 7. Dissolve citric acid in water (80 L) and add. Add flavour and colour | pH 3.45 in Example 7 | [2, 3:67–4:2 and 7:29] |
| 8. Fill up with purified water (about 290 L) and mix | Time **OPEN** | [2, 4:1–2] |
| 9. Filter, fill 237 mL bottles, cap, check weight and code | 1,420 L/h, so 2.8 h for one batch | Rate from [6, p. 4]. Filter ASSUMED |
| 10. Drain, wash and rinse | After each batch, ASSUMED | See [cleaning](#cleaning-and-wastewater) |

- **The patent work was done in flasks**, at 500 mL or 1 L. Dissolving and thickening times at 4,000 L are **OPEN**.
- **The bulk is viscous:** about 200 cP for Example 7 [2, 7:29–31]. That raises the film left in pipes and vessels.
- **No cooler seems needed.** Mixing 32 MJ of heat into 1 m³ of syrup warms it by about 9 K (*calculated* with a heat
  capacity of 2.9 kJ/(kg K), ASSUMED).

## Mass balance per tonne

ASSUMED, with no plant source found: 1.5 % of the bulk stays in vessels, filter and lines; 1.0 % is lost as start-up product and rejected
bottles; bottles are overfilled by 0.5 %.

1. Syrup needed in good bottles: 1,000 × 1.005 = 1,005.0 kg.
2. Charge: 1,005.0 / (1 − 0.015 − 0.010) = **1,030.8 kg**, or 0.840 m³.
3. Each ingredient: (g/L ÷ 1,226.4) × 1,030.8. For guaifenesin: 20 / 1,226.4 × 1,030.8 = 16.8 kg.

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| High fructose corn syrup | 521.9 | Syrup in good bottles, of which 5.0 is overfill | 1,005.0 |
| Purified water | 178.0 | Residue in equipment, to wash water | 15.5 |
| Propylene glycol | 131.1 | Start-up product and rejected bottles | 10.3 |
| Polyethylene glycol 1450 | 58.8 | | |
| Sorbitol solution | 54.6 | | |
| Glycerin | 53.0 | | |
| Guaifenesin | 16.8 | | |
| Citric acid | 5.0 | | |
| Saccharin sodium | 4.7 | | |
| Sodium carboxymethylcellulose | 2.1 | | |
| Dextromethorphan hydrobromide | 1.7 | | |
| Sodium benzoate | 1.3 | | |
| Colour, sweetener, flavour and menthol | 1.6 | | |
| **Total in** | **1,030.6** | **Total out** | **1,030.8** |

- **Residual (in − out): −0.2 kg, or 0.02 %.** It comes only from rounding the rows. The balance closes **by construction**, because the charge is
  calculated from the losses. It does not support the loss rates.
- **Not included:** water evaporating from the warm vessel and dust from weighing. Both are **OPEN**.
- **Independent check on strength:** 20 g/L × 5 mL = 100 mg and 2 g/L × 5 mL = 10 mg, which match label [1].
- **Active ingredient lost:** 25.8 / 1,030.8 = 2.5 %, or 0.42 kg of guaifenesin and 0.04 kg of dextromethorphan hydrobromide.

| Case | Residue | Rejects | Overfill | Charge, kg |
| --- | ---: | ---: | ---: | ---: |
| Low | 0.5 % | 0.5 % | 0.2 % | 1,012.1 |
| **Reference** | **1.5 %** | **1.0 %** | **0.5 %** | **1,030.8** |
| High | 3.0 % | 3.0 % | 2.0 % | 1,085.1 |

All three cases are ASSUMED. The true values may lie outside them.

**Bottles.** A CC BY study weighed a 200 mL glass cough syrup bottle at 126.1 g and proposes a 28.3 g PET bottle
instead [16, pp. 5 and 10]. We scale both by volume to 237 mL (ASSUMED) and count 3,440 good and 35 rejected bottles.

| Bottle | Mass each, g | kg per tonne of syrup |
| --- | ---: | ---: |
| PET | 33.5 | 117 |
| Glass | 149.4 | 519 |

**The choice of bottle is the largest open mass flow.** A glass bottle adds more than half the mass of the syrup.

## Utilities

No measured energy or water figure for a syrup line was found. All rows below are screening estimates.

### Heat (calculated)

| Load | Steps | MJ per tonne |
| --- | --- | ---: |
| Melting polyethylene glycol, 20 to 60 °C | 70 kg/m³ × (2.1 × 40 + 180) kJ/kg = 18.5 MJ/m³ | 15.5 |
| Warming propylene glycol, 20 to 60 °C | 130 kg/m³ × 2.59 × 40 = 13.5 MJ/m³ | 11.3 |
| **Process heat** | 32.0 MJ/m³ × 0.840 m³ | **26.8** |
| Hot wash and hot rinse, 15 to 75 °C | 800 kg × 4.18 × 60 = 201 MJ per batch, × 0.210 batches per tonne | **42.2** |

- The heat capacity of propylene glycol is 0.618 Btu/(lb °F), or 2.59 kJ/(kg K), at 100 °F [11, item 9.21]. The values for
  polyethylene glycol (2.1 kJ/(kg K) and 180 kJ/kg melting heat) and for water are ASSUMED.
- This is heat delivered to the material. Boiler, pipe and vessel losses are **OPEN**.
- Some manufacturers rely on heat during compounding to control microbes, according to FDA [17]. Heating the whole
  batch from 20 to 80 °C would take about 1,031 × 2.9 × 60 = 179 MJ per tonne (*calculated*). Whether this product needs it is **OPEN**.

### Electricity

| Use | kWh per tonne | Basis |
| --- | ---: | --- |
| Stirrers | 4.2 | 5 kW for 4 h per batch, ASSUMED |
| Filler and capper | 5.9 | 10 kW for 2.8 h per batch, ASSUMED |
| Purified water unit, pumps, compressed air, packing | **OPEN** | |
| Ventilation of production rooms | **OPEN** | Could exceed the lines above |

Do not add these lines up as a plant total. One measured plant shows why:

- A US energy audit from 2017 covers a Californian maker of generic liquid over-the-counter drugs. It used 3,073,333 kWh of
  electricity and 8,773 MMBtu (9,256 GJ) of natural gas in a year, for 8,000,000 units [18, sheet ASSESS, ID SD0545].
- That is 0.38 kWh and 1.16 MJ per unit (*calculated*). **The unit is left blank in the record**, so no figure per tonne can be derived.
- If one unit were one 237 mL bottle, it would be about 1,320 kWh and 4.0 GJ per tonne. This is an illustration only, but it
  shows that rooms and services could matter far more than mixing.

### Water

| Use | kg per tonne | Basis |
| --- | ---: | --- |
| Purified water in the product | 178 | Mass balance |
| Purified water, final rinse | 84 | 400 kg per batch, ASSUMED |
| Tap water, first rinse and wash | 168 | 2 × 400 kg per batch, ASSUMED |
| Reject of the purified water unit | 87 | 75 % recovery, ASSUMED: 262 / 0.75 − 262 |
| **Fresh water in total** | **517** | *Calculated* |

The syrup also contains about 136 kg of water that comes in with the corn syrup (120 kg) and the sorbitol solution (16 kg).

## Cleaning and wastewater

- **Reference (ASSUMED):** three fills of 400 L per batch, each 10 % of the vessel volume: a cold rinse, a hot wash with 1 %
  detergent and a hot purified rinse. That gives 252 kg of water and 0.8 kg of detergent per tonne.
- **Oxygen demand.** The syrup needs about 0.87 kg of oxygen per kg for full oxidation (*calculated* from its
  sugars, sorbitol, glycols, glycerin, guaifenesin and citric acid). The 15.5 kg of residue therefore carries about 13.5 kg,
  or 54,000 mg/L in 252 kg of wash water. **Draining or pushing out the product first matters most.**
- That estimate sits on an ASSUMED residue. EPA reports that wastewater from mixing and formulating plants normally has low oxygen demand and
  comes from washing, spills and scrubbers [19, PDF p. 79]. Whole-plant flow would dilute our figure. The measured value for a syrup line is **OPEN**.
- **Fewer washes are possible.** Recipharm reports that its Pianezza site, which fills oral liquids, moved from cleaning a tank after
  every batch to once in six days on one line. A trial on another line cut cleaning stops by about 49 % [20]. Two washes per ten
  batches would cut the wash heat above from 42 to about 8 MJ per tonne (*calculated*).
- US effluent rules for mixing, compounding and formulating are in 40 CFR Part 439, Subpart D [21].
- Following [ADR 0035](../adr/0035-batch-processes-on-a-dedicated-train.md), count washes between batches of this product.
  Leave out changeovers to other products.
- Rejected bottles (10.3 kg of syrup plus 35 bottles) go to waste treatment. Rework is **not** assumed.

## Links to the library

| Need, kg per tonne | Library record | Status |
| --- | --- | --- |
| High fructose corn syrup, 522 | [`high-fructose-corn-syrup-isomerisation`](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/chemicals-organics-b3.yaml) and the [syrup brief](730-high-fructose-syrup.md) | Candidate. Fructose grade and dry solids must be matched |
| Propylene glycol, 131 | [propylene-glycol-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/propylene-glycol-1) | Usable for screening. Pharmaceutical grade not included |
| Polyethylene glycol 1450, 59 | No record found | **Gap** |
| Sorbitol solution, 55 | `sorbitol-glucose-hydrogenation` in the same file and the [sorbitol brief](702-sorbitol.md) | Candidate. Check the solids basis |
| Glycerin, 53 | [glycerol-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/glycerol-1) | Candidate. Check the grade |
| Guaifenesin, 17, and dextromethorphan hydrobromide, 1.7 | No record found | **Gap.** Small in mass, but their footprint per kg may be high |
| Citric acid, 5, and carboxymethylcellulose, 2 | `citric-acid-fermentation-glucose` and `carboxymethylcellulose-sodium-monochloroacetic` in the same file | Usable for screening |
| Glass bottle, 519, or PET bottle, 117 | [`glass-container`](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/glass.yaml). No PET bottle record found | PET bottle making is a gap |
| Tap water | [`water-tap`](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/water.yaml) | Usable. The purified water unit is a gap |
| Wash water | [`wastewater-treatment`](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/wastewater-treatment.yaml) | Check that its oxygen demand range covers this stream |

The [ointment brief](946-dermatologicals.md) has the same weighing, batch mixing, filling and cleaning steps without water.

## Rules for making and releasing the product

- **United States:** monograph M012 lists dextromethorphan hydrobromide, guaifenesin and their combination
  [5, PDF pp. 6, 7 and 9]. 21 CFR Part 211 sets manufacturing practice, for example for component testing (211.84), equipment
  cleaning (211.67) and yield calculation (211.103) [22].
- **Other markets:** whether this strength and combination may be sold elsewhere is **OPEN**.
- **Release tests** would cover content of both active ingredients, pH, viscosity, density, microbial quality and fill volume
  (our list). Pharmacopoeia limits were not used here.

## Hazards

**Not assessed.** This list shows what a hazard study should start from.

- **Toxic glycols in ingredients.** Diethylene glycol and ethylene glycol in glycerin or propylene glycol have caused many deaths
  through liquid medicines, including cough products [23, PDF pp. 4 to 6]. FDA gives a limit of 0.10 % and expects a test on samples
  from each shipment of each lot before use [23, PDF p. 8]. This recipe uses four ingredients of concern: glycerin, propylene glycol,
  sorbitol solution and polyethylene glycol [23, PDF p. 4 and its footnote 3].
- **Active ingredient powders.** Dextromethorphan hydrobromide and guaifenesin need dust control when weighed. Exposure limits are **OPEN**.
- **Incomplete dissolving.** FDA describes active ingredient lying undissolved in the pipe below a tank, so that first samples were too
  weak [17]. Valve position and recirculation matter.
- **Microbial growth** in diluted syrup, purified water and wet equipment. The preservative was not tested here.
- **Hot melt and hot cleaning solution** can burn. Fire and explosion data for the glycols were not reviewed.

## Open questions

**Blocking a Tier 1 entry**

1. Measured density and water content of the finished syrup.
2. Datasets for guaifenesin, dextromethorphan hydrobromide and polyethylene glycol 1450.
3. Bottle material and weighed bottle, closure, dosing cup and carton.
4. Real residue, reject and overfill rates.
5. Cleaning water, temperature and washes per batch.

**Blocking a Tier 2 entry**

1. A line that is confirmed to run, with batch size, cycle time and yearly output.
2. A recipe confirmed for a product on sale.
3. Dissolving and thickening times at 4,000 L, and stirrer power for a 200 cP liquid.
4. Measured electricity and heat, including room ventilation and purified water.
5. Measured wastewater volume and oxygen demand.

## Source register

Opened on 2026-12-29. Only single facts are used, restated in our own form. No text, table or figure is copied. Where the last
column says "no open licence", the source is cited for facts only.

| No. | Source | Location used | Type and reuse |
| --- | --- | --- | --- |
| 1 | DailyMed, [Guaifenesin and Dextromethorphan Hydrobromide syrup, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=9a77465c-6d3a-4399-9734-ad22e4b435db), NDC 72162-2277-2, version 2, March 2026 | Active and inactive ingredients, How supplied, strength fields. The firm is a repackager; the original maker is not named | Company label on a US government site; no open licence |
| 2 | Popli and Go, American Home Products, [US 5,563,177](https://patentimages.storage.googleapis.com/pdfs/US5563177.pdf), Taste masking guaifenesin containing liquids, 8 October 1996 | Example 7, 7:1–32; Example 1, 3:17–4:7; claim 4, 7:53–8:8. Read from the scan | US patent; text typically free of copyright under USPTO terms |
| 3 | Adragos Pharma, [Non-sterile liquid and semi-solid manufacturing, Leipzig](https://adragos-pharma.com/non-sterile-liquid-manufacturing-semi-solid-manufacturing-leipzig/) | Paragraphs on batch and vessel sizes | Company statement; no open licence |
| 4 | INOXPA, [Preparation line of pharmaceutical oral liquids](https://www.inoxpa.in/case-studies/cosmetic-and-pharmaceutical/preparation-line-of-pharmaceutical-oral-liquids) | Section "INOXPA solution" | Supplier statement; no open licence |
| 5 | US FDA, [Final Administrative Order OTC000026, monograph M012](https://www.accessdata.fda.gov/drugsatfda_docs/omuf/Order/OTC%20Monograph_M012-Cough%20Cold%20Allergy%20Bronchodilator%20and%20Antiasthmatic%20Drug%20Products%20for%20OTC%20Human%20Use%2010.14.2022_0.pdf), 14 October 2022 | M012.14(a)(4), PDF p. 6; M012.18, p. 7; permitted combinations, item (h), p. 9. Later changes not checked | US government work |
| 6 | Indiana Department of Environmental Management, [permit MSOP 039-10527-00434, APG, Inc., Elkhart](https://web.archive.org/web/20161222063106/http://permits.air.idem.in.gov/10527f.pdf), archived copy | Page 4, item A.2(a); PDF pp. 23 and 31 for dates. The live site refused our request, so the web archive copy was read | State agency document; no open licence found |
| 7 | DailyMed, [Mucinex InstaSoothe Cough lozenge](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=0d99237c-0b52-0af6-e063-6394a90aba14), Reckitt Benckiser, version 5, August 2026 | Active and inactive ingredients | As 1 |
| 8 | Ricola, [Production](https://ricola.com/en/about/company/production) | Production figures | Company statement; no open licence |
| 9 | DailyMed, [Theraflu Severe Cold Relief Daytime powder](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=8f0e4876-6bf0-4f6d-9cf0-f2aef2682ffc), R J General Corporation, version 3, December 2026 | Active and inactive ingredients. US name for paracetamol: acetaminophen | As 1 |
| 10 | Daily Maverick, [Powder to the people](https://www.dailymaverick.co.za/article/2025-09-02-powder-to-the-people-touring-the-home-of-sas-favourite-self-medication-remedies.md), 2 September 2025 | Section on the upgrade of the Cape Town facility | News article; no open licence |
| 11 | US Coast Guard CHRIS sheet, [Propylene glycol](https://m.cameochemicals.noaa.gov/chris/PPG.pdf), June 1999 | Items 9.7 and 9.21 | US government work |
| 12 | US Coast Guard CHRIS sheet, [Glycerine](https://m.cameochemicals.noaa.gov/chris/GCR.pdf), June 1999 | Item 9.7 | US government work |
| 13 | US Coast Guard CHRIS sheet, [Corn syrup](https://m.cameochemicals.noaa.gov/chris/CSY.pdf), June 1999 | Item 9.7 | US government work |
| 14 | US Coast Guard CHRIS sheet, [Sorbitol](https://m.cameochemicals.noaa.gov/chris/SBT.pdf), June 1999 | Item 9.7 | US government work |
| 15 | DailyMed, [Guaifenesin and Dextromethorphan Hydrobromide syrup, Method Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=389230e5-775e-5b0d-e054-00144ff88e88) | Active and inactive ingredients | As 1 |
| 16 | Navajas, Uriarte and Gandía, [Application of Eco-Design and Life Cycle Assessment Standards for Environmental Impact Reduction of an Industrial Product](https://www.mdpi.com/2071-1050/9/10/1724), Sustainability 9, 1724, 2017 | Pages 3, 5 and 10, container masses | Article, CC BY 4.0 |
| 17 | US FDA, [Oral Solutions and Suspensions, inspection guide](https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/inspection-guides/oral-solutions-and-suspensions-894), August 1994 | Paragraphs on tank valves and on heat during compounding | US government work |
| 18 | US Department of Energy Industrial Training and Assessment Centers, [assessment database](https://itac.university/download), file of 29 December 2026 | Sheet ASSESS, row SD0545: products, output, electricity, natural gas; sheet Terms for the units | Public database funded by the US government; no licence text checked |
| 19 | US EPA, [Development document for pharmaceutical manufacturing, EPA-821-R-98-005](https://www.epa.gov/sites/default/files/2015-11/documents/pharmaceutical-manufacturing_dd_1998.pdf), 1998 | Section 3.4.2.4, PDF pp. 78–79 | US agency report. Qualitative use only |
| 20 | Recipharm, [Water matters: how cutting back reduced Pianezza's greenhouse gas emissions](https://www.recipharm.com/resources/water-matters-how-cutting-back-reduced-pianezzas-greenhouse-gas-emissions) | Sections "Line LOR 2" and "Line LOR 1" | Company statement; no open licence |
| 21 | [40 CFR Part 439, Subpart D](https://www.ecfr.gov/current/title-40/chapter-I/subchapter-N/part-439/subpart-D), as of 1 December 2026 | 439.40 and 439.41 | US government work |
| 22 | [21 CFR Part 211](https://www.ecfr.gov/current/title-21/chapter-I/subchapter-C/part-211), as of 1 December 2026 | Sections named in the text | US government work |
| 23 | US FDA, [Testing of glycerin, propylene glycol and other high-risk components for diethylene glycol and ethylene glycol](https://www.fda.gov/media/167974/download), May 2023 | PDF pp. 4–6 and 8 | US government work |

**Not read:** the [Ullmann](https://doi.org/10.1002/14356007) chapter named in the issue. No content or values from it are
used. No licensed database was used.
