# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-13 | DESIGN.md D-012, L-1, L-4, L-8, D-007, D-008, process/simulation.yaml, simulation-run.json, materials.yaml, flowsheet.yaml, reactions.yaml, scripts/balance.py, README.md, process.yaml, lca/ | DWSIM run of the finishing column C-302 with user-defined compounds (PR, rigorous column; reboiler 1014 kW, condenser 1090 kW); new product cooler E301, stream S26, Q9; C-302 duties and S24 state now calculated by DWSIM, TCP overhead recovery 1 % -> 0.068 %; the balance script's Watson argument order and latent-heat unit factors corrected (hypochlorination heat -257 -> -230 kJ/mol, steam 1.56 -> 1.81 kWh/kg, cooling water 2.39 -> 2.57); the other sections stay propagated | core ADR 0106 (user-defined compounds); the DWSIM duties exposed the script's error |
| 2026-12-13 | DESIGN.md D-011, process/simulation.yaml, README.md | DWSIM tried on the drying and finishing columns: not run, compounds missing from its database (ECH, dichloropropanols) and an electrolyte stripper feed; recorded | the maintainer asked for simulations where a package covers the section |
| 2026-12-13 | whole folder | concept build: design basis, materials, reactions, flowsheet (propagated), balance script, BFD/PFD, equipment list, LCA, DESIGN.md, tests, registration | new library process, issue #1119 |
