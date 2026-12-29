# Dispersants: polycarboxylate ether solution for concrete

[Issue #955](https://github.com/ChemE-as-Code/process-library/issues/955) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · priority P3

**Proposed brief, unreviewed.** Calculation maturity is not assessed and no process ID is reserved.

**Recommendation: model a 40% solution of a polycarboxylate ether (PCE), the dispersant in modern concrete
superplasticisers.** It is made in two steps. Ethylene oxide is added to isoprenol, an unsaturated alcohol, to give a long
polyether with one double bond (the *macromonomer*). This is then copolymerised with acrylic acid in water.

**One tonne of solution takes about 324 kg of ethylene oxide, 46 kg of acrylic acid, 13 kg of isoprenol and 46 kg of 50%
caustic soda.** The rest is mostly water. These figures scale up one laboratory recipe from a patent [1]; they are not
plant data.

**Ethylene oxide dominates.** It supplies about 81% of the active solids, most of the reaction heat and the main hazard.

**The main gaps** are plant electricity and steam, residual monomers, cleaning losses, and a library source of isoprenol.

Numbers in brackets refer to the [source register](#source-register). **ASSUMED** marks our own choices, *calculated* marks
our arithmetic, and **OPEN** marks what we could not source. Tonnes are metric. Patents are cited as column:line.

## Why this product

"Disperse systems and dispersants" is a class, not a product. We compared the saleable candidates:

| Candidate | Status in the library | Decision |
| --- | --- | --- |
| **PCE solution for concrete** | None. The [concrete brief](928-concrete.md) counts its admixture as zero | **Selected.** The main feeds, ethylene oxide, acrylic acid and caustic, are library products |
| Low-molar-mass sodium polyacrylate | `polyacrylic-acid-1` | Already modelled |
| Naphthalenesulfonate-formaldehyde condensate | [Brief for #1499](1499-naphthalenesulfonate-formaldehyde-condensates.md) | Already covered |
| Lignosulfonate | No own entry. Feed of the [vanillin brief](812-vanillin.md) | Not selected. A by-product of sulfite pulping, so it belongs with a pulp mill (#1132) |
| Emulsifiers | [Brief for #967](967-emulsions.md) | A different use |

### Difference from `polyacrylic-acid-1`

| | `polyacrylic-acid-1` | This brief |
| --- | --- | --- |
| Polymer | Acrylic acid only (homopolymer) | Acrylic acid backbone with polyether side chains |
| Share of acrylic acid in the solids | Nearly all | About 11% (*calculated*, 45.6 / 400) |
| Molar mass, weight average | 4,000–5,000 g/mol, ASSUMED target (its D-001) | 35,000 g/mol [1, 24:14] |
| Reaction | 90 °C, persulfate and hypophosphite (its D-001, D-002) | 60 °C, hydrogen peroxide, ascorbic acid and a thiol |
| Ethylene oxide | None | Main feed, needs a pressure reactor |

The aqueous reactor, the caustic step and the storage are similar and could reuse that design.

## Product

| Item | Reference case | Basis |
| --- | --- | --- |
| Polymer | Copolymer of acrylic acid and isoprenol ethoxylate, partly sodium salt | [1, Example 6] |
| Side chain | About 50 ethylene oxide units, nominal | [1, 21:36–38]. The charge gives 48.4 (*calculated*) |
| Molar mass, weight average | 35,000 g/mol, against polyethylene glycol standards | [1, 24:14; 19:51–54] |
| **Strength** | **40% active solids** | Selected. Superplasticisers are typically sold at 30–45% [2, p. 1] |
| pH | 6.5 | [1, 24:9] |
| Use | Cement dispersant, for less water or better flow in concrete | [2, p. 1] |
| **Functional unit** | **1,000 kg of solution at the plant gate, with 400 kg of active solids** | Bulk, unpackaged |

**"Active solids" means everything that does not evaporate.** It includes unreacted macromonomer, polyethylene glycol and
salts, not only the copolymer. The [material balance](#how-much-of-the-solids-is-copolymer) shows the difference.

A finished admixture may also hold defoamer, biocide or retarder. We leave these out.

## Routes and demonstrated scale

### Routes to PCE

| Route | Demonstrated scale | Decision |
| --- | --- | --- |
| **A. Macromonomer from an unsaturated alcohol, then copolymerisation in water** | Macromonomers of this type (from methallyl alcohol or isoprenol) sold **790 kt in China in 2015**, 88% of its PCE macromonomer market, as reported by the producer Oxiranchem [3, slide 9]. That company made 565 kt of polyether monomer in 2018 [4, p. 3] | **Reference** |
| B. Polyacid grafted with a polyglycol ("post-ester") | Chryso, Sermaises, France: batch production in five reactors, with 2,800 kW as the largest of four cooling towers [5, pp. 16–17]. Output **OPEN** | Variant |
| C. Macromonomer by esterifying methoxy polyethylene glycol, then copolymerisation | The main type in China before 2010 [3, slide 9]. Current share **OPEN** | Variant. The review [6, sections 2.2 and 2.4] describes direct esterification and ester exchange |
| D. As A, with a vinyl ether macromonomer, cooled to 20 °C | Glass reactor only [7, 6:38–62]. Commercial scale **OPEN** | Variant. Acid dosing takes 10 min, but conversion was 85% [7, 7:1–5] |

Route A wins on scale and on published data: one patent covers both steps with charges and analyses [1].

**Limits of this evidence.** The Chinese figures come from a producer and a market report, not from official statistics.
They cover the macromonomer, not the finished PCE, and they group isoprenol with methallyl alcohol. The split is **OPEN**.
Three industrial samples from BASF and its successor MBCC were ether-based PCEs or had polyether side chains [8, 9], which
fits route A but does not prove it.

### Scale of the other dispersants

| Dispersant | Demonstrated scale |
| --- | --- |
| Lignosulfonate | LignoTech South Africa: 180,000 t/a of dry substance in 2018, to be cut to 130,000 t/a from 2021 [10]. Later status not checked |
| Naphthalenesulfonate condensate | **OPEN**, also in the [brief for #1499](1499-naphthalenesulfonate-formaldehyde-condensates.md) |
| Sodium polyacrylate | **OPEN**. The 13.73 kt/a of `polyacrylic-acid-1` is a model size, not a plant |

## Boundary and process chain

**In:** ethylene oxide, isoprenol, acrylic acid, caustic soda, small additives, demineralised water, nitrogen, steam,
electricity and cooling.
**Out:** PCE solution, water from drying the catalyst, vent gas, wash water and off-spec product.
**Outside:** production of the feeds, blending with other admixtures, packaging, transport and concrete mixing.

The boundary can be cut after step 3. Many concrete admixture plants may buy the macromonomer, as the Sermaises site
lists polyglycol among its raw materials [5, p. 17]. The table of feeds gives both options.

| Step | What happens | Reference value |
| --- | --- | --- |
| 1. First ethoxylation | Ethylene oxide is dosed into isoprenol with solid caustic as catalyst, up to about 10 units | 120 °C, 8.5 h dosing, 1 h hold [1, 20:5–12] |
| 2. Catalyst addition and drying | More caustic is added as a 49% solution. Vacuum removes the water | 100 °C, 40 Torr, 1 h [1, 21:25–30] |
| 3. Second ethoxylation | Ethylene oxide is dosed again, up to about 50 units | 95 °C, 20 h dosing, 1 h hold [1, 21:32–35] |
| 4. Charge | Macromonomer, water, a little acrylic acid and acetic acid are heated | 60 °C [1, 23:63–66] |
| 5. Copolymerisation | Peroxide is added at once. Acrylic acid is dosed, and in parallel ascorbic acid with the thiol | 60 °C, 3 h for the acid, 3.5 h for the reductant, 1 h hold [1, 23:66–24:7] |
| 6. Neutralisation | Cool, then add caustic | At most 50 °C, to pH 6.5 [1, 24:7–10] |
| 7. Dilution and storage | Add water, mix, filter | **ASSUMED**. Filtration losses **OPEN** |

**Why two ethoxylation steps?** The batch grows 6.05-fold in step 1 and 4.26-fold in step 3 by mass, or nearly 26-fold in
all (*calculated*). One vessel could hardly be stirred and cooled over that range.

**Why 95 °C and little catalyst in step 3?** High temperature moves the double bond to a position that barely
polymerises. The patent compares [1, Table 1, cols. 21–22; Table 2, cols. 25–26]:

| Step 3 conditions | Polyethylene glycol, % | Isomer, % | Copolymer share of the polymers, % |
| --- | ---: | ---: | ---: |
| **95 °C, 500 ppm catalyst (reference)** | **4.1** | **1.3** | **93.4** |
| 95 °C, 2,000 ppm catalyst | 3.8 | 3.0 | 92.9 |
| 120 °C, 500 ppm catalyst | 6.1 | 7.3 | 88.7 |

Polyethylene glycol comes from ethylene oxide that reacts with water instead of isoprenol, so all feeds must be dry.

## Material balance

### Patent charges

**Macromonomer.** Step 1 uses 1,000 g of isoprenol, 5,050 g of ethylene oxide and 3.0 g of caustic [1, 20:6–9]. Step 3 uses
1,039 g of that product, 4.1 g of 49% caustic and 3,386 g of ethylene oxide [1, 21:25–33]. If nothing is lost
(**ASSUMED**), this gives (*calculated*):

| Per 1,000 kg of macromonomer | kg |
| --- | ---: |
| Isoprenol | 38.8 |
| Ethylene oxide | 960.7 |
| Sodium hydroxide, pure | 0.6 |

The caustic works out at 570 ppm, close to the 500 ppm the patent states.

**Polymer batch,** Example 6 [1, 23:61–24:10]:

| Charge | g |
| --- | ---: |
| Water in the reactor | 76.9 |
| Macromonomer | 149.3 |
| Acrylic acid: 0.27 g at the start and 24.9 g of 80% solution | 20.19 pure |
| Acetic acid | 0.72 |
| Hydrogen peroxide, 11.9 g of 2.0% solution | 0.24 pure |
| Ascorbic acid | 0.3 |
| 3-Mercaptopropionic acid (chain-transfer agent) | 1.1 |
| Water with the last two | 35.8 |
| Caustic, 30% solution, to pH 6.5 | Amount not given |

As a check, the acid counted as sodium acrylate is 26.35 g, and 149.3 / (149.3 + 26.35) = 85.0%. This matches the 85/15 ratio
in the patent's Table 2.

### Assumptions

- **Caustic neutralises 85% of all acid groups** (**ASSUMED**), counting the catalyst. The patent gives only the pH.
- We use 50% caustic, as from `chlor-alkali-1`, instead of 30%. Dilution water makes up the difference.
- All acids stay in the solids. Unreacted acrylic acid is counted there too.
- Hydrogen peroxide ends as water (**ASSUMED**).
- The reference case has no loss of product, ethylene oxide or water. The sensitivity table shows a 1% loss.

### Per 1,000 kg of solution

| Stream | In, kg | Out, kg |
| --- | ---: | ---: |
| Ethylene oxide | 323.80 | |
| Isoprenol | 13.07 | |
| Catalyst caustic, pure | 0.19 | |
| Water with the catalyst, removed under vacuum | 0.16 | 0.16 |
| *Subtotal: macromonomer, internal* | *(337.06)* | |
| Acrylic acid | 45.58 | |
| Acetic acid | 1.63 | |
| 3-Mercaptopropionic acid | 2.48 | |
| Ascorbic acid | 0.68 | |
| Hydrogen peroxide, pure | 0.54 | |
| Caustic soda, 50% | 46.06 | |
| Water in the recipe | 292.01 | |
| Dilution water | 273.97 | |
| **PCE solution, 40% active solids** | | **1,000.00** |
| **Total** | **1,000.17** | **1,000.16** |

The 0.01 kg difference is rounding. **The residual is zero by construction,** because dilution water is found by
difference. It checks the arithmetic, not a plant.

**Water, as a second account** (*calculated*):

| Source | kg |
| --- | ---: |
| Recipe water | 292.01 |
| Dilution water | 273.97 |
| Water in the 50% caustic | 23.03 |
| Water formed by neutralisation | 10.46 |
| Hydrogen peroxide, counted as water | 0.54 |
| **Water in the product** | **600.01** |

This matches the 600 kg in the product. The product also holds 13.3 kg of sodium.

**Without dilution the batch has 53% solids** with 30% caustic, or 55% with 50% caustic (*calculated*). No evaporator is
needed.

### How much of the solids is copolymer

The patent's 93.4% is a peak-area share: copolymer over all polymers, including polyethylene glycol [1, 19:62–67]. If area
equals mass (**ASSUMED**), 400 kg of active solids hold (*calculated*):

| Part | kg | Steps |
| --- | ---: | --- |
| Copolymer | 369.2 | 93.4% of the 395.3 kg of polymers |
| Polyethylene glycol | 13.8 | 4.1% of 337.06 kg of macromonomer |
| Unreacted macromonomer and isomer | 12.3 | The rest |
| Additives, as acids and salts | 4.7 | |

This means 96% of the macromonomer reacted. **Industrial samples show less: 82–86%** [8, Table 1; 9, Table 2]. At 85%, the
same tonne holds only 333 kg of copolymer and 48 kg of unreacted macromonomer. The feeds do not change, but the
performance per tonne may. **Compare products by effect in concrete, not only by solids.**

**A check on the charge.** The recipe gives 1.7 mmol of acid groups per gram of solids (*calculated*). Titration at pH 12
gave 1.0, 1.6 and 1.8 for the three industrial samples [8, Table 2; 9, Table 3]. The recipe lies within that range.

### Sensitivity

Each row is a full recalculation, and each one closes. All changed inputs are **ASSUMED**, except the recipe of Examples 1
and 4.

| Case | Ethylene oxide, kg | Isoprenol, kg | Acrylic acid, kg | Caustic 50%, kg | Recipe and dilution water, kg |
| --- | ---: | ---: | ---: | ---: | ---: |
| **Reference** | **323.8** | **13.1** | **45.6** | **46.1** | **566.0** |
| 70% of acid groups neutralised | 325.6 | 13.1 | 45.8 | 38.1 | 571.8 |
| 100% neutralised | 322.0 | 13.0 | 45.3 | 54.0 | 560.3 |
| 1% of the solution lost | 327.1 | 13.2 | 46.0 | 46.5 | 571.7 |
| 2,000 ppm catalyst, recipe of Examples 1 and 4 [1, 20:43–54; 23:5–24] | 326.6 | 12.8 | 46.0 | 43.2 | 567.9 |
| 30% solids | 242.9 | 9.8 | 34.2 | 34.5 | 674.5 |
| 50% solids | 404.8 | 16.3 | 57.0 | 57.6 | 457.5 |

- **In the loss case,** 10.1 kg of solution leaves as waste.
- **Strength matters most.** Always state the solids when comparing figures per tonne of solution.
- **If the macromonomer is bought,** replace the ethylene oxide, isoprenol and catalyst by 337.1 kg of macromonomer.

## Heat and energy

**No measured plant energy was found.** Electricity and steam are **OPEN**. The reaction heats below are *calculated* per
tonne of solution.

| Source of heat | Basis | MJ |
| --- | --- | ---: |
| Ethoxylation | 7.35 kmol × 92 kJ/mol, the value of `fatty-alcohol-ethoxylates-1` | 676 |
| Acrylic acid polymerisation | 0.633 kmol × 72.5 kJ/mol [11, abstract] | 46 |
| Macromonomer polymerisation | 0.152 kmol × 72.5 kJ/mol, **ASSUMED** equal to acrylic acid | 11 |
| Neutralisation | 0.576 kmol × 58.2 kJ/mol, as in D-003 of `polyacrylic-acid-1` | 34 |
| **Total** | | **767** |

- **Ethoxylation gives 88% of the heat.** With the 88 and 115 kJ/mol quoted in the ethoxylate design, it would be 647 or
  845 MJ.
- **Cooling.** The total equals about 18 t of cooling water at a 10 K rise (**ASSUMED**), before any heat is used.
- **Heating is small.** Warming the polymer charge from 20 to 60 °C takes about 56 MJ, with heat capacities of 4.18 kJ/(kg K)
  for water and 2.0 for organics (**ASSUMED**).
- **Heat can be reused.** The ethoxylation runs at 95–120 °C, so a hot-water loop could cover this need if the batches are
  timed to match.
- **Electricity, OPEN:** stirring or loop pumps, vacuum, nitrogen, chilling of ethylene oxide, and product pumps.

**A published eco-profile exists but does not fill the gap.** The European admixture association gives 16 MJ of total energy
per kg for superplasticisers [2, p. 1]. It averages four polymer types with data from 2000–2001, and it includes the feeds.

## Emissions, wash water and residues

**Residual monomers**

- **Ethylene oxide** left in the macromonomer: **OPEN**. The patent holds the batch for 1 h but reports no residue. A
  nitrogen and vacuum strip, as in `fatty-alcohol-ethoxylates-1`, may be needed.
- **Acrylic acid** in the solution: **OPEN**. The patent measures only the polymer peaks.
- **1,4-Dioxane** from ethoxylation: **OPEN**.

**Vents.** At Sermaises (route B), the extraction stack of polymer workshops 1–3 may emit at most 110 mg/Nm³ and 0.583 kg/h of
non-methane organics [12, p. 7]. A 2022 measurement found 177 mg/Nm³, and 2.82 mg/Nm³ of formaldehyde
[13, points 12 and 13]. Two reactors vented without collection at that time [13, point 14]. **This is another route and
several products, so it is a warning, not an emission factor.**

**Wash water**

- Batch reactors need cleaning, and we found no volume per tonne. **OPEN.**
- *Illustration:* if 1% of a tonne of solution goes to the drain, that is 4 kg of solids. Counted as polyethylene oxide, it
  needs 1.82 kg of oxygen per kg, or about 7 kg of COD.
- Sermaises treats rinse water by evaporation, sends the concentrate off site and reuses the distillate
  [5, p. 20]. Its tanker wash uses about 770 m³/a [5, p. 20].
- Biodegradability of the polymer is **OPEN**.

## Hazards

**Not assessed.** This is a starting list, not a hazard review.

| Topic | What we know |
| --- | --- |
| Ethylene oxide exposure | US limits: 1 ppm over 8 h and 5 ppm over 15 min [14] |
| Ethylene oxide inventory | US process safety threshold 5,000 lb (2,268 kg) [15]. US risk management threshold 10,000 lb (4,536 kg) [16] |
| Ethylene oxide build-up | Each 1% by mass that has not reacted can heat the batch by about 10 K (*calculated*: 92 kJ/mol, 2.0 kJ/(kg K) **ASSUMED**). Interlocks must stop dosing if reaction, cooling or stirring fails |
| Copolymerisation | If all monomer reacted at once without cooling, the batch would heat by about 28 K, to 88 °C (*calculated*). Slow dosing keeps the stored heat lower |
| Acrylic acid storage | Can polymerise. Sermaises stores it in a 45 m³ tank, where a temperature detector triggers inhibitor injection and the acid can be recirculated [17, points 3 and 12] |
| Caustic, peroxide, thiol | Corrosive, oxidising and strong-smelling feeds. Peroxide must be kept apart from the ascorbic acid and thiol |

The `fatty-alcohol-ethoxylates-1` brief discusses runaway, gas-phase explosion and relief for the same chemistry. A model of
this product should start from it.

## Library interfaces

This brief changes none of these files.

| Interface | Use |
| --- | --- |
| `ethylene-oxide-1` | **Main feed.** 160 kt/a |
| `acrylic-acid-1` | **Main feed.** Glacial grade, 100 kt/a. The effect of its inhibitor is not modelled |
| `chlor-alkali-1` | 50% caustic soda, `sodium-hydroxide` |
| `hydrogen-peroxide-1` | 50% peroxide, diluted to 2%. A minor feed |
| `acetic-acid-1` | A minor feed that neutralises the catalyst |
| `fatty-alcohol-ethoxylates-1` | Design brief with the same ethoxylation chemistry |
| `polyacrylic-acid-1` | Similar aqueous batch reactor |
| [Concrete brief](928-concrete.md) | Main user. Its admixture is set to zero |
| [Dry mortar brief](961-dry-mortars.md) | Possible user of a powder grade, which needs a dryer and is not covered here |

**Missing feeds**

- **Isoprenol** (3-methyl-3-buten-1-ol): no process or open dataset. It could be made from isobutene and formaldehyde, and the
  library has `isobutene-1` and `formaldehyde-1`. By formula, 13.1 kg needs 8.5 kg of isobutene and 4.6 kg of formaldehyde
  (*calculated*, full yield). We read no source for this route.
- **3-Mercaptopropionic acid**: no process.
- **Ascorbic acid**: no process. `lci/open` has a screening estimate.
- **Demineralised water**: 566 kg per tonne. Its required quality is **OPEN**.

**Suggested first size: 50 kt/a of solution** (**ASSUMED**). It would use (*calculated*):

- 16.2 kt/a of ethylene oxide, 10% of `ethylene-oxide-1`
- 2.3 kt/a of acrylic acid, 2% of `acrylic-acid-1`
- 0.65 kt/a of isoprenol
- 674 batches a year of 25 t of macromonomer (**ASSUMED** batch size)

Drying, dosing and hold take at least 22 h per batch in the second ethoxylation reactor. At 8,000 h/a (**ASSUMED**), one
reactor can make 363 batches, so **two are needed**. During dosing, each one must remove about 555 kW. Faster dosing is an
obvious target, but its effect on the isomer is **OPEN**.

## Open points

1. Electricity, steam and cooling per tonne from a plant.
2. Caustic needed to reach pH 6.5. We assumed 85% neutralisation.
3. Residual ethylene oxide, acrylic acid and dioxane, and the limits customers set.
4. Macromonomer conversion at plant scale: 96% from the patent against 82–86% in industrial samples. **This decides how much
   copolymer a tonne holds.**
5. Cleaning water, off-spec product and vent losses.
6. A sourced route to isoprenol, and how isoprenol compares with methallyl alcohol as the starter.
7. Heat of polymerisation of the macromonomer.
8. The requirements of EN 934-2 for superplasticisers. We did not read it.
9. PCE output of a named plant that uses route A.

**Priority: keep P3, but it is ready for a concept model.** Suggested order: write a brief for isoprenol, then model
ethoxylation and copolymerisation as two linked batch sections. Points 1, 4 and 5 decide how far an inventory can be trusted.

## Source register

Read on 29 December 2026. Only facts were taken, restated in our own words. No text, table or figure is copied.

| No. | Source | Used for | Reuse |
| --- | --- | --- | --- |
| 1 | H. Kawakami and N. Itayama, Nippon Shokubai Co., Ltd., [US 8,859,702 B2](https://patents.google.com/patent/US8859702B2/en), *Polymer composition for cement dispersant and method for producing same*, 14 October 2014 | Both process steps, charges, analyses | US patent text, generally free of copyright under USPTO terms. Facts only |
| 2 | European Federation of Concrete Admixture Associations, [Superplasticizing admixtures, doc. 125ETG](https://swe.sika.com/content/dam/dms/se01/e/SuperplasticizerED.PDF), November 2002, copy at Sika Sweden | Usual strength, eco-profile for context | No open licence. Single facts only, none used in the balance |
| 3 | J. Zhu, Liaoning Oxiranchem, [Current situation and development trend of polycarboxylate polyether macromonomer in China](https://pce-conference.org/wp-content/uploads/2017/10/PCE-Conference-Oxiranchem.pdf), slides, Munich, 26 September 2017 | Scale of routes A and C | No open licence. Single facts only, none used in the balance |
| 4 | ResearchInChina, [China polyether monomer industry report, 2019–2025](http://www.researchinchina.com/UpLoads/ArticleFreePartPath/20190513112400.pdf), free extract, May 2019 | Output of one producer | As source 3 |
| 5 | Préfecture du Loiret, [Environmental permit of 25 November 2022 for CHRYSO, Sermaises](https://www.georisques.gouv.fr/webappReport/ws/installations/document/xemUUWbg3XjSxLNrER5q0FaFKOl7lVri), scan | Route B plant, cooling, washing | French public act. Licence not stated in the file, facts only |
| 6 | Y. Xia and others, [Synthesis and modification of polycarboxylate superplasticizers: a review](https://doi.org/10.3390/ma17051092), Materials 17 (2024) 1092 | Route C chemistry | CC BY 4.0 |
| 7 | [US 8,536,252 B2](https://patents.google.com/patent/US8536252B2/en), *Semi continuously operated method for producing copolymers*, 17 September 2013 | Route D | As source 1 |
| 8 | L. Zhang, R. Li, L. Lei and J. Plank, [Characterization data of reference industrial polycarboxylate superplasticizer VP 2020/15.2](https://doi.org/10.1016/j.dib.2021.107657), Data in Brief (2021) 107657 | Industrial sample: conversion, charge | CC BY 4.0 |
| 9 | L. Lei, C. Chomyn, M. Schmid and J. Plank, [Characterization data of reference industrial polycarboxylate superplasticizers](https://doi.org/10.1016/j.dib.2020.106026), Data in Brief 31 (2020) 106026 | Two industrial samples: conversion, charge | CC BY |
| 10 | Borregaard, [LignoTech South Africa](https://cdn.financialreports.eu/financialreports/media/filings/3562/2018/RNS/3562_rns_2018-07-04_7551ab3c-ee5b-4232-8134-6e6e8a7dd2d7.html), stock exchange release, 4 July 2018, copy at FinancialReports | Lignosulfonate scale | Company copyright. Single facts only |
| 11 | S. Remke, G. Sant and T. Gädt, [Isothermal heat flow calorimetry for one-step determination of polymerization heat and rate of poly(acrylic acid) at varying pH](https://doi.org/10.1039/d5ra09826b), RSC Advances (2026) | Heat of polymerisation, acidic case | CC BY 3.0 |
| 12 | Préfecture du Loiret, [Supplementary order for CHRYSO FRANCE, Sermaises](https://www.loiret.gouv.fr/sites/default/files/contenu/telechargement/77557/596527/file/APC.pdf), 21 August 2025 | Emission limits | As source 5 |
| 13 | DREAL Centre-Val de Loire, [Inspection report on CHRYSO, visit of 5 May 2023](https://www.georisques.gouv.fr/webappReport/ws/installations/inspection/zBIy4Ba1YpeENDq6xkQpKFTxBrR01atP) | Measured vent concentrations | As source 5 |
| 14 | [29 CFR 1910.1047](https://www.ecfr.gov/current/title-29/section-1910.1047), paragraph (c) | Ethylene oxide exposure limits | US regulation |
| 15 | [29 CFR 1910.119](https://www.ecfr.gov/current/title-29/section-1910.119), Appendix A | Process safety threshold | US regulation |
| 16 | [40 CFR 68.130](https://www.ecfr.gov/current/title-40/section-68.130) | Risk management threshold | US regulation |
| 17 | DREAL Centre-Val de Loire, [Inspection report on CHRYSO FRANCE, visit of 8 April 2026](https://www.georisques.gouv.fr/webappReport/ws/installations/inspection/JtkSURgDyzmwqJ4rJjrZCfrDC59wEQ5B) | Acrylic acid storage | As source 5 |
| 18 | C. Bell and contributors, [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2, function `MW` | Molar masses | MIT |

**Library documents used:** `DESIGN.md` of `polyacrylic-acid-1` (D-001 to D-003) and of `fatty-alcohol-ethoxylates-1` (row
"heat of reaction" and its sources). Their original sources were not read again.

**Not used for any value:** Ullmann,
[Disperse Systems and Dispersants](https://doi.org/10.1002/14356007.a08_577), a discovery pointer from the issue.
