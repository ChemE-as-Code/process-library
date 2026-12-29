# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-29 | LCI | Link the 30 wt% solution to sodium-methoxide-1 | Matching solution mass basis (#1737) |
| 2026-12-16 | process/simulation.yaml, scripts/check_columns.py, check_energy.py, check_common.py, DESIGN.md D-013 D-014, README, process.yaml, design-basis, equipment notes | DWSIM model of the CO compressor K-101 alone (1 of 9 steps, 414 of 8469 kW, 4.9 %, fills no value); hand checks of columns, energy, reactor, vent on open data: reactor cooler 2429 kW is 25 % high on a liquid-DMA basis, reflux ratios survive | cross-check; the DWSIM run is small, the arithmetic findings are the point |
| 2026-10-28 | lca/lca.yaml, lca/mappings.yaml, lca/*.csv, dataset.yaml, manifest.json | preliminary gate-to-gate LCI per kg DMF: 12 exchanges from the flowsheet, 11 declared gaps with the background to connect; inventory, coverage and balance written (D-012) | issue #127 scope step 4 |
| 2026-10-28 | process.yaml | manifest filled (internal, concept, unreviewed, references); impurity entries without inventory keys | Atlas manifest; avoid a wrong CO-to-hydrogen link |
| 2026-10-28 | process/*.yaml, BFD, PFD, equipment list, scripts/dmf_balance.py, DESIGN.md | design basis, reactions (sourced conversions), balanced BFD/PFD (3 blocks, 9 steps, 17 material and 11 energy streams), equipment list (16 items) | issue #127 scope steps 1-3, 5 |
| 2026-10-28 | (folder) | scaffold from cheme init | start of case dmf-1 |
