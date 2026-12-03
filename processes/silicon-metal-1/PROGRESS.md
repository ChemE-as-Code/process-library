# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-03 | DESIGN.md, lca/lca.yaml, lca/ outputs | searched open sources for a microsilica price (USGS MCS and Minerals Yearbook, EPD International, EPD Australasia draft guidance, a J. Sustain. Metall. LCA, NREL); none citable found, the 400 USD/t stays ASSUMED and the shares are unchanged; the sources tried recorded in D-011 and the open inputs, the deviation note points to them; outputs rewritten by cheme | sourced microsilica price attempt |
| 2026-12-03 | library shared files (coverage.yaml, docs/coverage.md, REFERENCE.md, benchmarks/inorganic-chemicals.yaml, chemicals/chemicals.yaml, tests/test_silicon_metal_1.py), processes/methylchlorosilanes-1 | coverage rank 151 (149 at the batch-8 integration); the REFERENCE row and counts; five benchmark KPIs bound to the NFM BREF; registry entries charcoal, carbon-electrode, silicon-refining-slag and the silicon-dioxide grade silica-fume; the consumer methylchlorosilanes-1 linked at the Si content | shared-file rows of a new entry (#672) |
| 2026-12-03 | DESIGN.md, README.md, process.yaml | source register SRC-1..7, decisions D-001..D-012 (route, capacity, mix, furnace model, hood and filter, refining, energy, utilities, benchmarks, LCI and allocation, hazards), core limits L-1..L-6, open inputs, consumers | concept deliverables (#672) |
| 2026-12-03 | lca/ | lca.yaml (NOx, VOC and building dust estimates; exclusions; cut-offs; carbon pool with biogenic charcoal and woodchips; economic shares for the microsilica) and mappings (electricity, asu-1 oxygen, cooling water, landfill); outputs written by cheme | preliminary LCI (#672) |
| 2026-12-03 | process/, scripts/balance.py, plant.yaml, checks/ | design basis, materials (20 components), reactions (14), flowsheet (4 blocks, 10 steps, 8 design specifications), simulation.yaml (adiabatic reacting steps), balance script for the furnace energy, hood air, duties and checks; BFD/PFD built | concept balance (#672) |
| 2026-12-03 | all | scaffold from cheme init (core v1.13.0) | start of the entry (#672) |
