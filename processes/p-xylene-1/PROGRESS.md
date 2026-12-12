# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-12 | lca/, process.yaml | preliminary gate-to-gate LCI per kg p-xylene (cheme assess lca --write), energy allocation with mass compared; Atlas links in lca/mappings.yaml (btx-1 xylenes, hydrogen-1, steam, fired heat); desorbent make-up a gap | D-013 |
| 2026-12-12 | process/simulation.yaml, process/flowsheet.yaml, process/*.xml | DWSIM balance (cheme process simulate --fill): three tears converged, C-102 and C-201 rigorous, the other columns shortcut; make-up hydrogen 300 kg/h with a 5 % purge; BFD and PFD built | D-004, D-011 |
| 2026-12-12 | process/, equipment/, DESIGN.md | design basis, materials, reactions, flowsheet (4 blocks, 31 steps), equipment list, narrative, decisions D-001 to D-014 | issue #1102, clean-room build from open sources |
| 2026-12-12 | all | scaffold from templates/process and cheme init (cheme-as-code 1.17.0) | start of the case |
