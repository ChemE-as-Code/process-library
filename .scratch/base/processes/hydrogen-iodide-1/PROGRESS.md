# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-02 | coverage (library coverage.yaml, docs/coverage.md), benchmarks, REFERENCE.md, tests | coverage rank 107 kept, tier 0 -> 2; the HI benchmarks rebound to the flowsheet dataset (per kg); the folder's tests | shared rows of the upgrade (#149) |
| 2026-12-02 | lca/, process.yaml, README.md, DESIGN.md | preliminary gate-to-gate LCI from the flowsheet replaces the Tier 0 dataset (removed); iodine, hydrogen and caustic linked to library producers; SRC-1 to SRC-6, D-001 to D-011 (D-010 compares with Tier 0), L-1 to L-5 | Tier 0 -> Tier 2 (#149) |
| 2026-12-02 | process/, scripts/balance.py, equipment list, design basis | materials, reaction with the NIST-JANAF equilibrium constant, catalyst, flowsheet (melter, vaporiser, feed/effluent exchanger, equilibrium reactor, iodine traps, compressor, refrigerated flash, HI column, purge scrubber; tear S6, specs rate, ratio, purge, caustic); duties by hand balance; BFD and PFD built | the layout of US 11 554 956 B2 |
| 2026-12-02 | all | engineering project scaffolded into the Tier 0 folder (cheme init, core 1.13.0) | start of the concept upgrade |
