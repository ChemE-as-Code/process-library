---
stage: design-brief/v1
issue: 1008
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
    document: 1008-foam-control-agents.md
    issue: 1008
    author: claude
  sha256: 4d69c01300c79a015bdd038b77b1e92ae0e7fdac2817926ae3cafa2836a01062
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: 'Product: 1,000 kg of emulsion in drums at the plant gate. Library interfaces adds an
          assumed first capacity of 5,000 t/a.'
      feeds:
        state: present
        evidence: 'Recipe and Material balance: per tonne 92.4 kg silicone fluid, 7.5 kg silica, 0.1 kg
          oleic acid, 20 kg of two emulsifiers, 8 kg CMC, 2 kg sorbic acid and 870 kg water.'
      product_grade_state:
        state: present
        evidence: 'Product: water-based emulsion with 10% antifoam compound, 13.0% dry matter by recipe
          and 1,050 to 1,300 cP as tested. Fluid viscosity is 350 cSt.'
      route:
        state: present
        evidence: 'Routes and demonstrated scale: emulsion compounding, with silica made hydrophobic in
          the silicone fluid at 150 °C as the first section. Silazane treatment and oil blending are variants.'
      boundary:
        state: present
        evidence: 'Boundary and process chain: nine steps from making the compound to filtering and drumming.
          Feed manufacture, dosing at the user and fate after use are outside.'
      assumptions:
        state: present
        evidence: Recipe and Energy label as assumed the match between the compounds of two patents, zero
          losses, oleic acid grams read as parts, and 1.5 kJ/(kg K) for the compound.
      comparison:
        state: present
        evidence: 'Variants in numbers: reference recipe against an older recipe and a 31.5% compound,
          per tonne, with 0.20, 0.97 and 0.44 kg of emulsifier per kg of compound.'
      target:
        state: absent
        evidence: Not found. Open points lists data gaps, and the closing priority paragraph says only
          that a concept model is possible. No next output such as a diagram, balance or run record is
          named.
    consistency:
      confirmed: true
      evidence: 'The items that are stated agree. Recomputed: compound shares, recipe total of 100 parts,
        1,000 kg in and out, the 2% loss case, the 160.5 MJ heating sum, both cooling duties, 1.5 kWh
        of homogeniser work and 462 t/a of fluid at 5,000 t/a. The 4 and 10 kg/t dry-matter differences
        are disclosed and concern the patent''s measurements.'
    sources:
      confirmed: false
      evidence: 'Confirmed by reading: 1 (every Example 2 charge, temperatures, mill gap, laboratory and
        pilot tests, 10–70% market range), 2 (compound charges, 150 °C, 8,000 psi, the 31.5% recipe, both
        silica foam tests), 3 (195 parts of water under a 30% label), 4 (ammonia release), 5 (oil defoamer
        charges), 6 (20,000 and 5,000 t/a acceptances, the emulsion flow chart) and 7 (Waterford products).
        The page linked for 8 holds no water enthalpy, so that value is unchecked. Library entries for
        silicone fluid, CMC and silica, and the lubricant and methionine defoamer figures, match. Unreachable:
        9 and 11 (robots rules exclude the page) and 10 (empty response).'
    open:
    - 'Sources not reached: 9 (21 CFR 173.340, excluded by the site''s robots rule; carries the 300–1,050
      cSt and 10 ppm food limits), 10 (EU 2024/1328, empty response; carries the 0.1% D4, D5 and D6 limit
      and its date) and 11 (29 CFR 1910.1000, excluded by the robots rule; carries the silica dust limit).
      Needed: read the three rules from an accessible official copy and confirm these limits. The recipe
      and balance do not depend on them.'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Choice between precipitated and fumed silica, which fixes the background data for 7.5 kg/t.
    - Mill, mixer and stirrer power, cleaning water and losses per batch.
    - Review of cyclic siloxane content, food-use rules and hot silicone hazards.
