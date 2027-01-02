---
stage: design-brief/v1
issue: 1247
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: inorganic-chemicals
family_note: ''
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: absent
---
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
| Urea and oleum | F reports a stirred batch and filtration. A describes large-scale manufacture. Demonstrated throughput **OPEN**. | The described purification train reaches dried crystals. |
| Ammonia and SO3 followed by nitric acid hydrolysis of ammonium salts | B claim 1 requires nitric acid. Hydrolysis of ammonium imidodisulfonate also produces ammonium hydrogen sulfate (G). Demonstrated scale **OPEN**. | Salt handling and nitrate disposition would require separate balances. |

**Select urea and oleum** because F demonstrates crude isolation at 90% yield on urea
and describes hot-water recrystallization. A supplies the drying step. Deployment of the selected configuration remains **unverified**.
These disclosures do not establish a named operating plant with this boundary.

## Battery limits

- Purchase urea, oleum and process water. Purchased makeup strength and scrubber reagent are **OPEN**.
- For the F case, stir urea into excess oleum under cooling and filter the slurry.
  For finishing, redissolve in water, cool to crystallize, filter, wash and dry (A).
  Exclude upstream acid manufacture, fine milling and conversion to sulfamate salts or sweeteners.
- Export crystals. **ASSUMED** no saleable co-product. Route CO2 through an
  **ASSUMED** acid mist scrubber to vent. Residual sulfur emissions are **OPEN**.
- Return restored oleum internally (F). **ASSUMED** send any acid purge to external recovery and aqueous purges,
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

### Batch case before purification

Use F, Example 1. Scale its weight parts by *calculated* k = 1000/(194 × 0.90)
= 5.72738 kg per part for 1 t contained in crude solids. **ASSUMED** the yield
shortfall represents unconverted feed, with no side reactions or acid losses.
The unreacted amounts are feed equivalents across all outlets. Actual speciation,
entrainment and the fate of missing urea are **OPEN**.

| Stream | Calculation | kg/t contained |
| --- | --- | ---: |
| Gross urea in | 60k | 343.64 |
| Gross 45% oleum in, including initial charge | (178 + 356)k | 3058.42 |
| Contained acid out | 194 × 0.90k | 1000.00 |
| CO2 out | 44 × 0.90k | 226.80 |
| Unreacted SO3, by difference | (534 × 0.45 − 80 × 0.90)k | 963.92 |
| Unreacted H2SO4, by difference | (534 × 0.55 − 98 × 0.90)k | 1176.98 |
| Urea loss equivalent, by difference | 60 × (1 − 0.90)k | 34.36 |

*Calculated residual* = (343.64 + 3058.42) − (1000.00 + 226.80 + 963.92 +
1176.98 + 34.36) = **0.00 kg/t** by construction. The initial 356k is working
inventory. Fresh makeup depends on recovery. Recrystallization loss is **OPEN**.
Divide these batch quantities by the overall finishing recovery fraction to
express them per tonne contained in dried crystals.

| Plant balance extension | kg/t contained |
| --- | --- |
| Net fresh urea and oleum purchases | **OPEN** |
| Spent acid export and internal acid recycle | **OPEN** |
| Mother liquor return, purge and dissolved product loss | **OPEN** |
| Water intake, dryer vapor, retained impurities and effluent | **OPEN** |
| Scrubber inputs, captured sulfur and actual vent CO2 | **OPEN** |

Plant residual **OPEN** pending measured flows and assays. Internal returns cancel
at the gate. No plant flow is inferred from batch closure.

## Utilities

Steam for heating and drying **OPEN** (kg/t). Electricity for agitation,
pumping, filtration and drying **OPEN** (kWh/t). Cooling for dissolution,
dilution and crystallization **OPEN** (MJ/t). No annual rate conversions.

## Source register

Reuse basis for each of A–G is factual extraction and original summary from
public patent disclosures. No open licence assumed for text, translations or
figures. US references use printed columns and lines in the linked scans.
Examples describe separate configurations.

- **A** — [CN112755930B](https://patents.google.com/patent/CN112755930B/en),
  Description, Background, paragraphs 2–3 (conventional route and grade finishing),
  worked process steps S2–S3 (crude isolation and purification).
- **B** — [DE2637948C3](https://patents.google.com/patent/DE2637948C3/en),
  claim 1 specifies nitric acid for hydrolysis and introduction of molten
  salts into that acid. Claim 2 adds cooling above the setting point.
- **C** — [US2880064](https://patentimages.storage.googleapis.com/11/a6/00/cce5cb6d07b0ad/US2880064.pdf),
  Example 1, col. 5, lines 42–62. Premix 3.14 mass parts of 48% oleum per
  part urea at 35–45 °C, giving 1 mol H2SO4 and 1.13 mol SO3 per mol urea.
  A separate 0.22 mol SO3 brings total SO3 to 1.35 mol per mol urea.
  Reactor temperature is 75–85 °C.
- **D** — [US4386060](https://patentimages.storage.googleapis.com/e1/b2/0b/468c9174b71337/US4386060.pdf),
  Example III, col. 5, lines 29–49, reaches 85 °C and yields 93.6%.
  Example IV, col. 5, lines 63–67 through col. 6, lines 1–10, uses SO3
  in a fluorocarbon at 72–74 °C and averages 97% yield on urea fed.
- **E** — [US3051551](https://patentimages.storage.googleapis.com/9f/31/ba/db85d10b183e30/US3051551.pdf),
  claim 1, col. 4, lines 11–23. Evaporation of excess SO3 cools the
  79–82% oleum process during dissolution at 50–70 °C and reaction at
  about 80 °C or above.
- **F** — [US3188175](https://patentimages.storage.googleapis.com/e4/86/6d/a9c4fe16994f08/US3188175.pdf),
  col. 4, lines 25–49. Example 1 adds 60 parts urea and 178 parts 45%
  oleum to about 356 parts of the same oleum at 65–70 °C and reports
  90% yield on urea after filtration. Hot-water recrystallization is optional.
  Col. 2, lines 29–49 describes separating excess oleum, restoring strength
  and quantity with SO3 or oleum, cooling, scrubbing reactor gas and recycling.
- **G** — [US4107279](https://patentimages.storage.googleapis.com/cc/e7/2b/65ea05c4a07f4d/US4107279.pdf),
  col. 1, lines 26–33. The imidodisulfonate fraction gives equimolar
  sulfamic acid and ammonium hydrogen sulfate.
