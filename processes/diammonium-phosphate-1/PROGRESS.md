# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-17 | chemicals/chemicals.yaml, markets/diammonium-hydrogen-phosphate.yaml, benchmarks/fertilizers.yaml, coverage.yaml, docs/coverage.md, tests/test_markets.py (library) | grade `diammonium-hydrogen-phosphate/fertilizer-granular` (18-46-0), GLO market with this plant as supplier, five DAP KPIs (drying fuel, electricity, NH3, F and dust to air) with the dataset binding, coverage rank 192 (provisional) | D-013, D-014 |
| 2026-12-17 | lca/ (lca.yaml, mappings.yaml, generated files) | preliminary gate-to-gate LCI per kg of granules (`cheme assess lca --write`); links to phosphoric-acid-1 (MGA) and ammonia-1 (NH3); air heater NOx/CO, fugitive ammonia and coating declared as gaps | D-011 |
| 2026-12-17 | scripts/balance.py, process/flowsheet.yaml, process/simulation.yaml | balance script (pre-neutraliser, granulation loop, dryer, cooler, scrubbers, fan) with closed mass, component and element balances; every stream value cited from it; `check_balance_scripts.py --strict` passes | D-003 to D-010 |
| 2026-12-17 | process/, plant.yaml, DESIGN.md, process.yaml | design basis, materials, reactions, flowsheet (3 blocks, 13 steps), BFD and PFD built, narrative, decisions D-001 to D-014 with the source register and open items | issue #1641, open sources (AP-42 8.5.3, EFMA booklet 8, BREF LVIC-AAF, US 4,619,684 A, US 4,758,261 A, US 6,241,796 B1) |
| 2026-12-17 | all | scaffold from `cheme init` (cheme-as-code 1.17.0) | start of the case |
