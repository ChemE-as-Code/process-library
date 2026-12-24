# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-03 | lca/, process.yaml, README.md, DESIGN.md, PROGRESS.md; library files: chemicals/chemicals.yaml, lci/mappings.yaml, benchmarks/refining.yaml, coverage.yaml, docs/coverage.md, docs/registry.md, REFERENCE.md, tests/test_registry_coverage.py; hydrotreating-1 and hydrocracking-1 lca/mappings.yaml | preliminary gate-to-gate LCI from the flowsheet with energy allocation (reformate, net gas as the new grade hydrogen/reformer-net-gas, LPG, off-gas), fired heat linked to natural-gas heat, naphtha, tetrachloroethylene and catalyst gaps; the Tier 1 dataset kept (superseded) while btx-1 links it; manifest, README, DESIGN D-001 to D-011 and L-1 to L-6; benchmarks bound to the Tier 2 dataset (BREF electricity and fuel ranges now references); coverage tier 2; tetrachloroethylene added to the registry; stale "counted as pure H2" texts in two consumers' mappings | concept deliverables (#637) |
| 2026-12-03 | process/, scripts/balance.py, equipment/equipment-list.yaml, plant.yaml | CCR flowsheet on lumped naphtha (SRC-1), four stacked reactors with heaters, regenerator with coke burn and oxychlorination, separator, recycle and net gas compressors, recontacting, stabiliser; two design specifications, one tear; reactor temperatures and duties from the script; BFD/PFD | Tier 2 upgrade of the Tier 1 entry (#637) |
| 2026-12-03 | all | scaffold from cheme init (core 1.13.0) around the Tier 1 manifest | start of the upgrade |
