# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
| 2026-12-27 | DESIGN.md D-017, scripts/c203_vle.py, process tests | Retain 40 % cyclohexanone overhead and 1517 kg/h sizing basis | Binary predictions support the split pending measured VLE (#1950) |
|---|---|---|---|
| 2026-12-16 | process/simulation.yaml, simulation-run.json, materials.yaml, DESIGN.md D-012 to D-015, design-basis.yaml, equipment list, pac/ | DWSIM 9.0.5 (Peng-Robinson, CHCH user-defined) cross-check of the balance, core ADR 0113: fills nothing; C-201, C-202, V-101, R-101 excluded; C-204 infeasible at the assumed reflux 1 (DWSIM minimum 1.669, unsettled: an independent Underwood gives 0.13); C-202 probe minimum reflux 8.83 against 2; C-203 azeotrope share, D-101 water and C-204 bottoms temperature differences; plant not final | second-simulator check, open questions recorded |
| 2026-12-02 | DESIGN.md D-004, D-009, O-4, SRC-1; README.md; benchmarks; coverage | review of PR #581: the patent's Examples 1 and 2 differ by catalyst age, not heat recovery, and count steam only; the 3 MJ/kg bound is claim 8; the 99.6 % phenol yield marked optimistic (about 99.3 to 99.5 % with the unmodelled by-products); coverage rank 141 | review findings (#581) |
| 2026-12-02 | lca/, process.yaml, README.md, DESIGN.md, equipment/, tests, benchmarks, coverage, caprolactam-1 | preliminary gate-to-gate LCI (phenol to acetone-1, hydrogen to hydrogen-1, steam as heat), the Atlas manifest, the public README, D-001 to D-011 with the core features used and limits L-1 to L-5, the equipment list, two benchmark KPIs, caprolactam-1's cyclohexanone linked here | concept deliverables (#576) |
| 2026-12-02 | process/flowsheet.yaml, scripts/balance.py, scripts/flash_splits.py | energy streams: R-101's steam to the evaporator and C-202 (Q1 by propagate through `energy_port`), the condensers, reboilers, evaporators and drives from the script; the drums' splits from a Raoult flash (D-005, D-009) | the duties core does not calculate |
| 2026-12-02 | process/ | materials with ideal-gas data, the four reactions, the flowsheet: three design specifications, three tears, seven component separators (D-003 to D-007) | the Cap III/DSM route (SRC-1, SRC-5) |
| 2026-12-02 | all | scaffold from cheme init (core 1.13.0) | start of the case |
