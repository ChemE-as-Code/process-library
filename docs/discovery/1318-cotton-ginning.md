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
Treat collected trash as waste pending a local outlet [F].

Farming is the main upstream burden to investigate, particularly irrigation
and fertiliser. Exclude cultivation, harvest and inbound haulage. Spinning,
fabric manufacture and [knit dyeing (#1256)](1256-textile-dyeing-finishing.md)
are outside the gate.

## Screening balance

Use 1,000 kg net baled lint as the calculation basis. All stream masses
are wet. This is a constructed lot. Harvest method changes the debris load
[F], so transferring the turnout to stripper-harvested cotton would be unreliable.

- **ASSUMED** seed/lint ratio of 1.40 kg/kg, rounded from B's illustrative
  1.412, gives 1,400 kg seed.
- **ASSUMED** waste of 120 lb per nominal 480 lb bale within F's picked
  range of 75–150 lb. Calculated trash is 1,000 × 120/480 = 250 kg,
  including fines pending a separate airborne split.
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
or 4.59296 bales per tonne calculated before rounding. E reports 34.5 kWh
per saw-ginned bale, giving **158.46 kWh per tonne** before allocation.
Dryer fuel per bale and controlled particulate emissions are **OPEN**.

Under the [system model, section 2](../system-model.md), first meter
lint-only operations such as pressing separately. For shared burdens,
neither fuel nor thermodynamic separation rules fit. Both products exceed
the 1% mass threshold. Use economic allocation if the higher price per kg
exceeds five times the lower, mass otherwise. Comparable local prices are
OPEN. As a sensitivity, treating all electricity as shared gives lint
1,000/2,400 = 41.67% by mass, or **66.02 kWh** of the gross 158.46 kWh
(calculated). Waste receives no share.

Before entry obtain matched seasonal weigh tickets, harvest and variety
records, stream moisture tests, classing reports, seed sales and lint prices,
packaging weights, submetered electricity and fuel with heating basis,
and waste destinations. Match stack and fugitive dust measurements to
control equipment and bale counts. Deduct escaping solids from gross trash.

## Source register

Open excerpts read for this screen, with locators for the facts used:

- A. [USDA ERS, Cotton Sector at a Glance](https://www.ers.usda.gov/topics/crops/cotton-and-wool/cotton-sector-at-a-glance), opening bale example and harvest discussion.
- B. [Cotton Incorporated, Loan Valuation Program](https://www.cottoninc.com/wp-content/uploads/2016/01/Cotton-Loan-Valuation-Program-Documentation-2015.pdf), p. 2, general input example and base price note.
- C. [USDA ARS, Pima in the Southeast](https://www.ars.usda.gov/ARSUserFiles/60820500/Manuscripts/2021/man1114.pdf), PDF p. 3, introduction on gin types and regional production.
- D. [EPA AP-42, fourth edition](https://www.epa.gov/system/files/documents/2024-04/ap42_4thed_orig.pdf#page=439), §6.3.2, cleaning and stand operation.
- E. [Funk and Hardin, gin energy](https://journal.cotton.org/wp-content/uploads/2025/11/JCS21-156.pdf), p. 156, audit summary referring to Table 1.
- F. [Utilization of Cotton Gin Waste](https://www.cotton.org/beltwide/proceedings/getPDF.cfm?paper=F018.pdf&year=2002), p. 1, harvest comparison and waste uses.

Unread leads only from the issue: Kirk-Othmer [Cotton](https://doi.org/10.1002/0471238961)
(collection DOI, chapter details OPEN), Ullmann [Cellulose](https://doi.org/10.1002/14356007.a05_375.pub2)
§2.1 and [Textile Technology](https://doi.org/10.1002/14356007.a26_553) §2.
