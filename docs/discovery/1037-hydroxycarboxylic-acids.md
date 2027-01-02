---
stage: design-brief/v1
issue: 1037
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
    document: 1037-hydroxycarboxylic-acids.md
    issue: 1037
    author: claude
  sha256: 822c1103356f832d0acebe23bdd74b43abfa02a10c90781de2012e7e03e3e558
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Product and boundary sets 1,000 kg of DMPA powder at the plant gate as the functional
          unit; the reference plant is licensed for 2,000 t/a with a filed balance for 10,000 t/a, and
          the next deliverable takes one 5,000 t/a line.
      feeds:
        state: present
        evidence: 'Plant data table gives per tonne: propionaldehyde 572.0, 37% formaldehyde 1,543.5,
          35% hydrogen peroxide 1,183.0, formic acid 1.5, triethylamine 3.0 and purified water 2,625.0
          kg.'
      product_grade_state:
        state: present
        evidence: 'DMPA powder, counted as pure C5H10O4, with the plant''s limits: assay above 99%, water
          below 0.3%, ash below 0.03%, residual aldehyde below 0.03%, iron and sodium below 5 and 50 mg/kg.'
      route:
        state: present
        evidence: Routes table selects condensation of propionaldehyde with formaldehyde over triethylamine
          followed by hydrogen peroxide oxidation, the only route with a documented operating plant, over
          alkali catalysis, the trimethylolethane/nitric acid route and electrochemical oxidation.
      boundary:
        state: present
        evidence: 'Inside: condensation, neutralisation, oxidation, vacuum concentration, crystallisation,
          centrifuging, liquor recovery and drying; the three waste streams leave untreated, with incineration,
          scrubbing, wastewater treatment and packaging outside.'
      assumptions:
        state: present
        evidence: 'Balance by component states three ASSUMED closures: unconverted propionaldehyde counted
          as C3H6O, leftover formaldehyde oxidised to formic acid, residual peroxide decomposed to water
          and oxygen; drying air and purge nitrogen are ASSUMED inert.'
      comparison:
        state: present
        evidence: '''How the yield compares'' sets the plant''s 76.5% and 566 kg of propionaldehyde per
          tonne against the microreactor patent''s 85.9% (504 kg), a 53.5% laboratory result (809 kg)
          and a 63.4% patent example, giving a 54-86% sensitivity range.'
      target:
        state: present
        evidence: '''Next deliverable'': a block flow diagram and stream table for one 5,000 t/a line
          on the stated boundary, closing water, carbon and nitrogen around the liquor recycle.'
    consistency:
      confirmed: true
      evidence: 'Recomputed the molar table (7.455 kmol DMPA, 9.750 propionaldehyde, 19.020 formaldehyde,
        12.173 peroxide), the yields 76.5% and 75.7%, the ratios 1.95 and 1.25, the theoretical feeds
        433.0/447.7/253.6 summing to 1,134.3 with 134.3 water, and the full component balance: 133.3 unreacted
        aldehyde, 190.4 formic acid, 9.7 oxygen and 4,591.6 water, closing both sides at 5,928.0. Carbon
        checks at 582.2 kg in and out with 77% in the product. Utilities also recompute: steam 5 x 7,000/10,200
        = 3.4 t, electricity 5,495,000/10,200 = 539 kWh and 785 kW x 7,000 h, wastewater treatment 14
        kWh/t, and the 50%-feed water saving of 401 + 355 = 756 kg.'
    sources:
      confirmed: false
      evidence: 'Confirmed: [1] the 2,000 t/a plant accepted in November 2020, the expansion, the full
        10,000 t/a balance table, feed strengths, product limits, step conditions, steam, electricity,
        cooling water and hazard class; [2] acid number 418; [3] 63.4% yield at 92% purity; [4] 53.5%
        in the abstract, as the brief declares; [5] 85.88% molar yield; [6] the nitric acid route; [7]
        the other routes, only the propionaldehyde one being industrial; [9] the purchase of GEO''s business
        in December 2021; [10] the side reactions. Mismatch: [7] reports current efficiencies of 25-34%
        over its examples, not 27-33%. Unreachable: [8], excluded by robots.txt.'
    open:
    - 'Source [7] contradicts the brief on a rejected route: the brief gives 27-33% current efficiency
      for electrochemical oxidation, while the patent''s examples run from 25% to 34%. Needed: correct
      the range, or name the examples it refers to.'
    - 'Source not read: [8] the GEO Form S-1/A (robots.txt), which carries the 69,500 combined capacity
      and the 1999 claim to be the only producer. The selected route and balance do not depend on it.
      Needed: a reader who opens the filing and confirms the figure and its unit.'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Measured yield and utilities of the running 2,000 t/a plant, and proof that crystallisation from
      water alone reaches the product limits (the brief's own open points 1 and 3).
    - Composition of wastewater, off-gas and residue, and DMPA solubility against temperature, which the
      brief puts before the stream table.
    - Heats of reaction for both steps and the inputs and outputs of off-gas incineration and wastewater
      pretreatment, needed only when treatment moves inside the boundary.
---
# Hydroxycarboxylic acids: dimethylolpropionic acid (DMPA) from propionaldehyde

[Issue #1037](https://github.com/ChemE-as-Code/process-library/issues/1037) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · priority P3

**Proposed brief, unreviewed.** Discovery only: no process ID is reserved.

**Recommendation: model DMPA made from propionaldehyde and formaldehyde, then oxidised with hydrogen peroxide.**
The reference is the plant of Jiangxi Selon in Leping, China. It is licensed for 2,000 t/a, and a published safety
assessment gives a material balance for its expansion to 10,000 t/a [1].

**Main findings**

- **Glycolic and malic acid are already taken.** Both have briefs in the library, so this one picks another member.
- **One tonne of DMPA takes 572 kg of propionaldehyde**, a molar yield of 76% (*calculated* from [1]).
- **The balance is a design basis, not measured operation.** It covers the enlarged plant, not the one running today.
- **About 4.8 t of untreated wastewater leaves the boundary per tonne.** What it contains is **OPEN**. Treating it, and
  burning the off-gas, lies outside the balance.

**ASSUMED** marks a value chosen here, *calculated* our own arithmetic, and **OPEN** a value not found. Numbers in
brackets refer to the [source register](#source-register). Pages of source 1 are the printed ones; add 14 for the PDF
page.

## The family and what the library covers

| Member | Type | State in the library |
| --- | --- | --- |
| Lactic acid | Aliphatic | [`lactic-acid-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/lactic-acid-1) |
| Glycolic acid | Aliphatic | [Brief #1606](../processes/1606-glycolic-acid.md), including formaldehyde carbonylation and chloroacetic acid hydrolysis |
| Malic acid | Aliphatic | [Brief #1607](https://github.com/ChemE-as-Code/process-library/blob/main/docs/processes/1607-malic-acid.md) |
| Citric acid | Aliphatic | [Brief #923](923-citric-acid.md) |
| Tartaric acid | Aliphatic | [Brief #734](734-tartaric-acid.md) |
| Salicylic acid | Aromatic | [`salicylic-acid-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/salicylic-acid-1) |
| 4-Hydroxybenzoic acid | Aromatic | [`4-hydroxybenzoic-acid-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/4-hydroxybenzoic-acid-1), design brief only |
| **Dimethylolpropionic acid** | Aliphatic, two hydroxyl groups | No producer. **Selected** |
| 12-Hydroxystearic, mandelic and gallic acid | Both | No process or brief found. Not selected |

**Why DMPA and not glycolic acid.** The issue plan suggested glycolic acid, but #1606 already selects a grade, a route
and a boundary for it. A second brief would duplicate that work.

**Why DMPA among the rest.**

- The library already needs it: the polyurethane dispersion brief [#1517](1517-polyurethane-dispersions.md) uses it as a
  feed.
- Its main feeds have library processes or briefs.
- A plant-level balance is public. A search for 12-hydroxystearic acid found no such document. The other two were not
  searched in depth.

## Product and boundary

**Functional unit: 1,000 kg of DMPA powder at the plant gate, before packaging.** The balance counts it as pure
C₅H₁₀O₄ (CAS 4767-03-7).

| Property | Limit at Selon [1, p. 21] |
| --- | --- |
| Assay | Above 99% |
| Water | Below 0.3% |
| Ash | Below 0.03% |
| Residual aldehyde | Below 0.03% |
| Iron, sodium | Below 5 and 50 mg/kg |
| Acid number | 410–415 mg KOH/g (unit **ASSUMED**, not printed) |

The theoretical acid number is 56,106 / 134.13 = 418 (*calculated*), the value Perstorp also lists for its grades [2].

**Use.** About 90% of DMPA goes into waterborne polyurethane [1, pp. 8–9].

| | Streams and steps |
| --- | --- |
| **Inside** | Condensation, neutralisation, oxidation, vacuum concentration, crystallisation, centrifuging, liquor recovery, drying |
| **Feeds** | Propionaldehyde (99%), formaldehyde (37%), hydrogen peroxide (35%), triethylamine, formic acid, purified water |
| **Outlets** | DMPA, and three untreated streams: raw wastewater, raw off-gas, distillation residue |
| **Outside, upstream** | Making the feeds |
| **Outside, downstream** | Off-gas incineration, dust filter and washing of the dryer air, wastewater pretreatment and final treatment, residue disposal, packaging, polyurethane |

**Why the boundary stops before treatment.** The plant balance has no fuel, combustion air or treatment chemicals going
in, and no flue gas or sludge coming out. We therefore read its waste streams as they leave the process, before
treatment (**ASSUMED**; the report does not say so). All balances below use the same boundary.
[After the boundary](#after-the-boundary) describes how the streams are treated, without quantities.

## Routes and demonstrated scale

| Route | Demonstrated scale | Decision |
| --- | --- | --- |
| **Propionaldehyde and formaldehyde with triethylamine, then hydrogen peroxide** | **2,000 t/a** at Selon, accepted in November 2020 [1, p. 9]. Expansion to 10,000 t/a assessed in 2025 [1, p. 10]; start-up **OPEN** | **Selected** |
| The same with an alkali catalyst | Yields known from laboratory and patent work [3–5]. A named plant is **OPEN** | Variant. Metal ions must be removed, for example by ion exchange [3] |
| Trimethylolethane, protected with formaldehyde and oxidised with nitric acid | **OPEN**. Described in a patent application [6] | Not selected: more steps, and nitrogen oxides to recover |
| Electrochemical oxidation of the intermediate aldehyde | Laboratory only, 27–33% current efficiency [7] | Not selected |
| Methyl ethyl ketone or methacrolein with formaldehyde | **OPEN**. Source 7 names both, but calls only the propionaldehyde route industrial | Not selected |

**Other producers.**

- **GEO Specialty Chemicals, Allentown, USA.** In 1999 it called itself the only producer in the world. It listed a
  capacity of 69,500 for DMPA, trimethylolethane, formaldehyde and calcium formate together [8]. The DMPA share and the
  route are **OPEN**.
- **Perstorp.** It sells its own grade and bought GEO's DMPA business in 2021 [9]. Capacity and route are **OPEN**.

**Why this route.** It is the only one here with a documented operating plant. The amine catalyst also brings no metal
into the product.

**What changed at Selon.** The first plant used a triple-effect evaporator and crystallised with methanol. The enlarged
plant drops both and washes with purified water instead [1, pp. 16–17]. The balance below is for this newer version, so
**operating proof of the new finishing section is OPEN**.

## Reactions

| Step | Equation |
| --- | --- |
| Condensation | C₃H₆O + 2 CH₂O → C₅H₁₀O₃ (dimethylolpropionaldehyde) |
| Oxidation | C₅H₁₀O₃ + H₂O₂ → C₅H₁₀O₄ + H₂O |
| **Overall** | **C₃H₆O + 2 CH₂O + H₂O₂ → C₅H₁₀O₄ + H₂O** |
| Neutralisation | HCOOH + (C₂H₅)₃N → triethylammonium formate |

**Side reactions** named in patents are loss of water from the intermediates and the Cannizzaro reaction, which leads to
trimethylolethane [10]. Their extent here is **OPEN**.

## Process steps

All conditions are from [1, pp. 23–24].

| Step | Conditions |
| --- | --- |
| 1. Condensation, batch | Formaldehyde and water charged first, propionaldehyde fed slowly. 30–32 °C, atmospheric, pH 8–10, then 17 h |
| 2. Neutralisation | Formic acid to neutral pH |
| 3. Oxidation, batch | Start at 40–45 °C, peroxide fed over 3 h at no more than 50 °C, heated to 90 °C within 2 h, held for 6 h |
| 4. Concentration and crystallisation | Gauge pressure −0.06 MPa or lower, below 100 °C, then cooled to 30 °C |
| 5. Centrifuge | Cake washed with a little purified water |
| 6. Liquor recovery | Mother liquor concentrated and cooled. Crystals go back to step 4, the rest to wastewater |
| 7. Drying | Air heated with steam in a vibrating bed, or a double-cone dryer |

### After the boundary

These treatment steps are outside the mass balance.

| Stream | Downstream handling at Selon |
| --- | --- |
| Raw off-gas from steps 1 to 6 | Burnt in a regenerative thermal oxidiser, then released [1, pp. 23–24] |
| Dryer air, step 7 | Bag filter, then a water washing tower, then released [1, p. 24] |
| Raw wastewater | Pretreated on site, then piped to the main works' treatment plant [1, p. 18] |
| Distillation residue | **OPEN** |

A model that includes treatment must add its inputs (fuel, combustion air, washing water, chemicals) and its outputs
(flue gas with carbon dioxide and water, treated water, sludge). All these amounts are **OPEN**.

## Mass balance

### Plant data

The report's table for 10,000 t/a [1, pp. 25–26], divided by 10,000. Wastewater and off-gas are the raw streams, before
any treatment:

| In | kg/t | Out | kg/t |
| --- | ---: | --- | ---: |
| Propionaldehyde | 572.0 | **DMPA** | **1,000.0** |
| Formaldehyde solution | 1,543.5 | Wastewater, raw | 4,822.5 |
| Hydrogen peroxide solution | 1,183.0 | Off-gas, raw | 73.0 |
| Formic acid | 1.5 | Distillation residue | 32.5 |
| Triethylamine | 3.0 | | |
| Purified water | 2,625.0 | | |
| **Total** | **5,928.0** | **Total** | **5,928.0** |

**The feed masses are solutions.** The balance table does not say so. The feed list does, with 37% formaldehyde and 35%
peroxide [1, pp. 20–21], and its totals equal this table plus that of the small sister product, dimethylolbutyric acid
[1, p. 28]. For formaldehyde, 15,435 + 1,088 = 16,523 t/a.

**Not in the table:** drying air and purge nitrogen. Both are left out of our balance too, on the assumption that they
pass through without reacting (**ASSUMED**). Water that the air picks up in the dryer is not listed separately either.

### Yield

| Item | Calculation | kmol/t |
| --- | --- | ---: |
| DMPA | 1,000 / 134.131 | 7.455 |
| Propionaldehyde fed | 572.0 × 0.99 / 58.080 | 9.750 |
| Formaldehyde fed | 1,543.5 × 0.37 / 30.026 | 19.020 |
| Peroxide fed | 1,183.0 × 0.35 / 34.014 | 12.173 |

- **Molar yield on propionaldehyde:** 7.455 / 9.750 = **76.5%**, or 75.7% if the product is only 99% pure.
- **Formaldehyde ratio:** 19.020 / 9.750 = 1.95. The report states 2 to 1 [1, p. 22].
- **Peroxide ratio:** 12.173 / 9.750 = 1.25, an excess over the 1.00 needed.

| Feed | Theoretical, kg/t | Fed as pure, kg/t |
| --- | ---: | ---: |
| Propionaldehyde | 433.0 | 566.3 |
| Formaldehyde | 447.7 | 571.1 |
| Hydrogen peroxide | 253.6 | 414.0 |

The theoretical feeds add to 1,134.3 kg. They give 1,000 kg of DMPA and 134.3 kg of water.

### Balance by component

The plant data do not say what the waste contains. To close every element we make three choices, all **ASSUMED**:

1. Propionaldehyde that does not end up as product is counted as C₃H₆O. In reality it is a mix of by-products, dissolved
   DMPA and some vapour.
2. Formaldehyde left over is oxidised to formic acid: CH₂O + H₂O₂ → CH₂O₂ + H₂O.
3. Peroxide left after that decomposes to water and oxygen.

| Component | In, kg/t | Out, kg/t |
| --- | ---: | ---: |
| DMPA | – | 1,000.0 |
| Propionaldehyde, or by-products counted as such | 566.3 | 133.3 |
| Formaldehyde | 571.1 | 0.0 |
| Hydrogen peroxide | 414.0 | 0.0 |
| Formic acid | 1.3 | 190.4 |
| Triethylamine | 3.0 | 3.0 |
| Oxygen | – | 9.7 |
| Water | 4,372.3 | 4,591.6 |
| **Total** | **5,928.0** | **5,928.0** |

**Water in:** 2,625.0 purified, 972.4 with formaldehyde, 769.0 with peroxide, 0.2 with 85% formic acid and 5.7 for the
1% impurity in propionaldehyde (**ASSUMED** to be water).
**Water formed:** (7.455 + 4.109 + 0.608) × 18.015 = 219.3 kg, from the three reactions of the peroxide.

| Element | In, kg/t | Out, kg/t |
| --- | ---: | ---: |
| Carbon | 582.2 | 582.2 |
| Hydrogen | 611.7 | 611.7 |
| Oxygen | 4,733.7 | 4,733.7 |
| Nitrogen | 0.4 | 0.4 |

**What this shows.** The arithmetic is consistent. It does not prove the waste composition. The 190 kg of formic acid in
particular follows from choice 2. Carbon in the product is 77% of the carbon fed.

### How the yield compares

| Source | Scale | Yield | Propionaldehyde, kg/t (*calculated*) |
| --- | --- | ---: | ---: |
| Selon design [1] | 10,000 t/a | 76.5% on propionaldehyde | 566 |
| Continuous microreactor patent, Example 1 [5] | Not stated as a plant | 85.9% on propionaldehyde | 504 |
| Journal abstract, potassium carbonate [4] | Laboratory | 53.5% overall | 809 |
| US patent, Example III [3] | Laboratory, 6.5 mol | 63.4% on the intermediate aldehyde, 92% pure | Not comparable |

Use 54–86% as the sensitivity range. The plant value lies inside it.

## Energy and utilities

| Item | Reported | Per tonne |
| --- | --- | --- |
| Steam, 0.5 MPa saturated | 5 t/h after the expansion [1, p. 37] | About 3.4 t (*calculated*) |
| Electricity, whole site | 5,495,000 kWh/a [1, p. 38] | About 540 kWh (*calculated*) |
| Cooling water, 32 to 37 °C | 600 m³/h circulating [1, p. 42] | Not converted |
| Nitrogen | 50 m³/h at normal conditions [1, p. 21] | Not converted |
| Reaction heats, refrigeration duty | **OPEN** | **OPEN** |

- **Basis:** both products together, 10,200 t/a. Steam is 5 × 7,000 / 10,200. The 7,000 h/a is the report's load factor
  for electricity, **ASSUMED** to hold for steam.
- **These are design loads, not metered use.** The electricity rows for single areas add up to more than the printed
  total. We use the total because it matches 785 kW × 7,000 h.
- **The electricity is wider than the boundary.** The site total also covers wastewater treatment, listed at 21 kW
  [1, p. 38], or 21 × 7,000 / 10,200 = 14 kWh/t (*calculated*). The site also has off-gas fans, two of 15 kW
  [1, p. 37]; their share of the total is not given. We keep the total as an upper value for the process.
- **Fuel for the thermal oxidiser** is outside the boundary, and its amount is **OPEN**.
- **Plausibility:** about 4.6 t of water per tonne must be evaporated or leave as liquor. In single-effect evaporation,
  3.4 t of steam would remove most but not all of it.

## By-products, wastes and hazards

Amounts are at the process boundary, before treatment. The handling named here happens outside it.

| Stream | Amount | Downstream handling and gaps |
| --- | ---: | --- |
| Raw wastewater | 4.8 t/t | Pretreated, then sent to the site's treatment plant [1, p. 18]. Organic load **OPEN** |
| Raw off-gas | 73 kg/t | Burnt [1, pp. 23–24]. Its split into aldehydes, oxygen and vapour is **OPEN** |
| Distillation residue | 32.5 kg/t | Composition and disposal **OPEN** |
| Triethylamine | 3.0 kg/t | Leaves as formate salt. No recovery is described |

There is no saleable by-product, so no allocation is needed.

**Hazards.** Propionaldehyde, triethylamine, formaldehyde solution, formic acid and peroxide are all listed as hazardous
in China, and the oxidation is a specially supervised process type [1, p. 17 and summary page]. The report puts the
oxidation in reaction hazard class 1 and asks for ordinary automatic control [1, p. 18]. Peroxide must not build up in the
presence of aldehydes, so its feed should stop when cooling or stirring fails (our recommendation).

## Library links and overlap

Checked in `coverage.yaml`, `processes/`, `lci/open/` and `docs/discovery/` on 29 December 2026. None has a producer of
DMPA.

| Entry | Relation |
| --- | --- |
| [Propionaldehyde, #835](835-propionaldehyde.md) | Main feed. Brief only, so this feed is still a **gap** |
| [`formaldehyde-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/formaldehyde-1), [`formaldehyde-silver-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/formaldehyde-silver-1) | Supply 50% solution; dilute to 37% |
| [`hydrogen-peroxide-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hydrogen-peroxide-1) | Supplies 50% solution; dilute to 35% |
| [`ethylamines-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/ethylamines-1), [`formic-acid-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/formic-acid-1) | Triethylamine and formic acid, both small |
| [Carbon monoxide, #893](893-carbon-monoxide.md) | Not a direct feed. It matters upstream, for propionaldehyde |
| [`trimethylolpropane-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/trimethylolpropane-1), [`neopentyl-glycol-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/neopentyl-glycol-1) | Similar condensation step, different products |
| [Polyurethane dispersions, #1517](1517-polyurethane-dispersions.md) | Customer |

**Water saving to test.** With 50% feeds, 756 kg of water per tonne would no longer arrive with the feeds:
1,543.5 − 571.1 / 0.50 = 401 kg for formaldehyde and 1,183.0 − 414.0 / 0.50 = 355 kg for peroxide. Plant condensate could
replace it as dilution water, if its quality allows.

## Open points

1. Measured yield and utilities of the running 2,000 t/a plant.
2. Composition of wastewater, off-gas and residue, and the real fate of excess formaldehyde and peroxide.
3. Proof that crystallisation from water alone reaches the product limits.
4. Solubility of DMPA in water against temperature, which sets crystal recovery and liquor recycle.
5. Heats of reaction for both steps, for cooling and relief design.
6. Capacity and route at Perstorp.
7. Inputs and outputs of off-gas incineration and wastewater pretreatment, needed before either can move inside the
   boundary.
8. Whether DMPA should have its own issue, as glycolic and malic acid do.

**Next deliverable:** after review of the product and route, a block flow diagram and stream table for one 5,000 t/a line
(**ASSUMED**, the size of Selon's planned second workshop [1, p. 10]). It should use the boundary above and close
water, carbon and nitrogen around the liquor recycle. Points 2 and 4 come first.

## Source register

Read on 29 December 2026, in the parts cited. Facts are restated in our own words; no text, table or figure is copied.
"Facts only" means no open licence was found. Patents show what was claimed, not plant performance; freedom to operate
was not assessed.

| No. | Source | Read and used for | Reuse |
| --- | --- | --- | --- |
| 1 | Jiangxi Gan'an, [safety assessment GAAP[2025]0544](http://jxganan.com/uploads/ueditor/file/20251013/1760321556789381.pdf) for Jiangxi Selon, in Chinese, with its [summary page](http://jxganan.com/anquanyupingjia/10128.html), October 2025 | Pp. 7–28 and 37–43: scale, balance, conditions, utilities | Facts only |
| 2 | Perstorp, [product data summary](https://www.perstorp.com/-/media/files/perstorp/brochures/product_data_summary_2025.pdf), February 2025 | Bis-MPA and DMPA rows: theoretical acid number | Facts only |
| 3 | [US 3,312,736 A](https://patents.google.com/patent/US3312736A/en) | Description, Examples I–IX: ion exchange, yields | US patent |
| 4 | Cai and others, Chemical Industry and Engineering Progress 25(10), 2006, p. 1198, [abstract](https://hgjz.cip.com.cn/CN/Y2006/V25/I10/1198) | **Abstract only.** Laboratory yield | Publisher copyright, facts only |
| 5 | [CN 108658753 A](https://patents.google.com/patent/CN108658753A/en) | Description, Example 1, machine translation: yield | Patent, facts only |
| 6 | [CN 1369475 A](https://patents.google.com/patent/CN1369475A/en) | Parts of the description, machine translation: nitric acid route | Patent, facts only |
| 7 | [CN 101240425 A](https://patents.google.com/patent/CN101240425A/en) | Parts of the description and examples, machine translation: other routes | Patent, facts only |
| 8 | GEO Specialty Chemicals, [Form S-1/A](https://www.sec.gov/Archives/edgar/data/0001072548/000095015299004445/0000950152-99-004445.txt), 14 May 1999 | Coatings paragraph and Allentown row, through a web reader. The capacity unit, tons per year, was seen only in a summary | Public filing, facts only |
| 9 | Perstorp, [annual report 2021](https://www.perstorp.com/-/media/files/perstorp/financial_reports/annual_reports/perstorp-annual-and-sustainability-report-2021.pdf) | Passage on the DMPA purchase | Facts only |
| 10 | [CN 110305003 A](https://patents.google.com/patent/CN110305003A/en) | Background section, machine translation: side reactions | Patent, facts only |

**Not read:** the Ullmann chapters ([aliphatic](https://doi.org/10.1002/14356007.a13_507),
[aromatic](https://doi.org/10.1002/14356007.a13_519.pub2)) and the Kirk-Othmer chapter are pointers from the issue. No
value from them is used.

**Molar masses** use the library's atomic weights in `scripts/registry.py` (C 12.011, H 1.008, O 15.999, N 14.007), in
g/mol: propionaldehyde 58.080, formaldehyde 30.026, hydrogen peroxide 34.014, DMPA 134.131, formic acid 46.025,
triethylamine 101.193, water 18.015, oxygen 31.998.
