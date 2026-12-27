# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-17 | lca/lca.yaml, process.yaml, checks/checks.yaml, benchmarks/waste-treatment.yaml | stack components at 0 kg declared as declared zeros (missing, not free); keyword "1,1,2-trichloroethane" quoted; BFD added to the concept gate; out_of_range_reason for the PCDD/F KPI (six-figure rounding of the same factor) | strict LCI and catalog builds green |
| 2026-12-17 | library shared files (chemicals/chemicals.yaml, markets/hydrogen-chloride.yaml, tests/test_markets.py, benchmarks/waste-treatment.yaml, coverage.yaml, docs/coverage.md, lci/mappings.yaml allocation) | registry 1-1-2-trichloroethane and grade hydrogen-chloride/acid-30; the acid's market (one supplier, ASSUMED share); two KPIs; coverage rank 192; exergy allocation entry | issue #1486 |
| 2026-12-17 | lca/ | lca.yaml (per kg of 30 wt% acid, MP steam by exergy, residues free, PCDD/F estimate by the UNEP toolkit factor, exclusions and cut-offs), mappings.yaml (chlor-alkali-1 caustic, natural gas, wastewater); outputs written by cheme | the LCI of the entry |
| 2026-12-17 | DESIGN.md, README.md, NOTICE.md, process.yaml, process/narrative.md | source register, decisions D-001 to D-013, the deviations from node CL8, 24 ASSUMED items, open items; CC BY 4.0 notice of Tan et al. (2024) | record the route and the sources |
| 2026-12-17 | process/, scripts/balance.py, equipment/, plant.yaml | design basis, materials (20 components), reactions (13), flowsheet (3 blocks, 9 steps), simulation.yaml (two adiabatic steps), balance script; BFD/PFD built; equipment list | balanced concept PFD |
| 2026-12-17 | all | scaffold from cheme init (core 1.17.0) | start of the entry (#1486) |
