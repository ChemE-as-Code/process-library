# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-24 | DESIGN.md, process.yaml, README.md, process/design-basis.yaml, equipment/, control/, scripts/balance.py | the claim that the gas behind the reactor is outside the flammable range withdrawn: it compared with ethane in nitrogen and air at 26 C only; hold H-1 extended to the actual mixtures from the mixer to the tail gas, with the oxygen in the demethaniser overhead when R-201 fails (D-014) | review of #1479 |
| 2026-12-24 | lca/, scripts/balance.py, DESIGN.md | boiler feed water of the exported steam 1.53 instead of 0.17 t/MWh, from IAPWS-95 enthalpies; still a declared exclusion, stated as not small (D-011) | review of #1479 |
| 2026-12-24 | process/, scripts/balance.py, equipment/, lca/, process.yaml, README.md, DESIGN.md | reactor on one window of one pilot run: conversion 52.3 %, all four selectivities from the run's own plot, oxygen feed reconciled with its measured residual oxygen (0.70 mol% dry; the model had 1.6); ethylene loss in R-201 0.5 to 0.2 %, bounded by the oxygen; everything downstream, the duties, the DWSIM check and the LCI recalculated (D-004, D-007) | review of #1479 |
| 2026-12-24 | DESIGN.md | CO to oxygen corrected: 2 mol of CO per mol of O2 is stoichiometric, SRC-5 counts per oxygen atom (D-007) | review of #1479 |
| 2026-12-24 | piping/line-list.yaml, control/instrument-list.yaml, scripts/line_sizes.py | 51 lines with first-pass DN and 66 instrument functions; the DN check (D-016) | review of #1479 |
| 2026-12-24 | lca/, process.yaml, README.md, DESIGN.md, equipment/ | preliminary gate-to-gate LCI (oxygen to asu-1, exergy allocation over ethylene, acetic acid and exported steam, catalyst a gap), the Atlas manifest, D-001 to D-015 with the hold H-1, the equipment list | concept deliverables (#1479) |
| 2026-12-24 | process/simulation.yaml, scripts/balance.py | DWSIM cross-check of the gas side and the C2 splitter; the splitter's reflux ratio raised from 5.0 to 6.1 on its minimum reflux (D-009, D-012) | a second solution where one is possible |
| 2026-12-24 | process/, scripts/ | materials, reactions and the flowsheet with four recycles and six specifications; balance.py (duties, temperatures, checks) and extraction.py (UNIFAC-LLE); BFD and PFD built (D-001 to D-011) | the route of D-001 |
| 2026-12-24 | all | scaffold from cheme init (core b20bbccd) | start of the case |
