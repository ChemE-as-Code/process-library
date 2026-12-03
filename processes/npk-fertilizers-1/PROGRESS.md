# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-03 | library files: coverage.yaml, docs/coverage.md, REFERENCE.md, benchmarks/fertilizers.yaml, chemicals/chemicals.yaml, potassium-chloride-1 (lca.yaml goal, DESIGN.md open input, LCA regenerated); ../../tests/test_npk_fertilizers_1.py | coverage tier 0 -> 2; the NPK KPIs bound to the new dataset (electricity, steam and natural gas now against BREF Table 7.3, CaCO3, CO2 and rock against EFMA); registry notes; potash link stated at the supplier; the folder's tests | shared rows (#617) |
| 2026-12-03 | lca/, process.yaml, README.md, DESIGN.md, process/simulation.yaml | preliminary gate-to-gate LCI from the flowsheet (nitric acid, ammonia and potash linked; rock, dolomite, CO2 and dust gaps; mass allocation of NPK, AN solution and lime as a recorded deviation); the Tier 0 dataset removed; the Atlas manifest and public README; D-001 to D-012, L-1 to L-4 | concept deliverables (#617) |
| 2026-12-03 | process/, scripts/balance.py, equipment/equipment-list.yaml, plant.yaml | flowsheet: digestion, sand removal, CNTH crystallisation on the ammonia feed with acid-washed belt filter, conversion to lime and AN, AN evaporation, three-stage neutralisation, spherodiser, combined scrubber, plate cooler; ten design specifications, two tears; duties, temperatures, air and gas from the script; BFD/PFD | Tier 2 upgrade of the manifest-only entry (#617) |
| 2026-12-03 | all | scaffold from cheme init (core 1.13.0) around the manifest-only entry | start of the upgrade |
