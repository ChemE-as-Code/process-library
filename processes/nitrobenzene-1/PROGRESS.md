# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-16 | process/simulation.yaml, process/simulation-run.json, process/flowsheet.yaml, BFD/PFD, lca/, DESIGN.md | DWSIM (Peng-Robinson) models the stripping block DIS (E-104, C-101 shortcut column, V-103 split, E-105); NIT and WASH excluded (electrolyte, D-012); converged, no value written (all protected), deviations of the hand balance listed in D-012 (reboiler +22 %); P3 moved from C-101 to M-201; BFD/PFD, LCA files rebuilt with core 1.17 | enrich with DWSIM where the route allows |
| 2026-12-02 | scripts/balance.py, process/flowsheet.yaml, DESIGN.md, README.md, process.yaml, lca/, equipment/, coverage; aniline-1, 4-aminophenol-1, paracetamol-1 | review of PR #582: the heat of desorption of water from the acid from Zeleznik (1991) Table 7, 10.9 kJ/mol (was ASSUMED 10), so Q1 5.14 MW (0.152 kWh/kg); the flash at 10 kPa(a), the water over 70.8 wt% acid at 373 K from the same table (was 8 kPa); the LCA rewritten after the last edit; the consumers' texts name their library producers; coverage rank 142 | review findings 1-5 |
| 2026-12-02 | lca/, process.yaml, README.md, DESIGN.md, equipment/, benchmarks, coverage, consumers' mappings | preliminary gate-to-gate LCI (benzene to btx-1, nitric acid to nitric-acid-1, sulfuric acid to sulfuric-acid-1, caustic to chlor-alkali-1, steam as heat), the Atlas manifest, the public README, D-001 to D-011 with the core features used and limits L-1 to L-4, the equipment list; aniline-1 and 4-aminophenol-1 linked to this producer, paracetamol-1 to 4-aminophenol-1 | concept deliverables (#578) |
| 2026-12-02 | process/flowsheet.yaml, scripts/balance.py | energy streams Q1 to Q7 and P1 to P3 and the temperatures of the mixers, the adiabatic nitrator and the washes from the script: the flash needs 5.06 MW of LP steam beyond the nitration's heat (D-009) | the duties core does not calculate |
| 2026-12-02 | process/ | materials, four reactions on the nitric acid (by-products after US 7 763 759 B2), the flowsheet: four design specifications (rate, benzene excess, mixed acid, caustic), two tears (circulating acid, recycle benzene), seven component separators (D-003 to D-008) | the adiabatic route of the open patents |
| 2026-12-02 | all | scaffold from cheme init (core 1.13.0) | start of the case |
