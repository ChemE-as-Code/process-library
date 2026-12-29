# Floor coverings — 2.5 mm linoleum sheet

**Keep P3.** Commercial production is documented. The missing evidence for a
process model is a matched line balance, particularly the return of production
scrap and the heat required during extended curing.

## Industrial evidence and selection

| Route | Plant and evidence year | Demonstrated scale and capacity | Decision |
| --- | --- | --- | --- |
| Calendered linoleum on jute | Forbo, Krommenie/Assendelft, Netherlands, 2006 [B, C] | Reported annual output in the tens of millions of m². Exact nameplate and grade split OPEN. | Select for the documented sequence from oil oxidation through roll winding and the matching product family in A. |
| Heterogeneous PVC sheet | Tarkett, Otradny, Russia, 2021–22 catalogue [D] | Four heterogeneous lines. Site maximum 114 million m²/year across all PVC products. | Defer because the site figure includes homogeneous and modular products and gives no individual coating line balance. |
| Homogeneous PVC flooring | Same site and period [D] | One commercial line sharing the above site total. Separate capacity OPEN. | Defer until a grade and its milling or pressing sequence can be tied to that line. |

These dates identify evidence, not commissioning years. Do not add the two PVC
figures or use the Dutch site output to size a single machine.

## Product and gate

Use **Forbo Marmoleum Sheet, 2.5 mm**, on the historical declaration basis
[A]. One functional unit is 1 m² of inspected, finished covering in a packed
roll at dispatch. Net mass is 3,000 g/m² × 0.001 kg/g = 3.00 kg/m².
The equivalent tonne basis is 1,000 / 3 = 333⅓ m² per tonne of covering.
Exclude packaging tare from both denominators.

- **In** — Purchased oil and resin ingredients, wood flour, mineral filler,
  pigments, woven jute and lacquer [A], plus air, utilities and packing
  supplies. Meter internal returns separately.
- **Inside** — Heat and oxidise the oil, compound the binder with powders,
  calender onto jute, hang the web in drying towers for 2–4 weeks, lacquer,
  inspect and wind [B]. Include cooling, edge trimming, cutting to roll
  length, recovery of suitable scrap and packing (ASSUMED layout). No
  plastisol spreading, PVC gelling oven or embossing step is specified for
  this case.
- **Out** — Packed rolls, rejected material and unrecovered trim, exhaust
  from oxidation, curing and finishing, collected dust and any cleaning
  effluent. Record packaging separately on both sides.
- **Outside** — Oil extraction, rosin recovery, filler and plasticiser
  production, PVC manufacture (`pvc-1`), weaving, manufacture of coatings
  and packaging, distribution, laying, maintenance and end of life.

## Recipe and reconciliation

Use A's rounded product shares as an **ASSUMED retained-mass recipe** for
this thickness. Group by operation. For a share of p percent, the retained
mass is 0.03p kg/m² or 10p kg/t.

| Charge group | Share calculation (%) | kg/m² | kg/t |
| --- | ---: | ---: | ---: |
| Binder (linseed oil + tall oil + gum rosin) | 19 + 9 + 2 | 0.90 | 300 |
| Wood flour + calcium carbonate | 24 + 23 | 1.41 | 470 |
| Titanium dioxide + other colourants | 2 + 1 | 0.09 | 30 |
| Jute + lacquer | 8 + 1 | 0.27 | 90 |
| Internally reused covering | 11 | 0.33 | 110 |

Composition residual = 3.00 − (0.90 + 1.41 + 0.09 + 0.27 + 0.33)
= **0 kg/m²**, or 1,000 − (300 + 470 + 30 + 90 + 110) = **0 kg/t**.
The 890 kg/t attributed to new ingredients in the product excludes the
new material that must replace returned scrap in the next pass.

For a separate **ASSUMED steady-state illustration**, let 11% of gross web
mass be recovered as edge trim and reground, with uniform composition,
complete recovery and no other mass changes. Then gross throughput is
3 / 0.89 = 3.371 kg/m² (1,123.60 kg/t). Return is gross less sales,
0.371 kg/m² (123.60 kg/t). Fresh makeup is 3.000 kg/m² (1,000 kg/t).
The return cancels at the gate. The 110 kg/t retained in saleable sheet
cannot establish the actual trim rate or even the source of all regrind.
The real gate residual remains OPEN pending measured oxygen uptake,
volatile and moisture losses, purge, rejects and inventory change.

## Utilities and release limits

Electricity for drives, fans and recovery is **OPEN** in kWh/m² and kWh/t.
Oxidiser and curing oven heat are **OPEN** in MJ/m² and MJ/t.
Multiply each area intensity by 1,000 / 3 for the tonne basis.
Sum direct fuel heat and allocated boiler fuel heat. For steam services
sum steam mass times the steam-to-return enthalpy drop and divide by boiler
efficiency once. Omit that estimate if metered boiler input already covers
those services. A's life-cycle indicators cannot isolate these duties.

Site limits for stack VOCs, plasticiser releases and effluent are **OPEN**.
A lists no separate plasticiser charge. This supplies no zero-emission
claim. For wood flour handling, OSHA's US nuisance-dust comparison limits
[E] are 15 mg/m³ total and 5 mg/m³ respirable as eight-hour averages.
These occupational values have no standing as Dutch stack or workplace
limits. No release factors are inferred.

## Open points

1. Confirm current grade specification, line capacity, operating hours and
   the applicability of the historical recipe at Assendelft.
2. Weigh fresh charges, oxygen gain, trim, other returns, rejects and
   packed net output over a campaign spanning the tower residence time.
3. Obtain submetered electricity, heater fuel, steam and condensate data
   with the same production denominator.
4. Obtain the site permit, coating safety data and dust assessment. Check
   exhaust and wastewater limits, averaging periods and monitoring points.

## Source register and reuse

- **A** — [Forbo, Marmoleum Sheet EPD, November 2017, product definition and Table 2](https://forbo.blob.core.windows.net/forbodocuments/809324/Marmoleum%20Sheet%202%20%26%202.5%20mm-EPD.pdf#page=5).
  Historical grade and ingredient facts only.
- **B** — [MT/Sprout, Made in holland – Forbo, 9 February 2006](https://mtsprout.nl/leiderschap/management/made-in-holland-forbo).
  Factory visit, output range and operations.
- **C** — [Forbo, Assendelft factory](https://www.forbo.com/flooring/en-uk/about-us/organisation/assendelft/p4k6fx).
  Dutch linoleum site identity.
- **D** — [Tarkett, Russian PVC catalogue 2021–22, pp. 16–17](https://media.tarkett-image.com/docs/BR_RU_Tarkett_vinyl.pdf#page=10).
  Site capacity and line counts.
- **E** — [US OSHA, Wood Dust eTool](https://www.osha.gov/etools/woodworking/production/wood-dust).
  Federal agency guidance, exposure limits only.

Treat A–D as copyrighted with no redistribution licence assumed. Only
individual facts inform the calculations and original descriptions here.
For E use only US government factual guidance, excluding third-party works.
[Ullmann, Floor Coverings](https://doi.org/10.1002/14356007.a11_263.pub2)
is a discovery pointer only. No values or content taken from it.
