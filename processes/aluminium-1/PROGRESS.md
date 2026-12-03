# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-03 | lca/lca.yaml, DESIGN.md D-013, process/reactions.yaml | casthouse-treatment cut-off amount (0.77 kg/t x 154 kt/a, about 118 600 kg/a); PAH in the hazards (low at prebake cells, anode baking outside the boundary); AIRBURN source text (69.8 kg C left, 61.8 kg by air); propagate, build and LCA rewritten | review of #661 |
| 2026-12-03 | library shared files (coverage.yaml, docs/coverage.md, docs/registry.md, REFERENCE.md, benchmarks/aluminium.yaml, chemicals/chemicals.yaml, lci/mappings.yaml, hydrogen-fluoride-1 DESIGN.md) | coverage tier 1 -> 2 at rank 41 (alumina feeds aluminium); the REFERENCE row; the benchmark binding moved to the new dataset id and keys with a named constant, two KPIs added (total fluoride, dust); registry entries tetrafluoromethane and hexafluoroethane; shared biosphere identities CF4 and C2F6; stale texts | issue #658 |
| 2026-12-03 | DESIGN.md, README.md, process.yaml | source register SRC-1..6, decisions D-001..D-013 (route with rejected alternatives, capacity, feeds and the anode boundary, chemistry, anode carbon and CO, the cells, fluoride loop, energy, casthouse, LCI and consumers, Tier 1 vs Tier 2, benchmarks, hazards), core limits L-1..L-7, open inputs; manifest at concept, Tier 2 | record the route, the balances and what core could not do |
| 2026-12-03 | lca/ | lca.yaml (anodes, AlF3 and bath withdrawn as reported gaps, dross cut off as recyclable, CO2/SO2/HF/CF4/C2F6 to air, NOx estimate, furnace flue gas excluded, cut-offs) and mappings (alumina-1, high-voltage electricity, natural-gas heat, aluminium-recycling); outputs written by cheme; the Tier 1 dataset lca/datasets/aluminium-prebake-electrolysis.yaml removed | the LCI from the flowsheet replaces the Tier 1 inventory |
| 2026-12-03 | process/, equipment/, plant.yaml | design basis, materials (17 components), reactions (13), cells.yaml (Hall-Heroult cells, 160 x 350 kA, 4.30 V, CE 0.95, side reactions BACK, PFC4, PFC6), flowsheet (3 blocks, 14 steps, 2 design specifications, 1 tear), simulation.yaml (adiabatic reaction steps), BFD/PFD built; equipment list as far as the PFD | concept PFD of the smelter |
| 2026-12-03 | all | scaffold from cheme init (core v1.13.0) into the Tier 1 folder | start of the upgrade (#658) |
