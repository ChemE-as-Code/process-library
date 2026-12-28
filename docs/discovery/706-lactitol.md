# Lactitol monohydrate from lactose

[Issue #706](https://github.com/ChemE-as-Code/process-library/issues/706) · P3 recommendation · trackers [#174](https://github.com/ChemE-as-Code/process-library/issues/174) and [#306](https://github.com/ChemE-as-Code/process-library/issues/306).

Discovery brief only, **unreviewed**, maturity not assessed, no ID reserved.

## Route and variants

Dissolve crystalline lactose in water and hydrogenate over Raney nickel [1].
Select a stirred batch reactor with slurry filtration (**ASSUMED**). Deionise
the filtrate, evaporate to concentrate, seed with lactitol monohydrate and
cool. Centrifuge, wash and dry the crystals while retaining the water of
crystallisation [1]. Anhydrous lactitol and the dihydrate are separate
product variants [1] requiring different water balances.

## Library overlap

There is no lactitol entry in `coverage.yaml`. Compare hydrogenation and
crystal recovery boundaries with [#702 sorbitol](702-sorbitol.md),
[#703 mannitol](703-mannitol.md) and [#707 xylitol](707-xylitol.md).
The glucose background `glucose-corn-wet-milling` in
`lci/open/chemicals-feeds-c1.yaml` describes a different feedstock.
`lci/open/coverage/candidates.yaml` lists `whey-protein` as a candidate.
No lactose or whey supply dataset was found in `lci/open/`.

## Basis and battery limits

- **ASSUMED** purchased food-grade crystalline anhydrous lactose at the
  gate. Whey processing, permeate concentration, lactose isolation and
  drying are upstream, outside the model. A permeate feed would bring
  water, minerals and additional purification inside the boundary.
- Include dissolution through drying, with purchased hydrogen and water.
  The gate product is **ASSUMED** 1,000 kg pure lactitol monohydrate
  without surface moisture. Packaging is excluded.

## Screening balance

Reduction [1] follows C₁₂H₂₂O₁₁ + H₂ → C₁₂H₂₄O₁₁.
Crystallisation incorporates one H₂O per lactitol molecule [1].
**ASSUMED** nominal atomic masses C = 12, H = 1 and O = 16 give formula
masses of 342 for lactose, 2 for hydrogen, 344 for lactitol, 18 for water
and 362 kg/kmol for the monohydrate.

The table scales each formula mass by 1,000/362 kmol. It counts only
material incorporated in the product at **ASSUMED** complete selective
conversion. Circulating solvent and unincorporated material are excluded.

| Material | In (kg) | Out (kg) |
| --- | ---: | ---: |
| Anhydrous lactose | 944.8 | 0.0 |
| Hydrogen | 5.5 | 0.0 |
| Water retained in crystals | 49.7 | 0.0 |
| Lactitol monohydrate | 0.0 | 1,000.0 |
| Total | 1,000.0 | 1,000.0 |

Closure residual (in − out) = 0.0 kg. Gross purchases depend on losses
and recycle. The water row gives no estimate of dissolution or wash demand.

## OPEN items

- **OPEN** — Source the lactose supplier's whey coproduct allocation and
  verify feed moisture, purity and product hydrate specification.
- **OPEN** — Measure conversion, hydrogen purge and selectivity. Quantify
  residual lactose, sorbitol, galactitol and dissolved lactitol in mother
  liquor before choosing further crystallisation, recycle or purge.
  Crystal recovery and purge disposition remain unresolved.
- **OPEN** — Establish catalyst life, nickel removal, resin regeneration,
  wash and solvent flows, effluent composition and treatment, and utility
  duties for reaction, evaporation, cooling and drying.

## Source register

1. [US 5,516,763 A, crystalline lactitol monohydrate](https://patents.google.com/patent/US5516763A/en).
   Description, opening paragraphs on industrial preparation and crystal
   forms, for aqueous lactose reduction over Raney nickel and hydrate
   identity. Example 1, opening paragraph and Test 1, for liquor
   purification and the seeded cooling, separation and drying sequence.
