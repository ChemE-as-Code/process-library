# Superabsorbent polymers

[Issue #814](https://github.com/ChemE-as-Code/process-library/issues/814) is an
unreviewed discovery brief under
[#174](https://github.com/ChemE-as-Code/process-library/issues/174).
No process ID is reserved. Maturity and review are not assessed.
Numbers in brackets refer to the source register. Patent places are written
as column:line, so 37:18 is column 37, line 18.

## Recommendation

Model first: **crosslinked sodium polyacrylate granules for hygiene products,
made by aqueous solution (gel) polymerisation**, with belt drying, milling,
sieving and surface crosslinking.

- **It is the route of the plant named in the issue.** BASF Antwerp
  neutralises acrylic acid with caustic soda, polymerises the solution,
  dries the gel on belt dryers, mills, sieves and surface-crosslinks it
  [1, pp. 6 and 9].
- **One patent gives nearly the whole recipe**, from monomer solution to
  sieved product, with a fines recycle at steady state [2].
- **No organic solvent.** The alternative, inverse-suspension polymerisation,
  disperses the monomer solution in a hydrocarbon. Example 1 of an early
  patent uses 213 g of cyclohexane for 48.0 g of dry polymer
  [4, 7:16–30], or 4.4 kg per kg to be recovered. It is listed as a
  **variant** and not sized here. It gives granules directly.

Antwerp polymerises in **kneader reactors**, with a newer reactor type on one
line [1, p. 9], while the recipe patent uses a **moving belt**. Both are gel routes. The balance below follows the
belt recipe and is not a balance of the Antwerp plant.

## Boundary and functional unit

**Functional unit.** 1 t of finished granulate at the plant gate, with **1 wt%
moisture** and **75 mol% of the charged acrylic acid neutralised**. The
patent reports about 1 wt% moisture after surface treatment [2, 43:58–61].

| Step | Boundary |
| --- | --- |
| Neutralisation, polymerisation, gel chopping | Inside |
| Drying | **Inside** |
| Granulation: milling, sieving and fines recycle | **Inside** |
| Surface treatment, cooling and final sieving | **Inside** |
| Dryer exhaust scrubber and dust filters | Inside |
| Acrylic acid, caustic soda and additive production | Outside, linked datasets |
| Wastewater treatment, steam raising, packaging, diaper making | Outside |

Inputs are acrylic acid, caustic soda, water, internal crosslinker, initiator,
surface crosslinker and utilities. Drying, granulation and surface treatment
stay inside because the plant sells dry, sieved and surface-treated granules,
and the absorbency targets below are for that product.

## Industrial evidence

The Flemish register lists 252,500 t/a for the Antwerp unit [5]. Of this,
250,000 t/a is the three production lines [1, p. 2] and 2,500 t/a was added
in the decision that also covers a pilot plant [6, p. 2]. The permit decisions
linked from the register state:

| Item | Value | Source |
| --- | --- | --- |
| Installed power at 250,000 t/a | about 15,327 kW | [1, p. 2] |
| Demineralised water to neutralisation and surface treatment | about 40 m³/h | [1, p. 15] |
| Cooling water, average | about 900 m³/h | [1, p. 16] |
| Wastewater to central treatment | 18 m³/h | [1, p. 16] |
| Planned exhaust of the third line's scrubber, for 60,000 t/a | 125,000 Nm³/h | [7, pp. 1 and 3] |
| Caustic soda strength in the 2005 application | 25% | [7, p. 2] |
| Measured 2008 emissions at 180,000 t/a capacity | 16.4 t/a hydrocarbons, 0.6 t/a dust | [8, p. 5] |

Two details matter for the model. Fines and off-specification product go back
into the process [1, p. 10]. Line 1 also has a newer reactor that dries the
product with hot gas, mainly nitrogen [1, p. 9], so the site is not one
uniform process. Its energy use is confidential [1, p. 12].

A second site, BASF Freeport in Texas, is described in a state permit summary
as controlled by a scrubber and filters [9].

## Operating values from the patents

| Step | Reported value | Source |
| --- | --- | --- |
| Monomer solution | 40 wt% monomer, 75 mol% neutralised, from 48.5 wt% caustic soda | [2, 37:1–10] |
| Internal crosslinker | Polyethylene glycol diacrylate, 9 ethylene oxide units, 0.05 mol% of monomer | [2, 37:4–6 and 41:3–5] |
| Chelating agent | 100 ppm of monomer | [2, 37:14–16] |
| Initiator | Sodium persulfate, 0.05 mol% of monomer, into solution at 90 °C | [2, 37:17–21] |
| Chopped gel | 49.4 wt% moisture, 86 °C | [2, 41:6–11] |
| Belt dryer | Air at 180 °C with a 72 °C dew point, 1.2–1.5 m/s, 30 min in six chambers | [2, 38:29–39] |
| Sieves | 850 and 150 µm | [2, 38:47–49] |
| Fines recycle | Below 150 µm, returned to the gel chopper, 11 wt% of production | [2, 41:66 to 42:15] |
| Surface treatment, per 100 parts of powder | 0.3 butane-1,4-diol, 0.6 propylene glycol, 2.5 water, 1 aluminium sulfate solution at 27.5 wt% | [2, 38:50–56] |
| Surface reaction | 200 °C, 40 min, paddle dryer | [2, 38:56–58] |
| Dryer exhaust of a 2,000 kg/h line | 1,000 Nm³/min at 160 °C with 200 ppm acrylic acid by volume | [3, 24:8–10 and 26:1–9] |

The balance uses Example 7 of [2], which builds on Example 5, Production
Example 2 and Comparative Example 1. The exhaust row comes from a different
recipe (73 mol% neutralised, 38 wt% monomer, 185 °C dryer air
[3, 24:11–13 and 24:48–52]).

## Neutralisation

CH₂=CHCOOH + NaOH → CH₂=CHCOONa + H₂O

Molar masses are 72.063, 39.997 and 18.015 g/mol, and 94.044 g/mol for sodium
acrylate [10]. Per mole of acrylic acid at 75 mol%:

- NaOH: 0.75 × 39.997 = 29.998 g, or **0.4163 kg per kg of acrylic acid**.
- As 50 wt% solution: 0.8326 kg per kg of acrylic acid.
- Water formed: 0.75 × 18.015 = 13.511 g.
- Monomer mixture: 0.25 × 72.063 + 0.75 × 94.044 = **88.549 g**.

Polymerisation adds no mass. The 40 wt% is read here as the mixture of acrylic
acid and sodium acrylate in the solution (**ASSUMED**).

## Balance per tonne

**ASSUMED inputs.**

- The 11 wt% fines recycle refers to finished product, so it is 110 kg.
- Fines carry the same 3.8 wt% moisture as the powder.
- All additives stay in the product, including both diols.
- Water from the surface esterification is not counted.
- No solids are lost except acrylic acid vapour. All fines and
  off-specification product are recycled.
- The acrylic acid is pure, and the caustic soda is exactly 50 wt%.

**Calculation.**

1. Powder before surface treatment has 96.2 wt% solids [2, Table 1,
   Example 7]. The product holds 990 kg of solids, so powder =
   990 / (0.962 + 0.003 + 0.006 + 0.00275) = 1,016.7 kg, with 978.0 kg of
   solids.
2. Acrylic acid lost in the dryer exhaust [3]:
   200 × 10⁻⁶ × 60,000 Nm³/h / 22.414 × 72.063 = 38.6 kg/h. Divided by 2 t/h
   this is **19.3 kg/t**.
3. Solids to make = 978.0 + 19.3 = 997.3 kg. Each kmol of monomer brings
   88.549 kg, plus 0.0005 × 522.6 crosslinker, 0.0005 × 238.1 persulfate and
   0.009 chelating agent, or 88.938 kg. Monomer = **11.214 kmol**.
4. Acrylic acid = 11.214 × 72.063 = **808.1 kg**. NaOH = 8.410 × 39.997 =
   **336.4 kg**, or **672.8 kg** of 50 wt% solution.
5. Monomer = 993.0 kg, so the 40 wt% solution weighs 2,482.4 kg and holds
   1,489.5 kg of water. Of this, 336.4 kg comes with the caustic soda and
   151.5 kg from neutralisation. Fresh water = **1,001.6 kg**.
6. Gel = 997.3 / 0.506 = 1,971.0 kg with 973.7 kg of water. Water leaving
   during polymerisation and chopping = 1,489.5 − 973.7 = **515.8 kg**.
7. Dryer: water in = 973.7 + 4.2 with the fines. Dried polymer =
   1,016.7 + 110 = 1,126.7 kg with 42.8 kg of water. Evaporated =
   **935.1 kg**.
8. Surface treatment: water in = 38.6 in the powder + 25.4 + 7.4 with the
   solutions. The product keeps 10.0 kg, so **61.4 kg** evaporates.

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Acrylic acid | 808.1 | Finished granulate | 1,000.0 |
| Caustic soda, 50 wt% solution | 672.8 | Water from polymerisation and chopping | 515.8 |
| *of which NaOH* | *336.4* | Water from the belt dryer | 935.1 |
| Fresh water to the monomer solution | 1,001.6 | Water from surface treatment | 61.4 |
| Internal crosslinker | 2.9 | Acrylic acid vapour to the scrubber | 19.3 |
| Sodium persulfate | 1.3 | | |
| Chelating agent | 0.1 | | |
| Butane-1,4-diol | 3.1 | | |
| Propylene glycol | 6.1 | | |
| Water with the surface crosslinker | 25.4 | | |
| Aluminium sulfate solution, 27.5 wt% | 10.2 | | |
| **Total** | **2,531.6** | **Total** | **2,531.6** |

Internal loop, not in the totals: 110 kg of fines.

**In minus out: 0.0 kg, 0.0% of input. This closes by construction**, because
the three water flows are found by difference. It does not test the recipe.
The heat check does:

- Polymerisation releases 75.3 kJ/mol at 75 mol% neutralisation
  [11, abstract]. For 11.214 kmol that is 844 MJ, and cooling the solution
  from 90 to 86 °C gives about 33 MJ (heat capacity 3.3 kJ/(kg K),
  **ASSUMED**).
- At 2.257 MJ/kg this evaporates about **389 kg**, not 516 kg.
- **The gap is 127 kg of water, or 5.0% of the input.** Belt heating or further
  flash and drying at the chopper could explain it, but the patent does not
  say. If this water stays in the gel, the dryer must remove about 1,062 kg.
  Total evaporation stays at 1,512 kg.

**Scrubber, outside the table.** Neutralising 19.3 kg of acrylic acid takes
19.3 / 72.063 × 39.997 = 10.7 kg of NaOH. Total NaOH is then **347.1 kg/t**.
Antwerp sends its scrubber water to wastewater treatment [1, p. 10].

**Neutralisation in the product.** Only free acid evaporates, so the
product ends at 0.75 / (1 − 19.3 / 808.1) = 76.8 mol%.

| Change to one assumption | Acrylic acid, kg/t | NaOH in the monomer, kg/t | Other effect |
| --- | ---: | ---: | --- |
| Reference | 808.1 | 336.4 | |
| No acrylic acid lost in the dryer | 792.5 | 329.9 | Scrubber caustic falls to zero |
| 70 mol% neutralised | 818.2 | 317.9 | |
| 38 wt% monomer | 808.1 | 336.4 | 131 kg more water to evaporate |
| 25 wt% caustic soda, as at Antwerp | 808.1 | 336.4 | Fresh water to the monomer falls to 329 kg |

## Energy

No open measurement of steam or electricity per tonne was found. The values
below are calculated from flows in the sources with **ASSUMED** conditions,
and are screening values.

**Dryer heat.** This is the heat to warm dry air from 25 to 160 °C, evaporate
935 kg of water from gel at 86 °C, and heat 1,127 kg of polymer to 180 °C.
The exhaust flow sets the result. Exhaust volumes are taken as wet gas.
Heat capacities of 1.01 (air), 1.95 (steam) and 1.5 kJ/(kg K) (polymer), a
steam enthalpy of 2,676 kJ/kg at 100 °C and 8,000 h/a are **ASSUMED**. Heat
losses from the casing are left out.

| Exhaust basis | Nm³/t | Heat, MJ/t | MJ per kg water |
| --- | ---: | ---: | ---: |
| Lowest: exhaust as humid as the 72 °C dew point air in [2] | 3,467 | 2,840 | 3.0 |
| **Reference: Antwerp line 3 scrubber flow [7]** | 16,667 | **5,160** | 5.5 |
| Highest: exhaust flow in [3] | 30,000 | 7,510 | 8.0 |

The Antwerp flow also carries gas from other steps, so it probably overstates
that line's dryer exhaust. Example 1 in [3] cools the exhaust to 100 °C to
recover heat [3, 26:5–10]. In the reference case that would return about
1,320 MJ/t.

**Surface treatment heat.** Heating 1,017 kg of powder from 60 to 200 °C and
evaporating 61.4 kg of water takes about **370 MJ/t**.

**Total heat: about 5.5 GJ/t as steam or gas, range 3.2–7.9 GJ/t.** Air at
180 °C and a paddle dryer at 200 °C need high-pressure steam, hot oil or gas
firing. The choice is **OPEN**.

**Electricity: 245 kWh/t, ASSUMED.** Installed power of 15,327 kW over
250,000 t/a gives 490 kWh/t at 8,000 h/a and full load. The figure takes half
of that. A 30–70% load gives 147–343 kWh/t. Running every motor at full load
for 8,760 h/a would give 537 kWh/t, a ceiling for the equipment counted in
that figure. The permit lists compressors and cooling separately and does not
say whether they are included.

**Cooling and water at Antwerp**, at 8,000 h/a (**ASSUMED**) and full capacity:
28.8 m³ of cooling water, 1.28 m³ of demineralised water and 0.58 m³ of
wastewater per tonne. The monomer solution and surface treatment here need
0.35 m³ of fresh water with 25 wt% caustic soda and 1.03 m³ with 50 wt%. The
plant figure is higher, and the reason is **OPEN**.

## Product targets

| Property | Target | Source |
| --- | --- | --- |
| Centrifuge retention capacity (CRC) | 29.5 g/g | [2, Table 2, Example 7] |
| Absorption against pressure (AAP, also called AUL) | 24.5 g/g; test load 4.83 kPa as read from the method text | [2, Table 2, Example 7; 32:16–23] |
| Residual monomer | At most 500 ppm. Example 7 powder has 411 ppm, almost unchanged by surface treatment | [2, 33:1–3; Table 1; 43:61–64] |
| Moisture | About 1 wt% | [2, 43:58–61] |
| Particle size | 150–850 µm | [2, 38:47–49] |

These are results and preferred ranges from one patent, not a market
specification. A second patent by the same company reports a CRC of 30.1 and an
AAP of 24.6 g/g at 4.83 kPa [3, 23:39–45 and 25:54–57]. A buyer's
specification is **OPEN**.

## Emissions and safety

**Not assessed.** What the sources show:

- Antwerp emitted about 0.09 kg of hydrocarbons and 0.003 kg of dust per tonne
  in 2008. This divides measured emissions by the capacity in [8, p. 5], not
  by actual output.
- The scrubber in [3] removed 99.92 wt% of the organic substances
  [3, 26:65–67].
- Antwerp keeps an explosion safety document with dust test reports
  [1, p. 15].

**OPEN:** runaway polymerisation and storage of acrylic acid, dust explosion
data, exposure limits, by-products from the diols, and scrubber water load.

## Links to the library

| Input | Library product | What to check |
| --- | --- | --- |
| Acrylic acid, 808.1 kg/t | `acrylic-acid-1`, key `product:PRODUCT` | Modelled at 99.92 wt% with 200 ppm stabiliser. The patent uses acid with 70 ppm [2, 36:65 to 37:1]. |
| Caustic soda, 672.8 kg/t to the monomer and 21.4 kg/t to the scrubber | `chlor-alkali-1`, key `product:NAOH` | Both count **mass of 50 wt% solution**. Entering NaOH mass would halve the burden. |
| Butane-1,4-diol, propylene glycol, aluminium sulfate | `1-4-butanediol-1`, `propylene-glycol-1`, `aluminium-sulfate-1` | Grade, and solution or dry basis. |
| Steam, cooling, wastewater | `utility-steam-ng-boiler`, `utility-cooling-tower`, `utility-wwtp` | Steam pressure for 180–200 °C duty, and acrylate load. |

`polyacrylic-acid-1` already uses the first two links. It makes an
uncrosslinked dispersant **solution** and must not stand in for this
product. The internal crosslinker, persulfate and chelating agent have no
library process.

## What a Tier 1 entry still needs

1. Measured steam and electricity per tonne, and annual output, for one line.
2. Dryer exhaust flow, humidity, air recirculation and heat recovery for one
   dryer.
3. The missing 127 kg/t of water at the polymeriser: belt heating, vapour
   flow and measured gel moisture.
4. Acrylic acid loss measured on the chosen recipe. The 19.3 kg/t here joins
   data from two recipes.
5. A choice between kneader and belt. A kneader model needs its own recipe,
   residence time and power.
6. Heat of neutralisation and the cooling duty before polymerisation.
7. Fate of the diols, scrubber purge and wastewater load.
8. A customer specification.

## Source register

All sources were accessed on 28 December 2026.

| No. | Source | Read | Access and reuse |
| --- | --- | --- | --- |
| 1 | [Province of Antwerp, decision OMGP-2019-0226](https://gpbv.omgeving.vlaanderen.be/api/view/vergunningsbesluiten/bestand?uniekeSleutel=dc42c192-33b1-4080-b179-5d46763cad1b), 12 September 2019, in Dutch | Process, air, energy and water sections | Official act of a public authority. Belgian law gives such acts no copyright [12]. Facts restated. |
| 2 | [US 9,580,519 B2, Nippon Shokubai](https://patents.google.com/patent/US9580519B2/en) | Columns 5–44, in part | US patent. The USPTO describes patent text as typically free of copyright. Facts restated. |
| 3 | [US 9,682,362 B2, Nippon Shokubai](https://patents.google.com/patent/US9682362B2/en) | Columns 23–26 from page images | As source 2 |
| 4 | [US 4,340,706](https://patents.google.com/patent/US4340706A/en), inverse suspension | Columns 1–4 and 7, in part | As source 2 |
| 5 | [Flemish register, BASF Antwerp superabsorbent polymers](https://gpbv.omgeving.vlaanderen.be/installatiefiche/BE.VL.000000045.INSTALLATION) | In full | Public register, no open licence found. Capacity cited as evidence, not used in the balance. |
| 6 | [Province of Antwerp, decision OMGP-2021-0215](https://gpbv.omgeving.vlaanderen.be/api/view/vergunningsbesluiten/bestand?uniekeSleutel=b43db154-4732-444f-8756-280a017a6baa), 7 October 2021 | Pages 2, 3 and 8 | As source 1 |
| 7 | [Province of Antwerp, decision MLAV1/0500000391](https://gpbv.omgeving.vlaanderen.be/api/view/vergunningsbesluiten/bestand?uniekeSleutel=574528cf-77f6-48bf-97ad-6f954c225a09), 12 January 2006 | Pages 1–3, 6 and 7 | As source 1 |
| 8 | [Province of Antwerp, decision MLAV1/0900000336](https://gpbv.omgeving.vlaanderen.be/api/view/vergunningsbesluiten/bestand?uniekeSleutel=4adf6331-f50a-4ecd-a670-477e3a65920f), 12 November 2009 | Pages 1–5 | As source 1 |
| 9 | [Texas permit 55239, plain language summary, BASF Freeport](https://www.tceq.texas.gov/downloads/permitting/air/bilingual/pending-permit-notices/55239-pls-english.pdf) | In full | Public notice, no open licence found. No numbers used. |
| 10 | `chemicals` Python package 1.5.2 | Molar masses. The crosslinker's 522.6 g/mol is calculated for nine ethylene oxide units. | MIT |
| 11 | [Heat of polymerisation of acrylic acid, RSC Advances (2026)](https://doi.org/10.1039/d5ra09826b) | Abstract and results | CC BY 3.0. Measured in dilute solution. |
| 12 | [Belgian Code of Economic Law, art. XI.172 § 2](https://www.ejustice.just.fgov.be/eli/loi/2013/02/28/2013A11134/justel) | That paragraph | Official act. Cited for the reuse basis only. |

**Set aside, no values used.** The Chalmers thesis on bio-based sodium
polyacrylate gives one electricity figure for the whole polymerisation step,
taken from a secondary source, and has no open licence. The EU BREF for polymers
(2007) has no section on this product, as the permit also notes [1, p. 16].
[EP 0 862 590 B1](https://patents.google.com/patent/EP0862590B1/en), cited in
the issue, was not needed for the balance. No encyclopedia or licensed
inventory values are used.
