# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-27 | scripts/monohydrate_balance.py, flowsheet P1, lca/, DESIGN.md D-008, D-011, D-013, benchmarks, tests | electricity as the sum of 13 loads and auxiliaries, 32.6 kWh/t in place of the US sector's 111.1, which stays as a comparison; energy total 4.88 GJ/t (was 5.17) | review of the pull request: the sector average includes mines and other products (#1530) |
| 2026-12-25 | library chemicals, coverage, markets, benchmarks, REFERENCE.md, docs, issue forms, tests | trona, dense soda ash and the two wastes in the registry; the natural route of the GLO, US, CN and KE soda ash markets; three KPIs; tests/test_soda_ash_trona_1.py | shared entries of the new process (#1530) |
| 2026-12-25 | lca/, process.yaml, README.md, DESIGN.md | preliminary LCI, manifest, source register, D-001 to D-012, limits and open items | concept deliverables (#1530) |
| 2026-12-25 | process/, equipment/, piping/, scripts/monohydrate_balance.py | heat and material balance, flowsheet of 11 steps written from it, reactions, design basis, narrative, equipment and line lists, BFD and PFD | the monohydrate process on dry-mined trona (D-001 to D-009) |
| 2026-12-25 | all | scaffold from cheme init (core 1.17.0, pin b20bbcc) | start of the entry (#1530) |
