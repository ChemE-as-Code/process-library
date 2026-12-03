# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-03 | library files: coverage.yaml, docs/coverage.md, REFERENCE.md, benchmarks/oxygenates.yaml; ../../tests/test_propylene_oxide_1.py | coverage tier 0 -> 2 (hppo variant); the chlorohydrin KPIs replaced by three HPPO KPIs (H2O2 bound to US 7,141,683 B2, steam to the IEA paper with its reason, propylene without an open reference); the folder's tests | shared rows (#604) |
| 2026-12-03 | lca/, process.yaml, README.md, DESIGN.md, PROGRESS.md, equipment/ | preliminary gate-to-gate LCI from the flowsheet (propylene, H2O2, methanol and nitrogen linked to their library producers, the vent a gap), the chlorohydrin Tier 0 dataset removed; the Atlas manifest and public README of the HPPO route; D-001 to D-010 with the route change and the Tier 0 to Tier 2 comparison, core limits L-1 to L-5 (core#408 opened) | concept deliverables (#604) |
| 2026-12-03 | process/, scripts/balance.py, equipment/equipment-list.yaml, plant.yaml | HPPO flowsheet after US 6,878,836 B2 and US 7,141,683 B2: four reactions on H2O2, pre-evaporator, propylene recovery with nitrogen-diluted vents, extractive distillation, peroxide decomposer, methanol column; six design specifications, two tears; duties and temperatures from the script (modified UNIFAC); BFD/PFD | Tier 2 upgrade of the Tier 0 entry, route changed to HPPO (D-001, #604) |
| 2026-12-03 | all | scaffold from cheme init (core 1.13.0) around the Tier 0 manifest | start of the upgrade |
