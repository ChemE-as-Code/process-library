# Cotton lint from a saw gin

**Unreviewed P3 discovery brief** for [#1318](https://github.com/ChemE-as-Code/process-library/issues/1318),
[coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174) and
[parent #306](https://github.com/ChemE-as-Code/process-library/issues/306).
Maturity is not assessed. No process ID is reserved. Deployment of this specific case is **OPEN**.

## Product and gate

Select baled Upland lint because it has a market grade and a net trade weight
at the gin exit [A, B]. Target US color 41, leaf 4, staple 34 (the pricing
basis in B), at **ASSUMED 6% water by wet mass**. Exclude wrap and ties
from lint weight. Actual bale classing and buyer moisture limits remain OPEN.

Assume purchased modules of spindle-picked Upland from South Carolina farms
[Southeastern crop context in C]. Saw stands pull lint through ribs that
retain the seed [D]. Choose saw ginning for conventional Upland and the
availability of measured electricity data [C, E]. Rotary-knife roller ginning
is a candidate for premium Pima and can preserve more length even in Upland
[C]. Revisit that choice if the buyer pays for extra length.

Receive and open modules, dry and clean seed cotton, separate seed at the
stand, clean lint, press and wrap bales. Include conveying, dust collection
and seed and trash handling [A, D, E]. Purchase electricity, dryer fuel,
ties and wrapping. Packaging leaves with the bale. Whole fuzzy cottonseed
leaves for sale as a co-product. Delinting and oil milling are downstream.
Treat collected trash as waste pending a local outlet.

Farming is the main upstream burden to investigate, particularly irrigation
and fertiliser. Exclude cultivation, harvest and inbound haulage. Spinning,
fabric manufacture and [knit dyeing (#1256)](1256-textile-dyeing-finishing.md)
are outside the gate.

## Screening balance

Use 1,000 kg net baled lint as the calculation basis. All stream masses
are wet. This is a constructed lot.
F gives examples of about 100 lb of waste per machine-picked bale in the
Mississippi Delta and 700 lb per stripper-harvested bale, so
transferring the turnout to stripper-harvested cotton would be unreliable.

- **ASSUMED** seed/lint ratio of 1.40 kg/kg, rounded from B's illustrative
  1.412, gives 1,400 kg seed.
- **ASSUMED** waste of 120 lb per nominal 480 lb bale of lint.
  Calculated trash is 1,000 × 120/480 = 250 kg,
  including fines pending a separate airborne split. As a cross-check,
  250/2,700 = 9.26% of incoming mass falls within the 7.0–17.3% input
  trash range in F's machine-picked cotton cleaner test, assuming all
  incoming trash is removed.
- **ASSUMED** net evaporation of 50 kg with no water addition. Calculated
  seed cotton required is 1,000 + 1,400 + 250 + 50 = **2,700 kg**.
  Wet mass residual is zero and lint turnout is 1,000/2,700 = **37.04%**.
- **ASSUMED** seed and trash moisture of 8% and 10% wet basis respectively.
  Calculated incoming water is 60 kg in lint + 112 kg in seed + 25 kg in
  trash + 50 kg in exhaust = 247 kg (9.15% of feed). Dry solids close at
  2,700 − 247 = 940 + 1,288 + 225 = 2,453 kg.

This balance tracks cotton-derived material only. Combustion gases, carrier
air and packaging require separate balances.

## Energy and allocation

Use A's nominal bale for E (**ASSUMED** comparable weights). With the
exact pound definition of 0.45359237 kg, 480 lb gives 217.724 kg rounded,
or 4.59296 bales per tonne calculated before rounding. E reports a US saw gin
average of 34.5 kWh/bale (158.46 kWh/t). For South Carolina use the
Mid-South and Southeast average of **34.94 kWh/bale** (E, Table 1),
giving **160.48 kWh/t** before allocation. Dryer fuel remains **OPEN**.

Under the [system model, section 2](../system-model.md), first meter
lint-only operations such as pressing separately. For shared burdens,
neither fuel nor thermodynamic separation rules fit. Both products exceed
the 1% mass threshold. Use economic allocation if the higher price per kg
exceeds five times the lower, mass otherwise. For illustration, treat all
electricity as shared. Waste receives no share.

| Allocation | Lint share | kWh/t lint (regional) | kWh/t lint (US) |
| --- | --- | ---: | ---: |
| Mass | 1/(1 + 1.40) = 41.67% | 66.87 | 66.02 |
| Economic (illustrative 2015 prices) | 1,040/(1,040 + 1.40 × 185) = 80.06% | 128.48 | 126.86 |

B's Figure 2 uses 52 cents/lb lint ($1,040 per 2,000 lb short ton) and
$185 per short ton of seed. The price ratio of 5.62 exceeds five, so
**economic allocation applies at those prices**. Current local prices
remain **OPEN**. Calculations use unrounded shares and bale weights.

## Controlled particulate emissions

EPA [D, Table 9.7-1] gives two alternative gin totals. Multiply lb/bale
by 1,000/480 to obtain kg/t of lint. PM-10 is part of total PM.

| Exhaust controls | EPA rating for both factors | Total PM (lb/bale) | PM-10 (lb/bale) | Total PM (kg/t) | PM-10 (kg/t) |
| --- | --- | ---: | ---: | ---: | ---: |
| All high-efficiency cyclones | D | 2.4 | 0.82 | 5.00 | 1.71 |
| Screened lint cleaner and condenser exhausts, high-efficiency cyclones elsewhere | E | 3.1 | 1.2 | 6.46 | 2.50 |

Site-specific stack data remain **OPEN**.

Before entry obtain matched seasonal weigh tickets, harvest and variety
records, stream moisture tests, classing reports, seed sales and lint prices,
packaging weights, submetered electricity and fuel with heating basis,
and waste destinations. Match stack and fugitive dust measurements to
control equipment and bale counts. Deduct escaping solids from gross trash.

## Source register

Open excerpts read for this screen, with locators for the facts used:

- A. [USDA ERS, Cotton Sector at a Glance](https://www.ers.usda.gov/topics/crops/cotton-and-wool/cotton-sector-at-a-glance), opening bale example and harvest discussion.
- B. [Cotton Incorporated, Loan Valuation Program](https://www.cottoninc.com/wp-content/uploads/2016/01/Cotton-Loan-Valuation-Program-Documentation-2015.pdf), p. 2, Figure 2 input and price example and base price note.
- C. [USDA ARS, Pima in the Southeast](https://www.ars.usda.gov/ARSUserFiles/60820500/Manuscripts/2021/man1114.pdf), PDF p. 3, introduction on gin types and regional production.
- D. [EPA AP-42, §9.7 Cotton Ginning](https://www.epa.gov/sites/default/files/2020-10/documents/c9s07.pdf), §9.7.2 process description and Table 9.7-1, totals 1 and 2, notes v and w.
- E. [Funk and Hardin, gin energy](https://journal.cotton.org/wp-content/uploads/2025/11/JCS21-156.pdf), p. 156 audit summary and Table 1, Total for Gin Facility.
- F. [USDA, Cotton Ginners’ Handbook, Agriculture Handbook 503](https://www.depts.ttu.edu/aaec/icac/archive/pdf/Ginning_optimized/Cotton_Ginners_Handbook-Agricultural_Handbook_No_503.pdf), chapter 3, six-cylinder cleaner test preceding Table 3-4, and chapter 7, harvest examples accompanying Table 7-3.

Unread leads only from the issue: Kirk-Othmer [Cotton](https://doi.org/10.1002/0471238961)
(collection DOI, chapter details OPEN), Ullmann [Cellulose](https://doi.org/10.1002/14356007.a05_375.pub2)
§2.1 and [Textile Technology](https://doi.org/10.1002/14356007.a26_553) §2.
