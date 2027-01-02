---
stage: design-brief/v1
issue: 1066
author: codex
gate: unaccepted
reviewed: false
process_id_reserved: null
process_id: null
family: bio-based-chemicals
family_note: ''
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: present
acceptance:
  brief:
    document: 1066-lignin-recovery.md
    issue: 1066
    author: codex
  sha256: 3d9dc0031e3ba7c84e715dcb37b2d6610808170d403a2911a6db7ae9bf70feb0
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Grade and mill boundary sets the functional unit at one tonne of dry product solids
          in saleable powder at the packer inlet. Plant capacities are evidence of scale only.
      feeds:
        state: present
        evidence: Screening balance gives 10,416.67 kg of partly concentrated softwood black liquor at
          40% solids, 220 kg CO2, 175 kg H2SO4 equivalent and 2,538.46 kg water per functional unit.
      product_grade_state:
        state: present
        evidence: Grade and mill boundary gives dried softwood kraft lignin powder, taken at 96% solids,
          with screening ranges of 0.2 to 1.4% ash and 1.8 to 3.2% sulfur.
      route:
        state: present
        evidence: 'Route selection chooses LignoBoost: CO2 precipitation, filtration, acid reslurry to
          pH 2 to about 4, second filtration and wash, then ring drying.'
      boundary:
        state: present
        evidence: Grade and mill boundary runs from the liquor draw at the evaporators to nitrogen conveying
          to the packaging line, with filtrates returned. Packaging, pulping, evaporation, recovery boiler
          and kiln operation are outside.
      assumptions:
        state: present
        evidence: Screening balance marks the transfer of developer averages and unchanged dry carrier
          gas as ASSUMED, and takes neat chemicals, no drying loss and 65% cake solids. Return routing
          is also ASSUMED.
      comparison:
        state: present
        evidence: Integration and next deliverable compares the 240 kg/t liquor solids yield with about
          315 kg/t of lignin available in kraft-pulp-1, or about 76%.
      target:
        state: present
        evidence: Next deliverable names a paired mill balance with and without extraction, reporting
          changes in fuel, steam, power and make-up per functional unit.
    consistency:
      confirmed: true
      evidence: 'Product, feed, route and boundary agree. Recomputed: 4,166.67 kg liquor solids, 13,350.13
        kg in, 12,955.13 kg accounted out and a 395 kg residual equal to the two reagents, which the brief
        declares as unassigned. The 315 kg/t and 76% follow from kraft-pulp-1 D-003 to D-005 (27 kg lignin,
        1 kg retained, 2,045 kg wood, 1,689 kg solids), and D-007 gives the 15 and 80% solids endpoints.'
    sources:
      confirmed: false
      evidence: 'Confirmed: V start years, 25,000 and 50,000 t/y, 65% cake, powder above 95% solids, kiln
        exhaust drying and nitrogen conveying. H Charleston since 1942 at 20,000 t/y, LignoForce at 10,500
        t/y from 2016, pilot status of the liquid lignin route, pH range and 40% feed solids. T yields,
        CO2, acid, ash, sulfur and 2 m³/t. D, K and M in the local files. Unreachable: S, HTTP 403, which
        alone carries the May 2023 standstill and the September 2023 closure decision for Sunila. No figure
        mismatched.'
    open:
    - 'Source S (Stora Enso release, HTTP 403) could not be read. It carries the May 2023 standstill and
      the September 2023 closure decision for Sunila, the reference plant for the chosen route. Needed:
      a permitted source for both dates.'
    deferred:
    - Fate of the 395 kg of reagents, filtrate split, wash demand and dissolved salts await campaign measurements.
    - Drying heat, electricity, boiler and steam effects, and the sodium and sulfur balance belong to
      the integration model with kraft-pulp-1.
    - Buyer limits for ash, sulfur, sodium, molar mass and solubility are set when a grade is qualified.
---
# Lignin recovery

**#1066 · Recommend P2.** Model dry softwood kraft lignin for external sale at the
packaging line of a pulp mill. Sunila provides a historical example with a documented
dryer and product outlet. Chemical consumption and liquor returns still need a
matched set of measurements before process design.

## Route selection

