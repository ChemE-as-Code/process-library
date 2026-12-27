# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-17 | markets/fumaric-acid.yaml, benchmarks/oxygenates.yaml, coverage.yaml rank 192, docs/coverage.md, chemicals/chemicals.yaml (library) | GLO production mix with this plant as the single supplier (ASSUMED share); two KPIs (maleic anhydride bound to Roa Engel et al. 2008, steam no_open_reference); coverage rank 192 (provisional); registry entries fumaric-acid and thiourea | D-002, D-012, D-013 |
| 2026-12-17 | lca/ (lca.yaml, mappings.yaml, generated files) | preliminary gate-to-gate LCI per kg of dried product (`cheme assess lca --write`); Atlas link of the anhydride to maleic-anhydride-1, water to the shared entry, steam as heat; thiourea a gap | D-010 |
| 2026-12-17 | process/, equipment/, DESIGN.md, README.md | design basis, materials, reactions, flowsheet (3 blocks, 5 steps) solved by `cheme process propagate --fill`, BFD and PFD built, equipment list, narrative, decisions D-001 to D-013 with the source register | issue #1627, open sources (US 2,548,687 A, US 2,454,387 A, DE 37 27 553 A1, NIST WebBook, PubChem, JECFA) |
| 2026-12-17 | all | scaffold from `cheme init` (cheme-as-code 1.17.0) | start of the case |
