# Archived dry and rain comparison

All values below are model outputs from 14-day runs. Each dry/rain pair starts from the same digester state and uses the same buffer dose.

| Configuration | Quantity | Dry | Rain | Rain minus dry |
|---|---|---:|---:|---:|
| MLE, classical ADM1 | Cumulative methane (kg) | 3,873.00 | 3,975.09 | +102.10 (+2.64%) |
| MLE, classical ADM1 | Mean digestate pH | 6.4770 | 6.4730 | -0.0040 |
| A2/O, no added buffer | Cumulative methane (kg) | near zero | near zero | numerical floor |
| A2/O, no added buffer | Mean digestate pH | 4.4179 | 4.4180 | +0.0001 |
| A2/O, no added buffer | Mean dissolved inorganic P (mg P/L) | 202.19 | 203.27 | +1.08 |
| A2/O, 25 mmol/L bicarbonate | Cumulative methane (kg) | 3,135.86 | 3,228.56 | +92.70 (+2.96%) |
| A2/O, 25 mmol/L bicarbonate | Mean digestate pH | 6.7051 | 6.7033 | -0.0018 |
| A2/O, 25 mmol/L bicarbonate | Mean dissolved inorganic P (mg P/L) | 198.88 | 199.93 | +1.05 |

## What the linked simulations show

- The MLE rain pair received 839.60 kg more net COD over 14 days. Total biogas increased while the mean methane mole fraction fell from 59.985 to 59.732 mol% on the wet basis. The last seven days accounted for the cumulative methane difference.
- The A2/O rain pair received 1,003.18 kg more net COD and 34.28 kg more total P. The bicarbonate case emitted 92.70 kg more methane. Re-evaluating the saved reaction states attributed 69.48 kg of additional biological methane to the acetate route and 21.61 kg to the hydrogen route. The gas output also includes changes in the internal methane inventory and dissolved discharge.
- In the buffered A2/O rain pair, the extra gross dissolved P release via polyphosphate consumption during VFA storage was 21.72 kg P. Additional direct polyphosphate lysis produced 0.04 kg P. Temporal changes in reactor inventory and dissolved P discharge are distinct from these gross release rates. The positive rain-minus-dry dissolved P difference peaked 1 hour 45 minutes after waterline flow returned to the dry value.
- Buffered A2/O VFA concentration rose by at most 21.47 mg COD/L relative to dry. At the maximum pH difference, modeled bicarbonate was 28.66 mmol/L in dry and 28.57 mmol/L in rain. The replay CSV includes reactor VFA, carbonate alkalinity, stored polyphosphate, and reaction-specific production/release rates on the common time axis.

During archived checkout testing, we observed that the default basic ASM2d-to-ADM1 bridge lacks explicit dissolved and polyphosphate P states. With the original A2/O component basis it also fails on particulate inert nitrogen. The local phosphorus-enabled bridge retains those states and checks COD, TKN and total P against the common measured basis before downstream digestion. Its local COD check avoids a small native rescaling that otherwise affected 142 of the archived dry feed intervals.

[The archived values checked by the runner](archived-summary.json) are retained at full precision. The checks are retrospective and compare software results on the same fixtures, with observed environmental and numerical settings documented in [the protocol](README.md).
