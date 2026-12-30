# Amine oxides — aqueous lauramine oxide

**P3 discovery · unreviewed · qualification pending.**
[Issue #1278](https://github.com/ChemE-as-Code/process-library/issues/1278) ·
[Coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[Parent #306](https://github.com/ChemE-as-Code/process-library/issues/306)

## Product and evidence

Select bulk aqueous **lauramine oxide at 30 wt% active matter** for detergent
formulation. [Stepan's AMMONYX LO](https://www.stepan.com/products-markets/product/AMMONYXLO.html)
documents the commercial product and nominal active content. **OPEN** —
plant, capacity, actual alkyl distribution and deployment of the specific
recipe below. The supplier listing establishes a market grade only.

[Kirk-Othmer Encyclopedia of Chemical Technology, “Amine Oxides”](https://doi.org/10.1002/0471238961.0113091413010919.a01)
(Wiley, first published December 2000, a01 record) identifies peroxide
oxidation of tertiary amines in its abstract. [Ullmann's “Oxidation”](https://doi.org/10.1002/14356007.a18_261.pub2),
pub2, §2.2.13, is the family cross-reference identified in #1278.
Full chapter review remains **OPEN**. Neither supplies design values here.

This case represents long-chain dimethylamine oxides. Mixed cuts such as
[Kao FARMIN DM2465](https://www.kaochemicals-eu.com/our-products/farmin-dm2465-nn-dimethyl-dodecylamine-c12c16)
(C12/C16) require a homolog balance. Other variants flagged in #1278
fall outside this balance. Cocamidopropyl grades introduce amidoamine
preparation, N-methylmorpholine oxide serves a solvent market, and the
diethylhydroxylamine variant consumes triethylamine oxide by thermal
elimination, producing ethylene only in that variant.

## Purchased feeds to bulk dispatch

[US3215741A, description and claims](https://patents.google.com/patent/US3215741A/en)
supports direct aqueous oxidation, the choice of dimethyldodecylamine
and staged water addition to maintain mixing as viscosity rises.

1. Purchase N,N-dimethyldodecylamine (one C12 chain and two methyl groups,
   [formula and identity](https://www.fishersci.com/shop/products/n-n-dimethyldodecylamine-tci-america-2/D0002500ML)).
   Exclude fatty feed preparation and tertiary amine synthesis. **OPEN** —
   bulk supplier assay, water, other amines and upstream inventory.
2. Purchase aqueous peroxide and process water. **ASSUMED** 50 wt% peroxide,
   a strength discussed in the patent and matching the library's
   `hydrogen-peroxide-1` outlet. Keep peroxide manufacture upstream.
   Confirm stabilizer compatibility and water treatment inventory.
3. Meter peroxide into stirred amine with temperature control, add water
   during oxidation to preserve agitation, then hold for conversion.
   **OPEN** — peroxide excess, decomposition fraction, cooling duty,
   mixing power, cycle time and any chelant or nitrosamine inhibitor dose.
4. **ASSUMED** finishing consists of cooling, adjusting water against
   measured active matter, testing and transferring to bulk storage.
   Count residual amine and peroxide in released solution. **OPEN** —
   release limits and assays for both residuals and nitrosamines, and
   whether peroxide destruction or other polishing is required.

No saleable co-product is expected. Reaction water stays in the solution.
For peroxide decomposition (2 H₂O₂ → 2 H₂O + O₂), include additional water
and track oxygen to the vent. Review heat release and gas evolution before
sizing cooling or relief. **OPEN** — vent entrainment and treatment, tank
and line washings to wastewater treatment, off-spec rework versus disposal,
and associated flows and utilities. Direct dilution implies no routine
mother liquor separation.

## Ideal mass check

**ASSUMED** pure C12 homolog, complete selective reaction, stoichiometric
peroxide, no decomposition, additives or handling losses. From
[CIAAW abridged atomic weights](https://ciaaw.org/abridged-atomic-weights.htm),
the balanced reaction in g/mol of oxide is

**C₁₄H₃₁N + H₂O₂ → C₁₄H₃₁NO + H₂O**
213.409 + 34.014 = 229.408 + 18.015.

Divide each mass by 229.408 for the active basis, then multiply by 0.30
for the dispatch basis. Calculated quantities below are rounded.

| Stream | kg per kg active | kg per kg dispatched solution |
| --- | ---: | ---: |
| Purchased amine | 0.9303 | 0.2791 |
| Purchased peroxide solution | 0.2965 | 0.0890 |
| Pure peroxide included above | 0.1483 | 0.0445 |
| Added process water | 2.1065 | 0.6320 |
| Reaction water retained | 0.0785 | 0.0236 |
| Dispatched solution | 3.3333 | 1.0000 |

Added water equals dispatch mass less amine and peroxide solution.
Thus the nominal 0.70 kg water per kg solution includes peroxide carrier
water and reaction water. For a real batch, subtract retained impurities
and additives from the non-active allowance before setting final dilution.
