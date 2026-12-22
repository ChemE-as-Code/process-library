# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-18 | flowsheet S30/S32, scripts/balance.py, DESIGN.md, reactions.yaml, process.yaml, lca, benchmarks, markets/acetone.yaml, coverage.yaml | Review fixes: stack set to E-103's inlet plus 30 K (603 K, ASSUMED) instead of P8's 453 K, fuel 159 -> 173 kg/h, CO2 0.070 -> 0.076 kg/kg; selectivity's source basis (70 wt% conversion) stated and marked ASSUMED at 90 %; Tohaneanu credited only for temperatures, outlet pressure and conversion; excess air 18 %; SRC-6 on the ADR 0037 pattern; P8 LP steam KPI bound to gross use (1.767); regional-install effect of the GLO acetone market on five consumers stated (O-6); ADR 0070 allocation section in lca/README.md | independent review of #1908 |

| 2026-12-17 | whole folder, shared library files | First concept entry: design basis, materials, reactions, flowsheet with closed mass and energy balances (`cheme process propagate --fill`, `scripts/balance.py`), BFD/PFD, equipment list, narrative, DESIGN.md D-001 to D-010, NOTICE.md for the Rotterdam dataset, LCI dataset (`cheme assess lca --write`); hydrogen grade in chemicals/chemicals.yaml, energy allocation in lci/mappings.yaml, second supplier in markets/acetone.yaml, KPIs in benchmarks/oxygenates.yaml, coverage rank 192 | issue #1908: acetone by isopropanol dehydrogenation with hydrogen co-product, cross-checked with node P8 of the Port of Rotterdam dataset (#1887) |
