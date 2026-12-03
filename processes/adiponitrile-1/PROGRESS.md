# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-03 | library shared files (coverage.yaml, docs/coverage.md, REFERENCE.md, benchmarks/nitrogen-organics.yaml, tests), processes/hexamethylenediamine-1 (lca/mappings.yaml, lca/lca.yaml and outputs, process.yaml, README.md, DESIGN.md, PROGRESS.md), processes/polyamide-66-1 (DESIGN.md, PROGRESS.md) | coverage item adiponitrile at rank 148; the REFERENCE row; KPIs adn-specific-acrylonitrile (bound to US 3 898 140 A's selectivities) and adn-specific-electricity (no open reference); hexamethylenediamine-1's adiponitrile linked to this entry's product | issue #673: the entry's shared rows and its consumer's link |
| 2026-12-03 | lca/, process.yaml, README.md, DESIGN.md, equipment/ | preliminary gate-to-gate LCI (acrylonitrile to acrylonitrile-1, nitrogen to asu-1, steam as heat; off-gas, cuts, salts and anode steel gaps), the Atlas manifest, the public README, D-001 to D-010 with the core features used and limits L-1 to L-5, the equipment list | concept deliverables (#673) |
| 2026-12-03 | process/cells.yaml, process/flowsheet.yaml, scripts/balance.py | the cells' Faraday balance (379 cells, 20.02 kA, 4.0 V, current efficiency 0.834; 30.35 MW DC, 26.9 MW heat); the rectifiers, the emulsion circulation, the column duties and the product cooler from the script (D-004, D-008) | the energy core does not calculate in the flowsheet |
| 2026-12-03 | process/ | materials, four reactions written with the anode's oxygen, the flowsheet: three design specifications (rate, the organic phase's water, the off-gas's oxygen), the acrylonitrile recycle's tear, EL101 by selectivities, five component separators (D-003 to D-007) | the EHD route (US 4 789 442 A, US 3 898 140 A) |
| 2026-12-03 | all | scaffold from cheme init (core 1.13.0) | start of the case (#673) |
