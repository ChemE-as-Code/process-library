# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-31 | deployments/acrylate-esters.yaml (new), DESIGN.md D-015, D-001 (amended), SRC-7, open inputs, process.yaml, README.md, lca/ (hash of process.yaml only), tests/test_acrylate_esters_1.py | Eleven sourced plant records; resin catalysis per ester and the campaign plant checked against them: resin not established for any ester, four-ester campaign plant stays ASSUMED; no flowsheet or LCI number changed | Close the deployment evidence of issue #1104 |
| 2026-12-26 | process/aspen/acrylate-esters-1-{methyl,ethyl,ethylhexyl}.inp and .bkp, DESIGN.md D-013, D-014 | Aspen Plus runs of E-101 for the methyl, ethyl and ethylhexyl cases (68.8, 79.2, 143.8 kW); sizing on the highest of Aspen, DWSIM and script per case (101.2, 68.8, 79.2, 163.7 kW), no design change | Settle issue #1949 by ADR 0113 |
| 2026-12-13 | lca/mappings.yaml, lca/lca.yaml, lca/ outputs (all cases), process.yaml, README.md, DESIGN.md D-003, D-011 | n-butanol (feed:ALCB) relinked from the shared n-butanol entry to oxo-butanols-1 (product:NBOL) | oxo-butanols-1 merged in the same pull request makes it |
| 2026-12-13 | lca/lca.yaml, lca/mappings.yaml, lca/ (written), lca/datasets/, benchmarks/oxygenates.yaml, coverage.yaml, chemicals/chemicals.yaml, pac/, plant.pac.yaml, process.yaml, README.md, DESIGN.md, tests/test_acrylate_esters_1.py | Cradle-to-gate LCI per case (acid, alcohols, MEHQ, steam heat, electricity, cooling water, wastewater and incineration linked), two benchmark KPIs, registration of the four esters, shared plant formats, Atlas manifest (public, CC-BY-4.0, concept, unreviewed), source register SRC-1..6, decisions D-001..D-012, core limits L-1..L-5, tests | Close the concept stage of the process (issue #1104) |
| 2026-12-13 | process/materials.yaml, reactions.yaml, flowsheet.yaml, simulation.yaml, BFD.xml, PFD.xml, scripts/ester_balance.py, equipment-list.yaml, design-basis.yaml | 12 components, 5 reactions, 5-block / 12-step PFD with two tears and four design specs, four cases; bed and separators calculated by propagate, duties and inhibitor feeds by the balance script | Model of the esterification plant for the four esters |
| 2026-12-13 | all | Scaffold from cheme init | Start of acrylate-esters-1 (issue #1104) |
