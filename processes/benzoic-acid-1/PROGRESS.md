# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-25 | lca/, process/flowsheet.yaml (TAR title), BFD and PFD, design basis, process.yaml, DESIGN.md, tests/test_benzoic_acid_1.py | the 10.0 kg/h of spent cobalt acetate leave as their own waste exchange, linked to incineration; LCA files regenerated; closure stated with and without the catalyst (28 747.5 and 28 737.5 kg/h); regression test | review of #870: the LCI took the catalyst in and let nothing out, D-007, D-008 |
| 2026-12-24 | library files: coverage.yaml (rank 211), docs/coverage.md, REFERENCE.md, benchmarks/aromatics.yaml, markets/benzoic-acid.yaml, lci/ (benzaldehyde to air), issue forms, tests | registration; benzoyl-chloride-1's feed:BA links to the new market | issue #870, D-009 |
| 2026-12-24 | lca/, process.yaml | preliminary gate-to-gate LCI per kg of benzoic acid (cheme assess lca --write), Atlas links in lca/mappings.yaml | D-009 |
| 2026-12-24 | process/flowsheet.yaml, scripts/balance.py, process/simulation.yaml | flows solved by cheme process propagate (tear S2, two design specifications); duties and temperatures from the balance script, V-101 and D-201 recoveries brought to their phase equilibrium; R-102 declared adiabatic | D-005 to D-008; no simulator was available |
| 2026-12-24 | process/, equipment/, DESIGN.md, plant.yaml | design basis, materials, reactions, flowsheet (3 blocks, 12 steps), BFD and PFD built, equipment list, decisions D-001 to D-010 with the source register | issue #870, clean-room build from open sources |
| 2026-12-24 | chemicals/chemicals.yaml (library) | benzyl-benzoate added (PubChem identity) | registry slug of the tar |
| 2026-12-24 | all | scaffold from cheme init | start of the case |
