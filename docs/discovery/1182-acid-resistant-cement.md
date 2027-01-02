---
stage: design-brief/v1
issue: 1182
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: out-of-taxonomy
family_note: mineral products
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: absent
  target: absent
---
# Acid-resistant cement powder for sodium silicate mortar

[Issue #1182](https://github.com/ChemE-as-Code/process-library/issues/1182) · P3 · Coverage tracker #174 · Parent tracker #306

**Proposed brief, unreviewed.** No process ID is reserved. Maturity is not assessed.
Deployment of the selected formulation and line is unverified.

## Product and factory boundary

Select a bagged quartz and hardener powder for chemically setting sodium
silicate mortar used to bed acid-resistant brick. The powder is sold separately
from the liquid binder. This gives a weighable factory output before setting
begins. The conventional route in [1] identifies both powder ingredients and
the separately added liquid. ASTM C466 [2] defines the masonry application.
Conformance, service in any particular acid and the required filler fineness
remain **OPEN**.

The functional unit is **ASSUMED** to be **1,000 kg net dry powder** in
sealed bags at the factory gate. The following plant arrangement is
**ASSUMED** around the separate-grinding option in [1].

| Stage | Inside the factory | Outside the boundary |
| --- | --- | --- |
| Supply | Receive dry quartz flour, powdered sodium fluorosilicate and empty bags | Quarrying, aggregate drying and grinding, hardener manufacture, bag production and inbound transport |
| Production | Weigh, dry blend, extract dust, fill and seal bags. No mill, melting or chemical reaction | Manufacture of aqueous sodium silicate and its delivery directly to the installer |
| Dispatch and use | Release bagged powder. Send unusable dust, rejected blend and damaged bags to waste treatment | Waste treatment, outbound transport, site mixing with liquid binder, laying and curing |

Dust extraction is inside the boundary because sodium fluorosilicate is toxic
and handling quartz flour can release respirable crystalline silica.

## Routes considered

The chapter scope recorded in #1182 [3] distinguishes products by binder
and delivery form. Sulfur cement would introduce melting and cooling.
Resin mortars require a different binder and curing system. Neither answers
the question of how to supply a powder for water glass. Co-grinding [1]
would bring size reduction into the plant and require mill data. The patent's
own water-activated formulation also incorporates a binder in the powder,
so its proportions cannot be transferred to the conventional route.

## Screening balance per functional unit

Use **ASSUMED** 5 mass % sodium fluorosilicate (Na₂SiF₆) to illustrate
hardener dosing. The commercial proportion is **OPEN**. Assume full dry
solids recovery for screening (**ASSUMED**).

| Flow | Amount and basis (*calculated*) |
| --- | --- |
| Purchased hardener | 1,000 × 0.05 = 50 kg |
| Purchased quartz flour | 1,000 − 50 = 950 kg |
| Saleable powder | 950 + 50 = 1,000 kg |
| Net solids waste | 1,000 − 1,000 = 0 kg under the recovery assumption |

There is no saleable co-product. Actual dust losses, rejects and packaging
mass are **OPEN**. Bags are excluded from net mass. Binder consumption
per tonne of powder and cured yield are also **OPEN**.

Use **ASSUMED** 3 kWh/t for conveying, mixing and bagging, borrowing the
dry handling estimate in [4]. Electricity is *calculated* as 1 t × 3 kWh/t
= **3 kWh**. Direct process heat is **ASSUMED** zero because the powders
arrive dry and blend at ambient temperature. Extraction fan demand and
metered line electricity are **OPEN**.

## Library crosswalk

- `coverage.yaml` has no dedicated acid-resistant cement powder, sodium
  silicate or sodium fluorosilicate route. `quartz-sand-1` supplies dried
  sand for silicon carbide. It could supply the flour mill after quality
  checks. Grinding and grading still need a supplier.
- [#1003 Fluorine compounds](1003-fluorine-compounds.md) proposes making
  sodium fluorosilicate (Na₂SiF₆) from by-product fluorosilicic acid from
  `hydrogen-fluoride-1` and `phosphoric-acid-1`. This unreviewed route could
  supply the purchased hardener. Whether the product meets the grade and
  fineness requirements for this mortar remains **OPEN**.
- `soda-ash-1` could supply carbonate for the fusion route in
  [#1158 Sodium silicate](1158-sodium-silicate.md). That brief describes
  a potential upstream source of the installer's liquid binder.
- `cement-clinker-1` produces clinker for hydraulic cement. `cement-1`
  covers Portland cement finish grinding and `lime-1` produces quicklime.
  None supplies the selected blend.
- [#961 Dry mortars](961-dry-mortars.md) shares dry handling and packing
  but makes cement tile adhesive. [#1154 Refractory bricks](1154-refractory-bricks.md)
  covers fired fireclay shapes and establishes no compatibility with this mortar.
  [#1609 Cemented carbides](1609-cemented-carbides.md) covers sintered
  hard metals and shares only the terminology.

Keep P3 pending a verified powder specification, production scale and
metered utilities. The binder route offers more process detail for modelling.

## Source register

1. [SU119116A1, Method for producing acid resistant cement](https://patents.google.com/patent/SU119116A1/en),
   Description, opening paragraph (prior practice), and claim (alternative formulation).
2. [ASTM C466-03(2008)](https://store.astm.org/c0466-03r08.html),
   public abstract and Scope §1.1, application and setting chemistry.
3. [#1182, Ullmann cross-reference](https://github.com/ChemE-as-Code/process-library/issues/1182),
   scope and routes notes for [Cements, Chemically Resistant](https://doi.org/10.1002/14356007.a05_539.pub2),
   pub2, §2, pp. 2–5. Classification from the issue only. No chapter design values used.
4. [#961 Dry mortars, Electricity, packaging and other flows](961-dry-mortars.md#electricity-packaging-and-other-flows),
   handling assumption excluding sand drying.
