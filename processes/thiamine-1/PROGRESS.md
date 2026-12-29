# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-10 | scripts/lca_chain.py, scripts/lca_range.py, lca/screening/, DESIGN.md D-019, README.md, lca/README.md | screening chain: library upstream entries linked recursively, ten Tier 0 proxies, the wastes' carbon; 25.6 kg CO2-eq/kg, range 17.5 to 42.4 | a thiamine footprint for cocarboxylase-1's chain (ADR 0029: the library result keeps no total) |
| 2026-12-10 | all | review fixes: formylation without CO (65 %), acid-opening water, NaOH 1.05 mol, oxidation in water with the 907 kJ/mol heat and hazard register, recrystallisation, neutralisations, utilities on their steps, CO2 vent and landfill in the LCI, nitrogen-organics family, test file, LF line endings; checked with the library pin 067587f | independent review of 2026-12-10 |
| 2026-12-10 | all | first concept version: materials (37 components), reactions (19), flowsheet (10 blocks, 40 steps, 8 recycles) from scripts/thiamine_balance.py, BFD and PFD, PMI, cradle-to-gate LCI with mappings and gaps, DESIGN.md D-001 to D-017 | issue #1408, priority build P5; core 067587f (library pin; first built on main 2513faf) (1.14.0 line) |
| 2026-12-10 | all | scaffold from cheme init (core 067587f (library pin; first built on main 2513faf)) | start of the case |
| 2026-12-29 | LCI | Link the 30 wt% solution to sodium-methoxide-1 | Matching solution mass basis (#1737) |
