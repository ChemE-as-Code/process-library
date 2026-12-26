# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-24 | process/, scripts/balance.py, equipment/, lca/, tests | E-103 on its own cooling-water return at 303.15 K (terminal CWV) instead of the common 308.15 K; its condensing at 6 kPa(a) checked with the leakage air; regression test of the approaches; BFD, PFD and LCI rebuilt | the common return came within 1.2 K of water's saturation, below the 5 K minimum (D-008) |
| 2026-12-24 | library: chemicals, coverage, REFERENCE.md, issue forms, benchmarks, tests | polyester polyol and tin(II) 2-ethylhexanoate registered, coverage entry, two KPIs, tests/test_polyester_polyols_1.py | a new process goes where CONTRIBUTING.md says |
| 2026-12-24 | lca/ | goal and scope, mappings to adipic-acid-1, ethylene-glycol-1, 1-4-butanediol-1 and asu-1; the catalyst left as a gap | D-011 |
| 2026-12-24 | process/, scripts/balance.py, equipment/ | recipe balance from US 4 845 266 A, flowsheet with the column return as a tear, batch recipe, duties, BFD and PFD | D-001 to D-010 |
| 2026-12-24 | all | folder from templates/process and `cheme init` (core b20bbcc) | issue #1511 |
