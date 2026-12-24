# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-18 | scripts/loop_pressure_drop.py, scripts/aniline_balance.py, process/flowsheet.yaml, process/*.xml, pac/, lca/, equipment/, piping/, DESIGN.md (D-009, D-013, D-014, SRC-9), NOTICE.md, process.yaml | review of D-014: bed sized from SRC-1 example 3's loading as in D-011 (22 m3 at an ASSUMED 1.0 kg/l), spherical particle shape marked ASSUMED, inert-bed source wording corrected, line heads added for PG-107 and the two-phase PG-111, exchanger tubes at least one 6.1 m pass; loop drop 43 kPa + 25 % = 54 kPa (range 36-92), K-101 409 -> 463 kPa(a), 2.31 MW, electricity 0.099 kWh/kg, cooling water 1.210 kWh/kg, E-102/E-104 30.7/19.5 MW, reactor feed 439 kPa(a); LP steam raising in E-104 dropped (393 K inlet); dataset title in the CC BY attribution corrected | review of PR #1920 |
| 2026-12-17 | scripts/loop_pressure_drop.py (new), scripts/aniline_balance.py, process/flowsheet.yaml, process/design-basis.yaml, equipment/, piping/, process/*.xml, lca/, DESIGN.md (D-014, SRC-8..SRC-11), NOTICE.md, process.yaml | recycle loop pressure drop calculated item by item instead of the unsourced 160 kPa (numbers as revised on 2026-12-18); K-101 was 6.48 MW, electricity 0.265 kWh/kg, cooling water 1.377 kWh/kg; loop lines PG-106..PG-109 resized; BFD/PFD and LCA regenerated | issue #1898 (Rotterdam comparison #1887) |
| 2026-10-28 | DESIGN.md, PROGRESS.md, lca/README.md | decisions D-001..D-013, source register, basis, method and dependency tables, missing registry entries | record of the concept run (issue #148) |
| 2026-10-28 | lca/ | lca.yaml (FU 1 kg aniline, gate-to-gate, backgrounds unmapped, exergy allocation with the steam export), mappings.yaml (no overrides yet), inventory, gaps, dataset, manifest written by cheme assess lca | preliminary gate-to-gate LCI |
| 2026-10-28 | process/flowsheet.yaml, scripts/aniline_balance.py | decanter cooler Q12 (0.48 MW) added | closes the plant energy balance to the pump work |
| 2026-10-28 | equipment/, piping/, process/design-basis.yaml, process.yaml, process/simulation.yaml | lists for the PFD items, design basis, Atlas manifest (internal), R-101 declared adiabatic | concept deliverables |
| 2026-10-28 | process/ (materials, reactions, catalysts, flowsheet, BFD, PFD), scripts/aniline_balance.py, scripts/allocation_exergy.py | components, three reactions, Pd catalyst, balanced flowsheet with recycle, generated BFD/PFD | balanced concept PFD |
| 2026-10-28 | all | scaffold from cheme init and the process.yaml template | start of the case |
