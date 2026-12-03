# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-03 | library files: coverage.yaml, docs/coverage.md, REFERENCE.md, benchmarks/olefins.yaml, lci/mappings.yaml (allocation), tests/test_registry_coverage.py, tests/test_propylene_oxide_1.py; the lca/mappings.yaml of acrylic-acid-1, acrylonitrile-1, 2-ethylhexanol-1, propylene-oxide-1 | coverage: planned and covered tier 1 -> 2; the yield and electricity KPIs bound to the Ceyhan design (now independent of the dataset); the curated energy allocation; the four consumers relinked to lca/dataset.yaml, same key product:propylene | shared rows and links (#624) |
| 2026-12-03 | lca/, process.yaml, README.md, DESIGN.md, PROGRESS.md | preliminary gate-to-gate LCI from the flowsheet (energy allocation between propylene, hydrogen and the exported steam; consumables from the Ceyhan design's Table 4.1; caustic and chlorine linked to chlor-alkali-1), the Tier 1 dataset removed; the Atlas manifest and public README; D-001 to D-013, core limits L-1 to L-7 | concept deliverables (#624) |
| 2026-12-03 | process/, scripts/balance.py, equipment/equipment-list.yaml, plant.yaml | flowsheet of the Oleflex-type route from open sources: side reactions as conversions, the dehydrogenation as core's ideal-gas equilibrium, coke burn, fired heaters with steam export, compression, cold box, recycle gas and PSA, deethaniser, heat-pumped splitter; four design specifications, two tears; duties and temperatures core does not derive from the script; BFD/PFD | Tier 2 upgrade of the Tier 1 entry (#624) |
| 2026-12-03 | all | scaffold from cheme init (core 1.13.0) around the Tier 1 manifest | start of the upgrade |
