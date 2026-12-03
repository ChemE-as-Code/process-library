# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-03 | DESIGN.md D-008; library coverage.yaml; consumers' lca/mappings.yaml (text) | review of #664: coverage note names catalytic-reforming-1's reformate; consumers' mapping texts carry the new purities (benzene 99.86, toluene 99.88 wt%); D-008 notes the splitter could be subdivided | review of PR #664 |
| 2026-12-03 | process/flowsheet.yaml (S1, E201, C401), process/BFD.xml, process/PFD.xml, design basis, equipment list, lca/, process.yaml, README.md, DESIGN.md; library benchmarks and tests | feed is catalytic-reforming-1's reformate (S29, 0.9 wt% benzene) instead of the DOE slate (8.5 wt%); balance re-propagated, duties re-run with scripts/balance.py, non-aromatics slip and benzene column split retuned for the benzene purity, LCI rewritten; consumers' LCAs checked current | issue #648, D-013 |
| 2026-12-03 | process/, scripts/balance.py, equipment/, plant.yaml | Tier 2 concept flowsheet: reformate splitter, sulfolane extraction with solvent recovery and regenerator, clay treatment, benzene, toluene and xylenes columns; balance solved by core (2 specs, 1 tear), duties from the balance script | issue #633, upgrade of the manifest-only entry |
| 2026-12-03 | lca/, process.yaml, README.md, DESIGN.md; consumers' lca/mappings.yaml; library registries, benchmarks, coverage, tests | preliminary gate-to-gate LCI from the flowsheet (mass allocation among five products, deviation recorded); Tier 1 dataset btx-reformate-extraction removed after relinking its seven consumers | D-008, D-010 to D-012 |
