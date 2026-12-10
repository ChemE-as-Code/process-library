# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-10 | lca/, process.yaml, README.md, DESIGN.md, equipment/, chemicals, coverage, benchmarks, tests | preliminary gate-to-gate LCI (propylene to propylene-pdh-1, chlorine to chlor-alkali-1, LP steam as heat, absorber water as deionised water), the co-products' allocation (crude dichlorides by mass, hydrochloric acid 0, D-009), the Atlas manifest, the public README, D-001 to D-012 with the core features used and limits L-1 to L-5, the equipment list, registry entries (allyl-chloride, 1-3-dichloropropene), coverage rank 152, two benchmark KPIs, the folder's tests | concept deliverables (#1428) |
| 2026-12-10 | process/flowsheet.yaml, process/simulation.yaml, scripts/balance.py | energy streams: the feed-effluent exchanger, effluent cooler, prefractionator with refrigeration, absorber, chiller-dryer, compressor, columns and pumps from the script; the adiabatic reactor's energy check (793 K computed, 778 K given) | the duties core does not calculate (D-005 to D-008) |
| 2026-12-10 | process/ | materials, the six chlorination reactions, the flowsheet: three design specifications (US 6 011 186 A's propene : chlorine 4.2, 10 mol% propane in the recycle, 32 wt% acid), the recycle propylene's tear, the selectivity model and six component separators (D-003 to D-007) | the high-temperature chlorination route (SRC-1 to SRC-5) |
| 2026-12-10 | all | scaffold from cheme init (core 1.14.0, pin 067587fa) | start of the case |
