# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-02 | lca/dataset.yaml, lca/manifest.json, DESIGN.md D-004 and SRC-4, process/reactions.yaml | LCA outputs rewritten as the last step (they were stale after process.yaml changed); the heat of reaction's band of about +/-10 % stated (-50 kJ/mol with the liquid anhydride built from its solid) and SRC-4 marked as not opened | PR #586 review (blocker and two notes) |
| 2026-12-02 | library shared files (coverage.yaml, docs/coverage.md, REFERENCE.md, benchmarks/nitrogen-organics.yaml, processes/phthalic-anhydride-1/DESIGN.md, tests/test_phthalimide_1.py) | coverage tier 0 -> 2 at rank 110; the REFERENCE row; the benchmark binding moved to the new dataset id and keys; phthalic-anhydride-1's note on its consumer updated; the entry's own test | issue #161 |
| 2026-12-02 | DESIGN.md, README.md, process.yaml | source register SRC-1..10, decisions D-001..D-013 (route kept with rejected variants, Example 2 basis, receiver check, recovery, two oil circuits, hazards, LCI, Tier 0 vs Tier 2), core limits L-1..L-4, open inputs; manifest at concept, Tier 2 | record the route, the energy concept and what core could not do |
| 2026-12-02 | lca/ | lca.yaml and mappings (anhydride to phthalic-anhydride-1, ammonia to ammonia-1, hot oil as heat from natural gas, LP steam as heat); dataset.yaml and the other outputs written by cheme; the Tier 0 dataset lca/datasets/phthalimide-pa-ammonia-continuous.yaml removed | the LCI from the flowsheet replaces the Tier 0 screening |
| 2026-12-02 | process/, scripts/balance.py, equipment/, plant.yaml, checks/ | design basis, materials, reaction IMID (US 4,419,519 Example 2), flowsheet (4 blocks, 13 steps, one design specification), balance script for the duties core does not write, BFD/PFD built; equipment list as far as the PFD; the assumptions gate on grep as the other entries | balanced concept PFD of the tube-reactor route |
| 2026-12-02 | all | scaffold from cheme init (core v1.13.0) into the Tier 0 folder | start of the upgrade (#161) |
