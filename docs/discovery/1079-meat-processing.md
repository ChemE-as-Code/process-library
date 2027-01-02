---
stage: design-brief/v1
issue: 1079
author: codex
gate: unaccepted
reviewed: false
process_id_reserved: null
process_id: null
family: out-of-taxonomy
family_note: food processing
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
    document: 1079-meat-processing.md
    issue: 1079
    author: codex
  sha256: 45f5efc2cfd64e151f94c519fb8d12965fb198d1fe0fb274080dea64142bdfe0
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: The introduction assumes one batch yielding 1 t of chilled ham before slicing as basis
          and functional unit. Batch frequency and annual capacity are open.
      feeds:
        state: present
        evidence: Boundary and route takes chilled, boneless, skinless, pretrimmed pork thighs. S2 batch
          balance gives 1242.24 kg raw pork and 160.29 kg retained brine with an itemised recipe, including
          9.67 kg olive powder.
      product_grade_state:
        state: present
        evidence: 'Cooked whole-muscle ham, chilled to 4 °C and packed as 70 g slices under 80% N2 and
          20% CO2. What a tonne contains gives the S2 assay: 64.42% moisture, 25.14% protein, 10.45% fat,
          1.82% NaCl.'
      route:
        state: present
        evidence: Boundary and route gives injection, 70 min intermittent tumbling, overnight hold, moulding,
          steam cooking from 40 to 73 °C to a 69 °C core, blast chilling, slicing and gas-flushed sealing.
      boundary:
        state: present
        evidence: Boundary and route starts at trimmed chilled thighs and ends at chilled dispatch. Farming,
          slaughter, deboning, skinning, primary trimming, by-product recovery and distribution are outside.
      assumptions:
        state: present
        evidence: S2 batch balance marks as ASSUMED the raw-meat basis of ingredient percentages, full
          retention of additions through moulding and dry ingredients. The plus sign in the yield formula
          is a stated interpretation.
      comparison:
        state: present
        evidence: S2 batch balance sets the trial's 80.5% yield against about 98% cited for high-quality
          commercial ham. EU screening compares a calculated 31.00 mg nitrite ion/kg with a limit of 80
          mg/kg.
      target:
        state: present
        evidence: Open points and next step asks for a named line's production record, then a reconciled
          composition and quantified losses on that same lot before a process entry is proposed.
    consistency:
      confirmed: true
      evidence: Recomputed 1242.24 kg pork, 1402.52 kg moulded, 402.52 kg loss, 12.9% injection, 9.67
        kg powder, 127.3 kg brine water, 0.434 kg salt difference, 31.00 mg/kg nitrite ion and 14,286
        packs. All agree. The 18.3 kg composition excess is disclosed. The basis lies upstream of slicing
        while dispatch is sliced packs; the brief links them by pack count and leaves trim open.
    sources:
      confirmed: false
      evidence: No scope-defining source could be read. A is excluded by robots rules at the DOI and at
        the supplement page, so the route, assays, 80.5% yield, 28.7% loss, recipe and microbiology are
        unconfirmed. B, C, D and the EUR-Lex notice returned HTTP 202 with no text. Only the CC BY 4.0
        licence page and the FAO manual's rights statement on PDF page 3 were confirmed. Arithmetic on
        A's figures is internally consistent, which is not confirmation.
    open:
    - 'Source A (article and supplementary Tables S1-S2) was not readable because robots rules exclude
      both pages. It carries the whole recipe, route conditions, slice composition, yield, cooking loss
      and day-30 counts. Needed: a person reads it, or supplies an openly retrievable copy, and confirms
      each figure.'
    - 'Source B (EU 2023/2108) returned HTTP 202 with no text. It carries the 80 mg/kg added and 45 mg/kg
      residual nitrite ion limits and the 9 October 2025 date. Needed: the legal text read and the category
      08.3.2 values confirmed.'
    - 'Sources C and D (EC 852/2004, EC 2073/2005 and amendment EU 2024/2895) returned HTTP 202 with no
      text. They carry the heat-treatment, hygiene and Listeria criteria. Needed: the cited articles and
      annex items read and confirmed.'
    - 'The balance and product composition rest on reduced-nitrite S2, yet EU screening and controls says
      to validate the storage period before selecting S2, which the brief reports at the spoilage level
      on day 30. Needed: a decision to adopt S2 as reference recipe with a stated storage limit, or another
      recipe.'
    deferred:
    - Validated lethality, cooling and shelf-life studies for the actual mould, load and pack belong to
      food-safety review.
    - Heating, refrigeration, cleaning water, effluent load, bag and tray masses and slicing rejects follow
      from plant records.
---
# Meat processing from chilled pork to sliced cooked ham

