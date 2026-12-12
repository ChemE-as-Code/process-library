# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-12 | lca/, process.yaml, scripts/allocation_exergy.py | preliminary gate-to-gate LCI per kg acrolein (cheme assess lca --write), HP steam allocated by exergy (92.5 % to acrolein); Atlas links in lca/mappings.yaml (propylene-pdh-1, boiler steam, steam heat); power, cooling water, inhibitor, catalyst and treatments are gaps | D-014 |
| 2026-12-12 | DESIGN.md, README.md, process/design-basis.yaml, process/narrative.md | decisions D-001 to D-014 with the source register, hazard decision (D-013), design basis, narrative | issue #826, clean-room build from open sources |
| 2026-12-12 | process/simulation.yaml, scripts/acrolein_balance.py | DWSIM model of the gas section (Peng-Robinson as recorded substitute, recycle torn at S12, converged, energy closure); recovery duties by the balance script (ADR 0027 contract) | D-008, D-012 |
| 2026-12-12 | process/, equipment/ | materials, reactions, flowsheet (5 blocks, 16 steps, three tears, five design specifications converged by propagate), BFD and PFD built, equipment list | D-002 to D-010 |
| 2026-12-12 | all | scaffold from the library template and cheme init (cheme-as-code 1.17.0) | start of the case |
