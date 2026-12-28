# Lactitol monohydrate from lactose

[Issue #706](https://github.com/ChemE-as-Code/process-library/issues/706) · P3 recommendation · trackers [#174](https://github.com/ChemE-as-Code/process-library/issues/174) and [#306](https://github.com/ChemE-as-Code/process-library/issues/306).

Discovery brief only, **unreviewed**, maturity not assessed, no ID reserved.

## Route and variants

Dissolve crystalline lactose in water and hydrogenate over Raney nickel [1].
The patent describes industrial hydrogenation at 30–40 wt% lactose,
70–130 °C and a pressure of 30–74 [1, col. 1, lines 28–32]. The
[printed patent](https://patentimages.storage.googleapis.com/98/65/7d/69cefac34412ef/US5516763.pdf#page=3)
reads “arm.” **OPEN** — Verify the pressure unit before sizing the reactor.

Select a stirred batch reactor with slurry filtration (**ASSUMED**). Deionise
the filtrate, evaporate to concentrate, seed with lactitol monohydrate and
cool. Centrifuge, wash and dry the crystals while retaining the water of
crystallisation [1]. Anhydrous lactitol and the dihydrate are separate
product variants [1] requiring different water balances.

Example 1 reports a starting liquor purity of 98.3% lactitol on dry
matter [1, col. 5, Test 1] and a total lactitol monohydrate yield of
97.6% over four crystallisation steps [1, col. 6, before Table III].

## Library overlap

Share the purchased α-lactose monohydrate feed definition with
[#1602 lactulose](1602-lactulose.md). The upstream interfaces are
[#1059 lactose recovery](https://github.com/ChemE-as-Code/process-library/issues/1059)
and [#750 whey fractionation](https://github.com/ChemE-as-Code/process-library/issues/750).

There is no lactitol entry in `coverage.yaml`. Compare hydrogenation and
crystal recovery boundaries with [#702 sorbitol](702-sorbitol.md),
[#703 mannitol](703-mannitol.md) and [#707 xylitol](707-xylitol.md).
The glucose background `glucose-corn-wet-milling` in
`lci/open/chemicals-feeds-c1.yaml` describes a different feedstock.
`lci/open/coverage/candidates.yaml` lists `whey-protein` as a candidate.
No lactose or whey supply dataset was found in `lci/open/`.

## Basis and battery limits

- **ASSUMED** purchased food-grade crystalline α-lactose monohydrate at the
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
masses of 360 kg/kmol for α-lactose monohydrate, 2 kg/kmol for hydrogen
and 362 kg/kmol for lactitol monohydrate. The feed supplies one mole of
water per mole of lactose, balancing the water retained in the product.

The table scales each formula mass by 1,000/362 kmol. It counts only
material incorporated in the product at **ASSUMED** complete selective
conversion. Circulating solvent and unincorporated material are excluded.

| Material | In (kg) | Out (kg) |
| --- | ---: | ---: |
| α-Lactose monohydrate | 994.5 | 0.0 |
| Hydrogen | 5.5 | 0.0 |
| Lactitol monohydrate | 0.0 | 1,000.0 |
| Total | 1,000.0 | 1,000.0 |

Closure residual (in − out) = 0.0 kg. Gross purchases depend on losses
and recycle. Dissolution and wash water demand must be estimated separately.

## OPEN items

- **OPEN** — Source the lactose supplier's whey coproduct allocation and
  verify feed moisture, purity and product hydrate specification.
- **OPEN** — Measure conversion, hydrogen purge and selectivity. Quantify
  residual lactose, sorbitol, galactitol and dissolved lactitol in mother
  liquor. Establish plant-scale crystal recovery across successive crops,
  the mother-liquor recycle fraction and the disposition of any purge.
- **OPEN** — Establish catalyst life, nickel removal, resin regeneration,
  wash and solvent flows, effluent composition and treatment, and utility
  duties for reaction, evaporation, cooling and drying.

## Source register

1. [US 5,516,763 A, crystalline lactitol monohydrate](https://patents.google.com/patent/US5516763A/en).
   Description, opening paragraphs on industrial preparation and crystal
   forms, for aqueous lactose reduction over Raney nickel and hydrate
   identity. Example 1, opening paragraph and Test 1, for liquor
   purification and the seeded cooling, separation and drying sequence.
