# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-24 | process/, scripts/, equipment/, lca/, DESIGN.md, README.md, process.yaml, tests | V-101 at 500 kPa(a) and 313 K: recycles cooled (E-103, new E-105) and pumped (new P-104, P-105), bubble-pressure check in scripts/balance.py, duties and LCI recalculated | review of #1449: at 400 kPa(a) and 341 K the amine feed would have flashed at P-101's suction (D-005) |
| 2026-12-24 | scripts/balance.py, DESIGN.md | the patent's table of runs removed; the facts of Example 8 kept, each cited | review of #1449: no third-party tables in the library (D-004) |
| 2026-12-24 | lca/, process.yaml, README.md; library coverage, benchmarks, market, shared mapping, issue forms, tests | preliminary gate-to-gate LCI (methylamine to methylamines-1, ethylene oxide to ethylene-oxide-1, steam as heat), Atlas manifest, market for MDEA | D-010, concept deliverables (#1449) |
| 2026-12-24 | scripts/check_columns.py, scripts/balance.py | minimum reflux of the three columns; C-101's reflux ratio raised from 0.5 to 0.7, only 9 % above the worst-case minimum before | D-006 |
| 2026-12-24 | process/, scripts/balance.py, equipment/, DESIGN.md | reaction model fitted to Example 8 of RU 2 380 354 C1, flowsheet with a stirred tank on rate laws, one design specification and three tears, BFD and PFD, duties, equipment list, decisions D-001 to D-010 with the source register | #1449 |
| 2026-12-24 | all | scaffold from `cheme init` (cheme-as-code 1.17.0) | start of the case |
