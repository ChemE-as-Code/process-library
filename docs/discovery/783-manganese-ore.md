# Manganese ore beneficiation and ferroalloy feed

[Issue #783](https://github.com/ChemE-as-Code/process-library/issues/783) ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · P1.
No process ID reserved. Maturity and review unassessed.

## Product and boundary

Start with mined run-of-mine ore at the stockpile. Mining stays upstream.
Crush, wash and screen the ore, then separate the denser fraction in
ferrosilicon medium. Recover the medium, dewater the concentrate and
tailings, and return clarified water to washing. Stop at saleable concentrate
before transport, sintering or smelting.

**One tonne of dry concentrate contains 0.419 t Mn** at an ASSUMED
41.9 wt% Mn on a dry basis. This adopts the historic Mamatwan product
assay [2]. The plant averaged 117.8 t/h of concentrate over July–October
1990 and used it for sintering. That establishes commercial separation
scale. Acceptance for direct sale remains OPEN.

## Screening balance

Mamatwan reported 37.7% Mn in prepared dense-medium separation (DMS)
feed and a 45.15% mass yield [2]. **ASSUMED** both apply on a dry basis
and all run-of-mine solids reach DMS without a lump bypass or separate
slimes loss. Hence the screening ore grade is also 37.7% Mn.

*Calculated* per tonne of dry concentrate, rounded after calculation.

| Stream | Dry ore solids (t) | Contained Mn (t) |
| --- | ---: | ---: |
| Ore in | 1 / 0.4515 = 2.21484 | 2.21484 × 0.377 = 0.83499 |
| Concentrate out | 1.00000 | 1 × 0.419 = 0.41900 |
| Tailings out | 2.21484 − 1 = 1.21484 | 0.83499 − 0.41900 = 0.41599 |

*Calculated* Mn recovery is 0.419 / 0.83499 = **50.2%**. The residual
tailings assay is 0.41599 / 1.21484 = **34.2% Mn**. This exceeds the
32–33% cited for rejects [2]. Check which fractions the reject assay
covers before assigning a disposal or resale route.

*Calculated* medium makeup is 167 g/t feed [2] × 2.21484 t = 0.370 kg.
**ASSUMED** all makeup leaves with tailings at steady state, separate
from the ore solids above.

Water rates are **OPEN**. For an ASSUMED dry inlet with no evaporation
or purge, let C and T be tonnes of water retained in concentrate and
tailings respectively. *Calculated* fresh makeup W = C + T after cancelling
internal recycle. Total mass in and out then agrees in tonnes:

```text
2.21484 + 0.00037 + W = (1 + C) + (1.21484 + 0.00037 + T)
```

## Library interfaces

USGS documents commercial ore use in manganese alloy production [1].
Follow up with [#1077](https://github.com/ChemE-as-Code/process-library/issues/1077)
for ferromanganese and silicomanganese smelting. Specify any intervening
sintering separately. Match dry Mn and Fe assays, phosphorus limits,
particle size and shipment moisture to the receiving plant first.

Steelmaking (`iron-steel-1`) consumes ferroalloys at the ladle. Its
`feed:ALLOY` currently represents them as iron. Before linking, resolve
the alloy grade and addition rate, track actual Mn, Fe, Si and C mass
fractions on the delivered alloy basis, and reconcile Mn recovery through
smelting and steelmaking. Never substitute concentrate tonnes for alloy tonnes.

## Open points

- Obtain paired stockpile and DMS measurements including lump sales,
  slimes and moisture to replace the assumed preparation yield.
- Verify product Fe (historically 4.1% [2]), Mn/Fe and P against a
  buyer specification. Confirm whether agglomeration is required.
- Meter crushing, separation, pumping and dewatering electricity and
  measure water losses and medium carryover. The 32.89 kWh/t sinter
  reported in [2] belongs outside this balance.

## Source register

1. [USGS, Mineral Commodity Summaries 2026](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026_ver.1.2.pdf#page=128),
   Manganese, Domestic Production and Use. Public domain. Commercial context only.
2. [Pienaar and Smith, INFACON 6 (1992)](https://pyrometallurgy.co.za/InfaconVI/1131-Pienaar.pdf),
   pp. 134–135, heavy-medium separation discussion and Tables III–IV.
   Publicly accessible, copyright retained. Individual operating facts only.
3. [Ullmann’s, Manganese and Manganese Alloys](https://doi.org/10.1002/14356007.a16_077),
   §§3–4, pp. 177–180. Licensed reference for further reading on ore
   preparation only. No text or data used.
