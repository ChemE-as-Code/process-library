# Vinegar manufacture

[Issue #811](https://github.com/ChemE-as-Code/process-library/issues/811) is an
unreviewed discovery brief under
[#174](https://github.com/ChemE-as-Code/process-library/issues/174).
No process ID is reserved. Maturity and review are not assessed.
Numbers in brackets refer to the source register.

## Selected product and boundary

**Product.** White distilled (spirit) vinegar at **10 g acetic acid per
100 mL**, sold in bulk as "100 grain" (10 grain is 1 g per 100 mL).
A US plant ships finished white distilled vinegar at 5 to 15% acetic acid,
bottled or in drums, totes and tankers [1, p. 20]. The choice of 10 g within
that range is **ASSUMED**. US guidance defines spirit vinegar as the acetous
fermentation of dilute distilled alcohol and expects at least 4 g acetic acid
per 100 mL [2, pp. 1–2].

**Functional unit.** 1 m³ of this vinegar at the plant gate. It holds 100 kg
of acetic acid.

**Inside the boundary.** Mash preparation, submerged fermentation, vent
condensing and scrubbing, filtration, dilution, bulk storage and loading
into a road tanker.

**Outside the boundary.** Packaging is **out**: no bottles, caps, drums,
labels, filling line or filling losses. Ethanol production, distribution and
wastewater treatment are also out.

**Alcohol feed.** Purchased food-grade ethanol, counted as anhydrous. Water
in the delivered ethanol is part of the water line. Two library processes
make ethanol, and neither can be linked without a further check:

- `bioethanol-1` makes fuel ethanol from corn by fermentation. It is the
  closer match, but its product has no food-grade specification or
  congener limits. A rectification step or a supplier specification is needed.
- `ethanol-1` hydrates ethylene. US policy allows synthetic ethanol in vinegar
  but calls the label terms "grain alcohol" and "neutral grain spirits"
  misleading for it [3, Policy]. Rules in other markets are **OPEN**.

**Variants, not sized here.** Retail strength at 5 g per 100 mL (the same
vinegar with more water), high-strength vinegar above 15 g per 100 mL from
two-stage fermentation [5], and wine, cider, malt, rice and organic vinegars.

**Not the same as `acetic-acid-1`.** That process carbonylates methanol to
glacial acetic acid. This one oxidises ethanol with bacteria and sells a
dilute food product. Feedstock, reactor and product specification all differ.

## Routes

| Route | Role here | Industrial evidence |
| --- | --- | --- |
| Submerged aerobic fermentation in an aerated tank (acetator) | **Reference case** | Lyndonville, New York: up to four acetators on an ethanol mash, each with a bottom impeller. Ethanol is fed during the cycle, which ends at 13.5–15.5% acetic acid after about 32–52 h [1, p. 24]. Chicago, Illinois: 22 acetators with scrubbers [6, ¶31]. |
| Trickling generator | Variant | Sodus, New York: five generators and one acetator, fed with wine or fermented stock, in primary and secondary stages [7, pp. 23–24]. |
| Surface culture (Orléans barrels) | Variant | Traditional method, with vinegar drawn from the barrels every 8 to 10 days. Traditional methods as a group do not pass about 8–10% (w/v) acetic acid [8, §4.1]. No plant data found. |

The reference case follows Example I of a patent by the acetator maker
Frings [4]. It uses one tank stage with repeated partial discharge. The
Lyndonville plant feeds ethanol during the cycle instead, so the two
schedules differ.

| Step | Mode |
| --- | --- |
| Mash preparation | Blend ethanol, water, nutrients and some raw vinegar for each charge. |
| Fermentation | Aerate and cool without a break. At the end of each cycle, draw off part of the tank and refill it slowly with mash. The bacteria left behind start the next cycle. |
| Vent treatment | Condense and scrub the exhaust air, and return the liquid to the mash. |
| Filtration | Pass raw vinegar through a membrane filter. Lyndonville filters before storage [1, p. 24], and Sodus uses ceramic cross-flow membranes [7, p. 24]. |
| Dilution and loading | Add water to reach 10 g per 100 mL, store and load. |

## Stoichiometry and yield

Main reaction: **C₂H₅OH + O₂ → CH₃COOH + H₂O**

Molar masses are 46.07, 32.00, 60.05 and 18.02 g/mol [9].

- Most acid possible: 60.05 / 46.07 = **1.304 kg acid per kg ethanol**.
- Least ethanol possible: 46.07 / 60.05 = **0.767 kg ethanol per kg acid**.
- Oxygen: 32.00 / 60.05 = 0.533 kg per kg acid.

Side reaction, complete oxidation: C₂H₅OH + 3 O₂ → 2 CO₂ + 3 H₂O.

**Yield from Example I** [4, col. 3 l. 65 to col. 4 l. 42]. A tank holding
24,000 L gives up 6,500 L every 27 h and takes the same volume of mash.

| | Mash in | Vinegar out |
| --- | ---: | ---: |
| Acetic acid, g per 100 mL | 1.0 | 14.30 |
| Alcohol, vol% | 14.0 | 0.20 |
| Ethanol, g/L at 0.7894 kg/L [10] | 110.5 | 1.6 |

1. Acid formed = 143.0 − 10.0 = 133.0 g/L.
2. Ethanol used up = 110.5 − 1.6 = 108.9 g/L, which could give
   108.9 × 1.304 = 142.0 g/L of acid.
3. Yield on ethanol used up = 133.0 / 142.0 = **93.7%**.
4. Yield on ethanol charged = 133.0 / (110.5 × 1.304) = **92.3%**.

These yields are calculated here, not stated in the patent. They take the
two volumes as exactly equal. If the vinegar volume were 1% larger, the
yield would rise by about one percentage point. Two-stage examples in an
earlier Frings patent report 96% on alcohol [5, col. 7 ll. 14–16 and col. 9
l. 25], without saying how it was measured.

**Where the rest goes.** The 6.3% shortfall is ethanol and acid carried off
by the air, ethanol burned to CO₂, and cell growth. No open source found
gives the split. This brief assumes half leaves as ethanol vapour and half
burns to CO₂ (**ASSUMED**), and counts no cell mass or acid vapour.

## Screening balance

Basis: 1 m³ of vinegar at 10 g per 100 mL.

**Inputs that are not sourced (ASSUMED).** Filter loss of 1% of the raw
vinegar. Densities of 1.013 kg/L for the product, 1.018 kg/L for raw vinegar,
1.05 kg/L for acetic acid and 0.998 kg/L for water. Volumes add on mixing.
Process air is dry, at 20 °C and 1 atm. The vent leaves saturated with water
at 30 °C. The mash gets its acid from recycled raw vinegar. No credit is
taken for scrubber recovery.

1. Raw vinegar to filtration = 100 / (143.0 × 0.99) = 0.7064 m³.
2. Each m³ of mash needs 10 kg of acid, which is 10 / 143.0 = 0.0699 m³ of
   recycled raw vinegar. Mash volume = 0.7064 / (1 − 0.0699) = 0.7595 m³,
   and the recycle is 0.0531 m³.
3. Acid formed = 133.0 × 0.7595 = 101.0 kg.
   Product takes 100.0 kg and the filter residue 1.0 kg.
4. Fresh ethanol = 0.7595 × 110.5 − 0.0531 × 1.6 = **83.85 kg**.
5. Ethanol turned to acid = 101.0 × 0.7671 = 77.49 kg. Left in the raw
   vinegar: 0.7064 × 1.58 = 1.12 kg. Shortfall = 83.85 − 77.49 − 1.12 =
   5.25 kg, split into 2.62 kg to vent and 2.62 kg burned.
6. Oxygen used = 77.49 × 0.6946 + 2.62 × 2.084 = 59.3 kg.
   CO₂ = 2.62 × 1.911 = 5.0 kg.
7. Air = 90 m³/h × 27 h / 6.5 m³ = 373.8 m³ per m³ of mash [4, col. 4 l. 1].
   For 0.7595 m³ that is 283.9 m³, or 342.0 kg at 1.2046 kg/m³ [10].
   It brings 79.1 kg of oxygen at 23.14% by mass (**ASSUMED** dry-air
   composition), so 75% of the oxygen is used.
8. Water vapour in the vent = 7.8 kg, from 4.247 kPa vapour pressure [10].
9. Mash water = (759.5 − 106.3 ethanol − 7.2 acid) L × 0.998 = 644.7 kg.
   The recycle supplies 45.7 kg of it. Dilution takes
   (1,000 − 699.3) L × 0.998 = 300.1 kg.
   Fresh water = 644.7 − 45.7 + 300.1 = 899.1 kg.
10. Nutrients = 1.5 g/L of mash [4, col. 4 ll. 14–15] = 1.1 kg.

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Ethanol, as anhydrous | 83.9 | Vinegar, 1 m³ | 1,013.0 |
| Water | 899.1 | Wet filter residue | 7.2 |
| Nutrients | 1.1 | Vent: nitrogen, argon and unused oxygen | 282.7 |
| Dry process air | 342.0 | Vent: water vapour | 7.8 |
| | | Vent: CO₂ | 5.0 |
| | | Vent: ethanol | 2.6 |
| **Total** | **1,326.1** | **Total** | **1,318.3** |

**Open residual: 1,326.1 − 1,318.3 = 7.8 kg, or 0.6% of the input.** Water
was worked out from volumes and not adjusted to close the table. The assumed
densities, the additive volumes and the equal tank volumes all feed into the
residual. Closure does not test the yield or the loss split, because both
enter the two sides together.

Actual ethanol demand is 83.85 / 100 = **0.839 kg per kg of acetic acid in
the product**, against the 0.767 kg minimum.

| Change to one assumption | Effect per m³ |
| --- | --- |
| Yield of 96% on ethanol charged [5] | Ethanol falls from 83.9 to about 80.7 kg. |
| Scrubber returns 84.7% of the vented ethanol, the lowest result in [6, Table 2] | Ethanol falls to about 81.6 kg. |
| Whole shortfall vented | Oxygen 53.8 kg, CO₂ 0 kg, vented ethanol 5.2 kg. |
| Whole shortfall burned | Oxygen 64.8 kg, CO₂ 10.0 kg, vented ethanol 0 kg. |

Cleaning water, scrubber water and filter cleaning chemicals are left out.
Condensate return is not credited.

## Aeration and cooling

**Air rate.** Example I uses 90 m³/h on 24 m³ of liquid, or 3.75 m³/h per m³.
This lies within the 2.5–6 m³/h per m³ that the patent quotes from earlier
work [4, col. 3 ll. 24–27]. The patent does not give the temperature and
pressure of the air volume.

**Aeration electricity: OPEN.** No openly licensed measurement was found. An
equipment supplier publishes consumption figures [11], but its page has no
open licence, so none are used. What is needed is measured power for the
aerator, or an oxygen transfer rate per kWh for a self-priming aerator in
vinegar. Demand per m³ is then 59.3 kg of oxygen divided by that rate.

**Cooling duty, calculated.** Heats of formation in water at 25 °C, in
kcal/mol [12]: ethanol −68.9, acetic acid −116.10, water −68.315, and CO₂
gas −94.051.

- Acid formation: −116.10 − 68.315 + 68.9 = −115.5 kcal/mol, or
  **−483 kJ per mol**, which is 8.05 MJ per kg of acid.
- Complete oxidation: 2 × (−94.051) + 3 × (−68.315) + 68.9 =
  −324.1 kcal/mol, or −1,356 kJ per mol.
- Per m³ of vinegar: 101.0 kg × 8.05 = 813 MJ, plus 2.62 kg / 46.07 g/mol ×
  1,356 kJ/mol = 77 MJ. Total: **about 890 MJ**.
- The loss split moves this from 813 MJ (all vented) to 967 MJ (all burned).

Agitator power adds to this duty and evaporation into the air lowers it.
Neither is included. At the end of the cycle, Example I gains 0.16 g per
100 mL each hour [4, col. 4, last table row at 27 h]. In 24,000 L that is
38.4 kg/h of acid and 86 kW of reaction heat, so the peak sizes the coil.
The review gives a working temperature of 30–31 °C [8, §4.2.1]. That is close
to summer cooling-tower water, so the need for chilled water is **OPEN**.

## Emissions, safety and waste

**Not assessed.** What the sources show:

- The vent carries ethanol, acetic acid and acetaldehyde. The Lyndonville
  permit names all three and requires scrubbers on the acetators
  [1, pp. 1 and 24]. Acetaldehyde is not in the balance above.
- Tested scrubbers at the Chicago plant removed 84.7–90.3% of volatile
  organic material [6, Table 2].

**OPEN:** ethanol storage and ignition hazards, exposure limits, materials
for warm acetic acid, scrubber water flow, and the load of cleaning water
and filter residue. `utility-wwtp` is a candidate for the wastewater once
that load is known.

## What a Tier 1 entry still needs

1. A named plant with capacity, tank count and annual hours. Example I gives
   one tank only: 768 kg/d of acid formed, or about 7.6 m³/d of product.
2. A measured ethanol balance over whole cycles, with vent ethanol, acetic
   acid, acetaldehyde and CO₂.
3. Measured aerator power and cooling water conditions.
4. A food-grade ethanol specification and a decision on the link to
   `bioethanol-1`.
5. Nutrient recipe, filter loss and cleaning water from an operating plant.
6. Measured densities, and a vapour–liquid model for dilute ethanol, acetic
   acid and water for the vent, condenser and scrubber.
7. A decision on how to model a repeated-discharge cycle. Proposed
   [ADR 0035](../adr/0035-batch-processes-on-a-dedicated-train.md) covers
   batch processes on a dedicated train.
8. The Louisville permit named in the issue. It may supply item 1.

`coverage.yaml` has no entry for vinegar.

## Source register

All sources were accessed on 28 December 2026.

| No. | Source | Read | Access and reuse |
| --- | --- | --- | --- |
| 1 | [New York State air permit 8-3438-00010/02001, Mizkan America, Lyndonville](https://extapps.dec.ny.gov/data/dar/afs/permits/834380001002001_r0.pdf), effective 18 April 2019. Printed page numbers. | Pages cited | Open access, no open licence found. Facts used as industrial evidence, not as balance inputs. |
| 2 | [US FDA, CPG Sec. 525.825, Vinegar, Definitions](https://www.fda.gov/media/71937/download) | In full | US government work |
| 3 | [US FDA, CPG Sec. 555.100, Alcohol; Use of Synthetic Alcohol in Foods](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/cpg-sec-555100-alcohol-use-synthetic-alcohol-foods) | Background and policy | US government work |
| 4 | [US 4,503,078, Frings, 1985](https://patents.google.com/patent/US4503078A/en) | Columns 3–6 from the page images, the rest as online text | US patent, text typically free of copyright under the USPTO terms of use. Facts only. |
| 5 | [US 4,076,844, two-stage process](https://patents.google.com/patent/US4076844A/en) | Columns 7–10 from the page images | As source 4 |
| 6 | [US EPA, consent agreement CAA-05-2024-0026, Fleischmann's Vinegar, Chicago](https://yosemite.epa.gov/OA/RHC/EPAAdmin.nsf/Filings/8D11156467FEF07A85258AD7007E698C/$File/CAA-05-2024-0026_CAFO_FleischmannsVinegarCompanyInc_ChicagoIllinois_20PGS.pdf) | Paragraphs 15–57 | US government legal record. Test results come from the company. |
| 7 | [New York State air permit 8-5442-00047/02002, Mizkan America, Sodus](https://extapps.dec.ny.gov/data/dar/afs/permits/854420004702002_r0.pdf), effective 14 January 2021. Printed page numbers. | Pages cited | As source 1 |
| 8 | [Román-Camacho et al., Foods 12 (2023) 3705](https://doi.org/10.3390/foods12193705) | §§3.2, 4.1 and 4.2.1 | CC BY 4.0 |
| 9 | `chemicals` Python package | Molar masses | MIT |
| 10 | CoolProp Python package, default equations of state | Density of ethanol and air at 20 °C and 1 atm, vapour pressure of water at 30 °C | MIT. The underlying papers were not read here. |
| 11 | [Vogelbusch Biocommodities, White Vinegar Plants](https://www.vogelbusch-biocommodities.com/en/technology/vinegar-process-plants/white-vinegar-technology/) | Web page | Company copyright. No values used. |
| 12 | [NBS Technical Note 270-3 (1968)](https://nvlpubs.nist.gov/nistpubs/Legacy/TN/nbstechnicalnote270-3.pdf), pp. 13 (water), 106 (CO₂), 133 (acetic acid) and 138 (ethanol) | Page images | US government work |

**Not read.** The [Louisville permit O-0461-20-M](https://louisvilleky.gov/sites/default/files/2026-03/20260210-permit-O-0461-20-M-R2.ADA_.pdf#page=2)
named in the issue: the server refused access (HTTP 403) and the web archive
returned no copy (HTTP 404).
[Vinegar, Ullmann's Encyclopedia](https://doi.org/10.1002/14356007.a27_403.pub2)
is a discovery pointer only. No encyclopedia or licensed inventory values
are used.
