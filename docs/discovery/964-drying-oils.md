# Drying oils from linseed

[Issue #964](https://github.com/ChemE-as-Code/process-library/issues/964) ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · P2 · Industrial [1].
No process ID is reserved. Calculation maturity and review: **not assessed**.

Choose **refined, unmodified linseed oil for coatings** as the reference drying oil.
Start with **prepared linseed seed**, screw-press it and refine the expressed oil.
This gives a measurable extraction basis [2] and keeps the oil available for
different downstream treatments. ADM confirms commercial crushing and refining
[1]. Its plant configuration and throughput are **OPEN**.

## Route screen

| Route or stage | Grade and material flows | Demonstrated scale and evidence |
| --- | --- | --- |
| Clean, partly dehull, condition and mechanically press | Clarification separates raw (crude) oil from fines. The press leaves oil-rich cake. | Large-scale oilseed practice [3, Processing]. Single-pass laboratory linseed trial using a laboratory rice polisher for dehulling and a Komet CA59G with a 30 mm screw at about 5–6 kg/h [2, Oil expression]. Industrial press-only linseed recovery **OPEN**. |
| Prepress and extract flaked cake with hexane | Recover more crude oil and desolventise the meal. Recover solvent for reuse. | Large-scale oilseed route [3, Processing]. Linseed-specific plant evidence and yield **OPEN**. |
| Water degumming | Remove hydrated gums. Degummed oil is an intermediate that can still contain free fatty acids. | Large-scale vegetable oil refining [3, Oil refining]. |
| Alkali refining and bleaching | Neutralise free fatty acids with caustic, separate soapstock, wash, dry, contact with bleaching earth and filter. The filtrate is the selected refined grade. | Industrial refining of linseed [1]. Specific sequence **ASSUMED** from large-scale edible oil practice [3, Oil refining]. |
| Heat bodying or air blowing | Heat increases viscosity for a bodied (stand) oil. Air blowing produces an oxidised grade. | Patents describe kettle processing [4] and varnish manufacture [5]. Commercial linseed throughput for either route **OPEN**. |
| Add driers | A boiled grade can contain added drying catalysts. It cannot be specified by heating alone. | Commercial boiled linseed oil used in a formulation patent [6]. Dosing plant scale **OPEN**. |

## Basis and boundary

Deliver **one tonne** of bulk refined oil at the filter outlet (functional unit,
**ASSUMED**). Receive cleaned, moisture-conditioned seed as a blend of whole
seed and dehulled kernels. Growing, cleaning, hull removal and conditioning
are upstream. Include pressing, clarification and the refining stages above.
Return fines to cake (**ASSUMED**). Exclude solvent extraction, deodorisation,
oil modification and coating formulation.

Steam, electricity, wash water, caustic and bleaching earth per tonne are
**OPEN**. Hexane make-up is zero by route choice (**ASSUMED**). For the
solvent alternative it is **OPEN**.

**Non-linseed benchmarks** [9]. For integrated rapeseed or sunflower
crushing and refining, EU indicative yearly averages are 0.45–1.05 MWh
of energy and 0.15–0.75 m³ of wastewater discharged per tonne of oil.
For solvent extraction of these seeds, the EU BAT-associated yearly
average for hexane losses is 0.2–0.7 kg per tonne of seed processed.

## Seed balance per tonne of refined oil

The single-pass laboratory trial [2] used a laboratory rice polisher for
dehulling and a Komet CA59G with a 30 mm screw at about 5–6 kg/h.
It provides no evidence of industrial performance.

Mridula et al. [2, Results and discussion, Oil recovery] report oil contents
of 52.14% for kernels and 39.91% for whole seed. Their best recovery was
82.9% of seed oil for a 7:3 kernel-to-whole blend at 6.4% moisture on dry
solids and an 80 °C press head [2, Conclusions]. Applying both assays and
the blend ratio to dry solids is **ASSUMED**. The resulting oil fraction is
0.7 × 0.5214 + 0.3 × 0.3991 = 0.48471 [2].

For screening, retain **98% ASSUMED** of clarified crude oil through refining.
The complementary **2% ASSUMED** represents material removed with gums,
soapstock, washes and spent earth. Actual retention is **OPEN**. Count only
seed-derived mass here. Reagent and water additions and gross waste stream
masses remain **OPEN**.

| Stream | kg per functional unit, calculated from [2] and assumptions above |
| --- | ---: |
| Prepared seed in, 1,000 × 1.064 / (0.48471 × 0.829 × 0.98) | 2,701.96 |
| Crude oil transferred internally, 1,000 / 0.98 | 1,020.41 |
| Refined oil out | 1,000.00 |
| Press cake (meal) out, seed less crude oil | 1,681.55 |
| Refining losses out, crude less refined oil | 20.41 |
| Total out excluding internal transfer | 2,701.96 |

**Unreconciled upper-end case (82.9% recovery).** All seed moisture and unrecovered oil stay in the cake (**ASSUMED**).
The table implies about 210 kg of oil in 1,519 kg of dry cake
(13.9% dry basis), below the 17.48–28.01% dry basis reported at 6.4%
seed moisture [2, Results and discussion, Residual oil]. Holding the
blend assay and refining retention fixed, even the lowest cake oil
fraction gives a recovery of (0.48471 − 0.1748) / (0.48471 × (1 − 0.1748))
= 77.5%, requiring about 2,891 kg of prepared seed per tonne of refined
oil. Higher cake oil increases seed demand.

The displayed precision shows closure only. The trial does not establish
a commercial yield per tonne of harvested seed.

## Library links and allocation

Linseed oil can feed the [alkyd-resin chain](742-alkyd-resins.md)
as in the blend study [7]. That brief selects soybean oil for its base case.
Keep the drying oil distinct from the neighbouring `soybean-oil-refined`
and `epoxidized-soybean-oil-1` entries.

Treat cake as saleable meal (**ASSUMED**). Assign refining to oil alone.
Shared pressing burdens need allocation between crude oil and meal.
With no established physical rule for this pair, apply the
[system model](../system-model.md) [8, §2, step 3]. Use economic allocation
if the higher price per kg exceeds five times the lower, mass otherwise.
The choice is **OPEN** pending comparable gate prices.

## Source register

1. [ADM, Linseed Oil](https://www.adm.com/en-us/products-services/industrial-biosolutions/products/linseed-oil/), introductory producer statement. Scale only.
2. [Mridula, Barnwal and Singh, screw pressing of flaxseed](https://pmc.ncbi.nlm.nih.gov/articles/PMC4348300/), Material and methods (Oil expression and Oil recovery), Results and discussion (Oil recovery, discussion of Fig. 1, and Residual oil), Conclusions.
3. [FAO, Fats and oils in human nutrition](https://www.fao.org/4/v4700e/v4700e0a.htm), chapter 5, Large-scale production, Processing and Oil refining, classical alkaline method.
4. [US2317915A](https://patents.google.com/patent/US2317915A/en), description of continuous bodying in a kettle.
5. [US2318009A](https://patents.google.com/patent/US2318009A/en), description of air blowing and prior varnish practice.
6. [US3228777A](https://patents.google.com/patent/US3228777A/en), description discussing commercial boiled oil and alternative oils for emulsification.
7. [Otabor et al., alkyd resin from blended oils](https://doi.org/10.1016/j.heliyon.2019.e01621), §2.2, Table 1.
8. [Library system model](../system-model.md), §2, subdivision and WBCSD price rule.
9. [Commission Implementing Decision (EU) 2019/2031](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32019D2031), Annex §10, Tables 19 and 20 and the hexane loss limits.

## Open points

- **OPEN** — Confirm buyer limits for acid value, iodine value, colour and residual gums before specifying the refining endpoint.
- **OPEN** — Reconcile the 82.9% recovery with residual cake oil in [2] using paired measurements for the same blend, moisture and press temperature. Verify assay bases and how fines enter the recovery calculation.
- **OPEN** — Obtain plant assays on a common moisture basis, dehulling yield, cake oil and moisture, and stage losses to replace the screening assumptions.
- **OPEN** — Measure utility loads, wastewater and oil carried out with each residue. Confirm meal marketability and prices before allocation.
