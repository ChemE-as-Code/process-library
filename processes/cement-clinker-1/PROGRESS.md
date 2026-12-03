# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-03 | library shared files (coverage.yaml, docs/coverage.md, REFERENCE.md, benchmarks/cement-lime.yaml, chemicals/chemicals.yaml notes, docs/registry.md) | coverage tier 1 -> 2 at rank 10; the REFERENCE row and counts; the benchmark binding moved to the Tier 2 dataset and its keys, CEMCAP references added beside the CSI/ECRA and BREF ones | issue #626 |
| 2026-12-03 | DESIGN.md, README.md, process.yaml | source register SRC-1..8, decisions D-001..D-012 (route, raw meal, calcination, Bogue phases, gas side, SNCR, the kiln system's energy balance, electricity, LCI, Tier 1 vs Tier 2, hazards), core limits L-1..L-5, open inputs; manifest at concept, Tier 2 | record the route, the balances and what core could not do |
| 2026-12-03 | lca/ | lca.yaml (stack and cooler emission estimates from CEMCAP and BREF concentrations, exclusions, cut-offs) and mappings (limestone, ammonium-hydroxide-1); dataset.yaml and the other outputs written by cheme; the Tier 1 dataset lca/datasets/cement-clinker-dry-kiln-precalciner.yaml removed | the LCI from the flowsheet replaces the Tier 1 inventory |
| 2026-12-03 | process/, scripts/balance.py, plant.yaml, checks/ | design basis, materials (24 components), reactions (13), flowsheet (2 blocks, 14 steps, 10 design specifications, 3 tears), simulation.yaml (adiabatic fired steps), balance script for the coal, the cooler and the power; BFD/PFD built; the assumptions gate on grep as the other entries | balanced concept PFD of the kiln line |
| 2026-12-03 | all | scaffold from cheme init (core v1.13.0) into the Tier 1 folder | start of the upgrade (#626) |
| 2026-11-19 | README.md | The opening paragraph no longer says the BREF's emission data are yearly averages of continuous measurements. It now says what each stack value is: NOx, SO2 and dust are BAT-AEL midpoints (daily averages), CO is the midpoint of the Table 1.23 yearly-average range and mercury is the average of 306 spot measurements. No number changed | audit finding (low): the sentence contradicted the dataset and the README's own 'What is weak' section |
