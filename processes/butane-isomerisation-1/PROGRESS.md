# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-17 | library files: coverage.yaml, docs/coverage.md, REFERENCE.md, markets/isobutane.yaml, tests/test_markets.py, benchmarks/refining.yaml | coverage rank 192 with its docs row, the REFERENCE row, butane-isomerisation-1 as a supplier of the isobutane market (share ASSUMED), the KPIs butane-isomerisation-steam-heat and butane-isomerisation-electricity bound to the dataset with node P11's values as references | shared rows of the entry (#1889) |
| 2026-12-17 | lca/, process.yaml, NOTICE.md, README.md, DESIGN.md, equipment/, process/design-basis.yaml, plant.yaml, checks/checks.yaml | preliminary gate-to-gate LCI (n-butane to the shared background, hydrogen `atlas: false`), the Atlas manifest, the CC BY 4.0 notice of the Port of Rotterdam dataset, the public README, D-001 to D-011 with the deviations from node P11, the core features used and limits L-1 to L-3, the equipment list, BFD and PFD declared and built | concept deliverables (#1889) |
| 2026-12-17 | process/flowsheet.yaml, scripts/balance.py | energy streams Q1 to Q8, P1 to P4 and the temperatures of S2, S4, S5, S8, S12, S16, S18 from a Peng-Robinson shortcut script; the equilibrium cross-check (84 % approach) and node P11's utilities as comparison (D-004, D-008) | the duties core does not calculate |
| 2026-12-17 | process/ | materials with ideal-gas data (entropies of the butanes from Chen et al. 1975), five reactions (isomerisation, two cracking, promoter hydrogenolysis, neutralisation), the flowsheet: deisobutaniser, reactors as a conversion step, stabiliser and scrubber as component splits, two design specifications, one tear (D-002 to D-007) | node P11 of the Port of Rotterdam dataset and the open UOP patents (SRC-1 to SRC-6) |
| 2026-12-17 | all | scaffold from cheme init (core 1.17.0) | start of the case (#1889) |
