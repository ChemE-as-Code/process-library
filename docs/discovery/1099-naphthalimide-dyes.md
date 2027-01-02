---
stage: design-brief/v1
issue: 1099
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
    document: 1099-naphthalimide-dyes.md
    issue: 1099
    author: claude
  sha256: 2a216ac17bc4a5a78329c958a01ec6d5e7dacf616bc31a320b6cd2dfd5d8626c
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Functional unit is 1 kg of active PV29 (100 % basis) contained in washed and dried crude
          powder at the factory gate, with a reference flow of 1.082 kg of 92.4 % powder; site volumes
          are given as 603,420 lb (273.7 t) for 2015.
      feeds:
        state: present
        evidence: 'Per kg of active PV29: 5.664 kg of 85 % KOH flake, 0.542 kg sodium acetate, 1.205 kg
          of 98.1 % naphthalimide, 43.387 kg dilution water and 0.041 kg oxygen, plus 1.204 kg naphthalic
          anhydride and 0.206 kg ammonia in the precursor step and 12.0-14.4 kg of wash water.'
      product_grade_state:
        state: present
        evidence: Washed and dried crude at 91.0-95.0 % PV29 (92.4 % in the reference example), set against
          the 98 % and 99.6 % US material with its itemised impurities and the 80-90 % commercial powders
          whose remainder is OPEN; the crude is explicitly not a finished pigment.
      route:
        state: present
        evidence: 'PV29 is chosen over three other naphthalimide colorants with reasons, and the route
          is given as four steps with conditions: acenaphthene oxidation, aqueous ammonia imidation, KOH/sodium
          acetate fusion at 300 C for 6 h, then dilution, air oxidation, acid wash and drying; the continuous
          screw-reactor variant is named.'
      boundary:
        state: present
        evidence: 'Boundary table with in/out per step: anhydride-to-imide, fusion, oxidation, filtration
          and washing inside and the alkaline liquor to the treatment inlet inside; coal-tar distillation,
          acenaphthene oxidation, alkali recovery, sulfuric-acid purification, finishing and compounding
          outside, each with a reason.'
      assumptions:
        state: present
        evidence: 'ASSUMED: the leuco dianion as its dipotassium salt, 1 g/mL for the dilution and wash
          water, the first acid charge in the purification assay as 100 %, and the flake strength of the
          continuous examples; the hydrogen written in step 3 is flagged as unverified and material to
          the vent design.'
      comparison:
        state: present
        evidence: Recalculated yields on contained imide are tabulated against the patents' stated yields
          (85.5 against 85.5 %, 92.1 against 94.1 %, 99.1 against 90 %, and 4-8 points high across examples
          2-11 of [5]), and the KOH ranges of the two patent families are compared at 3.4-4.8 against
          about 2.3-4.8 kg per kg active.
      target:
        state: present
        evidence: 'Recommended next step names the output: source the alkaline liquor first and, failing
          that, present the inventory with and without alkali recovery instead of one central value -
          but it opens with a reviewer confirming the product, the functional unit and the boundary.'
    consistency:
      confirmed: true
      evidence: 'Recomputed: theoretical 2x197.193/390.354 = 1.0103 kg imide and 0.0410 kg oxygen in against
        1.0000 PV29, 0.0462 water and 0.0052 hydrogen out, closing at 1.0513 kg. The patent batch divides
        by 44.90x0.924 = 41.488 g active and reproduces every column (5.664, 0.542, 1.205, 43.387 kg in,
        50.839 total; 1.082, 0.603, 0.005, 1.690 out; residual 49.149), as do the 14.5 % unaccounted imide,
        the 4.815 kg of 100 % KOH (14.3 mol/mol imide) and the 3.13 kg HCl / 6.40 kg KCl upper bound.
        The precursor step reproduces at 1.204 kg anhydride, 0.206 kg ammonia charged against 0.102 consumed,
        and the 84.3 % chain yield from anhydride, with the 0.937 kg acenaphthene floor. Yield recalculations
        check against the 0.98978 g/g theoretical factor (example 1: 41.488/48.55 = 85.5 %), the purification
        ratio is 475/18.48 = 25.7 kg acid per kg, and 0.8 lb/day against 1,653 lb/day of production is
        indeed below 0.1 %. The eight items agree, and the brief is explicit that its largest line, the
        49 kg residual, is not a measured stream.'
    sources:
      confirmed: false
      evidence: 'Confirmed in the risk evaluation: the sole US manufacturer and its named site, the production
        volumes of 517,980 to 603,420 lb for 2012 to 2015, the reaction from naphthalimide, 98% purity
        before purification and at least 99.6% after, the impurity list, about 0.8 lb/day to water, and
        the particle range from a 0.043 micron median to a 10.4 micron mean; the determination confirms
        the unreasonable-risk finding. Unchecked: the five patents and the proposed rule, none of which
        could be retrieved.'
    open:
    - The recommended next step begins with a reviewer confirming PV29, the active-content functional
      unit and the imide-to-dry-crude boundary, so the product, basis and boundary are explicitly held
      for a person's agreement.
    - The two regulatory sources disagree on how much of the output is a site-limited intermediate (about
      90 % against about 80 %) and the brief leaves them unreconciled; since the functional unit is the
      merchant crude, that share has to be settled before the entry's scope is fixed.
    - 'Six sources could not be read. The five patents returned rate-limit responses, and they carry nearly
      every quantity in the brief: the fusion balance and the 92.4% crude, the seven examples and their
      alkali range, the precursor batch, the acenaphthene oxidation conditions, the continuous ratios
      and the finishing example. The proposed rule, which carries the 2020 volume band, the shift figure
      and the 80/20 split that one open entry turns on, is excluded by a robots rule. Needed: the fusion
      patent first, then the precursor patent and the rule.'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - The alkaline filtrate composition, any KOH recovery and the neutralisation acid are the largest
      quantified gap and belong to a later inventory, which the brief proposes to present as a with/without
      pair.
    - Melt drying, heating to 300 C, reaction heats, air blowing and cake drying have no sourced duty
      and are later energy work.
    - Batch or continuous operation, batch size and cycle at the named site, and the finishing step that
      reaches commercial strength, are deferred.
