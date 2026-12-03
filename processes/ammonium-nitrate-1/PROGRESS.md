# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-03 | library files: coverage.yaml, docs/coverage.md, REFERENCE.md, benchmarks/fertilizers.yaml, chemicals/chemicals.yaml, npk-fertilizers-1 README; ../../tests/test_ammonium_nitrate_1.py | coverage tier 1 -> 2 (prilling variant); the AN KPIs bound to the new dataset (ammonia and acid to Uhde's figures, electricity and steam to EFMA's ranges, new dust and ammonia KPIs), the CAN KPIs removed with their dataset; registry notes; the folder's tests | shared rows (#609) |
| 2026-12-03 | lca/, process.yaml, README.md, DESIGN.md, PROGRESS.md, process/flowsheet.yaml (R-201, R-301 cooling) | preliminary gate-to-gate LCI from the flowsheet (ammonia and nitric acid linked to ammonia-1 and nitric-acid-1, MP steam as heat, AN dust a gap); the two Tier 1 datasets removed; the Atlas manifest and public README; D-001 to D-010 with the product decision and the hazards, core limits L-1 to L-4 | concept deliverables (#609) |
| 2026-12-03 | process/, scripts/balance.py, equipment/equipment-list.yaml, plant.yaml | flowsheet: pressure neutraliser (BREF: 4 bar, 76 %, 180 degC; 104 MJ/kmol after US 4,645,656 A), two-stage vacuum evaporator on the loop and the process steam, final concentrator, prill tower with scrubber and candle filters, condensate neutralisation and reverse osmosis; seven design specifications, two tears; duties from the script; BFD/PFD | Tier 2 upgrade of the manifest-only entry (#609) |
| 2026-12-03 | all | scaffold from cheme init (core 1.13.0) around the manifest-only entry | start of the upgrade |
