# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-16 | process/simulation.yaml, process/flowsheet.yaml, process/simulation-run.json, DESIGN.md (D-011), process.yaml | DWSIM run (Peng-Robinson, one tear) of the refrigeration loop, converged and filled; three letdown valves LV1-LV3 added to the flowsheet; tank and wash outlets set by rule; feed rate iterated to close the tank; BFD/PFD rebuilt | D-011; weak spots recorded (FL heat input 318 kW, inert solubility, condenser level) |
| 2026-12-16 | all, chemicals (none new) | entry built from the sourced concept draft: scaffold with cheme init (1.17.0), publication public, issue #1412 referenced, Ullmann values rechecked against the article (tank types and sizes, 1.1-1.2 bar, -33 C, 20 days, 50 mL/kg, 25 %, 0.2 % water, 80 kWh/t) | PORT of the draft |
| 2026-12-10 | all | draft process folder from the Ullmann dossier (design basis, materials, flowsheet, narrative, DESIGN.md, DRAFT-NOT-FOR-PUBLICATION.md); BFD and PFD built; mass and component balances closed; cheme validate 0 errors, 0 warnings | stage 6: dossier to library process draft (candidate issue #1412) |
