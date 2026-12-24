# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-03 | library files: chemicals/chemicals.yaml (polycarbonate, dichloromethane, triethylamine), docs/registry.md, tests/test_registry.py, coverage.yaml (rank 149, 150 after the batch 9 integration; feeds of bisphenol-a, phosgene, chlor-alkali, cumene-phenol), docs/coverage.md, REFERENCE.md, benchmarks/polymers.yaml, tests/test_polycarbonate_1.py, processes/bisphenol-a-1 (DESIGN.md, README.md) | registry entries, the coverage row, the KPIs (heat, electricity, process water out of range with reasons; bisphenol A without an open reference), the entry's tests; bisphenol-a-1's stale "no consumer" text | shared rows and the producer's consumer (#669) |
| 2026-12-03 | lca/, process.yaml, README.md, DESIGN.md, equipment/ | preliminary gate-to-gate LCI from the flowsheet (bisphenol A, phosgene, caustic soda, phenol, hydrochloric acid, demineralised water and nitrogen linked; dichloromethane and triethylamine gaps); the Atlas manifest, the public README, D-001 to D-010, the core features used and limits L-1 to L-6, the equipment list | concept deliverables (#669) |
| 2026-12-03 | process/flowsheet.yaml, process/simulation.yaml, scripts/balance.py | energy streams: the reactors' duties from core's conversion steps; the evaporators, condensers, extruder, pelletiser, stripper and drives from the script; the acid wash and brine neutralisation adiabatic | the duties core does not calculate (D-008) |
| 2026-12-03 | process/ | materials with the polymer per repeat unit and two end pseudo-components, seven reactions, the flowsheet after US 6 613 868 B2, US 8 106 144 B2, US 9 828 464 B2 and the MIDDEN report: four blocks, 18 steps, three design specifications, two tears (D-003 to D-007) | new Tier 2 entry (#669) |
| 2026-12-03 | all | scaffold from cheme init (core 1.13.0) | start of the entry |
