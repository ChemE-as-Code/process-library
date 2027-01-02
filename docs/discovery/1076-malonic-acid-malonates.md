---
stage: design-brief/v1
issue: 1076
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
    document: 1076-malonic-acid-malonates.md
    issue: 1076
    author: claude
  sha256: 7d9a4dcdf71d6ad17af96552a1efd011e2f60d920802c7f89453e0520a9dfe00
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Reference capacity is 4,000 t/a of diethyl malonate (ASSUMED), read as 500 kg/h over
          8,000 h, with the balance stated per 1,000 kg of DEM and the warning that at the 1949 batch
          size this needs about 10,500 batches a year, a scale-up no source supports.
      feeds:
        state: present
        evidence: Reference column gives 760 kg chloroacetic acid, 322 kg caustic soda for step 1, 432
          kg sodium cyanide, 2,209 kg sulfuric acid and 1,038 kg ethanol per tonne of DEM, plus toluene
          make-up and the 1,132 kg of caustic for neutralising the acid liquor.
      product_grade_state:
        state: present
        evidence: Reference product is distilled diethyl malonate, CAS 105-53-3, typically above 99 %
          with ethanol about 0.1 %, reached by adding a vacuum distillation step because the stripped
          ester of the 1949 batch held only 94.5 %; the impurity profile of the cyanide route is OPEN.
      route:
        state: present
        evidence: Six routes are tabulated with their demonstrated scale and the cyanoacetate route with
          one-step hydrolysis and esterification is selected for DEM; carbonylation is kept for DMM, the
          HCl variant is named the first variant to compare, and fermentation is a watch item.
      boundary:
        state: present
        evidence: 'In/Out/Inside/Outside paragraph plus the hand-over with #1648: the stream is split
          at the sodium cyanoacetate solution before acidification, neutralisation of the acid liquor,
          vent scrubbing and cyanide destruction are inside, and feed manufacture, final salt disposal
          and biological treatment are outside.'
      assumptions:
        state: present
        evidence: 'ASSUMED: 97 % cyanation with 1.5 % glycolate and 1.5 % unreacted chloroacetate from
          #1648, all the 17.8 % residue as monoester, 98 % recovery in distillation, toluene in place
          of benzene, caustic soda for neutralisation, and 0.792 DEM yield taken from one 1949 batch.'
      comparison:
        state: present
        evidence: 'The alternatives are quantified against the reference: DMM by carbonylation makes 487
          kg of neutral salt per tonne against about 3.6 t/t after neutralisation here, and the HCl variant
          reports 91.4 % on cyanoacetic acid against the reference 79.2 % contained yield, with the patent''s
          own 90.5 % claim recomputed as 80.3 %.'
      target:
        state: present
        evidence: Recommendation and next step give the build order, item 2 being a diethyl malonate block
          at 500 kg/h with a block flow diagram closing C, N, Na, Cl, S, water, ethanol and solvent.
    consistency:
      confirmed: true
      evidence: 'Re-ran the brief''s published script: it reproduces the reference column exactly (760.1,
        321.7, 432.5, 2,209.0, 1,037.6 kg in; 1,000, 20.4, 189.2, 9.2, 11.4, 27.6, 384.7, 463.1, 1,073.9,
        898.2, 566.5, 116.9 kg out; both totals 4,761.0 kg) and the two series columns (756/392/1,766/866
        and 726/377/1,696/832). The salt account follows: 2,435 kg before neutralisation, 1,132 kg NaOH
        giving 463 kg NaCl, 2,645 kg Na2SO4 and 516 kg ammonium sulfate, 3,624 kg in total, with 510 kg
        of water formed. The 1949 batch recomputes to 3.072 kmol chloroacetic acid, 1.097 mol/mol cyanide,
        2.82 mol/mol acid, 389.6 kg contained DEM and 79.2 % yield, so the patent''s ''about 90 percent''
        is correctly rejected. The carbonylation table reproduces (905, 450, 212 kg in; 487 kg NaCl) with
        a 16-17 kg open residual as stated, and the library quantities check against the repository: chloroacetic-acid-1
        is 30 kt/a (3.0 kt/a = 10 %) and sodium-cyanide-1 50 kt/a (1.7 kt/a = 3.5 %). The eight items
        agree.'
    sources:
      confirmed: false
      evidence: 'Confirmed: [1] grades above 99%, solubilities of 142 and 20 g/L, 8,000 t/a at the German
        producer, more than 20,000 t/a worldwide with China at 12,000 (regions add to 26,600), transesterification,
        the 90 °C cyanide route and the 30/50/20% uses; [8] the 1,500 and 9,000 L fermenters. Unread:
        [2]-[5], [7], [11], [12] (HTTP 429, host rate limit), [9], [10], [14] (robots.txt). [6]''s page
        describes access to the data and holds none of the volume bands. [13]''s values are unchecked.
        The selected route''s yield, charges and cycle rest on [4] and [5] and are therefore unverified.
        Chloroacetic-acid-1 (30 kt/a) and sodium-cyanide-1 (50 kt/a) match the repository.'
    open:
    - 'The closing paragraph states that a person still has to confirm the reference product, the capacity,
      toluene as the solvent and the hand-over with #1648; the capacity and solvent choice therefore await
      a person''s agreement.'
    - 'The shared cyanoacetate block conflicts with #1648 on cyanide excess (5 % there against the 9.7
      % of the batch used here); one excess has to be agreed before the shared block can be built.'
    - 'Sources not read: [4] US 2,459,144 (HTTP 429, host rate limit) carries the production-size batch
      behind the 79.2% yield and every charge; [5] US 2,337,858 (same) the cyanation conditions and the
      three-batch series; [2], [3], [7], [11], [12] (same) distillation, the free acid, the HCl variant
      and carbonylation; [6] EPA CDR (only the access page) the 2023 volume bands behind the product choice;
      [9], [10], [14] (robots.txt) the fermentation design and the benzene and HCN limits; [13] the property
      values. Needed: a person''s reading, first [4], [5] and [6].'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Split of the 17.8 % loss between monoester, free acid, amide and acetic acid, and the measured free
      cyanide in the cake, are later measurement work.
    - Ethanol and solvent recovery duties, electricity and the heat of reaction belong to a later energy
      balance and relief design.
    - Materials of construction, HCN scrubbing and cyanide destruction dosing are deferred to a later
      safety and effluent design.
