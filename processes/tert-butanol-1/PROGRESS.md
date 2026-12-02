# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-02 | library files: coverage.yaml, docs/coverage.md, REFERENCE.md, benchmarks/oxygenates.yaml; potassium-tert-butoxide-1 (lca/mappings.yaml, lca/lca.yaml, lca/ regenerated, DESIGN.md SRC-10 and D-012, tests) | coverage tier 0 -> 2; the TBA KPIs moved to the new dataset (selectivity out of range with its reason, energy KPIs on LP steam and electricity, no open reference); the consumer's feed:TBAF relinked to lca/dataset.yaml, product:TBAP | shared rows and the consumer's link (#155) |
| 2026-12-02 | lca/, process.yaml, README.md, DESIGN.md, equipment/, ../../tests/test_tert_butanol_1.py | preliminary gate-to-gate LCI from the flowsheet with the raffinate subdivided (converted isobutene to butadiene-1's raffinate-1, the passing isobutene, inert C4 and raffinate-2 free), the Tier 0 dataset lca/datasets/tert-butanol-isobutene-hydration.yaml removed; the Atlas manifest, the public README, D-001 to D-010 with the Tier 0 to Tier 2 comparison, the core features used and limits L-1 to L-6, the equipment list, the folder's tests | concept deliverables (#155) |
| 2026-12-02 | process/flowsheet.yaml, scripts/balance.py, checks/checks.yaml | energy streams: R101's duty from core's conversion step, the column, cooler and pump duties and the bubble points from the script (modified UNIFAC), C-201 at 1.3 times its minimum reflux; product cooler on tempered water (tert-butanol melts at 298.35 K); S6's rounding accepted | the duties core does not calculate (D-008) |
| 2026-12-02 | process/ | materials with ideal-gas data and liquid heat capacities, the hydration with its liquid heat of reaction, the flowsheet after US 7 179 948 B2: reactor train as a conversion step, C4 column with the crude recycle, tert-butanol column with the near-azeotrope recycle, three design specifications, two tears (D-003 to D-007) | Tier 2 upgrade of the Tier 0 entry (#155) |
| 2026-12-02 | all | scaffold from cheme init (core 1.13.0) around the Tier 0 manifest | start of the upgrade |
