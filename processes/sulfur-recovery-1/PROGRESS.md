# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-03 | library files: coverage.yaml, docs/coverage.md, REFERENCE.md, benchmarks/sulfuric-acid.yaml, lci/mappings.yaml; hydrotreating-1, hydrocracking-1, sulfuric-acid-1, thionyl-chloride-1; ../../tests/test_sulfur_recovery_1.py | coverage tier 1 -> 2; five KPIs bound to AP-42 and the REF BREF (all explained); the cut-off exclusion acid-gas-to-sulfur-recovery (with a substitution credit) and pass-through zeros for S8 and H2S; the refineries' H2S to the exclusion, the consumers' sulfur linked to this dataset (their lca/ regenerated, text and hashes only); the folder's tests | shared rows and links (#623) |
| 2026-12-03 | lca/, process.yaml, README.md, DESIGN.md, design basis | preliminary gate-to-gate LCI from the flowsheet (acid gas free, exergy allocation of the sulfur and the HP and LP steam, AP-42 incinerator factors), the Tier 1 dataset removed; the Atlas manifest and public README; D-001 to D-012, core limits L-1 to L-5 (core#399 commented) | concept deliverables (#623) |
| 2026-12-03 | process/, scripts/balance.py, scripts/allocation_exergy.py, equipment/equipment-list.yaml, plant.yaml | Claus flowsheet: furnace as three conversion steps with the waste heat boiler, two Claus converters, selective oxidation, incinerator; four design specifications; duties, adiabatic temperatures and the fuel from the script; BFD/PFD | Tier 2 upgrade of the Tier 1 entry (#623) |
| 2026-12-03 | all | scaffold from cheme init (core 1.13.0) around the Tier 1 manifest | start of the upgrade |
