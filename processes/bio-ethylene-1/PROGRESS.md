# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-03 | library files: coverage.yaml, docs/coverage.md, REFERENCE.md, benchmarks/bio-based-chemicals.yaml, tests/test_registry_coverage.py, tests/test_bio_ethylene_1.py | coverage: bio-ethylene tier 1 -> 2 (both entries); the three KPIs re-bound to the generated dataset's keys with their reasons; the Tier 1 registry exemption removed; the folder's tests | shared rows (#635) |
| 2026-12-03 | lca/, process.yaml, README.md, DESIGN.md, PROGRESS.md, equipment/ | preliminary gate-to-gate LCI from the flowsheet (ethanol linked to bioethanol-1, caustic to chlor-alkali-1, biogenic and fossil CO2 apart), the Tier 1 dataset removed; the Atlas manifest and public README; D-001 to D-015 with the Tier 1 to Tier 2 comparison, core limits L-1 to L-5 | concept deliverables (#635) |
| 2026-12-03 | process/, scripts/balance.py, equipment/equipment-list.yaml, plant.yaml | flowsheet after Arvidsson and Lundin (2011): four adiabatic beds lumped (eight reactions of their Table D1), feed-effluent exchange, quench at pressure, two-stage compression, caustic wash, dryers, C2 splitter and stripper on propylene refrigeration, process water recycled as dilution steam, purge stripper, fired heater with a combustion firebox; four design specifications, one tear; duties, natural gas and temperatures from the script; BFD/PFD | Tier 2 upgrade of the Tier 1 entry (#635) |
| 2026-12-03 | all | scaffold from cheme init (core 1.13.0) around the Tier 1 manifest | start of the upgrade |
