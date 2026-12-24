# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-16 | scripts/, DESIGN.md, equipment/, process/design-basis.yaml, process.yaml, README.md | independent review: scripts/decanter_lle.py removed (it held a transcribed coefficient set, which ADR 0037 forbids, and fed no flowsheet value); the decanter split now cited to scripts/balance.py everywhere; the acid's phase corrected; I-01 closed, I-06 opened | D-007, I-06 |
| 2026-12-16 | coverage.yaml, docs/coverage.md, process.yaml | ethyl-acetate added to the coverage roadmap at the provisional rank 187; summary shortened inside the 400-character schema limit | I-01 |
| 2026-12-16 | DESIGN.md, process/design-basis.yaml, process.yaml, README.md | the off-specification acid stated as an open gap, the reactive column's duties stated as assumed and as 90.5 % of the steam, the NRTL parameter difference recorded | D-012, L-2 |
| 2026-12-16 | lca/ | preliminary gate-to-gate LCI per kg of ester (lca.yaml, mappings.yaml, `cheme assess lca --write`) | D-011 |
| 2026-12-16 | DESIGN.md, README.md, process/narrative.md, equipment/equipment-list.yaml | decisions D-001 to D-012, limits, ASSUMED list; narrative and equipment list for the four blocks | concept documentation |
| 2026-12-16 | process/simulation.yaml, process/flowsheet.yaml, scripts/balance.py | DWSIM run (NRTL) of the hybrid flowsheet, recycle closed by hand to a fixed point; 12.54 t/h ester at 99.93 wt%, but about 340 ppm acetic acid, off the source's below-100-ppm specification (D-012) | D-005, D-009 |
| 2026-12-16 | process/*.yaml, process.yaml, plant.yaml | new process ethyl-acetate-1 (issue 1476): materials, reaction, design basis, flowsheet, manifest | D-001 to D-004 |
