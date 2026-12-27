# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-24 | DESIGN.md, README.md | R-101's duty difference against DWSIM (167 and 212 kW) no longer explained by the heat capacity; recorded as unresolved in the open items (O-8); no value changed | review of #1439 (D-011) |
| 2026-12-24 | process/, scripts/balance.py, equipment/, lca/, DESIGN.md | V-201 an adiabatic equilibrium flash (351.6 K) and new vent condenser E-202 (S28, S29, Q11 2.0 kW) in place of an assumed vent far from saturation; S20 in equilibrium with S19; C-301's side draw S25 at its bubble point 405.1 K (was 406.15); Q7 210.2 (208.5), Q8 194.6 (196.1), Q9 362.9 (363.7), Q10 74.6 kW (75.5); the script checks every stream's phase; DWSIM, BFD, PFD and LCI redone | review of #1439 (D-006 to D-008) |
| 2026-12-24 | process/flowsheet.yaml, process/simulation.yaml, equipment/, DESIGN.md | S4's 550 kPa(a) marked assumed: US 9,126,901 B2 gives 5 bar (500 kPa), the other 50 kPa are an allowance for R-101's pressure drop; no value changed | review of #1439 (D-004) |
| 2026-12-24 | process/, scripts/balance.py, equipment/, lca/, DESIGN.md | C-101: reflux in equilibrium with the saturated gas instead of the gas's composition, aminonitrile overhead 0.121 % (was 0.07 %), Q3 23.3 (8.8) and Q2 156.6 kW (141.9); E-301 at S19's dew point 403.0 K (was 400.15), Q7 208.5 (206.4) and Q8 196.1 kW (198.3); C-301 minimum reflux 6.94 (6.82); DWSIM, BFD, PFD and LCI redone | review of #1439 (D-005, D-007, D-008, D-011) |
| 2026-12-24 | process.yaml, DESIGN.md, README.md, safety/README.md, lca/ | manifest, decisions D-001 to D-012, hazards, preliminary LCI linked to acrylonitrile-1, methylamines-1, hydrogen-1 and chlor-alkali-1 | new library entry (#1439) |
| 2026-12-24 | process/simulation.yaml, process/simulation-run.json | DWSIM cross-check of the addition reactor, C-101, E-102 and the splitter; C-301 tried and not converged | independent check of the balance (D-011) |
| 2026-12-24 | process/, scripts/balance.py, equipment/ | materials, four reactions, the flowsheet with one tear, two design specifications, two conversion steps and five separators; duties, refluxes and checks by the script; BFD, PFD, equipment list (D-002 to D-009) | US 9,079,823 B2's route and rates |
| 2026-12-24 | all | scaffold from cheme init (core 1.17.0) | start of the case |
