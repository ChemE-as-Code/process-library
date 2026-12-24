# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-03 | library files: coverage.yaml, docs/coverage.md, REFERENCE.md, benchmarks/fertilizers.yaml; ../../tests/test_ammonium_sulfate_1.py | coverage tier 0 -> 2 with the variants as-synthetic (this entry), as-caprolactam (caprolactam-1) and as-coke-oven; the AS KPIs bound to the new dataset (dust to the NSPS limit, new ammonia and acid KPIs to UNIDO's stoichiometry, electricity and steam no_open_reference); the folder's tests | shared rows (#613) |
| 2026-12-03 | lca/, process.yaml, README.md, DESIGN.md, PROGRESS.md | preliminary gate-to-gate LCI from the flowsheet (ammonia and sulfuric acid linked to ammonia-1 and sulfuric-acid-1, LP steam as heat, the dust a gap); the Tier 0 dataset removed; the Atlas manifest and public README; D-001 to D-012 with the route decision (most AS is a by-product) and the hazards, core limits L-1 to L-5 | concept deliverables (#613) |
| 2026-12-03 | process/, scripts/balance.py, equipment/equipment-list.yaml, plant.yaml | flowsheet: ammonia vaporiser, reaction zone (CRC heat of reaction), core's vacuum crystallizer at 343 K on the heat of neutralisation, surface condenser, vent scrubber, pusher centrifuge with wash, core's fluid-bed dryer, venturi scrubber (AP-42 dust), screens; eight design specifications, one tear; duties from core and the script; BFD/PFD | Tier 2 upgrade of the manifest-only entry (#613) |
| 2026-12-03 | all | scaffold from cheme init (core 1.13.0) around the manifest-only entry | start of the upgrade |
