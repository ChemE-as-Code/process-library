# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-03 | library shared files (coverage.yaml, docs/coverage.md, REFERENCE.md, benchmarks/iron-steel.yaml, chemicals/chemicals.yaml notes, tests) | coverage tier 1 -> 2 at rank 11; the REFERENCE row and counts; the benchmark binding moved to the Tier 2 dataset with six KPIs; the registry-coverage exceptions of the Tier 1 keys removed; lime-1's consumer note amended | issue #659 |
| 2026-12-03 | DESIGN.md, README.md, process.yaml | source register SRC-1..7, decisions D-001..D-016 (route, boundary, compositions, sinter, blast furnace, process gases, converter, stoves, power plant, carbon, LCI, allocation, benchmarks, Tier 1 vs Tier 2, hazards), core limits L-1..L-5, open inputs; manifest at concept, Tier 2 | record the route, the balances and what core could not do |
| 2026-12-03 | lca/ | lca.yaml (BREF emission estimates of the sinter stack, cast house, stoves and steel plant; exclusions; cut-offs; exergy shares for the exported electricity) and mappings (asu-1, lime-1, shared coke, limestone, natural gas); dataset.yaml and the other outputs written by cheme; the Tier 1 dataset lca/datasets/iron-steel-bf-bof-integrated.yaml removed | the LCI from the flowsheet replaces the Tier 1 inventory |
| 2026-12-03 | process/, scripts/balance.py, plant.yaml, checks/ | design basis, materials (19 components), reactions (17), flowsheet (6 blocks, 19 steps, 23 design specifications), simulation.yaml (adiabatic reacting steps), balance script for the stoves, the power plant, the energy checks and the allocation shares; BFD/PFD built | balanced concept PFD of the works |
| 2026-12-03 | all | scaffold from cheme init (core v1.13.0) into the Tier 1 folder | start of the upgrade (#659) |
