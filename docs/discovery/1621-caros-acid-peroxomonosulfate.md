# Caro's acid and potassium peroxomonosulfate (triple salt) · defined brief for #1621

**Recommend the potassium triple salt, 2 KHSO5·KHSO4·K2SO4, as the reference boundary:** oleum and
strong hydrogen peroxide to Caro's acid under cooling, partial neutralisation with potassium hydroxide
in circulating mother liquor, water removal under vacuum, crystallisation, centrifuge and fluidised-bed
dryer. On-site Caro's acid (peroxomonosulfuric acid, H2SO5) stays a **utility-style variant**.

The working balance needs 148 kg H2O2, 400 kg of 65 % oleum, 225 kg of 96 % sulfuric acid and 478 kg KOH
per t of product. The weakest numbers are **the H2SO5 equilibrium and the loss of active oxygen by
decomposition**. One permitted plant uses about 211 kg H2O2 per t, 42 % more than this balance.

This brief answers issue [#1621](https://github.com/ChemE-as-Code/process-library/issues/1621) under
trackers [#306](https://github.com/ChemE-as-Code/process-library/issues/306) and
[#174](https://github.com/ChemE-as-Code/process-library/issues/174). The candidate ID is not reserved, no
maturity or review is claimed, and acceptance by a person is open. Numbers in brackets refer to the
[source register](#source-register).

## Overlap and interfaces

`coverage.yaml` has no entry for Caro's acid or a peroxomonosulfate, and neither `chemicals/` nor the open
background in `lci/open/` has a record.

| Entry | Relation |
| --- | --- |
| `hydrogen-peroxide-1` | Candidate supplier, but it delivers 50 wt% and the patents here use 70 to 85 wt%. Concentration is a gap |
| `oleum-1` | Candidate supplier. It sells 32 wt% oleum and liquid SO3. Blending them at 51.5 : 48.5 by mass gives the 65 wt% oleum used below |
| `sulfuric-acid-1` | Candidate supplier of the additional acid, and of the acid for the on-site variant |
| `potassium-hydroxide-1` | Candidate supplier of 50 wt% KOH. Design brief only, so no dataset yet |
| `sodium-percarbonate-1` | The library's other solid peroxygen, also a brief. Crystallisation, centrifuge and fluidised-bed drying are reusable ideas. The chemistry is not: percarbonate is alkaline and carries hydrogen peroxide |
| `cyanide-detoxification-1` | Possible consumer of the on-site variant. Its `DESIGN.md` compares Caro's acid with other oxidants and prefers copper-catalysed peroxide for clear liquor |
| [Peroxodisulfates brief](1620-peroxodisulfates.md) | A different anion and an electrolytic route. Peroxodisulfate is an impurity here |

## Route comparison

### On-site Caro's acid

Both options run the reversible reaction `H2SO4 + H2O2 <-> H2SO5 + H2O`. Water pushes it back, so strong
feeds and excess acid help [1].

| | Cooled mixing | Adiabatic static mixing |
| --- | --- | --- |
| Feeds | 98 % H2SO4 and 70 % H2O2, 2 : 1 by mole [2] | 93 % H2SO4 and 70 % H2O2, 2 : 1 to 2.5 : 1 by mole [1] |
| Temperature | Product below 80 °C [2] | Close to 100 °C; violent decomposition from about 98 °C [1] |
| Peroxide converted to H2SO5 | 70 % in one stage, 82 % with peroxide split over three [2] | 68 %, our calculation from the typical product in [1] |
| Holding time | Set by the coolers | 5 s or less [1] |
| Equipment | Ejector mixers, coolers, chilled water [2] | Gravity-fed static mixer, no cooling [1] |
| Best fit | Costly peroxide or limited acid load | Remote sites that use the acid at once |

### Solid potassium triple salt

| Route | Key conditions | Decision |
| --- | --- | --- |
| **Oleum, KOH, vacuum evaporation with crystallisation at about 35 °C** | Caro's acid at 60–70 % H2SO5, extra sulfuric acid, 2.5–3.5 kPa [3] | **Reference** |
| Sulfuric acid, KOH, vacuum evaporation, then cold crystallisation | 95 % acid, 85 % peroxide, evaporation at 25 °C and 1 kPa, crystallisation at 5 °C [4] | Variant. About 0.2 % peroxodisulfate, but stronger peroxide and a chilled crystalliser |
| 20 % oleum and solid potassium carbonate, cold crystallisation | Oxidation at -5 to 0 °C, neutralisation at 15 to 20 °C, crystallisation at 0 to 2 °C [5] | Variant and **benchmark**: the only open plant-level data found. Releases CO2 |
| Product richer in KHSO5 | Mother liquor held at K : S below 1 [6] | Outside; a different product that needs a magnesium stabiliser |

Issue #1621 describes cold crystallisation. Source [3] dispenses with it by holding the mother liquor away
from the triple-salt composition. Both cases belong in the next deliverable.

**Why the triple salt comes first.** It is stable, can be sold and stored, and has a grade to balance
against. On-site Caro's acid is made where it is used, and its dose and excess acid are set by the
consumer. It is best modelled as a small unit inside a process such as `cyanide-detoxification-1`. The
first step is common to both, so the work carries over.

## Basis and boundary

| Item | Value | Status |
| --- | --- | --- |
| Functional unit | 1 t of dry triple salt at **4.7 % active oxygen** | Typical grade; minimum 4.5 % [7, Table 1] |
| Moisture | 0.1 % | Maximum loss on drying [7, Table 1] |
| K : S of the product | 1.25 by mole, as in the ideal triple salt | **ASSUMED**; 1.24 calculated from example 2 of [3] |
| Capacity | 30 kt/a, or 4.17 t/h | **ASSUMED**, the nominal size of [5] |
| Operating hours | 7200 h/a | 300 days of 24 h [5, section 4.1.6] |
| Geography | Europe, chemical site with steam and chilled brine | **ASSUMED** |
| Hydrogen peroxide | 70 wt% | [3, example 1] |
| Oleum | 65 wt% free SO3 | [3, example 1; 6, example 1] |
| Additional sulfuric acid | 96 wt% | [3] |
| Potassium hydroxide | 50 wt% | [4]; [3] prefers 45–50 % |
| Sulfur to peroxide in the first step | 1.074 by mole | [6, example 1] |
| Peroxide converted to H2SO5 | 84.4 % | [6, example 1], laboratory batch |
| H2SO5 recovered as KHSO5 in product | 80 % | [3, example 2]; see the caution below |
| Mother-liquor purge | 50 kg of dissolved salts per t | **ASSUMED** |

**Inside:** peroxide and acid dosing, cooled reactor, neutraliser and vacuum evaporator, crystallisation,
centrifuge, mother-liquor loop and purge, dryer, vent scrubbing, refrigeration and vacuum systems.

**Outside:** production and concentration of the feeds, blending to 65 % oleum, anticaking agent,
formulation, packaging, purge treatment and use.

## Mass balance per tonne of product

**Ideal reactions**

1. Oleum: `SO3 + H2O -> H2SO4`
2. Caro's acid: `H2SO4 + H2O2 <-> H2SO5 + H2O`
3. Partial neutralisation: `2 H2SO5 + 2 H2SO4 + 5 KOH -> 2 KHSO5·KHSO4·K2SO4 + 5 H2O`
4. Losses: `2 KHSO5 -> 2 KHSO4 + O2` and `2 H2O2 -> 2 H2O + O2`

The ideal triple salt has 614.74 g/mol and 2 × 15.999 / 614.74 = 5.21 % active oxygen. One tonne would
take 110.7 kg H2O2, 638.1 kg H2SO4 and 456.3 kg KOH.

**Composition used.** With 4.7 % active oxygen and K : S = 1.25, the product is 447.0 kg KHSO5, 267.3 kg
KHSO4, 284.7 kg K2SO4 and 1.0 kg water. That is 44.7 % KHSO5, the typical figure in [7].

**Purge.** The liquor is taken as 34 % KHSO5, 22 % KHSO4 and 1 % K2SO4 with the rest counted as water, as
in the working solution of [3]. 50 kg of salts then means 50 / 0.57 = 87.7 kg of liquor.

**Arithmetic, kmol per t**

- KHSO5 in product: 447.0 / 152.16 = 2.938
- H2SO5 needed: 2.938 / 0.80 = 3.672
- H2O2 fed: 3.672 / 0.844 = 4.351, or 148.0 kg
- Potassium: 8.168 in product + 0.348 in purge = 8.516, or 477.8 kg KOH
- Sulfur: 6.535 in product + 0.343 in purge = 6.877
- Sulfur as oleum: 1.074 × 4.351 = 4.673. The other 2.205 comes as 96 % acid
- Oxygen gas: (4.351 - 2.938 - 0.196 in purge) / 2 = 0.609, or 19.5 kg

| In | kg/t | Out | kg/t |
| --- | ---: | --- | ---: |
| Hydrogen peroxide, 70 % | 211.4 | Product | 1000.0 |
| Oleum, 65 % | 399.8 | Mother-liquor purge | 87.7 |
| Sulfuric acid, 96 % | 225.2 | Water evaporated | 684.8 |
| Potassium hydroxide, 50 % | 955.6 | Oxygen | 19.5 |
| **Total** | **1792.0** | **Total** | **1792.0** |

**Residual: below 0.01 %.** This shows consistent arithmetic, not a validated yield. The evaporated water
is 550.2 kg from the feeds plus 173.3 kg net from reaction, less 1.0 kg in the product and 37.7 kg in the
purge. Dust, acid mist and residual peroxide in the liquor are left out.

**Sensitivity**, one change at a time:

| Change | H2O2, kg/t | 65 % oleum, kg/t | 96 % acid, kg/t | KOH, kg/t | Water evaporated, kg/t |
| --- | ---: | ---: | ---: | ---: | ---: |
| Base | 148 | 400 | 225 | 478 | 685 |
| Recovery of H2SO5 65 % | 182 | 492 | 115 | 478 | 700 |
| Recovery of H2SO5 93.7 %, the ceiling at this purge | 126 | 341 | 295 | 478 | 675 |
| Peroxide to H2SO5 75 % | 167 | 450 | 165 | 478 | 693 |
| No purge | 148 | 400 | 190 | 458 | 695 |
| Purge of 106 kg salts | 148 | 400 | 264 | 500 | 673 |
| Peroxide at 50 %, same conversion | 148 | 400 | 225 | 478 | 769 |

The last row is optimistic, because the extra water would also lower the conversion.

**The recovery ceiling follows from the purge.** The purge carries 0.196 kmol KHSO5 per t, so H2SO5 made
must be at least 2.938 + 0.196 = 3.134 kmol, and recovery in product cannot exceed 2.938 / 3.134 = 93.7 %.
At that point no KHSO5 decomposes, so 126 kg H2O2 per t is a material-balance floor for the base conversion
and purge, not an expected value. With 106 kg of purged salts the ceiling falls to 87.6 % and the floor
rises to 135 kg/t. Batch yields above 95 % in [3] were reached with the filtrate reused, not purged.

### Checks against the sources

- **The plant uses more peroxide.** Source [5] lists 301 kg of 70 % peroxide per t, or 211 kg H2O2. Its
  product holds 86.5 % triple salt, so 45 % of the active oxygen fed reaches the product (our calculation).
  The base case gives 67.5 %. Part of the reason is weaker oleum: at 20 % SO3 its balance converts only
  47 % of the peroxide. Source [3] quotes 50–60 %, also on
  peroxide used, for an older process.
- **The 80 % recovery does not close.** The rates of example 2 in [3] feed 293.6 mol/h K and 172.1 mol/h
  H2SO5. At the reported product composition, that potassium can carry only 70 % of the H2SO5 into
  product. The run may not have been at steady state, so treat 80 % as an upper value.
- **Potassium agrees.** The plant's 616.8 kg/t of 99 % potassium carbonate is about 8.8 kmol K per t,
  against 8.5 here.

### The mother-liquor purge

Impurities build up in the loop. Chloride from the hydroxide drives decomposition, though [4] reports that
vacuum evaporation strips it as HCl and chlorine. Transition metals also catalyse decomposition [7]. No
open purge rate was found for the reference route.

The benchmark plant removes about 106 kg of dissolved salts per t in two liquors. It converts most of the
second one to potassium sulfate and sends the rest to wastewater treatment [5, Table 4.2.1-7]. That plant
is the upper case in the table. Making potassium sulfate consumes more potassium and would need an
allocation rule.

## The two weakest numbers

### Equilibrium of peroxomonosulfuric acid

No open equilibrium model covering these acid strengths was found. As a screen, we calculated the mole
ratio Q = (H2SO5 × H2O) / (H2SO4 × H2O2) from four published product analyses:

| Mixture | Source | Q |
| --- | --- | ---: |
| 93 % acid, 70 % peroxide, adiabatic (S : peroxide of 2.5 by our balance) | [1] | 2.9 |
| 98 % acid, 70 % peroxide, 1 : 1, cold | [8, examples 7 and 8] | 3.7 |
| 98 % acid, 70 % peroxide, 2 : 1, cold | [8, comparison R1] | 15 |
| 65 % oleum, 70 % peroxide, 1.07 : 1, cold | [6, example 1] | 19 |

Q varies more than sixfold, so a **constant equilibrium value must not be used**. Activity effects,
incomplete reaction and analytical error in the small peroxide figure can all contribute. Source [8] also
found that the order of addition changes the result when acid is short. Use measured conversions until a
model is fitted.

### Decomposition loss

Source [1] measured 0.16 % per second at 75 °C and 0.61 % per second at 92 °C in adiabatic-type acid. Two
points give an apparent activation energy near 83 kJ/mol (our calculation), too few to extrapolate to a
crystalliser at 20–35 °C. For that step only yields are available, and they use two different bases:

| Measure | Definition | Base case | Sources |
| --- | --- | ---: | --- |
| H2SO5 recovery | KHSO5 in product / H2SO5 made in the first step | 80 % | 80 % continuous [3, example 2] |
| Overall peroxide utilisation | KHSO5 in product / H2O2 fed | 67.5 % | 45 % planned [5]; 50–60 % for an older process [3] |

Utilisation is the conversion to H2SO5 times the recovery: 0.844 × 0.80 = 0.675. The two must not be
compared or joined into one range. **Neither is a decomposition rate**, because both also count the purge.
In the base case the 4.351 kmol H2O2 fed per t ends as follows:

| Fate | kmol/t | Share of H2O2 fed |
| --- | ---: | ---: |
| KHSO5 in product | 2.938 | 67.5 % |
| KHSO5 in purge | 0.196 | 4.5 % |
| Peroxide not converted to H2SO5, **ASSUMED** all lost as oxygen | 0.679 | 15.6 % |
| H2SO5 or KHSO5 decomposed, by difference | 0.538 | 12.4 % |

The low utilisation in [5] is mainly a conversion loss. Its balance converts 47 % of the peroxide and
places about 96 % of the resulting H2SO5 in the product (our calculation from design values), so it gives
no evidence of heavy KHSO5 decomposition.

At fixed conversion, ten points of H2SO5 recovery change peroxide demand by about 23 kg/t below the base
case and 16 kg/t above it, up to the 93.7 % ceiling.

## Cooling, heat and electricity

**Cooling duty: no measured figure was found open.** The values below are our screening estimates at 25 °C.
They use formation enthalpies for HSO5⁻ [9], the other ions and water [10], H2O2 (as recorded in
`hydrogen-peroxide-1`), and SO3 and H2SO4 (NBS tables, as in `oleum-1`).

| Duty | GJ/t | At 4.17 t/h |
| --- | ---: | ---: |
| First step, lower estimate: SO3 hydration and peroxide exchange | 0.32 | 0.37 MW |
| First step, upper estimate: plus full dilution of the acid | 0.66 | 0.76 MW |
| All heat released, feeds to dissolved salts | 1.45 | 1.7 MW |
| Evaporating 685 kg of water at 2.44 MJ/kg (**ASSUMED**) | 1.67 | 1.9 MW |

- **The exchange reaction itself is mild**, about -10 kJ/mol. Most first-step heat comes from hydrating
  SO3 and diluting acid.
- **The evaporator needs outside heat in this estimate.** Heat removed in the cold first step cannot be
  used later, which leaves 0.8–1.1 GJ/t for a 1.67 GJ/t duty. Source [3] says neutralisation and dilution
  are enough. The heats of diluting 50 % KOH and of crystallisation are left out here, so this is open.
- The first step runs near 10 °C in [3] and below 0 °C in [5], so its duty falls on refrigeration.

**Electricity and steam.** One open source gives planned annual totals [5, Table 4.1.7-1]: 16.33 GWh of
electricity and 23 878 t of steam at 0.7 MPa. Divided by its 28 626 t/a of triple salt, that is about
**570 kWh and 830 kg of steam (2.3 GJ) per t**. These are proxies. The totals include 3 kt/a of formulated
product and 3 kt/a of potassium sulfate, and the plant uses 20 % oleum and carbonate. Refrigeration is not
reported separately. No split by unit or measured operating figure was found.

## On-site Caro's acid variant

The typical product in [1] is 25 % H2SO5, 57 % H2SO4, 3.5 % H2O2 and 14.5 % water. Working back from sulfur
and active oxygen, per t of H2SO5:

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Sulfuric acid, 93 % | 3376 | H2SO5 | 1000 |
| Hydrogen peroxide, 70 % | 626 | H2SO4, unconverted | 2280 |
| | | H2O2, unconverted | 140 |
| | | Water | 580 |
| **Total** | **4002** | **Total** | **4000** |

The residual is 0.05 %. It assumes no decomposition, so real peroxide use is higher.

- **The acid load dominates.** Neutralising the unconverted sulfuric acid alone takes about 1.7 t of
  hydrated lime per t of H2SO5 (stoichiometric), which ends as gypsum in the tailings.
- **Cyanide use.** Ideal demand is 4.38 kg H2SO5 per kg CN⁻, and `cyanide-detoxification-1` lists 5–15 kg
  in practice.
- **A low-acid option exists.** In tests on synthetic wastewater, 0.1 mol of acid per mol of peroxide,
  mixed just before dosing, cut peroxide use by 46 % against peroxide alone [11].

## Hazards

- **Runaway in mixing.** Decomposition releases heat, oxygen and possibly steam, and speeds up with
  temperature. Keep the inventory small, dose in ratio, and stop both feeds on loss of cooling or mixing.
- **Back-flow into peroxide storage.** Contamination can start decomposition in the tank. Source [1] uses an
  air gap on each feed line and an open-topped inlet.
- **Oxygen release.** The base case makes 19.5 kg O2 per t. The benchmark balance releases 47 kg per t of
  product in the dryer alone [5, Table 4.2.1-7]. Vents, dryer exhaust and any closed vessel need relief
  and must be kept free of organic matter.
- **Strong peroxide.** Above 50 % it can form explosive mixtures with organic matter [5, section 8.4.2].
- **Solid product.** Decomposition releases 251 kJ/kg and can accelerate itself if storage warms up. Hot
  decomposition can give sulfuric acid, SO2 or SO3 [7].
- **Incompatibilities.** Moisture, alkalis, transition metals (cobalt, nickel and manganese above all) and
  oxidisable material [7]. Halides are oxidised to active halogen [7], so chloride can release chlorine.
  Keep acidic product away from cyanide until pH is controlled, because acid releases hydrogen cyanide.
- **Oleum** fumes SO3 and reacts violently with water.
- **Materials** are open. Nickel-bearing alloys need corrosion and decomposition tests.

## Open questions

1. Measured H2SO5 equilibrium and decomposition rates for oleum and strong peroxide.
2. Phase equilibrium of K⁺, H⁺, SO4²⁻, HSO5⁻ and water at 0–35 °C. It sets the liquor window. A
   mixed-solvent electrolyte model is the likely form; no parameters were found.
3. Steady-state yield, purge rate and purge outlet for the KOH route.
4. Warm or cold crystallisation, compared on refrigeration, yield and peroxodisulfate.
5. Oleum strength. 65 % needs blending; 32 % from `oleum-1` brings less SO3 to bind water.
6. Peroxide strength, and who concentrates the 50 % grade.
7. Heat balance with real dilution and crystallisation heats, and dryer air demand.
8. Capacity, site, grade and anticaking agent, for the owner to decide.

## Next deliverable

A **block flow diagram with a stream register** for the triple salt on 1 t at 4.7 % active oxygen, with the
mother-liquor loop solved. Carry peroxide demand as a range of 126–211 kg/t, from the
material-balance floor to the plant's planned use, and compare the result with
the plant in [5]. Move to a balanced PFD only when points 1 to 3 have a sourced or owner-given basis.

## Source register

Read on 2026-12-28. Facts are restated in our own words; no text, table or figure is copied. Public access
does not grant reuse rights: apart from the library's own data (CC BY 4.0), treat every source as facts and
citation only. Patent status was not checked.

| No. | Source | Read, and limits |
| ---: | --- | --- |
| 1 | [US 6,368,570 B1](https://patents.google.com/patent/US6368570B1/en), Caro's acid in a static mixer | Description and example, open full text. Decomposition from one small test |
| 2 | [US 5,141,731 A](https://patents.google.com/patent/US5141731A/en), peroxyacids with staged peroxide addition | Description and examples 5 and 6 in part, open full text. Inventors' trials |
| 3 | [US 5,607,656 A](https://patents.google.com/patent/US5607656A/en), triple salt without cold crystallisation | Description and examples 1 and 2, open full text. Pilot scale |
| 4 | [US 4,610,865 A](https://patents.google.com/patent/US4610865A/en), continuous triple salt from sulfuric acid | Description and example, open full text. No yield given |
| 5 | [Environmental impact report, Shaoxing Shangyu Jiehua Chemical, 30 kt/a peroxomonosulfate project, October 2023 (in Chinese)](https://zjjcmspublic.oss-cn-hangzhou-zwynet-d01-a.internet.cloud.zj.gov.cn/jcms_files/jcms1/web2328/site/attach/0/2d449f5bc6b447579430b57c565c3193.pdf) | Sections 4.1.4 to 4.2.1 (PDF pp. 91–103) and 8.4.2 (PDF p. 241), read in part in machine-extracted text. Government-hosted. Design values, not measurements |
| 6 | [US 4,579,725 A](https://patents.google.com/patent/US4579725A/en), peroxomonosulfate-rich salt | Description and examples 1 to 4, open full text. Laboratory scale; only the first step is used here |
| 7 | [DuPont, Oxone technical attributes, K-20102 (10/08)](https://www.mikrocontroller.net/attachment/325410/K20102_Oxone_Technical_Bulletin.pdf) | All 4 pages, including Table 1. Third-party copy, all rights reserved |
| 8 | [US 5,429,812 A](https://patents.google.com/patent/US5429812A/en), peroxidic compositions | Description in part, Tables 1 and 2, open full text. Laboratory scale |
| 9 | [Steele and Appelman (1982), enthalpy of formation of HSO5⁻](https://www.osti.gov/etdeweb/biblio/6072023) | Abstract only: -798.4 ± 2.5 kJ/mol in water |
| 10 | [CODATA key values for thermodynamics](https://www.codata.info/resources/databases/key1.html) | Entries for K⁺, OH⁻, HSO4⁻, SO4²⁻ and H2O |
| 11 | [US 4,915,849 A](https://patents.google.com/patent/US4915849A/en), cyanide effluent treatment | Description and examples in part, open full text |
| Index | [Peroxo Compounds, Inorganic, Ullmann's Encyclopedia](https://doi.org/10.1002/14356007.a19_177.pub2), pub2, sections 4.1 to 4.3 | Known through issue #1621 only; not read for this brief, no number taken. Licensed |

Library files read: `DESIGN.md` or `process.yaml` of the entries named above, in part. Molar masses are our
sums of the abridged standard atomic weights of [CIAAW](https://ciaaw.org/abridged-atomic-weights.htm):
H 1.0080, O 15.999, S 32.06, K 39.098.