[Issue #1079](https://github.com/ChemE-as-Code/process-library/issues/1079) ·
[Coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174) · P3 ·
**Unreviewed. Calculation maturity is not assessed.**

Keep this candidate in discovery. The S2 trial in [A](#sources) connects a reduced
nitrite formulation to measured slice composition and a defined pack. Whole-muscle
ham also gives a clear receiving point and exposes the handling between cooking
and sealing. Commercial deployment, plant identity and throughput are OPEN.
The trial used three independent replicates per formulation (A §2.2).
Use one batch yielding **1 t chilled ham before slicing** as the ASSUMED capacity basis
and functional unit. Batch frequency and annual capacity are OPEN.

## Boundary and route

Start with chilled, boneless, skinless pork thighs, pretrimmed to specification.
Farming, slaughter, deboning, skinning, primary trimming and all by-product
recovery are outside. End at chilled dispatch, before distribution.

The following conditions come from A §2.2 and Table 1.

1. Inject brine, vacuum bag and tumble for 70 min with alternating 5 min
   motion and rest intervals. Hold overnight under refrigeration. Receiving
   and overnight temperatures are OPEN.
2. Unbag, press into aluminium moulds and weigh. Ramp the full-humidity steam
   oven from 40 to 73 °C in stages, finishing at 69 °C core. Elapsed time
   depends on core heating. Hold time and load-specific profiles are OPEN.
3. Blast chill to 4 °C core, hold one day at 4 °C and reweigh. Chill duration
   is OPEN. Slice and seal 70 g portions in trays under 80% nitrogen and
   20% carbon dioxide. Store at 4 °C. Shelf life is OPEN.

## What a tonne contains

Calculated from A Table 2, S2 at packing, multiplying each percentage by
10 kg per percentage point, a representative tonne contains 644.2 kg moisture (64.42%),
251.4 kg protein (25.14%), 104.5 kg fat (10.45%) and 18.2 kg NaCl (1.82%).
These assays sum to 1018.3 kg. The **18.3 kg excess** prevents treating the
means as a closed composition. Retain the individual water and salt results
for screening and request paired analyses.

### S2 batch balance

A supplementary Table S1 reports **80.5% technical yield** on raw meat and
**28.7% cooking weight loss** on moulded mass. In the text below
Table S1, the authors explain that these losses and yields are atypical
for commercial cooked ham and cite about 98% yield for a high-quality
product. This balance represents the S2 trial only.

The printed yield formula
starts with `100-%injection`, apparently a misprint for `100+%injection`.
The minus sign would give at most 71.3% yield for nonnegative injection.
Using the plus sign gives raw-meat yield = (1 + injection fraction) × 0.713.
Thus **calculated injection** is 0.805 / 0.713 − 1 ≈ **12.9% of raw meat**,
interpreted as net pickup through moulding. Yield on brined mass is 71.3%.

| Stream | Calculation | kg per chilled tonne |
| --- | --- | ---: |
| Raw pork | 1000 / 0.805 | 1242.24 |
| Retained brine | Moulded mass − raw pork | 160.29 |
| Moulded mass | 1000 / 0.713 | 1402.52 |
| Cook/chill loss | 28.7% of moulded mass | 402.52 |
| Chilled ham before slicing | Moulded mass − cook/chill loss | 1000.00 |

Calculations use unrounded masses. Bag drainage, slicing trim and rejects
remain OPEN. Add drainage to retained brine for gross brine demand and
deduct trim and rejects from chilled ham for saleable output. At 70 g per
tray the theoretical maximum averages about 14,286 packs/t before losses.
No casing is used. Bag waste, tray and lid mass, gas fill and packaging
rejects are OPEN separately.

A §2.2 leaves the basal percentages ambiguous. For screening, **ASSUMED**
raw-meat basis for those percentages, full retention of additions through
moulding and dry ingredients other than water. A Table 2 specifies 200 mg
of **phenols** per kg of meat, or 0.2484 kg per chilled tonne. A §3.2
reports 25.7 mg phenols per g of dried product for the extract used in
the ham. The **calculated olive powder mass** including carrier is
P = 0.2484 / 0.0257 ≈ **9.67 kg per chilled tonne** (7.78 g/kg meat).

At the 1:1 extract-to-maltodextrin ratio (A §2.1), the powder supplies
3.89 g maltodextrin/kg meat. This matches the control’s 0.39% maltodextrin
(A §2.2), confirming the 200 mg/kg phenol dose and supporting the raw-meat
basis for the percentages.

| Retained brine component | Basis | Calculated kg |
| --- | --- | ---: |
| NaCl | 1.5% | 18.6335 |
| Glucose | 0.2% | 2.4845 |
| Ascorbic acid | 0.02% | 0.2484 |
| Flavours | 0.15% | 1.8634 |
| Olive powder (P) | 0.2484 / 0.0257 (A §3.2) | 9.67 |
| Sodium nitrite equivalent | 35 mg/kg as nitrite ion × 69/46 (rounded molar mass ratio) | 0.06522 |
| Brine water | 160.2885 − 23.2950 − P | 127.3 |

Assuming representative slice assays and no net steam uptake, calculated
water loss through cooking and chilling is approximately
1242.24w + 127.3 − 644.2 = 1242.24w − 516.9 kg, where w is raw pork water fraction (OPEN).
Added salt less chilled
product salt is 18.6335 − 18.2 ≈ 0.434 kg. Include native chloride as NaCl
equivalent and any carrier salt before comparing with measured losses.

## EU screening and controls

For ordinary non-sterilised heat-treated meat, B category 08.3.2 sets
80 mg added nitrite ion/kg from 9 October 2025. The scenario charges
35 × 1242.236 ≈ 43,478 mg ion. Calculated on the manufacturing mix this is
43,478 / 1402.52 ≈ 31.00 mg/kg, below the limit even using the
smaller chilled denominator (43.48 mg/kg). Confirm the supplier assay,
dose expression and actual batch weights. The separate all-source residual
ceiling of 45 mg ion/kg throughout shelf life requires measurements (OPEN).

Under C, validate lethality at the coldest point for the actual mould
and load, record time and core temperature, and verify rapid cooling
through the entire load. Separate raw handling from slicing, sanitise
food-contact surfaces and sample the post-cook environment and equipment
for *Listeria monocytogenes*. Assess growth during storage and substantiate
the applicable shelf-life criterion under D. The trial establishes neither
a validated safety schedule nor compliance.

A supplementary Table S2 reports sampling on days 0, 15 and 30. On day 30,
S2 lactic acid bacteria reached 7.03 ± 0.03 log CFU/g, which the authors
identify as the critical spoilage level. Validate the intended storage
period before selecting reduced-nitrite S2. Shelf life remains OPEN.

## Utilities and interfaces

Per chilled tonne, metered heating, refrigeration, electricity, service water,
wastewater volume and organic load (COD) are all OPEN. Ingredient water
is separate. Thermal duties are also OPEN pending heat capacities, load
profiles and evaporation data. Keep product duties separate from plant
meters including cleaning and cold storage.

- Upstream chilled pork remains an LCI gap. [Compound feed #980](980-compound-feed.md)
  sits upstream of animal production and cannot substitute for pork.
- [Gelatin #1017](1017-gelatin.md) could use separately qualified slaughter
  materials outside this boundary. Assign no recovery credit here.
- Check food grade and premix dilution before connecting `sodium-nitrite-1`
  to the active equivalent above.
- [Food packaging #1009](1009-food-packaging.md) needs separate specifications
  for temporary vacuum bags, trays and sealing film.

## Sources

Accessed 2026-12-29. Only independently worded facts and calculations are used.

- **A**. Dario Mercatante et al., [Brine Enriched with Olive Wastewater Phenols](https://doi.org/10.3390/antiox14091124),
  *Antioxidants* (2025), §§2.1–2.3, §3.2 and Tables 1–2, plus
  [supplementary Tables S1–S2](https://www.mdpi.com/article/10.3390/antiox14091124/s1). Authors retain copyright,
  [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Batch scaling
  and assumptions are ours.
- **B**. [EU 2023/2108](https://eur-lex.europa.eu/eli/reg/2023/2108/oj),
  Annex I, E 249–250, notes XC and XD.
- **C**. [EC 852/2004](https://eur-lex.europa.eu/eli/reg/2004/852/oj),
  Article 5 and Annex II chapters V and IX.
- **D**. [EC 2073/2005](https://eur-lex.europa.eu/eli/reg/2005/2073/oj),
  Articles 3 and 5, Annex I item 1.2 as amended by
  [EU 2024/2895](https://eur-lex.europa.eu/eli/reg/2024/2895/oj).
  B–D are EU legal acts, reusable with source acknowledgement under the
  [EUR-Lex legal notice](https://eur-lex.europa.eu/content/legal-notice/legal-notice.html).
- [FAO manual](https://www.fao.org/4/ai407e/ai407e.pdf), copyright page
  (PDF page 3) checked only. All rights reserved. No numerical use.

Unread leads excluded from evidence include Ullmann’s *Meat and Meat Products*,
Kirk-Othmer’s *Meat Products* and the Agribalyse slaughter and processing record.

## Open points and next step

Request a releasable production record for a named line with throughput,
brine percentage basis, gross injection and bag drainage,
moulded and chilled weights, slicing trim, rejects, validated shelf life,
saleable slice yield, paired assays, pack weights and utility and effluent logs. Reconcile
the composition excess and quantify losses on that same lot before proposing
a process entry. Obtain independent safety and regulatory review.
