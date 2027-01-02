---
stage: design-brief/v1
issue: 1042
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
    document: 1042-indigo-dyes.md
    issue: 1042
    author: claude
  sha256: c0ba13a2cfbb7176cc07480d75d9e0c6d1db1e45077b819447f5776991453a81
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Product sets 1,000 kg of contained indigo in 1,042 kg of powder. Plants proposes 20,000
          t/a for the first flowsheet (ASSUMED).
      feeds:
        state: present
        evidence: Boundary and the reference balance give 710 kg aniline, 229 kg formaldehyde, 206 kg
          hydrogen cyanide and 351 kg sodium per tonne.
      product_grade_state:
        state: present
        evidence: Product is dry C.I. Vat Blue 1 powder with 94 to 98% dye, 96% assumed for the powder
          mass.
      route:
        state: present
        evidence: Routes selects phenylglycine from aniline, formaldehyde and cyanide with a sodium amide
          melt.
      boundary:
        state: present
        evidence: Boundary includes nitrile, hydrolysis, amide, melt, oxidation, drying and caustic recovery.
          Feed production, leucoindigo and dyeing are outside.
      assumptions:
        state: present
        evidence: The reference takes full yield in every step because the batch melt yield is OPEN. The
          salt mix and the 20,000 t/a are ASSUMED.
      comparison:
        state: present
        evidence: How the result moves compares 351 kg sodium at theoretical demand with 449 kg from a
          continuous process patent and 531 kg from a 1930 recipe.
      target:
        state: present
        evidence: Next deliverable is a block flow diagram with a stream register and a caustic loop parameter
          study at 10 to 17% strength.
    consistency:
      confirmed: true
      evidence: Recomputed the theoretical balance (1,953.5 kg), the whole-plant equation by element,
        the separate case (85.5% melt yield, 449 kg sodium, 2,471.8 kg), powder mass, 41.7 GJ caustic
        evaporation and 277 kg potassium hydroxide. All agree. The sodium amide brief confirms 78.2 kJ/mol.
        The full-yield basis is kept apart from the patent-yield case.
    sources:
      confirmed: false
      evidence: 'Source 1 confirmed for 94-98% powder, the paste strengths, 98% denim use and both producers''
        feed lists; source 7 for the route history, 1913 tonnages, about 7,000 t/a and the 380/220/80-90
        C steps; sources 2, 3, 4, 5, 9, 13, 14, 16 and 25 for aniline content, the liquid grades, hydrogenation
        conditions, the iron-route problems, 20,000 t/a and the missing inventory; sources 26-28 for every
        transport, exposure and threshold value. Unreachable: sources 6, 10, 11, 17, 18, 20, 21, 22 and
        24 (host rate limit), 19 (robots rule), 8 (file would not open) and 12 (no content), which carry
        the melt and nitrile data, both yields, the sodium charges, caustic recovery and the Buffalo plant
        description.'
    open:
    - Neither the nitrile and hydrolysis patent nor the continuous-melt patent could be read, so the 94.4%
      salt yield, the 85.5% melt yield and the 2.19 mol sodium charge that carry the whole separate calculation,
      and the 1930 sodium recipe, are unverified; readable copies, or another source for a melt yield,
      are needed.
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Yield, batch time and pressure of the classic melt stay open parameters until the plant balance.
    - Liquor strength, evaporation stages and measured utilities.
    - Sodium metal dataset, by-product rule for the carbonate and the cyanide and sodium hazard review.
---
# Indigo dyes: synthetic indigo powder by the sodium amide melt

