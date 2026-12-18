# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-17 | `lca/mappings.yaml`, `lca/lca.yaml` | naphtha linked explicitly to refinery-distillation-1; allocation deviation stated; `cheme assess lca --write` rerun | the slug naphtha has two Atlas producers; the strict LCI build asks for the deviation (D-020) |
| 2026-12-17 | library `benchmarks/olefins.yaml`, `markets/`, `coverage.yaml`, `butadiene-1/lca/mappings.yaml` | three KPIs (ethylene and propylene per naphtha against the Rotterdam node, direct CO2 without an open reference); proxy of the China steam-cracking routes; coverage row; butadiene-1's crude C4 relinked here | library integration of #1905 |
| 2026-12-17 | `DESIGN.md`, `README.md`, `NOTICE.md` | decisions D-001 to D-021, ASSUMED summary, open items; README with disclaimer and hazards; CC BY 4.0 attribution of the Rotterdam dataset | documentation of the concept entry |
| 2026-12-17 | `lca/` | gate-to-gate LCI, exergy allocation over five hydrocarbon products and SHP steam (D-016, D-020) | brief: LCA dataset by `cheme assess lca --write` |
| 2026-12-17 | `process/*.yaml`, `equipment/equipment-list.yaml`, `scripts/balance.py`, BFD, PFD | concept flowsheet of the naphtha cracker with closed element and energy balances; BFD and PFD generated | issue #1905 |