---
# Malonic acid and malonates: diethyl malonate from chloroacetic acid and sodium cyanide

**Proposed, unreviewed discovery brief for [#1076](https://github.com/ChemE-as-Code/process-library/issues/1076) under tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** Priority P2. No process ID is reserved. Calculation maturity: **not assessed**.

**Recommendation: model distilled diethyl malonate first.** Make sodium cyanoacetate from chloroacetic acid and sodium cyanide, then hydrolyse and esterify it in one step with ethanol and sulfuric acid. Treat dimethyl malonate and the free acid as separate products with their own blocks.

**Main results** (*calculated* for the reference case, per 1,000 kg of diethyl malonate):

- **Main feeds:** 760 kg chloroacetic acid, 432 kg sodium cyanide, 1,038 kg ethanol and 2,209 kg sulfuric acid.
- **Yield: 77.6%** on chloroacetic acid. It rests on one production-size batch from a 1949 patent.
- **Waste sets the design.** Before neutralisation, the acid liquor holds **2.435 t of salts plus 0.566 t of free sulfuric acid** per tonne of ester. This is not the final waste: neutralisation is inside the boundary. With caustic soda (**ASSUMED**) it would leave about 3.6 t of dissolved neutral salts.
- **Cyanide enters an acid step.** Any cyanide left in the salt cake can leave as HCN.

Numbers in brackets point to the [source register](#source-register). **ASSUMED** marks our own choices, *calculated* marks our arithmetic, and **OPEN** marks missing data. Patents are cited as column:line, counted from the margin numbers where these are printed. Tonnes are metric.

## Products

| Product | CAS | Grade evidence | Role here |
| --- | --- | --- | --- |
| **Diethyl malonate (DEM)** | 105-53-3 | Typically above 99%, with ethanol about 0.1%, ethyl acetate 0.05% and ethyl methyl malonate 0.05% [1, p. 7] | **Reference product** |
| Dimethyl malonate (DMM) | 108-59-8 | Typically above 99%, with methanol about 0.3% and dimethyl methylmalonate 0.2% [1, p. 7] | Second ester, better made by carbonylation |
| Malonic acid | 141-82-2 | Patent products at 99.5% [2, 7:7–8] and 99.6 mol% [3, 8:5–8]. Merchant specification **OPEN** | Later block, from an ester or from cyanoacetic acid |

The DMM and DEM impurities were reported by the German producer, which uses the carbonylation route. The impurity profile of the cyanide route is **OPEN**.

**Why diethyl malonate:**

1. It is the product with an open, production-size recipe for the cyanide route [4].
2. The cyanide route suits it better than DMM. In the same patent, first batches gave 77.3% DEM [5, p. 2 left, lines 38–75] but only 51.3% DMM [5, p. 2 right, lines 37–55]. DMM is also far more soluble in water: 142 g/L against 20 g/L at 20 °C [1, p. 5]. That may explain part of the gap (our inference).
3. The market is the largest of the three in the US data. For 2023 the national volume, manufacture plus imports, was 3,200–3,900 t for DEM, 450–2,300 t for DMM and below 34 t for malonic acid [6].

**The free acid is minor in these data**, so it should not set the first flowsheet.

### What can be purchased

| Intermediate | Position | Decision |
| --- | --- | --- |
| Chloroacetic acid | Library product, 75% solution | **Purchased feed** |
| Sodium cyanide | Library product, 98% solid | **Purchased feed** |
| Sodium cyanoacetate solution | The hand-over point proposed in the [cyanoacetic acid brief](1648-cyanoacetic-acid-and-cyanoacetates.md) (#1648) | **Internal stream with its own inventory**. Merchant trade **OPEN** |
| Cyanoacetic acid, solid | Product of #1648 | Feed of the hydrochloric acid variant below |
| Dimethyl malonate | Liquid shipped in tankers and drums [1, p. 11] | Feed for DEM by transesterification, or for the free acid |

## Routes and demonstrated scale

| Route | Demonstrated scale | Decision |
| --- | --- | --- |
| **Sodium cyanoacetate, then one-step hydrolysis and esterification in sulfuric acid** | Industrial. The 1949 patent speaks of production runs and a process in commercial use for many years [4, 1:32–46]. Its batch takes 290 kg of chloroacetic acid [4, 2:42–47]. Current plant and tonnage **OPEN** | **Selected for DEM** |
| Cobalt-catalysed carbonylation of a chloroacetate ester | Industrial. The German producer makes DMM this way in a closed batch process [1, p. 11]. It held 8,000 t/a of malonate capacity in 2000 [1, pp. 6, 11], but the split by product is **OPEN** | **Main alternative, preferred for DMM** |
| Transesterification of DMM with ethanol | Industrial and continuous at the same producer [1, p. 11]. Tonnage **OPEN** | Alternative for DEM where DMM is on site |
| Hydrolysis of cyanoacetic acid in hydrochloric acid, then esterification with catalytic acid | Laboratory: 1 L autoclave [3, 8:56–62] | Variant that makes far less salt |
| Hydrolysis of an ester to the free acid | Batch of 320 lb (145 kg) of DEM in sulfuric acid [7, p. 3 left, lines 18–28]. Over ion-exchange resin: laboratory, 400 g of DMM [2, 6:57–65] | Selected basis for a later free-acid block |
| Fermentation of glucose by engineered yeast | Pilot: 1,500 L and 9,000 L fermenters, to an intermediate product [8, p. 1] | Watch. A published 7,950 t/a design is a simulation that its authors could not validate [9, §2.1] |

World malonate capacity was put at more than 20,000 t/a, with China at 12,000 t/a [1, pp. 6, 11]. These are estimates for 2000; the regional figures add up to 26,600 t/a (*calculated*). **Current producers, routes and capacities are OPEN.** In the US data, every DEM site row that states an activity reports imports; one small site reports both import and manufacture [6]. The data never name a route.

**Reference capacity: 4,000 t/a of DEM (ASSUMED)**, or 500 kg/h over 8,000 h (**ASSUMED**). That is about the whole US volume and half the German capacity above. At the 1949 batch size it would take about 10,500 batches a year, so the reactor needs a scale-up that no source here supports.

## Boundary and process chain

**In:** chloroacetic acid, sodium cyanide, caustic soda, sulfuric acid, ethanol, extraction solvent make-up, water and utilities.
**Out:** diethyl malonate, neutralised salt liquor, wash liquor, condensate, distillation residue, vent gas after scrubbing.
**Inside:** neutralisation, cyanation, evaporation, reaction, extraction, washing, solvent and ethanol recovery, distillation, vent scrubbing, cyanide destruction and neutralisation of the acid liquor.
**Outside:** making the feeds, final disposal of the salt, and biological treatment.

**Hand-over with #1648.** We use its proposal: neutralisation and cyanation are shared, and the stream is split at the sodium cyanoacetate solution **before acidification**. Everything after that point belongs to one product only. This avoids recovering cyanoacetic acid, which the ester route does not need. One difference must be settled in the shared block: #1648 assumes 5% excess cyanide, while the batch used here has 9.7%.

| Step | What happens | Sourced condition |
| --- | --- | --- |
| 1. Neutralise | Chloroacetic acid meets 50% caustic soda | Chilled with ice in the laboratory batch [5, p. 2 left, lines 40–44] |
| 2. Cyanate | Sodium cyanide displaces chloride | Hot cyanide solution added at 100 °C [5, p. 2 left, lines 44–48]; 90 °C in another description [1, p. 11] |
| 3. Evaporate | Water is removed under vacuum to a salt cake | Below 10% water preferred [5, p. 2 left, lines 1–5] |
| 4. React | Cake, ethanol, solvent and sulfuric acid; exothermic start, then reflux | 72–78 °C for about 12 h with benzene present [4, 2:48–55] |
| 5. Extract | Dilute with water, extract the ester three times | 65 gal water; 50, 60 and 60 gal benzene [4, 3:1–7] |
| 6. Wash | Water, dilute caustic, water | [4, 3:7–12] |
| 7. Strip | Remove the solvent | Up to 125 °C, then under vacuum [4, 3:12–19] |
| 8. Distil | Vacuum distillation to grade | 108–109 °C at 40 mbar [3, 9:60–65] |

**Two changes to the 1949 recipe:**

- **Toluene replaces benzene (ASSUMED).** Benzene has a US workplace limit of 1 ppm [10]. A patent names toluene as a suitable extraction solvent [5, p. 1 left, lines 30–34]. Its effect on yield, reflux temperature and extraction is **OPEN**.
- **Step 8 is added.** The stripped ester held only 94.5% DEM [4, 3:22–24], which misses the 99% grade.

## Reactions

```text
Neutralise  ClCH2COOH + NaOH -> ClCH2COONa + H2O
Cyanate     ClCH2COONa + NaCN -> NCCH2COONa + NaCl
React       NCCH2COONa + 2 C2H5OH + 2 H2SO4
              -> CH2(COOC2H5)2 + NaHSO4 + NH4HSO4
Overall     ClCH2COOH + NaOH + NaCN + 2 C2H5OH + 2 H2SO4
              -> CH2(COOC2H5)2 + NaCl + NaHSO4 + NH4HSO4 + H2O
```

The reaction step has no net water. Hydrolysis of the nitrile uses the water that esterification forms.

**Side reactions:**

- **Monoester:** `NCCH2COONa + C2H5OH + H2O + 2 H2SO4 -> HOOCCH2COOC2H5 + NaHSO4 + NH4HSO4`. The patents name monoester and free malonic acid as the main loss [5, p. 1 left, lines 41–48]. The wash liquor carries them away.
- **Glycolate:** `ClCH2COONa + NaCN + H2O -> HOCH2COONa + NaCl + HCN`, as in #1648.
- **Hydrogen chloride:** the cake contains the NaCl, so `NaCl + H2SO4 -> NaHSO4 + HCl` can run.
- **Decarboxylation:** malonic acid starts to lose CO2 at about 70 °C [2, 1:33–36]. Acetic acid and its ester follow.

## Mass balance

**The yield comes from one batch** [4, 2:42–55 and 3:22–28]. *Calculated* from its masses:

| Quantity | Value |
| --- | --- |
| Chloroacetic acid | 640 lb, 3.072 kmol |
| Sodium cyanide | 364 lb, counted as 100%: 1.097 mol/mol |
| Sulfuric acid | 1,870 lb, counted as 100%: 2.82 mol/mol. The patent states 2.8 [4, 2:4–7] |
| Ethanol | 135 gal. The patent states 2.8 mol/mol [4, 2:4–7] |
| Product | 909 lb at 94.5%, so 389.6 kg of DEM |
| **Contained yield** | **79.2%** |

The patent reports "about 90 percent" because it divides by an assumed 90% purity. Never use that figure as a chemical yield.

**Inputs of the reference case:**

| Quantity | Value | Status |
| --- | --- | --- |
| Cyanation yield | 97% | Shared block of #1648, **ASSUMED** there |
| Glycolate; chloroacetate left | 1.5% each | As above |
| DEM formed, on chloroacetic acid | 79.2% | *Calculated* from [4] |
| Rest of the cyanoacetate | 17.8%, all as monoester | *Calculated* by difference; the species is **ASSUMED** |
| Recovery in step 8 | 98% | **ASSUMED** |
| Sulfuric acid; ethanol | 2.8 mol/mol each | [4, 2:4–7] |

| kg per 1,000 kg DEM | Full yield, no excess | Reference case |
| --- | --- | --- |
| In: chloroacetic acid | 590.0 | 760.1 |
| In: sodium hydroxide, step 1 | 249.7 | 321.7 |
| In: sodium cyanide | 306.0 | 432.5 |
| In: sulfuric acid | 1,224.7 | 2,209.0 |
| In: ethanol | 575.3 | 1,037.6 |
| **Total in** | **2,945.6** | **4,761.0** |
| Out: diethyl malonate | 1,000.0 | 1,000.0 |
| Out: diethyl malonate in residue | 0 | 20.4 |
| Out: monoethyl malonate | 0 | 189.2 |
| Out: glycolic acid | 0 | 9.2 |
| Out: chloroacetic acid | 0 | 11.4 |
| Out: HCN equivalent of unused cyanide | 0 | 27.6 |
| Out: ethanol, unused | 0 | 384.7 |
| Out: sodium chloride | 364.9 | 463.1 |
| Out: sodium hydrogensulfate | 749.6 | 1,073.9 |
| Out: ammonium hydrogensulfate | 718.7 | 898.2 |
| Out: free sulfuric acid | 0 | 566.5 |
| Out: water formed, net | 112.5 | 116.9 |
| **Total out** | **2,945.6** | **4,761.0** |

| Element, reference case, kg/t | In | Out |
| --- | --- | --- |
| Carbon | 840.3 | 840.3 |
| Nitrogen | 123.6 | 123.6 |
| Sodium | 387.8 | 387.8 |
| Chlorine | 285.2 | 285.2 |
| Sulfur | 722.2 | 722.2 |

**How to read it.** The table closes by construction, because the losses are set by difference. It checks our stoichiometry, not the plant. Feeds count as 100%. The salts are written as hydrogensulfates and NaCl by convention; the real speciation is **OPEN**. The outputs are the inventory **before** the acid liquor is neutralised; [the salt section](#ammonium-and-sodium-salts) gives the state after it. Left out: neutralisation caustic, water carried by the feeds, dilution and wash water, wash caustic, drying salt and solvent losses. Product impurities are not itemised.

### Yield improvement case

Returning the alkaline wash liquor to the next batch esterifies the monoester. In a laboratory series of three batches at 2 mol each, the yields were 77.3%, 85.2% and 90.4% [5, p. 2 left, line 38 to right, line 9].

**The reported average of 87.8% includes a fourth operation.** The third batch's wash liquor was made strongly alkaline, evaporated to dryness and heated again with ethanol and sulfuric acid. This gave another 33.8 g of ester, or 10.6% on one batch [5, p. 2 right, lines 9–19]. The patent does not state the ethanol, acid and caustic used there. **Those inputs are OPEN.**

The product, pooled with that of Example 2 and distilled, held 94.5% DEM [5, p. 2 right, lines 30–36]. We take that assay for the whole series (**ASSUMED**). Each batch was charged with 1.00 mol NaCN, 2.25 mol H2SO4 and 2.35 mol ethanol per mol of chloroacetic acid.

| kg per 1,000 kg DEM (*calculated*, other inputs as in the reference case) | Reference case | Three batches, recovery left out | Three batches plus recovery |
| --- | --- | --- | --- |
| Contained yield before step 8 | 79.2% | 79.6% | 82.9% |
| Chloroacetic acid | 760 | 756 | 726 |
| Sodium cyanide | 432 | 392 | 377 |
| Sulfuric acid | 2,209 | 1,766 | 1,696 **+ recovery charge, OPEN** |
| Ethanol | 1,038 | 866 | 832 **+ recovery charge, OPEN** |

- **Of the two series columns, only the first matches its product with all the acid and ethanol used.** It needs 20% less acid than the reference case at almost the same yield. That saving comes from the smaller acid charge per batch, not from the recycle. The column gives no credit for the monoester left in the last wash liquor.
- **The last column gives lower limits for acid and ethanol, so it proves no saving.** If the recovery took the same charge as a full batch, the totals would be 2,261 kg of acid and 1,109 kg of ethanol, both above the reference case. That is an illustration, not a forecast. The acid saving vanishes once the recovery takes 91% of a batch charge.
- The caustic in the wash liquors is also **OPEN** in all columns. It consumes acid when the liquor returns.
- The series has a different recipe from the reference case, so the comparison does not isolate the effect of the recycle. A plant that recycles continuously would not need the separate recovery, but its steady-state yield is **OPEN**.

### Ammonium and sodium salts

- The nitrogen leaves as ammonium, equal to **516 kg of ammonium sulfate per tonne** of DEM (*calculated*). It is mixed with sodium salts and organics, so we take no by-product credit.
- **Before neutralisation** the liquor holds 463 kg of NaCl, 1,074 kg of sodium hydrogensulfate and 898 kg of ammonium hydrogensulfate: 2,435 kg of salts. The 566 kg of free sulfuric acid comes on top.
- **After neutralisation** with caustic soda (**ASSUMED**) to neutral sulfates, this becomes 463 kg of NaCl, 2,645 kg of sodium sulfate and 516 kg of ammonium sulfate: **3,624 kg of salts**, dry basis. It takes 1,132 kg of NaOH and forms 510 kg of water (*calculated*).
- The final waste is larger than this salt figure: it also carries water, organics and spent scrubbing, washing and cyanide-destruction reagents. Its mass and composition are **OPEN**. Another base, such as lime, would change them.
- If all free acid drove HCl out of the salt, 211 kg/t of HCl would form (*calculated*). That is a stoichiometric illustration, not a forecast. The measured release is **OPEN**.

## The alternatives in numbers

**Dimethyl malonate by carbonylation.** Reaction: `ClCH2COOCH3 + CO + CH3ONa -> CH2(COOCH3)2 + NaCl`. A 7.5 L laboratory run at 60 °C and 5.2 atm gauge converted 5.50 of 8.00 mol of ester and gave 660 g of DMM, a 91% yield on converted ester [11, 4:45–54].

| kg per 1,000 kg DMM (*calculated* from the run) | In | Out |
| --- | --- | --- |
| Methyl chloroacetate, converted | 905 | – |
| Sodium methylate | 450 | – |
| Carbon monoxide, taken as equal to the DMM formed | 212 | – |
| Dimethyl malonate | – | 1,000 |
| Sodium chloride, one per ester converted | – | 487 |
| Methyl acetate | – | 33 |
| High boilers | – | 30 |
| **Total** | **1,567** | **1,551** |

The open residual is 16 kg/t. This route makes 487 kg of neutral salt per tonne, about one seventh of the 3.6 t/t that the reference case leaves after neutralisation. It handles no cyanide. Its weak points are the cobalt and the base:

- The run charged 13 kg of cobalt per tonne of DMM (*calculated*), so the catalyst must be recycled.
- A patent recycle loses 6% of the cobalt to the aqueous phase in one step (*calculated* from [12, 5:42–50]) and reaches 80% in the next [12, 5:60].
- That patent claims 90.5% yield for DEM [12, 5:38–41]. Its own masses give 80.3% on the ester charged (*calculated* from 30 kg fed and 31.5 kg formed). The basis of the claim is not stated.

**Hydrochloric acid variant.** Cyanoacetic acid is hydrolysed with 2 mol of HCl at about 75 °C for 5 h. Excess HCl and water are evaporated, ethanol dissolves the malonic acid, and solid ammonium chloride is filtered off [3, 8:56–67 and 9:11–18]. The run gave 90.0 g of 99.7% DEM, or 91.4% on cyanoacetic acid (*calculated*; the patent states 91.9% [3, 9:66–10:3]). It avoids the sulfate waste, but it needs salt-free cyanoacetic acid and an HCl loop in corrosion-resistant equipment. **This is the first variant to compare once the reference case runs.**

**Free malonic acid.** `CH2(COOCH3)2 + 2 H2O -> CH2(COOH)2 + 2 CH3OH`.

- Over acid resin at 65–70 °C and 200–250 mbar for about 12 h, 400 g of DMM gave 300 g of acid at 99.5% [2, 6:57–67 and 7:1–8]. That is a contained yield of 94.7%, so 1.34 t of DMM per tonne and 0.62 t of methanol formed (*calculated*).
- In dilute sulfuric acid at 70 °C, DEM took 47 h and gave 81.6% as crystals, on the ester consumed [7, p. 3 left, lines 29–50 and p. 3 right, line 1].
- From cyanoacetic acid directly, 147.0 g crystallised from 1.5 mol, 93.8% in the first crop (*calculated* from [3, 7:42–8:8]). It gives 514 kg of ammonium chloride per tonne at full yield.

All are laboratory or single-batch results, not plant data.

## Energy and utilities

**Only the evaporation in step 3 can be estimated.** The basis is a cake with 10% water and a latent heat of 2,256 kJ/kg for water at 101.325 kPa [13]. A single effect without feed heating, boiling point rise or losses is **ASSUMED**.

| Case | Water evaporated, t per t DEM | Heat, GJ per t DEM |
| --- | --- | --- |
| Library feed strengths: 75% acid, 50% caustic, cyanide dissolved in twice its mass of water | 1.45 | 3.3 |
| Dilution of the laboratory batch [5, p. 2 left, lines 40–48] | 3.73 | 8.4 |

Feed dilution therefore changes this duty by a factor of 2.6. Starting from concentrated feeds is the first energy measure.

**Solvent and ethanol recovery is the other large load.** The batch uses 235 gal of benzene, 2.3 L per kg of DEM, and leaves 385 kg/t of ethanol in excess. The duty, the ethanol split between the phases, and all steam, power, cooling and nitrogen figures are **OPEN**.

## Wastes and hazards

1. **HCN on acidification.** Unused cyanide equals 28 kg of HCN per tonne of DEM in the reference case (*calculated* from ASSUMED cyanation). How much leaves as gas and how much hydrolyses is **OPEN**. The US workplace limit is 10 ppm [14]. Treat step 4 as an HCN-releasing step: closed equipment, a caustic scrubber and gas detection. Test the cake for free cyanide before adding acid, and keep acid and cyanide storage apart.
2. **Iron cyanide.** The patents report Prussian blue when the reaction runs in iron stills. It stabilises emulsions and is hard to remove [4, 2:26–34]. It also shows that cyanide reaches the acid step. The material of construction is **OPEN**.
3. **Acid salt liquor.** Before neutralisation: 2.435 t/t of NaCl and hydrogensulfates and 0.566 t/t of free acid, plus monoester and ethanol. After neutralisation with caustic (**ASSUMED**): about 3.6 t/t of neutral salts in water, which is what leaves the boundary. Its cyanide content is **OPEN**. The [cyanide-detoxification-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/cyanide-detoxification-1) brief covers a different feed, so its dose does not transfer.
4. **Hydrogen chloride** can leave with the vent. Scrub it separately from HCN if possible.
5. **Exotherm.** The first reaction is exothermic [4, 2:51–53]. No heat of reaction or calorimetry was found.
6. **Flammable solvents:** ethanol and toluene under reflux with strong acid. Ethyl chloride and diethyl ether as by-products are **not assessed**.
7. **For the carbonylation alternative:** carbon monoxide and cobalt carbonyl. **Not assessed** here.

## Links to the library

[coverage.yaml](https://github.com/ChemE-as-Code/process-library/blob/main/coverage.yaml) has no entry for malonic acid or its esters. Quantities are for 4,000 t/a of DEM.

| Entry | Link |
| --- | --- |
| [chloroacetic-acid-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/chloroacetic-acid-1) | Supplies 3.0 kt/a, 10% of its 30 kt/a |
| [sodium-cyanide-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/sodium-cyanide-1) | Supplies 1.7 kt/a, 3.5% of its 50 kt/a |
| [ethanol-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/ethanol-1) | Supplies up to 4.2 kt/a; 1.5 kt/a of this is excess to recover |
| [sulfuric-acid-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/sulfuric-acid-1), [chlor-alkali-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/chlor-alkali-1) | Supply 8.8 kt/a of acid, 1.3 kt/a of caustic for step 1 and 4.5 kt/a to neutralise the acid liquor, if caustic is used |
| [methanol-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/methanol-1), [carbon monoxide brief](893-carbon-monoxide.md) | Feeds for DMM by carbonylation |
| [hydrogen-cyanide-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hydrogen-cyanide-1) | Only for the HCN variant of the shared block in #1648 |
| [malononitrile-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/malononitrile-1) | No link: it starts from acetonitrile and cyanogen chloride |
| [ammonium-sulfate-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/ammonium-sulfate-1) | No link: our ammonium leaves in a mixed, contaminated liquor |

**Consumers.** No process or brief here takes a malonate on its selected route. The [cinnamic acid brief](922-cinnamic-acid.md) lists a malonic acid route and does not select it. Outside the library, half of DEM goes to pharmaceutical intermediates, 30% to agrochemicals and 20% to industrial chemicals [1, p. 12].

## Open points

| Missing | Why it matters |
| --- | --- |
| Current plants, their routes and tonnages | Deployment evidence for the selected route is historical |
| Cyanation yield and free cyanide in the cake | Sets the HCN load |
| Split of the 17.8% loss: monoester, malonic acid, amide, acetic acid | Sets the recycle and the wastewater load |
| Yield, extraction and washing with toluene | The recipe was run with benzene |
| Ethanol, acid and caustic for wash liquor recovery in [5] | Decides whether the recycle case saves acid |
| Composition of the acid liquor, neutralised liquor and vent | Waste route, scrubber and materials |
| Distillation to 99% and its recovery | 98% is ASSUMED |
| Ethanol and solvent recovery duties, electricity | No energy total is possible |
| Heat of reaction, thermal stability | Cooling and relief |
| Cobalt make-up in a real carbonylation plant | Decides between the two routes for DMM |

## Recommendation and next step

**Keep P2.** The product has a clear market and both main feeds exist in the library. Build in this order:

1. A shared sodium cyanoacetate block with #1648, with one agreed cyanide excess.
2. The diethyl malonate block at 500 kg/h: a block flow diagram that closes C, N, Na, Cl, S, water, ethanol and solvent.
3. The hydrochloric acid variant on the same basis, compared on salt per tonne after neutralisation.
4. Dimethyl malonate by carbonylation and the free acid, as separate entries.

A person still has to confirm the reference product, the capacity, toluene as solvent, and the hand-over with #1648.

## Source register

Read on 2026-12-29. Facts are restated in our own words. Patent results describe what was reported, not current plant performance. The USPTO says patent text is typically free of copyright; no licence is claimed beyond that.

| No. | Source | Reuse |
| --- | --- | --- |
| 1 | OECD/UNEP, *SIDS Initial Assessment Report: Malonic acid diesters*, SIAM 20, 2005, [PDF](https://hpvchemicals.oecd.org/ui/handler.axd?id=564218be-0bb8-498a-9bc4-4137878697fe). Pages 5, 6, 7, 11 and 12 used. Production facts there come from the producer (Degussa) and from Hildbrand and Pollak (2002), not read here | No open licence found in the document; single facts only |
| 2 | K.-D. Steffen, [US 5,886,219](https://patents.google.com/patent/US5886219A/en), Hüls AG, 1999, Example 8 | US patent text |
| 3 | O. V. Carvalho et al., [US 6,395,931 B1](https://patents.google.com/patent/US6395931B1/en), Trikem S.A., 2002, Examples 1, 3 and 4 | US patent text |
| 4 | C. F. Christie, *Manufacture of malonic ester*, [US 2,459,144](https://patents.google.com/patent/US2459144A/en), Eli Lilly and Company, 1949. Read as page images; lines counted by hand | US patent text |
| 5 | W. C. Stoesser, *Preparation of malonic esters*, [US 2,337,858](https://patents.google.com/patent/US2337858A/en), The Dow Chemical Company, 1943. Examples 1–3; cited by page and column side | US patent text |
| 6 | US EPA, [2024 Chemical Data Reporting public data](https://www.epa.gov/chemical-data-reporting/access-cdr-data), national aggregate and manufacture–import files. Bands for 2023 converted from 7.0–8.5, 1–5 and below 0.075 million lb | US federal data |
| 7 | E. C. Britton and E. Monroe, *Production of malonic acid*, [US 2,373,011](https://patents.google.com/patent/US2373011A/en), The Dow Chemical Company, 1945, Example 1 | US patent text |
| 8 | D. Schell, *Scale Up of Malonic Acid Fermentation Process*, CRADA CRD-16-612, [NREL/TP-5100-71316](https://docs.nlr.gov/docs/fy18osti/71316.pdf), 2018, p. 1. No titre is used | US national laboratory report; facts only |
| 9 | V. Ioannidou et al., *Process Synthesis, Design and Techno-Economic Assessment of Malonic Acid Production*, Processes 12 (2024) 2559, [doi:10.3390/pr12112559](https://doi.org/10.3390/pr12112559) | CC BY 4.0 |
| 10 | [29 CFR 1910.1028(c)(1)](https://www.ecfr.gov/current/title-29/section-1910.1028), benzene | US federal law |
| 11 | U. Prange et al., [US 4,399,300](https://patents.google.com/patent/US4399300A/en), Dynamit Nobel AG, 1983, Example 2 | US patent text |
| 12 | P. Coste et al., [US 5,026,900](https://patents.google.com/patent/US5026900A/en), Rhône-Poulenc, 1991, the single example | US patent text |
| 13 | `chemicals` 1.5.2 (Python, MIT): atomic masses from `elements.periodic_table`; latent heat from the `iapws` module (IAPWS-95 formulation, R6-95; not read) | MIT |
| 14 | [29 CFR 1910.1000, Table Z-1](https://www.ecfr.gov/current/title-29/section-1910.1000), hydrogen cyanide | US federal law |
| – | *Malonic Acid and Derivatives*, Ullmann's Encyclopedia of Industrial Chemistry, [doi:10.1002/14356007.a16_063.pub2](https://doi.org/10.1002/14356007.a16_063.pub2). Named on the issue, not read here | Pointer only; no value used |

<details>
<summary>Script for the reference balance</summary>

```python
# kg per 1,000 kg diethyl malonate; atomic masses from chemicals 1.5.2 [13]
H, C, N, O, Na, S, Cl = 1.00794, 12.0107, 14.0067, 15.9994, 22.98977, 32.065, 35.453
mca, naoh, nacn = 2*C+3*H+Cl+2*O, Na+O+H, Na+C+N
acid, etoh, water = 2*H+S+4*O, 2*C+6*H+O, 2*H+O
dem, mono, glyc = 7*C+12*H+4*O, 5*C+8*H+4*O, 2*C+4*H+3*O
hcn, nacl, nahs, ahs = H+C+N, Na+Cl, Na+H+S+4*O, N+5*H+S+4*O
# y cyanation, g glycolate, x cyanide excess, d DEM formed, r distillation, a acid, e ethanol
def balance(y, g, x, d, r, a, e):
    n, m = 1000/(dem*d*r), y - d          # kmol chloroacetic acid; monoester
    feeds = [mca, naoh, (1+x)*nacn, a*acid, e*etoh]
    s = 2 + x - y - g                     # sodium not bound as NaCl
    outs = [d*r*dem, d*(1-r)*dem, m*mono, g*glyc, (1-y-g)*mca, (1+x-y)*hcn,
            (e-2*d-m)*etoh, (y+g)*nacl, s*nahs, y*ahs, (a-s-y)*acid, (1-g-m)*water]
    return [n*v for v in feeds], n*sum(feeds), [n*v for v in outs], n*sum(outs)
print(balance(1, 0, 0, 1, 1, 2, 2))                                  # full yield
print(balance(0.97, 0.015, 0.097, 0.792, 0.98, 2.8, 2.8))            # reference case
print(balance(0.97, 0.015, 0, 0.796, 0.98, 2.25, 2.35))              # recycle, recovery left out
print(balance(0.97, 0.015, 0, 0.829, 0.98, 2.25, 2.35))              # recovery product in, its reagents not
# reference case: caustic, then NaCl, (NH4)2SO4, Na2SO4 and water after neutralisation
o = balance(0.97, 0.015, 0.097, 0.792, 0.98, 2.8, 2.8)[2]
b, a2, f = o[8]/nahs, o[9]/ahs, o[10]/acid
k = b + a2 + 2*f
print(k*naoh, o[7], a2/2*(2*ahs-acid), (b+a2/2+f)*(2*Na+S+4*O), k*water)
```

</details>
