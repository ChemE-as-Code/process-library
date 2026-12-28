# Cheesemaking — block Cheddar (#748)

**Functional unit** — 1 kg net of mild, full-fat Cheddar at the dairy gate after
three months of sealed ripening (ASSUMED release age). The target is 37% water
(ASSUMED from the ADPI example, A), with calculated wet-basis fat of 34.11%
and protein of 23.68%. Fat accounts for 34.11/63 = 54.1% of dry matter,
consistent with the premium Cheddar example in A. This is a proposed grade,
pending a buyer specification.

## Route and boundary

Nasonville reports about 1.2 million lb of milk per day on its Cheddar side
(D, opening plant description). That establishes commercial scale for Cheddar.
For the reference line use dry salting and vacuum block forming (C, Fig. 16.26,
about 1,600 kg/h equipment capacity). The equipment rating is independent of
the Nasonville throughput.

Include milk standardisation by blending, pasteurisation, direct starter
and rennet addition, setting, cutting, cooking and stirring. Drain sweet whey,
cheddar the curd, mill and dry salt it. Collect subsequent salty drainage
separately. Vacuum consolidation provides the pressing step. Ripen the sealed
blocks under refrigeration (A, C). Count the cold hold here and account for
packaging materials and operations separately. Processed cheese (#749) is
outside this boundary.

## Screening balance

Use 1,000 kg of standardised cow milk at the vat as the calculation basis.
ASSUMED blend targets use B, table 2.1 averages for water (87.5%), fat (3.9%)
and protein (3.4%). Assign the remaining 5.2% by difference to other solids
to avoid summing independently rounded constituent averages. The protein/fat
ratio is 34/39 = 0.872, within A's Cheddar range. The individual blend inputs
are OPEN. Assume lossless blending and heating, negligible starter and rennet
mass and no evaporation or gas loss during make.

Apply the Van Slyke and Price estimate in A (pp. 3–4), in kg per batch.
ASSUMED Holstein milk gives 0.77 × 34 = 26.18 kg casein. Model cheese
protein as retained casein alone (ASSUMED), subtracting the equation's
0.1 percentage point of milk mass. Thus cheese fat is 0.93 × 39 = 36.27 kg
and protein is 26.18 − 1 = 25.18 kg. Predicted cheese mass is
(36.27 + 25.18) × 1.09 / (1 − 0.37) = **106.318 kg**. The solids factor
already includes retained salt.

ASSUMED dry salt input is 2 kg, including 0.2 kg lost to salty drainage.
Subtract cheese components from combined inputs, set aside the lost salt,
then assign 1% of each remaining whey component to late drainage (ASSUMED
split for bookkeeping only). Add the lost salt back to that drain alone.
ASSUMED sealed ripening conserves mass. All outputs below are calculated
in kg, rounded independently. Solids equal mass less water and include fat
and protein.

| Stream | Mass | Fat | Protein | Water | Solids |
| --- | ---: | ---: | ---: | ---: | ---: |
| Milk in | 1000.000 | 39.000 | 34.000 | 875.000 | 125.000 |
| Salt in | 2.000 | 0 | 0 | 0 | 2.000 |
| Ripened Cheddar out | 106.318 | 36.270 | 25.180 | 39.338 | 66.981 |
| Sweet whey out | 886.527 | 2.703 | 8.732 | 827.306 | 59.221 |
| Salty drainage out | 9.155 | 0.027 | 0.088 | 8.357 | 0.798 |
| Ripening weight loss | 0 | 0 | 0 | 0 | 0 |
| Residual before rounding | 0 | 0 | 0 | 0 | 0 |

**Feed to #750** — transfer the unsalted liquid rennet whey at drainage,
before skimming or dilution. The sweet whey row gives the entire batch feed
(59.221/886.527 = 6.68% solids and 2.703/886.527 = 0.305% fat).
Exclude the salty drain and cleaning liquids. Confirm pH, temperature,
salt carryover and acceptance limits with #750.

D's “All the way with whey” gives a general plant rule of thumb equivalent
to 1,000/10 = 100 kg cheese. It specifies neither Cheddar moisture nor age.
Comparison at 37% moisture remains **OPEN**. For a measured batch on the
same milk basis and at release, multiply its cheese mass by its dry fraction
and divide by 0.63 before comparing.

## Shared burdens and utilities

Following [the system model, section 2](../system-model.md), assign
cheese-only work after whey separation, including cooling during ripening,
directly to cheese. Treat salty drainage as waste pending evidence of sale.
For shared inputs there is no demonstrated physical driver for this combination
of fermentation and separation. Propose economic allocation provisionally
because wet mass heavily weights whey water. Both products exceed the 1% cutoff.
Matched gate prices per kg are OPEN, so the rule remains unresolved.

With C = 106.318 kg cheese and W = 886.527 kg whey, mass allocation gives
C/(C + W) = 10.71% to cheese and 89.29% to whey. Use mass if the higher/lower
price ratio is at most 5. Above 5 use economic shares. At an ASSUMED
cheese/whey price ratio of 10 for sensitivity, cheese takes
10C/(10C + W) = 54.53% and whey takes 45.47%.

| Item | Evidence needed per batch |
| --- | --- |
| Heat | OPEN for pasteurisation, vat cooking and cleaning, net of heat recovery |
| Electricity | OPEN for drives, pumps, vacuum and chilling. Meter ripening-room cooling separately over the hold. |
| Water | OPEN for rinses, cleaning and cooling makeup |
| Salt | Verify assumed dose and retention by weighing additions and assaying both drains. |
| Wastewater | OPEN for cleaning volume, organic load and final fate of salty drainage. Count that drain only once. |

## Open items and next deliverable

Confirm the release specification, blend recipe, actual component recoveries,
ripening shrinkage, utility readings and coproduct prices. The next deliverable
is a single plant batch reconciliation sheet linking vat assays to weighed
drains, pressed and released block weights and moisture-adjusted yield.

## Source register

Each source is treated as copyrighted. Only factual inputs and methods are
used in original calculations and prose. No redistribution rights assumed.

- **A** — [ADPI, Factors that Affect Cheese Yield](https://www.adpi.org/wp-content/uploads/2022/08/COE-Article_Factors-That-Affect-Cheese-Yield_2022.pdf),
  pp. 1–4, Cheddar composition, standardisation, yield equation and starter contribution.
- **B** — [Tetra Pak, The Chemistry of Milk](https://dairyprocessinghandbook.tetrapak.com/chapter/chemistry-milk),
  table 2.1, cow milk composition.
- **C** — [Tetra Pak, Cheese](https://dairyprocessinghandbook.tetrapak.com/chapter/cheese),
  discussion of Figs. 16.1 and 16.26, Cheddar sequence and vacuum pressing.
- **D** — [Barbara Harfmann, Dairy Foods, March 2025](https://digitaledition.dairyfoods.com/march-2025/inside-the-plant/),
  Nasonville plant profile and “All the way with whey”, scale and approximate mass ratio.
