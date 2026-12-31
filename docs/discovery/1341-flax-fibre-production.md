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
| Field dew retting followed by mill scutching for long textile fibre and short tow | [Belgian flax association, processed area per year](https://www.vlasverbond.be/EN/the-belgian-flax-industry) reports about 90,000 t of straw processed annually and separately lists 20,000 t/yr of scutched long fibre. Moisture and buyer specifications are **OPEN**. The [Alliance observatory, July 2025 to March 2026 scutching season update](https://allianceflaxlinenhemp.eu/en/flax-linen-hemp-economic-observatory) reports at least 142,000 t of certified long fibre from European mills. | Select the mill stage. Long fibre has a market before combing. |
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

The [Belgian flax association’s annual figures](https://www.vlasverbond.be/EN/the-belgian-flax-industry)
pair approximately 90,000 t of straw with 20,000 t of scutched long fibre,
10,000 t of tow, 42,000 t of shives and 9,000 t of linseed. Divide each
mass by 20,000 to express the balance per tonne of long fibre. The source
gives no common moisture basis. **ASSUMED** 10% moisture by wet mass in
every stream, with no evaporation. All masses exclude packaging.

| Stream | t per t long fibre | Share of straw (rounded) |
| --- | ---: | ---: |
| Purchased straw | 4.50 | 100% |
| Scutched long fibre | 1.00 | 22% |
| Tow | 0.50 | 11% |
| Shives | 2.10 | 47% |
| Linseed | 0.45 | 10% |
| Unaccounted mass by difference | 0.45 | 10% |

Including the residual, outputs total **4.50 t**, matching the input of
4.05 t dry matter and 0.45 t water. The approximate annual totals leave
9,000 t unaccounted for. This gap cannot establish a dust yield.

Classifying the entire gap as collected waste would conflict with the
[Alliance process map, p. 2](https://allianceflaxlinenhemp.eu/en/document_resources/13/download#page=2),
which describes waste-free scutching and lists horticultural compost as
an outlet for dust. Treat captured dust as a potential recovered stream.
Its mass and destination, airborne losses and any rejects remain **OPEN**.

Scutching electricity (kWh/t long fibre) and packaging mass are **OPEN**.
For electricity, check the Alliance’s *Life Cycle Assessment (LCA) of
European Flax™ Scutched Flax* report and the EF 3.1 dataset listed on
the map, subject to licence terms. Verify that mill consumption can be
separated from upstream operations.

## Qualification and priority

For a later LCI, verify which fractions sell and which require treatment.
Record dry and delivered masses, destinations and comparable mill-gate prices
per kg. Apply the [system model](../system-model.md) by testing subdivision
first, then applicable physical relationships and the price-ratio rule for
shared burdens. Leave allocation **OPEN**. Count seed only where separated.

Keep **P3**. Confirm deployment with a mill lot linking retting history,
buyer grade, moisture by stream, weighed rejects and metered line electricity.
FAO or Eurostat straw totals on a comparable retted basis remain **OPEN**.
