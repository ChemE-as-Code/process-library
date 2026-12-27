# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-27 | DESIGN.md D-015, equipment/equipment-list.yaml, process/flowsheet.yaml | Adopted rigorous column sizing and marked S32 for design at 450 K | #1946, preserve the DWSIM balance |
| 2026-12-24 | `process/aspen/` (`.inp`, `.bkp`, `volatility-study/`), `process/simulation-run.aspen-plus.*`, DESIGN.md D-014, L-7, L-9 | Aspen's heavies are n-hexyl acetate as in DWSIM (D-014), cross-check recorded again; C-201 relative volatilities from Antoine fits, Aspen and DWSIM, RADFRAC scans on NRTL and an ideal liquid: C-201 stays 36/10/R15 | issue #1946 items 2 and 3 |
| 2026-12-22 | process.yaml, lca/lca.yaml, lca/, ../../tests/test_oxo_butanols_1.py | the stated n-butanol purity (99.7 wt%) and heavy ends S32 (0.0101 kg/kg) follow the rigorous C-203 of D-012, which keeps the heavies out of the product; LCA rewritten | main's failing library and validate jobs |
| 2026-12-13 | `lca/`, `process.yaml`, README, DESIGN.md | preliminary gate-to-gate LCI per kg n-butanol, energy allocation with isobutanol and off-gas; documentation written | issue #878 |
| 2026-12-13 | `process/simulation.yaml`, `process/flowsheet.yaml`, `scripts/balance.py`, BFD, PFD | C-201 to C-203 and coolers solved in DWSIM 9.0.5 (NRTL); duties of the other steps by the balance script; sheets built | the columns need a property package; the oxo and hydrogenation steps have none |
| 2026-12-13 | `process/*.yaml`, `equipment/equipment-list.yaml` | oxo loop, hydrogenation loop and three alcohol columns with three design specifications and two tears, propagated | a butanols plant of its own (D-001) |
| 2026-12-13 | folder | created from `n-butyraldehyde-1` and rewritten | issue #878 |
