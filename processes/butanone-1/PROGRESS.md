# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-26 | process/flowsheet.yaml, BFD, PFD, scripts, equipment list, lca, DESIGN.md D-009 | V-202's vent S37 set to the modified UNIFAC equilibrium at 313.15 K and 380 kPa(a) (butanone 19.23 kPa, water 7.04 kPa; before 42.0 and 5.5); material and energy balances, hydrogen co-product (477.4 kg/h, 93 122 kJ/kg) and LCA follow; `scripts/check_columns.py` and `tests/test_butanone_1.py` check both partial pressures | review of issue #736's pull request |
| 2026-12-24 | process/flowsheet.yaml, BFD, PFD, scripts, equipment list, lca, DESIGN.md D-013 | C-204 designed as its own step: boil-up 1.3 times the minimum, 3 of 8 stages for 0.117 wt% butanone; overhead condensed (E-210), collected (V-203) and pumped (P-202) back to the 380 kPa(a) decanter as S47, a fifth tear; its steam, cooling water and power as Q24, Q25 and P7; `scripts/check_columns.py` checks boil-up, purity, recycle closure and pump | review of issue #736's pull request |
| 2026-12-24 | whole folder, shared library files | First concept entry: design basis, materials, reactions, flowsheet with closed balances (`cheme process propagate --fill`, `scripts/balance.py`), column check (`scripts/check_columns.py`), BFD/PFD, equipment list, narrative, DESIGN.md D-001 to D-012, LCI dataset (`cheme assess lca --write`); 2-butanol, di-sec-butyl ether, raffinate-3, heavy ends and a hydrogen grade in chemicals/chemicals.yaml, energy allocation in lci/mappings.yaml, markets/butanone.yaml, KPIs in benchmarks/oxygenates.yaml, an unranked coverage entry (ADR 0073) | issue #736: a sourced butanone producer for hydrazine-1 (`feed:MEKF`) |
