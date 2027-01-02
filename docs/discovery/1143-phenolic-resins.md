---
stage: design-brief/v1
issue: 1143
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
    document: 1143-phenolic-resins.md
    issue: 1143
    author: claude
  sha256: 7e9f1d61667b0848523eb21f35b0138235676bfa7fc11e897270e4e7a6c46731
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Routes section sets 15 kt/a over 8,000 h/a (ASSUMED), from two reactors of 33.4 m³ making
          14.9 t per batch in a 16 h cycle; the functional unit is 1,000 kg of flakes.
      feeds:
        state: present
        evidence: 'Mass balance per tonne: 1,047.6 kg of phenol charged, 909.5 kg fresh with recovery,
          249.5 kg of formaldehyde as 40% formalin and 10.5 kg of oxalic acid. Feeds are mapped to library
          producers.'
      product_grade_state:
        state: present
        evidence: Solid novolac flakes at the gate without hardener, formaldehyde to phenol 0.746, 0.4
          wt% free phenol, molecular weight 3,600. Softening point, free formaldehyde and water are OPEN.
      route:
        state: present
        evidence: Routes table selects batch novolac with oxalic acid at 100 °C, atmospheric dewatering
          to 130 °C and vacuum phenol stripping to 180 °C; resol and resorcinol resins are variants.
      boundary:
        state: present
        evidence: Boundary has seven inside steps from charging to flaking, phenol recovery and collection
          of vents and wastewater; feed making, steam, treatment units and moulding compounds are outside.
      assumptions:
        state: present
        evidence: 'ASSUMED: 98% of formaldehyde bound as bridges, anhydrous oxalic acid fully broken down,
          formalin without methanol, dry flakes, 95% phenol recovery, reactor fill and cycle time.'
      comparison:
        state: present
        evidence: 'Against the library''s moulding-compound estimate: 907 kg phenol and 232 kg formaldehyde
          per tonne of novolac there, 909 and 250 kg here, the match depending on the assumed 95% phenol
          recovery.'
      target:
        state: present
        evidence: 'Priority calls the recipe good enough for a concept model and gives a runnable balance
          script. Thin: no diagram or stream table is named, and the open points are data requests.'
    consistency:
      confirmed: true
      evidence: 'Ran the printed script and compared every case: 1,681.9 kg in and out, 145.4 kg phenol
        distilled, 523.1 kg water, 909.5 kg fresh phenol, 1,621 MJ needed and 716 MJ released, all sensitivity
        rows and the 1% yield case. Also recomputed the four conversions of 95.2-99.7%, the 0.746 and
        0.889 ratios, 8.4 wt% phenol solubility, batch size and capacity, feed demand at 15 kt/a and oxygen
        demand. Library capacities and both screening entries match. All agree within rounding.'
    sources:
      confirmed: false
      evidence: 'Confirmed: [2] kettle 5 with sulfuric or oxalic acid, flaker, crusher, grinder, incinerated
        wastewater and oxidiser; [3] reactors of 8,836 and 8,835 US gallons, flakers, hexamine station,
        phenol distillate decanter and extraction column with butyl acetate equipment; [12] latent heats,
        recalculated with the packages; [13] the 1997 explosion and six further incidents; [14] seven
        deaths and 37 injured. Not read: patents [1], [4] to [8], [10] and [18] (HTTP 429); [9], where
        the page describes the data but shows no solubility value; [11], abstract page only; [15] to [17]
        (robots.txt excludes them).'
    open:
    - 'Sources still to be read: [1] carries the recipe, resin yield, product properties and conditions;
      [4] to [8] and [10] the grade range, hardener and variants; [18] the leftover formaldehyde behind
      the 98% (all HTTP 429, host rate limit); [9] the 1.72 mol% phenol solubility (landing page without
      values); [11] reaction heat and heat capacity (abstract page only); [15] to [17] US exposure and
      vent limits (robots.txt excludes the pages). Needed: a reading of each cited passage, [1] first
      because the balance rests on it.'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - A plant batch record with distillate mass and phenol content, metered steam and power, and the real
      phenol recovery, before energy or emission results are published.
    - Softening point, free phenol and water agreed with one user of the resin.
    - Reaction heat at this ratio, relief design, dust explosion and the hazard study.
