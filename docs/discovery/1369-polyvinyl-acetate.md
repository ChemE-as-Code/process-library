# Polyvinyl acetate (PVAc)

[Issue #1369](https://github.com/ChemE-as-Code/process-library/issues/1369) ·
[Coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[Parent #306](https://github.com/ChemE-as-Code/process-library/issues/306) ·
**P3 · unreviewed · maturity not assessed · no process ID reserved**

## Product and route choice

Select **1,000 kg of aqueous PVAc homopolymer dispersion at the plant gate**.
This gives a defined handoff to adhesive formulation and a recipe that can be
checked against the library's existing emulsion estimate. The calculated grade
contains **48.76 wt% total solids**, including **44.40 wt% PVAc**. Particle size,
viscosity and storage stability of the modified recipe are OPEN.

| Route | Product and boundary | Demonstrated scale and evidence |
| --- | --- | --- |
| Emulsion, semi-batch feed ASSUMED | Stabilise in water, polymerise, remove residual monomer, cool and transfer to bulk storage | [GB2089355A, Example 1](https://patents.google.com/patent/GB2089355A/en) reports a plasticised emulsion in mass parts. Batch mass, feed mode and commercial deployment of the selected grade are OPEN. |
| Bulk polymerisation, variant | Polymerise neat monomer, devolatilise and cool to solid resin (ASSUMED finishing sequence) | OPEN for scale and primary operating source. [Issue #1369](https://github.com/ChemE-as-Code/process-library/issues/1369) identifies the route. |

Solid resin needs its own heat removal and melt handling basis. Normalising
dispersion to dry polymer below adds no drying operation.

## Library interfaces

- [Vinyl acetate monomer](https://github.com/ChemE-as-Code/process-library/tree/main/processes/vinyl-acetate-1)
  enters from `product:VAMP`. Monomer manufacture is upstream.
- [Polyvinyl alcohol](https://github.com/ChemE-as-Code/process-library/tree/main/processes/polyvinyl-alcohol-1)
  makes its own PVAc intermediate by solution polymerisation in methanol and
  converts it by methanolysis. Keep that solution inside the derivative plant.
  Here purchased polyvinyl alcohol (PVOH) stabilises the dispersion. Suitability
  of the library PVOH grade is OPEN.
- [Wood adhesive #1172](1172-adhesives.md) currently integrates polymerisation.
  In a purchase case, replace that stage with delivered dispersion and rebalance
  blending water and additives against its solids. Stop here before formulation
  and bond testing. [EVA #1120](1120-ethylene-vinyl-acetate.md) consumes monomer
  with ethylene to make copolymer pellets. It takes no homopolymer dispersion.

The open entries in `lci/mappings.yaml` link `vinyl-acetate-atlas` to VAMP
and `polyvinyl-alcohol` to `polyvinyl-alcohol-from-vinyl-acetate`.
In `lci/open/chemicals-organics-b3.yaml`, activity
`polyvinyl-acetate-emulsion-vam` calls the grade 50 wt% solids but budgets
0.50 kg polymer plus 0.02 kg colloid per kg (calculated 52 wt% combined
if both are retained dry). Reconcile this before substitution.
No direct dispersion mapping or process manifest consumer was found, consistent
with `lci/open/coverage/candidates.yaml` under `polyvinyl-acetate-emulsion`.

## Screening recipe and closure

Use the monomer, colloid, surfactant and initiator ratios of Example 1 above
at an ASSUMED scale of 10 kg per mass part. Omit its plasticiser, add sodium
acetate buffer and adjust total water (ASSUMED changes). Count feeds on an
active basis with all carrier water in the water row. ASSUME complete retention
of nonvolatile additives including initiator-derived material, no net water
loss and no coagulum. Treat PVAc as a single component.

| Stream (kg) | Per 1,000 kg dispersion | Per 1,000 kg dry PVAc |
| --- | ---: | ---: |
| Vinyl acetate (44.5 × 10) | 445.00 | 1,002.25 |
| Water including solutions (by difference) | 512.00 | 1,153.15 |
| PVOH (3.8 × 10) | 38.00 | 85.59 |
| Nonionic surfactant (0.36 × 10) | 3.60 | 8.11 |
| Potassium persulfate (0.1 × 10) | 1.00 | 2.25 |
| Sodium acetate (ASSUMED) | 1.00 | 2.25 |
| **Total charge** | **1,000.60** | **2,253.60** |
| Dispersion out | 1,000.00 | 2,252.25 |
| Monomer loss to off-gas treatment | 0.60 | 1.35 |
| **Total out** | **1,000.60** | **2,253.60** |

ASSUME 1.00 kg unconverted monomer and 0.40 kg remaining in the wet product.
Thus 445 − 1 = 444 kg PVAc (444/445 ≈ 99.78% conversion) and
1 − 0.40 = 0.60 kg leaves in stripping, with no recycle credit.
Solids are 444 + 38 + 3.6 + 1 + 1 = 487.6 kg.
Water is 1,000 − 487.6 − 0.4 = 512 kg.
Multiply wet-basis flows by 1,000/444 for the dry column, including
0.90 kg residual monomer within the dispersion on that basis.

## Batch data and source limits

ASSUME aqueous colloid preparation followed by metered monomer and initiator
addition under jacket cooling, a conversion hold and stripping. Actual batch
size, dosing time, total cycle time and cooling limit are **OPEN**.
Polymerisation heat is **OPEN** pending a verified specific heat release
per kg reacted. Multiply that magnitude by 444 kg for the wet basis.
Peak duty also needs the conversion history and reflux load.

Read the public patent description and Example 1 for ingredient ratios only.
Checked both linked process manifests, both discovery briefs and the named
LCI records for interfaces. The issue's encyclopedia references are leads only.
Neither chapter was consulted and no licensed database values were used.
