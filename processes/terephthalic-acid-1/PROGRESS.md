# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-03 | library files: coverage.yaml (rank 20 tier 1 -> 2; acetic acid feeds terephthalic acid), docs/coverage.md, REFERENCE.md, benchmarks/oxygenates.yaml; pet-1 (lca/mappings.yaml) | the PTA KPIs on the new dataset (acetic acid inside LBNL's range; yield and energy out of range with reasons); pet-1's feed:terephthalic-acid relinked to lca/dataset.yaml, product:PTA | shared rows and the consumer's link (#599) |
| 2026-12-03 | lca/, process.yaml, README.md, DESIGN.md, equipment/, ../../tests/test_terephthalic_acid_1.py | preliminary gate-to-gate LCI from the flowsheet (acetic acid, HBr, hydrogen and caustic linked; p-xylene, residue and catalysts gaps; LP steam export allocated nothing), the Tier 0 dataset lca/datasets/pta-px-air-oxidation.yaml removed; the Atlas manifest, the public README, D-001 to D-011, the core features used and limits L-1 to L-7, the equipment list, the folder's tests | concept deliverables (#599) |
| 2026-12-03 | process/flowsheet.yaml, process/simulation.yaml, scripts/balance.py | energy streams: R101's and R401's duties from core's conversion steps, the compressor and expander, the off-gas preheat for a 673 K oxidiser outlet, the dehydration column on the n-propyl acetate/water heteroazeotrope, the flash cascade's heat recovery, the dryers and drives from the script; the oxidiser and scrubber adiabatic | the duties core does not calculate (D-008) |
| 2026-12-03 | process/ | materials with ideal-gas data and condensed heat capacities, ten oxidation, five oxidiser, one scrubber and one hydrogenation reaction, the flowsheet after AP-42 6.11, US 5 723 656 A, US 5 961 942 A and US 3 584 039 A: five blocks, 25 steps, four design specifications, two tears (D-003 to D-007) | Tier 2 upgrade of the Tier 0 entry (#599) |
| 2026-12-03 | all | scaffold from cheme init (core 1.13.0) around the Tier 0 manifest | start of the upgrade |
