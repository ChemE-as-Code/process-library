# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-16 | lca/, README.md, process/flowsheet.yaml (S14, S15 two-phase), process.yaml, plant.yaml, DESIGN.md (D-007, D-012, D-013, I-06 to I-09) | review fixes: preliminary LCI scope and inventory added; letdown outlets declared two-phase (vapour fraction 0.209, 0.227); boiling-point citation and the -33 C wording corrected; open items for the 174 C discharge, the empty equipment list and registration; README with the disclaimer; inventory keys follow the flowsheet terminals | independent review |
| 2026-12-16 | scripts/ammonia_terminal_balance.py, process/flowsheet.yaml | the CoolProp loop balance of D-006 added as a balance script (balance-output contract); 47 cited values name it and `check_balance_scripts.py --strict` reproduces them (recycle 5 kg/h or 0.04 % lower than the hand run, S12 NH3 fraction corrected); only S12 composition changed | D-006, ADR 0027 |
| 2026-12-16 | process/flowsheet.yaml, DESIGN.md (D-011, D-012), process.yaml | DWSIM run of the loop tried and not used (flash vessel adds 318 kW, 0.15 K saturation offset flips phases); plant values stay the hand estimate; three letdown valves LV1-LV3 added to the flowsheet with hand-estimate stream values; BFD/PFD rebuilt | D-011, D-012 |
| 2026-12-16 | all, chemicals (none new) | entry built from the sourced concept draft: scaffold with cheme init (1.17.0), publication public, issue #1412 referenced, Ullmann values rechecked against the article (tank types and sizes, 1.1-1.2 bar, -33 C, 20 days, 50 mL/kg, 25 %, 0.2 % water, 80 kWh/t) | PORT of the draft |
| 2026-12-10 | all | draft process folder from the Ullmann dossier (design basis, materials, flowsheet, narrative, DESIGN.md, DRAFT-NOT-FOR-PUBLICATION.md); BFD and PFD built; mass and component balances closed; cheme validate 0 errors, 0 warnings | stage 6: dossier to library process draft (candidate issue #1412) |
