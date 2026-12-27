# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-24 | README.md, equipment/equipment-list.yaml (R-101) | Flammability statement qualified: the ambient-temperature Le Chatelier screening does not establish whether the feed is outside the flammable range at reactor conditions; no value changed | review of #1506 |
| 2026-12-24 | DESIGN.md D-006 | Return of the unconverted ammonia corrected from 98 to 99.49 %, the flowsheet's S19 over S9, with the make-up balance; no flowsheet or LCI value changed | review of #1506 |
| 2026-12-24 | process/, BFD, PFD, scripts/balance.py, lca/, DESIGN.md D-008, D-009, D-011 | The 3 % casing loss of H-401 (24 kW) is its own stream Q15 and no longer counted as steam: Q6 447 to 423 kW, bought steam 5.23 to 5.25 kWh/kg | review of #1506 |
| 2026-12-24 | lca/, DESIGN.md D-011 | Preliminary gate-to-gate LCI per kg phthalonitrile, one product, no allocation; o-xylene and ammonia linked to p-xylene-1 and ammonia-1 | #1506 |
| 2026-12-24 | equipment/equipment-list.yaml, DESIGN.md D-010 | Concept equipment list, one tag or more per PFD step | #1506 |
| 2026-12-24 | process/, BFD, PFD, scripts/balance.py, DESIGN.md D-001 to D-009 | Design basis, materials, reactions, catalyst, flowsheet (6 blocks, 20 steps) with three design specs and four recycles converged; duties by core and the balance script | concept stage of #1506 |
| 2026-12-24 | all | Scaffold from `cheme init` (core 1.17.0) and the process.yaml template | start of phthalonitrile-1 (#1506) |
