# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-17 | scripts/loop_pressure_drop.py (new), scripts/aniline_balance.py, process/flowsheet.yaml, process/design-basis.yaml, equipment/, piping/, process/*.xml, lca/, DESIGN.md (D-014, SRC-8..SRC-11), NOTICE.md, process.yaml | recycle loop pressure drop calculated item by item (36 kPa + 25 % allowance = 45 kPa) instead of the unsourced 160 kPa; K-101 409 -> 454 kPa(a), 1.94 MW (was 6.48 MW); electricity 0.084 kWh/kg (was 0.265); cooling water 1.195 kWh/kg (was 1.377); reactor inlet 431 kPa(a); loop lines PG-106..PG-109 resized; BFD/PFD and LCA regenerated | issue #1898 (Rotterdam comparison #1887) |
| 2026-10-28 | DESIGN.md, PROGRESS.md, lca/README.md | decisions D-001..D-013, source register, basis, method and dependency tables, missing registry entries | record of the concept run (issue #148) |
| 2026-10-28 | lca/ | lca.yaml (FU 1 kg aniline, gate-to-gate, backgrounds unmapped, exergy allocation with the steam export), mappings.yaml (no overrides yet), inventory, gaps, dataset, manifest written by cheme assess lca | preliminary gate-to-gate LCI |
| 2026-10-28 | process/flowsheet.yaml, scripts/aniline_balance.py | decanter cooler Q12 (0.48 MW) added | closes the plant energy balance to the pump work |
| 2026-10-28 | equipment/, piping/, process/design-basis.yaml, process.yaml, process/simulation.yaml | lists for the PFD items, design basis, Atlas manifest (internal), R-101 declared adiabatic | concept deliverables |
| 2026-10-28 | process/ (materials, reactions, catalysts, flowsheet, BFD, PFD), scripts/aniline_balance.py, scripts/allocation_exergy.py | components, three reactions, Pd catalyst, balanced flowsheet with recycle, generated BFD/PFD | balanced concept PFD |
| 2026-10-28 | all | scaffold from cheme init and the process.yaml template | start of the case |
