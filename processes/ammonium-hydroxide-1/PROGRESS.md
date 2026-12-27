# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-27 | process/flowsheet.yaml, scripts/balance.py, process/design-basis.yaml, lca/, process.yaml, README.md, DESIGN.md D-003, D-007, D-010 | feed S1 at ammonia-1's new S60 (22 ppm dissolved gas, was 188); breathing air 0.326 kg/t, vented methane 4.6 g/t (was 22.1) | ammonia-1 D-062, process-library#2121 |
| 2026-12-03 | DESIGN.md D-010 (dated update), ../../tests/test_ammonium_hydroxide_1.py | waste-incineration-1's SNCR ammonia water now links product:AQ kg for kg of the 25 wt% solution (its Tier 2 flowsheet carries the solution and its water); the consumer test covers it | issue #595 |
| 2026-12-02 | library files: coverage.yaml, docs/coverage.md, REFERENCE.md, benchmarks/ammonia.yaml; power-generation-1 (lca/lca.yaml, lca/mappings.yaml, lca/ regenerated, DESIGN.md D-011, process.yaml, README.md, tests) | coverage tier 0 -> 2 with feeds; the aqueous-ammonia KPIs bound to the new dataset; power-generation-1's SCR reagent linked to this product as the 25 wt% solution plus dilution water | shared rows and the consumer's link (#158) |
| 2026-12-02 | lca/, process.yaml, README.md, DESIGN.md, ../../tests/test_ammonium_hydroxide_1.py | preliminary gate-to-gate LCI from the flowsheet (ammonia to ammonia-1, water to deionised water, the vent's methane and ammonia as emissions), the Tier 0 dataset lca/datasets/ammonium-hydroxide-25wt-dilution.yaml removed; the Atlas manifest, the public README, D-001 to D-011 with the Tier 0 to Tier 2 comparison, core limits L-1 to L-4, the folder's tests | concept deliverables (#158) |
| 2026-12-02 | process/, scripts/balance.py, scripts/vle_basis.py, equipment/, checks/checks.yaml | the flowsheet: refrigerated ammonia into a pressurised in-line absorber with a cooled circulation, low-pressure storage breathing to a scrubber on the make-up water; three design specifications, two tears; the phase equilibrium (Tillner-Roth and Friend in teqp) and the NBS heat of solution in the scripts; the equipment list; the assumptions gate on grep | Tier 2 upgrade of the Tier 0 entry (#158) |
| 2026-12-02 | all | scaffold from cheme init (core 1.13.0) around the Tier 0 manifest | start of the upgrade |