| Route | Demonstration and status at the source date |
| --- | --- |
| Kraft liquor, Charleston, SC | Acidification since 1942, reported capacity 20,000 t/y. Operating at the time of the 2019 review [H, pp. 2310, 2334]. |
| Kraft liquor, LignoBoost | Plymouth started in 2013 at 25,000 t/y capacity. Sunila started in 2015 at 50,000 t/y capacity [V, plant sections]. Sunila operated commercially from 2015 to the May 2023 standstill. Stora Enso decided on permanent closure in September 2023 [S]. |
| Kraft liquor, LignoForce | Oxygen treatment before CO₂ precipitation. Commercial at Hinton from 2016, rated 10,500 t/y [H, pp. 2328, 2331]. |
| Kraft liquor, sequential liquid lignin recovery and purification | Pressurised separation of a lignin-rich liquid phase reached pilot scale in the review. Commercial throughput OPEN [H, pp. 2332–2334]. |
| Spent sulfite liquor | Commercial lignosulfonate. LignoTech South Africa reported 180,000 dry t/y capacity in 2018 and planned a cut to 130,000 dry t/y from 2021. Later status was not checked [D, lignosulfonate row and source 10]. |

Hubbe et al. counted Charleston, LignoBoost and LignoForce in industrial
production in 2019 [H, p. 2334]. Select LignoBoost because Sunila documents
both drying and final powder solids [V]. Current operation elsewhere is OPEN.
The soluble lignosulfonate in [vanillin](812-vanillin.md) and
[dispersants](955-dispersants.md) requires its own sulfite mill supply model.
It cannot be supplied directly by this washed kraft powder.

## Grade and mill boundary

Use **one tonne of dry product solids** in saleable powder at the packer inlet
(functional unit, ASSUMED). Include residual minerals in dry mass. Sunila dried
pine and spruce kraft lignin to above 95% solids, hence below 5% moisture by
difference [V, Sunila]. For screening, use the softwood demonstration ranges
of 0.2–1.4% ash on dry solids and 1.8–3.2% sulfur [T, slide 6].
Confirm sulfur reporting basis, buyer limits, sodium, molar mass and alkaline
solubility before qualifying a grade. Sunila contractual limits are OPEN.

Take partly concentrated black liquor from the kraft evaporation train.
Precipitate with CO₂, filter, resuspend the cake in acidified water, add
sulfuric acid to reach pH 2 to about 4, then filter and wash again [H, pp. 2330–2331]. Include internal
wash recycle. Send lean primary filtrate and net acidic wash liquor back to
mill evaporation at separate tie-ins (ASSUMED routing, mixing points OPEN).
Include cake storage, ring drying with lime kiln exhaust and nitrogen conveying
to the packaging line [V, Sunila]. Exclude packaging, kiln firing of product,
upgrading, pulping, evaporation, recovery boiler and kiln operation.
Meter imported chemicals, water, power, nitrogen and exhaust heat, and track
dryer exhaust, dust and process vents separately.

## Screening balance

All masses are kg per functional unit. Apply developer averages [T, slides 13,
21] to dry product (ASSUMED transfer to this grade). Use **40% feed solids** from the
LignoBoost diagram [H, Fig. 5, p. 2331]. LignoForce shows 30–40% [H, Fig. 6,
p. 2332]. Assume neat chemical equivalents, no solids
loss in drying and 96% powder solids. Use 65% cake solids [V, Sunila].
The extra evaporation estimate of 2 m³/t [T, slide 20] represents water
returned to the mill. Assume 1,000 kg/m³ and supply cake water in addition.
Actual wash demand, acid dilution and water partition are OPEN.

| Input | Calculation | kg |
| --- | --- | ---: |
| Wet black liquor | 1,000 / 0.240 / 0.40 | 10,416.67 |
| CO₂ | T, slide 13 | 220 |
| H₂SO₄ | T, slide 13, fresh plus spent equivalent | 175 |
| Net wash and reslurry water | 2 × 1,000 + (1,000 / 0.65 − 1,000) | 2,538.46 |
| **Total in** | Sum | **13,350.13** |

Feed splits into 4,166.67 kg solids (1,000 / 0.240) and 6,250 kg water
(by difference). Cake carries 538.46 kg water before drying.

