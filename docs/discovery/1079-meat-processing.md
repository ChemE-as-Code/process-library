# Meat processing from chilled pork to sliced cooked ham

[Issue #1079](https://github.com/ChemE-as-Code/process-library/issues/1079) ·
[Coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174) · P3 ·
**Unreviewed. Calculation maturity is not assessed.**

Keep this candidate in discovery. The S2 trial in [A](#sources) connects a reduced
nitrite formulation to measured slice composition and a defined pack. Whole-muscle
ham also gives a clear receiving point and exposes the handling between cooking
and sealing. Commercial deployment, plant identity and throughput are OPEN.
The trial used three independent replicates per formulation (A §2.2).
Use one batch yielding **1 t net finished ham** as the ASSUMED capacity basis
and functional unit. Batch frequency and annual capacity are OPEN.

## Boundary and route

Start with chilled, boneless, skinless pork thighs, pretrimmed to specification.
Farming, slaughter, deboning, skinning, primary trimming and all by-product
recovery are outside. End at chilled dispatch, before distribution.

The following conditions come from A §2.2 and Table 1.

1. Inject brine, vacuum bag and tumble for 70 min with alternating 5 min
   motion and rest intervals. Hold overnight under refrigeration. Receiving
   and overnight temperatures are OPEN.
2. Unbag, press into aluminium moulds and weigh. Ramp the full-humidity steam
   oven from 40 to 73 °C in stages, finishing at 69 °C core. Elapsed time
   depends on core heating. Hold time and load-specific profiles are OPEN.
3. Blast chill to 4 °C core, hold one day at 4 °C and reweigh. Chill duration
   is OPEN. Slice and seal 70 g portions in trays under 80% nitrogen and
   20% carbon dioxide. Store at 4 °C. Shelf life is OPEN.

## What a tonne contains

Calculated from A Table 2, S2 at packing, multiplying each percentage by
10 kg per percentage point, the tonne contains 644.2 kg moisture (64.42%),
251.4 kg protein (25.14%), 104.5 kg fat (10.45%) and 18.2 kg NaCl (1.82%).
These assays sum to 1018.3 kg. The **18.3 kg excess** prevents treating the
means as a closed composition. Retain the individual water and salt results
for screening and request paired analyses.

### Illustrative batch balance

All masses below are kg per net tonne. A §2.2 describes the basal brine
without resolving its percentage denominator. The Table 2 caption gives a
meat basis for the supplements. **ASSUMED** for sensitivity only, apply
all additions to raw meat, take 80% finished yield on raw meat and charge
100 kg water. Neither yield nor water pickup was established for S2.

| Charge | Basis from A §2.2 unless marked | Calculated kg |
| --- | --- | ---: |
| Pork | 1000 / 0.80 (ASSUMED yield) | 1250 |
| Water | ASSUMED | 100 |
| NaCl | 1.5% | 18.75 |
| Glucose | 0.2% | 2.5 |
| Ascorbic acid | 0.02% | 0.25 |
| Flavours | 0.15% | 1.875 |
| Olive extract preparation | 200 mg/kg, ASSUMED powder basis | 0.25 |
| Sodium nitrite equivalent | 35 mg/kg as nitrite ion × 69/46 (ASSUMED rounded molar mass ratio) | 0.065625 |

Calculated charge is 1373.690625 kg before any drainage. With full pickup
ASSUMED, yield on brined mass is 1000 / 1373.690625 ≈ 72.8%.
With no net steam uptake ASSUMED, **373.69 kg remains OPEN** across bag
drainage, cook and chill loss, slicing trim and rejected product. Each
split is OPEN. No casing is used. Bag waste, tray and lid mass, gas fill
and packaging rejects are OPEN separately. Calculated tray demand averages
1,000,000 / 70 ≈ 14,286 packs/t across batches.

For raw pork water fraction w and dry additions ASSUMED, water leaving
outside the product must be 1250w + 100 − 644.2 kg (calculated, w OPEN).
Added salt less product salt is 18.75 − 18.2 = 0.55 kg (calculated).
Add incoming native chloride as NaCl equivalent and any carrier salt to
that residual before comparing with measured purge and reject assays.
Neither component split is verified.

## EU screening and controls

For ordinary non-sterilised heat-treated meat, B category 08.3.2 sets
80 mg added nitrite ion/kg from 9 October 2025. The scenario charges
35 × 1250 = 43,750 mg ion. Calculated on the manufacturing mix this is
43,750 / 1373.690625 ≈ 31.85 mg/kg, below the limit even using the
smaller finished denominator (43.75 mg/kg). Confirm the supplier assay,
dose expression and actual batch weights. The separate all-source residual
ceiling of 45 mg ion/kg throughout shelf life requires measurements (OPEN).

Under C, validate lethality at the coldest point for the actual mould
and load, record time and core temperature, and verify rapid cooling
through the entire load. Separate raw handling from slicing, sanitise
food-contact surfaces and sample the post-cook environment and equipment
for *Listeria monocytogenes*. Assess growth during storage and substantiate
the applicable shelf-life criterion under D. The trial establishes neither
a validated safety schedule nor compliance.

## Utilities and interfaces

Per net tonne, metered heating, refrigeration, electricity, service water,
wastewater volume and organic load (COD) are all OPEN. Ingredient water
is separate. Thermal duties are also OPEN pending heat capacities, load
profiles and evaporation data. Keep product duties separate from plant
meters including cleaning and cold storage.

- Upstream chilled pork remains an LCI gap. [Compound feed #980](980-compound-feed.md)
  sits upstream of animal production and cannot substitute for pork.
- [Gelatin #1017](1017-gelatin.md) could use separately qualified slaughter
  materials outside this boundary. Assign no recovery credit here.
- Check food grade and premix dilution before connecting `sodium-nitrite-1`
  to the active equivalent above.
- [Food packaging #1009](1009-food-packaging.md) needs separate specifications
  for temporary vacuum bags, trays and sealing film.

## Sources

Accessed 2026-12-29. Only independently worded facts and calculations are used.

- **A**. Dario Mercatante et al., [Brine Enriched with Olive Wastewater Phenols](https://doi.org/10.3390/antiox14091124),
  *Antioxidants* (2025), §§2.1–2.3 and Tables 1–2. Authors retain copyright,
  [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Batch scaling
  and assumptions are ours.
- **B**. [EU 2023/2108](https://eur-lex.europa.eu/eli/reg/2023/2108/oj),
  Annex I, E 249–250, notes XC and XD.
- **C**. [EC 852/2004](https://eur-lex.europa.eu/eli/reg/2004/852/oj),
  Article 5 and Annex II chapters V and IX.
- **D**. [EC 2073/2005](https://eur-lex.europa.eu/eli/reg/2005/2073/oj),
  Articles 3 and 5, Annex I item 1.2 as amended by
  [EU 2024/2895](https://eur-lex.europa.eu/eli/reg/2024/2895/oj).
  B–D are EU legal acts, reusable with source acknowledgement under the
  [EUR-Lex legal notice](https://eur-lex.europa.eu/content/legal-notice/legal-notice.html).
- [FAO manual](https://www.fao.org/4/ai407e/ai407e.pdf), copyright page
  (PDF page 3) checked only. All rights reserved. No numerical use.

Unread leads excluded from evidence include Ullmann’s *Meat and Meat Products*,
Kirk-Othmer’s *Meat Products* and the Agribalyse slaughter and processing record.

## Open points and next step

Request a releasable production record for a named line with throughput,
brine recipe and pickup, weights before and after chilling, saleable slice
yield, paired assays, pack weights and utility and effluent logs. Reconcile
the composition excess and quantify losses on that same lot before proposing
a process entry. Obtain independent safety and regulatory review.
