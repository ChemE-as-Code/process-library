# Aluminium oxide for structural ceramics

Unreviewed discovery brief for [#843](https://github.com/ChemE-as-Code/process-library/issues/843)
under [#174](https://github.com/ChemE-as-Code/process-library/issues/174). P3, qualification pending.

## Coverage screen

The product gates in `processes/alumina-1/process.yaml` and
`processes/activated-alumina-1/process.yaml` (titles and summaries) are
smelter feed and porous adsorbent balls respectively.
[White fused grain](768-manufactured-abrasives.md) requires melting.
[Porcelain insulators](782-technical-ceramics.md) already purchase calcined
powder, while [synthetic mullite](1694-synthetic-mullite.md) combines
hydrate with kaolin. The proposed gate fills the powder supply step.
The named #1429 high-purity aluminium brief is absent from this checkout.
Its title suggests metal, but its detailed boundary remains **OPEN**.

## Route screen

| Route from aluminium hydroxide | Demonstrated scale and evidence | Decision |
| --- | --- | --- |
| Kiln calcination followed by grinding to normal-soda structural ceramic powder | Commercial. Alteo offers ground AC34 for structural bodies (B, p. 4) and describes industrial hydrate calcination and milling (A, p. 9). | **Selected** for a documented feed and saleable powder outlet. |
| Calcination followed by jet milling for porous ceramics | Commercial. Alteo identifies the jet-milled ACBJ4C grade (B, p. 4) and industrial jet milling capability (A, p. 9). | Separate particle distribution and end use. |
| Calcination followed by batch ball milling of low-soda powder | Commercial SB series for dense ceramics (B, p. 6). | Requires separate soda control and finer grinding data. |

**OPEN** plant throughput for each grade. Commercial evidence establishes
the product families. The selected mill type, feed contract and performance
of a particular integrated line remain unverified.

## Reference gate

**Functional unit** — 1 kg of screened, ground, normal-soda calcined α-alumina
powder at the bulk silo for structural ceramics. **ASSUMED** acceptance
targets are at least 99.5 mass % Al₂O₃ as delivered and at most 0.1 mass %
loss on ignition (LOI). These are study targets only. **OPEN** ignition
protocol, sodium limit, α fraction and particle size acceptance curve.

- **Inside** — receive washed Bayer aluminium hydroxide, dry as needed,
  calcine in a fuel-fired kiln, cool, grind, screen, return oversize,
  collect dust and transfer accepted powder to storage. Bayer hydrate
  production is documented historically at Gardanne (C, p. 1), and hydrate
  is a kiln feed (A, p. 9). Purchasing dry Bayer hydrate is **ASSUMED**.
- **Outside** — mining, Bayer digestion and precipitation, packaging,
  transport, ceramic formulation, pressing and sintering. No fusion or
  tabular aggregate production.

## Solids and reaction water per functional unit

**Calculated** from D (periodic table entries Al, O and H).
For 2 Al(OH)₃ → Al₂O₃ + 3 H₂O, the mass split in grams is
156.007116 → 101.961276 + 54.045840. Pure dry hydroxide therefore
loses 54.045840 / 156.007116 = 34.64% as water and requires
156.007116 / 101.961276 = 1.53006 kg per kg of pure oxide.

**ASSUMED** complete dehydration, zero residual LOI, 0.5 mass % inert
nonvolatile impurities in all calcined streams, and net withdrawals of
0.008 kg off-grade fines and 0.002 kg collected dust after recycle.
These losses are sensitivity inputs. Collected dust leaves as solid waste.

- **Calculated** gross powder = 1 + 0.008 + 0.002 = 1.010 kg,
  containing 1.010 × 0.995 = 1.00495 kg oxide and 0.00505 kg inerts.
- **Calculated** hydroxide = 1.00495 × 156.007116 / 101.961276 =
  1.537636 kg. Reaction water = 1.537636 − 1.00495 = 0.532686 kg.
- **Calculated** dry commercial hydrate in = 1.537636 + 0.005050 =
  **1.542686 kg**. Out = 1.000000 product + 0.008000 fines +
  0.002000 dust + 0.532686 water vapour = **1.542686 kg**.

**OPEN** measured feed moisture, impurity carryover, reject rates,
kiln fuel (GJ per tonne accepted powder) and electricity (kWh per tonne
accepted powder, including grinding and fans). Obtain matched feed,
silo and reject weights alongside meter readings. Combustion air and
fuel gases sit outside the reaction balance. Direct CO₂ is fuel-only
under the assumed carbonate-free, binder-free feed. Dehydration releases
water. Fuel consumption and carbon content are needed to quantify CO₂.

## Source register

A–C are proprietary Alteo publications with no open licence assumed.
Only qualitative facts are used. All numerical design choices above are
assumptions or calculations using D.

- **A** — Alteo, [REal brochure](https://www.alteo-alumina.com/wp-content/uploads/2021/08/2024_Brochure-REal_260324.pdf#page=9),
  p. 9, calcination and grinding.
- **B** — Alteo, [Technical ceramics brochure](https://www.alteo-alumina.com/wp-content/uploads/2019/PDF-EN/alteo_2018_technicalceramics_brochure_web.pdf),
  PDF pp. 4 and 6, normal-soda and ground low-soda grades respectively.
- **C** — Alteo, [Gardanne operator description](https://www.alteo-alumina.com/wp-content/uploads/2019/PDF/alteo_operateur_de_fabrication_poste_h-f.pdf#page=1),
  p. 1, Bayer unit description.
- **D** — Caleb Bell and contributors, [chemicals 1.5.2](https://pypi.org/project/chemicals/1.5.2/),
  MIT licence. Queried `chemicals.elements.periodic_table`, field `MW`
  for Al (26.981538), O (15.9994) and H (1.00794).
