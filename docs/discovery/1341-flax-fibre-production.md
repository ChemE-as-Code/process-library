# Flax fibre production by mechanical scutching

[Issue #1341](https://github.com/ChemE-as-Code/process-library/issues/1341) ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · **P3**.
No process ID reserved. Calculation maturity and review **not assessed**.

## Route screen

The issue identifies *Flax Fiber* in [Kirk-Othmer](https://doi.org/10.1002/0471238961)
(chapter DOI, edition and sections **OPEN**) and points to
[Ullmann’s *Cellulose*, pub2, §2.4, p. 305](https://doi.org/10.1002/14356007.a05_375.pub2)
for the flax sequence. These are discovery leads only. The
[Alliance process map, p. 2](https://allianceflaxlinenhemp.eu/en/document_resources/13/download#page=2)
places dew retting in the field and mechanical extraction before fibre preparation.

| Route and outlet | Evidence of scale | Decision |
| --- | --- | --- |
| Field dew retting followed by mill scutching for long textile fibre and short tow | [Belgian flax association, processed area per year](https://www.vlasverbond.be/EN/the-belgian-flax-industry) reports about 90,000 t of straw annually. The [Alliance observatory, July 2025 to March 2026 scutching season update](https://allianceflaxlinenhemp.eu/en/flax-linen-hemp-economic-observatory) reports at least 142,000 t of certified long fibre from European mills. Neither series isolates the proposed grade. | Select the mill stage. Long fibre has a market before combing. |
| Water retting in tanks followed by scutching | Comparable throughput **OPEN** | Defer pending water demand and treatment data for spent liquor. |
| Enzyme-assisted retting followed by extraction | Commercial throughput **OPEN** | Defer pending enzyme dose and long-fibre recovery. |
| Hackling scutched fibre into aligned line and additional short tow | Grade-specific output **OPEN** | Stop before hackling to keep combing losses separate from scutching tow. |
| Cottonising short fibre for composite reinforcement | Qualified composite-grade volume **OPEN** | Separate product requiring a cut-length distribution and cleanliness specification. |

## Product and mill boundary

Count **1 t net of baled, scutched, unhackled long flax fibre** for textile
hackling at the mill gate, **ASSUMED** 10% moisture by wet mass (900 kg dry
fibre and 100 kg water). Buyer limits for residual shives, strength and
length are **OPEN**.

Purchase bales of dew-retted straw with seed still attached. Cultivation,
pulling, field retting, drying, farm baling and delivery are upstream because
the mill receives straw ready to break. Carry their burdens through the straw
supplier in a cradle-to-gate study. No retting bath or enzymes enter this mill.

Open bales, remove and collect seed, spread stems, break the woody core,
scutch, separate tow and shives, extract dust, grade and bale the long fibre.
Purchase electricity for drives, aspiration and pressing, plus bale ties and
wrapping. Track incoming packaging separately for recovery or disposal.
Seed leaves whole. Oil pressing, hackling and spinning are downstream.
See [nonwoven fabrics](1198-nonwoven-fabrics.md) and
[textile dyeing and finishing](1256-textile-dyeing-finishing.md) for later operations.

## Screening balance

The [LGCgE-hosted brochure, “Valorisation des composantes de la plante”, first paragraph](https://www.lgcge.fr/wp-content/uploads/2018/04/brochure_p2ar.pdf#page=7)
gives straw-based recoveries. **ASSUMED** joint case using the upper long-fibre
yield (20%), lower tow and seed yields (10% and 5%) and reported shive share
(50%). The source does not establish a common moisture basis. Use 10% wet
basis throughout with no evaporation (**ASSUMED**). All masses below exclude packaging.

- Purchased straw = 1 / 0.20 = **5.00 t**.
- Besides 1.00 t long fibre, recover 5 × 0.10 = **0.50 t tow**,
  5 × 0.50 = **2.50 t shives** and 5 × 0.05 = **0.25 t seed** as potential co-products.
- The remaining **0.75 t** by difference covers dust and impurities.
  Treat it as collected waste for screening (**ASSUMED**). Actual recovery,
  airborne losses and disposal route are **OPEN**.
- Total output = 5.00 t, matching 4.50 t dry matter and 0.50 t water in.
  Scutching electricity (kWh/t long fibre) and packaging mass are **OPEN**.

## Qualification and priority

For a later LCI, verify which fractions sell and which require treatment.
Record dry and delivered masses, destinations and comparable mill-gate prices
per kg. Apply the [system model](../system-model.md) by testing subdivision
first, then applicable physical relationships and the price-ratio rule for
shared burdens. Leave allocation **OPEN**. Count seed only where separated.

Keep **P3**. Confirm deployment with a mill lot linking retting history,
buyer grade, moisture by stream, weighed rejects and metered line electricity.
FAO or Eurostat straw totals on a comparable retted basis remain **OPEN**.
