---
stage: design-brief/v1
issue: 1024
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
  target: absent
acceptance:
  brief:
    document: 1024-guanidine-derivatives.md
    issue: 1024
    author: claude
  sha256: 9f5ee30b197a0b432145b22a8eee8644cd4ec5241604a1db0a857cf6a994341b
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Proposed basis takes 1 t of bagged product and 2,500 t/a over 7,200 h/a, or 347 kg/h.
      feeds:
        state: present
        evidence: Proposed basis specifies dicyandiamide and ammonium chloride, both 99.5%. The reference
          case uses 546.3 and 696.6 kg per tonne, plus acid, caustic and water.
      product_grade_state:
        state: present
        evidence: Proposed basis sets dry technical guanidine hydrochloride at 98.0 wt% with 0.5 wt% water,
          in bags.
      route:
        state: present
        evidence: Routes selects the atmospheric melt of dicyandiamide with ammonium chloride at 170 to
          200 °C, followed by dissolving, filtration and crystallisation.
      boundary:
        state: present
        evidence: Proposed basis runs from feed mixing to bagging and includes the liquor loop and scrubbers,
          ending at scrubbed air and spent liquor. Feed making, purge treatment and high-purity grades
          are out.
      assumptions:
        state: present
        evidence: Reference case table assumes the 94.1% liquid ammonia yield holds in the melt, by-product
          solids are melamine and salts in the liquor are limited to 10 wt%.
      comparison:
        state: present
        evidence: 'Mass balance sets the reference case against the 2,500 t/a plant report: 546 against
          442 kg dicyandiamide and 697 against 564 kg ammonium chloride per tonne.'
      target:
        state: absent
        evidence: The missing-data section groups nine gaps under Tier 1 and Tier 2, without saying which
          output comes next. The process sketch is already in the brief.
    consistency:
      confirmed: true
      evidence: Recomputed the 2.004 molar feed ratio, 986 kg design output, 94.1% melt and 79.3% overall
        yields, purge and cake, recycle cases and nitrogen split. Totals agree at 1,413 kg within rounding.
        The sensitivity rows were not rerun.
    sources:
      confirmed: false
      evidence: 'Confirmed in the text: [1] only the public notice, which gives the planned 2,500 t/a
        line; [2] the 764 parts charged, 98% recovery at 96% purity and the 91% case; [3] the grades above
        98.0, 99.5 and 99.7%; [4] 30,000 t/a guanidine nitrate; [6] commercial use of the melt route,
        the carbonate limit and 200 g solubility at 20 °C; [8] 1,196 g/h and 98%; [9] 65 kg/h of carbonate;
        [11] the 92 parts of hydrochloride and the rise to about 220 °C. Not read: the impact report attached
        to [1]; [5] and [13] (site excludes automated reading); [7] the page holds no record for this
        substance; [10] and [14] returned nothing usable. [12] and [15] were not checked for values. No
        mismatch found.'
    open:
    - 'The impact report attached to [1] was not readable, only its public notice. It carries the annual
      feeds (1,105.8 t dicyandiamide, 1,410 t ammonium chloride), the 170-200 °C melt, the 98.6% conversion,
      the steam, the solubility and the scrubber loads, so the design case is unverified beyond its 2,500
      t/a. Needed: the report itself.'
    - 'Other unread sources: [5] transport entries and [13] workplace limits (robots rule), [7] US volumes
      for 2022 and 2023 (page without the data rows), [10] the Ningxia project with 3,000 t/a of guanidine
      salts (empty response), [14] hazard classes (empty response and browser check). The latent heat
      [12] and atomic masses [15] are unchecked. Needed: readable copies and the data rows.'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Measured melt yield and insolubles, and plant practice for the mother liquor purge (291 kg/t here).
    - The design report's batch table supports about 1,330 t/a against the stated 2,500; settle batch
      count at kettle sizing.
    - Heat of reaction, kettle electricity and treatability of guanidine nitrogen.
