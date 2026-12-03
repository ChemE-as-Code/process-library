# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-03 | library files: coverage.yaml (rank 28 tier 1 -> 2), docs/coverage.md, REFERENCE.md, benchmarks/polymers.yaml, tests (test_pet_1.py, test_registry_coverage.py, test_terephthalic_acid_1.py) | the PET KPIs on the new dataset and keys (diacids and glycol inside the BREF's ranges; electricity and total energy out of range with reasons); the consumables' registry entries; the PTA producer's consumer test on the new key feed:PTA | shared rows and the producer's link (#608) |
| 2026-12-03 | lca/, process.yaml, README.md, DESIGN.md, equipment/ | preliminary gate-to-gate LCI from the flowsheet (PTA, glycol, demineralised water and nitrogen linked; isophthalic acid and the catalyst consumables gaps), the Tier 1 dataset lca/datasets/pet-pta-continuous-ssp.yaml removed; the Atlas manifest, the public README, D-001 to D-011, the core features used and limits L-1 to L-6 (core#410 opened), the equipment list | concept deliverables (#608) |
| 2026-12-03 | process/flowsheet.yaml, process/simulation.yaml, scripts/balance.py | energy streams: the reactors' liquid-basis duties from core's conversion steps; the evaporation, process column, vacuum system, pelletiser, crystallisers, chip cooler and drives from the script; the SSP reactor adiabatic | the duties core does not calculate (D-008) |
| 2026-12-03 | process/ | materials with the polymer per structural unit and its chain-end glycol, eleven reactions, the flowsheet after the POL BREF, US 4 609 721 A and the MIDDEN report: three blocks, 20 steps, three design specifications, one tear (D-003 to D-007) | Tier 2 upgrade of the Tier 1 entry (#608) |
| 2026-12-03 | all | scaffold from cheme init (core 1.13.0) around the Tier 1 manifest | start of the upgrade |
