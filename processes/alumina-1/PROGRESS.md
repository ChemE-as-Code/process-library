# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-13 | scripts/bayer_balance.py, process/flowsheet.yaml, BFD/PFD, lca/, DESIGN.md D-007 | steam revisited: regenerative heaters at a 10 K approach (MP 57.8 -> 68.1 MW), 3 % losses on the LP heaters and evaporators, pre-desilication tank losses (Q10, 0.6 MW LP), and an LP allowance (Q11, 46.3 MW) closing the steam heat to the sourced benchmark of 1.85 t steam/t alumina (Lian et al. 2025; ARENA 2022 Wagerup); steam heat 2.42 -> 3.79 GJ/t; LCA regenerated. Follow-ups not chased: equipment-list notes of E-101, E-201, E-202, E-501 still quote the old duties; no datasheets, P&IDs, layout or estimate exist yet that carry them | steam was LOW by its own D-007 (#1797) |
| 2026-10-28 | DESIGN.md, PROGRESS.md, process.yaml | route/boundary memo, decisions D-001..D-010, source register, missing registry entries, open inputs and gated steps; manifest (internal, concept, unreviewed) | concept record (#178) |
| 2026-10-28 | lca/, process/simulation.yaml | preliminary gate-to-gate LCI per kg alumina, every background `missing:` (10 gaps); inventory, gaps and dataset written; mass/element/carbon balance closed; adiabatic reactor steps declared | LCI scope of #178 |
| 2026-10-28 | process/, plant.yaml, equipment/, piping/, scripts/bayer_balance.py | design basis, materials, reactions, balanced BFD/PFD (6 blocks, 19 steps, 37 material streams), lists | concept flowsheet |
| 2026-10-28 | all | scaffold from cheme init and the process.yaml template | start of the case |
