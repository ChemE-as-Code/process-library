---
stage: design-brief/v1
issue: 1049
author: codex
gate: unaccepted
reviewed: false
process_id_reserved: false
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
    document: 1049-inulin-extraction.md
    issue: 1049
    author: codex
  sha256: 9a12c53d9044bc6c383b501191d7ec05ac3b97ef76cabd562c481e1d3ee096aa
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Grade and route choice sets 1 t of as-sold bulk native inulin powder at the dryer collection
          outlet.
      feeds:
        state: present
        evidence: Screening balance gives 6,000 kg washed chicory roots (73.34% water, 16.48% inulin)
          and 5,400 kg diffusion water per tonne. Lime and carbon dioxide doses are described but left
          out of the balance.
      product_grade_state:
        state: present
        evidence: 'Grade and route choice takes a commercial native powder: at least 90% inulin and at
          most 10% free sugars on dry matter, 97 ± 2% dry matter, chains mainly of 2 to 60 units.'
      route:
        state: present
        evidence: Grade and route choice selects chicory with slicing, 70 °C countercurrent diffusion,
          preliming, simultaneous liming and carbonation, second carbonation, ion exchange, carbon, evaporation
          and spray drying.
      boundary:
        state: present
        evidence: Functional unit paragraph starts at drained, washed roots at the slicer and ends at
          powder recovery. Farming, washing, seasonal storage, packaging and distribution are excluded.
      assumptions:
        state: present
        evidence: Screening balance and Utilities label as assumed 6,000 kg of roots, the water and solids
          in sludge and polishing losses, 900 kg product inulin, steam economy of 3 and 50% dryer efficiency.
      comparison:
        state: present
        evidence: 'Route steps compare the chosen purification with conventional liming in [E] Example
          2: sludge loss of 1.07 kg sugars per 100 kg cossettes against 0.33 to 0.42 kg inulin in Example
          1.'
      target:
        state: present
        evidence: 'Utilities and residuals closes by naming one plant campaign with metered utilities,
          product assays and a full reagent and effluent balance. Only just a target: it is a run record,
          but a plant must supply it.'
    consistency:
      confirmed: true
      evidence: 'Recomputed: all rows of the balance, 11,400 kg total with 9,800.4 kg water and 988.8
        kg inulin on each side, 91.0% recovery, 10.93% inulin in raw juice, 92.8% product purity, 2,425
        kg concentrate at 40% solids, 1,844.8 kg steam, 6,555 MJ dryer heat and 64.2 kg sludge sugars.
        The product row meets the stated grade and moisture.'
    sources:
      confirmed: false
      evidence: 'Confirmed: [E] Example 1 and comparative Example 2, including both tables, lime doses,
        pH, temperatures and losses. [D] supports 70 °C diffusion, ion exchange, carbon and the 40 and
        50% solids limits. [B] supports industrial root processing at Pemuco. Not confirmed: [A], whose
        data sheet is an image on PDF p. 68 with no text in the extract, [C] (HTTP 403) and [F] (robots
        rule, general dust hazard only).'
    open:
    - 'Source A (BENEO sheet in a thesis annex) is an image without extractable text. It carries the product
      grade: 90% inulin, 10% free sugars, 97 ± 2% dry matter, chain lengths 2 to 60. Needed: a visual
      reading of PDF p. 68 or a readable specification.'
    - 'Source C (Cosucra report) refused access with HTTP 403. It carries the marketed chicory ingredients
      used to support the feed choice. Needed: a reading of p. 6, or reliance on B alone.'
    deferred:
    - Reagent, filter aid and regeneration balance with carbonation residence times and carbon dioxide
      demand.
    - Heat integration, evaporator and dryer sizing, and electricity use.
    - Dust explosibility tests and co-product allocation once outlets are confirmed.
---
# Inulin extraction from chicory root

