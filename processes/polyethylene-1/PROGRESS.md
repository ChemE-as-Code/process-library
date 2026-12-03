# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-03 | library files: coverage.yaml (rank 15 tier 1 -> 2), docs/coverage.md, REFERENCE.md, benchmarks/polyolefins.yaml, processes/bio-ethylene-1/README.md, tests/test_polyethylene_1.py | the HDPE KPIs on the new dataset and keys (monomer inside the BREF's range; direct energy, VOC, electricity and steam out of range with reasons; electricity and steam KPIs added); bio-ethylene-1's stale sentence on polyethylene | shared rows (#614) |
| 2026-12-03 | lca/, process.yaml, README.md, DESIGN.md | preliminary gate-to-gate LCI from the flowsheet (ethylene, nitrogen and pellet water linked; hydrogen the shared background; 1-butene, isobutane and the polymer waste's incineration gaps), the Tier 1 dataset lca/datasets/hdpe-low-pressure-eu-average.yaml removed; the Atlas manifest, the public README, D-001 to D-011, the core features used and limits L-1 to L-6 | concept deliverables (#614) |
| 2026-12-03 | process/, scripts/balance.py, equipment/equipment-list.yaml | materials with the polymer per structural unit and its chain-end hydrogen, nine reactions, the flowsheet after the POL BREF: four blocks, 17 steps, four design specifications, one tear; the loop's duty from core, the other duties, drives and temperatures from the script | Tier 2 upgrade of the Tier 1 entry (#614) |
| 2026-12-03 | all | scaffold from cheme init (core 1.13.0) around the Tier 1 manifest | start of the upgrade |
