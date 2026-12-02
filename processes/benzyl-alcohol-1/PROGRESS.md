# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-02 | DESIGN.md, README.md, process.yaml, equipment/, lca/, ../../coverage.yaml, ../../benchmarks/oxygenates.yaml, ../../REFERENCE.md, ../../chemicals/chemicals.yaml, ../benzyl-chloroformate-1/lca/mappings.yaml, ../../tests | concept deliverables: D-001 to D-012 with the boundary decision (benzyl chloride bought in), the core features used and limits L-1 to L-5; the preliminary LCI from the flowsheet replaces the Tier 0 dataset (removed; D-011 compares them); coverage tier 0 -> 2; the benchmark rows follow the new keys; dibenzyl-ether in the registry; benzyl-chloroformate-1's link names the new dataset | upgrade to a Tier 2 concept entry (#154) |
| 2026-12-02 | process/flowsheet.yaml, scripts/balance.py | energy streams: the reactor column's steam Q2 written by propagate; the brine-to-soda heat, the vent condenser, the columns' reboilers and condensers at reflux 1 (ASSUMED), the product cooler and the drives from the script, which also gives the temperatures core does not derive; script and propagate run in turn until neither changed (D-009) | the duties core does not calculate |
| 2026-12-02 | process/ | materials with liquid heat capacities, the two reactions (conversion and ether of EP 0 064 486 A1 Example 1, heats from the packaged formation enthalpies), the flowsheet: two design specifications (10 000 t/a; 1 kg toluene per kg chloride), the toluene tear, six component separators (D-003 to D-008) | the route of the Tier 0 entry as a flowsheet |
| 2026-12-02 | all | scaffold from cheme init (core 1.13.0) into the existing Tier 0 folder (README and process.yaml kept, then rewritten) | start of the upgrade (#154) |
