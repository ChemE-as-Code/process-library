# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-17 | library files: chemicals/chemicals.yaml, markets/propylene-glycol-methyl-ether.yaml, tests/test_markets.py, benchmarks/oxygenates.yaml, coverage.yaml, docs/coverage.md | registry entries propylene-glycol-methyl-ether, 2-methoxy-1-propanol, dipropylene-glycol-methyl-ether, tripropylene-glycol-methyl-ether; GLO market with this plant as the only supplier; three KPIs (propylene oxide and steam bound to the Rotterdam node and FVO 3206, electricity to the node) with the dataset binding; coverage rank 192 | shared rows of a new entry (#1888) |
| 2026-12-17 | lca/, process.yaml, README.md, DESIGN.md, NOTICE.md, process/narrative.md, process/simulation.yaml | preliminary gate-to-gate LCI (propylene oxide, methanol and the catalyst solution linked, steam as heat, the three wastes to incineration, mass allocation PGME/DPGME); Atlas manifest, D-001 to D-010, limits L-1 and L-2, open items, the CC BY 4.0 notice of the Rotterdam dataset; R101 declared adiabatic | concept deliverables |
| 2026-12-17 | process/, scripts/balance.py, equipment/equipment-list.yaml, plant.yaml, BFD/PFD | flowsheet of the sodium methoxide catalysed reaction at 6.1 mol methanol per mol oxide with the Rotterdam node's split, methanol column and recycle with a purge, PGME, isomer-cut and DPGME vacuum columns; three design specifications, one tear; temperatures and duties from the script (modified UNIFAC, Lee-Kesler refitted to Tb, PGME latent heat anchored to NIST) | new Tier 2 concept entry (#1888, Rotterdam node P3, #1887) |
| 2026-12-17 | all | scaffold from cheme init (core 1.17.0) | start of the entry |
