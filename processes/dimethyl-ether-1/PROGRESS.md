# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-17 | benchmarks/oxygenates.yaml (library) | KPIs dme-specific-methanol, -heat, -electricity with the Rotterdam node M4 and permit references, bound to the dataset, each outside its single-value reference with the reason | issue #951, benchmarks against independent sources (D-010) |
| 2026-12-17 | lca/ | lca.yaml, mappings.yaml; `cheme assess lca --write`: gate-to-gate inventory per kg of DME, every background a declared gap in core's study, methanol linked to methanol-1 in the Atlas build | preliminary LCI (D-011) |
| 2026-12-17 | DESIGN.md, README.md, NOTICE.md, process.yaml | source register, D-001 to D-011, the ASSUMED register and open items; the Rotterdam dataset's attribution | concept documentation |
| 2026-12-17 | process/BFD.xml, process/PFD.xml | generated with `cheme process build` | concept BFD/PFD |
| 2026-12-17 | process/simulation.yaml, process/flowsheet.yaml, equipment/equipment-list.yaml | DWSIM balance (NRTL): E-100 dropped (three tears did not converge), both columns shortcut models (the rigorous DME column did not converge), reactor adiabatic; `simulate --fill` converged in 7 iterations; equipment notes updated | D-005, D-006 |
| 2026-12-17 | scripts/equilibrium.py | equilibrium constant and adiabatic outlet of R-101 on open ideal-gas data; 80 % below the 0.84 to 0.85 equilibrium | D-004 |
| 2026-12-16 | process/*.yaml, plant.yaml | folder from `cheme init`; design basis, materials, reaction, flowsheet with streams S1 to S14 and energy streams Q1 to Q8 | issue #951, Rotterdam node M4 (#1887) |
