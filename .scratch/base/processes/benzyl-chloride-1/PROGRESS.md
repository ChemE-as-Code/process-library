# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-03 | scripts/balance.py, process/flowsheet.yaml, DESIGN.md, README.md, process.yaml, lca/, tests | review of PR #593: the HCl heat of solution from the NBS tables (-61.56 kJ/mol at 4.30 mol water, SRC-9, read), Q3 548.3 kW, cooling water 0.839 kWh/kg; D-004 quantifies the wt%/mol% reading of the chlorination depth; README points to the hazards (D-011) | review findings 1-3 |
| 2026-12-02 | lca/, process.yaml, README.md, DESIGN.md, equipment/, tests | preliminary gate-to-gate LCI (toluene to btx-1, chlorine to chlor-alkali-1, LP steam as heat, absorber water as deionised water), the co-products' allocation (crude benzal chloride by mass, hydrochloric acid 0, D-009), the Atlas manifest, the public README, D-001 to D-012 with the core features used and limits L-1 to L-5, the equipment list, the folder's tests | concept deliverables (#590) |
| 2026-12-02 | process/flowsheet.yaml, scripts/balance.py | energy streams: R-101's cooling written by propagate with the lamps' power, the vent condenser, the absorber, the columns' reboilers and condensers at 1.3 x Underwood's minimum reflux and the pumps from the script (D-008) | the duties core does not calculate |
| 2026-12-02 | process/ | materials, the three series chlorinations, the flowsheet: three design specifications (30 kt/a, the crude's 45 wt% benzyl chloride of CN 107473931 A, 32 wt% acid), the recycle toluene's tear, the selectivity model and four component separators (D-003 to D-007) | the continuous photochlorination route (SRC-2 to SRC-5) |
| 2026-12-02 | all | scaffold from cheme init (core 1.13.0) | start of the case |
