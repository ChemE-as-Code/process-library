---
stage: design-brief/v1
issue: 1142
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
    document: 1142-phenol.md
    issue: 1142
    author: claude
  sha256: d35f6a5aa81c4afb75aa9834a3f16b26b4a409368fe02c2f3f4191b114d13c2b
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Product sets 1,000 kg of phenol counted as 100%. Reference capacity is 200 kt/a over
          8,000 h/a, 25 t/h, taken from acetone-1.
      feeds:
        state: present
        evidence: Boundary lists cumene, air, hydrogen, sulfuric acid, caustic soda and water. The balance
          takes 1,326.7 kg of cumene and 359.1 kg of reacted oxygen per tonne, before acid and caustic.
      product_grade_state:
        state: present
        evidence: Product table sets molten phenol of at least 99.6 wt%, at most 0.03 wt% water and at
          most 20 APHA, at 60 °C and 300 kPa(a). Carbonyl limits are OPEN.
      route:
        state: present
        evidence: Routes selects cumene oxidation, vacuum concentration, two-stage acid cleavage, distillation
          and hydrogenation of alpha-methylstyrene back to cumene.
      boundary:
        state: present
        evidence: Boundary runs from cumene to molten phenol and acetone, with phenol recovery from wastewater
          inside. Cumene production, storage, steam raising and tar burning are outside.
      assumptions:
        state: present
        evidence: Assumptions behind the calculated streams marks reacted cumene, oxygen, water, methanol
          and hydrogen as ASSUMED, each with what it leaves out.
      comparison:
        state: present
        evidence: Cumene use of 1,321 to 1,327 kg/t is set beside 1,329 in acetone-1, 1,318 stated in
          the patent and 1,310 to 1,380 in the European reference document.
      target:
        state: present
        evidence: 'Next step names a sourced inventory for acetone-1: yields as a range, two cleavage
          stages, an acid check, a thermal oxidiser and phenol recovery. It changes an existing process,
          not a new one.'
    consistency:
      confirmed: true
      evidence: Ran the calculation in the brief. It returns both feed bases (1,326.7 and 1,321.3 kg cumene/t,
        residuals +2.9 and -3.9), the other three examples, spent air of 1,242 Nm³/t, 11 to 17 kg/h of
        acid and 149 kt/a of library demand. All agree. Flows and decisions quoted from acetone-1 and
        the consumer processes match their files. The 0.36% feed discrepancy is stated, not hidden.
    sources:
      confirmed: false
      evidence: '[4] supports the 1993 capacities for Philadelphia and Kalama. [5] supports 680, 650 and
        540 kt/a and [6] the postponed Antwerp restart. [10] supports burning phenol residue in two boilers.
        [12] supports 383 kt at Theodore in 2023 and the national range. Library entries [13] to [20]
        hold. Not read: [1] (temporary page and archive banner), [2] and [8] patents (rate limit), [3]
        data sheet (403), [7] annual report (robots rule), [9] EU decision (empty response). [1] and [2]
        carry the route, ranges and whole balance.'
    open:
    - 'The brief recommends no separate phenol entry and closing #1142 against acetone-1 once a maintainer
      agrees. Needed: that decision. If agreed, the work is a revision of acetone-1 and not a new process
      scope.'
    - 'Sources not reachable: [2] US 6,225,513 (rate limit) carries the mass balance, tar, steam and acid
      dose; [1] the EU reference document (temporary page, archive banner only) the routes, plant list,
      conditions, ranges and energy; [8] US 4,358,618 (rate limit) the two-stage cleavage; [3] data sheet
      (403) the 99.6% grade; [9] EU decision (empty response) the emission levels and required units;
      [7] annual report (robots rule) current Frankford products. Needed: a reading of each, with [2]
      and [1] first.'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Phenol purification columns, polishing step and impurity limits.
    - Steam and electricity of one named plant, since published totals differ by a factor of two to three.
    - A second independent plant balance, reaction heats in the liquid phase and a hazard study of the
      hydroperoxide.
---
# Phenol from cumene, with acetone as co-product

