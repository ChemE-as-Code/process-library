# Molybdenum concentrate recovery

[Issue #784](https://github.com/ChemE-as-Code/process-library/issues/784) ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · **P2**.
Discovery brief only. No process ID reserved. Maturity and review status unassessed.

## Route and scale

Start with **by-product recovery at a copper mine**. Quebrada Blanca, Chile,
provides a design for the selective flotation circuit and test data for its
bulk Cu–Mo feed [2]. The forecast averages 18 million lb of contained Mo per
year over the mine life. Actual circuit performance remains **OPEN**.

**Dedicated Mo mining** warrants a separate ore-to-concentrate model with
its own comminution, molybdenite flotation, gangue tailings and overall
recovery. Both routes operate commercially. USGS counts two primary and
seven by-product operations in the US in 2025 and estimates their combined
output at 40,000 t of contained Mo [1]. These statistics establish scale only.

## Screening balance

Use **1 t dry molybdenum concentrate** at the bagging station. **ASSUMED**
for screening, all Mo occurs as MoS₂ and the design assay is 50 wt% Mo [2].
*Calculated* from atomic weights [3], the equivalent MoS₂ grade is
0.50 × (95.95 + 2 × 32.06) / 95.95 = 83.4 wt%. The balance includes
other minerals. **1 t contained Mo** requires 1 / 0.50 = 2 t dry
concentrate. Double all flows below for that basis.

Condition bulk concentrate, depress copper minerals and float molybdenite
in roughers. Regrind and clean in three stages, then thicken, filter,
dry and bag the Mo product. Include wet caustic scrubbing of H₂S [2].
The four-cleaner tests achieved 97.4% recovery at 49.6% Mo. Use the
report's projected 95% separation efficiency as Mo stage recovery
(**ASSUMED**) with the composite bulk assay of 0.61% Mo and 26.7% Cu.
This combines test and design inputs. Mining, ore grinding, bulk flotation
and their tailings lie upstream.

*Calculated*, in tonnes per tonne of dry Mo concentrate, with rounding
only for display. **ASSUMED** all mineral solids leave in the two products.

| Quantity | Calculation | t |
|---|---|---:|
| Dry bulk feed F | 0.500000 / (0.0061 × 0.95) | 86.281277 |
| Dry selective flotation tailings to copper thickener | F − 1 | 85.281277 |
| Mo entering | F × 0.0061 | 0.526316 |
| Mo remaining in copper product | 0.526316 − 0.500000 | 0.026316 |
| Bagged concentrate at 4% moisture, wet basis [2] | 1 / (1 − 0.04) | 1.041667 |
| Water in bags | 1.041667 − 1 | 0.041667 |

Dry solids close at 1 + 85.281277 = 86.281277 t and contained Mo at
0.500000 + 0.026316 = 0.526316 t. The much larger tailings stream is
saleable copper concentrate after dewatering. Its residual Mo is already
included in its dry mass.

**OPEN** water, reagent and gas rates. **ASSUMED** NaHS for copper
depression and nitrogen for flotation, based on the site reagent list
and nitrogen testwork [2]. Count NaOH in scrubber make-up. Let W include
feed water, dilution, wash water and reagent solvents, and R include
active reagents and net external gas inputs, all in tonnes on the same
basis. Cancel internal recycles. **ASSUMED** negligible reagent retention
in bags and no accumulation. *Calculated* combined mass in copper slurry,
liquid returns and purges, dryer vapour and scrubbed exhaust is
85.281277 + W − 0.041667 + R t. Adding the bags gives
86.281277 + W + R t, equal to total input. This closes total mass
symbolically only. Individual water and sulfur partitions remain **OPEN**.

## Library interfaces

The copper and Mo concentrates share upstream mining and bulk flotation
burdens as well as separation duties. Keep both outputs explicit. Apply the
[system model hierarchy](../system-model.md#2-multi-functionality) when
data permit subdivision, evaluation of physical relationships and, if
needed, the price-based choice between economic and mass allocation.
Allocation remains **OPEN**.

Stop before [roasting to oxide (#1095)](https://github.com/ChemE-as-Code/process-library/issues/1095).
The [ferromolybdenum-1 design](https://github.com/ChemE-as-Code/process-library/blob/main/processes/ferromolybdenum-1/DESIGN.md)
starts with technical oxide. The [metal powder brief](1494-molybdenum-metal-powder.md)
starts with purified trioxide. Neither consumes this sulfide directly.

## Open points

- Obtain operating assays, cleaner recycle loads and measured stage recoveries.
  Check expected 1.5–2.0% Cu in the Mo product [2] against buyer limits and
  determine whether further treatment is necessary.
- Meter electricity, dryer heat, fresh water, nitrogen, NaHS and caustic per
  dry tonne of bulk feed. The 500 kW regrind mill rating [2] alone cannot
  establish specific energy use. Measure scrubber purge and vent composition.
- Obtain a dedicated mine balance and separate utility records before
  comparing routes on a contained-Mo basis.

## Source register

1. [USGS, Mineral Commodity Summaries 2026, Molybdenum](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-molybdenum.pdf),
   Domestic Production and Use. Public domain. US production and mine types.
2. [Teck, Quebrada Blanca Operations, February 2024](https://minedocs.com/25/QuebradaBlanca-TR-12312023.pdf),
   pp. 13-5–13-8 (testwork and projections), 17-4–17-7 (equipment,
   moisture and reagents), 19-14 (forecast and copper assay).
   Public technical report, no open licence assumed. Facts only.
3. [CIAAW, Abridged Standard Atomic Weights](https://ciaaw.org/abridged-atomic-weights.htm),
   Mo and S entries. Public reference, no open licence assumed. Facts only.
4. [Ullmann’s, Molybdenum and Molybdenum Compounds](https://doi.org/10.1002/14356007.a16_655.pub2),
   §§3, 4.1 and 10. Licensed pointer only. No design inputs taken.
