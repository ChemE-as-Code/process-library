# Industrial biology and biotechnology: encyclopedia records

[Issue #825](https://github.com/ChemE-as-Code/process-library/issues/825) ·
[Inventory #174](https://github.com/ChemE-as-Code/process-library/issues/174) · **P3 · Unreviewed**

## Search basis and limits

The list in #825 contains 20 [Ullmann](https://doi.org/10.1002/14356007) and
12 [Kirk-Othmer](https://doi.org/10.1002/0471238961) records. Only titles and bibliographic
identifiers were used. The two chapter links come from the issue comments. No chapters were
consulted. Their scope and the industrial or laboratory scale of any specific product and
route remain **OPEN** pending independent evidence.

We searched subject names, spelling variants and related products in `coverage.yaml`,
`processes/` and `docs/discovery/`, checking process IDs against manifests and comparing
briefs by their proposed outputs. Examples below come from the repository. A keyword search
can miss synonyms. This crosswalk adds no process, inventory dataset or coverage claim.

| Disposition | Meaning | Rows | Count |
| --- | --- | --- | ---: |
| Existing | A listed process demonstrates part of the subject | 2, 6, 7, 9, 18, 22, 23, 25, 29 | 9 |
| Lead | A discovery brief identifies a candidate product or treatment | 1, 10, 11, 21, 27, 32 | 6 |
| Support | Background, method or class requiring a more specific target | 3–5, 8, 12–17, 19–20, 28, 30 | 14 |
| Outside | No manufacturing or treatment boundary identified for this review | 24, 26, 31 | 3 |
| **Total** | Each supplied record counted once | **1–32** | **32** |

## Crosswalk

Rows 12 and 13 are a possible duplicate. Whether the spelling variants identify the same
chapter is **OPEN** without edition and DOI matches. The umbrella records in rows 3 and 16
overlap their numbered series. They retain separate rows because title overlap alone cannot
establish bibliographic identity.

| No. | Source | Record | Disposition | Reason and library counterpart |
| ---: | --- | --- | --- | --- |
| 1 | Ullmann | Acaricides | Lead | [Technical amitraz](1170-acaricides.md) narrows the pest-control class to one active ingredient. |
| 2 | Ullmann | Biocides | Existing | The library already makes biocidal actives in `glutaraldehyde-1`, `sodium-hypochlorite-1`, `chlorine-dioxide-1`, `peracetic-acid-1`, `bromomethane-1` and `ortho-phenylphenol-1`. The [biocides brief](1176-biocides.md) also proposes CMIT/MIT concentrate. |
| 3 | Ullmann | Biotechnology | Support | Broad heading spanning rows 4–8. No single output follows from it. |
| 4 | Ullmann | [Biotechnology, 1. General](https://doi.org/10.1002/14356007.a04_107.pub3) | Support | General context for fermentation entries such as `bioethanol-1`. |
| 5 | Ullmann | Biotechnology, 2. Metabolic Engineering | Support | The design basis for `l-lysine-1` illustrates this method with an engineered strain of *Corynebacterium glutamicum*. |
| 6 | Ullmann | [Biotechnology, 3. Cultivation of Microorganisms](https://doi.org/10.1002/14356007.n04_n03.pub2) | Existing | `bioethanol-1` includes yeast fermentation and `lactic-acid-1` includes batch fermentation. See also [medium preparation, sterilisation and cleaning](1460-bioprocess-medium-cip-sip.md). |
| 7 | Ullmann | Biotechnology, 4. Downstream Processing | Existing | `monoclonal-antibody-1` includes Protein A purification after culture. |
| 8 | Ullmann | Biotechnology, 6. Special Applications | Support | Which application would extend rows 6–7 is **OPEN**. |
| 9 | Ullmann | Catalysis, Homogeneous | Existing | `acetic-acid-1` uses iridium-catalysed methanol carbonylation. |
| 10 | Ullmann | Crop Protection | Lead | [Glyphosate acid by PMIDA oxidation](1190-crop-protection.md) supplies a specific route for comparison with row 27. The `glyphosate` entry in `coverage.yaml` is unranked. |
| 11 | Ullmann | Dyes, General Survey | Lead | [Reactive Black 5](1193-dyes-general-survey.md) gives the survey a specific dye target. |
| 12 | Ullmann | Molluscicides | Support | Pest target only. Active ingredient and formulation **OPEN**. |
| 13 | Ullmann | Molluskicides | Support | Same subject as row 12. No independent product lead identified. |
| 14 | Ullmann | Nematicides | Support | The [crop protection brief](1190-crop-protection.md) indexes this title. Its glyphosate case does not resolve a nematicide route. |
| 15 | Ullmann | Organometallic Compounds and Homogeneous Catalysis | Support | Overlaps row 9. [Catalyst solution preparation](1181-homogeneous-catalyst.md) illustrates the distinction between making and using a catalyst. |
| 16 | Ullmann | Plastics, General Survey | Support | Family heading for rows 17–19. Resin choice remains **OPEN**. |
| 17 | Ullmann | Plastics, General Survey, 1. Definition, Molecular Structure and Properties | Support | Material descriptors can distinguish grades within the polyethylene inventory. |
| 18 | Ullmann | Plastics, General Survey, 2. Production of Polymers and Plastics | Existing | `polyethylene-1` models slurry polymerisation for HDPE. |
| 19 | Ullmann | Plastics, General Survey, 3. Supermolecular Structures | Support | Morphology is a material characteristic. A separate processing step is **OPEN**. |
| 20 | Ullmann | Rodenticides | Support | Another use class under row 27. Product selection is **OPEN**. |
| 21 | Kirk-Othmer | Bioremediation | Lead | [Aerated biopile](1285-bioremediation.md) targets contaminated soil, distinct from wastewater treatment in `wwtp-mle`. |
| 22 | Kirk-Othmer | Catalyst Deactivation and Regeneration | Existing | The [regeneration brief](1295-catalyst-deactivation-regeneration.md) identifies two examples. `fcc-1` models a coke-burning regenerator and `catalytic-reforming-1` includes continuous catalyst regeneration. |
| 23 | Kirk-Othmer | Cell Culture Technology | Existing | `monoclonal-antibody-1` uses fed-batch CHO culture upstream of row 7. |
| 24 | Kirk-Othmer | Microarrays | Outside | No array fabrication route identified for this analytical platform. |
| 25 | Kirk-Othmer | Microbial Transformations | Existing | `niacin-1` hydrates 3-cyanopyridine to nicotinamide using immobilised *Rhodococcus rhodochrous* J1 cells. |
| 26 | Kirk-Othmer | Molecular Recognition | Outside | A molecular phenomenon with no specified unit operation or output. |
| 27 | Kirk-Othmer | Pesticides | Lead | Reuse the [amitraz candidate](1170-acaricides.md) from row 1. The broader class also overlaps row 10. |
| 28 | Kirk-Othmer | Yeasts, Molecular and Therapeutic Applications | Support | Yeast fermentation in row 6 leaves the therapeutic product and route **OPEN**. |
| 29 | Kirk-Othmer | Power Generation | Existing | `power-generation-1` covers natural-gas combined-cycle electricity. A biotechnology connection is **OPEN**. |
| 30 | Kirk-Othmer | Protein Engineering: Recent Trends | Support | Protein design is distinct from [recombinant protein production](1613-recombinant-protein-microbial.md). |
| 31 | Kirk-Othmer | Omics: Emerging Biological Fields of Study | Outside | Research fields with no defined plant input or output. |
| 32 | Kirk-Othmer | Biotechnology in Weed Control | Lead | [Treated soybean seed](1402-biotechnology-weed-control.md) gives a seed finishing boundary distinct from herbicide manufacture in row 10. |

The six lead records point to five distinct briefs because rows 1 and 27 share a candidate.
Review those briefs before opening any new product issue.
