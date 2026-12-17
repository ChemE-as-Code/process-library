# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-17 | process.yaml, README.md, DESIGN.md, process/narrative.md; benchmarks/aromatics.yaml, markets/cyclohexane.yaml, coverage.yaml, docs/coverage.md, tests/test_markets.py; isopropanol-1 lca/mappings.yaml | manifest, decisions D-001 to D-014 and open items, narrative; three benchmark KPIs (no open reference), the GLO market, coverage rank 192 (provisional); isopropanol-1's feed:CYH linked to product:CYHP | publish the concept entry (#1739) |
| 2026-12-17 | lca/lca.yaml, lca/mappings.yaml, lca/ outputs (generated), scripts/hand_balance.py | gate-to-gate LCI per kg cyclohexane, exergy allocation (cyclohexane 98.5 %, steam 1.5 %), benzene from hda-1, hydrogen from hydrogen-1, 9 reported gaps | D-013 |
| 2026-12-17 | process/simulation.yaml, process/flowsheet.yaml, process/BFD.xml, process/PFD.xml (generated), equipment/equipment-list.yaml | DWSIM run (Peng-Robinson, two tears, converged); stabiliser column replaced by a heated flash pair; export steam 600 kPa(a); values filled, BFD/PFD built; 11 listed items | D-007, D-008, D-011 |
| 2026-12-17 | process/*.yaml, scripts/hand_balance.py | design basis, materials, reactions, flowsheet (4 blocks, 15 steps), hand balance and equilibrium check | concept design to a balanced PFD (#1739) |
| 2026-12-17 | (all) | scaffold from cheme init (core 1.17.0) | start of the plant folder |
