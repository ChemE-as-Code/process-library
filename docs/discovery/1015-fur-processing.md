---
stage: design-brief/v1
issue: 1015
author: claude
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: present
acceptance:
  brief:
    document: 1015-fur-processing.md
    issue: 1015
    author: claude
  sha256: 29c4ac741a0ae2984f85817314064abd0b6f19b55034cc9deb5c0df9a8c36591
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Functional unit is 1,000 kg of wet-salted sheepskin as received (222 skins at an ASSUMED
          4.5 kg), with an ASSUMED first-model scale of 150,000 skins/a = 675 t/a of feed and about 265
          t/a of product.
      feeds:
        state: present
        evidence: 'Screening balance gives per tonne of feed: 714.3 kg common salt, 24.8 kg Cr2O3 as basic
          chromium sulfate, 238.3 kg other chemicals (aluminium sulfate 63.5, syntan 39.7, formic acid
          29.1, detergent 22.2, sulfuric acid 10.1, EDTA 3.2), 20 kg oil and 78.5 m3 of water.'
      product_grade_state:
        state: present
        evidence: Product is tanned, oiled, dried and combed sheepskin with the wool on, undyed, at 14
          % moisture, about 390 kg per tonne of feed (1.76 kg and 0.70 m2 per skin); dyeing is explicitly
          excluded.
      route:
        state: present
        evidence: Routes table selects chromium(III) tanning (prevalent for US shearling, with a 140-skin
          batch recipe); alum, aluminium-titanium, zeolite and aldehyde routes are each given a shrink
          temperature or use and rejected or kept as alternatives.
      boundary:
        state: present
        evidence: 'Product and boundary table: soaking through mechanical finishing inside; sheep farming,
          slaughter, curing, effluent treatment, dyeing and garment making outside.'
      assumptions:
        state: present
        evidence: 'ASSUMED: the feed composition (420 kg water, 130 salt, 130 protein, 200 wool, 44.1
          fat, 26.4 suint, 49.5 dirt), the transfer of the US mixed-feed water and chromium loads to purely
          wet-salted feed, 4.5 kg per skin, 15 C cold water and the retanning bath.'
      comparison:
        state: present
        evidence: 'The ''Compared with related briefs'' table sets this brief against leather tanning
          #755 and wool scouring #820 on water per tonne of feed (78.5 against 18.3 and 4.6 m3), chromium
          charge (24.8 against 22 kg Cr2O3) and chromium lost in the liquor (44 % against 25 %).'
      target:
        state: present
        evidence: 'Open points close with a next bounded deliverable: a batch recipe model per skin carrying
          salt, chromium, grease and water accounts, with the process folder held until a plant record
          replaces the assumed feed composition.'
    consistency:
      confirmed: true
      evidence: 'Recomputed the whole screening balance: every solids row closes on its by-difference
        outlet and the table sums to 1,577.3 kg in and out; the water table closes at 78,920 kg; 1 t of
        feed = 222 skins = 156 m2 and 1.76 kg product per skin; the five baths total 195 l/skin = 43.3
        m3/t, leaving the stated 35.2 m3/t unexplained; 429 g of 26 % chrome sulfate = 111 g Cr2O3 per
        skin = 24.8 kg/t and 10.8 kg Cr2O3 in the effluent is 44 % (39 % corrected); chloride from 837.3
        kg salt = 508 kg/t and 10.7 g/l at 78 m3; the 0.644 dried-to-wet ratio gives 1.11 t per tonne
        of mix, i.e. the stated 10 % correction; heat sums to 6.33 GJ/t (2.93+0.60+0.75+2.06); 12 mg/l
        over 78.5 m3 = 0.94 kg Cr, so 87 % must be removed. Two disclosed disagreements remain with the
        sources, not between the items: the brief''s own COD check is 16 % (corrected 24 %) above the
        published load, and its 508 kg/t chloride is 2.5 times the EU figure, which it attributes to single-use
        baths and keeps as the reference. The eight items agree with each other.'
    sources:
      confirmed: false
      evidence: 'Confirmed in the text: [1] tannery 500''s 80/20 feed, 78.5 l/kg, the full raw load table
        (COD 184.6, chromium 7.4 kg/t), eight known shearling plants with one usable and chrome tanning
        as prevalent; [2] 275-410 l per skin and the wool-on loads, 5.83 and 1.62 MJ/kg drying, below
        6 GJ/t, 30-50% chromium loss; [3] 9, 17 and 25 m3/t; [4] the 140-skin bath volumes, salt strengths
        and 60 kg of chromium sulfate; [5] and [6] the shrinkage temperatures; [7] the Australian decline;
        [8] 150,000 and [9] 40,000 skins/a; [10] 11.9 gal/lb and 6.8 kg/t BOD5. Not read: [11] to [15],
        whose sites exclude automated reading, and [16], which returned an empty page. No mismatch found.'
    open:
    - 'The brief says not to start a process folder until a plant record replaces the assumed feed composition
      and settles the salt load (837 kg/t calculated against about 330 kg/t from European loads). Needed:
      that plant record, or a decision to start on the assumed composition with single-use baths.'
    - 'Six sources could not be read, so their claims are unverified. Excluded by the sites'' robots rules:
      [11] the US shearling discharge limits (19 and 12 mg/l chromium, 1.3 kg BOD5/t), [12] the 3 mg/kg
      chromium(VI) limit, [13] the nonylphenol ethoxylate restriction, [14] the fur farming ban in England
      and Wales, [15] the cat and dog fur ban. Empty page: [16] the Commission''s fur farming statement
      of December 2026. Needed: readable copies. The 87% chromium removal figure rests on [11]; the balance
      does not.'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Reuse of the pickle and tanning baths, which swings the salt load from 837 to about 334 kg/t, is
      left to a plant record; the reference case fixes single use, so the scope is defined without it.
    - Electricity for drums, spinning, fans and finishing machines has no sourced figure and belongs to
      a later inventory.
    - Hazards (formaldehyde on ironing, hydrogen sulfide on mixing liquors, dust ignition) and effluent-treatment
      sludge are explicitly deferred.
