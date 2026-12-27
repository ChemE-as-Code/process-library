# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-25 | balance script, flowsheet Q4, Q10, Q11, process.yaml, lca/, BFD, PFD | the acid's heat of dilution from our own correlation, fitted to formation enthalpies of single JANAF tables (SRC-12), in place of a transcribed table (SRC-11, withdrawn); Q4 213.1 to 213.5 kW, Q10 6.3 to 6.8 kW, Q11 28.7 to 29.3 kW | review of the pull request: no third-party table in the library (D-008) |
| 2026-12-25 | flowsheet, balance script, recipe, lca/, BFD, PFD | nitrogen balanced as a feed (S40 to S42); absorber tail gas saturated at 303 K, the rest of its benzene condensed (S43) and incinerated; ring closure and drowning on one enthalpy balance; formation enthalpies and acid dilution from named sources | the tail gas was a pure benzene vapour that cannot exist, nitrogen never left, 40 % of the dilution heat was lost (D-007, D-008, D-010) |
| 2026-12-24 | all | new concept entry: flowsheet, reactions, recipe, balance script, preliminary LCI | issue #1465 |