| Outlet or difference | Calculation | kg |
| --- | --- | ---: |
| Powder including moisture | 1,000 / 0.96, including 41.67 water by difference | 1,041.67 |
| Water transferred to dryer gas | 1,000 / 0.65 − 1,000 / 0.96 | 496.79 |
| Lean and wash liquor before reagent contributions | 10,416.67 − 1,000 + 2,000 | 11,416.67 |
| **Accounted out** | Sum | **12,955.13** |
| **Unassigned mass** | 13,350.13 − 12,955.13 | **395** |

The residual equals the reagent inputs (220 + 175). If entirely retained
in liquor, combined return would be 11,416.67 + 395 = 11,811.67 kg.
This is a limiting calculation. Measure dissolved salts, carbon release,
entrainment and the filtrate split to close the balance. Carrier gases
cancel on an ASSUMED unchanged dry gas basis. Electricity, drying heat and
gas flows are **OPEN**.

## Integration and next deliverable

In `processes/kraft-pulp-1/DESIGN.md`, D-003 assigns 27% of dry wood to
a coniferyl alcohol lignin surrogate. D-004 retains some in pulp. D-001
sends extractives to combustion with liquor. Insert a draw and return
between the 15% and 80% solids endpoints of D-007 [K]. On the mill basis, 1 kg of the original 27 kg
lignin per 100 kg dry wood remains after oxygen delignification. With 2,045 kg
dry wood and 1,689 kg black liquor solids per air-dry tonne of pulp [K,
D-003 to D-005], the gross estimate before washing losses [K, D-006] is about 2,045 × 0.26 / 1.689 = 315 kg
of lignin on a wood basis per tonne of liquor solids. The screening yield
of 240 kg dry product/t liquor solids represents about 76% of that inventory
before correcting for product ash and other non-lignin solids.

At fixed pulp production, removing combustible solids reduces boiler heat
input. Recalculate liquor heating value (D-011), steam generation, evaporation
duty and net power export against the original mill. Reconcile sodium lost
with product and sulfur imported with fresh acid against spent acid diversion,
dust purge and make-up (D-006 and T, slides 14, 20). Check scaling and
boiler capacity before assigning any pulp production gain.

Follow the [system model](../system-model.md) [M]. Subdivide direct recovery
loads first. For shared pulp and lignin burdens without a physical driver,
use economic allocation if the higher price per kg exceeds five times the
lower, otherwise mass. Obtain comparable prices and quantify net energy
exports separately. Allocate exported steam by exergy and resolve power
allocation with the mill. Reserve displacement credits for substitution.

**Next deliverable** — a paired mill balance with and without extraction.
Request feed solids, residual alkali, temperature, draw fraction, filter
fluxes, wash analyses and utility measurements from the same campaign.
Report changes in boiler fuel, steam, electricity and chemical make-up per
functional unit alongside the powder assay.

## Source register and reuse

External publications below are treated as copyrighted. Only individual
facts and independent calculations are used. No reproduction rights assumed.

- V — Valmet, [commercial installations](https://www.valmet.com/insights/articles/up-and-running/new-technology/PEERS1stLignoBoostPlants/), Plymouth and Sunila paragraphs. Vendor facts only.
- S — Stora Enso, [closure decision](https://www.storaenso.com/fi-fi/newsroom/regulatory-and-investor-releases/2023/9/stora-enso-progresses-with-restructuring-actions-to-improve-long-term-competitiveness-and-profitability), release date and Sunila paragraph. Company facts only.
- H — Hubbe et al., [alkaline liquor recovery review](https://bioresources.cnr.ncsu.edu/wp-content/uploads/2019/02/BioRes_14_1_2300_Review_Hubbe_APKK_Lignin_Recovery_Spent_Alk_Pulping_Liq_Acidification_Membrane_Review_14733.pdf), process sections cited above. Journal facts only.
- T — P. Tomani, Innventia, [black liquor extraction](https://www.celso-foelkel.com.br/artigos/outros/03_Lignin%20extraction_Per%20Tomani_Innventia.pdf), slides cited above. Developer facts only.
- D, K, M — Repository dispersants brief, kraft design and system model cited above, library data and designs under CC BY 4.0. D cites Borregaard's capacity announcement, company facts only.
