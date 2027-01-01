# Industrial reaction methods and process equipment

[Issue #828](https://github.com/ChemE-as-Code/process-library/issues/828) supports
[inventory #174](https://github.com/ChemE-as-Code/process-library/issues/174). P3, unreviewed.

**37 records = 31 reusable topics + 5 route leads + 1 probable repeat.**
The five leads already have discovery briefs. Continue the evidence review there.
No coverage ranking changes follow from this screen.

## Title review

Numbers follow the issue. U denotes [Ullmann](https://doi.org/10.1002/14356007)
and K denotes [Kirk-Othmer](https://doi.org/10.1002/0471238961).
Only title metadata was used from the encyclopedias. Chapter scope and edition identity remain **OPEN**.
The matches below come from comparing process descriptions, `coverage.yaml` variants and discovery briefs.
A process ID illustrates a specific application. A linked brief may describe a proposal.
Neither a chapter title nor a model establishes industrial or laboratory scale.

| # | Encyclopedia | Source title | Disposition | Match and rationale |
|---|---|---|---|---|
| 1 | U | Acylation and Alkylation | Topic | Separate aspirin acetylation in `acetylsalicylic-acid-1` from phenol alkylation in [#1171](1171-acylation-and-alkylation.md). |
| 2 | U | Biocatalysis, 1. General | Topic | Family index for rows 3–4. A catalyst form and product remain OPEN. |
| 3 | U | Biocatalysis, 2. Immobilized Biocatalysts | Topic | [#1175](1175-biocatalysis.md) makes supported lipase. Its downstream uses need separate product boundaries. |
| 4 | U | Biocatalysis, 3. Nonimmobilized Biocatalysts in Industrial Fine Chemical Synthesis | Topic | Keep free catalysts separate from row 3. Specific fine chemical and route OPEN. |
| 5 | K | Biocatalysis | Topic | Independent overview overlapping row 2. Index with #1175 only for the immobilized subset. |
| 6 | U | Carbonylation | Route | Coverage includes methanol to acetic acid in `acetic-acid-1`. [#1180](1180-carbonylation-product.md) targets a different ester from ethylene. |
| 7 | U | Coal Pyrolysis | Route | `coke-oven-1` targets metallurgical coke. [#1187](1187-coal-pyrolysis.md) targets stabilised char. |
| 8 | U | Diazo Compounds and Diazo Reactions | Route | [#1192](1192-diazo-compounds.md) screens production of isolated Fast Red TR salt. In `phenylhydrazine-1` the diazonium salt is an intermediate. |
| 9 | U | Nonimmobilized Biocatalysts in Industrial Fine Chemical Synthesis | Repeat | Same title as row 4 after removing the series prefix. Count once for follow-up pending chapter DOI confirmation. |
| 10 | U | On-Line Monitoring of Chemical Reactions | Topic | Instrumentation belongs with a reactor and measured variable, both OPEN. |
| 11 | U | Oxidation | Topic | `terephthalic-acid-1` supplies a specific p-xylene oxidation example. |
| 12 | U | Phase-Transfer Catalysis | Topic | `carbon-tetrabromide-1` uses tetrabutylammonium bromide during bromination. |
| 13 | K | Phase Transfer Catalysis | Topic | Same application as row 12. Retain the second publisher's record without adding a route. |
| 14 | U | Photochemistry | Topic | `benzyl-bromide-1` uses light for toluene bromination. |
| 15 | U | Pigging Technology | Topic | Line clearing requires a host piping system and a displaced stream. Both OPEN. |
| 16 | U | Plasma Reactions | Topic | Plasma source, feed and recovered product OPEN. |
| 17 | U | Polymerase Chain Reaction | Topic | Amplification method. No defined manufacturing output in the title. |
| 18 | U | Polymerization Processes | Topic | Compare bulk propylene polymerization in `polypropylene-1` with styrene conversion in `polystyrene-1`. |
| 19 | U | Polymerization Processes, 1. Fundamentals | Topic | Principles supporting row 18. Relationship between series and parent record OPEN. |
| 20 | U | Reaction Columns | Topic | `ethyl-acetate-1` couples esterification and distillation in one column. |
| 21 | U | Reaction Engineering in Metallurgical Processing | Topic | `iron-steel-1` provides a blast furnace example within an integrated steel route. |
| 22 | U | Reduction | Topic | `aniline-1` reduces nitrobenzene by hydrogenation. |
| 23 | U | Sonochemistry | Topic | Ultrasound application and isolated product OPEN. |
| 24 | K | Alkylation | Topic | `cumene-1` covers aromatic alkylation. [#1275](1275-isobutane-alkylation.md) concerns isobutane instead. |
| 25 | K | Catalysis | Topic | [#1294](1294-catalysis.md) selects reforming catalyst manufacture as one product boundary. |
| 26 | K | Catalysts, Supported | Topic | [#1296](1296-catalysts-supported.md) specifies palladium on alumina pellets. Support alone cannot identify a formulation. |
| 27 | K | Chemical Vapor Deposition | Route | [#1302](1302-chemical-vapor-deposition.md) selects SnO₂:F-coated float glass. [#1148](1148-polysilicon.md) covers a separate route depositing silicon on rods. |
| 28 | K | Microwave Technology | Topic | Heating equipment. `bhet-pet-glycolysis-1` cites microwave literature, which alone cannot establish heater selection. |
| 29 | K | Microwave Technology?Chemical Synthesis Applications | Topic | Preserve the supplied separator, punctuation OPEN. Synthesis subset of row 28 by title. See the microwave reference in `cocarboxylase-1`. |
| 30 | K | Photocatalysis | Topic | Row 14 establishes light use only. Catalyst and product pairing OPEN. |
| 31 | K | Photochemical Technology | Topic | Cross-index reactor technology with row 14 and its light-driven bromination example. |
| 32 | K | Pyrolysis, Flash Vacuum | Topic | Pressure regime distinguishes this search from row 7. Feed and condensate OPEN. |
| 33 | K | Supercritical Fluids | Topic | [#831](831-aerogels.md) uses supercritical carbon dioxide for blanket drying, a unit operation. |
| 34 | K | Ziegler-Natta Catalysts | Topic | `polypropylene-1` consumes the catalyst. Manufacture of the catalyst itself remains OPEN. [#1088](1088-metallocene-catalysts.md) covers manufacture of a different catalyst family, supported metallocenes. |
| 35 | K | Microfluidics | Topic | Flow device or platform. Feed, reaction and collection boundary OPEN. |
| 36 | K | Diels-Alder Reaction | Route | [#1391](1391-diels-alder-reaction.md) joins products of `butadiene-1` and `maleic-anhydride-1` into a distinct anhydride. |
| 37 | K | Heat-Resistant Polymers Prepared Through C–N Coupling Reaction | Topic | [#1353](1353-aramid-polymer-and-fibre.md) is a polymer comparator. Monomers and coupling chemistry must match before merging. OPEN. |

The U subtotal is 17 topics, three routes and one repeat. K adds 14 topics and two routes.
No titles repeat verbatim. Related titles from different encyclopedias remain separate bibliography records.

## Public evidence for the five leads

These public references come from the linked briefs. Each lead has a distinct output or conversion
for which this review found no corresponding process folder and coverage variant.
Direct access to the row 6 patent was **OPEN** during this check.

| Row | Product and route | Independent reference | OPEN for a process model |
|---|---|---|---|
| 6 | Methyl propionate from ethylene, carbon monoxide and methanol | [US20120277474A1, Fig. 1](https://patents.google.com/patent/US20120277474A1/en) describes separation and recycle. | Verify catalyst losses and deployment independently of the patent. |
| 7 | Stabilised char by mild pyrolysis of sub-bituminous coal | [DOE assessment of ENCOAL](https://www.osti.gov/servlets/purl/792805) documents the demonstration project. | Reconcile char moisture and liquid coproduct recovery over the same run. |
| 8 | Fast Red TR salt by aqueous diazotisation and zinc chloride double-salt precipitation | [Sigma-Aldrich F8764](https://www.sigmaaldrich.com/US/en/product/sigma/f8764) lists the isolated powder. | Confirm the manufacturing route, isolation yield and powder composition. |
| 27 | SnO₂:F-coated float glass by atmospheric-pressure chemical vapour deposition on the hot ribbon | [US 5,698,262, cols. 3–7](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/5698262) gives tin oxide coating examples. | Measure exhaust flow and utilities for oxidation and scrubbing. |
| 36 | Tetrahydrophthalic anhydride from butadiene and maleic anhydride | [Polynt Ravenna environmental statement, §7.5.1](https://www.polynt.com/media/mhohsw42/dichiarazione-ambientale-ravenna-2025.pdf) identifies the site and route. | Obtain isolated yield and unit utilities separately from site totals. |
