# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-02 | DESIGN.md D-004, D-009, O-4, SRC-1; README.md; benchmarks; coverage | review of PR #581: the patent's Examples 1 and 2 differ by catalyst age, not heat recovery, and count steam only; the 3 MJ/kg bound is claim 8; the 99.6 % phenol yield marked optimistic (about 99.3 to 99.5 % with the unmodelled by-products); coverage rank 141 | review findings (#581) |
| 2026-12-02 | lca/, process.yaml, README.md, DESIGN.md, equipment/, tests, benchmarks, coverage, caprolactam-1 | preliminary gate-to-gate LCI (phenol to acetone-1, hydrogen to hydrogen-1, steam as heat), the Atlas manifest, the public README, D-001 to D-011 with the core features used and limits L-1 to L-5, the equipment list, two benchmark KPIs, caprolactam-1's cyclohexanone linked here | concept deliverables (#576) |
| 2026-12-02 | process/flowsheet.yaml, scripts/balance.py, scripts/flash_splits.py | energy streams: R-101's steam to the evaporator and C-202 (Q1 by propagate through `energy_port`), the condensers, reboilers, evaporators and drives from the script; the drums' splits from a Raoult flash (D-005, D-009) | the duties core does not calculate |
| 2026-12-02 | process/ | materials with ideal-gas data, the four reactions, the flowsheet: three design specifications, three tears, seven component separators (D-003 to D-007) | the Cap III/DSM route (SRC-1, SRC-5) |
| 2026-12-02 | all | scaffold from cheme init (core 1.13.0) | start of the case |
