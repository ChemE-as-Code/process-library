# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-10 | plant formats, process/flowsheet.yaml, scripts/balance.py, DESIGN.md (D-007, D-008, SRC-9), lca/, chemicals | review fixes: main merged and `cheme migrate --to plant-formats --write` (pac/, plant.pac.yaml, design basis, equipment list); C-302's head at 425 K, where TMP's vapour pressure is the 0.4 kPa(a) (Q15 1382.1, Q17 232.3 kW; HP steam 0.28 kWh/kg); LCI rewritten and all files LF; registry blocks one blank line apart | independent review of #1420 |
| 2026-12-10 | lca/, process.yaml, README.md, DESIGN.md (D-010, D-011), equipment/, benchmarks, coverage, registry, tests | preliminary gate-to-gate LCI (formalin to formaldehyde-1, caustic soda to chlor-alkali-1, formic acid to formic-acid-1, steam as heat; mass allocation with sodium formate; n-butyraldehyde and ethyl acetate gaps), reactor-hazard screen, the Atlas manifest, the public README, the equipment list, two benchmark KPIs, the coverage entry (rank 152), five registry chemicals, the folder's tests | concept deliverables (#1420) |
| 2026-12-10 | process/flowsheet.yaml, scripts/balance.py, process/simulation.yaml | energy streams: MP steam to C-101 and C-301, C-101's overhead to E-102, C-203 and the crystalliser, LP steam to C-202, HP steam to C-302, condensers and coolers to cooling water, power allowances; adiabatic R-101 checked against the patent's 58 C (D-008) | the duties core does not calculate (L-2) |
| 2026-12-10 | process/ | materials, the four reactions, the flowsheet: seven design specifications (product rate, formaldehyde and caustic ratios, formaldehyde strength, acid, wash water, solvent ratio), three tears, nine component separators (D-003 to D-009); BFD and PFD built | Celanese's route of US 3 183 274 A (SRC-1), open sources only |
| 2026-12-10 | all | scaffold from cheme init (core 1.14.0) and the library template | start of the case (#1420) |
