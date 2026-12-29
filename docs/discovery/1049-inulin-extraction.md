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

Slice and diffuse countercurrently at 70 °C [D], screen and press the pulp. Lime
the juice, reheat to 85 °C for first carbonation with CO₂, settle and filter,
then carbonate and filter again [E]. Polish by ion exchange and activated carbon
[D], evaporate and spray dry. This combines examples from different sources.
Residence times, pH targets, reagent and media requirements, evaporation pressure
and dryer air conditions are OPEN.

Keep native chains intact. Hydrolysis to oligofructose and further conversion to
fructose syrup are separate scopes. [High-fructose syrup](730-high-fructose-syrup.md)
starts with glucose syrup. [Sugar #1160](https://github.com/ChemE-as-Code/process-library/issues/1160)
covers a different product even where root preparation and clarification overlap.

## Screening balance

All streams below are kg per functional unit. Track root material and diffusion
water only. Sludge shows entrained liquor and root solids only. Lime, bound CO₂,
reaction water, filter aids, regeneration and cleaning streams remain OPEN on both
sides of the full plant balance.

- [C] gives wet root fractions of 75% water, 17% inulin, 6% pulp and 2% other
  insolubles. Use the last two as a combined residual pool (calculated 8%).
  This coarse breakdown lacks a separate sugar assay. ASSUMED for screening that
  this pool includes unreported solubles. Confirm with a complete assay.
- ASSUMED 6,000 kg roots to allow extraction losses above the theoretical minimum
  (calculated 900/0.17 kg). ASSUMED 4,800 kg net diffusion water to match the
  roughly 12% raw juice solids in [D] after the proposed pulp split.
- ASSUMED outlet splits for pulp, sludge and liquid losses as shown. Assign the
  nominal pulp fraction to pressed dry fibre, retain enough liquor for a wet cake,
  and allow smaller entrainment losses in clarification and polishing. These
  are closure scenarios pending cake and purge measurements.
- ASSUMED product at nominal moisture with 900 kg inulin to leave a purity margin.
  Calculated dry purity is 900/970 = 92.8%. Even if all remaining solids are free
  sugars their calculated share is only 70/970 = 7.2%.

| Stream | Total | Water | Inulin | Other solids | Basis |
| --- | ---: | ---: | ---: | ---: | --- |
| Roots in | 6000 | 4500 | 1020 | 480 | Calculated from [C] |
| Diffusion water in | 4800 | 4800 | 0 | 0 | ASSUMED pure |
| Pressed pulp out | 1800 | 1380 | 60 | 360 | ASSUMED |
| Raw juice, internal | 9000 | 7920 | 960 | 120 | Calculated by subtraction |
| Sludge out | 200 | 150 | 20 | 30 | ASSUMED |
| Polishing losses out | 300 | 240 | 40 | 20 | ASSUMED |
| Refined juice, internal | 8500 | 7530 | 900 | 70 | Calculated by subtraction |
| Evaporator vapour out | 6560 | 6560 | 0 | 0 | Calculated |
| Dryer feed, internal | 1940 | 970 | 900 | 70 | Calculated |
| Dryer exhaust water out | 940 | 940 | 0 | 0 | Calculated |
| Powder out | 1000 | 30 | 900 | 70 | ASSUMED target |

Calculated external totals on each side are 10,800 kg including 9,300 kg water
and 1,020 kg inulin. Calculated overall recovery of incoming root inulin in
collected powder is 900/1,020 = 88.2%. Assume negligible hydrolysis and complete
dry solids capture after polishing. Check both against actual fines and sugar analyses.

## Utilities and residuals

ASSUMED 50% solids at atomization as a compromise between viscosity and dryer
load, giving 970/0.50 kg concentrate. ASSUMED latent heat proxy of 2.3 MJ/kg
for near-atmospheric water evaporation. Ignore sensible heat and heat recovery
between operations.

| Step | Screening heat per functional unit | Electricity |
| --- | --- | --- |
| Slicing, pressing and filtration | ASSUMED no direct heating for mechanical operations | OPEN |
| Diffusion, carbonation and polishing | OPEN pending inlet temperatures and heat integration | OPEN |
| Evaporator | ASSUMED multiple effects with steam economy 3 kg water/kg steam for vapour reuse. Calculated 6560/3 = 2187 kg steam or about 5.03 GJ at the proxy latent heat. | OPEN |
| Spray dryer | ASSUMED once-through air with 50% thermal efficiency to allow exhaust losses. Calculated 940 × 2.3/0.50 = 4324 MJ. | OPEN |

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
  figure 24, sheet DOC.A4-03/003 p. 1, description and batch composition limits.
- [B — BENEO Pemuco retrospective](https://blog.beneo.com/20-years-joint-growth-pemuco/),
  opening account of processing local harvests for fibre markets.
- [C — Cosucra environmental report](https://www.cosucra.com/app/uploads/2024/01/202212_BROCHURE_2021_ENVIRONMENTAL-REPORT_COSUCRA_ENG.pdf#page=6),
  p. 6, chicory product history and root composition graphic.
- [D — EP4438631A1](https://patents.google.com/patent/EP4438631A1/en),
  description of purification and spray drying, example 1 opening extraction paragraph.
- [E — EP0582510A1](https://patents.google.com/patent/EP0582510A1/en),
  description, comparative run ending with clear juice 2, reheating and carbonation paragraphs.
- [F — OSHA combustible dust overview](https://www.osha.gov/combustible-dust),
  opening hazard explanation and food examples.

The [issue review](https://www.sciencedirect.com/science/article/pii/S0926669021004908)
was unavailable in open full text here. Neither it nor Ullmann was used.