---
# Fur processing: dressed sheepskin with the wool on

**Unreviewed discovery brief for [#1015](https://github.com/ChemE-as-Code/process-library/issues/1015) under tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** No process ID is reserved. Maturity and validation are **not assessed**.

**Recommendation: model chrome-tanned, undyed sheepskin with the wool on ("shearling"), made from wet-salted skins.** It is the only fur product for which we found plant water and effluent data together with a full-batch recipe. The skins are a by-product of meat production.

Numbers in brackets point to the source register. **ASSUMED** marks our own choices, *calculated* marks results worked out here, and **OPEN** marks missing data.

Four results shape the model, per tonne of wet-salted skins. **The water and chromium loads were measured per tonne of a mixed feed**, 80% wet-salted and 20% salt-dried sheepskin [1, Table V-4, p. 89]. Applying them to purely wet-salted skins is **ASSUMED** and probably overstates them, see [US plant basis](#us-plant-basis).

- **Water: about 78.5 m³**, from one US tannery's figure per tonne of mixed feed, published in 1982 [1, p. 93]. About 71 m³ if corrected for the dried skins.
- **Product: about 390 kg** of finished skins (*calculated* from an ASSUMED feed composition).
- **Salt: about 840 kg leaves in the effluent** if the pickle and tanning baths are used once. European loads suggest about 330 kg, so bath reuse is the first question for a plant.
- **Chromium: about 7.4 kg reaches the raw effluent**, from the same tannery per tonne of mixed feed [1, p. 113]. That is 44% of the charge in the reference recipe, or 39% if corrected.

## Product and boundary

| Item | Reference case | Basis |
| --- | --- | --- |
| Product | Tanned, oiled, dried and combed sheepskin, wool on, undyed | Choice. Uses include footwear, seat covers, hospital products and wool-lined coats [1, p. 48]. |
| Feed | Wet-salted sheepskin with wool | Cured in salt only, unlike dewooled skins, which are pickled [1, p. 41] |
| Functional unit | 1,000 kg of wet-salted skins as received | Choice. The US data are per tonne of a mixed feed as received, so their use here is an **ASSUMED** transfer. |
| Skin weight | 4.5 kg wet-salted | **ASSUMED**, see below |
| Skin area | 0.70 m² finished | **ASSUMED** |
| Inside | Soaking, scouring, fleshing, degreasing, pickling, tanning, retanning, oiling, drying, mechanical finishing | Scope of #1015 |
| Outside | Sheep farming, slaughter, curing, effluent treatment, dyeing, garment making | Choice |

**Conversion:** 1 t of feed = 222 skins = 156 m². One skin gives 1.76 kg of product (all *calculated*).

**Skin weight check.** The EU reference document gives 275–410 l of water per skin [2, Table 3.8]. Divided by the US 78.5 l/kg, that implies 3.5–5.2 kg per skin. The two sources cover different plants, so this shows only that 4.5 kg is plausible. The US figure also includes dried skins. Corrected for them, the range moves up to 3.9–5.8 kg, which still contains 4.5 kg.

### US plant basis

The one US tannery with usable data is number 500 in [1, Table V-4, p. 89]:

| | Share |
| --- | --- |
| Raw material | 80% green-salted (wet-salted) wool sheepskin, 20% salt-dried sheepskin |
| Products | 90% garment shearling suede, 10% seat covers, bed pads and blue (tanned, unfinished) skins |

**Direction of the bias.** A dried skin weighs less than a wet-salted one, so a tonne of the mix holds more skins. If each skin needs the same treatment, loads per tonne of purely wet-salted feed are **lower** than the US figures.

**Size of the bias (ASSUMED case).** Drying our assumed feed to 10% moisture leaves 580 / 0.90 = 644 kg per tonne, a dried-to-wet-salted weight ratio of 0.64. With the 80/20 split taken by weight, one tonne of mix equals 0.80 + 0.20 / 0.644 = 1.11 t of wet-salted skins. All US loads then fall by 10%. At a ratio of 0.8 they fall by 5%, and at 0.5 by 17%.

**Limits.** The table does not say whether the split is by weight or by number. Dried skins can also need more soaking water [2, p. 87], which this case ignores. The product mix is mainly garment suede, not our undyed skin, and the effect of that is **OPEN**.

The reference case keeps the published figures. The corrected case is in the [sensitivity table](#sensitivity).

**What is left out, and why**

- **Dyeing** is an optional step. It adds 75–100 l of water, 80 g of COD and 5 g of chromium per skin [2, Table 3.8].
- **Mink, fox, rabbit and other fur skins** are often dressed as a service for the owner. We found no plant balance for them. A paper gives water for the soaking stage only: 9 m³/t for rabbit and 25 m³/t for fox, against 17 m³/t for sheepskin [3, Background].
- **Garment making** is assembly, not chemical processing.

## Routes and demonstrated scale

| Route | Evidence | Scale | Decision |
| --- | --- | --- | --- |
| **Chromium(III)** | Prevalent for US shearling [1, p. 119]. Recipe for a 140-skin batch [4, Example 6]. | Eight US plants known in 1982, one with usable data [1, p. 93]. Output **OPEN**. | **Reference** |
| Aluminium salts ("alum") | Usual for fur skins in 1981 [5]. Skin shrinks at 47–48 °C in water [5, col. 18 l. 39–41, col. 19 l. 20–22]. | **OPEN** | Not selected: poor heat and water resistance |
| Aluminium-titanium complex | Shrinks at 82–86 °C, stays white [6, cols. 7–8, Examples 6–10] | 1–6 skins per example. Plant use **OPEN**. | Chrome-free alternative |
| Sodium aluminosilicate (zeolite) | Shrinks at 58–59 °C [5, cols. 18–19] | **OPEN** | Not selected |
| Aldehyde | Pretanning to fix fur and wool hair to the skin. Glutaraldehyde for hospital woolskins [2, p. 101] | **OPEN** | Alternative for washable medical skins |

"Shrinks at" is the temperature at which the wet skin starts to contract. Medical sheepskins in Australia are made without chromium [7, p. 42], so the reference product does not cover that grade.

**Plants that dress sheepskin with the wool on**

| Plant or country | Output | Year of figure |
| --- | --- | --- |
| Tannery supplying ugg-boot makers, Australia | About 150,000 skins/a [8] | 2013 |
| Classic Sheepskins, Napier, New Zealand | About 40,000 skins/a [9] | 2023 |
| Australia as a whole | 2.5–3 million skins/a in the 1990s. No major woolskin tannery is left, and most skins are exported salted, mainly to China [7, p. 41]. | 2024 report |

The New Zealand tannery calls itself free of heavy metals [9], so it does not support the chrome route. The tanning agent of the Australian tannery is **OPEN**.

For a first model, take **150,000 skins/a (ASSUMED)**. That is 675 t/a of feed and about 265 t/a of product (*calculated*). Chinese plant data would be the best match for current practice and are **OPEN**.

## Process chain

| Step | Reference value | Basis |
| --- | --- | --- |
| Soaking | 28.6 l of cold water per skin, 1 h | 4,000 l for 140 skins [4, col. 4 l. 47–50]. Another batch used 58 l [4, col. 5 l. 17–19]. |
| Scouring and rinsing | 70 l per skin | Called normal industrial practice [4, col. 5 l. 21–23]. 60 °C is **ASSUMED**. |
| Detergent | 100 g per skin | From 4 g/l in 25 l [4, col. 5 l. 37–39], moved to this step (**ASSUMED**). Alcohol ethoxylate is **ASSUMED**. |
| Fleshing | Removes flesh and fat by machine | Done after washing [1, p. 74] |
| Pickling | 32.1 l per skin, 60 g/l salt, sulfuric and formic acid, about 17 h | [4, col. 6 l. 49–64] |
| Tanning | 32.1 l per skin, 40 g/l salt, 429 g of chromium sulfate at 26% Cr₂O₃, 16 h, then warmed to 35 °C and pH 3.8 | [4, col. 6 l. 65 to col. 7 l. 4] |
| Retanning and oiling | One 32.1 l bath per skin at 40 °C, 7 g/l of commercial oil mixture | **ASSUMED** bath. Oil dose from a sheepskin recipe [5, col. 18 l. 26–27]. |
| Spinning, drying | From 55% to 14% moisture | **ASSUMED** |
| Dry finishing | Stretching, carding, clipping, ironing | [1, pp. 42, 74] |

**The recipe is adapted.** Example 6 tans greasy skins and scours them afterwards, which is the point of that patent. We take only its pickling and tanning baths and put scouring first, as in conventional practice [4, col. 2 l. 6–14].

**Why the baths are large.** Strong agitation in little water mats the wool. Conventional tanning therefore uses 20–60 l per skin for 16–24 h or longer [4, col. 2 l. 15–24].

## Screening balance

All flows are per tonne of wet-salted skins and *calculated*.

### Feed composition (ASSUMED)

No analysis of a wet-salted woolskin was found. We assume 420 kg of water, 130 kg of curing salt, 130 kg of skin protein and 200 kg of clean wool fibre. Wool grease, dried sweat (suint) and dirt follow the 5 : 8 : 15 : 60.6 ratio to fibre in the [wool scouring brief](820-wool-scouring.md#greasy-wool-composition). Skin fat, 28 kg, is the remainder. It equals 17.5% of fat plus protein. The EU document gives 10–20% of dry weight for sheepskin [2, §2.3.1].

### Solids

| kg per t of feed | In skins | Added | Product | Fleshings | Dry waste | Effluent |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Wool fibre | 200.0 | – | 180.0 | – | 16.0 | 4.0 |
| Skin protein | 130.0 | – | 85.6 | 20.0 | 8.0 | 16.4 |
| Fat and grease | 44.1 | 20.0 | 27.8 | 20.0 | 1.0 | 15.3 |
| Suint | 26.4 | – | 0 | – | – | 26.4 |
| Dirt | 49.5 | – | 0 | – | – | 49.5 |
| Chromium, as Cr₂O₃ | – | 24.8 | 12.9 | – | 1.0 | 10.8 |
| Common salt | 130.0 | 714.3 | 5.0 | 2.0 | – | 837.3 |
| Other chemicals | – | 238.3 | 25.8 | – | 1.0 | 211.5 |
| **Total** | **580.0** | **997.3** | **337.1** | **42.0** | **27.0** | **1,171.2** |

In 1,577.3 kg, out 1,577.3 kg, **residual 0 kg**. Cells are rounded separately. **This closes by construction**: each row has one outlet found by difference. That is the product for the first three rows and chromium, and the effluent for suint, dirt, salt and other chemicals. The checks below are the real tests.

| Where the fixed values come from | |
| --- | --- |
| Grease in effluent | US tannery, 15.33 kg/t of mixed feed [1, p. 113], transferred (**ASSUMED**). That tannery type does not normally recover grease [1, p. 74]. |
| Chromium in effluent | US tannery, 7.4 kg Cr/t of mixed feed, or 10.8 kg as Cr₂O₃ [1, p. 113], transferred (**ASSUMED**) |
| Protein in effluent | 6.25 × organic nitrogen, from 4.01 kg total less 1.39 kg ammonia nitrogen per tonne of mixed feed [1, p. 113], transferred (**ASSUMED**) |
| Fleshings, dry waste, salt and chemicals left in the product | **ASSUMED**. The product keeps a quarter of the aluminium sulfate and synthetic tannin. |
| Oil added | 7 g/l × 32.1 l × 222 skins = 50 kg of mixture, at 40% active oil (**ASSUMED**) |

"Other chemicals" are aluminium sulfate 63.5 kg, synthetic tannin 39.7 kg, formic acid 29.1 kg, detergent 22.2 kg, sulfuric acid 10.1 kg, EDTA 3.2 kg, and the 70.5 kg of the chromium salt that is not Cr₂O₃. Acid strengths and densities not in the patent are **ASSUMED** (96% and 1.84 kg/l for sulfuric, 1.20 kg/l for 85% formic).

**Not in the balance:** 89 l/t of a proprietary pickle additive whose composition is **OPEN**, and the bicarbonate for raising the pH, whose dose the patent does not state.

### Water

| kg per t of feed | In | Out |
| --- | ---: | ---: |
| Process water, 78.5 l/kg of mixed feed [1, p. 93], transferred (**ASSUMED**) | 78,500 | |
| Water in the skins | 420 | |
| Product at 14% moisture | | 55 |
| Fleshings at 60% moisture (**ASSUMED**) | | 63 |
| Dry waste at 14% moisture (**ASSUMED**) | | 4 |
| Evaporated in drying | | 353 |
| **Effluent**, by difference | | **78,445** |
| **Total** | **78,920** | **78,920** |

The five baths in the process chain add up to 195 l per skin, or **43.3 m³/t**. The other **35.2 m³/t** (27.4 m³/t if corrected for the dried skins) is **OPEN**: rinses after tanning, wet finishing and cleaning. A second US tannery reported 11.9 gal/lb against 9.4 for the reference plant [10, p. 34], which is 99 l/kg.

### Effluent before treatment

| kg per t | US tannery, as published [1, p. 113] | US tannery, corrected (**ASSUMED** ratio 0.64) | EU document [2, Table 3.8] |
| --- | ---: | ---: | ---: |
| **Basis** | **Mixed feed, 80% wet-salted, 20% salt-dried** | **Wet-salted feed** | **Wool-on skins, at 4.5 kg each** |
| Water, m³ | 78.5 | 70.7 | 61–91 |
| COD | 184.6 | 166.2 | 173–333 |
| BOD₅ | 57.0 | 51.3 | 49–289 |
| Suspended solids | 77.7 | 70.0 | 43 |
| Oil and grease | 15.3 | 13.8 | 9–33 |
| Total nitrogen (Kjeldahl) | 4.0 | 3.6 | 4.7 |
| Chromium | 7.4 | 6.7 | 4.4 |
| Chloride | not reported | not reported | 202 |

The reference case applies the first column to wet-salted feed (**ASSUMED**).

The EU column includes dyeing. Whether the US plant dyed its skins is **OPEN**. Single US observations vary widely, for example 42–880 kg/t for COD.

**The US table is not consistent with itself at the average flow.** Its mean COD of 1,770 mg/l at 78 l/kg gives 138 kg/t, not 185 kg/t. Averaging days with different flows can cause this. The mass loads are used here.

### Checks

| Check | Result |
| --- | --- |
| **COD** | Our effluent gives 213 kg/t against 184.6 published for the mixed feed: **28.7 kg/t (16%) too high**. **The feed correction widens the gap**: 206 against 166.2, or 40 kg/t (24%) too high. |
| **Suspended solids** | Dirt and wool fibre give 54 kg/t against 77.7 for the mixed feed, or 70.0 corrected. Flesh and grease particles may explain the rest. |
| **Chromium loss** | 44% of the charge, or 39% corrected. The EU document reports 30–50% lost in conventional long baths [2, §4.6.3.1]. |
| **Chromium in product** | 12.9 kg Cr₂O₃ is 3.8% of the dry product. No assay for sheepskin was found. |
| **Salt** | Chloride equals 508 kg/t against 202 from the EU document. **This does not agree.** |

The COD check uses 3.0 kg/kg for grease, 0.82 for suint and 0.64 for dirt, *back-calculated* from the wool scouring brief. Formic acid is 0.35 from its formula. Protein (1.4), detergent (2.3) and synthetic tannin (1.0) are **ASSUMED**.

**The salt gap matters most.** Reusing about 70% of the bath salt would bring the two sources together. So would weaker baths. The recipe drops its pickle after one use, so the reference case keeps the higher figure.

### Sensitivity

Each row recalculates the whole balance. All cases close to 0 kg with no negative flow.

| Case | Product, kg/t | Chromium lost | Salt to effluent, kg/t | Effluent, m³/t | Heat, GJ/t |
| --- | ---: | ---: | ---: | ---: | ---: |
| **Reference** | **392** | **44%** | **837** | **78.4** | **6.3** |
| US loads corrected for dried skins, ratio 0.64 (see [US plant basis](#us-plant-basis)) | 397 | 39% | 837 | 70.6 | 6.4 |
| Skin weight 3.5 kg | 415 | 34% | 1,041 | 78.4 | 7.7 |
| Skin weight 5.5 kg | 377 | 53% | 707 | 78.5 | 5.5 |
| Water 275 l per skin | 392 | 44% | 837 | 61.1 | 6.3 |
| Water 410 l per skin | 392 | 44% | 837 | 91.1 | 6.3 |
| 70.5% of bath salt reused | 392 | 44% | 334 | 78.4 | 6.3 |
| Chromium charge 76 g Cr₂O₃ per skin [4, Example 1] | 383 | 64% | 837 | 78.5 | 6.3 |
| Chromium loss 20 g Cr per skin [2, Table 3.8] | 397 | 26% | 837 | 78.4 | 6.4 |
| Fleshings protein doubled to 40 kg | 369 | 44% | 837 | 78.4 | 6.2 |
| Scouring at 40 °C | 392 | 44% | 837 | 78.4 | 5.0 |
| Moisture after spinning 45% | 392 | 44% | 837 | 78.6 | 5.5 |
| Moisture after spinning 65% | 392 | 44% | 837 | 78.2 | 7.6 |

The reference charge is 111 g of Cr₂O₃ per skin. The 76 g assumes the same 26% Cr₂O₃ content (**ASSUMED**). All inputs varied without a citation are **ASSUMED**. Chemical doses are per skin, so the skin weight moves almost every result.

## Energy

| Heat, per t of feed | GJ | Basis |
| --- | ---: | --- |
| Scouring and rinsing water, 15 to 60 °C | 2.93 | 70 l per skin, no heat recovery |
| Tanning bath, 15 to 35 °C | 0.60 | 32.1 l per skin |
| Retanning and oiling bath, 15 to 40 °C | 0.75 | 32.1 l per skin |
| Drying, 353 kg of water | 2.06 | 5.83 MJ/kg for chamber drying of leather, an analogue [2, Table 4.26] |
| **Total** | **6.33** | *Calculated*, before boiler and vessel losses |

Cold water at 15 °C and a heat capacity of 4.186 kJ/(kg K) are **ASSUMED**. The EU level for sheepskins from raw to finished leather is below 6 GJ/t, including electricity and space heating but not effluent treatment [2, Table 5.6]. Our heat alone exceeds it, so a modern plant probably needs cooler scouring, less hot water or heat recovery.

A heat pump cuts chamber drying to 1.62 MJ/kg [2, Table 4.26]. **Electricity is OPEN**: drums, spinning, fans and finishing machines have no sourced figure.

## By-products and waste

| Stream | Amount per t of feed | Route |
| --- | ---: | --- |
| Fleshings, chromium-free | 105 kg wet | Usually rendered [7, p. 46]. **ASSUMED** here as waste until an outlet is confirmed. |
| Trimmings, wool clippings and dust, partly chromium-bearing | 31 kg | Waste. Keep apart from the fleshings. |
| Effluent-treatment sludge | **OPEN** | Outside the boundary |

**Solvent.** The reference case uses none. Some tanneries degrease dried skins in closed machines, usually with trichloroethene or tetrachloroethene [2, §3.9.4.2]. Over 80% can be recovered, with a hazardous residue [2, §4.6.2.1].

**Allocation.** With both solid streams treated as waste, the finished skin is the only product. The burden of the raw skin depends on how farming and slaughter are allocated, which is **OPEN**.

## Hazards

**Not assessed.** The sources point to these topics:

- **Formaldehyde** can be released when wool-on skins are ironed [2, p. 110].
- **Chromium(III) salts** are the tanning agent. Chromium(VI) in the finished skin is a legal limit, see below.
- **Pickle acid** is sulfuric and formic acid. Mixing it with sulfide liquors from another leather line would release hydrogen sulfide.
- **Salt.** At 837 kg in 78 m³, the effluent holds about 10.7 g/l (*calculated*). Biological treatment does not remove salt.
- **Raw skins** can carry pesticide residues, biocides and pathogens. Current levels are **OPEN**.
- **Dust** from carding, clipping and drumming can burn. Ignition data are **OPEN**.

## Legal limits

These statements describe the texts read, not legal advice.

| Topic | Rule | Source |
| --- | --- | --- |
| US discharge to a public sewer | Shearling tanneries: total chromium at most 19 mg/l on any day and 12 mg/l as a monthly average | [11, §425.75] |
| US direct discharge | **OPEN.** The current text gives 1.3 kg BOD₅/t as a monthly average for existing plants [11, §425.71]. EPA's 1988 supplement gives 6.8 kg/t [10, Table V-7]. We did not resolve the difference. | [10, 11] |
| EU industrial permit | Applies above 12 t of finished product per day. The 150,000 skins/a case makes about 1 t/d over 250 days (**ASSUMED**). | [2, p. 215] |
| EU chromium(VI) | Leather articles touching the skin must contain less than 3 mg/kg of dry leather | [12] |
| Nonylphenol ethoxylates | Barred at 0.1% or more in leather processing, except with no release to waste water or with special pre-treatment | [13, entry 46] |
| Fur farming, England and Wales | Keeping animals solely or primarily for slaughter for the value of their fur is an offence | [14, s. 1] |
| Cat and dog fur | Sale, import and export prohibited | [15, Art. 3] |

The patents used here list nonylphenol ethoxylates as detergents. The model should not.

At 78.5 m³/t, 12 mg/l allows 0.94 kg of chromium per tonne. Raw effluent carries 7.4 kg on the same mixed-feed basis, so about **87% must be removed or kept out of the water** (*calculated*). The share does not depend on the feed correction, which lowers both figures alike.

**EU policy, not law.** On 9 December 2026 the European Commission called for a voluntary end to fur farming by the end of 2033 and said that an EU ban is not justified at this stage. If the voluntary phase-out succeeds, it intends to propose a ban on farmed fur products, imports included [16]. The text read does not mention sheepskin.

## Compared with related briefs

| Topic | [Leather tanning (#755)](755-leather-tanning.md) | [Wool scouring (#820)](820-wool-scouring.md) | This brief |
| --- | --- | --- | --- |
| Feed | Wet-salted cattle hides | Greasy shorn wool | Wet-salted sheepskins |
| Hair or wool | Dissolved with lime and sulfide | The product | Stays on the skin |
| Water per t of feed | 18.3 m³ | 4.6 m³ | 78.5 m³, transferred from a mixed feed |
| Chromium charge per t of feed | 22 kg Cr₂O₃ | none | 24.8 kg Cr₂O₃ |
| Chromium leaving in the liquor | 25% | none | 44% |
| Grease | Not stated | Partly recovered and sold | Not recovered |
| Drying | Outside (wet product) | 760 kg of water per t of clean wool | 353 kg of water per t of feed |

**Reusable from #755:** pickling, chromium and salt accounts, segregation of chromium-bearing waste. **Not transferable:** liming, sulfide, deliming, splitting, and its short baths and chromium uptake.

**Reusable from #820:** wool contaminants, COD factors and the scouring step. **Not transferable:** its counter-current bowls, grease centrifuges and squeeze rollers, because skins are washed in batches in paddles or drums.

## Library interfaces

This brief changes none of these files.

| Input | Possible supplier | Note |
| --- | --- | --- |
| Aluminium sulfate, formic acid, sulfuric acid | `aluminium-sulfate-1`, `formic-acid-1`, `sulfuric-acid-1` | Match the strength and hydrate first |
| Alcohol ethoxylate detergent | `fatty-alcohol-ethoxylates-1` | Match the grade first |
| Basic chromium sulfate | **OPEN**, see [#1113](https://github.com/ChemE-as-Code/process-library/issues/1113) | |
| Synthetic tannin, oil mixture | **OPEN** | Compositions are proprietary |
| Effluent treatment | `wwtp-a2o`, `wwtp-mle` | Only after chromium removal. Salt tolerance is **OPEN**. |

## Open points

1. One current plant record: skins per batch, feed and product weight, moisture, area, water, heat and power.
2. Analysis of a wet-salted woolskin: water, salt, wool, skin protein and fat.
3. **Reuse of pickle and tanning baths**, which decides the salt load.
4. Chromium in the finished skin, separately for skin and wool.
5. The 35 m³/t of water outside the five baths.
6. Fleshings, trimmings and clippings, weighed wet and dry.
7. Tanning agents and scale of present-day producers, above all in China.
8. **Weight of a salt-dried skin against a wet-salted one**, and whether the US 80/20 split is by weight. This sets how far the US loads overstate wet-salted feed.
9. The US direct-discharge limits, from the Federal Register text of 21 March 1988.

**Next bounded deliverable:** a batch recipe model per skin with salt, chromium, grease and water accounts. Start a process folder only once a plant record replaces the ASSUMED feed composition and settles the salt load.

## Source register

All sources were accessed on 2026-12-29. Facts are restated in our own form. No text, tables or figures are reused. Page numbers are the printed ones.

| # | Source | Licence and reuse |
| --- | --- | --- |
| 1 | [US EPA, Development Document for Effluent Limitations Guidelines, Leather Tanning and Finishing, EPA 440/1-82/016 (November 1982)](https://19january2021snapshot.epa.gov/sites/static/files/2018-03/documents/leather-tanning_dd_1982.pdf), pp. 41–42, 48, 73–74, 89 (Table V-4, raw materials and products), 93, 113 (Table V-18) and 119 | US government work, no copyright notice seen. Data are older than the publication year. |
| 2 | [European Commission JRC, BAT Reference Document for the Tanning of Hides and Skins (2013)](https://aida.ineris.fr/sites/aida/files/documents-bref/TAN_BREF_022013.pdf), Tables 3.8 (p. 62), 4.26 (p. 206) and 5.6 (p. 233), and pp. 19, 87, 96, 101, 110, 151–153 and 215 | Commission document, reuse with acknowledgement under Decision 2011/833/EU. Table 3.8 is credited there to the IUE (2006), whose own terms were not checked. Facts only. |
| 3 | [Danylkovych, Lishchuk and Romaniuk, Use of electrochemically activated aqueous solutions in the manufacture of fur materials, SpringerPlus 5, 214 (2016)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4771650/), doi:10.1186/s40064-016-1784-6, Background | CC BY 4.0. The water figures come from an earlier work that was not read. |
| 4 | [US 5,300,121, Process for the treatment of wool skins (1994)](https://patents.google.com/patent/US5300121A/en), cols. 1–7, read from the page images | US patent, text typically free of copyright under the USPTO terms of use. Facts only. |
| 5 | [US 4,264,318, Water-insoluble aluminosilicates as tanning agents for the dressing of fur skin (1981)](https://patents.google.com/patent/US4264318A/en), cols. 17–19 | As source 4 |
| 6 | [US 4,937,009, Leather tanning process using aluminium(III) and titanium(IV) complexes (1990)](https://patents.google.com/patent/US4937009A/en), cols. 7–8 | As source 4 |
| 7 | [Meat & Livestock Australia, Lamb co-products compendium, V.RMH.0007 (2024)](https://www.mla.com.au/globalassets/mla-corporate/research-and-development/documents/mla-lamb-co-products-compendium-0824.pdf), pp. 41–42 and 46 | All rights reserved. Single facts on the industry only, none used in the balance. |
| 8 | [ABC News, report on Australian ugg-boot makers (18 July 2013)](https://www.abc.net.au/news/rural/2013-07-18/nrn-dist-ugg-boots/4827934) | Copyright of the broadcaster. One figure only. |
| 9 | [Buy NZ Made, Classic Sheepskins (6 August 2023)](https://www.buynz.org.nz/blog/post/108455/classic-sheepskins-creating-new-zealand-sheepskins-for-over-50-years/) | No open licence stated. Facts only. |
| 10 | [US EPA, Supplemental Development Document, Leather Tanning and Finishing (1988)](https://19january2021snapshot.epa.gov/sites/static/files/2018-03/documents/leather-tanning_supplemental-dd_1988.pdf), pp. 34 and 43 | As source 1 |
| 11 | [40 CFR Part 425, Subpart G, Shearling Subcategory](https://www.ecfr.gov/current/title-40/chapter-I/subchapter-N/part-425/subpart-G), text as of 1 December 2026 | US federal regulation, public domain |
| 12 | [Regulation (EU) No 301/2014, Annex](https://www.legislation.gov.uk/eur/2014/301/annex), copy at legislation.gov.uk | EU legal act, reuse with acknowledgement under Decision 2011/833/EU |
| 13 | [Regulation (EC) No 1907/2006 (REACH), Annex XVII](https://www.legislation.gov.uk/eur/2006/1907/annex/XVII), Great Britain version | Open Government Licence v3.0 with EU content as source 12. Check the EU version before use. |
| 14 | [Fur Farming (Prohibition) Act 2000, sections 1 and 7](https://www.legislation.gov.uk/ukpga/2000/33/section/1) | Open Government Licence v3.0 |
| 15 | [Regulation (EC) No 1523/2007, Article 3](https://www.legislation.gov.uk/eur/2007/1523/article/3), Great Britain version | As source 13 |
| 16 | [European Commission press release IP/26/2775, 9 December 2026](https://ec.europa.eu/commission/presscorner/detail/en/ip_26_2775) | Commission text, reuse with acknowledgement. The underlying Communication was not read. |

**Leads not used.** The [1946 Canadian statistics page](https://publications.gc.ca/collections/collection_2017/statcan/11-203/CS11-203-1946-eng.pdf#page=91) linked in #1015 returned no PDF and was not read. [Furs, Ullmann's Encyclopedia](https://doi.org/10.1002/14356007.a12_135) is a discovery pointer only.
