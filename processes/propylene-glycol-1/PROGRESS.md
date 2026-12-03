# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-03 | scripts/balance.py, process/flowsheet.yaml (Q2, Q3), DESIGN.md D-004, D-005, D-008, D-009, D-012, README.md, process.yaml, lca/, equipment list, ../../tests/test_propylene_glycol_1.py | review of PR #679: the evaporator's steam on MP steam's latent heat (1946 kJ/kg, not water's 2189): 4.74 -> 4.47 GJ/t; the Wikipedia cross-check at its implied 16 mol/mol (fits r about 1.4); the Argonne gap 2.4 to 2.9 times; propylene oxide's catalysed polymerisation added to the hazards | review findings 1 to 4 |
| 2026-12-03 | library files: chemicals/chemicals.yaml, coverage.yaml, docs/coverage.md, REFERENCE.md, benchmarks/oxygenates.yaml; ../../tests/test_propylene_glycol_1.py | registry entries propylene-glycol, dipropylene-glycol, tripropylene-glycol; coverage rank 152, 151 after the batch 9 integration (tier 2); three KPIs (propylene oxide bound to US 2,623,909 A, steam and electricity without an open reference); the folder's tests | shared rows (coverage rank 151) |
| 2026-12-03 | lca/, process.yaml, README.md, DESIGN.md, PROGRESS.md, equipment/ | preliminary gate-to-gate LCI from the flowsheet (propylene oxide linked to propylene-oxide-1, mass allocation MPG/DPG/TPG, the residue a gap, the steam's range in the system boundary); Atlas manifest and public README; D-001 to D-012, core limits L-1 to L-5 | concept deliverables |
| 2026-12-03 | process/, scripts/balance.py, equipment/equipment-list.yaml, plant.yaml | flowsheet of the non-catalytic hydration at 15 mol water per mol, adiabatic hydrator, four-effect evaporator, drying column, MPG/DPG/TPG vacuum columns; two design specifications, one tear; glycol split, temperatures and duties from the script (modified UNIFAC, steam economy after the FDM BREF); BFD/PFD | new Tier 2 concept entry |
| 2026-12-03 | all | scaffold from cheme init (core 1.13.0) | start of the entry |
