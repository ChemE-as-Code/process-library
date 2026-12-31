# Drying oils from purchased castor oil

[Issue #1329](https://github.com/ChemE-as-Code/process-library/issues/1329) · P3 ·
Unreviewed discovery brief. Maturity is not assessed. No process ID is reserved.

Select **1,000 kg of bulk dehydrated castor oil (DCO) at the plant gate**
(issue basis). Target the monomeric coatings grade exemplified by Ricinash
RiCas-Dx DCO-M [1]. Release would require Gardner viscosity G–J at 25 °C,
iodine value 127–137 g I₂ per 100 g and acid value at most 6 mg KOH/g [1].
The iodine units are converted from cg/g. Meeting these limits together
at the proposed conditions remains **OPEN**.

## Route choice and evidence

| Candidate | Demonstrated scale and decision |
| --- | --- |
| Continuous vacuum dehydration of refined castor oil | Patent trials with sodium bisulfate [2,3], throughput **OPEN**. A separate sulfuric acid trial reports 150 lb oil/h [2, Example II]. Choose bisulfate because the reported residence-time study supports screening the tradeoff between dehydration and subsequent thickening, with solid catalyst removal by filtration. |
| Refined unmodified linseed oil | Commercial crushing and refining by ADM, throughput **OPEN** per [brief 964](964-drying-oils.md). That brief owns the seed-to-oil balance. Here the engineering question is how to introduce additional double bonds in purchased triglycerides. |

Ricinash documents a saleable product [1]. Deployment of this particular
catalyst and reactor sequence by Ricinash or another named plant is **OPEN**.

## Battery limits

Meter purchased refined castor oil and aqueous sodium bisulfate to a heated,
agitated vacuum reactor train. Screen **0.6 wt%** active salt on oil in
**12 wt%** solution at **30–40 mmHg** absolute and **1–1.5 h** total residence
[2,3, discussion of Fig. 2]. Use **245 °C ASSUMED**, consistent with the
apparent upper temperature in [3] and the separate acid run in [2].
The scanned text corrupts temperature digits in [3] and the time decimal
in [2]. Verify against the original figures before design. Sample for
iodine value and viscosity before extending residence since further heating
can increase viscosity while iodine value falls [2].

Condense overhead water for wastewater treatment and send noncondensables
to vent treatment. Cool, polish-filter with purchased filter aid and transfer
to nitrogen-blanketed bulk storage (finishing scheme **ASSUMED**). Send oily
salt cake to waste management. No co-product credit. Exclude seed processing,
upstream refining, packaging, resin synthesis and film curing.

## Screening balance

Each converted ricinoleate chain loses one water molecule and gains one
double bond [2]. **ASSUMED** dry triglyceride feed with 90 mol% ricinoleate
among the three acyl chains, 85% conversion of those sites and no other
reaction. Use rounded **ASSUMED** molecular masses of 933 kg/kmol for the
average triglyceride (triricinolein surrogate) and 18 kg/kmol for water.
Calculated reaction water per kg feed is
`3 × 0.90 × 0.85 × 18 / 933 = 0.04428 kg`.
Allow **2 kg ASSUMED** oil retention in cake. Calculated oil charge is
`(1000 + 2) / (1 − 3 × 0.90 × 0.85 × 18 / 933)` kg.

| Purchased input | kg | Leaving stream | kg |
| --- | ---: | --- | ---: |
| Refined oil | 1048.42 | Finished DCO | 1000.00 |
| Catalyst solution (0.006 / 0.12 times oil) | 52.42 | Condensate (46.42 reaction + 46.13 carrier) | 92.55 |
| Filter aid, ASSUMED | 1.00 | Cake (6.29 salt + aid + retained oil) | 9.29 |
| Nitrogen, ASSUMED | 1.00 | Vent nitrogen | 1.00 |
| Calculated total | 1102.84 | Calculated total | 1102.84 |

Calculated residual **0.00 kg** at displayed precision. ASSUMED complete
salt capture and water condensation, negligible organics in overheads,
air leakage and inventory change. Actual vent composition, dissolved salt,
organic losses and waste classifications are **OPEN**. Conversion alone
cannot establish conjugation, acidity or product acceptance.

Purchase high-temperature heat, cooling service and electricity. Calculated
**minimum oil sensible heat** from an **ASSUMED** 25 °C inlet with constant
**ASSUMED** heat capacity 2.0 kJ/(kg K) is
`1048.42 × 2.0 × (245 − 25) / 1000 ≈ 461 MJ` before recovery.
Solution heating, water evaporation, reaction enthalpy, losses, heat recovery,
cooling load, vacuum and stirring power are **OPEN**.

## Library interfaces

Checked process folders, the chemical registry and both LCI layers.

| Interface | Existing connection and gap |
| --- | --- |
| Oil | `chemicals/chemicals.yaml` lists `castor-oil` as a mixture without composition. `processes/sebacic-acid-1` consumes it. No supplier process or DCO process found. `castor-oil-fatty-acids` would change the chemistry. DCO needs its own grade record. |
| Background | No castor oil or DCO supply found in `lci/mappings.yaml` or `lci/open/`. Resolve bisulfate supply, aid identity, oily cake and condensate treatment before inventory work. |
| Services | Mappings include electricity (`lci/open/electricity.yaml`), cooling-water proxy and liquid nitrogen via the Atlas market and `processes/asu-1`. Specify site, vaporisation and heat source. |
| Coatings | [742](742-alkyd-resins.md) uses soybean oil and would require reformulation. [1135](1135-paints-coatings.md) buys acrylic emulsion. Neither establishes DCO demand. |

Before a process entry, obtain a plant reference and throughput, feed assay,
paired residence and grade measurements, catalyst fate, measured yields and
emissions, filtration trials, utility logs and a review of hot-oil oxidation,
vacuum protection and vent handling.

## Source register and reuse

1. [Ricinash product sheet](https://ricinash.com/AdminControls/UploadPDF/PSS-P-DCO-%28monomeric%29-Ricinash.pdf), p. 1, physical and chemical characteristics. Supplier targets only. No reproduction rights assumed.
2. [US2567925A](https://patents.google.com/patent/US2567925A/en), indexed description excerpts on catalyst separation, residence curves and Example II. Full page access **OPEN**. Historical experimental facts only, no patent text or graphics reused.
3. [DE892444C](https://patents.google.com/patent/DE892444C/en), indexed translated Fig. 2 discussion. Treat as corroborating transcription of the same experiment, no independent replication claimed. Facts only.
4. [Kirk-Othmer](https://doi.org/10.1002/0471238961), *Drying Oils*, issue title lead only. Chapter edition, DOI and sections **OPEN**. No chapter content or design values used.