---
# Naphthalimide dyes and pigments — C.I. Pigment Violet 29

Unreviewed discovery brief for [#1099](https://github.com/ChemE-as-Code/process-library/issues/1099), tracker
[#174](https://github.com/ChemE-as-Code/process-library/issues/174). Priority P3. No process ID is reserved.
Calculation maturity and review: not assessed.

**Proposal.** Take **C.I. Pigment Violet 29** (PV29, perylene-3,4,9,10-tetracarboxylic diimide, CAS 81-33-4,
C24H10N2O4), made by fusing 1,8-naphthalimide in potassium hydroxide and oxidising the leuco salt with air. The US
Environmental Protection Agency (EPA) names the producer and site and gives a yearly volume and this reaction [1].
The balance below shows that the caustic load, not the organic feed, dominates the material demand.

Numbers carry a source `[n]`, or are marked **ASSUMED** or *calculated*. **OPEN** means no source was found or read.

## Why this colorant

| Candidate | Reason |
| --- | --- |
| **PV29 (chosen)** | Two naphthalimide units joined into one perylene ring system. Named deployment, open patent examples with charges and assays, and the parent of other perylene pigments at the US site [1]. |
| 4-Aminonaphthalimide disperse and solvent dyes | Closer to the class name, but need a substituted anhydride. Not researched here. |
| Perinone vat pigments | Start from naphthalenetetracarboxylic dianhydride and need an isomer separation, so a different feed chain. |
| Alkoxynaphthalimide brighteners | Belong to [#1200](https://github.com/ChemE-as-Code/process-library/issues/1200). |

## Active colorant and commercial product

| Material | PV29 content | Source |
| --- | ---: | --- |
| Washed, dried crude, seven patent examples | 91.0–95.0% | [2] |
| US material before and after purification | 98% and at least 99.6% | [1], Table 1-1 |
| Powder as received by paint processors | 80% | [1], p. 26 |
| Imported industrial pigment product | 80–90% | [1], p. 26 |
| Imported tint paste | below 25% | [1], p. 26 |

EPA lists the impurities of the 98% material: 1.4% moisture, 0.3% ash, 0.2% naphthalimide and 0.02% naphthalic
acid or anhydride [1]. What makes up the other 10–20% of the commercial powders is **OPEN**.

**Proposed functional unit: 1 kg of active PV29 (100% basis), contained in washed and dried crude powder at the
factory gate.** With Example 1 of [2] the reference flow is 1.082 kg of powder at 92.4% strength. The formulated
product is not the functional unit. A user who needs an 80% powder scales by active content and adds the unidentified
remainder separately.

The crude is not a finished pigment. Particle size and crystal form set colour, and the patents treat them in a
further step (see *Finishing*).

## Deployment

- **Producer and site.** Sun Chemical Corporation is the sole US manufacturer [1, p. 28]. EPA refers to its Bushy
  Park facility in South Carolina [1, p. 50].
- **Volume.** EPA reports 517,980, 474,890, 535,139 and 603,420 lb for 2012 to 2015 [1, Table 1-2]. The last is 273.7 t
  (*calculated*, × 0.45359237 kg/lb). The exact 2020 volume is confidential, estimated below 1,000,000 lb [6, p. 10].
- **Use.** About 90% was a site-limited intermediate for other perylene pigments [1, p. 21]. The 2025 proposed
  rule gives about 80% used on site and 20% shipped [6, p. 23]. The two sources differ and are not reconciled here.
- **Route at the site.** EPA gives naphthalimide plus molten KOH, then air oxidation, but says that the specific unit
  operations of the plant are not known [1, p. 25]. Industrial scale is therefore evidenced for the product and the
  reaction. Whether the plant runs the batch or continuous variant, its alkali ratio and its yield are **OPEN**.
- **Not a throughput.** A trade body reports powder production in twelve 12-hour shifts a year with two workers
  [6, p. 23]. Dividing 273.7 t by twelve gives 22.8 t per shift (*calculated*). This may describe one handling step, so
  do not derive a batch size from it.

## Route

```text
acenaphthene --air, V2O5--> 1,8-naphthalic anhydride --aq. NH3--> 1,8-naphthalimide
   --KOH / NaOAc melt--> leuco salt --water, air--> crude PV29 --acid wash, dry--> powder
```

1. **Anhydride.** Pass 80–90% acenaphthene vapour in air, with or without steam, over vanadium pentoxide on quartz at
   about 380–410 °C [4, Example 1]. The patent claims good yields without a number. Yield is **OPEN**.
2. **Imide.** Stir the anhydride in dilute aqueous ammonia at 70 °C and atmospheric pressure for 90 min, filter and
   wash to pH 7 [3]. The patent calls the wet cake of Example 2 suitable for making PV29. Sun Chemical is the assignee.
3. **Fusion.** Dehydrate the KOH and sodium acetate melt under vacuum, add the imide at 200 °C under nitrogen, hold at
   300 °C for 6 h [2, Example 1]. A screw reactor with 2–4 parts KOH per part imide is the continuous variant [5].
4. **Oxidation and wash.** Dilute with water, blow air until the leuco compound is gone, filter, wash, stir in dilute
   hydrochloric acid at 75 °C for 1 h, filter, wash neutral and dry at 80 °C [2, Example 1].

### Stoichiometry

Formal, from the molecular formulae. Steps 3 and 4 use the leuco dianion as its dipotassium salt (**ASSUMED**).

```text
1  C12H10 + 5/2 O2             -> C12H6O3 + 2 H2O
2  C12H6O3 + NH3               -> C12H7NO2 + H2O
3  2 C12H7NO2 + 2 KOH          -> C24H10K2N2O4 + H2 + 2 H2O
4  C24H10K2N2O4 + 1/2 O2 + H2O -> C24H10N2O4 + 2 KOH
3+4  2 C12H7NO2 + 1/2 O2       -> C24H10N2O4 + H2 + H2O
```

KOH cancels in the sum, so it is a medium and not a net reactant. Joining the two rings removes four hydrogen atoms.
Step 3 writes two of them as H2. Whether the melt really releases hydrogen, or reduces organics or takes up air
instead, is **OPEN** and matters for the vent design. If air takes all four, oxygen demand doubles and water replaces H2.

## Balance per kg of active PV29

### Theoretical balance

*Calculated* with molar masses in g/mol of 390.354 (PV29), 197.193 (imide), 198.177 (anhydride), 154.212
(acenaphthene), 56.105 (KOH) and 17.031 (NH3). The basis is 1/390.354 kmol per kg.

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Naphthalimide, 2 × 197.193 / 390.354 | 1.0103 | PV29 | 1.0000 |
| Oxygen, 0.5 × 31.998 / 390.354 | 0.0410 | Water | 0.0462 |
| | | Hydrogen (formal) | 0.0052 |
| **Total** | **1.0513** | **Total** | **1.0513** |

The residual is below 0.0001 kg before rounding. The printed output terms add to 1.0514 through rounding.

### Patent batch, fusion to dry crude

Example 1 of [2] is the reference because it is the only one of the seven that charges the free imide. It charges
235 g KOH (85%), 22.5 g sodium acetate and 50 g imide (98.1%). Drying the melt removes 25 g water. Dilution uses
300 + 1,500 mL water. It isolates 44.90 g crude at 92.4%, so 44.90 × 0.924 = 41.488 g active is the divisor.

| Stream | Batch [2] | kg per kg active (*calculated*) |
| --- | ---: | ---: |
| In: KOH flake, 85% | 235 g | 5.664 |
| In: sodium acetate | 22.5 g | 0.542 |
| In: naphthalimide, 98.1% | 50 g | 1.205 |
| In: dilution water (**ASSUMED** 1 g/mL) | 1,800 mL | 43.387 |
| In: oxygen reacted (theoretical) | – | 0.041 |
| **Quantified input** | | **50.839** |
| Out: dry crude powder | 44.90 g | 1.082 |
| Out: water from drying the melt | 25 g | 0.603 |
| Out: hydrogen (formal) | – | 0.005 |
| **Quantified output** | | **1.690** |
| **Residual, input less output** | | **49.149** |

- **The residual is not a measured stream.** It stands for the alkaline filtrate, vapour losses and handling losses
  together. The patent does not weigh or analyse them. Wash water, hydrochloric acid, nitrogen and unreacted air are
  not reported, so they are missing from both sides.
- **Naphthalimide.** The charge contains 1.182 kg imide and the product accounts for 1.010 kg, which leaves
  **0.172 kg/kg (14.5%) unaccounted for**. Some of it may sit in the 0.082 kg of non-PV29 material in the crude.
- **Potassium.** 235 × 0.85 / 41.488 = 4.815 kg KOH (100% basis) per kg active, or 14.3 mol per mol imide. The
  reaction consumes none of it. Without liquor recovery it all leaves with the filtrate and washings.
- **Salt if neutralised.** Taking all of that KOH to potassium chloride needs 3.13 kg HCl and gives 6.40 kg KCl per kg
  active. This is a *calculated* upper bound for potassium, not a reported effluent, and excludes the sodium acetate.

### Precursor step

Example 2 of [3] takes 50.00 g anhydride, 8.56 g NH3 as 29.52 g solution and 115 g water to 49.10 g imide (dry
content of the cake). *Calculated* for the 1.182 kg imide contained in the fusion charge:

| Item | kg per kg active PV29 |
| --- | ---: |
| Naphthalic anhydride, 1.1823 × 50.00 / 49.10 | 1.204 |
| Ammonia charged (NH3) | 0.206 |
| Ammonia consumed at stoichiometry on the imide formed | 0.102 |
| **Ammonia residual to filtrate, vent or side products** | **0.104** |
| Water charged with the slurry, excluding that in the ammonia solution | 2.77 |
| Wash water, 500–600 mL per batch (**ASSUMED** 1 g/mL) | 12.0–14.4 |
| Acenaphthene at 100% yield, a floor and not an estimate | 0.937 |

The chain from anhydride to active PV29 has a molar yield of 1.0154 / 1.2040 = 84.3% (*calculated*). It joins two
unrelated laboratory examples and is not evidence of an integrated plant.

## Charges and yields that do not close

Yields were recalculated on contained imide, with a theoretical 0.98978 g PV29 per g imide.

| Example | Recalculated | Stated | Comment |
| --- | ---: | ---: | --- |
| [2] 1, 2, 5, 6, 7 | 85.5, 88.7, 90.0, 88.7, 89.8% | the same | Close on the stated imide equivalent of 50 g (49.05 g in Example 1). |
| [2] 3 | 83.7% | 83.3% | Minor. |
| [2] 4 | 92.1% | 94.1% | 48.0 g at 95% cannot give 94.1%. A crude mass of 49.0 g would, so a misprint is possible. Do not use as the best case. |
| [5] 1 | 99.1% | 90% | Nearly theoretical from the nominal mix, see below. |
| [5] 2–11 | 66.0–94.1% | 59–87% | Each recalculated value is 4 to 8 points above the stated one. |
| [5] 12, 13 (batch) | 77.2, 80.4% | 72, 79% | Also not reproduced. |

- **Continuous examples [5].** The sample masses are of collected reaction mixture. If that mixture has lost water,
  the nominal recipe understates its imide content and overstates the yield. This is a possible cause, not
  a confirmed one. No recalculated yield exceeds theory, but the feed ratios should not be used as an inventory.
- **Imide salt charges [2].** Examples 2 and 4 to 6 charge 62.5 g potassium salt as 50 g imide, while the formula
  gives 59.66 g. Example 7 charges 61.7 g sodium salt against 55.57 g. The patent calls the salts anhydrous. The excess
  mass is unexplained.
- **Imide patent [3].** Examples 1 and 2 use the same recipe and give 47.61 g (oven-dried) and 49.10 g (from cake dry
  content), so 96 or 99% depends on the method. Example 3 prints 0.411 mol for 7.50 g NH3, which is 0.440 mol. Examples 4 and 7
  report an identical 46.21 g at 70 and 85 °C.

**Alkali range.** The seven examples of [2] use 3.4 to 4.8 kg KOH (100% basis) per kg active. The recipes of [5]
suggest about 2.3 to 4.8 kg of flake (*calculated*, flake strength not stated, subject to the caveat above).

## Boundary

| Step | In or out | Reason |
| --- | --- | --- |
| Coal-tar distillation, acenaphthene recovery | Out | Purchased feed. Shared with [#1098](https://github.com/ChemE-as-Code/process-library/issues/1098). |
| Acenaphthene oxidation to anhydride | Out, separate upstream entry | Continuous gas-phase plant with other customers. No sourced yield. |
| Anhydride to naphthalimide | **In** | Sourced balance, and the wet cake can go straight to the next step. |
| Fusion, dilution, air oxidation | **In** | Defines the product and most of the material demand. |
| Filtration, acid wash, neutral wash, drying | **In** | Needed to reach the stated strength. |
| Alkaline liquor, acid and wash water to treatment | **In** to the treatment inlet | Largest quantified load. Treatment itself is a linked service. |
| Alkali recovery | Out, sensitivity case | No source shows it on this liquor. |
| Sulfuric acid purification | Out, variant | Not needed at the chosen strength. |
| Finishing to pigment form | Out, variant | Changes particle size, not the chemistry. Depends on the grade. |
| Standardising, tint paste, plastics compounding | Out | Formulated product, customer specific. |
| Methylated and other perylene pigments | Out | Separate products of the same site. |

**Finishing.** One open example reduces 100 parts of crude again with dithionite and caustic, mills it with 1,600
parts of glass beads, reoxidises it with air and peroxide and isolates 90 parts of pigment [7, Example 1]. It shows that
finishing can add its own chemicals and losses. It is not evidence for the US plant.

**Purification.** The assay in Example 1 of [2] dissolves 20 g crude in 400 g concentrated acid, then adds 150 g of
50% acid, and recovers 18.48 g. That is 25.7 kg H2SO4 per kg recovered (*calculated*, first charge taken as 100% acid,
**ASSUMED**). It is an analytical method. How a plant reaches 98% or 99.6% is **OPEN**.

## Feeds and library entries

| Feed or service | Library entry | Gap |
| --- | --- | --- |
| Potassium hydroxide | [`potassium-hydroxide-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/potassium-hydroxide-1), a brief without inventory. Open estimate `potassium-hydroxide-kcl-electrolysis`. | Flake at 85–90% needs evaporation beyond the 50% solution of the brief. |
| Naphthalic anhydride | None | [`phthalic-anhydride-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/phthalic-anhydride-1) is an analogue for the reactor and switch condensers only. |
| Acenaphthene | None | [`coke-oven-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/coke-oven-1) stops at crude tar, carried as naphthalene. |
| Naphthalimide | None | [`phthalimide-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/phthalimide-1) is a melt process with ammonia, not the aqueous slurry of [3]. |
| Aqueous ammonia | [`ammonium-hydroxide-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/ammonium-hydroxide-1), 25% | The patent uses 29%. Adjust the water. |
| Hydrochloric acid | [`hydrogen-chloride-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hydrogen-chloride-1), 33% | Quantity not reported in [2]. |
| Sodium acetate | None found in `processes/`, `coverage.yaml` or `lci/open/` | 0.54 kg per kg active, so it needs a dataset. |
| Nitrogen | [`asu-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/asu-1) | Quantity not reported. |

Related briefs and issues: [#953](953-disperse-dyes.md) disperse dyes, [#1001](1001-fluorescent-dyes-pigments.md)
fluorescent pigments, [#1661](1661-quinacridone-pigments.md) quinacridones,
[#1209](https://github.com/ChemE-as-Code/process-library/issues/1209) organic pigments and
[#1330](https://github.com/ChemE-as-Code/process-library/issues/1330).

## Hazards and releases to carry forward

- EPA determined in 2022 that PV29 as a whole substance presents an unreasonable risk to health [8]. It proposed a rule
  for workers in January 2025 [6]. A Federal Register search on 2026-12-30 found no final rule under that name. Recheck
  before use.
- Fine powder is the main exposure concern. Reported particle sizes range from a 43 nm median to a 10.4 µm mean
  [1, p. 55].
- EPA estimates 0.8 lb/day of PV29 discharged to water from the US site, below 0.1% of production. Most is caught in
  sludge that goes to landfill or incineration [1, p. 48]. The salt load of the site is not given.
- Hot concentrated caustic, water dropped onto a melt at 200 °C and possible hydrogen need a dedicated safety review.

## Open points and recommended next step

These must be sourced before an inventory is written:

1. **Alkali fate.** Composition of the alkaline filtrate, any KOH recovery, and the acid used for neutralisation. This
   decides most of the material demand.
2. **Wash water and acid** per kg of cake, and the retained liquor in each cake.
3. **Naphthalic anhydride** yield, air ratio and by-products from an open source, and a source for acenaphthene.
4. **Energy.** Melt drying, heating to 300 °C, reaction heats, air blowing and cake drying. No source read gives a duty.
5. **Vent gas** from the melt, to settle the hydrogen question.
6. **Plant choice.** Batch or continuous, batch size and cycle. Nothing read identifies these for Bushy Park.
7. **Commercial strength.** Identity of the 10–20% remainder in the 80–90% powders, and the finishing step in use.

**Recommended next step.** A reviewer confirms PV29, the active-content functional unit and the imide-to-dry-crude
boundary. Then look for a source on the alkaline liquor first. If none is found, show the inventory with and without
alkali recovery instead of one central value. Propose naphthalic anhydride from acenaphthene as its own candidate.

## Source register

All sources were read on 2026-12-30. Facts and numbers only, in our own form. No text, table or figure is reproduced.

| # | Source | Locator | Licence or reuse terms |
| --- | --- | --- | --- |
| 1 | US EPA (2021), [Final Risk Evaluation for C.I. Pigment Violet 29](https://www.epa.gov/sites/default/files/2021-01/documents/1_final_risk_evaluation_for_c.i._pigment_violet_29.pdf), EPA 740-R-18-015 | Tables 1-1 and 1-2 (pp. 20, 22); pp. 21, 25, 26, 28, 48, 50, 55 | US government work (17 USC 105). Third-party material quoted in it, such as its reaction figure, is not covered and not used. |
| 2 | [US4588814A](https://patents.google.com/patent/US4588814A/en), Hoechst, batch fusion | Examples 1–7, unpaginated HTML | Public patent document. No open licence stated, facts only. |
| 3 | [US6372910B1](https://patents.google.com/patent/US6372910B1/en), Sun Chemical, naphthalimide | Examples 1–5 and 7, unpaginated HTML | As [2]. |
| 4 | [US1844392A](https://patents.google.com/patent/US1844392A/en), Selden, acenaphthene oxidation | Example 1, unpaginated HTML. Machine-read text drops the dashes, so 80–90% and 380–410 °C are our reading. | As [2]. |
| 5 | [EP0525538B1](https://patents.google.com/patent/EP0525538B1/en), Bayer, continuous fusion | Examples 1–13, unpaginated HTML | As [2]. |
| 6 | US EPA, [PV29 proposed rule, document 2024-30931](https://public-inspection.federalregister.gov/2024-30931.pdf), Federal Register, 14 January 2025 | PDF pp. 10, 22–24 of the public inspection copy | US government work (17 USC 105). |
| 7 | [US4286094A](https://patents.google.com/patent/US4286094A/en), BASF, pigment finishing | Example 1, unpaginated HTML | As [2]. |
| 8 | US EPA (2022), [Final Revised Unreasonable Risk Determination for PV29](https://www.epa.gov/system/files/documents/2022-09/PV29%20Final%20Revised%20Unreasonable%20Risk%20Determination%20EPA-HQ-OPPT-2016-0725-0092.pdf) | Section 5, opening paragraphs | US government work (17 USC 105). |

**Read record only.** The issue names the Ullmann chapters
[Naphthalimide Dyes and Pigments](https://doi.org/10.1002/14356007.a17_059) and
[Carboxylic Acids, Aromatic](https://doi.org/10.1002/14356007.a05_249). They were not opened for this brief and supply
no value here. The issue's scope notes guided the choice of candidates. Reading patents here is no assessment of
freedom to operate.
