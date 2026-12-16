# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-16 | process/simulation.yaml, scripts/dwsim-crosscheck/, DESIGN.md D-012 to D-014 and I-1 to I-8, design basis, equipment-list notes | DWSIM 9.0.5 cross-check (`process simulate --check`, never `--fill`): aqueous units as drawn (NRTL), gas loop with R-101 and the columns on temporary copies that drop the extra energy streams (run.py), independent Raoult/Underwood estimates; differences classified per core ADR 0113; no plant value changed | cross-check of an existing entry; the stripper and its condenser disagree with the thermodynamics |
| 2026-12-03 | lca/, process.yaml, README.md, DESIGN.md, equipment/, design basis; library coverage, benchmarks, REFERENCE.md; ethanolamines-1 | preliminary gate-to-gate LCI (ethylene to ethylene-1, oxygen to asu-1, methane to natural gas, MP steam as heat; purge, crude glycols, catalyst and moderator gaps), the Atlas manifest, the public README, D-001 to D-011 with the core features used and limits L-1 to L-4, the equipment list; ethanolamines-1's ethylene oxide linked to this dataset | concept deliverables (#670) |
| 2026-12-03 | process/, scripts/balance.py | materials with ideal-gas data, the epoxidation, combustion and hydrolysis reactions, the flowsheet: five design specifications (rate, the reactor feed of US 7 193 094 B2 Example 1, the lean absorbent), three tears, six component separators; R-101's and R201's duties by propagate, the other duties and the mixers', compressor's and absorber's temperatures by the script (D-003 to D-008) | the BREF LVOC route with the patent's reactor feed |
| 2026-12-03 | all | scaffold from cheme init (core 1.13.0) | start of the case |