**Unreviewed discovery brief** for
[#1142](https://github.com/ChemE-as-Code/process-library/issues/1142) under tracker
[#174](https://github.com/ChemE-as-Code/process-library/issues/174). Priority P3. No process ID is
reserved. Calculation maturity and review: **not assessed**.

**Recommendation: do not open a separate phenol entry.**
[`acetone-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/acetone-1/DESIGN.md) already is the phenol
plant. It makes 200 kt/a of phenol, and four library processes take their phenol from it. The next step is to replace its assumed
yields with the sourced ones below, as a range from one patent, not as validated plant yields.

What the evidence supports:

- **Route: confirmed.** Seven of the eight European phenol producers listed by the European Commission oxidise cumene [1, Table 8.1].
- **Mass balance: usable for a concept model.** A patent example gives all main streams of a 25 t/h plant [2]. The patent gives the feed to
  cleavage in two ways that differ by 0.36%. Our balance is open by +2.9 kg/t on one and −3.9 kg/t on the other. **The choice alone moves
  cumene use by 5 kg/t, so the small residual does not confirm the yields.**
- **`acetone-1` agrees with it.** Its assumed cumene use is 1,329 kg/t [13]; the patent feeds give 1,321–1,327 kg/t. Tar is 47 [13] against 44 kg/t. This is agreement
  between a model and one patent example, not a validation.
- **Steam: uncertain by a factor of 2 to 3.** Published totals run from 2.3–2.8 to 6.3 t/t.
- **Purification of the phenol: OPEN.** We found no open stream data for the last columns or the polishing step.

Numbers in brackets point to the [sources](#sources); "10:36" means column 10, line 36 of a patent. *Calculated* values come from
the [script](#calculation), **ASSUMED** marks our own choices, and **OPEN** marks a gap. t is a metric tonne.

| Short name | Compound | Formula |
|---|---|---|
| CHP | Cumene hydroperoxide | C₉H₁₂O₂ |
| DMBA | Dimethylbenzyl alcohol; the patent calls it DMPC | C₉H₁₂O |
| AMS | Alpha-methylstyrene | C₉H₁₀ |
| ACP | Acetophenone | C₈H₈O |
| DCP | Dicumyl peroxide | C₁₈H₂₂O₂ |

## Product

**Functional unit: 1,000 kg of phenol (counted as 100%) in molten product at the plant gate.** Acetone is a co-product.

| Property | Target | Basis |
|---|---|---|
| Phenol | At least 99.6 wt% | AdvanSix high-purity grade, "Product specifications" table [3]. The sheet's small print calls its values typical, not binding |
| Water | At most 0.03 wt% at loading | The same |
| Solidification point | At least 40.6 °C | The same |
| Colour, molten | At most 20 APHA | The same |
| State | Liquid, 60 °C, 300 kPa(a) | As `acetone-1` delivers it [14, stream S24; a simulation result, not a specification] |
| Limits on carbonyls and 2-methylbenzofuran | **OPEN** | They matter for bisphenol A. The EU document names the second as an impurity [1, p. 407] but gives no limit |

**Reference capacity: 200 kt/a over 8,000 h/a, 25 t/h** (**ASSUMED**, the basis of `acetone-1` [15, D-002]). It lies in the range of the European
cumene-route plants, 185 to 680 kt/a [1, Table 8.1]. The patent example makes 25.5 t/h, so no scale-up is needed.

## Routes and industrial evidence

| Route | Status | Decision |
|---|---|---|
| **Cumene oxidation and acid cleavage** | Most used worldwide and predominant in Europe [1, p. 396] | **Reference** |
| Toluene through benzoic acid | No longer commercial, according to the EU document [1, p. 396]. Kalama, Washington, was listed at 32 kt/a in 1993 [4, Table 5-6] | Named variant |
| Direct oxidation of benzene | Not yet used commercially in 2017 [1, p. 396] | Named variant |
| Coal tar | 10 kt/a at Castrop-Rauxel [1, Table 8.1] | Named variant |
| Benzene sulfonation, chlorobenzene hydrolysis | No longer used in Europe [1, p. 396] | Not considered |

**Plants on the cumene route**

| Site | Phenol, kt/a | Note |
|---|---:|---|
| INEOS, Antwerp (Doel), Belgium | 680 | [1, Table 8.1; 5]. **Not running:** INEOS postponed the planned 2027 restart in June 2026 [6] |
| INEOS, Gladbeck, Germany | 650 | [1, Table 8.1; 5] |
| INEOS, Mobile (Theodore), USA | Over 540 | [5]. **It reported making 383 kt in 2023** [12, *Manufacture-Import Information*] |
| AdvanSix, Frankford (Philadelphia), USA | 367 in 1993 | Then Allied-Signal [4, Table 5-6]. It still makes phenol, acetone and AMS from cumene [7]. Present capacity **OPEN** |

**US market:** 1,134 to 1,814 kt/a in each year from 2020 to 2023, manufacture and imports together [12, *Nationally Aggregated Production
Volumes*; converted from 2.5–4.0 billion lb]. This file does not name the route.

## Boundary

**Inside**

1. **Oxidation.** Air and cumene react in bubble columns in series at 80–120 °C and up to about 700 kPa, for 4 to 20 hours [1, p. 397].
   By-products are DMBA, ACP and methanol. Spent air passes condensers, activated carbon and a
   regenerative thermal oxidiser, which the EU conclusions ask for on this gas [9, BAT 57].
2. **Concentration.** Vacuum flashing raises CHP from 17–30% to 65–85% [1, p. 398]. The cumene goes back.
3. **Cleavage in two stages** with a little sulfuric acid. The first splits CHP below 90 °C. The second, at 120–150 °C, turns DMBA and DCP
   into AMS [8, claim 1 and Tables I and II].
4. **Neutralisation** with caustic soda or sodium phenate, and separation of the sodium sulfate brine.
5. **Distillation:** crude and finished acetone, a cumene and AMS cut, phenol, tar.
6. **Hydrogenation of AMS** back to cumene.
7. **Phenol recovery from wastewater** by extraction and stripping. It is a best available technique in the EU [9, BAT 59].

**Entering:** cumene, air, hydrogen, sulfuric acid, caustic soda, process water, utilities.

**Leaving:** molten phenol; acetone; tar with acetophenone; brine and other wastewater; spent air; small vents; spent carbon, resin and catalyst.

**Outside:** cumene production, storage, steam raising, burning of the tar, final wastewater treatment.

### By-products

| By-product | Amount, kg/t phenol | Reference fate | Alternative |
|---|---:|---|---|
| AMS | 63 | Hydrogenated to cumene | Purified and sold, as AdvanSix does [7]. Cumene use then rises by 65 kg/t |
| Acetophenone | 16 in the cleavage feed | Leaves with the tar | Recovered as a product, or burnt [1, p. 411] |
| Tar | 44 | Burnt for heat | Cracked to recover feedstock [1, p. 410] |
| Methanol | 4 (*calculated*) | Leaves with water and vents | |

**The tar fate has a named example.** The Frankford air permit lets Boilers 1 and 2 burn natural gas and "waste phenol residue" [10, condition 2.A].
EU conclusions accept both recovery and use as fuel [9, BAT 60]. The range across plants is wide: 20 to 200 kg/t [1, p. 410].

## Mass balance

**Basis: Example 1 of US 6,225,513** [2, 10:34 to 12:18]. It is the patent's comparison case and stands for conventional practice: 82% CHP to cleavage,
DCP cleavage at 90–100 °C. The later examples describe the improved process.
The boundary above has the hotter second stage, 120–150 °C. Its AMS yield should be higher and its tar lower, as Examples 2 to 4 show, so
this balance probably overstates cumene use for that design. It is not an upper bound.

### Which feed to cleavage

The patent's table for the concentrate [2, 10:53–60] does not agree with itself:

| kg/h | Component flows, as printed (**basis A, used here**) | Printed wt% × 50,502 (**basis B**) | A − B |
|---|---:|---:|---:|
| Cumene | 6,218.4 | 6,216.8 | 1.6 |
| CHP | 41,531.4 | 41,361.1 | **170.3** |
| DMBA | 2,376.2 | 2,373.6 | 2.6 |
| ACP | 404.4 | 404.0 | 0.4 |
| DCP | 151.7 | 151.5 | 0.2 |
| **Sum** | **50,682.1** | 50,507.1 | 175.0 |
| **Total stated in the patent** | **50,502** | 50,502 | |

- **The component flows add up to 50.6821 t/h, but the patent states 50.502 t/h.** The gap is 180.1 kg/h, or 0.36%. (The printed percentages add up
  to 100.01, hence the 5 kg/h in basis B.) In Examples 2 to 4 the flows add up exactly to the stated totals.
- **Nearly all of the gap is in the CHP.** A misprint in the CHP flow or in the total would explain it. The patent does not say which is right: **OPEN**.

| Result, *calculated* | Basis A | Basis B |
|---|---:|---:|
| Reacted cumene that became CHP (the patent says 92.7%) | 92.56% | 92.54% |
| Phenol, share of the maximum from CHP and DCP | 98.97% | 99.38% |
| Acetone, share of the same maximum | 99.92% | **100.33%** |
| Reacted cumene that became phenol | 91.80% | 92.15% |
| Gross cumene, kg/t | 1,391.2 | 1,385.9 |
| Net cumene, kg/t (the patent says 1,318) | 1,326.7 | 1,321.3 |
| Open residual, kg/t | +2.9 | −3.9 |

**We use basis A** for two reasons. It takes the printed flows without rescaling them. And basis B gives more acetone than the peroxides can form.
That excess is only 0.33%, and the patent gives no accuracy for its figures, so **the choice is a judgement, not a proof**. Basis B is closer to the stated
cumene use. Every result below is on basis A; read cumene use as 1,321–1,327 kg/t.

### Stoichiometric minimum

C₉H₁₂ + O₂ → C₉H₁₂O₂ → C₆H₆O + C₃H₆O

- **Cumene: 1 kmol per kmol, or 1,277 kg per tonne of phenol** (120.19 / 94.11).
- **Acetone: 617 kg per tonne of phenol** (58.08 / 94.11). The work plan on the issue says 0.613; the molar masses give 0.617.

### From the minimum to real cumene use

| Step | Factor | Cumene, kg/t phenol |
|---|---|---:|
| 1. Stoichiometric minimum | | 1,277 |
| 2. Only 92.6% of the reacted cumene becomes CHP; the rest becomes DMBA, ACP and DCP | ÷ 0.9256 | 1,380 |
| 3. Phenol lost in cleavage, less a little gained from DCP | ÷ 0.9918 | 1,391 |
| **Gross use, before any AMS is returned** | | **1,391** |
| 4. AMS returned as cumene, 63.4 kg × 120.19 / 118.18 | − 64.5 | |
| **Net use per tonne of contained phenol** | | **1,327** |
| 5. Per tonne of product at the minimum assay of 99.6% | × 0.996 | 1,321 |

- **Overall, 91.8% of the reacted cumene becomes phenol** (mol/mol).
- **Gross and net must not be mixed.** A plant that sells its AMS needs the gross figure. Full hydrogenation of the AMS is **ASSUMED**.
- **The patent states 1,318 kg/t,** 9 kg below our net value on basis A and 3 kg below basis B. The feed discrepancy can explain up to 5 kg of it; the rest is **OPEN**. The EU range is 1,310–1,380 kg/t [1, p. 408].
- **Tar cracking is left out.** With it, the patent states 1,313 kg/t for Example 1 [2, 12:15–18].

### Balance

| In | kg | Out | kg |
|---|---:|---|---:|
| Fresh cumene | 1,326.7 | **Phenol** | **1,000.0** |
| Oxygen reacted (**ASSUMED** chemistry) | 359.1 | **Acetone** | **623.1** |
| Hydrogen for AMS (**ASSUMED** complete) | 1.1 | Tar, with acetophenone | 44.0 |
| | | Water of reaction (**ASSUMED** chemistry) | 12.7 |
| | | Methanol (**ASSUMED** chemistry) | 4.2 |
| | | **Open residual** | **2.9** |
| **Total** | **1,686.9** | **Total** | **1,686.9** |

- **Taken from the patent:** phenol, acetone, AMS, tar and the feed to cleavage. **Calculated by us:** cumene, oxygen, hydrogen, water and methanol.
- **A small residual is weak evidence.** It changes sign with the feed basis, and four of its terms rest on the assumptions below.
- **The residual is not forced to zero.** Hydroxyacetone and mesityl oxide, 1,500 and 300 ppm in the cleavage product [2, 11:42–52], are two candidates.
- **Not in the table:** excess air, acid, caustic, wash water, vents, and losses in distillation.
- **Acetone exceeds 617 kg/t** because more phenol than acetone is lost. It is 99.9% of the maximum from the peroxides. The patent figure is for the
  cleavage product; expect less after distillation.

### Assumptions behind the calculated streams

None of these streams is measured in the patent. All rows are **ASSUMED**.

| Stream | Rule used, in kmol | What it leaves out |
|---|---|---|
| Cumene reacted | CHP + DMBA + ACP + 2 DCP in the feed to cleavage | Cumene lost to the vent, to acids or to other products. These would raise cumene use |
| Oxygen, 359.1 kg/t | 1 per CHP, ½ per DMBA, 1 per ACP, 1½ per DCP | Organic acids, methyl hydroperoxide and methane, which the EU document reports [1, pp. 397, 401]. Acids and methyl hydroperoxide would raise oxygen use |
| Water, 12.7 kg/t | 1 per DMBA, 1 per DCP formed | All DMBA is taken to lose its water. The product still holds 0.34 wt% of it [2, 11:42–52], so water is about 0.9 kg/t lower (*calculated*, with the product flow **ASSUMED** equal to 50,502 kg/h). Water made in oxidation by side reactions is not counted |
| Methanol, 4.2 kg/t | 1 per ACP | All ACP is taken to come from CHP with methanol as partner. Part of the methanol may leave as methyl hydroperoxide, methane or acids |
| Hydrogen, 1.1 kg/t | 1 per AMS | Conversion is taken as complete, without vent loss |
| Acetone, 623.1 kg/t | The patent's figure | Taken as net product, without the 6,025 kg/h that circulates for dilution [2, 11:14–16] |

**Oxygen, water and methanol are therefore estimates.** Do not use them as measured flows, for example to size the vent or the wastewater unit.

### Checks

| Check | Result |
|---|---|
| AMS yield from DMBA and DCP | 75.9% *calculated*; the patent says 76% |
| Tar from the losses: AMS 20 + ACP 16 + phenol 10 | 46 kg/t *calculated*; the patent says 44 |
| Spent air at 5 vol% oxygen | 1,242 Nm³/t *calculated*, dry, with air as 21% oxygen and 22.414 m³/kmol (**ASSUMED**); the EU range is 1,000–1,500 [1, p. 402] |

The tar check suggests that **the tar figure includes the acetophenone**.

**Other examples in the patent** [2, 12:20 to 16:60]:

| | Example 1 | Example 2 | Example 3 | Example 4 |
|---|---:|---:|---:|---:|
| Sum of component flows, t/h | 50.6821 | 63.0000 | 61.3140 | 55.9360 |
| Total stated, t/h | 50.502 | 63 | 61.314 | 55.936 |
| CHP to cleavage, wt% | 81.9 | 65.7 | 67.5 | 73.9 |
| Second-stage temperature, °C | 90–100 | 168 | 160 | 151 |
| AMS yield, % | 76 | 90.6 | 90.3 | 88.6 |
| Tar, kg/t | 44 | 24.4 | 25.4 | 28.1 |
| Net cumene, stated, kg/t | 1,318 | 1,300 | 1,301 | 1,303 |
| Net cumene, *calculated*, kg/t | 1,327 (basis B: 1,321) | 1,302 | 1,303 | 1,306 |
| Open residual, kg/t | +2.9 (basis B: −3.9) | −0.1 | −0.2 | −0.2 |

**Two more cautions:**

- Examples 2 to 4 close almost perfectly. Measured plant data rarely do, so **these figures may be partly calculated by the authors**.
- In Example 1 the oxidation product carries 54.9 t/h of CHP but the concentrate only 41.5 t/h. The stated loss does not explain this.
  We use only the concentrate and the oxidation product's composition, not its flow.

### Flows at 200 kt/a

| Stream | Per tonne of phenol | Per year |
|---|---:|---:|
| Fresh cumene | 1,327 kg | 265 kt |
| Acetone | 623 kg | 125 kt |
| Tar | 44 kg | 8.8 kt |
| Hydrogen, reacted | 1.1 kg | 0.22 kt |
| Oxidation product at 26.7% CHP | 6.1 t | |
| Cumene evaporated in concentration | 4.1 t | |

The last two rows are *calculated* and neglect CHP lost in concentration. **The cumene loop is about three times the fresh feed.** It drives much of the steam use.

## Energy

| Source | Steam, t/t phenol | Electricity, kWh/t |
|---|---:|---:|
| EU document, first data set [1, Table 8.5] | 1.9 at 18 bar plus 0.4–0.9 at 5 bar | 190 |
| EU document, second data set [1, Table 8.5] | 6.32 | 326 |
| Patent, Example 1: concentration 1.12, cleavage 0.07, acetone and AMS separation 2.9 [2, 12:10–14] | 4.1, **without phenol purification** | Not given |

- `acetone-1` uses the first data set, the lowest of the three. It rejects the second as a less integrated plant (its decision D-011) [15].
- **The patent case speaks against the low figure:** it needs 4.1 t/t before the phenol is purified. It describes older practice, so it does not
  settle the question. The right figure for a modern plant stays **OPEN**.
- **Reaction heat and heat recovery: OPEN.** Both reactions release heat. `acetone-1` states that its
  cooling duty for the oxidisers is probably about 30% too low [15, D-011].

## What to change in acetone-1

The yields come from **one patent example with an unresolved feed discrepancy**. Use them as a sourced base case with the range shown, and
keep the present values as a sensitivity case. Values of `acetone-1` are from [13] (flows) and [15] (decisions).

| Item | `acetone-1` now | Evidence here | Action |
|---|---|---|---|
| Cumene, kg/t phenol | 1,329, from **ASSUMED** selectivities [15, D-004] | 1,321–1,327 *calculated*; 1,318 stated | Cite Example 1 with this range; the present value need not change |
| Tar, kg/t | 47 | 44 stated | The same |
| Acetone, kg/t | 627 | 623 before distillation | Add the missing acetone losses |
| CHP selectivity | 94% [15, D-004] | 92.5–92.6% *calculated* after concentration; 92.7% stated | Use as base case, keep 94% as sensitivity, and recalculate the by-product split |
| Sulfuric acid | 102 kg/h | 11–17 kg/h *calculated* from 200–300 ppm [2, 11:2–4], counted on concentrate (50,502 kg/h) plus added acetone | Check; acid, caustic and salt may be several times too high |
| Cleavage | One lumped reactor [15, D-005] | Two stages at different temperatures | Split it |
| Thermal oxidiser on the spent air | Not modelled [15, I-04] | Best available technique [9, BAT 57] | Add it |
| Phenol recovery from wastewater | Not modelled [15, D-008] | Best available technique [9, BAT 59] | Add it |
| Phenol purity | 100% in the model [15, D-009] | At least 99.6% | Add a purification step with sourced impurities |

## Library links

| Entry | Relation | Interface |
|---|---|---|
| [`cumene-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/cumene-1/DESIGN.md) | **Feed** | 99.97 wt% cumene, 272 kt/a [16]. Covers the 265 kt/a needed here. Already linked |
| `acetone-1` | **The phenol plant itself** | Phenol 25.0 t/h, acetone 15.7 t/h [13]. One dataset, shared between the two by mass |
| [`cyclohexanone-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/cyclohexanone-1/DESIGN.md) | Direct consumer | 86.5 kt/a of molten phenol [17] |
| [`bisphenol-a-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/bisphenol-a-1/DESIGN.md) | Direct consumer of both products | 60.3 kt/a of phenol and 18.5 kt/a of acetone [18] |
| `polycarbonate-1` | Direct consumer | 1.6 kt/a, as chain terminator [19] |
| `salicylic-acid-1` | Direct consumer | 0.7 kt/a [20] |
| `4-hydroxybenzoic-acid-1` | Future consumer | A design brief that names `acetone-1` as its phenol supplier. No dataset yet |
| [`caprolactam-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/caprolactam-1/DESIGN.md) | **Indirect** | Takes cyclohexanone from `cyclohexanone-1`, not phenol |
| [`ortho-phenylphenol-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/ortho-phenylphenol-1/DESIGN.md) | **Indirect** | Also starts from cyclohexanone |
| `hydroquinone-1` | **Does not exist** | [Brief #1036](1036-hydroquinone.md) selects diisopropylbenzene as feed. Phenol is only its second case |
| `4-aminophenol-1` | **Not a consumer** | Starts from nitrobenzene, although the issue thread lists it |

**The four direct consumers with a dataset need 149 kt/a, or 75% of the output** (*calculated* from [13] and [17] to [20]). One 200 kt/a plant is enough for the library.

**Allocation matters for all of them.** `acetone-1` splits its burdens by mass [15, D-014], about 61% to phenol and 39% to acetone (*calculated* from the flows in [13]). A second phenol entry
would need the same split and would risk counting the plant twice.

## Emissions and hazards

**Hazards are not assessed.** These points must go into a hazard study.

- **CHP can decompose in a runaway.** Vacuum concentration keeps it cool for this reason [1, p. 410]. Loss of cooling and long hold-up need study.
- **Unreacted CHP** must not reach the hot second stage in quantity. The first two steps of one patent bring it to 0.4% or less [8, claim 1].
- **Oxygen in the spent air** has to stay low and is monitored [1, p. 398].
- **Spent air:** the emission levels tied to best available techniques are 5–30 mg/Nm³ of total volatile
  organics and below 1 mg/Nm³ of benzene [9, Table 7.1].
- **Fugitive organics:** 0.02–0.06 kg/t [1, p. 404].
- **Wastewater** from neutralisation holds 1–2% phenol before recovery [1, p. 407]. Peroxides must be destroyed first [9, BAT 58].

## Open points

1. **Phenol purification:** columns, polishing step, impurity limits, steam.
2. **Steam and electricity** of one named plant with known output.
3. **Example 1:** which concentrate flow is right, 50.6821 or 50.502 t/h, and the 3 to 9 kg/t gap between stated and calculated cumene.
4. **Measured plant yields.** The patent figures may be partly calculated, and all come from one source.
5. **Tar composition and heating value,** and how much acetophenone can be recovered.
6. **Acid and caustic use.** The 200–300 ppm needs a second source.
7. **Wastewater volume** per tonne. The EU figure of 1–4 t/t is total water use, including cooling water make-up [1, p. 410].
8. **Reaction heats** in the liquid phase.
9. **Present capacity** at Frankford.

## Next step and priority

**Next bounded deliverable: a sourced inventory for `acetone-1`,** not a new block diagram. It covers the table
[above](#what-to-change-in-acetone-1): yields from Example 1 as a range, two cleavage stages, the acid check, the thermal oxidiser and phenol recovery. The dataset is then rebuilt and the
effect on the four consumers reported.

**Priority: keep P3 and close #1142 against `acetone-1`** once a maintainer agrees. The product is covered and linked, and the main yields hardly move.
The gain is a sourced range in place of assumed yields. A second, independent plant balance is needed before the yields can be called confirmed. Point 1 deserves a higher priority only if bisphenol A quality is to be modelled.

## Calculation

```python
# uv run --no-project --with chemicals==1.5.2 python phenol.py
from chemicals.elements import molecular_weight, simple_formula_parser
M = {k: molecular_weight(simple_formula_parser(f)) for k, f in dict(
    cumene="C9H12", CHP="C9H12O2", DMPC="C9H12O", ACP="C8H8O", DCP="C18H22O2", phenol="C6H6O",
    acetone="C3H6O", AMS="C9H10", water="H2O", O2="O2", H2="H2", methanol="CH4O").items()}
print("stoichiometry, kg/t phenol: cumene", 1e3 * M["cumene"] / M["phenol"], "acetone", 1e3 * M["acetone"] / M["phenol"])
#     CHP, DMPC, ACP, DCP fed to cleavage; phenol, acetone, AMS made, kg/h; tar, stated cumene use, kg/t phenol
# basis A: printed flows (sum 50,682.1 kg/h); basis B: printed wt% x the stated 50,502 kg/h
F, WT = 50502, (.819, .047, .008, .003)
print("Example 1: sum of flows, kg/h", 6218.4 + 41531.4 + 2376.2 + 404.4 + 151.7, "basis B", [F * x for x in (.1231, *WT)])
EX = {1: (41531.4, 2376.2, 404.4, 151.7, 25470.4, 15869.4, 1616, 44, 1318),
      "1, basis B": (*(F * x for x in WT), 25470.4, 15869.4, 1616, 44, 1318),
      2: (41378.4, 2217.6, 371.7, 132.3, 25573.6, 15817.5, 1794, 24.4, 1300),
      3: (41368.6, 2262.5, 380.1, 134.9, 25564.5, 15812.2, 1825, 25.4, 1301),
      4: (41359.1, 2287.8, 391.6, 145.3, 25548.26, 15805.8, 1814, 28.1, 1303)}
for n, (chp, dmpc, acp, dcp, ph, ac, ams, tar, stated) in EX.items():
    a, b, c, d = chp / M["CHP"], dmpc / M["DMPC"], acp / M["ACP"], dcp / M["DCP"]     # kmol/h
    k, cu = 1e3 / ph, a + b + c + 2 * d                                              # per t phenol; cumene reacted
    gross, back = cu * M["cumene"] * k, ams / M["AMS"] * M["cumene"] * k
    o2 = (a + b / 2 + c + 1.5 * d) * M["O2"] * k
    h2, meoh = ams / M["AMS"] * M["H2"] * k, c * M["methanol"] * k
    water = (b + d) * M["water"] * k                      # DMPC to AMS or heavies; DCP formation
    print(f"\nExample {n}: selectivity to CHP {a / cu:.4f}, phenol per cumene {ph / M['phenol'] / cu:.4f}")
    print(" share of the maximum: phenol", ph / (a + d) / M["phenol"], "acetone", ac / (a + d) / M["acetone"],
          "AMS", ams / (b + d) / M["AMS"])
    print(" cumene gross", gross, "from AMS", back, "net", gross - back, "stated", stated)
    into, out = gross - back + o2 + h2, 1e3 + ac * k + tar + meoh + water
    print(" O2", o2, "H2", h2, "in", into, "| acetone", ac * k, "AMS", ams * k, "tar", tar, "methanol", meoh, "water", water,
          "residual", into - out)
    print(" not recovered: AMS", (b + d) * M["AMS"] * k - ams * k, "ACP", acp * k, "phenol", (a + d) * M["phenol"] * k - 1e3,
          "acetone", (a + d) * M["acetone"] * k - ac * k)
    if n == 1:
        print(" water less if 0.34 wt% DMPC remains:", .0034 * F / M["DMPC"] * M["water"] * k)
        print(" product at 99.6 %: cumene", .996 * (gross - back), "acetone", .996 * ac * k)
        print(" kt/a at 200 kt/a: cumene", .2 * (gross - back), "acetone", .2 * ac * k, "tar", .2 * tar, "O2", .2 * o2, "H2", .2 * h2)
        ox = chp / .267 * k / 1e3
        print(" t/t: oxidate at 26.7 % CHP", ox, "cumene evaporated", ox * .71536 - 6218.4 * k / 1e3)
        print(" spent air at 5 % O2, Nm3/t:", o2 / M["O2"] / (.21 / .79 - .05 / .95) / .95 * 22.414)
        print(" H2SO4 at 200, 300 ppm of concentrate + acetone, kg/h:", *[(F + 6025) * p / 1e6 for p in (200, 300)])
use = {"cyclohexanone-1": 10808.9, "bisphenol-a-1": 7541.95, "polycarbonate-1": 204.345, "salicylic-acid-1": 89.7978}
kta = {k: v * (7.92 if k == "salicylic-acid-1" else 8) / 1e3 for k, v in use.items()}     # operating hours of each entry
print("\nlibrary demand, kt/a", kta, sum(kta.values()), "share", sum(kta.values()) / (25002.7 * 8 / 1e3),
      "acetone to bisphenol-a-1", 2310.96 * 8 / 1e3, "cumene-1", 33999.6 * 8 / 1e3, "phenol mass share", 25002.7 / (25002.7 + 15717.4))
print("acetone-1, kg/t phenol: cumene", 33236.8 / 25.0027, "tar", 1165.78 / 25.0027, "acetone", .997 * 15717.4 / 25.0027, "H2", 23.968 / 25.0027,
      "acid", 102 / 25.0027)
```

The patent flows are from [2] and the library flows from [13] and [16] to [20]. Acetone from `acetone-1` is counted at its 99.7 wt% [15, D-009].

## Sources

Entries 1 to 12 are external. Entries 13 to 20 are files of this library, at the commit in the link; all of them are unreviewed models, not plant data.

Read on 2026-12-30. Facts are restated in our own words; no table, figure or text is copied. US patent text is usually free of copyright
unless it carries a notice; none was seen. Patent expiry and freedom to operate were not checked. **†** marks sources for which no open licence was found:
only single facts are cited from them. One enters the arithmetic: the 99.6% assay in step 5.

| No. | Source | Used for | Reuse terms |
|---:|---|---|---|
| 1 | European Commission, JRC, [*Best Available Techniques Reference Document for the Production of Large Volume Organic Chemicals*](https://eippcb.jrc.ec.europa.eu/sites/default/files/inline-files/JRC109279LvocBref.pdf), EUR 28882 EN, 2017. Chapter 8, printed pp. 395–411. The JRC site was down, so the [Internet Archive copy](https://web.archive.org/web/2023/https://eippcb.jrc.ec.europa.eu/sites/default/files/inline-files/JRC109279LvocBref.pdf) was read | Routes, plants, conditions, ranges, energy | Reuse with source, Commission Decision 2011/833/EU |
| 2 | Illa International and Phenolchemie, [US 6,225,513 B1](https://patents.google.com/patent/US6225513B1/en), *Process for the production of phenol and acetone from cumene*, 2001. Examples 1 to 4 checked on the page images | Mass balance, steam, acid | US patent text |
| 3 | AdvanSix, [*Phenol – High Purity Grade*](https://www.advansix.com/wp-content/uploads/2025/05/Phenol.pdf), data sheet, PDF p. 2, "Product specifications" | Product grade | † Company data sheet |
| 4 | US EPA, [*Locating and Estimating Air Emissions from Sources of Benzene*](https://www.epa.gov/sites/default/files/2020-11/documents/benzene_pt1.pdf), EPA-454/R-98-011, 1998. Section 5.4, Table 5-6, printed pp. 5-37 and 5-38; data of November 1993 | US plants in 1993 | US Government work, public domain |
| 5 | INEOS Phenol, [*Sites*](https://www.ineos.com/businesses/ineos-phenol/sites) | Plant capacities | † Company page |
| 6 | INEOS, [*Restart of INEOS Phenol plant in Antwerp in 2027 postponed*](https://www.ineos.com/news/shared-news/restart-of-ineos-phenol-plant-in-antwerp-in-2027-postponed/), 17 June 2026 | Plant status | † Press release |
| 7 | AdvanSix, [annual report for 2025](https://investors.advansix.com/~/media/Files/A/AdvanSix-IR/Annual%20Reports/asix-2025-annual-report.pdf), business section of the Form 10-K | Frankford products | † Company report |
| 8 | Allied Corporation, [US 4,358,618 A](https://patents.google.com/patent/US4358618A/en), *Decomposition of cumene oxidation product*, 1982. Tables I and II, claim 1 | Two-stage cleavage | US patent text |
| 9 | [Commission Implementing Decision (EU) 2017/2117](https://eur-lex.europa.eu/eli/dec_impl/2017/2117/oj/eng), annex, section 7, "BAT conclusions for phenol production" | EU best available techniques | EUR-Lex; reuse with source, Decision 2011/833/EU |
| 10 | City of Philadelphia, Air Management Services, [RACT Plan Approval IP16-000276](https://www.epa.gov/system/files/documents/2021-12/advansix-resins-_-chemicals-llc-_-frankford-plant.pdf), AdvanSix Frankford Plant, 5 March 2020 | Tar as boiler fuel | † City permit, published by EPA |
| 11 | Python package [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2, C. Bell and contributors | Molar masses | MIT |
| 12 | US EPA, [*2024 Chemical Data Reporting, public database*](https://www.epa.gov/system/files/other-files/2026-04/2024-cdr-public-csv-data.zip), CSV files named in the text, rows for CAS 108-95-2. 1 lb = 0.45359237 kg | US volumes and one plant's output | US Government work, public domain |
| 13 | [`acetone-1/lca/dataset.yaml`](https://github.com/ChemE-as-Code/process-library/blob/54c955daec00c886b27285f4c167204b73c9c3a0/processes/acetone-1/lca/dataset.yaml), dataset 0.2.0. `feed:CUM` (S01) 33,236.8; `feed:H2F` (S26) 23.968; `feed:ACID` (S12) 102; `product:PHENOL` (S24) 25,002.7; `product:ACETONE` (S20) 15,717.4; `product:TAR` (S25) 1,165.78 kg/h | Comparison, output, allocation shares | This library, CC BY 4.0 |
| 14 | [`acetone-1/process/flowsheet.yaml`](https://github.com/ChemE-as-Code/process-library/blob/54c955daec00c886b27285f4c167204b73c9c3a0/processes/acetone-1/process/flowsheet.yaml), stream S24: 333.266 K, 300 kPa(a) | Product state | This library, CC BY 4.0 |
| 15 | [`acetone-1/DESIGN.md`](https://github.com/ChemE-as-Code/process-library/blob/54c955daec00c886b27285f4c167204b73c9c3a0/processes/acetone-1/DESIGN.md), decisions D-002, D-004, D-005, D-008, D-009, D-011, D-014 and open item I-04 | Capacity, selectivity, energy basis, allocation, gaps | This library, CC BY 4.0 |
| 16 | [`cumene-1/lca/dataset.yaml`](https://github.com/ChemE-as-Code/process-library/blob/54c955daec00c886b27285f4c167204b73c9c3a0/processes/cumene-1/lca/dataset.yaml), dataset 0.3.0. `product:CUMENE` (S25) 33,999.6 kg/h, 8,000 h/a. Purity 99.972 wt%: [`cumene-1/DESIGN.md`](https://github.com/ChemE-as-Code/process-library/blob/54c955daec00c886b27285f4c167204b73c9c3a0/processes/cumene-1/DESIGN.md), D-011, comparison table | Cumene supply and purity | This library, CC BY 4.0 |
| 17 | [`cyclohexanone-1/lca/dataset.yaml`](https://github.com/ChemE-as-Code/process-library/blob/54c955daec00c886b27285f4c167204b73c9c3a0/processes/cyclohexanone-1/lca/dataset.yaml), dataset 0.1.1. `feed:PHF` (S01) 10,808.9 kg/h, 8,000 h/a | Phenol demand | This library, CC BY 4.0 |
| 18 | [`bisphenol-a-1/lca/dataset.yaml`](https://github.com/ChemE-as-Code/process-library/blob/54c955daec00c886b27285f4c167204b73c9c3a0/processes/bisphenol-a-1/lca/dataset.yaml), dataset 0.1.0. `feed:PH` (S1) 7,541.95 and `feed:AC` (S2) 2,310.96 kg/h, 8,000 h/a | Phenol and acetone demand | This library, CC BY 4.0 |
| 19 | [`polycarbonate-1/lca/dataset.yaml`](https://github.com/ChemE-as-Code/process-library/blob/54c955daec00c886b27285f4c167204b73c9c3a0/processes/polycarbonate-1/lca/dataset.yaml), dataset 0.1.0. `feed:PHOH` (S6) 204.345 kg/h, 8,000 h/a | Phenol demand | This library, CC BY 4.0 |
| 20 | [`salicylic-acid-1/lca/dataset.yaml`](https://github.com/ChemE-as-Code/process-library/blob/54c955daec00c886b27285f4c167204b73c9c3a0/processes/salicylic-acid-1/lca/dataset.yaml), dataset 0.1.0. `feed:PHF` (S1) 89.7978 kg/h, 7,920 h/a | Phenol demand | This library, CC BY 4.0 |

**Set aside, no values used.** The ELCD, ProBas and Carbon Minds listings named in the issue are leads, not data, and were not opened. The Ullmann article
was not opened; the issue thread carries a summary, and no number here comes from it.
