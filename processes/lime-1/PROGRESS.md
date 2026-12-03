# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-03 | library shared files (coverage.yaml, docs/coverage.md, REFERENCE.md, benchmarks/cement-lime.yaml), the eight consumers' lca/mappings.yaml, iron-steel-1 and cement-clinker-1 READMEs, cement-clinker-1's dataset text, titanium-dioxide-1 DESIGN.md, lactic-acid-1's stale LCA outputs, tests/test_lime_1.py | coverage tier 0/1 -> 2 at rank 40; the REFERENCE row and counts; the benchmark binding moved to the new dataset id and keys, a fuel heat KPI added; consumers re-linked to lca/dataset.yaml with product:quicklime and the CaO-content caveat; stale statements about lime-1 corrected; the entry's own test | issue #618 |
| 2026-12-03 | DESIGN.md, README.md, process.yaml | source register SRC-1..8, decisions D-001..D-014 (route, capacity, the cycle as one box, stone, process and fuel CO2, calcination degree, kiln energy balance, dust, screening, electricity, LCI, Tier 1 vs Tier 2, hazards, consumers), core limits L-1..L-4 (core#412 opened), open inputs; manifest at concept, Tier 2 | record the route, the balances and what core could not do |
| 2026-12-03 | lca/ | lca.yaml (mass allocation with the by-product lime, NOx/SO2/CO estimate, exclusions, refractory) and mappings (limestone, natural gas); dataset.yaml and the other outputs written by cheme; the Tier 1 dataset lca/datasets/quicklime-pfrk-natural-gas.yaml removed | the LCI from the flowsheet replaces the Tier 1 inventory |
| 2026-12-03 | process/, scripts/balance.py, equipment/, plant.yaml, checks/ | design basis, materials (14 components, CO2 split into process and fuel), reactions, flowsheet (3 blocks, 5 steps, 2 design specifications), furnaces.yaml written by the balance script and closed by cheme process furnace, BFD/PFD built; equipment list as far as the PFD; the assumptions gate on grep as the other entries | balanced concept PFD of the PFRK lime plant |
| 2026-12-03 | all | scaffold from cheme init (core v1.13.0) into the Tier 1 folder | start of the upgrade (#618) |