---
# Foam control agents: silicone antifoam emulsion

[Issue #1008](https://github.com/ChemE-as-Code/process-library/issues/1008) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · priority P3

**Proposed brief, unreviewed.** Calculation maturity is not assessed and no process ID is reserved.

**Recommendation: model a water-based silicone antifoam emulsion with 10% antifoam compound.** The compound is silicone
fluid with fine silica dispersed in it. The plant heats, mixes, mills and fills. It makes no polymer.

**One tonne takes 92.4 kg of silicone fluid, 7.5 kg of silica, 20 kg of emulsifiers, 10.1 kg of other additives and
870 kg of water.** The emulsion recipe comes from one patent, which also reports a pilot plant test. The recipe of the
compound comes from a second patent of the same company.

**Heating takes about 0.16 GJ/t before losses** (*calculated*, partly from assumed heat capacities). Only a fifth of the
product passes through the mill.

**The main gaps are mill and stirrer power, cleaning water, product losses and the output of a named plant.**

Numbers in brackets refer to the [source register](#source-register). **ASSUMED** marks our own choices, *calculated*
marks our arithmetic, and **OPEN** marks what we could not source. Tonnes are metric. Patents are cited as column:line.

## Why this product

The encyclopedia topic covers foams and their control. Foamed plastics
([#1006](https://github.com/ChemE-as-Code/process-library/issues/1006)) and foams
([#1007](https://github.com/ChemE-as-Code/process-library/issues/1007)) have their own issues, so this brief covers
foam **control** only. The terms antifoam and defoamer are used as synonyms here.

| Candidate | Decision |
| --- | --- |
| **Silicone antifoam emulsion, 10% compound** | **Selected.** The recipe adds up as printed and was tested in a pilot plant [1, 6:18–49] |
| Silicone antifoam emulsion, about 31.5% compound | Variant. Less water to ship, but the laboratory recipe needs more emulsifier [2, 13:21–37] |
| Mineral-oil defoamer for pulp mills | Variant. Water-free recipe below [5, 1:49–58] |
| Fatty-alcohol emulsions and solid defoamers | Not selected. Sold commercially [6, PDF p. 36], but we found no open recipe |

## Product

| Item | Reference case | Basis |
| --- | --- | --- |
| Antifoam compound | 10.0% by weight | [1, Table 2, 6:18–25] |
| Silicone fluid | 9.2% by weight, 350 cSt at 25 °C | *Calculated* [below](#recipe). Viscosity from [1, 5:49–50] |
| Dry matter | 13.0% *calculated*. 12.6% measured in the laboratory, 12.0% in the pilot plant | [1, Tables 3 and 4, 6:33–49] |
| Viscosity | 1,050 cP laboratory, 1,300 cP pilot plant | [1, Tables 3 and 4, 6:33–49] |
| Market range | 10–70% silicone in emulsions as sold | [1, 2:4–5]. **Our grade sits at the low end** |
| Dose | About 10–1,000 ppm | [1, 5:3–5] |
| Uses | Fermentation, sugar refining, paper, sewage, textile dyeing | [1, 1:21–28] |
| **Functional unit** | **1,000 kg of emulsion in drums at the plant gate** | Drums are the patent's packaging [1, 6:13–14] |

**A tonne of emulsion is not a unit of foam control.** Compare grades per kilogram of silicone, and only if their
performance is similar.

## Routes and demonstrated scale

| Route | What it does | Demonstrated scale | Decision |
| --- | --- | --- | --- |
| **Emulsion compounding** | Disperses the compound in water with emulsifiers | Pilot plant for this recipe, size not given [1, Table 4]. Commercial for the product type, see below | **Reference** |
| **Silica hydrophobing in the silicone fluid** | Heats silica and fluid at 150 °C | Laboratory batch of 1,502 parts [2, 12:14–31]. Described as the general process for such compounds [1, 4:9–19] | **Reference**, as the first section |
| Silica hydrophobing with a silazane | Hexamethyldisilazane reacts with the silica surface and releases ammonia [4, 3:1–3] | Recipe in parts only [3, 5:15–29]. Treated fumed silica is made at Waterford, New York [7, p. 23] | Variant. It adds a reactive feed and an ammonia vent |
| Oil-based blending | Mills treated silica into mineral oil and adds soap | Recipe in parts only [5, 1:49–58]. Offered by a commercial producer [6, PDF p. 36] | Variant |

**Why this selection:** emulsion compounding is the only route with a complete recipe, a stated pilot test and evidence
of commercial plants. Making the compound on site uses only bought fluid, silica and a little oleic acid.

### Evidence of commercial scale

| Site | What the source shows | What it does not show |
| --- | --- | --- |
| Sixin, Chuzhou, China | A defoamer project of **20,000 t/a** passed its environmental acceptance in 2009. A further 5,000 t/a of special defoamers passed in 2012 [6, PDF p. 51] | Actual output, and the share of silicone emulsion. **OPEN** |
| Momentive, Waterford, New York | The 2023 permit lists silicone fluids, emulsions and treated fumed silica as products [7, p. 23] | Antifoam by name, or any capacity. **OPEN** |

Sixin's flow chart for silicone emulsion defoamers has four steps: heat and mix the silicone active with emulsifier, add
water, emulsify, homogenise [6, PDF p. 36]. This is the same type of plant, but our reference dissolves the emulsifiers
in water first. **The tonnages are project capacities, not production.**

## Boundary and process chain

**In:** silicone fluid, silica, oleic acid, two emulsifiers, thickener, sorbic acid, water, heat, cooling, electricity,
drums.
**Out:** drummed emulsion, filter residue, cleaning water, vapours from hot mixing.
**Outside:** production of all feeds, dosing at the user, and the fate of the silicone after use.

| Step | What happens | Conditions |
| --- | --- | --- |
| 1. Compound | Silica and oleic acid are stirred into silicone fluid under high shear | 150 °C, 1 h [2, 12:14–23] |
| 2. Homogenise | The compound passes a high-pressure valve | 8,000 psi, or 55.2 MPa [2, 12:23–27] |
| 3. Heat treat | The compound is stirred hot, then cooled | 150 °C, 3 h [2, 12:27–30] |
| 4. Premix | Emulsifiers dissolve in a little water, then the compound is added slowly | 70–80 °C, 30 min, then 15–30 min above 70 °C [1, 5:22–30 and 5:60–64] |
| 5. Thickened water | Thickener dissolves in a second vessel, which is then cooled | 70–80 °C, about 1 h, then 35–40 °C [1, 5:65–6:3] |
| 6. Mill | The premix is cooled and runs through a colloid mill into half of the thickened water | 55–60 °C, gap 4–6 mils, or 0.10–0.15 mm [1, 6:6–9] |
| 7. Blend | The batch is stirred, then joins the other half of the thickened water | About 30 min [1, 6:3–10] |
| 8. Finish | The last water and the sorbic acid are added | About 1 h [1, 6:10–13] |
| 9. Pack | The product is filtered and filled into drums | [1, 6:13–14] |

**Batch time.** Steps 4 and 5 run in parallel in two vessels. The longest path through steps 4 to 8 then has about 2.5 h
of stated stirring time (*calculated*: 1 + 0.5 + 1). Heating, cooling, milling, filling and cleaning come on top and are
**OPEN**. Compound takes another 4 h at 150 °C, but can be made ahead.

## Recipe

### Step A: the antifoam compound

The emulsion patent names the parts of its compound: silicone fluid of 350 cSt, a silica-type filler and oleic acid
[1, 5:49–50]. It gives no amounts for it, only a general range of 80–99% fluid and 1–20% silica [1, 4:55–59]. **We use the
amounts of a second General Electric patent [2, 12:14–20]. That the two compounds match is ASSUMED.**

| Feed | Patent charge, parts | Share, % | For 100 kg of compound, kg |
| --- | ---: | ---: | ---: |
| Silicone fluid | 1,387.5 | 92.38 | 92.38 |
| Silica | 112.5 | 7.49 | 7.49 |
| Oleic acid | 2.0 | 0.13 | 0.13 |
| **Total** | **1,502.0** | **100.00** | **100.00** |

Example for the fluid: 1,387.5 / 1,502.0 × 100 = 92.38 kg. The patent gives oleic acid in grams and the rest in parts by
weight. We read both as the same unit (**ASSUMED**).

### Step B: the emulsion

All charges are from Example 2 [1, 5:60–6:14]. They add up to exactly 100, so **1 part becomes 10 kg per tonne**.

| Feed | Vessel | Patent charge, parts | Per tonne, kg |
| --- | --- | ---: | ---: |
| Water | Premix | 8.8 | 88.0 |
| Sorbitan monostearate (Span 60) | Premix | 1.1 | 11.0 |
| Polyoxyethylene stearate (Myrj 52S) | Premix | 0.9 | 9.0 |
| Antifoam compound | Premix | 10.0 | 100.0 |
| Water | Thickened water | 48.2 | 482.0 |
| Carboxymethyl cellulose (CMC) | Thickened water | 0.8 | 8.0 |
| Water | Holding tank | 30.0 | 300.0 |
| Sorbic acid, a preservative | Holding tank | 0.2 | 2.0 |
| **Total** | | **100.0** | **1,000.0** |

The charges also match the patent's own composition table [1, Table 2, 6:18–25].

## Material balance

All values are *calculated* per 1,000 kg of emulsion, with no losses (**ASSUMED**).

| Stream | In, kg | Out, kg |
| --- | ---: | ---: |
| Silicone fluid | 92.4 | |
| Silica | 7.5 | |
| Oleic acid | 0.1 | |
| Sorbitan monostearate | 11.0 | |
| Polyoxyethylene stearate | 9.0 | |
| CMC | 8.0 | |
| Sorbic acid | 2.0 | |
| Water | 870.0 | |
| **Emulsion** | | **1,000.0** |
| Filter residue, vapours, vessel residue | | **OPEN** |
| **Total** | **1,000.0** | **1,000.0** |

**The mass residual is 0.0 kg, but only on paper.** The patent reports charges, not the weight of product made. So this
checks the recipe, not a plant.

**The dry matter gives an independent check, and it does not close.**

| Dry matter | Per tonne, kg | Residual against the recipe, kg |
| --- | ---: | ---: |
| Recipe: 1,000 − 870 | 130 | – |
| Laboratory product, 12.6% | 126 | −4 |
| Pilot product, 12.0% | 120 | −10 |

The pilot product holds 8% less dry matter than its recipe. If extra water alone caused this, the batch would weigh
130 / 0.120 = 1,083 kg. Moist feeds, losses of solids, the test method and rounding could also play a part. The cause is
**OPEN**.

**Water.** The recipe needs 870 kg/t of process water, and all of it leaves in the product. Water for cleaning vessels,
mill and filter is **OPEN**, and so is its silicone load. The patent does not state the water quality.

### Sensitivity

All changed inputs are **ASSUMED**. The silica cases stay within the range in [1, 4:55–59] and keep the oleic acid.

| Case | Silicone fluid, kg | Silica, kg | Emulsifiers, kg | Water, kg | Loss, kg |
| --- | ---: | ---: | ---: | ---: | ---: |
| **Reference** | **92.4** | **7.5** | **20.0** | **870.0** | **0.0** |
| 5% silica in the compound | 94.9 | 5.0 | 20.0 | 870.0 | 0.0 |
| 10% silica in the compound | 89.9 | 10.0 | 20.0 | 870.0 | 0.0 |
| 2% of the finished batch lost | 94.3 | 7.6 | 20.4 | 887.8 | 20.4 |

## Variants in numbers

These use other recipes, scaled the same way.

| Per tonne of product, kg | Reference [1, 5:60–6:14] | Older recipe [1, Table 1, 5:42–50] | About 31.5% compound [2, 13:21–37] |
| --- | ---: | ---: | ---: |
| Antifoam compound | 100.0 | 115.0 | 315.3 |
| Sorbitan monostearate | 11.0 | 66.0 | 82.5 |
| Polyoxyethylene stearate | 9.0 | 46.0 | 57.1 |
| CMC | 8.0 | 0.0 | 0.0 |
| Sorbic acid | 2.0 | 2.0 | 2.0 |
| Water | 870.0 | 771.0 | 543.1 |
| **Total** | **1,000.0** | **1,000.0** | **1,000.0** |
| Emulsifier per kg of compound | 0.20 | 0.97 | 0.44 |

- The charges of the third recipe add up to 998.9 parts, so each is multiplied by 1,000 / 998.9.
- **The reference recipe uses far less emulsifier.** The thickener makes this possible [1, 6:27–30].

**A recipe we did not use.** Another General Electric patent calls its product a 30% emulsion [3, Table I], but prints a
water charge of 195 parts [3, 5:37]. That would give about 11% compound (*calculated*). With 19.5 parts, the listed
charges add up to 99.8 and the compound is 30.1%. So 195 is probably a misprint, but we cannot confirm it.

**Mineral-oil defoamer** [5, 1:49–58]. The patent's charges add up to 105.1 parts:

| Feed | Patent charge, parts | Per tonne, kg |
| --- | ---: | ---: |
| Naphthenic mineral oil | 85.0 | 808.8 |
| Silica, treated with methylchlorosilane vapour | 15.0 | 142.7 |
| Stearic acid | 3.2 | 30.4 |
| Triethanolamine | 1.9 | 18.1 |
| **Total** | **105.1** | **1,000.0** |

This product contains no water and needs no emulsion step. In the patent's test it held down foam in pulping liquor at
least as well as a commercial silicone defoamer at equal dose [5, 1:59–72]. A second test shows why the silica must repel
water: heat-treated silica stopped the foam, untreated silica did not [5, 2:28–53].

## Energy

**No measured energy use was found.** The values below are *calculated* minimum duties, without heat losses, from 20 °C.

| Heat duty | MJ per tonne | Basis |
| --- | ---: | --- |
| Heat 570 kg of water to 75 °C | 131.1 | 230.1 kJ/kg [8] |
| Heat 100 kg of compound and 20 kg of emulsifiers to 75 °C | 9.9 | 1.5 kJ/(kg K), **ASSUMED** |
| Heat 100 kg of compound to 150 °C, once | 19.5 | 1.5 kJ/(kg K), **ASSUMED** |
| **Sum** | **160.5** | About 45 kWh |
| Melting the emulsifiers, holding vessels hot | **OPEN** | |

- **The compound may need heating twice.** One patent cools it before the second hot step [1, 4:14–17]. That would add up to
  19.5 MJ.
- **Hot water dominates.** The last 300 kg of water is counted as cold, because the patent gives it no temperature. If it
  were heated as well, the duty would rise by 69.0 MJ.
- **Cooling** takes 75.6 MJ for the thickened water (75 to 37.5 °C) and about 9.6 MJ for the premix (75 to 57.5 °C).
  Cooling the compound after step 3 comes on top, up to 19.5 MJ. The final blend then settles near 35 °C.

| Electricity | kWh per tonne | Basis |
| --- | ---: | --- |
| High-pressure homogeniser for the compound | 1.5 | 55.2 MPa × 0.1 m³, one pass, at 1,000 kg/m³ (**ASSUMED**). Pump and motor losses not included |
| Colloid mill | **OPEN** | It handles the premix only: 208 kg per tonne, or 21% of the product |
| Stirrers, high-shear mixer, pumps, filling | **OPEN** | |

## Library interfaces

This brief changes none of these files.

| Interface | Use |
| --- | --- |
| `silicone-oil-polydimethylsiloxane` in `lci/open/chemicals-organics-b3.yaml` | **Main feed.** A screening estimate with ASSUMED energy. It builds on `methylchlorosilanes-1` |
| `carboxymethylcellulose-sodium-monochloroacetic` in the same file, [brief for #719](719-carboxymethylcellulose.md) | Thickener |
| `ethylene-oxide-1`, [sorbitol brief](702-sorbitol.md), [fatty acids brief](978-fatty-acids.md) | Raw materials of the two emulsifiers. The emulsifiers themselves are missing |
| `silica-precipitated-water-glass-sulfuric-acid` in `lci/open/inorganics-gases-fertilisers.yaml` | **Feed, if precipitated silica is chosen.** A screening estimate for untreated silica. It leaves out washing water and effluent |
| Fumed silica | No own entry: the precipitated silica entry does not cover it. The silicone rubber entry uses quartz and assumed heat as a stand-in |
| [Sorbic acid brief](813-sorbic-acid.md) | Sorbic acid, a minor feed |
| `lubricants-1` | **Possible user.** Its siloxane defoamer is an open gap, but it needs a grade in oil, not in water |
| `dl-methionine-1` | **Possible user.** It lists 591 t/a of defoamer. The type is not checked here |
| `delayed-coking-1`, `carbon-capture-1`, `butadiene-1`, `bioethanol-sugarcane-1` | Each leaves its antifoam out. `delayed-coking-1` needs a grade in gas oil |

**Suggested first capacity: 5,000 t/a** (**ASSUMED**). That is a quarter of the Chuzhou project and takes 462 t/a of
silicone fluid (*calculated*).

## Limits and hazards

**Not assessed.** This is a starting list, not a hazard review.

- **Food use in the US.** The rule on defoaming agents lists dimethylpolysiloxane of 300–1,050 cSt, silicon dioxide,
  sorbitan monostearate and polyoxyethylene 40 monostearate. In most foods the silicone is limited to 10 ppm, and in
  milk to zero [9]. For our grade, 10 ppm equals 108 mg of emulsion per kg of food (*calculated*). **We do not claim
  that this recipe complies.**
  Silazane-treated silica and oleic acid would need their own check.
- **Cyclic siloxanes in the EU.** Mixtures with 0.1% or more of D4, D5 or D6 may not be placed on the market after
  6 June 2026, with exceptions [10]. We did not find antifoams in the exceptions of paragraph 6. At 9.24% fluid, the
  emulsion stays below 0.1% if the fluid holds less than 1.08% of each (*calculated*). The actual content is **OPEN**.
- **Silica dust.** Charging fine silica needs dust control. The US workplace limit for amorphous silica is in Table Z-3 of
  [11].
- **Hot silicone fluid.** Vapours, decomposition products and fire risk at 150 °C are **OPEN**.
- **Silazane variant.** It releases ammonia [4, 3:1–3]. For 1.5 parts of silazane the most is 0.16 parts
  (*calculated*, one mole per mole).
- **Wastewater.** Silicone, emulsifier and preservative from cleaning can reach the sewer. Loads and limits are **OPEN**.

## Open points

1. Power of the colloid mill, high-shear mixer and stirrers, from a plant or a supplier.
2. Cleaning water, filter residue and product loss per batch.
3. Actual output of a silicone antifoam line, and the size of the patent's pilot plant.
4. The true amounts of fluid, silica and oleic acid in the compound of [1].
5. Why the pilot product holds 8% less dry matter than its recipe.
6. Type of silica. At 7.5% silica in the 350 cP fluid without resin, precipitated silica needed 0.39 mg/ml in the foam
   test and fumed silica 0.89 mg/ml [2, Tables I and II, col. 12]. Less is better.
7. Whether a grade near 30% is more typical of the market. It would cut the water shipped per kg of silicone by about 80%
   (*calculated* from the variant table).
8. Data for the emulsifiers, and for fumed and surface-treated silica, which the library lacks. Precipitated silica has a
   screening entry.
9. Drum type, mass and reuse. One tonne fills about 4.8 drums of 208 L (*calculated* at 1,000 kg/m³, **ASSUMED**).

**Priority: keep P3.** The process is simple and the recipe is complete, so a concept model is possible. Most of the
footprint will probably come from the silicone fluid, but that depends on points 1, 2 and 8. If precipitated silica is
chosen (point 6), only the emulsifiers of point 8 stay without data. The value for the library is closing the antifoam
gaps listed above.

## Source register

Read on 29 December 2026. Only facts were taken, restated in our own words. No text, table or figure is copied. Patent
columns and lines were read from the page scans.

| No. | Source | Used for | Reuse |
| --- | --- | --- | --- |
| 1 | W. J. Raleigh, General Electric Company, [US 4,039,469](https://patents.google.com/patent/US4039469A/en), Process for the preparation of aqueous antifoam compositions, 1977 | Emulsion recipe, conditions, pilot test | US patent text, generally free of copyright under USPTO terms. Facts only |
| 2 | E. T. Simoneau and J. J. Sheridan, General Electric Company, [US 4,145,308](https://patents.google.com/patent/US4145308A/en), Anti-foam silicone emulsion, and preparation and use thereof, 1979 | Compound recipe and conditions, 31.5% variant | As source 1 |
| 3 | W. J. Raleigh and R. M. Ronda, General Electric Company, [US 4,012,334](https://patents.google.com/patent/US4012334A/en), Antifoam compositions and process for the preparation and use thereof, 1977 | Silazane route, recipe not used | As source 1 |
| 4 | W. J. Raleigh, General Electric Company, [US 4,005,044](https://patents.google.com/patent/US4005044A/en), Method of making aqueous antifoam compositions, 1977 | Ammonia from the silazane route | As source 1 |
| 5 | F. J. Boylan, Hercules Incorporated, [US 3,408,306](https://patents.google.com/patent/US3408306A/en), Method of controlling foaming, 1968 | Mineral-oil defoamer | As source 1 |
| 6 | Jiangsu Sixin (江苏四新科技应用研究所股份有限公司), [public transfer prospectus](https://pdf.dfcfw.com/pdf/H2_AN201510200011123863_1.pdf), in Chinese, 2015 | Commercial scale, product types. **No value enters the balance** | Company disclosure, no open licence. Facts only |
| 7 | New York State Department of Environmental Conservation, [Air Title V permit 5-4154-00002/01743, MPM Silicones](https://extapps.dec.ny.gov/data/dar/afs/permits/541540000201743_r4.pdf), renewal 4, effective 19 September 2023, unit F-INISH | Products of the Waterford site | State public record, no open licence stated. Facts only |
| 8 | C. Bell and contributors, [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2, `iapws95_properties` at 101,325 Pa; molar masses | Enthalpy of water | MIT |
| 9 | [21 CFR 173.340](https://www.ecfr.gov/current/title-21/section-173.340), Defoaming agents, paragraph (a)(2) | Food use limits | US regulation |
| 10 | [Regulation (EU) 2024/1328](https://eur-lex.europa.eu/eli/reg/2024/1328/oj), Annex, paragraphs 1 and 6 | Limits for D4, D5 and D6 | EU law, reuse allowed with acknowledgement under Decision 2011/833/EU |
| 11 | [29 CFR 1910.1000](https://www.ecfr.gov/current/title-29/section-1910.1000), Table Z-3 | Silica dust | US regulation |

**Not used for any value:**

- Ullmann, [Foams and Foam Control](https://doi.org/10.1002/14356007.a11_465): discovery pointer from the issue, not read.
- The ecoinvent dataset for silicone antifoam emulsion: licensed data, so no value is taken.
- Trade pages that state capacities of defoamer makers. We could not check them.
