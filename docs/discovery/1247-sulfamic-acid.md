# Purified crystalline sulfamic acid

Proposed, unreviewed discovery brief for [#1247](https://github.com/ChemE-as-Code/process-library/issues/1247).
[Coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[Parent #306](https://github.com/ChemE-as-Code/process-library/issues/306).
Library priority P3. Discovery priority pending qualification. No process ID reserved.
Calculation maturity — Not assessed.

## Product and route decision

The functional unit is 1 t of contained H3NSO3 at the plant gate in dried,
recrystallized crystals. **ASSUMED** minimum assay is 99 mass % as shipped.
At the limit, shipped mass is *calculated* as 1/0.99 = 1.0101 t.
Moisture and individual impurity limits are **OPEN**.

| Route | Demonstrated scale and evidence | Implication |
| --- | --- | --- |
| Urea and oleum | A describes conventional large-scale manufacture. Demonstrated throughput **OPEN**. | The described purification train reaches dried crystals. |
| Ammonia and SO3 followed by nitric acid hydrolysis of ammonium salts | B claims the chemistry. Demonstrated scale **OPEN**. | Salt handling and nitrate disposition would require separate balances. |

**Select urea and oleum** because A connects industrial practice to the required
product form. Deployment of the selected configuration remains **unverified**.
Neither citation establishes a named operating plant with this boundary.

## Battery limits

- Purchase urea, oleum and process water. Oleum strength and scrubber reagent are **OPEN**.
- Dissolve urea under cooling, then heat to complete reaction. Dilute and separate
  crude solids, redissolve in water, cool to crystallize, filter, wash and dry (A).
  Exclude upstream acid manufacture, fine milling and conversion to sulfamate salts or sweeteners.
- Export crystals. **ASSUMED** no saleable co-product. Route CO2 through an
  **ASSUMED** acid mist scrubber to vent. Residual sulfur emissions are **OPEN**.
- **ASSUMED** send spent acid to external recovery as waste and aqueous purges,
  wash effluent and scrubber blowdown to wastewater treatment. Keep any internal
  mother liquor returns inside the boundary.

## Mass per functional unit

Ideal reaction only, with **ASSUMED** complete conversion and recovery.
Balancing the reactants and products in A gives the *calculated* net equation
CO(NH2)2 + H2SO4 + SO3 → 2 H3NSO3 + CO2.
**ASSUMED** nominal atomic masses in kg/kmol are H 1, C 12, N 14, O 16 and S 32.
The *calculated* product basis is 2 × (3 + 14 + 32 + 3 × 16) = 194 kg per kmol of reaction.

| Stream | Direction | *Calculated* kg per t contained, rounded |
| --- | --- | ---: |
| Urea | In | 1000 × (12 + 16 + 2 × 14 + 4)/194 = 309.28 |
| H2SO4 in oleum | In | 1000 × (2 + 32 + 4 × 16)/194 = 505.15 |
| Free SO3 in oleum | In | 1000 × (32 + 3 × 16)/194 = 412.37 |
| Contained sulfamic acid | Out | 1000 × 194/194 = 1000.00 |
| CO2 generated | Out | 1000 × (12 + 2 × 16)/194 = 226.80 |
| Ammonium salts | Out | 0 by ideal stoichiometry. Actual side formation **OPEN**. |

*Calculated residual (in − out)* = (309.28 + 505.15 + 412.37) −
(1000.00 + 226.80) = **0.00 kg/t**. Each flow follows independently from
stoichiometry. The acid components represent consumption, not the purchased blend.

| Plant balance extension | kg/t contained |
| --- | --- |
| Excess urea and oleum, net fresh purchases | **OPEN** |
| Spent acid export and internal acid recycle | **OPEN** |
| Mother liquor return, purge and dissolved product loss | **OPEN** |
| Water intake, dryer vapor, retained impurities and effluent | **OPEN** |
| Scrubber inputs, captured sulfur and actual vent CO2 | **OPEN** |

Plant residual **OPEN** pending measured flows and assays. Internal returns cancel
at the gate. No stream was estimated by difference.

## Utilities

Steam for heating and drying **OPEN** (kg/t). Electricity for agitation,
pumping, filtration and drying **OPEN** (kWh/t). Cooling for dissolution,
dilution and crystallization **OPEN** (MJ/t). No annual rate conversions.

## Source register

Public patent disclosures consulted for qualitative facts only. No open reuse
licence established for either English translation. No source design values used.
The translations lack printed column and line numbering, so locations use
section and paragraph or claim identifiers.

- **A** — [CN112755930B](https://patents.google.com/patent/CN112755930B/en),
  Description, Background, paragraphs 2–3 (conventional route and grade finishing),
  worked process steps S2–S3 (crude isolation and purification).
- **B** — [DE2637948C3](https://patents.google.com/patent/DE2637948C3/en),
  claim 1 (ammonia route and hydrolysis).
