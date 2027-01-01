# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-31 | D-014, D-001, deployments, process.yaml, README.md, coverage | Recorded historical route and scale evidence and separate Shell finishing. Site bases remain OPEN. | #1119 |
| 2026-12-27 | D-013, materials, flowsheet, diagrams, LCA, tests | Adopted Aspen TCP carry-over and measured dichloropropanol boiling points. Rechecked product purity. | #2068 |
| 2026-12-26 | DESIGN.md D-013, process/aspen/epichlorohydrin-1.inp and .bkp, epichlorohydrin-1-nrtl.inp, process/simulation.aspen-plus.yaml, simulation-run.aspen-plus.json and .md | Aspen Plus V14 cross-check of the finishing column C-302 (RADFRAC, PENG-ROB, chloroether user-defined with the plant's estimates): reboiler 1019.5 kW (DWSIM 1014.2), condenser 1100.7 kW (1090.0), top 361.0 K, bottom 374.7 K, trichloropropane in the product 3.0 ppm (0.55); informative NRTL case (databank pairs all zero): 1142 and 1047 kW; no design value changed | Aspen cross-check backlog, library issue 1942 |
| 2026-12-13 | DESIGN.md D-012, L-1, L-4, L-8, D-007, D-008, process/simulation.yaml, simulation-run.json, materials.yaml, flowsheet.yaml, reactions.yaml, scripts/balance.py, README.md, process.yaml, lca/ | DWSIM run of the finishing column C-302 with user-defined compounds (PR, rigorous column; reboiler 1014 kW, condenser 1090 kW); new product cooler E301, stream S26, Q9; C-302 duties and S24 state now calculated by DWSIM, TCP overhead recovery 1 % -> 0.068 %; the balance script's Watson argument order and latent-heat unit factors corrected (hypochlorination heat -257 -> -230 kJ/mol, steam 1.56 -> 1.81 kWh/kg, cooling water 2.39 -> 2.57); the other sections stay propagated | core ADR 0106 (user-defined compounds); the DWSIM duties exposed the script's error |
| 2026-12-13 | DESIGN.md D-011, process/simulation.yaml, README.md | DWSIM tried on the drying and finishing columns: not run, compounds missing from its database (ECH, dichloropropanols) and an electrolyte stripper feed; recorded | the maintainer asked for simulations where a package covers the section |
| 2026-12-13 | whole folder | concept build: design basis, materials, reactions, flowsheet (propagated), balance script, BFD/PFD, equipment list, LCA, DESIGN.md, tests, registration | new library process, issue #1119 |
