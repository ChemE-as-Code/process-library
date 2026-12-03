# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-03 | library shared files (coverage.yaml, docs/coverage.md, REFERENCE.md, benchmarks/phosphoric-acid.yaml and fertilizers.yaml, chemicals/chemicals.yaml, texts of npk-fertilizers-1, ammonium-sulfate-1, hydrogen-fluoride-1 and ethanol-1, tests/test_phosphoric_acid_1.py) | coverage tier 1 -> 2 at rank 24; the REFERENCE row; the benchmark binding moved to the new dataset id and keys with named constants, three KPIs added (efficiency, process water, fluosilicic acid); stale texts that named the Tier 1 dataset; the entry's own test | issue #612 |
| 2026-12-03 | DESIGN.md, README.md, process.yaml | source register SRC-1..9, decisions D-001..D-014 (route with rejected variants, rock model, attack and filter, P2O5 losses, fluorine distribution, concentration and fluosilicic acid, energy, hazards, phosphogypsum fate, LCI, Tier 1 vs Tier 2, benchmarks, consumers), core limits L-1..L-6, open inputs; manifest at concept, Tier 2 | record the route, the balances and what core could not do |
| 2026-12-03 | lca/ | lca.yaml (phosphogypsum and pond water as waste treatments with explicit routes, reported gaps; fluosilicic acid burden-free; CO2 and HF to air; cut-offs) and mappings (sulfuric-acid-1, water, steam heat); dataset.yaml and the other outputs written by cheme; the Tier 1 dataset lca/datasets/phosphoric-acid-dihydrate.yaml removed | the LCI from the flowsheet replaces the Tier 1 inventory |
| 2026-12-03 | process/, scripts/balance.py, equipment/, plant.yaml | design basis, materials (14 components), reactions, flowsheet (4 blocks, 24 steps, 6 design specifications, 2 tears, specified cake filters with washes), simulation.yaml (adiabatic reaction steps), balance script for the flash cooler, steam, condensers and power, BFD/PFD built; equipment list as far as the PFD | concept PFD of the dihydrate plant |
| 2026-12-03 | all | scaffold from cheme init (core v1.13.0) into the Tier 1 folder | start of the upgrade (#612) |
