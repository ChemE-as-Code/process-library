# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-10 | DESIGN.md (D-004, D-009, D-010, ASSUMED list), process.yaml, README.md, scripts/balance.py, process/materials.yaml | review: all recycled mesityl oxide to isophorone made an explicit ASSUMED value with a printed sensitivity (MO_TO_HEAVIES: +0.9 % acetone per 10 % lost); R-101's 28 % rests on one 220 degC set point while the bed runs 442-493 K (residence time open); bubble point at 5.0 MPa(a) 521 K printed; control basis named; hazard numbers 230.0 K, 672.2 K, 10.6 K; energy closure by construction (F-401 the only free residual); E-201/C-401 named as the first heat-integration step; SRC-2 and SRC-3 wording; KOH pmi_class reagent | independent review of isophorone-1 |
| 2026-12-10 | lca/, process.yaml, README.md, DESIGN.md, equipment/, benchmarks, coverage, chemicals registry | preliminary gate-to-gate LCI (acetone to acetone-1, MP and HP steam as heat; KOH through its slug, residue a gap), the Atlas manifest, the public README, D-001 to D-013 with the ASSUMED list, core limits and open inputs, the equipment list, three oxygenates KPIs, the coverage entry, the registry substance isophorone | concept deliverables (#1415) |
| 2026-12-10 | process/flowsheet.yaml, scripts/balance.py, process/simulation.yaml | energy streams Q1 to Q12, P1 to P3; temperatures and duties on modified UNIFAC; R-201 adiabatic and two-phase (heated by C-401's vapour); the plant's energy balance closes | the duties core does not calculate (L-1, L-2) |
| 2026-12-10 | process/ | materials, five reactions, the flowsheet: two design specifications (40 kt/a, 0.06 wt% KOH), two tears, six component separators; C-101's water share set for 20 wt% water in the feed, R-201's conversion for the 0.12 kg/kg residue; BFD and PFD built | the liquid-phase route of DE 1 095 818 and US 8,889,914 B2 (clean-room, open sources only) |
| 2026-12-10 | all | scaffold from cheme init (core 1.14.0) | start of the case (#1415) |
