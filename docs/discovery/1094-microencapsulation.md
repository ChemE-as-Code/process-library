---
stage: design-brief/v1
issue: 1094
author: claude
gate: unaccepted
reviewed: false
process_id_reserved: null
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
    document: 1094-microencapsulation.md
    issue: 1094
    author: claude
  sha256: a80fcbb88cffd0d1d78d88d4c9e8d77417821ff483fe76c2704a41222cb58e1b
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: 'Product: 1 t of finished powder at the packing hopper. Evidence of commercial scale
          proposes an assumed 250 kg/h, or 1,500 t/a at 6,000 h.'
      feeds:
        state: present
        evidence: 'Balance per tonne: 181.4 kg of orange oil, 806 kg of dry carrier (gum arabic, maltodextrin,
          syrup solids, glycerol, juice solids) and 1,108.7 kg of added water.'
      product_grade_state:
        state: present
        evidence: 'Product: matrix-type powder with 16.0 wt% orange oil and 4.5 wt% water, 0.66 g/cm3
          bulk density and 0.04% surface oil. Particle size stays open.'
      route:
        state: present
        evidence: Route choice selects spray drying of a homogenised emulsion. Fluidised-bed granulation
          is kept as a variant, and extrusion, coacervation and interfacial polymerisation are rejected.
      boundary:
        state: present
        evidence: 'Boundary and steps: carrier dissolution to packing, with exhaust and equipment cleaning.
          Oil, juice concentrate, carriers, packaging material and use are outside.'
      assumptions:
        state: present
        evidence: Balance per tonne and Drying heat label as assumed 90% oil retention, 2% powder loss,
          20 °C air, heat capacities and the boiler case.
      comparison:
        state: present
        evidence: Drying heat checks the method on the Pollena-Aroma dryer, 10.1 kW available against
          10.7 kW needed. Balance compares the assumed 90% retention with 87.9 to 93.1% measured there.
      target:
        state: present
        evidence: 'Open points, closing paragraph: a spray-dryer model with its oil balance as the first
          piece of work. Borderline, because it is worded as conditional on a model being built.'
    consistency:
      confirmed: true
      evidence: 'The eight items agree. Recomputed: 45.9% feed solids from the patent batch, the carrier
        split, 2,151.6 kg of feed, 1,118.2 kg of evaporation, 18.1 kg of oil vapour, 2,156.6 kg on both
        sides, 5.97 and 7.26 GJ/t, 37.7 t of air, all sensitivity rows and the 247 kg/h batch rate. The
        steam-table enthalpies were taken as stated.'
    sources:
      confirmed: false
      evidence: 'Confirmed: [2] product 66.167SD, gum arabic as the only declared carrier, loss on drying
        2.76-6.76% and the microbial limits; [9] about 65% more capacity, 433 products in 2019 and up
        to four changes a day; [10] the IAPWS-95 function exists, though the enthalpies used are not printed
        there. [8] was available as an abstract only, which confirms industrial orange aroma drying but
        not the dryer size, feed rate or retention. Unreachable: patents [1] and [4]-[7] (HTTP 429, rate
        limit; the scan of [1] is excluded by robots.txt) and [3] (robots.txt).'
    open:
    - 'Open point 6 leaves to a maintainer whether this is built as one process or first as a reusable
      spray-drying step shared with #715 and #728. Needed: that decision.'
    - 'Sources not read: [1] US 5,124,162 (HTTP 429; scan excluded by robots.txt), which carries the recipe,
      batch masses, product targets and dryer temperatures, so the whole balance rests on it; [8] abstract
      only (limonene retention behind the assumed 90%, dryer size and feed); [3] (robots.txt) and [4]-[7]
      (HTTP 429), the route comparison; [10] enthalpy values not shown. Needed: a reader who checks columns
      10-12 of [1] first, then Table 1 and page 398 of [8], then the rest.'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Measured oil retention and powder yield over a production run.
    - Dryer fan power, exhaust treatment and cleaning load.
    - Dust explosion and self-heating study of the dryer and filter.
---
# Microencapsulation: spray-dried orange oil in a gum arabic matrix

