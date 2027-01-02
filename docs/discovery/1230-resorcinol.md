---
stage: design-brief/v1
issue: 1230
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: oxygenates
family_note: ''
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
# Resorcinol from *m*-diisopropylbenzene, with acetone

[Issue #1230](https://github.com/ChemE-as-Code/process-library/issues/1230) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent #306](https://github.com/ChemE-as-Code/process-library/issues/306)

**Unreviewed discovery brief · P3 · no process ID reserved** · calculation maturity *not assessed*.

**Recommendation: model resorcinol by oxidation of *m*-diisopropylbenzene (DIPB) and acid cleavage, with acetone as
co-product. Keep hydrolysis of *m*-phenylenediamine as the second case.**

**Main findings**

- **The route runs at large scale.** Sumitomo Chemical announced 32,000 t/a at two Japanese works [1] and uses the DIPB
  route [2].
- **The balance rests on laboratory yields.** One Koppers patent application covers every reaction step [3]. Its oxidation
  without alkali differs from the industrial practice it describes, so **deployment of the selected configuration stays
  unverified**.
- **One tonne of product consumes about 1.83 t of DIPB**, a molar yield of 80%. The ideal is 1.46 t.
- **Acetone is as large as the product**, up to 1.08 t per tonne. Allocation will strongly affect the result.
- **Benzene sulfonation lost its only US plant in 2017** [2]. Even at full yield it makes 2.3 t of sodium sulfite and 1.3 t
  of sodium sulfate per tonne.
- **Energy is OPEN.** Solvent recovery is the likely main load.

**ASSUMED** marks a value chosen here, *calculated* our own arithmetic, and **OPEN** a value not found. Numbers in brackets
refer to the [source register](#source-register). Patent locations are page:line of the printed EP document.

| Short name | Compound | Formula | g/mol |
| --- | --- | --- | ---: |
| DIPB | *m*-Diisopropylbenzene (*o*-DIPB is the *ortho* isomer) | C₁₂H₁₈ | 162.276 |
| MHP | Its monohydroperoxide, recycled | C₁₂H₁₈O₂ | not used |
| DHP | Its dihydroperoxide | C₁₂H₁₈O₄ | 226.272 |
| HHP | Its hydroxy-hydroperoxide | C₁₂H₁₈O₃ | 210.273 |
| Resorcinol | Benzene-1,3-diol | C₆H₆O₂ | 110.112 |
| Acetone | | C₃H₆O | 58.080 |
| MIBK | Methyl isobutyl ketone, a solvent | C₆H₁₂O | not used |

Molar masses are *calculated* from the IUPAC 2021 abridged atomic weights, as in the library registry. Others used: oxygen
31.998, hydrogen peroxide 34.014, water 18.015.

## Product

| Item | Reference | Basis |
| --- | --- | --- |
| Product | Resorcinol, CAS 108-46-3 | |
| Grade | Amino-Chem "High-Class Product" | Sold by a named producer; full specification online [13] |
| Purity | At least 99.0% resorcinol | The assay line of that grade [13]. The page gives no basis for the per cent; mass is **ASSUMED** |
| Organic impurities | At most 0.05% each of hydroquinone, catechol and phenol | The same grade [13] |
| Crystallisation point | At least 109.0 °C | The same grade [13] |
| Water | At most 0.2% | Not in [13]; taken from Atul's data sheet [14, p. 1] |
| Form | Solid flake, white or beige | [13]. Atul also sells flakes [14, p. 1] |
| Packing | Paper bags, woven bags or fibre drums | [13]; outside the gate |

**How firm is the purity?** Producers state two kinds of figure:

| Product | Assay | Second purity line | Form |
| --- | ---: | ---: | --- |
| **Amino-Chem, High-Class (reference)** [13] | **≥ 99.0%** | ≥ 99.7% | Flake |
| Amino-Chem, Qualified [13] | ≥ 98.5% | ≥ 99.0% | Flake |
| Atul [14, p. 1] | not given | ≥ 99.5% by liquid chromatography | Flake |

- **The assay is used here,** because the balance needs a content. Amino-Chem labels it
  "amino value" for the first grade and "content" for the second; neither method is explained.
- **Independent analyses agree:** three of four batches in an EU safety opinion have titres, of 98.8, above 98.4 and above
  99 g/100 g. All four have chromatographic purities from above 99 to 100 area% [4, section 3.1.4, p. 7].
- **Effect on the balance:** at 99.7% the DIPB consumed rises from 1,829 to 1,842 kg (*calculated*).
- **Different route:** Amino-Chem makes resorcinol from *m*-phenylenediamine [7]. That the DIPB route meets the same
  specification is **ASSUMED**; Sumitomo's own specification is **OPEN**.
- **Melt:** both producers offer flakes, so molten delivery is not considered.

**Functional unit: 1,000 kg of flaked product, holding 990 kg of resorcinol (99.0%, the minimum assay of [13]), at the
plant gate before packing.**

**Outside the gate:** rubber additives, resorcinol resins and adhesives. They consume this product and are separate
processes. Tyres take about half of all resorcinol [1].

## Routes and demonstrated scale

| Route | Producer and scale | Decision |
| --- | --- | --- |
| **DIPB, air or oxygen, then acid** | Sumitomo Chemical, Japan: Chiba 20,000 t/a, and Oita raised from 10,000 to 12,000 t/a in a plan for early 2018 [1]. Route named by [2]. Present operation **OPEN** | **Reference** |
| *m*-Phenylenediamine and water with acid | Amino-Chem, China, states this route on its own site [7]. It started production in 2009 and was reported in 2017 as the largest producer by capacity [2]. Tonnage **OPEN** | Second case |
| Benzene disulfonation and caustic fusion | Indspec, Petrolia, Pennsylvania: the only US producer until it stopped in 2017 [2]. Hoechst in Germany stopped in 1991 [6, section 4.2]. EPA calls the plant one of the world's largest resorcinol producers [8, site background]. Tonnage and any plant still using the route **OPEN** | Not selected |

**Market size.** US manufacture plus imports were 10–50 million lb in each year from 2020 to 2023 [5], or 4.5–23 kt
(*calculated* at 0.45359237 kg per lb). Sumitomo's US company reports imports only, with a confidential volume [5]. World
demand was estimated at 55,000–60,000 t/a in 2017 [1].

### Why DIPB

- **Its yields are published step by step,** in one linked series of experiments.
- **Its scale is announced by the producer,** per site.
- **Its co-product, acetone, is already in the library.** The other routes leave inorganic salts.

**The main weakness:** the largest producer uses another route. A dataset for *average* production would need both.

### The other routes at full yield

*Calculated* per 990 kg of resorcinol. Real plants use more; yields and excess reagents are **OPEN**.

| Route | In, kg | Out besides resorcinol, kg |
| --- | --- | --- |
| Sulfonation | Benzene 702, sulfur trioxide 1,440, sodium hydroxide 2,158, sulfuric acid 882 | Sodium sulfite 2,266, sodium sulfate 1,277, water 648 |
| Hydrolysis | *m*-Phenylenediamine 972, water 324, sulfuric acid 882 | Ammonium sulfate 1,188 |

The net reactions behind the table are:

- **Sulfonation:** C₆H₆ + 2 SO₃ + 6 NaOH + H₂SO₄ → C₆H₆O₂ + 2 Na₂SO₃ + Na₂SO₄ + 4 H₂O. Acidifying with sulfuric acid is
  **ASSUMED**; another acid changes the salts.
- **Hydrolysis:** C₆H₈N₂ + 2 H₂O + H₂SO₄ → C₆H₆O₂ + (NH₄)₂SO₄. Sulfuric acid is **ASSUMED**. Amino-Chem also sells
  ammonium sulfate [7], which fits.

Sulfonation needs 4.5 kg of reagents and makes 3.6 kg of salts per kg of resorcinol even without losses. The plant manager
at Petrolia gave oversupply and a less efficient process as reasons for closing [2].

## Boundary and process chain

- **Purchased feeds:** commercial *m*-DIPB, oxygen or air, hydrogen peroxide, sulfuric acid, sodium hydroxide, catalyst,
  solvent make-up.
- **Out:** resorcinol, acetone, returned DIPB, heavy organics, phenolic and salty wastewater, off-gas.
- **Outside:** DIPB manufacture and isomerisation, final wastewater treatment, burning of heavies, packing.

| Step inside the gate | What happens | Known conditions |
| --- | --- | --- |
| 1. Oxidation | DIPB and recycled MHP take up oxygen, without alkali | 85 °C, 1 atm, 24–32 h per cycle; 52% DIPB conversion per cycle [3, 20:17–38, Table IX] |
| 2. Alkaline extraction | DHP and HHP move into 4% sodium hydroxide. MHP and DIPB stay in the oil and return to step 1 | Two extractions, each with an equal weight [3, 14:24–25] |
| 3. DIPB withdrawal | A fifth of the unreacted DIPB is flashed off and returned to the supplier, so that *o*-DIPB does not build up | [3, 14:29–30 and 21:1–4] |
| 4. Back-extraction | MIBK takes up DHP and HHP and is evaporated | 80 °C [3, 14:28–29] |
| 5. Peroxide treatment | Hydrogen peroxide and some sulfuric acid turn HHP into DHP, in toluene | 40 °C, 1 h [3, 21:43–47] |
| 6. Drying and cleavage | Boron trifluoride splits DHP into resorcinol and acetone | 50 °C, 45 min [3, 21:48–53]; water at most about 0.1 wt% [3, 22:51–52] |
| 7. Neutralising and washing | Catalyst is removed at once, because it lowers the yield | [3, 24:35–39] |
| 8. Acetone and solvent recovery | Distillation, solvents returned | **OPEN** |
| 9. Purification and flaking | Vacuum distillation. One patent keeps the pot below 210 °C [9, 5:15–17] | Pressure, yield **OPEN** |

**How industry differs.** The patent believes that Sumitomo and Mitsui oxidise with dilute sodium hydroxide present, at
95–115 °C and up to 10 atm (Sumitomo) or 80–110 °C (Mitsui), and cleave with sulfuric acid [3, 2:16–44]. This is a
competitor's account, not a plant record.

## Reactions

| | Reaction | Role |
| --- | --- | --- |
| R1 | C₁₂H₁₈ + 2 O₂ → C₁₂H₁₈O₄ | Oxidation to DHP, through MHP |
| R2 | C₁₂H₁₈ + 1½ O₂ → C₁₂H₁₈O₃ | Formation of HHP, net |
| R3 | C₁₂H₁₈O₃ + H₂O₂ → C₁₂H₁₈O₄ + H₂O | HHP converted to DHP |
| R4 | C₁₂H₁₈O₄ → C₆H₆O₂ + 2 C₃H₆O | Cleavage to resorcinol and acetone |

Overall at full yield: C₁₂H₁₈ + 2 O₂ → C₆H₆O₂ + 2 C₃H₆O.

Known side products are ketones and methanol from the hydroperoxides, dicarbinol and olefin carbinol
[3, 4:32–62], and resins and adducts of resorcinol with acetone and isopropenylphenol [9, 3:28–31].

## Material balance

### Basis

| Input | Value | Source |
| --- | ---: | --- |
| DHP and HHP from converted DIPB | 92.8 mol% | Average of recycles 1–9 with commercial DIPB [3, p. 20, Table IX]. The patent does not count DIPB held as MHP and monocarbinol, because both are recycled |
| DHP in DHP and HHP | 75.0 mol% | The same table |
| Resorcinol from DHP and HHP | 88.6 mol% | Average of seven runs with peroxide treatment [3, p. 22, Table X] |
| DIPB withdrawn | 0.2 mol per mol of DHP and HHP | 5 mol% withdrawn for 25 mol% made [3, 21:1–4] |
| Resorcinol recovered in purification | 97% | **ASSUMED**; no yield found |
| Hydrogen peroxide | Stoichiometric for R3 | Dilute peroxide in this amount gave 88.3% [3, 21:34–36]. The Table X procedure used 400% excess [3, 21:44–45] |

**All HHP is counted as converted by R3** (**ASSUMED**). The patent infers 70–95% [3, 22:25–27]; unconverted HHP is
therefore part of the cleavage loss.

### Arithmetic

1. Resorcinol in the product: 990 / 110.112 = 8.991 kmol.
2. Before purification: 8.991 / 0.97 = 9.269 kmol.
3. DHP and HHP needed: 9.269 / 0.886 = 10.462 kmol, of which 7.846 DHP and 2.615 HHP.
4. DIPB consumed: 10.462 / 0.928 = 11.273 kmol = 1,829.4 kg.
5. DIPB withdrawn: 0.2 × 10.462 = 2.092 kmol = 339.5 kg.
6. Oxygen: (2 × 7.846 + 1.5 × 2.615) × 31.998 = 627.7 kg.
7. Hydrogen peroxide: 2.615 × 34.014 = 89.0 kg. Water: 2.615 × 18.015 = 47.1 kg.
8. Acetone from the resorcinol formed: 2 × 9.269 × 58.080 = 1,076.7 kg.

Unrounded values are carried through. The molar yield is 8.991 / 11.273 = **79.8%** on DIPB consumed.

### Reference case, per 1,000 kg of product

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| DIPB consumed | 1,829.4 | **Resorcinol** | **990.0** |
| Oxygen taken up for DHP and HHP | 627.7 | Impurities in the product | 10.0 |
| Hydrogen peroxide, 100% | 89.0 | Acetone, theoretical | 1,076.7 |
| | | Water from R3 | 47.1 |
| **Total** | **2,546.1** | **Total** | **2,123.8** |
| | | **Residual, in − out** | **422.2** |

Totals are summed before rounding.

**The residual is organic by-product.** It consists of:

- 131.7 kg of DIPB (0.812 kmol) that gave neither DHP nor HHP. Oxygen bound in these products is not counted (**OPEN**).
- 269.9 kg from the cleavage: 1.193 kmol, counted as DHP.
- 30.6 kg of resorcinol lost in purification.
- Less the 10.0 kg of impurities already in the product.

**Element check,** with these losses carried under the formulas above (kmol):

| Element | In | Out |
| --- | ---: | ---: |
| C | 135.28 | 135.28 |
| H | 208.15 | 208.15 |
| O | 44.46 | 44.46 |

The elements close by construction. This checks the arithmetic, not the real composition of the by-products.

### Feed use at ideal and stated yield

| kg per 1,000 kg of product | Ideal | Reference | Ratio |
| --- | ---: | ---: | ---: |
| DIPB | 1,459.0 | 1,829.4 | 1.25 |
| Oxygen | 575.4 | 627.7 | 1.09 |
| Acetone | 1,044.4 | 1,076.7 | 1.03 |

Ideal means 990 kg of resorcinol by R1 and R4 alone.

**Purchase of commercial DIPB.** The plant buys more than it consumes:

- The feed is 98% *m*-DIPB [3, 14:20], so it buys (1,829.4 + 339.5) / 0.98 = 2,213 kg.
- It returns 384 kg: 339.5 kg of DIPB and the 44 kg of feed impurities, which are **ASSUMED** to leave with it.
- In the later process, this return must be a loop to the DIPB maker, not a waste.

### Sensitivity

| Case | DIPB consumed, kg | Molar yield |
| --- | ---: | ---: |
| **Reference** | **1,829** | **80%** |
| Purification 100% | 1,774 | 82% |
| Purification 90% (**ASSUMED**) | 1,972 | 74% |
| Highest used cleavage run, 92.0% | 1,762 | 83% |
| Lowest used cleavage run, 85.1% | 1,905 | 77% |
| No peroxide treatment, 61.9% | 2,618 | 56% |
| Oxidation with 2% sodium hydroxide, 60.5% | 2,806 | 52% |

- **Cleavage values** come from [3, p. 22, Table X].
- **60.5% is *calculated*** from recycles 1–3 of [3, p. 10, Table IV] with the patent's own formula: 28.2 mol of DHP and HHP
  over 46.6 mol of DIPB. The run was limited to 1 atm and 100 °C, below what industry is believed to use [3, 9:20–21]. It
  is not an estimate of a Sumitomo or Mitsui plant.

### Checks

- **Overall yield.** The patent claims 80–86% on DIPB [3, 3:42–43]. The two measured steps give 0.928 × 0.886 = 82.2%. The
  patent does not say whether purification is included.
- **Ortho isomer.** It is not oxidised [3, 13:37–38], so what enters must leave. The feed brings 0.8% × 2,213 = 17.7 kg,
  which makes 4.6% of the returned stream. The patent measured 4.3% on average in the recycled DIPB [3, p. 19, Table IX],
  below its limit of about 6% [3, 13:29]. This supports the size of the withdrawal.
- **Yields may be optimistic.** The authors call them close to the maximum attainable [3, 22:27–29], and all runs were in
  glass flasks.

### Not in the table

| Item | Per 1,000 kg of product | Status |
| --- | ---: | --- |
| Nitrogen with the oxygen taken up, if air is used | 2,067 kg | *Calculated* at 21 vol% oxygen; excess air **OPEN** |
| Sodium hydroxide, sulfuric acid, neutralising alkali | **OPEN** | The laboratory loops are not closed |
| Boron trifluoride | 0.02–0.24 kg | *Calculated*: 10–100 ppm [3, 22:46–47] on 10.462 kmol counted as DHP, 2,367 kg |
| MIBK and toluene make-up | **OPEN** | Circulating solvents |
| Drying agent, wash water, wastewater | **OPEN** | |

## Acetone, other outputs and allocation

| Output | Per 1,000 kg of product | Question it raises |
| --- | ---: | --- |
| Acetone | Up to 1,077 kg | Co-product. Recovery **OPEN** |
| Returned DIPB | 384 kg | Internal loop if the DIPB step is included; otherwise a product or a returned feed |
| Heavy organics | About 422 kg | Waste or fuel. Burnt completely they give at most 1.13 t of carbon dioxide (*calculated* from 25.7 kmol of carbon) |
| Phenolic wastewater with sodium salts | **OPEN** | Waste |

**No allocation decision is made here.** Under `docs/system-model.md`, section 2, resorcinol and acetone come from one
reaction, so subdivision does not separate them. The rule then compares prices: economic allocation if the ratio per kg is
above 5, mass allocation otherwise. Resorcinol has no registry entry and no price, so the outcome is **OPEN**. By mass,
resorcinol would carry 1,000 / 2,077 = 48% (*calculated*, all acetone recovered).

## Energy

| Item | Value | Status |
| --- | ---: | --- |
| Heat released, R1 + R4 overall | −732.5 kJ/mol of DIPB | *Calculated* below |
| The same per tonne of product at ideal yield | −6.6 GJ | 8.991 kmol × 732.5 kJ/mol |
| Split between oxidation and cleavage | **OPEN** | No formation enthalpy for DHP or HHP was found. The cleavage is described as highly exothermic [9, 2:54–56] |
| Sulfonation route, overall | −898 kJ/mol of resorcinol | *Calculated* from pure liquid benzene and sulfur trioxide, solid hydroxide and dry salts; heats of solution not counted |
| Steam, power, cooling | **OPEN** | No plant value found |

**Formation enthalpies** at 298 K in kJ/mol, from the `chemicals` package [10]:

- Resorcinol, solid −368.0; acetone, liquid −248.4 (CRC data set).
- DIPB, liquid −132.3. This is the only liquid value in the package and comes from its NIST WebBook data set.
- Overall: −368.0 + 2 × (−248.4) − (−132.3) = −732.5.
- Sulfonation: benzene, liquid 49.1; sulfur trioxide, liquid −441.0; sodium hydroxide, solid −425.8; sulfuric acid, liquid
  −814.0; sodium sulfite, solid −1,100.8; sodium sulfate, solid −1,387.1; water, liquid −285.8 (all CRC data set).

**Solvent recovery is the likely main load.** The laboratory used 1.6 L of MIBK for 70.9 g of DHP and HHP
[3, 14:28–29 and p. 19, Table IX]. That scales to about 52 m³ per tonne of product (*calculated* on 2,325 kg of DHP and
HHP). A plant with countercurrent extraction would need far less (**ASSUMED**), but no figure was found.

## Hazards

**Not assessed.** No hazard study was made. These points must go into one:

| Hazard | Evidence | Consequence |
| --- | --- | --- |
| Hydroperoxide decomposition | MHP and DHP are thermally unstable under oxidation conditions [3, 4:9–11] | Limits on temperature and hold-up, emergency cooling, relief. Decomposition onset **OPEN** |
| Concentrated DHP | US transport rules have an entry for DHP (UN 3106). Whether any stream here fits it is **OPEN**, see below | Test data for the real mixtures; use DHP on site, in solution |
| Fast cleavage | The catalyst starts a vigorous exothermic reaction [3, 21:50–52] | Controlled dosing, cooling, low peroxide inventory |
| Hydrogen peroxide with organics and acid | Used in steps 5 and 6 together with toluene; it also reacts with MIBK [3, 21:29–33] | Remove MIBK first. Peroxides formed with ketones: **OPEN** |
| Oxygen and hydrocarbon vapour | Step 1 and its vent | Oxygen limit in the vent **OPEN** |
| Resorcinol | US waste code U201 when discarded [12]. EU classification **OPEN** | Closed flaking and packing; dust data **OPEN** |

**Transport entry for DHP: applicability OPEN.** All limits of the entry are mass percentages of the complete formulation
[11, paragraphs (c)(3) to (c)(5) and note 17]:

| Component | Limit, mass % | This process |
| --- | ---: | --- |
| DHP | At most 82 | **OPEN** |
| Diluent type A, boiling at 150 °C or above | At least 5 | **OPEN** |
| Water | At least 5 | **OPEN** |
| HHP | At most 8 | **OPEN** |

The patent reports DHP and HHP only relative to each other, in mol%. It does not give the solvent, water and other organics
left in the extract, so no mass percentage of a complete formulation can be calculated. The molar ratio must not be compared
with these limits. The entry also covers transport, and this process ships no DHP.

The sulfonation route would bring oleum or sulfur trioxide and molten caustic instead. The hydrolysis route would bring hot
acid under pressure (**ASSUMED**) and a toxic amine feed; neither was assessed.

## Library links and scope

| Entry | Relation |
| --- | --- |
| `cumene-1` | Makes diisopropylbenzenes and converts them back to cumene inside the process. It could supply DIPB if that stream were withdrawn and the *meta* isomer separated |
| `btx-1`; `propylene-pdh-1` | Benzene and propylene for the DIPB step. Reference demand without alkylation losses: 881 and 949 kg per tonne (*calculated* on DIPB consumed) |
| `asu-1`, `hydrogen-peroxide-1`, `chlor-alkali-1`, `sulfuric-acid-1` | Oxygen, peroxide, caustic and acid |
| `acetone-1` | Makes the same co-product by the same type of cleavage, from cumene |
| `m-phenylenediamine-1`, `ammonium-sulfate-1` | Feed and salt of the second case |
| `oleum-1`, `sodium-sulfite-1` | Feed and salt of the sulfonation route |
| [Hydroquinone brief #1036](1036-hydroquinone.md) | The *para* isomer, see below |
| [Aminophenols brief #847](847-aminophenols.md) | Consumer: 1,171 kg of resorcinol per tonne of 3-aminophenol |
| [Phenolic resins brief #1143](1143-phenolic-resins.md) | Consumer: resorcinol novolac variant |
| Registry | Has no slug for resorcinol or DIPB |

**How this differs from #1036.** Both briefs oxidise a diisopropylbenzene and cleave the dihydroperoxide.

- **Feed and product:** #1036 takes the *para* isomer to hydroquinone; this brief takes the *meta* isomer to resorcinol.
- **Hydroperoxide recovery:** #1036 crystallises it. Here it is extracted with alkali.
- **HHP:** in #1036, peroxide is added in the cleavage step itself. The *meta* mixture gives a poor resorcinol yield
  without a prior conversion of HHP [9, 5:50–57].
- **Not transferable:** the oxidation without alkali did not improve the *para* isomer, and its recycle stopped reacting
  [3, 13:31–36].

A shared alkylation and isomerisation step could feed both and would close the loop of returned DIPB.

## Data needed before a folder is started

1. **A plant or pilot record** of oxidation in the industrial mode, with DHP and HHP reported separately. This decides
   whether the reference configuration should change.
2. **Purification:** yield, pressure and residue of the vacuum distillation, and proof that the product
   meets the specification in [13].
3. **Acetone recovered** in practice, and its purity.
4. **Solvent circulation and make-up,** then steam, power and cooling.
5. **DIPB step:** isomer distribution, separation of *m*-DIPB, losses.
6. **Formation enthalpies** of DHP and HHP, to size the cooling of steps 1 and 6.
7. **Decomposition data** for DHP and HHP in the solvents used, with the full mass composition of each hydroperoxide stream.
8. **Second case:** yield, acid excess and salt purity for *m*-phenylenediamine hydrolysis. It has the larger producer and
   its feed is already in the library.
9. **Status of Chiba and Oita** after 2018, and Mitsui's position.
10. **US counterpart text.** [3] and [9] claim priority from US applications. The US patents should be checked against the
    numbers used here.

**Priority: keep P3.** The case gets stronger if #847 or a tyre cord adhesive is modelled.

## Source register

Read on 2026-12-30. Facts only, in our own words; no text, table or figure is copied.

| # | Source | Used for | Reuse |
| ---: | --- | --- | --- |
| 1 | European Rubber Journal, [Sumitomo Chemical expands production for resorcinol](https://www.european-rubber-journal.com/2017/11/29/sumitomo-chemical-expands-production-resorcinol), 29 November 2017 | Capacities, demand, tyre share | No open licence; facts only |
| 2 | M. McCoy, [Resorcinol plant to close](https://cen.acs.org/articles/95/i14/Resorcinol-plant-close.html), Chemical & Engineering News 95 (14), 3 April 2017 | Routes per producer, Petrolia closure | No open licence; facts only. Its market shares come from a commercial report and are not repeated |
| 3 | C.-Y. Wu (Koppers), [EP 0 322 245 A2](https://data.epo.org/publication-server/rest/v1.2/patents/EP0322245NWA2/document.pdf), *Process for preparation of resorcinol*, 28 June 1989, priority US 136317 | Yields, conditions, by-products | EPO publication, no open licence established; facts only |
| 4 | Scientific Committee on Consumer Safety, [Opinion on resorcinol, SCCS/1270/09](https://ec.europa.eu/health/scientific_committees/consumer_safety/docs/sccs_o_015.pdf), 23 March 2010 | Batch analyses for comparison | European Commission reuse policy, Decision 2011/833/EU |
| 5 | US EPA, [2024 Chemical Data Reporting public database](https://www.epa.gov/chemical-data-reporting/access-cdr-data), CSV files, rows for CAS 108-46-3 | US volume, importers | US Government work |
| 6 | WHO, [CICAD 71, Resorcinol](https://www.inchem.org/documents/cicads/cicads/cicad71.htm), 2006 | End of the Hoechst plant | All rights reserved; qualitative only |
| 7 | Amino-Chem, [Economies of scale](https://www.amino-chem.com/sustainability/economies-of-scale/) | Route statement, product list | No open licence; facts only |
| 8 | US EPA, [Statement of Basis, INDSPEC Chemical Corporation, Petrolia](https://www.epa.gov/sites/default/files/2017-08/documents/indspec_chemicalcorp_sb.pdf), August 2017 | Plant history | US Government work |
| 9 | Koppers, [EP 0 322 246 A1](https://data.epo.org/publication-server/rest/v1.2/patents/EP0322246NWA1/document.pdf), *Oxidation and subsequent decomposition of dihydroperoxide*, 28 June 1989, priority US 136315 | Side reactions, purification, comparison with *para* | As [3] |
| 10 | C. Bell and contributors, [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2, functions `Hfs` and `Hfl` | Formation enthalpies | MIT |
| 11 | [49 CFR 173.225](https://www.ecfr.gov/current/title-49/section-173.225), organic peroxide table, diisopropylbenzene dihydroperoxide, and note 17 | Transport limit | US Government work |
| 12 | [40 CFR 261.33](https://www.ecfr.gov/current/title-40/section-261.33), U201 | Waste code | US Government work |
| 13 | Amino-Chem, [Resorcinol](https://www.amino-chem.com/products-and-services/resorcinol/), product page, undated | Grades, purity, impurities, form, packing | No open licence; facts only |
| 14 | Atul Ltd, [Resorcinol, technical data sheet](https://www.atul.co.in/wp-content/uploads/BI_Resorcinol.pdf), November 2016 | Moisture, purity and form for comparison | No open licence; facts only |

**Not reached on 2026-12-30, so not used:**

- Google Patents (503) and the USPTO full-text server (429). US patents on all three routes were therefore not read.
- The ECHA document server (403) and the 2021 SCCS opinion (429).
- The application of China's resorcinol producer to its trade ministry (connection reset), a likely source of capacities.

Pointers only, titles from #1230: Ullmann's Encyclopedia, *Resorcinol* and *Acetone*. No value was taken from them.