[Issue #1042](https://github.com/ChemE-as-Code/process-library/issues/1042) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · priority P2

**Proposed brief, unreviewed.** Discovery only: no process ID is reserved and calculation maturity is not assessed.

**Recommendation: model synthetic indigo sold as a dry powder with 94–98% dye, made from aniline, formaldehyde and
hydrogen cyanide through phenylglycine and a sodium amide melt.** This is the Heumann–Pfleger route.

- **The reference balance is the theoretical demand.** We found no yield for the classic batch melt, so it is **OPEN**, and a
  real plant needs more feed than stated here.
- **Sodium metal is the key feed.** One tonne of indigo needs about **350 kg of sodium in theory**, and none of it ends up in
  the dye. It leaves as about 0.8 t of sodium carbonate, or as surplus caustic (*calculated*).
- **The plant makes more ammonia than it uses,** about 130 kg per tonne of indigo in theory (*calculated*). It should not need
  fresh ammonia if recovery works.
- **A different, continuous process gives a feel for real losses.** With its patent yield, the figures become about 450 kg of
  sodium, 1.0 t of sodium carbonate and 150 kg of ammonia (*calculated*). This is a
  [separate calculation](#separate-calculation-continuous-process-without-added-alkali), not our reference.
- **Drying the caustic for reuse is probably the largest heat demand:** roughly 40 GJ per tonne in a single evaporation stage
  (*calculated* from old patent ratios, not from a yield).
- **Main gaps:** a yield for the classic batch melt, measured utilities, and a sodium metal process in the library.

Numbers in brackets refer to the [source register](#source-register). **ASSUMED** marks our own choices, *calculated* our
own arithmetic, and **OPEN** what we could not source. Tonnes are metric.

## Product

| Item | Reference case | Basis |
| --- | --- | --- |
| Product | Synthetic indigo, C.I. Vat Blue 1, C₁₆H₁₀N₂O₂, dry powder | Form in which Chinese indigo was shipped to the United States [1, pp. I-6, V-1] |
| Dye content | 94–98% by mass. **96% ASSUMED** for the powder mass | Trade range [1, pp. II-1, V-2] |
| Aniline and N-methylaniline | Up to 0.6% and 0.4% by mass in commercial indigo | [2, abstract]. A sales limit is **OPEN** |
| Main use | Denim, about 98% of US indigo use | [1, p. II-1] |
| **Functional unit** | **1,000 kg of contained indigo, in 1,042 kg of powder at the plant gate** | *Calculated*: 1,000 / 0.96 |

**Always state the basis.** Indigo is also sold as 18–22% and 40–44% paste [1, p. V-2] and as leucoindigo solution.

**Why powder:** it is the simplest finished form with a sourced strength, and every other form can be made from it.

### Liquid grades, kept separate

| Grade | What is known | Relation to this brief |
| --- | --- | --- |
| **Archroma Denisol Pure Indigo 30**, the evidence cited in the issue | Aniline-free liquid (below detection limits), made at full scale in Pakistan since 2019 [3]. The page does not give the synthesis route or say what "30" means | **A different grade.** It proves a commercial product, not our route or boundary |
| **DyStar Indigo Vat 40% Solution** | 40% indigo, 9% alkali as NaOH, reduced with hydrogen at the producer [4, p. 2] | Variant: a hydrogenation block after this process |

- **Hydrogenation variant:** 20–30% indigo in water with 4–10% mixed hydroxides, Raney nickel, 2–6 bar hydrogen and 60–90 °C
  [5, 2:53–59]. It needs 1 mol of hydrogen per mole of indigo, or 7.7 kg per tonne (*calculated*).
- **Aniline removal:** an Archroma patent adds water to leucoindigo solution and distils it off. One run went from 2,350 to
  16 ppm of aniline [6, 18:33–43]. The patent does not say that the Pakistan plant runs this way.

## Routes

| Route | Demonstrated scale | Decision |
| --- | --- | --- |
| **Phenylglycine salt and sodium amide in molten alkali**, with phenylglycine from aniline, formaldehyde and cyanide | BASF's only route from 1926 to at least 1997, when its capacity was about 7,000 t/a [7, p. 127]. Also Buffalo Color, United States, until about 2003 [1, pp. I-6, I-7] [8, PDF pp. 21–22] | **Reference** |
| Same melt, starting from bought phenylglycinonitrile | Reported by a Chinese producer in the 2005–06 trade case, with sodium metal and potassium hydroxide [1, p. IV-5] | Same process with a smaller boundary |
| Same melt, phenylglycine from chloroacetic acid and an iron salt | The Chinese route in the 2000 trade case [1, pp. I-6, I-7] | Not selected. A patent names the iron sludge and waste water as problems [9, background] |
| Same reaction without added alkali, continuous | Patent examples with about 9 t of salt, from a Chinese producer [10, Examples 1–4]. Plant use **OPEN** | Not selected. Its yield is used only in a separate calculation |
| **2-Anilinoethanol** (N-(2-hydroxyethyl)aniline), fused with alkali and lime at 280 °C | BASF "ethylene indigo", 1909–1924 with interruptions [7, p. 126]. Tonnage of this route **OPEN** | Not selected. No current plant found |
| Phenylglycine-o-carboxylic acid (from anthranilic acid) | Industrial at BASF, abandoned in 1925 [7, p. 126]. A 1979 patent claims 90–93% yield without sodium amide [11, description] | Not selected. No current plant found |
| *Biosynthetic:* engineered *E. coli* fed with tryptophan | 3,000 L fermenter, 911 mg of indigo per litre [12, abstract] | Separate process, much smaller scale |
| *Plant-based:* IndiGold, 20% pre-reduced liquid | First batches announced for Salvatierra, Mexico [13] | Separate process |

In 1913 BASF made 4,900 t of indigo with three routes together, and Hoechst 4,500 t with sodium amide [7, p. 126].

**Why the reference route:** it has the longest and largest documented use, it is the route named by both US and Chinese
producers, and patents give data for each step.

### Plants

| Plant | Evidence | Limit of the evidence |
| --- | --- | --- |
| Inner Mongolia, Wuxin | Capacity of 20,000 t/a [14] | Producer's own claim. Route not stated |
| Inner Mongolia Brother Chemical | 20,000 t/a of vat indigo, with 1,000 t/a of liquid ammonia and 15,000 t/a of sodium carbonate as by-products [15] | Read only as a search engine extract. Design figures |
| Buffalo, United States | Process description for each building, more than 330 operating days a year [8, PDF pp. 21–26] | 1986, closed. Capacity **OPEN** |
| Ludwigshafen, Germany | About 7,000 t/a in 1997 [7, p. 127]. DyStar announced closure by the end of 2024 [16] | Actual closure not checked |

**Plant size:** 20,000 t/a is proposed for the first flowsheet (**ASSUMED** from the first two rows).

## Boundary and process chain

| | Content |
| --- | --- |
| **In** | Aniline, formaldehyde solution, hydrogen cyanide, sodium metal, air, carbon dioxide, make-up potassium hydroxide, water, heat, electricity, nitrogen |
| **Inside** | Nitrile synthesis, hydrolysis, salt drying, sodium amide reactor, melt, quench and oxidation, filtration, washing, powder drying, caustic recovery, ammonia and aniline recovery |
| **Out** | Indigo powder, surplus ammonia, hydrogen-rich vent gas, sodium carbonate, organic residue, waste water |
| **Outside** | Production of the feeds, hydrogenation to leucoindigo, dyeing |

Sodium amide is made inside because its ammonia comes back from the melt.

M is sodium or potassium.

| Step | Reaction | Known conditions |
| --- | --- | --- |
| 1. Nitrile | C₆H₅NH₂ + CH₂O + HCN → C₆H₅NHCH₂CN + H₂O | 65–70 °C, two stages of 60 min, toluene as solvent, at most 0.1% free HCN [17, Example 1] |
| 2. Hydrolysis | C₆H₅NHCH₂CN + MOH + H₂O → C₆H₅NHCH₂COOM + NH₃ | 55–80 °C over about 3.5 h. Toluene and excess aniline distil off, then the salt is dried [17, Example 1] |
| 3. Sodium amide | 2 Na + 2 NH₃ → 2 NaNH₂ + H₂ | 350–400 °C preferred [18, description]. 380 °C at BASF [7, p. 127] |
| 4. Melt | C₈H₈NO₂M + 2 NaNH₂ → C₈H₆NONa + NaOM + 2 NH₃ | About 220 °C [7, p. 127], under ammonia pressure [19]. Batch time **OPEN** |
| 5. Quench and oxidation | NaOM + H₂O → NaOH + MOH, then 2 C₈H₆NONa + O₂ → C₁₆H₁₀N₂O₂ + 2 NaOH | 80–90 °C, air [7, p. 127] |
| 6. Caustic recovery | 2 NaOH + CO₂ → Na₂CO₃ + H₂O | Carbon dioxide, evaporation to about 50 °Bé, cooling to 50 °C, carbonate filtered off, then evaporation and dehydration [20, p. 1, lines 28–41] |

**Whole plant,** with 2 mol of sodium per mole of salt and full yield (the basis of the reference balance):
2 C₆H₇N + 2 CH₂O + 2 HCN + 4 Na + O₂ + 2 CO₂ → C₁₆H₁₀N₂O₂ + 2 NH₃ + 2 H₂ + 2 Na₂CO₃.

### Three loops that decide the design

- **Alkali.** The melt runs in mixed sodium and potassium hydroxide, which is recovered and used again [20, p. 1, lines 7–18].
  Sodium builds up because of the amide, and the melt then no longer stays liquid at reaction
  temperature [11, description]. Plants remove sodium
  as carbonate [20, p. 1, lines 19–41], or purge caustic and top up potassium hydroxide [21, background].
- **Ammonia.** Steps 2 and 4 release it and step 3 uses it. Buffalo absorbed the ammonia from hydrolysis and returned it to
  sodium amide production [8, PDF p. 22].
- **Aniline.** Excess aniline distils off after hydrolysis and can go back [17, Example 1] [8, PDF p. 22]. The melt also forms
  aniline and N-methylaniline [22, p. 1, right column, lines 38–42].

## Balance per tonne of contained indigo

**Two bases, never mixed:**

- **Reference: theoretical demand** of the selected batch melt. Its yield is **OPEN**, so every step has full yield.
- **Separate calculation:** patent yields, with the melt yield of a *different*, continuous process.

Molar masses in g/mol [23]: aniline 93.126, CH₂O 30.026, HCN 27.025, Na 22.990, O₂ 31.999, CO₂ 44.010, H₂O 18.015,
indigo 262.263, NH₃ 17.031, H₂ 2.016, Na₂CO₃ 105.988, nitrile 132.163, phenylglycine 151.163, sodium salt 173.144,
potassium salt 189.253.

The salt is taken as sodium and potassium salt 1:1 by moles, 181.199 g/mol (**ASSUMED**; the alkali charge in
[17, Example 1] has this ratio). This changes only the mass of salt inside the plant, not the feeds or products.

### Reference balance: theoretical demand

**Basis:** the whole-plant equation above, 100% yield in every step, 2 mol of sodium per mole of salt [7, p. 127], all
sodium removed as carbonate, and no losses.

- **Indigo:** 1,000 / 262.263 = 3.813 kmol, from 2 × 3.813 = 7.626 kmol of indoxyl.
- **Salt:** 7.626 kmol = 1,382 kg, made and used inside the plant.
- **Aniline, formaldehyde, HCN:** 7.626 kmol each.
- **Sodium:** 2 × 7.626 = 15.252 kmol. It forms 595 kg of sodium amide.
- **Ammonia:** 7.626 kmol from hydrolysis leaves as surplus. The 15.252 kmol (260 kg) used for the amide is all released again
  in the melt.
- **Hydrogen, carbonate, CO₂:** 15.252 / 2 = 7.626 kmol each.
- **Oxygen:** 3.813 kmol.
- **Water:** 7.626 (step 2) + 15.252 (sodium to NaOH) − 7.626 (step 1) − 7.626 (oxidation) − 7.626 (step 6) = 0.

| In | kmol | kg | Out | kmol | kg |
| --- | ---: | ---: | --- | ---: | ---: |
| Aniline | 7.626 | 710.2 | **Indigo** | 3.813 | **1,000.0** |
| Formaldehyde, 100% | 7.626 | 229.0 | Ammonia, surplus | 7.626 | 129.9 |
| Hydrogen cyanide | 7.626 | 206.1 | Hydrogen | 7.626 | 15.4 |
| Sodium | 15.252 | 350.6 | Sodium carbonate | 7.626 | 808.3 |
| Oxygen from air | 3.813 | 122.0 | Organic residue | 0 | 0 |
| Carbon dioxide | 7.626 | 335.6 | | | |
| Water, net reacted | 0 | 0 | | | |
| **Total** | | **1,953.5** | **Total** | | **1,953.6** |

- **Residual: 0.0 kg before rounding.** The totals differ by 0.1 kg because each row is rounded.
- **Elements, kmol in and out:** C 68.63, H 76.26, N 15.25, O 30.50, Na 15.25.
- **Left out:** formalin water, wash water, nitrogen in the air, the circulating caustic and the 42 kg of other matter in the powder.
- **Formalin:** the 30% solution of [17, Example 1] would be 763 kg and bring 534 kg of water.
- **Not a plant forecast:** a real plant also makes organic residue and needs more of each feed. The amounts are **OPEN**.

### Separate calculation: continuous process without added alkali

**This is not the reference melt.** It shows how far one set of patent yields moves the result. Patent [10] says that the
classic batch melt converts less than its own continuous process [10, description], but gives no number.

| Input | Value | Source |
| --- | ---: | --- |
| Yield of salt on aniline | 94.4% | *Calculated* from [17, Example 1]: 712 parts of salt at 96% purity from 372 parts of aniline |
| Yield of indigo on salt | 85.5% | *Calculated* from [10, Example 1]: 5,570 kg of indigo from 9,000 kg of mixed salt. The patent says 86% |
| Sodium per mole of salt | 2.19 mol | *Calculated* from [10, Example 1]: 2,500 kg of sodium |
| Formaldehyde and HCN per mole of aniline | 1.00 mol each | [17, Example 1]: 120 and 108 parts |
| Salt and indigo purity in [10] | 100% | **ASSUMED**. Not stated |
| Handling losses | None | **ASSUMED** |

Patent [17] also states 695 parts of pure salt and 96% yield, which does not match its own 712 parts at 96% purity (684 parts).
We use the lower figure.

- **Yield check, step 1–2:** 372 / 93.126 = 3.995 kmol of aniline. Full yield is 3.995 × 181.199 = 723.8 parts. 683.5 / 723.8 = 94.4%.
- **Yield check, melt:** 9,000 / 181.199 = 49.67 kmol of salt. Full yield is 49.67 / 2 × 262.263 = 6,513 kg. 5,570 / 6,513 = 85.5%.
- **Salt:** 7.626 / 0.855 = 8.919 kmol = 1,616 kg.
- **Aniline, formaldehyde, HCN:** 8.919 / 0.9443 = 9.445 kmol each.
- **Sodium:** 2.19 × 8.919 = 19.533 kmol. **Hydrogen, carbonate, CO₂:** half of it, 9.767 kmol each.
- **Ammonia:** 8.919 kmol from hydrolysis.
- **Residue:** 9.445 − 8.919 = 0.526 kmol, counted as nitrile, and 8.919 − 7.626 = 1.293 kmol, counted as phenylglycine.
  Both forms are **ASSUMED**. Real residue holds aniline, N-methylaniline and decomposition products.
- **Water:** 8.919 (step 2) + 19.533 (sodium to NaOH) + 1.293 (salt to acid) − 9.445 (step 1) − 7.626 (oxidation) − 9.767
  (step 6) = 2.907 kmol.

| In | kmol | kg | Out | kmol | kg |
| --- | ---: | ---: | --- | ---: | ---: |
| Aniline | 9.445 | 879.6 | **Indigo** | 3.813 | **1,000.0** |
| Formaldehyde, 100% | 9.445 | 283.6 | Ammonia, surplus | 8.919 | 151.9 |
| Hydrogen cyanide | 9.445 | 255.3 | Hydrogen | 9.767 | 19.7 |
| Sodium | 19.533 | 449.1 | Sodium carbonate | 9.767 | 1,035.1 |
| Oxygen from air | 3.813 | 122.0 | Residue, as nitrile | 0.526 | 69.5 |
| Carbon dioxide | 9.767 | 429.8 | Residue, as phenylglycine | 1.293 | 195.5 |
| Water, net reacted | 2.907 | 52.4 | | | |
| **Total** | | **2,471.8** | **Total** | | **2,471.7** |

The residual is 0.0 kg before rounding. Elements, kmol in and out: C 85.33, H 100.27, N 18.89, O 39.51, Na 19.53. They close
because the residue is found by difference, so this checks the arithmetic, not a plant.

### How the result moves

All cases *calculated*, in kg per tonne of indigo.

| Case | Aniline | Sodium | Surplus NH₃ | Na₂CO₃ | Residue |
| --- | ---: | ---: | ---: | ---: | ---: |
| ***Selected batch melt, full yield*** | | | | | |
| **Reference: theoretical demand, 2 mol Na** | **710** | **351** | **130** | **808** | **0** |
| 1930 batch recipe, 3.03 mol Na charged | 710 | 531 | 130 | 1,224 | 0 |
| ***Continuous process, 94.4% salt yield*** | | | | | |
| 85.5% melt yield, 2.19 mol Na [10, Example 1] | 880 | 449 | 152 | 1,035 | 265 |
| Shorter reaction, 80.6% melt yield [10, Example 2] | 933 | 476 | 161 | 1,098 | 351 |
| Potassium salt, 87.0%, 2.22 mol Na [10, Example 4] | 864 | 447 | 149 | 1,031 | 241 |

The 1930 recipe charges 5 parts of sodium amide per 8 parts of potassium salt [24, p. 1, last paragraph, to p. 2, lines 1–4].
It gives the sodium charge, not a yield.

### Checks

- **Sodium:** the reference takes 2 mol of amide per mole of salt from the BASF scheme [7, p. 127]. The continuous process charges
  2.19 mol [10, Example 1].
- **By-products of a real project:** the Brother Chemical figures [15] give 0.75 t of sodium carbonate and 0.05 t of ammonia per
  tonne of indigo (*calculated*). Both are below even our theoretical 0.81 t and 0.13 t, and lower yields would
  widen the gap. The direction fits a plant that also sells or loses caustic and ammonia, but the reason is **OPEN**.
- **Potassium top-up instead of carbonate:** a 5,000 t/a plant is said to add about 4.2 t of potassium hydroxide a day
  [21, background]. At 330 days (**ASSUMED**) this is **277 kg per tonne of indigo** (*calculated*). The 15.3 kmol of
  sodium in the reference would then leave as caustic, equal to 610 kg of NaOH (781 kg in the separate calculation).

## Wastes and by-products

| Stream | What is known | Treatment |
| --- | --- | --- |
| **Sodium carbonate** | Contaminated with organic matter and of little value in 1934 [20, p. 1, lines 42–46] | No credit in the base case. Sulfur dioxide gives sodium sulfite instead [20, p. 1, lines 55–81] |
| **Ammonia** | Melt gas can hold 50% or more hydrogen and 1–5% other gases, such as methane and N-methylaniline [18, Example] | Absorption or direct return to the amide reactor. Surplus use **OPEN** |
| **Hydrogen** | 15 kg per tonne from the amide step in theory (20 kg in the separate calculation). Side reactions in the melt add more, amount **OPEN** | Vent, flare or fuel **OPEN** |
| **Residual aniline** | At the 0.6% and 0.4% limits above, the dye carries up to 6 kg of aniline and 4 kg of N-methylaniline per tonne (*calculated*) | Not in the theoretical balance, which has no residue. The split between product, water and gas is **OPEN** |
| **Waste water** | Buffalo site: 61 mg/L of aniline, 21 mg/L of N-methylaniline and 4.1 mg/L of total cyanide on average [8, PDF pp. 27–28] | The site also made alkylanilines, so this is not a figure for indigo alone. Load per tonne **OPEN** |

## Energy and utilities

No measured plant figure was found. A study that searched for an inventory of indigo production also found none [25, section 4.2].

| Item, per tonne of indigo | Reference, theoretical | Continuous process, separate | Basis |
| --- | ---: | ---: | --- |
| Evaporating the caustic liquor once | **about 42 GJ** | Not applicable: no added alkali | *Calculated* below. An illustration, not a plant value |
| Drying the phenylglycine salt | 3.0 GJ | 3.5 GJ | *Calculated*: 650 parts of water per 683.5 parts of pure salt [17, Example 1] × 1,382 kg (1,616 kg) = 1,314 kg (1,537 kg) of water |
| Heat released making sodium amide | 1.2 GJ | 1.5 GJ | *Calculated*: 15.252 kmol (19.533 kmol) × 78.2 kJ/mol at 25 °C, from the [sodium amide brief](1697-sodium-amide.md) |
| Electricity for sodium, outside the boundary | 3.5 MWh | 4.5 MWh | *Calculated*: 351 kg (449 kg) × 10 kWh/kg, from the [hydrides brief](1032-hydrides.md) |
| Other reaction heats, melt heating, powder drying | **OPEN** | **OPEN** | |
| Electricity on site, cooling water, nitrogen, process and wash water | **OPEN** | **OPEN** | |

Values in brackets in the last column belong to the separate calculation.

**Caustic evaporation:**

1. A melt example holds 1,700 parts of NaOH and 1,250 parts of KOH per 850 parts of indoxyl [22, p. 2, left column, lines 34–36].
2. The reference 7.626 kmol of indoxyl is 1,015 kg, so the melt holds 1,015 × 2,950 / 850 = 3,524 kg of hydroxides. Using this ratio is **ASSUMED**.
3. The indigo filtrate holds about 16% mixed caustic [20, p. 1, lines 64–66]: 22.0 t of liquor with 18.5 t of water.
4. At 2,256.5 kJ/kg, the latent heat of water at 100 °C [23], this takes 41.7 GJ.

At 10% caustic [24, p. 2, lines 5–6] the result is 72 GJ, and at 17% [21, description, step A] it is 39 GJ. The melt
yield does not enter, because the ratio is per part of indoxyl. Boiling-point rise and wash water would add to this. Several evaporation stages would cut it, and one patent reuses heat between two stages
[9, embodiment]. **The caustic concentration is therefore the first number to get from a plant.**

## Library links

A text search of `coverage.yaml`, `processes/`, `lci/open/` and `docs/discovery/` found **no indigo process, dataset or brief**.

Amounts are the theoretical demand per tonne of indigo, with the separate calculation in brackets.

| Stream | Library entry | Relation |
| --- | --- | --- |
| Aniline, 710 kg (880 kg) | `aniline-1` | Supplies the main carbon feed |
| Formaldehyde, 229 kg (284 kg) | `formaldehyde-1`, or `formaldehyde-silver-1` | Supplies the feed as 50% formalin, stronger than the 30% in [17] |
| Hydrogen cyanide, 206 kg (255 kg) | `hydrogen-cyanide-1` | Supplies the reference feed |
| Cyanide salts instead of HCN | `sodium-cyanide-1` and the [potassium cyanide brief](936-potassium-cyanide.md) | Not used here. Buffalo used mixed sodium and potassium cyanide [8, PDF p. 21] |
| Chloroacetic acid | `chloroacetic-acid-1` | Not used here. Feed of the older Chinese route |
| Ethylene oxide | `ethylene-oxide-1` | Not used here. A possible feed for 2-anilinoethanol |
| Potassium hydroxide make-up | `potassium-hydroxide-1` | Needed in the top-up case |
| Ammonia | `ammonia-1` | Start-up only, if recovery works |
| Sodium carbonate | `soda-ash-1` | Possible credit as a sensitivity, only if the quality allows it |
| **Sodium metal, 351 kg (449 kg)** | [#1241](https://github.com/ChemE-as-Code/process-library/issues/1241) | **Gap.** No process and no open dataset of its own |

- **[Sodium amide, #1697](1697-sodium-amide.md):** that brief covers a merchant plant and names the indigo melt as an integrated
  variant. Here the amide is made on site. Do not count its ammonia twice.
- **[Textile dye waste water, #958](958-textile-dye-wastewater.md):** that brief treats waste water from *dyeing* with indigo, not from making it.
- **Downstream:** dyeing belongs to [#1256](https://github.com/ChemE-as-Code/process-library/issues/1256), and dithionite as a
  reducing agent to [#1248](https://github.com/ChemE-as-Code/process-library/issues/1248).

## Hazards

**Not assessed.** This list shows what a review has to cover. It does not show that any design is safe.

| Material | US transport class [26] | US exposure limit, 8 h [27] | US process safety threshold [28] |
| --- | --- | --- | --- |
| Hydrogen cyanide | 6.1 and 3, UN1051, packing group I | 10 ppm, skin | 1,000 lb |
| Sodium | 4.3, UN1428, packing group I | Not listed | Not listed |
| Sodium amide | 4.3, UN1390 (alkali metal amides), packing group II | Not listed | Not listed |
| Aniline | 6.1, UN1547, packing group II | 5 ppm, skin | Not listed |
| Ammonia | Not checked | 50 ppm | 10,000 lb, anhydrous |

Formaldehyde (formalin) also has a 1,000 lb threshold [28].

**To review first:** water reaching sodium, amide or the melt; the quench of a 220 °C melt; hydrogen and ammonia in the melt
gas; air entering the melt; cyanide in acidified waste water; aniline exposure; and indigo dust.

## Open points

1. **Melt:** yield, batch time and pressure of a classic batch melt with added alkali. The yield turns the theoretical demand
   into a plant balance.
2. **Caustic loop:** hydroxide per tonne of indigo, liquor strength, potassium loss, and the choice between carbonate and top-up.
3. **Utilities:** measured steam, fuel, electricity and water. A Chinese environmental report would be the best source.
4. **Ammonia and hydrogen:** real melt gas composition and recovery.
5. **Aniline and N-methylaniline:** amounts in product, water and gas, and a sales limit.
6. **Reference plant:** confirmed route, output and by-products of one plant in operation.
7. **By-product rule:** is the sodium carbonate a product or a waste?
8. **Archroma:** feed, route, meaning of "30" and plant boundary.
9. **2-Anilinoethanol route:** tonnage, yield and any current use.

## Next deliverable

A **block flow diagram with a stream register** for 1,000 kg of contained indigo, with separate balances for sodium, potassium,
ammonia and aniline. It starts from the theoretical demand, with the yields as open parameters. The caustic loop should be a parameter study over liquor strength (10–17%) and number of evaporation stages.

## Priority recommendation

**Keep P2.** Three main feeds are already in the library. Sodium metal (#1241) should come first or in parallel, because no
open data can stand in for it yet. The leucoindigo solution can follow as a variant.

## Source register

Facts and single values are restated in our own words. No table, figure or passage was copied. "Facts only" means that we
found no open licence for the text.

| No. | Source | Used for | Reuse terms |
| ---: | --- | --- | --- |
| 1 | US International Trade Commission, [Synthetic Indigo From China, Inv. No. 731-TA-851 (Review), Publication 3846](https://www.usitc.gov/publications/701_731/pub3846.pdf), 2006. Read as a [web archive copy](https://web.archive.org/web/2015id_/https://www.usitc.gov/publications/701_731/pub3846.pdf), parts I, II, IV and V in part | Product forms and strength, routes and feeds in the US and China | US government work |
| 2 | Cordin, M., Bechtold, T. and Pham, T., [Quantification of aniline and N-methylaniline in indigo](https://doi.org/10.1038/s41598-021-00634-7), Scientific Reports 11, 21135 (2021). Abstract read, rest searched | Aniline content | CC BY 4.0 |
| 3 | Archroma, [Archroma moves forward with full scale production of its new aniline-free Denisol Pure Indigo](https://www.archroma.com/press-releases/archroma-moves-forward-with-full-scale-production-of-its-new-aniline-free-denisol-pure-indigo), 2019 | Liquid grade | Copyright Archroma. Facts only |
| 4 | DyStar, [DyStar Indigo Vat 40% Solution](https://marketplace.chemsec.org/api/file/attachment/1396), leaflet | Liquid grade | Copyright DyStar. Facts only |
| 5 | Gang, M., Krüger, R. and Miederer, P., [US 6,428,581 B1](https://patents.google.com/patent/US6428581B1/en), DyStar, 6 August 2002 | Hydrogenation conditions | Public patent. Facts only |
| 6 | [US 11,299,633 B2](https://patents.google.com/patent/US11299633B2/en), Archroma, 2022. Column 18 and the summary read | Aniline removal | As [5] |
| 7 | Schmidt, H., [Indigo – 100 years of industrial synthesis](http://asso-acit.fr/wp-content/uploads/2018/12/BASF-100-ans-de-synth%C3%A8se-industrielle-INDIGO.pdf), Chemie in unserer Zeit 31 (1997) 121–128, English version. Pages 126–128 read | Route history, scale, step temperatures | Copyright VCH. Facts only |
| 8 | Buffalo Color Corporation, [Part 373 permit application](https://extapps.dec.ny.gov/data/DecDocs/915012/Application.HW.915012.1986-05-09.PART-373_PERMIT.pdf), New York State Department of Environmental Conservation, May 1986. PDF pp. 20–28 read | Plant steps, recovery, waste water | Public record. No open licence stated. Facts only |
| 9 | [CN 1191307 C](https://patents.google.com/patent/CN1191307C/en), 2005, machine translation | Problems of the iron route, two-stage evaporation | As [5] |
| 10 | [CN 101591286 B](https://patents.google.com/patent/CN101591286B/en), Jiangsu Taifeng Chemical, 13 April 2011, Chinese text and machine translation | Yield and sodium use, separate calculation only | As [5] |
| 11 | [DE 2729073 A1](https://patents.google.com/patent/DE2729073A1/en), BASF, 11 January 1979, German | Anthranilic route without amide | As [5] |
| 12 | Han, G. H. et al., [Bio-indigo production in two different fermentation systems using recombinant *Escherichia coli* cells](https://doi.org/10.1016/j.procbio.2010.10.015), Process Biochemistry (2010). Abstract read | Scale of the biosynthetic route | Copyright Elsevier. Facts only |
| 13 | Archroma, [Archroma and Stony Creek Colors partnership](https://www.archroma.com/press-releases/archroma-and-stony-creek-colors-to-enter-strategic-partnership-to-produce-indigold-high-performance-plant-based-pre-reduced-indigo-at-scale), 2022, read in part | Plant-based grade | As [3] |
| 14 | Wuxin Group, [Technical Guide for Industrial Indigo Production in India](https://www.wuxin-group.com/knowledge/technical-guide-for-industrial-indigo-production-in-india.html), read in part | Plant capacity | Copyright Wuxin. Facts only |
| 15 | Inner Mongolia Brother Chemical, [soil and water conservation monitoring report for the 20,000 t/a vat indigo project](https://oss.yanshougs.com/upload/20210430/2bd8f190852a97984eee4ef4a016bd75.pdf), Chinese. **Read only as a search engine extract; the file did not load** | Plant capacity, by-products | No open licence found. Facts only |
| 16 | T.EVO, [DyStar to close down German indigo plant](https://www.tevonews.com/dyes-finishing-news/3431-dystar-to-close-down-german-indigo-plant), 24 April 2023. First paragraphs read | Closure plan | Copyright T.EVO. Single fact |
| 17 | Distler, H. and Steingruber, E., [EP 0036161 B1](https://patents.google.com/patent/EP0036161B1/en), BASF, 10 August 1983, German | Nitrile and hydrolysis data. Yield in the separate calculation only | As [5] |
| 18 | Tolksdorf, E., [DE 2638223 A1](https://patents.google.com/patent/DE2638223A1/en), BASF, 9 March 1978, German | Sodium amide, melt gas | As [5] |
| 19 | [21 CFR 74.102](https://www.ecfr.gov/current/title-21/section-74.102), paragraph (a)(1), FD&C Blue No. 2 | Melt under ammonia pressure | US government work |
| 20 | Aydelotte, C. J., Caverly, W. R. and Wright, W. H., [US 1,982,241](https://patents.google.com/patent/US1982241A/en), Du Pont, 27 November 1934 | Caustic recovery | As [5] |
| 21 | [CN 102127307 A](https://patents.google.com/patent/CN102127307A/en), 20 July 2011, Chinese text and machine translation | Potassium top-up, liquor strength | As [5] |
| 22 | Davidson, A. and Lumsden, C. H., [US 2,130,878](https://patents.google.com/patent/US2130878A/en), Imperial Chemical Industries, 20 September 1938 | Melt composition, aniline by-products | As [5] |
| 23 | Bell, C. and contributors, [`chemicals` 1.5.2](https://github.com/CalebBell/chemicals): `elements.periodic_table` for atomic masses, `iapws` (IAPWS-95) for the latent heat at 373.124 K | Molar masses, latent heat | MIT |
| 24 | Wait, J. F., [US 1,786,800](https://patents.google.com/patent/US1786800A/en), National Aniline & Chemical, 30 December 1930 | Older melt recipe, dilution | As [5] |
| 25 | Peters, G., Sandin, G., Spak, B. and Roos, S., [LCA on fast and slow garment prototypes](https://research.chalmers.se/publication/506725/file/506725_Fulltext.pdf), Mistra Future Fashion, ISBN 978-91-88907-08-0. Section 4.2 read | Missing inventory data | No open licence found. Single fact |
| 26 | [49 CFR 172.101](https://www.govinfo.gov/content/pkg/CFR-2023-title49-vol2/xml/CFR-2023-title49-vol2-sec172-101.xml), Hazardous Materials Table, 2023 edition | Transport classes | US government work |
| 27 | [29 CFR 1910.1000](https://www.govinfo.gov/content/pkg/CFR-2023-title29-vol6/xml/CFR-2023-title29-vol6-sec1910-1000.xml), Table Z-1, 2023 edition | Exposure limits | US government work |
| 28 | [29 CFR 1910.119](https://www.govinfo.gov/content/pkg/CFR-2023-title29-vol5/xml/CFR-2023-title29-vol5-sec1910-119.xml), Appendix A, 2023 edition | Process safety thresholds | US government work |

**Not read:** the Ullmann article "Indigo and Indigo Colorants" named in the issue, and BIOS Final Report 986, which [17] cites
for the wartime German process. No value was taken from either. The issue thread's summary of the Ullmann article was used
only as a pointer to topics.