[Issue #1094](https://github.com/ChemE-as-Code/process-library/issues/1094) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
**Proposed, unreviewed · P3**

**Recommendation: model cold-pressed orange oil, spray dried in a gum arabic and maltodextrin matrix, at 16 wt% oil.**
The oil is homogenised into a carbohydrate solution, and hot air dries the droplets to powder. One tonne of capsules
takes 181 kg of orange oil and 806 kg of dry carrier, and the dryer evaporates 1,118 kg of water. The dryer air needs
about 6.0 GJ/t (*calculated*, no heat loss). A patent gives a full batch on a commercial tower. Measured oil retention,
powder losses and metered energy are the main gaps.

Numbers in brackets refer to the [source register](#source-register). Patents are cited by column:line. **ASSUMED**
marks our own choices, *calculated* our arithmetic, and **OPEN** what we could not source.

## Product

| Choice | Selected |
| --- | --- |
| Core | Single-fold, cold-pressed orange oil without added antioxidant [1, 10:25–26, 11:54] |
| Coating | Gum arabic as film former, in a matrix with maltodextrin, high-maltose corn syrup solids, orange juice solids and glycerol [1, 11:52–61] |
| Form | Matrix capsule: many oil droplets in each particle, not one core in one shell |
| **Functional unit** | **1 t of finished powder at the packing hopper**, 16.0 wt% oil and 4.5 wt% water |

**Specification.** The design values come from the patent. The right-hand column is a product on sale: spray-dried orange
flavour 66.167SD, with gum arabic as its only declared carrier [2].

| Property | Design target | Commercial sheet [2] |
| --- | --- | --- |
| Oil load | 16.0% [1, 12:55] | Not stated |
| Moisture | 4.5%, range 3.5–5.5% [1, 12:56] | Loss on drying 2.76–6.76% |
| Free-flow bulk density | 0.66 g/cm³, range 0.5–0.75 [1, 12:57–58] | Not stated |
| Surface oil | 0.04% [1, Example 9, 11:38]. At 0.10% or more, unpreserved oil is not stable in storage [1, 8:11–14] | Not stated |
| Emulsion droplets | Below 4 µm [1, 12:46–47] | Not stated |
| Particle size | **OPEN** | Not stated |
| Microbiology | Take over the commercial limits (ASSUMED) | Total count below 5,000 CFU/g, *Salmonella* negative in 375 g |

The commercial sheet lists "natural flavors", so its orange oil content is **OPEN**. It shows that this type of capsule
is sold to a specification. It does not show that the patent recipe is on the market.

## Route choice

| Route | Demonstrated status | Decision |
| --- | --- | --- |
| **Spray drying** | Commercial. The most common encapsulation process in the flavour industry [3, section 1] | **Selected** |
| Fluidised-bed granulation of the same emulsion | Laboratory comparison: denser particles and better oil retention than spray drying [3, abstract] | Rejected: no plant data found. Keep as a variant |
| Melt extrusion into cold isopropanol | Used in the flavour industry [3, section 1]. Patent for essential oils [4, 1:25–26] | Rejected: brings a solvent loop, and no plant balance was found |
| Complex coacervation, e.g. gelatin with gum arabic | Used in the flavour industry [3, section 1]. The wall chemistry is described in [5, 5:1–12] | Rejected: more steps, and drying is still needed for a powder. Gelatin is covered by [#1017](1017-gelatin.md) |
| Interfacial polymerisation, polyurea walls | Used for pesticides [6, 1:34–38, 2:1–9] | Rejected: a different product with isocyanate chemistry, not a food capsule |
| Fluidised-bed polymer coating of urea | Continuous runs at 45 or 90 kg/h, coating 3–10 wt% [7, 22:29–34] | Rejected: coats millimetre-size granules. A better fit for a fertiliser issue |

## Evidence of commercial scale

| Plant | What the source shows | Limit |
| --- | --- | --- |
| Pollena-Aroma, Warsaw | Orange flavour in maltodextrin and gum arabic, made on the company's Niro dryer (2 m diameter, 2.7 m high) at 8.3 g/s of feed with 50% solids [8, p. 398] | *Calculated* 30 kg/h of feed and 15 kg/h of solids: small |
| Mother Murphy's, Greensboro (US) | Two new GEA flavour spray dryers, expected to raise capacity by about 65%. 433 products made in 2019, up to four product changes a day [9] | Tonnage **OPEN** |
| Patent batch, Kraft General Foods | 3,124.3 lb (1,417 kg) of dry solids for a commercial spray tower, with product data over six hours of drying [1, 11:52–12:10] | Site and annual output **OPEN** |

Deployment of the route can be recorded as **verified, commercial**. Output of this exact recipe is **OPEN**.

**Proposed size:** 250 kg/h of powder, or 1,500 t/a at 6,000 h/a (ASSUMED). If the patent batch was dried in exactly six
hours (ASSUMED, the patent does not say so), it made about 247 kg/h (*calculated*: 1,417 / 0.955 / 6).

## Boundary and steps

- **Inside:** carrier dissolution, homogenising, spray drying, powder recovery, screening, anticaking addition, packing,
  exhaust cleaning and equipment cleaning.
- **Outside:** orange oil, juice concentrate and carriers; packaging material; use of the powder.

| Step | Reference condition | Source |
| --- | --- | --- |
| 1. Dissolve gum, then maltodextrin and syrup solids | Water at about 110 °F (43 °C). Hold the batch at 160 °F (71 °C) for 20 min | [1, 11:65–68] |
| 2. Screen, add glycerol, cool | 90 °F (32 °C) or below | [1, 11:68–12:3] |
| 3. Add juice concentrate and oil, homogenise | 3,000 psig (20.7 MPa) | [1, 12:3–5] |
| 4. Spray dry | Air 350 °F (176.7 °C) in, 210 °F (98.9 °C) out | [1, 12:5–7] |
| 5. Recover powder | Cyclone, then bag filter. Fines go back to the drying chamber | ASSUMED |
| 6. Screen | Oversize is redissolved in the next batch | ASSUMED |
| 7. Add anticaking agent, pack | 0.5% tricalcium phosphate, under dry air | Dose [1, 11:62]; reading "TCP" this way, its basis and the dry air ASSUMED |

## Balance per tonne

**Method**

1. The patent batch holds 3,124.3 lb of dry solids in 3,304.5 + 3,502.7 = 6,807.2 lb of feed [1, 11:52–64]. That is 45.9%
   solids, as the patent also prints. Gum and maltodextrin are taken as dry, as in the patent.
2. The five dry carriers keep their patent ratio, 593.7 : 624.9 : 1,031.0 : 62.5 : 312.3.
3. **Oil retention in the dryer is 90%, ASSUMED.** At Pollena-Aroma, limonene kept 87.9–93.1% of its level in the feed
   [8, Table 1, p. 399]. More volatile compounds kept less: α-pinene 56–71%. That recipe differs from ours.
4. **2% of the dried powder is lost** in cleaning and start-up, as waste (ASSUMED).
5. The product holds 160 kg oil, 45 kg water and 5 kg anticaking agent, so 1,000 − 210 = 790 kg of carrier.

Carrier fed = 790 / 0.98 = 806.1 kg. Oil fed = 160 / 0.98 / 0.90 = 181.4 kg. Feed = (806.1 + 181.4) / 0.45897 = 2,151.6 kg.

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Orange oil | 181.4 | **Capsules** | **1,000.0** |
| Gum arabic, dry | 191.9 | Lost powder, as waste | 20.3 |
| Maltodextrin, dry | 316.7 | Water evaporated | 1,118.2 |
| High-maltose corn syrup solids, dry | 182.4 | Oil vapour in the dryer exhaust | 18.1 |
| Glycerol | 19.2 | | |
| Orange juice concentrate, 63.4 °Brix | 151.3 | | |
| Water added | 1,108.7 | | |
| Anticaking agent | 5.0 | | |
| **Total** | **2,156.6** | **Total** | **2,156.6** |

**Residual: 0.0 kg.** Evaporated water and oil vapour are found by difference, so this checks the arithmetic, not the plant.

- **Water:** 1,108.7 added + 55.4 in the juice concentrate = 1,118.2 evaporated + 45.0 in product + 0.9 in lost powder.
- **Oil:** 181.4 = 160.0 in product + 3.3 in lost powder + 18.1 vapour. The feed holds 18.4% oil on dry solids. That is more
  than the patent's 16.0%, because we make up the losses.
- **Fines:** they circulate inside the dryer and do not appear in the table. The circulating amount is **OPEN**.
- **Oversize:** at 1% of the powder (ASSUMED), 10 kg/t is redissolved. This is also left out of the table. It would add
  about 11 kg of evaporation, or 1%.
- **Purchased carriers bring water.** At the 8% moisture used in the [gum arabic brief](715-gum-arabic.md), 191.9 kg of dry gum
  is 208.6 kg of powder. This replaces added water, and evaporation does not change.

**The patent does not settle retention.** It prints 16.0% oil both for the dry recipe [1, 12:28] and for the finished
powder at 4.5% moisture [1, 12:55–56], without stating the basis of the second figure.

## Drying heat

All values are *calculated* per tonne of capsules. Water and steam enthalpies come from IAPWS-95 [10].

| Step | Arithmetic | GJ/t |
| --- | --- | ---: |
| Latent heat only, at 100 °C and 1 atm | 1,118.2 kg × 2,256.5 kJ/kg | 2.52 |
| Water from 32.2 °C liquid to vapour at 98.9 °C | 1,118.2 × (2,686.0 − 135.0) | 2.852 |
| Oil, carrier and residual water to 98.9 °C | 987.5 × 1.5 × 66.7, plus 0.013 for 45.9 kg of water | 0.112 |
| **Heat given up by the air** | Sum of the last two | **2.964** |
| Scaling for hot exhaust | (176.7 − 20) / (176.7 − 98.9) = 2.014 | |
| **Heat to the inlet air** | 2.964 × 2.014 | **5.97** |
| Same heat from a steam coil, **on boiler heat** | 5.97 × 2,352.5 / 1,934.4 | **7.26** |

- **ASSUMED:** ambient air at 20 °C; solids and oil at 1.5 kJ/(kg K); powder leaves at the air outlet temperature; constant
  heat capacity of air; no shell loss, heat recovery or oil evaporation heat.
- **Boiler case, ASSUMED:** saturated steam at 16 bar absolute (201 °C), needed because the air reaches 177 °C. The boiler
  takes water at 105 °C and gives 2,352.5 kJ/kg, of which the coil uses 1,934.4. Condensate flash is not recovered. This is
  3.09 t of steam. Boiler efficiency is **OPEN**.
- **Direct gas firing** would need the 5.97 GJ plus losses, not the boiler figure. Combustion gas in contact with food needs its
  own check.
- **Air flow:** 2.964 GJ / (1.01 kJ/(kg K) × 77.8 K) = 37.7 t of dry air per tonne of capsules.
- **Plausibility check:** Pollena-Aroma used 100 g/s of air, 180 °C in and 80 °C out [8, p. 398]. That air gives up
  10.1 kW. Evaporating all 4.15 g/s of water in its feed takes about 10.7 kW from 20 °C (ASSUMED feed temperature). The two agree
  within about 6%, which is no measure of heat loss.

**Electricity.** Homogenising 1.87 m³ of feed (1,150 kg/m³, ASSUMED) at 20.7 MPa takes 10.7 kWh of hydraulic work, or
12.6 kWh at 85% efficiency (ASSUMED). Dryer fans, atomiser, chilling and dry air are **OPEN**. With 38 t of air per tonne,
the fans may well use more.

## Sensitivity

Each row changes one input and repeats the full balance. All changed inputs are ASSUMED cases.

| Case | Orange oil, kg | Water evaporated, kg | Oil vapour, kg | Heat to air, GJ |
| --- | ---: | ---: | ---: | ---: |
| **Reference** | **181.4** | **1,118** | **18.1** | **5.97** |
| Oil retention 100% | 163.3 | 1,097 | 0 | 5.86 |
| Oil retention 80% | 204.1 | 1,145 | 40.8 | 6.11 |
| Feed at 40% solids | 181.4 | 1,435 | 18.1 | 7.60 |
| Feed at 50% solids | 181.4 | 942 | 18.1 | 5.06 |
| Powder loss 5% | 187.1 | 1,154 | 18.7 | 6.16 |

**Feed solids set the energy use. Retention sets the oil bill and the emission.** Moving from 40% to 50% solids saves a third
of the drying heat. The patent gives 45–50% as its feed range [1, 12:54].

## Emissions, waste and hazards

- **Oil vapour:** 18 kg/t is an illustration that rests on the ASSUMED retention, not a bound. Scrubber, thermal oxidiser or
  other treatment is **OPEN**, and so are the permit limits.
- **Cleaning:** up to four product changes a day at one plant [9] make cleaning water and lost powder important. Volume and
  organic load are **OPEN**.
- **Hazards: not assessed.** A later design must study dust explosion in dryer, cyclone and filter; the flammable oil; self-heating
  of powder deposits in hot air; nitrogen or dry-air use; and worker exposure to flavour vapours.

## Library overlap

Checked on 30 December 2026.

| Entry | Relation |
| --- | --- |
| [Emulsions, #967](967-emulsions.md) | Covers bitumen emulsion made in a colloid mill. Here the emulsion is an intermediate, made by high-pressure homogenising. Refer to it, do not repeat it |
| [Maltodextrin, #728](728-maltodextrin.md) | Supplies the maltodextrin (DE 10.5 powder). Starch hydrolysis stays there |
| [Gum arabic, #715](715-gum-arabic.md) | Supplies the gum and has its own spray-drying balance. Reuse the dryer method |
| [Glucose syrup, #729](729-glucose-syrup-dextrose.md) | Nearest syrup brief, but for high-dextrose syrup. **No high-maltose source** |
| [Juice processing, #1011](1011-juice-processing.md) | Can supply juice concentrate and peel oil. Its peel oil figure also includes d-limonene |
| `glycerol-1` | Supplies the glycerol |
| [Flavours and fragrances, #998](998-flavours-fragrances.md) | Rose oil by distillation. No overlap |
| [Phase-change media, #966](966-phase-change-storage-media.md) | Names microencapsulation only as a downstream variant |

No process folder or other brief covers this product.

## Open points

1. Oil assay of feed and powder over a full production run, for retention.
2. Metered dryer heat and fan power, and the feed solids a plant can pump and atomise.
3. Powder yield, fines return, oversize and cleaning losses per batch.
4. Particle size, and a commercial grade with a declared orange oil content.
5. Exhaust treatment for the oil vapour.
6. **For a maintainer:** whether to build this as one process, or first as a reusable spray-drying step shared with #715 and #728.

**Keep P3.** The route is commercial and the recipe closes, but points 1 to 3 need plant data. If a model is built, start with
the spray dryer and its oil balance.

## Source register

Read on 30 December 2026. Only facts were taken, restated in our own words. No text, table or figure is copied.

| No. | Source | Used for | Reuse |
| --- | --- | --- | --- |
| 1 | Boskovic, Vidal and Saleeb, [US 5,124,162](https://patents.google.com/patent/US5124162A/en), "Spray-dried fixed flavorants in a carbohydrate substrate and process", Kraft General Foods, 1992 ([scan](https://patentimages.storage.googleapis.com/pdfs/US5124162.pdf)) | Recipe, conditions, product data | US patent, facts only |
| 2 | OliveNation, [Orange Flavor Powder, product code 66.167SD](https://olivenation.com/content/files/Orange_Flavor_Spray_Dried_Powder_369.pdf), ingredient specification, p. 1 | Commercial specification | No open licence found, facts only. No value enters the balance |
| 3 | Reineccius, Patil and Anantharamkrishnan, "Encapsulation of Orange Oil Using Fluidized Bed Granulation", *Molecules* 27(6), 1854 (2022), [doi:10.3390/molecules27061854](https://doi.org/10.3390/molecules27061854) | Route comparison | CC BY 4.0 |
| 4 | [US 3,704,137](https://patents.google.com/patent/US3704137A/en), "Essential oil composition and method of preparing the same" | Melt extrusion | US patent, facts only |
| 5 | [US 8,034,450](https://patents.google.com/patent/US8034450B2/en), microcapsules with low Bloom gelatin | Coacervation | US patent, facts only |
| 6 | [US 6,133,197](https://patents.google.com/patent/US6133197A/en), "Microencapsulated compositions" | Interfacial polymerisation | US patent, facts only |
| 7 | [US 5,399,186](https://patents.google.com/patent/US5399186A/en), "Apparatus and process for coating particles" | Fluidised-bed coating | US patent, facts only |
| 8 | Jedlińska et al., "Industry-scale spray-drying microencapsulation of orange aroma", *International Agrophysics* 33, 397–405 (2019), [doi:10.31545/intagr/110857](https://doi.org/10.31545/intagr/110857) | Industrial plant, retention, heat check | CC BY-NC-ND 3.0, facts only. Its numbers support our ASSUMED retention and are not design inputs |
| 9 | GEA, [The essence of a flavor factory](https://www.gea.com/en/customer-cases/essence-of-a-flavor-factory/), customer case | Producer and capacity increase | No open licence found, facts only. Vendor text |
| 10 | Bell et al., `chemicals` 1.5.2, module `iapws` ([documentation](https://chemicals.readthedocs.io/chemicals.iapws.html)), IAPWS-95 formulation; underlying work Wagner and Pruß (2002), not read here | Water and steam enthalpies | MIT |

**Not used:** the Ullmann and Kirk-Othmer chapters were not read. Only their topic is noted on the issue. The
[Southwest Research Institute page](https://www.swri.org/industries/microencapsulation) linked there describes development services and gives no
process data.
