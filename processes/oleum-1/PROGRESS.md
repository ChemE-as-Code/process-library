# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-17 | caprolactam-1 and hydrogen-fluoride-1 lca/mappings.yaml (library) | Atlas links: caprolactam-1 feed OLEF to product OLEUM (kg for kg, same 32 wt%), hydrogen-fluoride-1 feed OLEUM to product SO3L (kg for kg, its free SO3 only); strict LCI build green | D-013 |
| 2026-12-17 | chemicals/chemicals.yaml, markets/oleum.yaml, benchmarks/sulfuric-acid.yaml, coverage.yaml (library) | grade oleum/free-so3-32; GLO production mix with oleum-1 at 1.0 (ASSUMED); two KPIs without an open reference; coverage rank 192 (provisional) | D-003, D-013, D-014, I-08 |
| 2026-12-17 | lca/ (lca.yaml, mappings.yaml, generated files) | preliminary gate-to-gate LCI per kg of oleum, mass allocation with the SO3-content sensitivity (`cheme assess lca --write`) | D-013 |
| 2026-12-17 | scripts/balance.py, process/flowsheet.yaml, process/simulation.yaml | balance script (mass, element and energy closed; desorption enthalpy by Clausius-Clapeyron from open data; tower driving forces checked), cited by every flowsheet value (ADR 0027) | D-004 to D-010 |
| 2026-12-17 | process/, plant.yaml, process.yaml, DESIGN.md, README.md | design basis, materials, reactions, flowsheet (2 blocks, 11 steps), BFD and PFD built, narrative, decisions D-001 to D-014 with the source register | issue #1686, open sources (BREF LVIC-AAF, US 9,849,419 B2, EP 0189285 A2, DE 10 2005 032 797 A1, CN 101381075 A, Veolia bulletin, NBS tables) |
| 2026-12-17 | all | scaffold from `cheme init` (cheme-as-code 1.17.0) | start of the case |
