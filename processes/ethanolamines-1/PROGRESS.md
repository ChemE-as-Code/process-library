# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-03 | lca/mappings.yaml, lca/lca.yaml, process.yaml, design basis, README.md, DESIGN.md D-003 and D-010 | the ethylene oxide feed linked to the new ethylene-oxide-1 dataset (product EOP, high-purity EO), no longer a gap; LCA rewritten | a library producer of EO (#670) |
| 2026-12-03 | DESIGN.md, process/flowsheet.yaml, benchmarks | review of PR #594: D-009 records the thin bubble-pressure margin at the reactor outlet (about 8.8 MPa at 413 K against 9.0) with a higher pressure and a loss-of-cooling relief case as next-stage options; D-004 cites US 6 696 610 B2 (10 mol/mol for 60 wt% MEA; the model gives 59.3); SRC-1's 170 C limit stated as the reaction's, an ASSUMED guide for the column bottoms; D-010 names library issue #596; the benchmark note's pure-amine EO figures corrected | review findings |
| 2026-12-02 | lca/, process.yaml, README.md, DESIGN.md, equipment/, design basis; library chemicals, coverage, benchmarks, REFERENCE.md | preliminary gate-to-gate LCI (ammonia to ammonia-1, MP and HP steam as heat, ethylene oxide a gap, MEA/DEA/TEA by mass allocation), the Atlas manifest, the public README, D-001 to D-010 with the core features used and limits L-1 to L-4, the equipment list; ethylene oxide and the three ethanolamines in the chemicals registry | concept deliverables (#589) |
| 2026-12-02 | process/, scripts/balance.py | materials with liquid heat capacities, three series reactions with liquid heats of reaction, the flowsheet: two design specifications for BASF's reactor feed (7.6 mol/mol, 87 wt% ammonia), three tears, six component separators; R-101's duty by propagate, the other duties, the mixers' and the compressor's temperatures by the script (D-003 to D-008) | US 5 545 757 A's route and split |
| 2026-12-02 | all | scaffold from cheme init (core 1.13.0) | start of the case |
