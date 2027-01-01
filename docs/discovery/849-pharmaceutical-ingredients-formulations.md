# Pharmaceutical ingredients and formulations

**P3 bibliography review · 2027-01-01** for [#849](https://github.com/ChemE-as-Code/process-library/issues/849)
and the [#174 inventory](https://github.com/ChemE-as-Code/process-library/issues/174).
The review date applies to every disposition below. A cross-reference sends further
work to an existing discovery brief. A hold identifies what would distinguish a
new product and route. Neither disposition assigns scale, yield or inventory.

Linked titles identify chapter records from public bibliographic metadata.
**OPEN** beside an unlinked title means the issue supplies the title and the
collection link is the only confirmed bibliographic pointer here. Chapter text
was outside the review. The evidence below concerns the proposed boundaries
independently of what the chapters might cover.

## [Ullmann’s Encyclopedia of Industrial Chemistry](https://doi.org/10.1002/14356007)

| Record | Disposition and rationale |
| --- | --- |
| Analeptics (OPEN) | **Hold.** The therapeutic label leaves the active ingredient unspecified. Wiley indexes [Psychostimulants (N06B)](https://doi.org/10.1002/14356007.a02_267.pub3) under a different title. Confirm the edition match before merging records and identify a specific synthesis and isolation route. |
| [Antimicrobial Surfaces](https://doi.org/10.1002/14356007.q03_q01) | **Hold.** Specify the substrate and whether the factory sells a coating mixture or a treated article. Check for overlap with the medical device record below once the treatment is known. |
| Blood (OPEN) | **Cross-reference [plasma fractionation](1178-plasma-fractionation.md).** That brief starts with pooled plasma and follows albumin and IgG recovery. Whole blood collection and component separation would require a separate boundary. |
| [Diagnostic Reagents](https://doi.org/10.1002/14356007.a08_455) | **Cross-reference [haematology diluent](1191-diagnostic-reagents.md).** The brief isolates aqueous formulation and filling. Assay kit assembly and manufacture of individual assay components remain separate questions. |
| [Peptide and Protein Hormones](https://doi.org/10.1002/14356007.a19_061) | **Hold.** Identify a hormone and evidence for its production and purification. The [L-carnosine brief](1206-peptide-manufacture.md) covers coupling for a different product and cannot establish a hormone route. |
| Psychopharmacological Agents (OPEN) | **Hold.** Identify the active substance and its isolated form. A [dosage form study](1395-controlled-release-pharmaceutical.md) could inform a later formulation review but leaves active ingredient manufacture unresolved. |

## [Kirk-Othmer Encyclopedia of Chemical Technology](https://doi.org/10.1002/0471238961)

| Record | Disposition and rationale |
| --- | --- |
| [Blood Substitutes](https://www.wiley.com/en-ae/kirk-othmer-encyclopedia-of-chemical-technology-index-to-volumes-1-26-5th-edition-p-9780471484967) (Wiley index, vol. 4) | **Cross-reference [perfluorooctyl bromide emulsion](1288-blood-substitutes.md).** Formulating purchased fluorocarbon into an emulsion has a distinct feed and output from human plasma fractionation. |
| Peptides, Antimicrobial (OPEN) | **Hold.** Select a defined peptide and document how it is made and recovered. Antimicrobial activity alone cannot establish the applicability of the L-carnosine coupling route. |
| [Antimicrobial Materials for Medical Devices](https://doi.org/10.1002/0471238961.koe00009) | **Hold.** Identify the device material and where the active is introduced. Incorporation during compounding and treatment of a finished surface would put different operations inside the boundary. |

## Independent evidence for the cross-references

- [Modern Plasma Fractionation](https://pmc.ncbi.nlm.nih.gov/articles/PMC7125842/)
  describes ethanol fractionation and recovery of plasma proteins including
  albumin and immunoglobulins. A balance for a particular plant remains **OPEN**.
- [Sysmex Europe](https://www.sysmex-europe.com/company/sustainability/reagent-production/)
  describes making aqueous analyser reagents from purified water and chemicals.
  A product-specific recipe at that site remains **OPEN**. The library’s
  [demineralised water process](https://github.com/ChemE-as-Code/process-library/tree/main/processes/demineralised-water-1)
  is an upstream comparison only. Suitability for reagent production remains **OPEN**.
- [US 5628930 A, examples 1–3](https://patents.google.com/patent/US5628930A/en)
  gives a reference emulsion for the fluorocarbon lead. Only indexed extracts
  were accessible here. Full example verification and evidence of commercial
  adoption remain **OPEN**.

**Reconciliation** — six Ullmann and three Kirk-Othmer records give nine
dispositions. Three point to existing leads and six stay on hold. No new
process is proposed.