---
# Guanidine and derivatives: technical guanidine hydrochloride from dicyandiamide

[Issue #1024](https://github.com/ChemE-as-Code/process-library/issues/1024) · P3 ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174)

**Unreviewed brief.** It reserves no process ID and claims no maturity.

**Recommendation: model technical guanidine hydrochloride (at least 98%) made by melting dicyandiamide with ammonium
chloride, followed by dissolving, filtration and crystallisation.**

- **The feeds are simple.** One tonne takes 442 kg of dicyandiamide and 564 kg of ammonium chloride in a 2,500 t/a
  design [1].
- **That design has almost no losses.** It gives no separate amount for the filter cake and mentions no purge. We therefore use a
  second case with a measured yield from a patent [2]. It needs 546 kg and 697 kg.
- **Excess ammonium chloride is the key variable.** The design adds it only to the melt, but the mother liquor returns
  after the melt. Whatever does not react must leave in the product or a purge, and a purge takes product with it.
- **The main gaps** are a measured plant yield, the purge, the electricity of the melt kettles and the heat of reaction.

Numbers in brackets refer to the [sources](#sources). **ASSUMED** marks our own choices, *calculated* our arithmetic, and
**OPEN** what we could not source. Tonnes are metric. Patents are cited as column:line where columns are numbered.

## Which product

"Guanidine and derivatives" is a family, so one product has to be chosen.

| Candidate | Evidence | Decision |
| --- | --- | --- |
| **Guanidine hydrochloride, technical** | Sold at above 98.0% in 25 kg bags, as an intermediate for agrochemicals and pharmaceuticals and for biocides, wood and textile treatment and electroplating [3, pp. 2–3] | **Selected.** One reaction, no oxidiser, and a documented plant design |
| Guanidine hydrochloride, high purity | Sold at above 99.5% and 99.7% for protein purification and diagnostics [3, p. 2] | Later step. The producer draws it as made from the technical grade [3, p. 2] |
| Guanidine nitrate | One Chinese site has approval for 30,000 t/a [4, PDF p. 15] | Not selected. It is an oxidiser, Division 5.1 [5], and raises safety questions the chloride does not |
| Guanidine carbonate | By-product of melamine, see [routes](#routes-and-demonstrated-scale) | Not selected. It cannot be made by this fusion [6, 1:19–20] and belongs with a melamine process (#1080) |
| Guanidine thiocyanate | Sold at above 99.0% [3, p. 2] | Not selected. Small speciality; no plant data found |
| Aryl guanidines, biguanides, aminoguanidine | Listed in the issue | Not selected. Each has its own feeds and process. Rubber accelerators belong to the [#1527 brief](1527-rubber-chemicals.md) |

**Market size.** US manufacture plus imports was 45–113 t in 2023 and 181–249 t in 2022 (*calculated* from bands in
pounds [7]). All four reporting sites listed it as an import. World output is **OPEN**.

## Routes and demonstrated scale

| Route | Demonstrated scale | Process evidence | Decision |
| --- | --- | --- | --- |
| **Dicyandiamide + ammonium chloride, melt** | In commercial use by 1962 [6, 1:11–16]. One 2,500 t/a line was **planned** in 2024 [1, PDF p. 54]. Its construction is **OPEN** | 170–200 °C, atmospheric pressure, no catalyst [1, PDF p. 76] | **Selected** |
| Dicyandiamide + ammonium chloride in liquid ammonia | **OPEN**. Patent examples only | 4 h at 128 °C and 825 psi, or 2 h at 160 °C and 1,410 psi [2, p. 4, left, lines 8–31] | Not selected: high pressure. It supplies our yield |
| Cyanamide + ammonium chloride in water | **OPEN** | 120–170 °C, as described in [8, 1:15–18] | Alternative where cyanamide is made on site |
| Cyanogen chloride + ammonia | **OPEN**. Continuous test at 1.2 kg/h [8, 3:31–34] | 98% yield on cyanogen chloride in that test [8, 3:32–34] | Not selected: very toxic feed |
| Recovery of the carbonate from melamine mother liquor | About 65 kg/h in a patent example [9, 3:36–39], or 520 t/a at an ASSUMED 8,000 h | Guanidine otherwise blocks reuse of the liquor in urea synthesis [9, 1:23–27] | Different salt |
| Urea + ammonium nitrate over a catalyst | **OPEN**. The issue comment says it was not commercialised; we found no open source | Gives the nitrate, not the chloride | Different salt |

**Other scale evidence.** A site in Ningxia, China, describes a project for 20,000 t/a of dicyandiamide and 3,000 t/a of
guanidine salts, with acceptance monitoring of a first stage in September 2017 [10]. It does not name the salt or say
whether that line was in the first stage. AlzChem makes the hydrochloride in Germany from its own dicyandiamide
[3, p. 2]; its capacity and reactor type are **OPEN**.

## Proposed basis and boundary

| Item | Basis | Status |
| --- | --- | --- |
| Functional unit | 1 t of dry technical guanidine hydrochloride, bagged at the plant gate | Selected |
| Grade | 98.0 wt% guanidine hydrochloride, 0.5 wt% water, 1.5 wt% other salts | Assay limit from [3, p. 2]; the split of the rest is **ASSUMED** |
| Capacity | 2,500 t/a in 7,200 h/a, or 347 kg/h | [1, PDF pp. 54, 66]; rate *calculated* |
| Dicyandiamide | 99.5%, loss on heating at most 0.3%, calcium at most 0.02% | [1, PDF p. 61] |
| Ammonium chloride | 99.5% | [1, PDF p. 61] |

**Inside:** feed mixing, melt kettles, dissolving, filtration, pH correction, evaporation, crystallisation,
centrifuging, drying, bagging, mother-liquor loop, and acid, caustic and water scrubbing of the kettle and pH-correction
off-gas. The balance therefore ends at **air after the scrubbers** and at **spent scrubber liquor**, not at the vent.

**Outside:** making the feeds, acid and caustic; steam raising; treatment of the purge and scrubber liquor; cake disposal;
high-purity grades. The design also sends the scrubbed gas, mixed with metformin off-gas, to a solvent adsorber and thermal
oxidiser [1, PDF p. 84]. That unit serves the metformin solvents and is outside.

```text
 dicyandiamide   ammonium chloride
        |               |
        v               v
   [1 Mix + melt, 170-200 C, batch] ----> NH3 + HCl --> [8 Scrubbers] --> air
        |                                  acid, NaOH, water ^   |
        v                                                        +--> spent liquor
   [2 Crush + dissolve, 60-70 C] <--- water, condensate <---------+
        |            ^                                            |
        v            |                                            |
   [3 Filter] --> insoluble cake (triazines)                      |
        |            |                                            |
        v            |                                            |
   [4 pH to about 8: HCl, then NaOH] --> filter --> salt residue  |   (HCl vent to 8)
        |            |                                            |
        v            |                                            |
   [5 Vacuum evaporator, 60-70 C] -- condensate ------------------+
        |            |
        v            |
   [6 Cool to 25 C + centrifuge] -- mother liquor --+--> PURGE (our addition)
        |            |                              |
        v            +------------------------------+
   [7 Vacuum dryer, about 100 C] --> bags, 1 t
```

Steps and temperatures are from [1, PDF pp. 76–78]. The drawing is ours. **The purge is our addition**; the design
returns all mother liquor.

**Equipment in the design:** ten 500 L enamelled, electrically heated kettles, two 60 m² filter presses, three 10 m³
evaporators and four 10 m³ crystallisers [1, PDF pp. 64–65].

## Chemistry

| Reaction | Role |
| --- | --- |
| C₂H₄N₄ + 2 NH₄Cl → 2 CH₆N₃Cl | Main reaction |
| NH₄Cl ⇌ NH₃ + HCl | Loss to the vent; the gases recombine on cooling [1, PDF p. 76] |
| 3 C₂H₄N₄ → 2 C₃H₆N₆ (melamine) | Main solid by-product in our balance (**ASSUMED**) |

- **Too little ammonium chloride gives melamine.** With 1.5 mol of dicyandiamide per mol of ammonium chloride, a melt
  gave about 76 parts of melamine and 92 of guanidine hydrochloride, plus 8–9 parts of other insolubles
  [11, p. 1, Example 1]. The main reaction needs only 0.5 mol.
- **The reaction can run hot.** In the same example the mix melted at about 155 °C. After about ten minutes the melt rose
  by itself to about 220 °C, with the bath at 180 °C.

## Mass balance per tonne

### Design case: what the plant report gives

| Item | t/a [1, PDF p. 60] | kg per t (*calculated*) |
| --- | ---: | ---: |
| Dicyandiamide, 99.5% | 1,105.8 | 442.3 |
| Ammonium chloride, 99.5% | 1,410 | 564.0 |
| Hydrochloric acid, 31% | 25.25 | 10.1 |
| Caustic soda, 50% | 10.17 | 4.1 |
| Softened water | 126.25 | 50.5 |
| Steam | 808.33 | 323.3 |

The report does not say whether the acid and caustic include the scrubbers, which are shared with the metformin lines.

The feeds hold 2.004 mol of ammonium chloride per mol of dicyandiamide. The report claims 98.6% reaction of the
dicyandiamide and lists 17 kg of ammonium chloride decomposed per 1,675 kg charged [1, PDF p. 76].

**The design has no room for losses.** At 98.6%, its feeds give 986 kg of guanidine hydrochloride per tonne of product.
The 2 kg of ammonium chloride and 6 kg of dicyandiamide left over, plus 5 kg of feed impurities, bring the total to
999.5 kg (all *calculated*). So every solid must end up in the product. Yet the report also sends an insoluble cake and a
salt residue to disposal [1, PDF p. 77]. Its waste table lumps this line with the metformin lines and gives no separate
amount [1, PDF p. 101].

### Reference case: with by-product and purge

| Assumption | Value | Basis |
| --- | --- | --- |
| Yield in the melt, on dicyandiamide | 94.1% | *Calculated* from [2, p. 4, left, lines 8–20]: 764 parts charged, 98% recovered at 96% purity. **ASSUMED** to hold for the melt; it was measured in liquid ammonia |
| Rest of the dicyandiamide | All to melamine-type solids | **ASSUMED**. Melamine has the same composition, so the mass is unchanged. Heavier triazines would release ammonia |
| Ammonium chloride fed and decomposed | 2.004 mol/mol; 1.21% of the feed | *Calculated* from [1, PDF pp. 60, 84] |
| Acid and caustic for pH correction | As the design; 0.2 kg HCl goes to the scrubbers | [1, PDF pp. 60, 84]. **ASSUMED** to exclude scrubber use |
| Scrubbers | Remove 99% of both gases | Design value [1, PDF p. 84] |
| Scrubber reagents | 31% hydrochloric acid for the ammonia, 50% caustic for the hydrogen chloride, exact stoichiometry | **ASSUMED**. The report does not name the acid; excess and blowdown are **OPEN** |
| Scrubber water | Left out on both sides: it enters and leaves unchanged | Flow **OPEN** |
| Dissolved salts in the mother liquor | 10 wt% | **ASSUMED** limit, set by the purge |
| Guanidine hydrochloride in that liquor | 2.28 kg per kg of water | Solubility at 20 °C [1, PDF p. 62], **ASSUMED** to hold at 25 °C with salts present |
| Water in the filter cake | 30 wt%, no product lost with it | **ASSUMED** |
| Salts in the product | From mother liquor on the crystals | **ASSUMED** |
| Sodium chloride and feed impurities | Stay dissolved | **ASSUMED**. The design removes sodium chloride as a filter residue |

| In | kg |
| --- | ---: |
| Dicyandiamide, 99.5% | 546.3 |
| Ammonium chloride, 99.5% | 696.6 |
| Hydrochloric acid, 31%, pH correction | 10.1 |
| Caustic soda, 50%, pH correction | 4.1 |
| Make-up water | 124.9 |
| Hydrochloric acid, 31%, scrubbers | 18.3 |
| Caustic soda, 50%, scrubbers | 12.9 |
| **Total** | **1,413.1** |

| Out | kg |
| --- | ---: |
| **Product** (980 guanidine hydrochloride, 15 salts, 5 water) | **1,000.0** |
| Wet filter cake (32.1 dry) | 45.8 |
| Mother-liquor purge | 291.4 |
| Water from the dryer | 36.2 |
| Spent scrubber liquor, without its water flow | 39.7 |
| To air after scrubbing: 0.03 ammonia, 0.06 hydrogen chloride | 0.1 |
| **Total** | **1,413.1** |

Rounded lines may differ from the totals by 0.1 kg.

**The purge** holds 182.3 kg of guanidine hydrochloride, 80.0 kg of water, 22.4 kg of ammonium chloride and 6.8 kg of
other salts.

**Inside the scrubbers:** 2.67 kg of ammonia and 5.92 kg of hydrogen chloride arrive. With the reagents, the captured 99%
leaves as 8.3 kg of ammonium chloride, 9.4 kg of sodium chloride and 21.9 kg of water from the reagents and the reaction,
which add up to the 39.7 kg above.

| Element | In, kg | Out, kg | Residual |
| --- | ---: | --- | ---: |
| Nitrogen | 543.7 | 434.1 product, 86.0 purge, 21.4 cake, 2.2 scrubber liquor, 0.02 air | 0.0 |
| Chlorine | 467.9 | 372.3 product, 84.4 purge, 11.2 scrubber liquor, 0.06 air | 0.0 |
| Carbon | 155.3 | 123.2 product, 22.9 purge, 9.2 cake | 0.0 |
| Sodium | 4.9 | 0.4 product, 0.8 purge, 3.7 scrubber liquor | 0.0 |

Elements in the 0.5% feed impurities are not counted. **The zero residuals follow from the assumptions**: make-up water and
the purge are found by difference, and the scrubber liquor is the sum of what enters it. They check the arithmetic, not a
plant. Residuals use unrounded values.

**Overall yield on dicyandiamide is 79.3%**: 94.1% in the melt, less the product lost in the purge.

### Sensitivity

Each row is a full balance that closes, scrubbers included. Ammonium chloride is the feed only. Make-up water and scrubber
reagents move with the case; no stream is negative.

| Case | Dicyandiamide, kg | Ammonium chloride, kg | Dry cake, kg | Purge, kg | Nitrogen in purge, kg |
| --- | ---: | ---: | ---: | ---: | ---: |
| **Reference** | **546** | **697** | **32** | **291** | **86** |
| Melt yield 98.6%, as the design | 441 | 563 | 6 | 0 | 0 |
| Melt yield 89.2% [2, p. 4, left, lines 23–31] | 779 | 994 | 84 | 946 | 282 |
| Ammonium chloride at 1.93 mol/mol | 465 | 571 | 27 | 15 | 4 |
| 5% salts allowed in the liquor | 721 | 920 | 42 | 839 | 252 |
| 20% salts allowed in the liquor | 494 | 629 | 29 | 126 | 36 |
| Solubility 2.0 kg/kg [6, col. 2, solubility list] | 542 | 691 | 32 | 288 | 82 |

- In the 98.6% case the product carries only 11 kg of salts, so nothing needs purging. Dryer water is held at the
  reference value.
- The 1.93 case keeps the yield at 94.1%. That is optimistic, because less ammonium chloride favours melamine.
- **The large purges show a design problem, not a likely plant.** A real plant would probably recover the purge, for
  example by drying it and returning the solids to the melt. No source confirms this, so it is **OPEN**.

### Mother-liquor recycle

**Some of the product never crystallises.** The wet crystals carry mother liquor into the dryer, and its dissolved
hydrochloride ends up in the product. Our salt limits fix how much:

| Step, per t of product | Calculation | kg |
| --- | --- | ---: |
| Liquor on the crystals | 15 salts / 10% | 150.0 |
| of which water | 135 / 3.28 | 41.2 (36.2 to the dryer, 5.0 in the product) |
| of which dissolved hydrochloride | 135 × 2.28 / 3.28 | 93.8 |
| Hydrochloride that crystallises | 980 − 93.8 | 886.2 |

The recycle then depends on the share that crystallises per pass, which is **OPEN**. Two illustrations, both **ASSUMED**:

| Guanidine hydrochloride, kg per t | 40% per pass | 60% per pass |
| --- | ---: | ---: |
| Fed to the crystalliser (886.2 / share) | 2,215.4 | 1,476.9 |
| Left dissolved | 1,329.2 | 590.8 |
| – carried out on the crystals, into the product | 93.8 | 93.8 |
| – purged | 182.3 | 182.3 |
| – **recycled** | **1,053.1** | **314.6** |
| Recycled mother liquor, total mass | 1,683 | 503 |
| Purge as a share of the liquor leaving the centrifuge | 15% | 37% |

**Check:** the melt supplies 1,162.3 kg (980 in the product and 182.3 in the purge). Adding the recycle gives the
crystalliser feed in both columns. Above about 76% per pass (886.2 / 1,162.3) the recycle would be negative, so the
reference purge could not be met.

## Energy

| Item | Value per t | Status |
| --- | ---: | --- |
| Steam for evaporation and drying | 323 kg | Design [1, PDF p. 60] |
| Heat in that steam | about 0.73 GJ | *Calculated* with 2,256.5 kJ/kg, the latent heat at 101.325 kPa [12]; steam pressure is not given |
| Electricity for the melt kettles and drives | **OPEN** | The report gives electricity only for the whole site, which also makes metformin |
| Heat of reaction | **OPEN** | Exothermic [11, p. 1, Example 1]. No open enthalpy of formation was found for the hydrochloride |

**The steam limits the water.** At best, 323 kg of steam evaporates about 323 kg of water per tonne, dryer included. A
larger liquor loop needs more steam or a multi-stage evaporator.

## Effluent and emissions

| Stream | Design, per t (*calculated*) | Reference case |
| --- | ---: | ---: |
| Ammonia into the scrubbers | 2.2 kg | 2.7 kg |
| Hydrogen chloride into the scrubbers | 4.8 kg | 5.9 kg |
| Ammonia to air at 99% removal | 0.02 kg | 0.03 kg |
| Hydrogen chloride to air at 99% removal | 0.05 kg | 0.06 kg |
| Nitrogen in the spent scrubber liquor | not stated | 2.2 kg |
| Nitrogen in the purge | none stated | 86 kg |
| Dry filter cake | not stated | 32 kg |

- Design loads are 5.4 t/a of ammonia and 12.1 t/a of hydrogen chloride [1, PDF p. 84]. The 99% is a design value for
  acid, caustic and water scrubbing, not a measurement [1, PDF p. 84].
- **Nitrogen in water is the main environmental question.** Guanidine hydrochloride is 44 wt% nitrogen (*calculated*).
  An untreated purge of the reference size would carry about 215 t of nitrogen a year at 2,500 t/a. How well guanidine
  breaks down in a treatment plant is **OPEN**.
- The first two rows are flows inside the boundary. Only the air, liquor, purge and cake rows leave it.
- The process reactions form no CO₂. Steam and electricity do, outside the boundary.

**The report does not fully agree with itself:**

- Its batch table and 450 batches a year give about 1,330 t/a, not 2,500 [1, PDF pp. 66, 76]. The annual feeds match
  about 840 such batches.
- Its stack table starts from 2.39 t/a of ammonia for the whole site, less than the 5.4 t/a it lists for this line alone
  [1, PDF pp. 84–85].

## Hazards

**Not assessed.** This is a starting list for a hazard study.

- **Self-heating melt.** The rise to about 220 °C [11] is above the 170–200 °C design window [1]. Batch size, heating rate and
  cooling need reaction calorimetry. Decomposition limits are **OPEN**.
- **Ammonia and hydrogen chloride.** US limits in workplace air are 50 ppm for ammonia and a 5 ppm ceiling for hydrogen
  chloride [13]. They recombine to solid ammonium chloride when cooled, which could block vents.
- **Corrosion.** Hot chloride melt and acid are why the kettles are enamelled in the design; suitable metals are **OPEN**.
- **Product.** Harmful if swallowed, irritates skin and eyes (H302, H315, H319) [14].
- **Melamine in the cake.** Suspected of causing cancer; may damage organs on repeated exposure (H351, H373) [14].
- **Transport and storage.** The US hazardous materials table has no entry under the name guanidine hydrochloride [5]. That
  alone does not show it is unregulated. The product must be kept dry; caking is common enough that a grade with
  anticaking agent is sold [3, p. 2].
- **Guanidine nitrate is a different case.** It is UN 1467, Division 5.1, packing group III [5]. Ammonium nitrate must not
  replace ammonium chloride in this process.

## Library links

| Entry | Relation |
| --- | --- |
| [#935 brief](935-cyanamides.md) | **Dicyandiamide supply; no process exists yet.** It treats dicyandiamide as a later product and sets no grade. This case needs 99.5% |
| `lci/open`: `dicyandiamide-calcium-carbide-cyanamide` | **Usable for screening.** It assumes 100% yield and states no purity, so it does not confirm the 99.5% grade |
| `lci/open`: `ammonium-chloride-from-ammonia-hydrogen-chloride` | **Usable for screening.** Made for purpose, no purity stated |
| `glycine-1` | **Does not fit as it is.** Its ammonium chloride co-product is 96.2%, with organic impurities; this case needs 99.5% |
| `hydrogen-chloride-1` | **Fits** for pH correction and scrubbing. It makes 33% acid; dilute to 31% |
| `chlor-alkali-1` | Caustic soda; check the strength against 50% |
| `ammonium-nitrate-1` | **Not a feed here.** It would serve guanidine nitrate |
| `urea-1` | **Not a feed here.** It would serve the urea route, or melamine |
| `lci/open`: `melamine-from-urea` | Compare only. Our cake is impure and earns no credit |
| [#1613 brief](1613-recombinant-protein-microbial.md) | **Possible user** of a high-purity grade for protein refolding |

## What is still missing

**For Tier 1** (sourced route, basis and mass balance):

1. A measured yield, crude analysis and amount of insolubles from a melt plant.
2. How plants treat the mother liquor: purge, recovery or return to the melt.
3. Electricity of the kettles, and steam split between evaporator and dryer.
4. Proof that a melt line of known size is running.
5. Treatability of guanidine in wastewater.

**For Tier 2** (flowsheet and simulation):

1. Heat of reaction, melt heat capacity and reaction rate.
2. Solubility of guanidine hydrochloride against temperature, with ammonium chloride present.
3. Solubility of melamine in the hot liquor, which decides how much stays out of the cake.
4. Decomposition data for the melt.

## Sources

Only facts are used, restated in our own form; no text, table or figure is reproduced. All were read on 29 December 2026.
PDF page numbers count from the first page of the file. Chinese texts are our own reading.

| No. | Source | Read | Reuse terms |
| --- | --- | --- | --- |
| 1 | Xinjiang Zhaotang Chemical, environmental impact report (consultation draft) for 20,000 t/a metformin hydrochloride and 2,500 t/a guanidine hydrochloride, February 2024, attached to this [public notice](http://www.xjhbcy.cn/articles/show/12953) (in Chinese) | PDF pp. 54–66, 76–79, 84–85, 101 | No open licence found; single facts only. **Plan values, not measurements.** Its mass balance is withheld |
| 2 | Hill, Swain and Paden, American Cyanamid, [US 2,221,478](https://patents.google.com/patent/US2221478A/en), 1940 | p. 1; p. 4, Examples 11 and 12 | US patent text; typically free of copyright (USPTO terms) |
| 3 | AlzChem, [Bioselect flyer](https://www.alzchem.com/fileadmin/Marken/Guanidinsalze-Bioselect/Alzchem_Bioselect_Flyer.pdf), December 2026 | Whole flyer | All rights reserved; facts only. Trade literature |
| 4 | Ningxia Beilite Biotechnology, [impact report for an ammonium sulfate recovery unit](https://www.shizuishan.gov.cn/zwgk/zdlyxxgk/zdxmjs/swbcrur/202408/P020240801317424618246.pdf), 2024 (in Chinese) | PDF p. 15 | No open licence found; one fact |
| 5 | [49 CFR 172.101](https://www.ecfr.gov/current/title-49/section-172.101), hazardous materials table | Guanidine entries | US regulation, public domain |
| 6 | Prietzel, Süddeutsche Kalkstickstoff-Werke, [US 3,221,053](https://patents.google.com/patent/US3221053A/en), 1965 (filed 1962) | Whole patent | As source 2 |
| 7 | US EPA, [2024 Chemical Data Reporting files](https://www.epa.gov/chemical-data-reporting/access-cdr-data) | CAS 50-01-1, manufacture and import file and national totals | US government work, public domain |
| 8 | Schalke, Langer and Huthmacher, Degussa, [US 4,542,240](https://patents.google.com/patent/US4542240A/en), 1985 | Background, last example | As source 2 |
| 9 | Schmidt and others, Chemie Linz, [US 3,952,057](https://patents.google.com/patent/US3952057A/en), 1976 | Whole patent | As source 2 |
| 10 | Ningxia Qianyang, [notice on acceptance monitoring of the Dongming cyanamide project](http://www.nxqyxc.com/nd.jsp?fromColId=107&id=29) (in Chinese) | Project description | No open licence found; facts only |
| 11 | [US 2,287,597](https://patents.google.com/patent/US2287597A/en), Manufacture of melamine, 1942 (British priority 1939) | p. 1, right column, Example 1 | As source 2 |
| 12 | C. Bell and contributors, [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2, module `iapws` (IAPWS-95; Wagner and Pruß 2002, not read here) | Latent heat of water | MIT: reuse allowed with the copyright and licence notice |
| 13 | [29 CFR 1910.1000](https://www.ecfr.gov/current/title-29/section-1910.1000), Table Z-1 | Ammonia, hydrogen chloride | US regulation, public domain |
| 14 | [Regulation (EC) No 1272/2008](https://eur-lex.europa.eu/eli/reg/2008/1272/oj), Annex VI, read through PubChem ([5742](https://pubchem.ncbi.nlm.nih.gov/compound/5742), [7955](https://pubchem.ncbi.nlm.nih.gov/compound/7955)) | Guanidinium chloride, melamine | EU law; reuse allowed with source (Decision 2011/833/EU) |
| 15 | C. Bell and contributors, [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2, module [`elements`](https://chemicals.readthedocs.io/chemicals.elements.html), `periodic_table`. Its documentation names [RDKit](https://www.rdkit.org) as the origin of the data (not read here) | Atomic masses | MIT, as source 12 |

**Atomic masses** used for every *calculated* mass [15], in g/mol: H 1.00794, C 12.0107, N 14.0067, O 15.9994,
Na 22.98977, Cl 35.453.

**Not used for any value:** Ullmann,
[Guanidine and Derivatives](https://doi.org/10.1002/14356007.a12_545.pub2), known only through the issue comments. Not
read: DE 752750 (the original melt patent) and CN 1247536 C (purification of the hydrochloride; the site was unavailable).
