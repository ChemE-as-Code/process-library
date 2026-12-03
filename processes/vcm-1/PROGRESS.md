# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-03 | library shared files (coverage.yaml, docs/coverage.md, REFERENCE.md, benchmarks/chlorinated-organics.yaml, processes/pvc-1 mappings, DESIGN.md and PROGRESS.md, tests/test_vcm_1.py) | coverage tier 1 -> 2 at rank 25; the REFERENCE row and counts; the benchmark binding moved to the new dataset id and keys, a chlorine KPI added, the residue KPI unbound (residues incinerated inside); pvc-1's feed:VCMF re-linked to the Tier 2 dataset; the entry's own test | issue #603 |
| 2026-12-03 | DESIGN.md, README.md, process.yaml | source register SRC-1..8, decisions D-001..D-014 (route with rejected variants, oxychlorination after US 6 180 841 B1 Example 3, cracking, HCl and chlorine balance, heat integration without steam import, hazards, incineration, LCI, Tier 1 vs Tier 2, consumers), core limits L-1..L-4 (core#336 fixed upstream, core#409 opened), open inputs; manifest at concept, Tier 2 | record the route, the balances and what core could not do |
| 2026-12-03 | lca/ | lca.yaml (furnace NOx/CO/CH4 estimates, the catalyst as a consumable with hazardous disposal, exclusions and cut-offs) and mappings (ethylene-1, chlor-alkali-1 for chlorine and caustic, asu-1 GOX, natural gas); dataset.yaml and the other outputs written by cheme; the Tier 1 dataset lca/datasets/vcm-balanced-oxygen.yaml removed | the LCI from the flowsheet replaces the Tier 1 inventory |
| 2026-12-03 | process/, scripts/balance.py, equipment/, plant.yaml, checks/ | design basis, materials (18 components), reactions, flowsheet (5 blocks, 25 steps, 8 design specifications, 3 tears), simulation.yaml (two adiabatic steps), balance script for the duties, the furnace fuel and the mixers' temperatures, BFD/PFD built; equipment list as far as the PFD; the assumptions gate on grep as the other entries | balanced concept PFD of the EDC/VCM unit |
| 2026-12-03 | all | scaffold from cheme init (core v1.13.0) into the Tier 1 folder | start of the upgrade (#603) |
