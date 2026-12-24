# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-24 | process/flowsheet.yaml (K101, E202, S17, Q1, Q4, Q6, Q16 to Q18), scripts/balance.py, process/BFD.xml, PFD.xml, equipment list (E-104, E-105, E-203), design-basis, narrative, lca/ regenerated, DESIGN.md D-005, D-008, D-009, README.md, process.yaml, ../../tests/test_isophthalic_acid_1.py | the residue still heated by LP steam only up to 415 K, the rest on hot oil (Q18); the two air compressor intercoolers counted (Q16, Q17), cooling water 1.374 to 1.626 kWh/kg | review of #733: LP steam at 425 K cannot heat a residue to 453 K; the intercooler heat was missing |
| 2026-12-23 | library files: chemicals, coverage (rank 211), docs/coverage.md, REFERENCE.md, benchmarks/oxygenates.yaml, issue forms, tests; pet-1 (lca/mappings.yaml, DESIGN.md) | the entry registered; pet-1's feed:IPA linked to this dataset (product:PIA) | shared rows and the consumer's link (#733) |
| 2026-12-23 | lca/, process.yaml, README.md, DESIGN.md, equipment/, process/narrative.md | preliminary gate-to-gate LCI (exergy allocation with the exported LP steam, m-xylene a gap), manifest, D-001 to D-012, equipment list | concept deliverables (#733) |
| 2026-12-23 | process/flowsheet.yaml, scripts/balance.py, process/BFD.xml, process/PFD.xml | temperatures, duties and powers from the script, with the heat of solution in the purification; diagrams generated | the duties core does not calculate (D-009) |
| 2026-12-23 | process/materials.yaml, reactions.yaml, flowsheet.yaml, simulation.yaml, design-basis.yaml | five blocks, 27 steps, five design specifications, three tears; conversions tuned to CN 109251139 A's 690 kg m-xylene and 55 kg acetic acid per t; both mother liquors set saturated at measured solubilities | D-003 to D-007 |
| 2026-12-23 | folder | scaffolded with `cheme init` | new library entry isophthalic-acid-1 (#733) |