---
# Phenolic resins: solid novolac with oxalic acid

**Unreviewed discovery brief** for
[#1143](https://github.com/ChemE-as-Code/process-library/issues/1143) under tracker
[#174](https://github.com/ChemE-as-Code/process-library/issues/174). Priority P3. No process ID is
reserved. Calculation maturity and review: **not assessed**.

**Recommendation: one entry for solid novolac flakes.** Excess phenol reacts with formalin in a batch
kettle at 100 °C, with oxalic acid as catalyst. Water and then unreacted phenol are distilled off, and
the molten resin is cooled and flaked. Resol and resorcinol resins are later variants.

What the evidence supports:

- **Recipe and yield: usable for screening.** A Sumitomo Bakelite patent gives charges, conditions, resin
  mass and free phenol for this conventional method [1]. It is a 50 L batch, not a plant record.
- **Route in industry: supported.** Permit documents describe the same steps at two US plants [2, 3].
- **Distillate split, phenol recovery and losses: OPEN.** The values below are calculated or assumed.
- **Metered steam and electricity: OPEN.** Only minimum heat duties are given.

Numbers in brackets point to the [sources](#sources); 11:13–25 means column 11, lines 13–25. *Calculated*
values come from the [script](#calculation), **ASSUMED** marks our own choices, and **OPEN** marks a gap.
t is a metric tonne.

## Product

**Functional unit: 1,000 kg of solid novolac flakes at the plant gate**, without hardener or packaging.

| Property | Reference product | Basis |
|---|---|---|
| Formaldehyde to phenol in the charge (F/P) | 0.746 mol/mol | Comparative Example 1 [1, Table 1] |
| Free phenol | 0.4 wt% | The same resin. The table says "unreacted monomer", by gas chromatography [1, Table 1; 13:22–23] |
| Weight-average molecular weight | 3,600 | The same resin, against polystyrene [1, Table 1; 13:18–21] |
| Free formaldehyde | **OPEN** | Taken as zero in the balance, **ASSUMED** |
| Softening point | **OPEN** for this resin | Foundry novolacs typically melt at 77–93 °C [4, 1:50–52] |
| Water in the flakes | **OPEN** | Taken as zero, **ASSUMED** |

**This is a low-phenol grade.** Novolacs for coating sand often hold about 3–7 wt% free phenol
[4, 2:31–33], because phenol keeps the melt fluid [4, 2:45–48]. The grade must be settled with the user.

**Hardener.** Novolac cures only with an added formaldehyde donor, usually hexamine
(hexamethylenetetramine) [5, 6:50–57]. The [powder variant](#powder-with-hexamine) covers it.

## Routes and evidence

| Type | Evidence | Decision |
|---|---|---|
| **Novolac, oxalic or sulfuric acid, F/P below 1** | Recipe with resin mass and free phenol [1]; two plants [2, 3] | **Selected**: the recipe gives product mass, free phenol and the dewatering steps, and matches plant practice |
| Novolac, high-ortho, zinc salt | Same patent, Comparative Example 3 [1, 11:36–12:14] | Variant |
| Resol, alkaline, F/P above 1 | 100 kg phenol recipe for mineral wool [6]; also made at both plants [2, 3] | [Variant](#resol): sold as a solution, so no dewatering |
| Resorcinol novolac | 110 g laboratory recipe [7] | [Variant](#resorcinol-novolac): no resin mass reported |

**Two plants with these steps**

| Step | Durez, Niagara Falls, USA [2, pp. 3–4] | Bakelite Synthetics, Louisville, USA [3] |
|---|---|---|
| Reaction | Kettle 5: phenol, formaldehyde and sulfuric or oxalic acid; hot oil jacket | Batch lines with condenser and distillate receiver; reactors A and B hold about 8,836 US gallons each (p. 19) |
| Solids | Belt flaker, crusher, grinder | Flakers, grinders, blenders, hexamine station (pp. 19–22) |
| Phenol recovery | Not described | Distillate decanter (p. 22); extraction and distillation columns, with butyl acetate equipment in the same unit (p. 32) |
| Wastewater | Burned in a hazardous waste incinerator | On-site treatment plant (p. 2) |
| Vents | Kettles 1–6 to a thermal oxidiser | Thermal oxidiser (p. 23) |

Neither document gives a novolac output or says how much of each resin type is made. Current operation
was not checked beyond the documents.

**Model capacity: 15 kt/a over 8,000 h/a** (**ASSUMED**), from two reactors of the Louisville size:

- 8,836 US gallons is 33.4 m³. At 70% fill and 1,070 kg/m³ (both **ASSUMED**) the charge is 25.1 t.
- 1,682 kg of charge makes 1,000 kg of resin, so one batch gives 14.9 t.
- A 16 h cycle (**ASSUMED**) allows 500 batches a year, or 7.4 kt/a per reactor.

## Boundary

**Inside**

1. **Charge** molten phenol and oxalic acid and heat to 100 °C.
2. **React.** Dose formalin over 90 minutes, then hold 60 minutes at 100 °C [1, 11:17–19].
3. **Dewater** at atmospheric pressure while heating to 130 °C [1, 11:19–21].
4. **Strip phenol** at 1.3 kPa until the melt reaches 180 °C [1, 11:21–23]. Duration: **OPEN**.
5. **Cool and flake** on a steel belt, then crush and pack [2, p. 4]. Dust goes to a filter.
6. **Recover phenol** from the distillate by decanting and extraction, as the Louisville equipment
   suggests [3, pp. 22 and 32].
7. **Collect** vents and wastewater up to the treatment units.

**No neutralisation.** The recipe names none. Another patent says oxalic acid leaves during distillation and
needs none [8, 4:56–59]. Sulfuric acid does need neutralising, and leaves salt in the
resin or the water.

**Outside:** phenol, formalin, oxalic acid and hexamine production; steam raising; treatment units;
moulding compounds, panels, abrasives and foundry use.

## Mass balance

The patent batch is 22.0 kg phenol, 13.1 kg of 40% formalin and 0.22 kg oxalic acid. It gives 21.0 kg of
resin [1, 11:13–25]. Everything is scaled by 1,000 / 21.0.

Assumptions, all **ASSUMED**:

- 98% of the formaldehyde ends up in the resin as methylene bridges; the rest leaves in the distillate.
  The [basis](#formaldehyde-conversion) is below.
- Each bridge releases one molecule of water: 2 C6H5OH + CH2O → CH2(C6H4OH)2 + H2O, and so on.
- Oxalic acid is anhydrous and breaks down fully to CO2, CO and water. Some may distil unchanged. If it is
  the dihydrate, the acid carries water too.
- Formalin is formaldehyde and water only. Its methanol content is **OPEN**.

| In | kg | Out | kg |
|---|---:|---|---:|
| Phenol | 1,047.6 | **Novolac flakes** (4.0 free phenol) | **1,000.0** |
| Formaldehyde | 249.5 | Phenol distilled off | 145.4 |
| Water in the 40% formalin | 374.3 | Formaldehyde in the distillate | 5.0 |
| Oxalic acid | 10.5 | Water distilled off | 523.1 |
| | | CO2 and CO | 8.4 |
| **Total** | **1,681.9** | **Total** | **1,681.9** |

**Residual: zero by construction.** Distilled phenol is found by difference, so closure proves nothing.
The patent weighed only the resin. If 1% more resin was really made and stayed in the vessel, distilled phenol
falls to 134 kg.

### Formaldehyde conversion

**The 98% is an ASSUMED round value, not a result of the recipe.** The patent [1] reports no formaldehyde in the
distillate. Another patent gives leftover formaldehyde for four batches [18], from which these conversions
are *calculated*:

| Batch in [18] | Leftover formaldehyde | Conversion |
|---|---|---:|
| Example 2: phenol, sulfuric acid, 125 °C, water removed during reaction | 0.12% of 607.8 g water layer, 0.01% of 209.2 g distillate; 227.9 g charged | 99.7% |
| Comparative Example 2: phenol and octylphenol, oxalic acid, 100 °C, 7 h hold | 0.1% of 946.5 g charge; 119.9 g charged | 99.2% |
| Comparative Example 3: the same with more octylphenol, 12 h hold | 0.2% of 1,089 g charge; 119.9 g charged | 98.2% |
| Comparative Example 1: nonylphenol only, oxalic acid, 100 °C, 14 h hold | 2.2% of 198 g water layer; 89.9 g charged | 95.2% |

- **Reading:** 98% lies inside this 95–99.7% range. The two middle rows assume that the percentage refers to the
  whole charge.
- **Limits:** none of these batches matches ours. Phenol reacts faster than the alkylphenols [18, description],
  which favours a higher value. Our hold is only 60 minutes, which favours a lower one.
- **Bridges only:** some formaldehyde is still bound as methylol groups after the reaction. The same patent says
  that heating during distillation turns them into bridges [18, description].
- **Effect:** going from 94% to 100% changes the fresh phenol by 5 kg ([sensitivity](#sensitivity)), but the
  formaldehyde in the distillate from 15 kg to zero. The wastewater load therefore needs a measured value.

### Water

| | kg | Basis |
|---|---:|---|
| Brought in with the formalin | 374.3 | 623.8 kg of formalin at 60% water |
| Formed by condensation | 146.7 | 0.98 × 249.5 / 30.026 × 18.015 |
| Formed from oxalic acid | 2.1 | 10.5 / 90.035 × 18.015 |
| **Removed as distillate** | **523.1** | Sum; no water is left in the resin |
| Residual | 0 | By construction |

`formaldehyde-1` supplies 50% formalin. The recipe then needs 499.0 kg of it plus 124.8 kg of dilution
water. Using it undiluted would save that water, but the
smaller charge would heat up more: 157 K instead of 145 K in the no-cooling case [below](#hazards).

### Checks

| Check | Result | Reading |
|---|---|---|
| F/P from the charges | (13.1 × 0.40 / 30.026) / (22.0 / 94.111) = 0.746 | Matches the patent's table, 0.746 [1, Table 1] |
| Unreacted phenol before stripping | (145.4 + 4.0) / 1,047.6 = 14% | Another patent gives about 10–20%, without a stated basis [4, 2:35–39] |
| Bridges per phenol ring in the resin | 0.85, or about 7 rings per linear chain | Below 1, as a soluble resin needs. A measured number-average weight is **OPEN** |
| Comparative Example 2: 14.7 kg formalin gives 23.0 kg resin [1, 11:28–31] | 57 kg phenol distilled, 6.5% unreacted | More formaldehyde leaves less phenol, as expected |

**The recipe has little room for more formaldehyde.** With 15.6 kg of formalin (F/P 0.889) the batch gelled during phenol removal
[1, 12:24–28; Table 1].

### Phenol recovery

**Decanting alone is not enough.** At 25 °C, water saturated with phenol holds 1.72 mol% phenol
[9], or 8.4 wt% (*calculated*). If the whole distillate is mixed and all 523 kg
of water sits in that layer, it keeps at most 48 kg of phenol. Decanting would then return at least 67% of the 145 kg. The effect of formaldehyde on this
solubility is not included. A patent reports 6–8 wt% phenol in the water layer of such distillates, and says the
phenol layer is usually reused [18, description].

| Recovery case | Fresh phenol, kg | Phenol to wastewater, kg |
|---|---:|---:|
| None | 1,047.6 | 145.4 |
| Decanting only, 67% | 950.2 | 48.0 |
| **Decanting and extraction, 95% (ASSUMED)** | **909.5** | **7.3** |

**The 95% is an ASSUMED design target, not a plant yield.** Its basis:

- **Lower bound, 67%:** decanting alone, from the solubility above.
- **What 95% asks of the extraction:** 48.0 kg enters with the water layer and 7.3 kg may be lost, so extraction
  must recover 85% of it (*calculated*).
- **Why that is feasible:** the design in [brief #2038](2038-phenol-water-extraction.md) extracts 99.9% of the
  phenol from a coal condensate. That would give more than 99.9% overall here, if it transferred.
- **Why not more:** the gap to 95% is our allowance for losses in the solvent columns, vents and purges. No source
  gives their size. The balance sends the whole loss to wastewater.
- **Effect:** each percentage point is worth 1.45 kg of fresh phenol. At 90% the need is 916.8 kg with 14.5 kg lost;
  at 99% it is 903.7 kg with 1.5 kg lost.

Water carried back with the recovered phenol, solvent loss and column steam are **OPEN**.

**Wastewater in the base case:** 523 kg of water with 7.3 kg phenol and 5.0 kg formaldehyde. Its
theoretical oxygen demand is 23 kg/t (*calculated*: 2.38 kg O2 per kg phenol, 1.07 per kg formaldehyde).

### Sensitivity

| Case | Fresh phenol, kg | Phenol distilled, kg | Water removed, kg | Minimum heat, GJ |
|---|---:|---:|---:|---:|
| **Base** | **909** | **145** | **523** | **1.62** |
| All formaldehyde reacts | 908 | 147 | 526 | 1.63 |
| 94% of formaldehyde reacts | 913 | 141 | 517 | 1.61 |
| Undiluted 50% formalin | 909 | 145 | 398 | 1.31 |
| F/P 0.837 (Comparative Example 2) | 903 | 57 | 536 | 1.59 |

Formaldehyde conversion hardly changes the phenol demand. Formalin strength sets the heat demand.

### Powder with hexamine

One patent cures its novolac with 10–15% hexamine [10, 7:55 and 8:8–10]; another mills about 21 parts into
100 parts of resin [5, 7:41–44]. **For 1,000 kg of powder at 12% hexamine (ASSUMED): 880 kg of flakes and
120 kg of hexamine**, ground and blended. Grinding power and dust loss are **OPEN**.

## Heat

All values are *calculated* per 1,000 kg of flakes. They are **minimum duties, not plant consumption**.

| Duty | MJ | Basis |
|---|---:|---|
| **Released** by the reaction | 716 | 8.14 kmol formaldehyde × 21 kcal/mol, an estimate from literature values for acid catalysis [11, p. 16]. The same page's highest estimate, 23.5 kcal/mol, gives 801 |
| **Needed** to warm the charge from 25 to 100 °C | 370 | 2.93 kJ/(kg K), i.e. 0.7 kcal/(kg K), given for a resol mixture [11, p. 19]; using it here is **ASSUMED** |
| **Needed** to evaporate 523 kg water | 1,180 | 2,256.5 kJ/kg at 101.325 kPa [12] |
| **Needed** to evaporate 145 kg phenol | 71 | 490 kJ/kg at 182 °C [12]; the lower pressure is ignored |
| **Total needed** | **1,621** | |

- **No credit is taken for the reaction heat.** It is released during dosing and leaves through the
  condenser. Boiling water off during dosing would use part of it.
- **Not included:** heating the melt to 180 °C, repeated reflux, vacuum steam, phenol recovery and heat losses.
- **Electricity** for stirring, vacuum, belt cooling, crushing and vent treatment: **OPEN**.

## Hazards

**Not assessed.** These points must go into a hazard study.

- **Runaway reaction.** In 1997 an 8,000-gallon phenolic resin reactor exploded in Columbus, Ohio. One worker
  died. All raw materials and catalyst had been charged at once and then heated [13, pp. 1 and 3]. EPA lists six
  more phenol-formaldehyde incidents within ten years [13, p. 2].
- **Size of the heat release.** With no cooling or boiling, 716 MJ would warm the whole charge by about 145 K
  (*calculated*). For a 14.9 t batch dosed over 90 minutes, the mean heat release is 2.0 MW. The condenser and
  relief system must be sized for this and for loss of cooling.
- **Dust explosion.** Phenolic resin dust fuelled the 2003 explosion at CTA Acoustics, Kentucky, a user of the
  powder. Seven people died and 37 were injured [14, PDF p. 11]. Flaking and grinding need
  dust control.
- **Workplace limits (USA).** Formaldehyde: 0.75 ppm over 8 h and 2 ppm over 15 minutes [15]. Phenol: 5 ppm
  over 8 h, with a skin notation [16].
- **Air rule (USA).** 40 CFR 63 subpart OOO covers phenolic resins. One compliance option for reactor batch
  vents at existing sources, for resins made without solvent, is 0.0057 kg of organic hazardous air pollutants
  per tonne of product [17, § 63.1406(a)(2)(iii)]. It is a limit, not a measured emission.

## Variants

### Resol

Qualitative only: this brief gives no resol balance. The evidence is Example 1 of a mineral wool patent
[6, 5:4–48].

- **Route:** phenol reacts with excess formalin (F/P above 1) under sodium hydroxide. The caustic is dosed at mild
  temperature, the batch is held warmer, then cooled and neutralised with sulfamic acid.
- **Grade:** a neutral aqueous binder solution for mineral wool, with 37% solids, 2.5% free formaldehyde and
  0.5% free phenol by weight. It is sold as a solution, so no water is distilled off.
- **Other grades:** plywood resols keep their alkali and need another recipe.
- **A resol entry needs its own recipe and balance.** Both are **OPEN**.

### Resorcinol novolac

Example 3 of an Indspec patent refluxes 110 g resorcinol with 48.6 g of 37% formalin for 5 hours. Water is
then distilled off at 135 °C under reduced pressure. The resin softens at 103 °C [7, 6:55–60].

- F/R is 0.60 mol/mol (*calculated*). **The resin mass is not reported**, so no balance is given.
- No acid charge is named, and no phenol is stripped.
- Mixed phenol-resorcinol wood adhesives: recipe **OPEN**. Resorcinol supply belongs to
  [#1230](https://github.com/ChemE-as-Code/process-library/issues/1230).

## Feeds and library links

| Feed | Need at 15 kt/a | Library producer | Fit |
|---|---:|---|---|
| Phenol | 13.6 kt/a | [`acetone-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/acetone-1/DESIGN.md), co-product, 200 kt/a | 7% of its output |
| Formalin, 50% | 7.5 kt/a | [`formaldehyde-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/formaldehyde-1/DESIGN.md), 160 kt/a, or [`formaldehyde-silver-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/formaldehyde-silver-1/DESIGN.md) | Dilute to 40%, or change the recipe |
| Oxalic acid | 0.16 kt/a | [`oxalic-acid-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/oxalic-acid-1/DESIGN.md), 10 kt/a | Sold as dihydrate: 14.7 kg replaces 10.5 kg |
| Hexamine, powder only | 120 kg/t powder | Screening estimate in `lci/open/chemicals-feeds-c1.yaml` | No process yet |

**Existing screening data.** This brief changes neither file.

| Entry | What it holds | Difference |
|---|---|---|
| `phenol-formaldehyde-resin` in `lci/open/chemicals-organics-b3.yaml` | Resol solids, F/P 1.5; 723 kg phenol and 346 kg formaldehyde per tonne; steam and power assumed | Another product. This brief has excess phenol, a recipe with a weighed yield, and a distillate |
| `phenolic-resin-moulding` in `lci/open/polymers.yaml` | Novolac inside a moulding compound, F/P 0.8; 907 kg phenol and 232 kg formaldehyde per tonne of novolac | The same type. This brief gives 909 and 250 kg, but only with 95% phenol recovery |

**Users:** foundry binders ([brief #1010](1010-foundry-technology.md)), bonded abrasives
([brief #1413](1413-bonded-coated-abrasives.md)), epoxy novolacs ([brief #972](972-epoxy-resins.md)) and wood
panels ([#1168](https://github.com/ChemE-as-Code/process-library/issues/1168), mainly resols).

## Open points

1. **Plant batch record** with distillate mass and phenol content. This replaces the balance by difference.
2. **Energy:** metered steam and electricity per tonne at a novolac plant.
3. **Phenol recovery and formaldehyde conversion:** real values, solvent loss and what goes to wastewater.
4. **Product grade:** softening point, free phenol and water agreed with one user.
5. **Oxalic acid:** hydrate form, and its split between breakdown, distillate and resin.
6. **Reaction heat** measured for a novolac at this F/P, with a relief design basis.
7. **Cycle time** and batch size at plant scale, and a plant output for this route.
8. **Vent losses** of phenol and formaldehyde with a known production.

## Priority

**Keep P3.** The feeds are in the library, several briefs need this resin, and the recipe is good enough for a
concept model. Close points 1 to 3 before publishing any energy or emission result.

## Calculation

```python
# python3 novolac.py; no packages needed. kg and MJ per 1,000 kg of flakes.
PH, FA, W, OX, CO2, CO = 94.111, 30.026, 18.015, 90.035, 44.010, 28.010   # g/mol [12]

def run(phenol=22.0, formalin=13.1, resin=21.0, w=0.40, acid=0.22, free=0.004,
        X=0.98, recovery=0.95, w_plant=None, kcal=21.0):
    k = 1000 / resin
    ph, hcho, ox = phenol * k, formalin * w * k, acid * k
    w_in = hcho / (w_plant or w) - hcho              # water with the formalin
    n = X * hcho / FA                                # kmol CH2O bound = kmol water formed
    bound = 1000 * (1 - free) - n * (FA - W)         # phenol units in the resin
    ph_out = ph - bound - 1000 * free                # phenol distilled, by difference
    gas = ox / OX * (CO2 + CO)
    water = w_in + n * W + ox / OX * W
    ratio = n / (bound / PH)                         # CH2 per phenol ring in the resin
    decant = 0.0838 / (1 - 0.0838) * water           # most phenol the water layer can hold
    charge = ph + hcho + w_in + ox
    q_rx = n * kcal * 4.184
    heat = dict(h_warm=charge * 2.93e-3 * 75, h_water=water * 2.2565, h_phenol=ph_out * 0.490)
    return dict(phenol=ph, hcho=hcho, acid=ox, w_in=w_in, w_formed=n * W, w_acid=ox / OX * W,
                water=water, ph_out=ph_out, hcho_out=hcho * (1 - X), gas=gas,
                residual=charge - 1000 - ph_out - hcho * (1 - X) - gas - water,
                unreacted=(ph_out + 1000 * free) / ph, ch2_per_ring=ratio,
                rings=1 / (1 - ratio), decant_loss=decant, fresh=ph - recovery * ph_out,
                to_water=(1 - recovery) * ph_out, q_rx=q_rx, adiabatic=q_rx / (charge * 2.93e-3),
                q_heat=sum(heat.values()), **heat)

cases = {"base": {}, "Comparative Example 2": dict(formalin=14.7, resin=23.0, free=0.005),
         "all formaldehyde reacts": dict(X=1.0), "formaldehyde conversion 94%": dict(X=0.94),
         "50% formalin": dict(w_plant=0.50), "no phenol recovery": dict(recovery=0.0),
         "decanting only": dict(recovery=0.67), "resin yield 1% higher": dict(resin=21.21),
         "highest literature heat": dict(kcal=23.5)}
for name, case in cases.items():
    print(name, {a: round(b, 3) for a, b in run(**case).items()})
```

The 0.0838 is the phenol mass fraction of the saturated water layer: 0.0172 × 94.111 / (0.0172 × 94.111 +
0.9828 × 18.015).

## Sources

Read on 2026-12-30. Facts are restated in our own words; no table, figure or text is copied. US patent
text is usually free of copyright unless it carries a notice; none was seen. Patent expiry was not checked.
**†** marks sources for which no open licence was found: only single facts are cited from them.

| No. | Source | Used for | Reuse terms |
|---|---|---|---|
| 1 | Sumitomo Bakelite, [US 5,986,035 A](https://patents.google.com/patent/US5986035A/en), 16 November 1999, *High-molecular weight high-ortho novolak type phenolic resin*. Comparative Examples 1–3 and 5, cols. 11–12; Table 1, cols. 11–14 | Recipe, yield, free phenol, gelling | US patent text |
| 2 | New York State Department of Environmental Conservation, [permit review report 9-2911-00111/00105, Durez Niagara](https://extapps.dec.ny.gov/data/dar/afs/permits/prr_929110011100105_r1.pdf), renewal 1, pp. 2–5 | Plant steps | † State agency document |
| 3 | Louisville Metro Air Pollution Control District, [draft statement of basis O-0028-24-V, Bakelite Synthetics](https://www.epa.gov/system/files/documents/2025-05/o-0028-24-v-sob-draft.pdf), 2025, pp. 2, 19–23 and 32 | Plant steps, reactor volume | † Local agency document, hosted by US EPA |
| 4 | Georgia-Pacific Chemicals, [US 8,778,495 B2](https://patents.google.com/patent/US8778495B2/en), 15 July 2014, *Phenol-formaldehyde novolac resin having low concentration of free phenol*, cols. 1–2 | Typical grade, unreacted phenol | US patent text |
| 5 | Hooker Chemicals and Plastics, [US 4,210,732 A](https://patents.google.com/patent/US4210732A/en), 1 July 1980, *Phenolic resins with improved low temperature processing stability*, cols. 6–7 | Hexamine | US patent text |
| 6 | Saint-Gobain Isover, [US 6,893,579 B2](https://patents.google.com/patent/US6893579B2/en), 17 May 2005, *Insulation product, in particular thermal, containing a binder based on phenol-formaldehyde resin and method for making same*, Example 1, col. 5 | Resol variant | US patent text |
| 7 | Indspec Chemical, [US 5,030,692 A](https://patents.google.com/patent/US5030692A/en), 9 July 1991, *Rubber compounding resorcinolic resins and process for making the same*, Example 3, col. 6 | Resorcinol variant | US patent text |
| 8 | Georgia-Pacific Resins, [US 5,670,571 A](https://patents.google.com/patent/US5670571A/en), 23 September 1997, *Process for producing a dispersed novolac resin and use in a binder system for thermal insulation*, col. 4 | No neutralisation with oxalic acid | US patent text |
| 9 | Cesari, Namysl, Canabady-Rochelle and Mutelet, *Phase equilibria of phenolic compounds in water or ethanol*, Fluid Phase Equilibria 453 (2017) 58–66, data in [NIST ThermoML](https://trc.nist.gov/ThermoML/10.1016/j.fluid.2017.09.008.html), phenol and water at 298.15 K | Phenol in the water layer | [NIST open licence](https://www.nist.gov/open/license) for the data file |
| 10 | [US 2,475,587 A](https://patents.google.com/patent/US2475587A/en), 12 July 1949, *Phenolic resins*, cols. 7–8 | Hexamine | US patent text |
| 11 | F. Ritorto, [*Vent sizing for phenolic reactors*](https://engrxiv.org/preprint/view/4663), engrXiv preprint, 11 June 2025, printed pp. 16 and 19 | Reaction heat, heat capacity | CC BY 4.0. Not peer reviewed; its literature values were not read at source |
| 12 | Python packages [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2 and [`thermo`](https://github.com/CalebBell/thermo), C. Bell and contributors. Water: `chemicals.iapws`, IAPWS-95. Phenol: `EnthalpyVaporization`, method `VDI_PPDS`, at 455 K. Molar masses: `chemicals.MW` | Latent heats, molar masses | MIT. Underlying works not read |
| 13 | US EPA, [*How to Prevent Runaway Reactions*](https://archive.epa.gov/emergencies/docs/chem/web/pdf/gpcasstd.pdf), EPA 550-F99-004, August 1999, pp. 1–3 | Runaway incidents | US Government work, public domain |
| 14 | US Chemical Safety Board, [CTA Acoustics investigation report](https://www.csb.gov/assets/1/20/CSB_CTA_Investigation_Report.pdf), 2003-09-I-KY, February 2005 | Dust explosion | US Government work, public domain |
| 15 | [29 CFR 1910.1048](https://www.ecfr.gov/current/title-29/section-1910.1048), paragraph (c), issue of 1 December 2026 | Formaldehyde limits | US Government work, public domain |
| 16 | [29 CFR 1910.1000](https://www.ecfr.gov/current/title-29/section-1910.1000), Table Z-1, issue of 1 December 2026 | Phenol limit | US Government work, public domain |
| 17 | [40 CFR 63 subpart OOO](https://www.ecfr.gov/current/title-40/chapter-I/subchapter-C/part-63/subpart-OOO), § 63.1406, issue of 1 December 2026 | Air rule | US Government work, public domain |
| 18 | Hoechst, [US 5,089,589 A](https://patents.google.com/patent/US5089589A/en), 18 February 1992, *Process for the preparation of novolaks and their use*, description, Example 2 and Comparative Examples 1–3. Read as web text without column numbers | Leftover formaldehyde, phenol in the water layer, phenol reuse | US patent text |

**Set aside, no values used.** The USLCI names in the issue are leads only; the datasets were not opened. The
Ullmann article was not opened; the issue thread carries a summary, and no number here comes from it. A 2022
industry study of North American wood resins was not used, because it draws on licensed ecoinvent data. A 2015
conference paper on Estonian resins was not used: its phenols come from oil shale water, and no licence was found.
