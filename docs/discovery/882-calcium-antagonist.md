# Calcium antagonists — bulk nifedipine

For issue #882 (coverage #174), select **crystalline nifedipine drug substance**.
A single patent batch connects commodity reagent charges and an aromatic
aldehyde to kilogram-scale isolation, yield and an assay on the same lot.
That makes nifedipine a useful first case without assuming that the class
shares a manufacturing route. The grade benchmark is the applicant's
USP XXI compliance claim (A, final 250 L example). Current release
specifications and sale of material from this route remain OPEN.

## Route evidence

B (description, opening discussion of medicinal use) reports substantial
worldwide use of the API. Neither patent identifies a commercial plant
operating its example or provides annual output. Deployment remains unverified.

| Hantzsch variant | Demonstration in the cited example | Selection consequence |
| --- | --- | --- |
| Direct condensation with aqueous ammonia (A, 250 L example) | 44.4 kg isolated, 77.5% yield, 98.24% nifedipine by HPLC | Reference. Largest documented batch here, with assay and charges starting before ring formation. |
| Preformed benzylidene ester plus aminocrotonate (B, Working Example) | 1.185 kg methyl 2-(2-nitrobenzylidene)acetoacetate and 0.600 kg methyl 3-aminocrotonate in 1.9 L methanol, 85 °C for 10 h, filter at 40 °C, wash with methanol and water, vacuum dry. 1.400 kg isolated, 85% yield, numeric purity OPEN. | Higher final-step yield excludes preparation of both intermediates. Overall yield from aldehyde is OPEN. |

### Fit with existing entries

Comparison uses the title and scope of each local `processes/<id>/process.yaml`.

| Entry | Existing chemistry or operation | Relevance to choosing nifedipine |
| --- | --- | --- |
| `ibuprofen-1` | HF acylation, hydrogenation and Pd carbonylation | Adds a single ring-forming reaction with direct isolation to the API examples. |
| `paracetamol-1` | Semi-batch acetylation in aqueous acetic acid | The selected batch instead charges all reactants before closed-vessel heating. |
| `acetylsalicylic-acid-1` | Acetylation and filter-dryers | Useful isolation analogue, though dryer performance for nifedipine remains unknown. |
| `thiamine-1` | Continuous Grewe diamine route to a vitamin salt | Nifedipine crystallizes directly without a separate salt formation step. |
| `niacin-1` | Ammoxidation and hydrolysis to two vitamin products | One isolated API gives a single denominator for solvent use. |

## Dedicated batch boundary

A later entry would follow proposed [ADR 0035](../adr/0035-batch-processes-on-a-dedicated-train.md)
with one dedicated train including cleaning. Purchased feed manufacture,
external waste treatment, formulation, tabletting and packaging are outside.
The proposed outlet is dried bulk crystals pending quality release.

```text
2-nitrobenzaldehyde + methyl acetoacetate + aqueous ammonia + methanol
                             |
                             v
                 closed stirred reaction
                             |
                      cool and crystallize
                             |
methanol wash ------> filter and wash ----> mother liquor and washings
                             |
                       dry (ASSUMED) ----> solvent vapour / condensate
                             |
                       bulk nifedipine

train cleaning --------------------------> spent cleaning liquids
```

| Step | Batch record and gaps | Location |
| --- | --- | --- |
| 1. Charge | Enamelled 250 L autoclave. Aldehyde 25 kg, ester 53 kg, aqueous ammonia (25%) 16 kg and methanol 80 L. Reported kmol of aldehyde, ester and ammonia are 0.165, 0.456 and 0.235, giving 1 : 2.76 : 1.42. Charge temperature OPEN. | A, 250 L example, charge |
| 2. Condense | Stir closed for 5 h at 101–103 °C. Read the compressed pressure text as 2.0–2.2 bar (ASSUMED from Example 1). Pressure datum and conversion OPEN. | A, 250 L example and Example 1, heating |
| 3. Isolate | Cool to 0–5 °C, filter and wash with methanol. The reported yield and assay above apply to this isolation. Wash quantity and separate crystallization recovery OPEN. | A, 250 L example, work-up and analysis |
| 4. Finish | ASSUMED drying before bulk transfer. Temperature, moisture endpoint and losses OPEN. B documents vacuum drying only for its own route. | A, end of 250 L example, and B, Working Example |

## Gross material balance

Basis of **1 kg isolated product** from A's 44.4 kg lot, ASSUMED dry
with no further loss for screening. The HPLC result is not used as a
mass fraction. Divide batch charges by 44.4 and assume methanol density
of 0.79 kg/L (ASSUMED). Let W be the unknown wash methanol in kg/kg product.

| Stream | kg/kg isolated product |
| --- | ---: |
| 2-Nitrobenzaldehyde in | 0.563 |
| Methyl acetoacetate in | 1.194 |
| Aqueous ammonia in, including carrier water | 0.360 |
| Reaction methanol in (1.802 L/kg) | 1.423 |
| Wash methanol in | W |
| Isolated nifedipine out | 1.000 |
| Unallocated mass out by difference | 2.541 + W |

Using unrounded charges, gross process mass intensity is
(25 + 53 + 16 + 80 × 0.79) / 44.4 + W = **3.541 + W kg/kg**.
Organic solvent intensity alone is **1.423 + W kg/kg** before recovery.
Both exclude cleaning and give no recycle credit. The residual includes
solvent, feed water, reaction water, remaining reagents and product losses.
Its split among liquids, vapours and retained material is OPEN. Closure by
difference gives no independent measurement of waste or emissions.

## Questions before design

- Which producer can confirm routine scale, pressure basis, batch cycle and cleaning demand?
- What wash volume, cake hold-up, dryer losses and solvent recovery follow filtration?
- What current assay, related-substance, residual solvent and solid-form limits must the bulk material meet? Can the direct isolation meet them reproducibly?

## Source register

| Key | Open patent publication and locator | Licence and use |
| --- | --- | --- |
| A | [GB2243608A](https://patents.google.com/patent/GB2243608A/en), Example 1 and final autoclave example after Example 4 | Public patent disclosure. No open copyright licence assumed. Numerical facts and independent summary only. |
| B | [US6294673B1](https://patents.google.com/patent/US6294673B1/en), description and Working Example | Public patent disclosure. No open copyright licence assumed. Numerical facts and independent summary only. |

Original diagram, comparisons and calculations under the library's CC BY 4.0 licence.