[Issue #1049](https://github.com/ChemE-as-Code/process-library/issues/1049) ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
**P3 · Proposed, unreviewed.** No process ID reserved or maturity claimed.

## Grade and route choice

Use Orafti GR as the commercial specification [A]. On dry matter, inulin must reach
90% and combined free glucose, fructose and sucrose must stay within 10%.
Dry matter is 97 ± 2% as sold (calculated moisture range 1–5%). Chains mainly
span degrees of polymerization 2–60. Verify the distribution separately from purity.

| Feed and candidate route | Demonstrated scale and fit |
| --- | --- |
| Chicory root, aqueous diffusion and refining | Commercial root processing at Pemuco [B] and marketed chicory ingredients [C]. Throughput for this grade and deployment of the combined sequence below OPEN. |
| Jerusalem artichoke tuber, hot-water leaching and clarification | Industrial scale OPEN. Require tuber assays, campaign data and powder specification. |
| Agave heads, aqueous extraction and fructan fractionation | Industrial scale for equivalent powder OPEN. Require linkage and chain-length evidence before treating the fructans as interchangeable. |

The alternatives are screening proposals. No laboratory yield or patent example counts
as plant capacity. Select chicory because both feed composition and a saleable outlet
are documented.

**Functional unit (chosen basis)** — 1 t as-sold bulk native inulin powder at the dryer
collection outlet. Start with drained, washed roots at the slicer. Farming, transport,
root storage and washing (including wash effluent) are upstream. Include extraction,
pressing, refining, concentration, drying and powder recovery. Exclude intermediate
seasonal storage, packaging, finished goods storage and distribution.

Follow pilot Example 1 of [E] (400–500 kg/h cossettes, ¶20). Slice, scald at
85 °C, diffuse countercurrently at 70 °C [D] (65–70 °C water in [E] ¶21),
screen and screw-press the pulp.

1. Prelime juice at 68–72 °C to pH 10.8–11.2 with 2.6–3.0 g CaO/L diffusion
   juice as milk of lime (150 g CaO/L). Recycle settled sludge at 10% of
   diffusion juice volume. Keep buffer contact below 3 min and reheat to
   85 °C [E] ¶¶26–28.
2. Add 12 g CaO/L prelimed juice and CO₂ simultaneously to maintain overflow
   pH 11.0. Settle, belt-filter sludge remaining after recycle, reuse filtrate
   for lime slurry and wash the cake [E] ¶¶29–31.
3. Reheat clear juice to 95 °C, carbonate again to pH 8.6–8.8 and filter
   [E] ¶32. Polish by ion exchange and activated carbon [D], evaporate and
   spray dry.

For comparison, [E] ¶35 used 2.6–3.0 g CaO/L to reach about pH 11.
Main liming at 12 g CaO/L raised pH above 13 with 10–15 min contact before
first carbonation (¶¶36–38). Second carbonation followed ¶32 via ¶39.
Sludge loss was 1.07 kg sugars per 100 kg cossettes (¶40), equivalent to
64.2 kg sugars on this basis. Actual carbonation residence times, CO₂ demand,
polishing media requirements, evaporation pressure and dryer air conditions are OPEN.

Keep native chains intact. Hydrolysis to oligofructose and further conversion to
fructose syrup are separate scopes. [High-fructose syrup](730-high-fructose-syrup.md)
starts with glucose syrup. [Sugar #1160](https://github.com/ChemE-as-Code/process-library/issues/1160)
covers a different product even where root preparation and clarification overlap.

## Screening balance

All streams below are kg per functional unit. Track root material and diffusion
water only. Sludge shows entrained liquor and root solids only. Lime, bound CO₂,
reaction water, filter aids, regeneration and cleaning streams remain OPEN on both
sides of the full plant balance.

- ASSUMED 6,000 kg roots sliced without loss. Use [E] Table I wet fractions
  of 73.34% water, 16.48% inulin, 1.33% sugars, 3.90% soluble impurities and
  4.95% marc. Group the last three as other solids.
- Use about 90 L fresh water per 100 kg cossettes [E] ¶22 (ASSUMED 1 kg/L).
  Assume internal press liquor return. Per 100 kg, [E] ¶24 reports about 47 kg
  wet pulp at about 15% dry matter. Table II gives 40.35 kg water, 0.89 kg
  inulin, 0.61 kg sugars, 0.56 kg impurities and 4.95 kg marc. Use their sum
  (47.36 kg, 14.8% dry). Subtraction gives 10.93% inulin in raw juice versus
  11.07% measured [E] ¶23. Retain closure given approximate water input and
  average assays.
- Select 0.38 kg inulin per 100 kg cossettes within the Example 1 sludge
  loss range of 0.33–0.42 [E] ¶33. ASSUMED sludge carries 150 kg water and
  100 kg other solids, mainly precipitated impurities. ASSUMED polishing
  removes 240 kg water. Its solids losses are the residuals needed to meet
  the powder target, pending purge assays.
- ASSUMED product at nominal moisture with 900 kg inulin to leave a purity margin.
  Calculated dry purity is 900/970 = 92.8%. Even if all remaining solids are free
  sugars their calculated share is only 70/970 = 7.2%.

| Stream | Total | Water | Inulin | Other solids | Basis |
| --- | ---: | ---: | ---: | ---: | --- |
| Roots in | 6000 | 4400.4 | 988.8 | 610.8 | [E] Table I |
| Diffusion water in | 5400 | 5400 | 0 | 0 | [E] ¶22, ASSUMED pure |
| Pressed pulp out | 2841.6 | 2421 | 53.4 | 367.2 | [E] Table II |
| Raw juice, internal | 8558.4 | 7379.4 | 935.4 | 243.6 | Calculated by subtraction |
| Sludge out | 272.8 | 150 | 22.8 | 100 | [E] ¶33 and assumed split |
| Polishing losses out | 326.2 | 240 | 12.6 | 73.6 | Closure scenario |
| Refined juice, internal | 7959.4 | 6989.4 | 900 | 70 | Calculated by subtraction |
| Evaporator vapour out | 5534.4 | 5534.4 | 0 | 0 | Calculated |
| Dryer feed, internal | 2425 | 1455 | 900 | 70 | Calculated |
| Dryer exhaust water out | 1425 | 1425 | 0 | 0 | Calculated |
| Powder out | 1000 | 30 | 900 | 70 | ASSUMED target |

Calculated external totals on each side are 11,400 kg including 9,800.4 kg water
and 988.8 kg inulin. Overall inulin recovery is 900/988.8 = 91.0%.
Assume negligible hydrolysis and complete
dry solids capture after polishing. Check both against actual fines and sugar analyses.

## Utilities and residuals

Use 40% solids at atomization because early-season long chains can crystallize
during concentration [D] ¶13. The 50% blend requires seasonal storage outside
this boundary. Concentrate is 970/0.40 = 2,425 kg. Subtracting 1,000 kg powder
leaves 1,425 kg water to evaporate. ASSUMED latent heat proxy of 2.3 MJ/kg
for near-atmospheric water evaporation. Ignore sensible heat and heat recovery
between operations.

| Step | Screening heat per functional unit | Electricity |
| --- | --- | --- |
| Slicing, pressing and filtration | ASSUMED no direct heating for mechanical operations | OPEN |
| Diffusion, carbonation and polishing | OPEN pending inlet temperatures and heat integration | OPEN |
| Evaporator | ASSUMED multiple effects with steam economy 3 kg water/kg steam for vapour reuse. Calculated 5534.4/3 = 1844.8 kg steam or about 4.24 GJ at the proxy latent heat. | OPEN |
| Spray dryer | ASSUMED once-through air with 50% thermal efficiency to allow exhaust losses. Calculated 1425 × 2.3/0.50 = 6555 MJ. | OPEN |

Candidate suppliers are `hydrated-lime-1` and `utility-steam-ng-boiler` under
`processes/`, and `carbon-dioxide-liquid` (allow for vaporization) and
`electricity` in `lci/mappings.yaml`. Check food-contact suitability and site mix.
No matching supply found for chicory roots, Jerusalem artichoke or agave.

Before building, verify feed markets for pressed pulp, permitted use or disposal
of carbonate sludge and whether a sugar-rich fraction is actually isolated.
No separate sugar sale is assumed. Apply the [system model](../system-model.md)
allocation hierarchy to confirmed co-products, subdividing first and collecting
prices and wet masses for the economic versus mass test. Retain treatment burdens
for wastes. Measure organic load in purges, salts and pH in resin regenerants,
cleaning effluent and condensate quality before specifying reuse or treatment.

Screen for slicer and press entanglement, hot liquor and steam burns, caustic
lime exposure and CO₂ accumulation. Treat airborne powder at the dryer,
collector and transfer points as a potential dust explosion hazard [F].
Obtain powder explosibility tests and review ignition control, isolation and
venting before design. Close the OPEN items above with one plant campaign,
including metered utilities, product assays and a full reagent and effluent balance.

## Open source register

- [A — BENEO product sheet](https://pergamum.facens.br/pergamumweb/vinculos/000036/000036a6.pdf#page=68),
  reproduced in a third-party thesis annex, figure 24, sheet DOC.A4-03/003 p. 1, description and batch composition limits.
- [B — BENEO Pemuco retrospective](https://blog.beneo.com/20-years-joint-growth-pemuco/),
  opening account of processing local harvests for fibre markets.
- [C — Cosucra environmental report](https://www.cosucra.com/app/uploads/2024/01/202212_BROCHURE_2021_ENVIRONMENTAL-REPORT_COSUCRA_ENG.pdf#page=6),
  p. 6, chicory product history and root composition graphic.
- [D — EP4438631A1](https://data.epo.org/publication-server/rest/v1.2/patents/EP4438631NWA1/document.html),
  ¶13 on seasonal concentration, description of purification and spray drying, example 1 opening extraction paragraph.
- [E — EP0582510A1](https://data.epo.org/publication-server/rest/v1.2/patents/EP0582510NWA1/document.html),
  Example 1 ¶¶18–33 and Tables I–II, comparative Example 2 ¶¶34–40.
- [F — OSHA combustible dust overview](https://www.osha.gov/combustible-dust),
  opening hazard explanation and food examples.

The [issue review](https://www.sciencedirect.com/science/article/pii/S0926669021004908)
was unavailable in open full text here. Neither it nor Ullmann was used.
