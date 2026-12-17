# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-17 | chemicals/chemicals.yaml, markets/oxalic-acid.yaml, benchmarks/oxygenates.yaml, coverage.yaml, docs/coverage.md (library); oxalyl-chloride-1 and tris-1 lca/mappings.yaml | registry grade oxalic-acid/dihydrate, market with this supplier, four KPIs, coverage rank 192 (provisional), consumers linked with `content:` OXA 0.713419 (ADR 0043) | D-013, D-014 |
| 2026-12-17 | lca/ (lca.yaml, mappings.yaml, generated files), process.yaml | preliminary gate-to-gate LCI per kg of dihydrate (`cheme assess lca --write`); links to ethylene-glycol-1, nitric-acid-1, sulfuric-acid-1 and asu-1 | D-010 |
| 2026-12-17 | scripts/balance.py, process/flowsheet.yaml | balance script for the duties and powers core cannot model (Q4 to Q7, P1 to P4) and three adiabatic temperatures, cited by 11 flowsheet values | D-009 |
| 2026-12-17 | process/, equipment/, DESIGN.md | design basis, materials, reactions, flowsheet (3 blocks, 11 steps, 4 design specifications, tear S05) solved by `cheme process propagate --fill`, BFD and PFD built, equipment list, narrative, decisions D-001 to D-014 with the source register | issue #1618, open sources (US 3,678,107 A, US 3,691,232 A, Japan MoE inventory) |
| 2026-12-17 | all | scaffold from `cheme init` | start of the case |
