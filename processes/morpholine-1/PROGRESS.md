# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-24 | process/flowsheet.yaml, DESIGN.md D-004, scripts/balance.py, process.yaml, README.md, tests | the reactor's ammonia and hydrogen ratios marked ASSUMED (values unchanged); the methane in the purge stated apart from the purge's mass | review of #1437: US 4,739,051 A gives no time unit for its gas circulation |
| 2026-12-24 | lca/, process.yaml, README.md, DESIGN.md, equipment/, design basis, narrative; library chemicals, coverage, benchmarks, issue forms, tests | preliminary gate-to-gate LCI (diethylene glycol, ammonia and hydrogen linked to ethylene-glycol-1, ammonia-1 and hydrogen-1), the manifest, D-001 to D-012 with the source register, ASSUMED list, limits and open inputs | concept deliverables (#1437), clean-room build from open sources |
| 2026-12-24 | process/simulation.yaml | the gas side of the loop in DWSIM (Peng-Robinson): K-101, E-102 cold side, E-101 (D-012) | independent check of scripts/balance.py |
| 2026-12-24 | scripts/columns.py | stage-by-stage water column (NRTL), minimum refluxes of C-101 to C-103, check against CN 102002019 A (D-007, D-008) | the splits and refluxes need a calculated basis |
| 2026-12-24 | process/, scripts/balance.py | materials, six reactions, catalyst, flowsheet with two design specifications and two tears, duties and temperatures by the script | US 4,739,051 A's route (D-001 to D-009) |
| 2026-12-24 | all | scaffold as the sibling folders (core 1.17.0) | start of the case |
