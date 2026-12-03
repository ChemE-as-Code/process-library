# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-03 | library files: coverage.yaml, docs/coverage.md, REFERENCE.md, docs/registry.md, chemicals/chemicals.yaml (grade note), benchmarks/carbon-capture.yaml; power-generation-1 and ethanolamines-1 DESIGN.md, e-fuels-1 README and mappings text; ../../tests/test_carbon_capture_1.py | coverage rank 39: planned and covered tier 1 -> 2 (amine-post-combustion variant, high-purity kept at Tier 1); four MEA KPIs (reboiler heat explained against IPCC 2005, MEA make-up and NaOH inside IPCC's ranges, electricity without an open range); stale texts naming this folder as conditioning only or MEA without a consumer | shared rows (#638) |
| 2026-12-03 | lca/, process.yaml, README.md, DESIGN.md | preliminary gate-to-gate LCI from the flowsheet (MEA, NaOH, TEG linked to their library producers, the flue gas free, the reclaimer waste a gap); the Tier 1 high-purity dataset kept beside it; the Atlas manifest and public README; D-001 to D-012, core limits L-1 to L-4 | concept deliverables (#638) |
| 2026-12-03 | process/, scripts/balance.py, equipment/equipment-list.yaml, plant.yaml | MEA post-combustion flowsheet on power-generation-1's flue gas: DCC, blower, absorber (mixer, degradation, split), lean/rich exchanger, stripper, reclaimer, six-stage compression with TEG drying; three design specifications, one tear; split fractions and duties from the script (TCM 2015 design point); BFD/PFD | Tier 2 upgrade of the manifest-only entry, variant amine-post-combustion (D-001, #638) |
| 2026-12-03 | all | scaffold from cheme init (core 1.13.0) around the manifest-only entry | start of the upgrade |
