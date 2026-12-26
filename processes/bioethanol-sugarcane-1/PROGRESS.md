# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-24 | scripts/balance.py, process/, equipment list, lca/, DESIGN.md D-005 and D-007 | the hot condensate counted in the mill: mixed juice and bagasse at 45.5 C instead of 30 C, juice heating 31.3 MW, vapour condenser 24.1 MW (Q19), cooling water 175.1 MW | the heat balance was open across the condensate's return to the mill (review of #1478) |
| 2026-12-24 | scripts/balance.py, process/, equipment list, lca/, DESIGN.md D-007 and D-011 | evaporator heat balance closed: a vapour condenser of 16.0 MW (Q19), the must cooler at its full 36.1 MW (Q13), cooling water 167.0 instead of 144.4 MW; share of the live steam used or lost 82.8 %, not 80.2 % | 16.9 MW of first-effect vapour and 5.6 MW of flash had no destination (review of #1478) |
| 2026-12-24 | DESIGN.md D-013, markets/ethanol.yaml | India's sugarcane route takes the process as a marked proxy, no longer as a direct supplier | the share counts juice, sugar and syrup, the process ferments juice alone (review of #1478) |
| 2026-12-24 | lca/, process.yaml, README.md, DESIGN.md, tests | preliminary gate-to-gate LCI (energy allocation between ethanol and surplus electricity, cane a recorded gap, all carbon biogenic), the Atlas manifest, D-001 to D-014, limits and open items, the library's tests, benchmarks, coverage and markets | concept deliverables (#1478) |
| 2026-12-24 | process/, scripts/balance.py, equipment/equipment-list.yaml | components, reactions and the flowsheet from cane to anhydrous ethanol with the bagasse boiler (5 blocks, 23 steps), three recycles and two design specifications; the steam cycle, the duties and a second material balance in the script; BFD, PFD, design basis, equipment list | the autonomous distillery of the issue's plan (D-001 to D-012) |
| 2026-12-24 | all | scaffold from cheme init (core 1.17.0) | start of the case (#1478) |
