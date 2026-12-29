# Flavours and fragrances — Bulgarian rose oil

For #998 (coverage #174), select one perfumery ingredient recovered from
fresh *Rosa damascena* Mill. flowers. Bulgarian rose oil has a published
grade description, a commercial producer and a utility study that separates
primary distillation from recovery of dissolved oil.

**Functional unit** — 1 t net bulk oil at the distillery receiver, targeting
the *Bulgarsko rozovo maslo* specification [1]. Citronellol at 24–35%
is one identifying characteristic. Release against the full specification,
including origin, remains OPEN. This tonne aggregates production across
batches and potentially multiple sites or campaigns.

## Route and scale

| Route | Plant and date | Evidence of scale | Selection |
| --- | --- | --- | --- |
| Water and steam distillation with redistillation of aromatic water (cohobation) | Rosa Eterna, Yasenovo, Bulgaria, company founded 2008 [2]. Bulgarian installation 1 evaluated in 2020 [3]. | Producer reports commercial steam distillation and 100 kg oil capacity, period and operating year OPEN. Study calculates 2 stills × 8 batches/day × 600 kg = 9.6 t flowers/day. | Use installation 1 for engineering arithmetic. The producer does not establish that precise equipment configuration or throughput. |

Only the distilled oil is in scope. Solvent extracts such as rose concrete
are different products. Deployment is supported for steam distillation,
with actual campaign output and the specific recovery train unverified.

## Boundary

- **In** — fresh flowers, fresh water for charging and dilution, steam at the header, cooling service and electricity.
- **Out** — separated primary and recovered oil combined at the receiver, wet spent flowers, net floral water draw if any, wastewater, vents and any returned condensate.
- **Outside** — cultivation, inbound transport, steam generation, downstream water treatment, residue use, packaging and perfume formulation.

Inside, heat the flooded charge, condense the vapour and separate free oil.
Dilute and redistil the aromatic water, separate additional oil and return
hot water to the next charge [3]. Count the recycle only internally.

## Material screen per tonne of oil

Use [3]'s **ASSUMED** yield of 1 kg oil per 3.5 t flowers. Thus
1,000 × 3.5 = 3,500 t flowers and the multiplier for one full operating
day is F = 3,500 / 9.6 = 364.5833 days (rounded). **ASSUMED** fresh
water density is 1 t/m³. Keep non-contact cooling on a separate utility ledger.

| Stream | Calculation | t per t oil |
| --- | --- | ---: |
| Flowers in | 9.6 × F | 3,500 |
| Fresh process water in [3] | (25.6 charging + 13 dilution) × F | 14,072.92 |
| Steam in [3] | 38.16 × F | 13,912.50 |
| Oil out | functional unit | 1 |
| Wet residue out | 3,500 × 2, **ASSUMED** transfer of approximate wet waste factor [4] | 7,000 |

**Unresolved input minus output** = 3,500 + 14,072.92 + 13,912.50
− 1 − 7,000 = **+24,484.42 t/t**. This includes unmeasured water
outlets and possible inventory changes. The wet residue basis comes from
another source. No discharge rate can be inferred from this difference.

## Utilities per tonne

At full utilisation [3], primary stills take 2 × 8 × 1.8 = 28.8 t/day
of steam and cohobation takes 24 × 0.390 = 9.36 t/day. Sum both on the
same boiler basis. For the study's KPN 2000/8 rating (2 t/h saturated
steam at 8 bar, 50 °C feedwater, 1,415 kW thermal), **ASSUMED** constant
specific duty gives (28.8 + 9.36) × F × 1.415 × 3.6 / 2 =
**35,435 GJ/t** of boiler heat (rounded, before fuel conversion).
This upstream equivalent includes feedwater heating. The study's
condensation-only duty is a different basis. Actual fuel input is OPEN.

- Electricity including utility equipment, study-wide screening maximum [3] —
  107.1 kJ/kg flowers × 3,500,000 / 3,600 = 104,125 kWh/t. In-boundary split OPEN.
- Cooling circulation [3] — up to 10.2 L/kg × 3,500,000 / 1,000 =
  35,700 m³/t. Makeup OPEN.
- Boiler makeup OPEN. The daily tap-water total in [3] exceeds the two
  process uses by 40.6 − 25.6 − 13 = 2 m³, while boiler supply is
  stated per hour. Do not count this difference as daily boiler feed.

## Limits and open points

Air emission limits, effluent discharge limits and occupational exposure
limits are **OPEN**. The utility study and wet waste estimate establish
none of these site limits.

1. Obtain dated campaign records, actual oil yield, origin documentation and lot analyses for one commercial train.
2. Meter direct and indirect steam separately, weigh wet solids and measure condensate, floral water, drains, vents and inventory changes over the same batches.
3. Reconcile boiler feed, return temperature, cooling makeup and electricity with site meters.
4. Source the site permits, discharge analyses and applicable hazard and exposure documentation.

**Priority recommendation** — retain P3. Revisit after a single campaign
links saleable grade to measured recovery and resolves the water balance.

## Source register

1. [European Commission, 2014 PGI application, sections 3 and 5](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A52014XC0425%2802%29). Public EU notice, factual grade identifiers only.
2. [Rosa Eterna, company profile](https://rosaeterna.com/en/about-us/). Undated producer site, no open licence assumed, factual claims only.
3. [Stepan Akterian, Food Science and Applied Biotechnology 3 (2020), 196–203](https://www.ijfsab.com/index.php/fsab/article/view/99), methods and results for installation 1 and specific consumptions. CC BY-SA 4.0, individual facts only, independent calculations here.
4. [Bulgarian Chemical Communications 56, D2 (2024), pp. 71–77, introduction](https://www.bcc.bas.bg/BCC_Volumes/Volume_56_Special_D2_2024/BCC-56-D2-2024.pdf#page=69). No open licence assumed, one approximate waste ratio only.

The EU biotech leaflet and the Ullmann and Kirk-Othmer entries in #998
are discovery pointers, **not used for any value**.
