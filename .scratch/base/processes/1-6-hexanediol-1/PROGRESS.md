# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-10 | lca/, process.yaml, README.md, DESIGN.md, equipment/, ../../chemicals, ../../coverage.yaml, ../../benchmarks | preliminary gate-to-gate LCI (adipic acid to adipic-acid-1, methanol to methanol-1, hydrogen to hydrogen-1, the steam as heat; the purge, the light ends and the residue gaps), the Atlas manifest, the public README, D-001 to D-010 with the core features used and limits L-1 to L-6, the equipment list; registry entry hexane-1-6-diol, coverage rank 152, two KPIs | concept deliverables (#1423) |
| 2026-12-10 | process/flowsheet.yaml, process/simulation.yaml, scripts/balance.py | energy streams: LP steam to R-101, C-101 and C-102, MP steam to C-103 and C-301, HP steam to E-202, C-302 and C-303, the feed/effluent exchanger E-201, the condensers and coolers, the compressors and pumps; the outlet temperatures of the dissolver, pumps, compressors and the adiabatic R-201; the dew-point check and the thermal screening of R-201 (D-005, D-008, D-009) | the duties core does not calculate (L-2) |
| 2026-12-10 | process/ | materials, the eight reactions, the flowsheet: three design specifications (product rate, methanol ratio, fresh hydrogen), four tears, seven component separators (D-003 to D-007); BFD and PFD built | BASF's US 8 124 815 B2 and US 6 008 418 A (SRC-1, SRC-2) |
| 2026-12-10 | DESIGN.md D-001 | route chosen: adipic acid via DMA, gas-phase hydrogenation; the cyclohexane-oxidation acid route rejected (no open feed composition, no library producer) | the issue's choice of the better-sourced base case |
| 2026-12-10 | all | scaffold from cheme init (core 1.14.0) | start of the case (#1423) |
